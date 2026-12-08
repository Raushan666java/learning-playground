import { createHash, randomBytes, randomUUID, scrypt as scryptCallback, timingSafeEqual } from 'node:crypto';
import { promisify } from 'node:util';

const scrypt = promisify(scryptCallback);
const digest = (token) => createHash('sha256').update(token).digest('hex');
const shaToken = /^[a-f0-9]{64}$/;
const cookieName = 'lms_session';
const days = 14;

class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

function requireCondition(condition, status, message) {
  if (!condition) throw new HttpError(status, message);
}

async function body(request, maxBytes = 16384) {
  const chunks = [];
  let length = 0;
  for await (const chunk of request) {
    length += chunk.length;
    requireCondition(length <= maxBytes, 413, 'Request is too large.');
    chunks.push(chunk);
  }
  try {
    const value = JSON.parse(Buffer.concat(chunks).toString('utf8'));
    if (value && typeof value === 'object' && !Array.isArray(value)) return value;
  } catch {}
  throw new HttpError(400, 'Expected a JSON object.');
}

function tokenFrom(request) {
  const bearer = request.headers.authorization?.match(/^Bearer ([a-f0-9]{64})$/)?.[1];
  const cookie = request.headers.cookie?.match(/(?:^|;\s*)lms_session=([a-f0-9]{64})(?:;|$)/)?.[1];
  return bearer ?? cookie;
}

function sessionCookie(response, token, maxAge) {
  const secure = process.env.LMS_SECURE_COOKIES === '1' ? '; Secure' : '';
  response.setHeader('Set-Cookie', cookieName + '=' + token + '; Path=/; HttpOnly; SameSite=Strict; Max-Age=' + maxAge + secure);
}

async function hashPassword(password, salt = randomBytes(16).toString('hex')) {
  const key = await scrypt(password, salt, 64);
  return salt + ':' + key.toString('hex');
}

export async function accountFor(db, request) {
  const token = tokenFrom(request);
  if (!token || !shaToken.test(token)) return undefined;
  const [[account]] = await db.execute(
    'SELECT a.id, a.email, a.role FROM sessions s JOIN accounts a ON a.id=s.account_id WHERE s.token_hash=? AND s.expires_at>UTC_TIMESTAMP()',
    [digest(token)],
  );
  return account;
}

export async function publishedCourse(db, account) {
  if (account) {
    const [[enrollment]] = await db.execute(
      'SELECT p.account_id, v.content FROM enrollment_versions p LEFT JOIN course_versions v ON v.id=p.version_id WHERE p.account_id=?',
      [account.id],
    );
    if (enrollment) return parseCourse(enrollment.content);
  }
  const [[version]] = await db.query('SELECT content FROM course_versions ORDER BY id DESC LIMIT 1');
  return parseCourse(version?.content);
}

function parseCourse(content) {
  if (!content) return { title: 'Learning Playground', lessons: [], questions: [] };
  const saved = typeof content === 'string' ? JSON.parse(content) : content;
  return saved.format === 1 ? saved : { title: 'Learning Playground', lessons: [], questions: [] };
}

function courseContent(input, publishing) {
  const { title, lessons, questions } = input;
  const validSourceUrl = (value) => typeof value === 'string' && /^https:\/\/mangokite\.pages\.dev\/[a-zA-Z0-9/_%.-]+$/.test(value);
  const validText = (value, max) => typeof value === 'string' && (!publishing || value.trim().length > 0) && value.length <= max;
  requireCondition(validText(title, 120) && Array.isArray(lessons) && (!publishing || lessons.length > 0) &&
    lessons.every((item) => item && typeof item.id === 'string' && /^[a-z0-9-]{1,64}$/.test(item.id) &&
      validText(item.title, 120) && validText(item.objective, 500) &&
      validText(item.recallPrompt, 500) && (validText(item.source, 8000) || (item.source === '' && validSourceUrl(item.sourceUrl))) &&
      (item.sourceUrl === undefined || validSourceUrl(item.sourceUrl))) &&
    new Set(lessons.map(({ id }) => id)).size === lessons.length &&
    Array.isArray(questions) && (!publishing || questions.length > 0) &&
    questions.every((item) => item && validText(item.prompt, 500) &&
      Array.isArray(item.choices) && item.choices.length >= 2 &&
      item.choices.every((choice) => validText(choice, 300)) &&
      Number.isInteger(item.answer) && item.answer >= 0 && item.answer < item.choices.length),
  400, 'Provide a title, lessons with unique IDs, and valid quiz questions.');
  return { format: 1, title: publishing ? title.trim() : title, lessons, questions };
}

async function pinEnrollment(db, id) {
  const connection = await db.getConnection();
  try {
    await connection.beginTransaction();
    await connection.execute('INSERT INTO enrollments (account_id) VALUES (?) ON DUPLICATE KEY UPDATE account_id=account_id', [id]);
    const [[version]] = await connection.query('SELECT id FROM course_versions ORDER BY id DESC LIMIT 1');
    await connection.execute('INSERT INTO enrollment_versions (account_id,version_id) VALUES (?,?) ON DUPLICATE KEY UPDATE account_id=account_id', [id, version?.id ?? null]);
    await connection.commit();
  } catch (error) {
    await connection.rollback();
    throw error;
  } finally {
    connection.release();
  }
}

export async function learningRoute({ db, request, response, path, json, account }) {
  const { method } = request;
  try {
    if (method === 'POST' && ['/api/account/register', '/api/account/login'].includes(path)) {
      const input = await body(request);
      const email = typeof input.email === 'string' ? input.email.trim().toLowerCase() : '';
      const { password } = input;
      requireCondition(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) && email.length <= 254 &&
        typeof password === 'string' && password.length >= 12 && password.length <= 128, 400, 'Enter a valid email and a password of 12 to 128 characters.');
      let user;
      if (path.endsWith('/register')) {
        user = { id: 'u_' + randomBytes(16).toString('hex'), email, role: 'learner' };
        try {
          await db.execute('INSERT INTO accounts (id,email,password_hash) VALUES (?,?,?)', [user.id,email,await hashPassword(password)]);
        } catch (error) {
          if (error.code === 'ER_DUP_ENTRY') throw new HttpError(409, 'This email is already registered.');
          throw error;
        }
      } else {
        const [[row]] = await db.execute('SELECT id,email,role,password_hash FROM accounts WHERE email=?', [email]);
        const salt = row?.password_hash.split(':')[0] ?? '00000000000000000000000000000000';
        const candidate = await hashPassword(password, salt);
        requireCondition(row && timingSafeEqual(Buffer.from(candidate), Buffer.from(row.password_hash)), 401, 'Email or password is incorrect.');
        user = { id: row.id, email, role: row.role };
      }
      const token = randomBytes(32).toString('hex');
      await db.execute('INSERT INTO sessions (token_hash,account_id,expires_at) VALUES (?,?,DATE_ADD(UTC_TIMESTAMP(), INTERVAL 14 DAY))', [digest(token),user.id]);
      const native = input.client === 'mobile';
      if (!native) sessionCookie(response, token, days * 86400);
      json(response, path.endsWith('/register') ? 201 : 200, { email: user.email, role: user.role, ...(native ? { token } : {}) });
      return true;
    }

    if (path === '/api/account/logout' && method === 'POST') {
      const token = tokenFrom(request);
      if (token) await db.execute('DELETE FROM sessions WHERE token_hash=?', [digest(token)]);
      sessionCookie(response, '', 0);
      json(response, 200, { ok: true });
      return true;
    }
    if (path === '/api/account' && method === 'GET') {
      json(response, 200, { account: account ? { email: account.email, role: account.role } : null });
      return true;
    }
    if (path === '/api/certificate' && method === 'GET') {
      const id = new URL(request.url, 'http://localhost').searchParams.get('id');
      const [[certificate]] = await db.execute('SELECT id,issued_at,account_id FROM certificates WHERE id=?', [id]);
      requireCondition(certificate, 404, 'Certificate not found.');
      json(response, 200, { id: certificate.id, issued_at: certificate.issued_at, course: (await publishedCourse(db, { id: certificate.account_id })).title });
      return true;
    }

    if (!path.startsWith('/api/learning/')) return false;
    requireCondition(account, 401, 'Sign in to continue.');
    if (path === '/api/learning/enroll' && method === 'POST') {
      requireCondition((await publishedCourse(db, account)).lessons.length, 409, 'No course has been published yet.');
      await pinEnrollment(db, account.id);
      json(response, 200, { enrolled: true });
      return true;
    }
    if (path === '/api/learning/draft' && (method === 'GET' || method === 'PUT')) {
      requireCondition(account.role === 'instructor', 403, 'Instructor access required.');
      if (method === 'GET') {
        const [[draft]] = await db.execute('SELECT content FROM course_drafts WHERE instructor_id=?', [account.id]);
        if (draft) {
          json(response, 200, { draft: parseCourse(draft.content) });
        } else {
          const [[latest]] = await db.query('SELECT content FROM course_versions ORDER BY id DESC LIMIT 1');
          const course = parseCourse(latest?.content);
          json(response, 200, { draft: course.lessons.length ? course : null });
        }
      } else {
        const content = courseContent(await body(request, 1024 * 1024), false);
        await db.execute(
          'INSERT INTO course_drafts (instructor_id,content) VALUES (?,?) ON DUPLICATE KEY UPDATE content=?',
          [account.id, JSON.stringify(content), JSON.stringify(content)],
        );
        json(response, 200, { ok: true });
      }
      return true;
    }
    if (path === '/api/learning/publish' && method === 'POST') {
      requireCondition(account.role === 'instructor', 403, 'Instructor access required.');
      const content = courseContent(await body(request, 1024 * 1024), true);
      const connection = await db.getConnection();
      try {
        await connection.beginTransaction();
        const [[previous]] = await connection.query('SELECT id FROM course_versions ORDER BY id DESC LIMIT 1');
        await connection.execute(
          'INSERT INTO enrollment_versions (account_id,version_id) SELECT e.account_id,? FROM enrollments e LEFT JOIN enrollment_versions p ON p.account_id=e.account_id WHERE p.account_id IS NULL',
          [previous?.id ?? null],
        );
        const serialized = JSON.stringify(content);
        await connection.execute('INSERT INTO course_versions (content,published_by) VALUES (?,?)', [serialized, account.id]);
        await connection.execute(
          'INSERT INTO course_drafts (instructor_id,content) VALUES (?,?) ON DUPLICATE KEY UPDATE content=?',
          [account.id, serialized, serialized],
        );
        await connection.commit();
      } catch (error) {
        await connection.rollback();
        throw error;
      } finally {
        connection.release();
      }
      json(response, 201, { ok: true });
      return true;
    }

    if (path === '/api/learning/reviews' && method === 'GET') {
      requireCondition(account.role === 'instructor', 403, 'Instructor access required.');
      const [items] = await db.query('SELECT id,evidence,submitted_at FROM submissions WHERE verdict IS NULL ORDER BY submitted_at,id LIMIT 100');
      json(response, 200, { items });
      return true;
    }
    const review = /^\/api\/learning\/reviews\/([a-f0-9-]{36})$/.exec(path);
    if (review && method === 'PUT') {
      requireCondition(account.role === 'instructor', 403, 'Instructor access required.');
      const { verdict, feedback } = await body(request);
      requireCondition(['passed','revise'].includes(verdict) && typeof feedback === 'string' &&
        feedback.trim().length > 0 && feedback.length <= 4000, 400, 'Enter feedback and choose a verdict.');
      const [result] = await db.execute('UPDATE submissions SET verdict=?,feedback=? WHERE id=? AND verdict IS NULL', [verdict,feedback.trim(),review[1]]);
      requireCondition(result.affectedRows, 409, 'This submission is no longer pending.');
      json(response, 200, { ok: true });
      return true;
    }

    const [[enrollment]] = await db.execute('SELECT enrolled_at FROM enrollments WHERE account_id=?', [account.id]);
    const { lessons, questions } = await publishedCourse(db, account);
    if (path === '/api/learning/dashboard' && method === 'GET') {
      const [[score]] = await db.execute('SELECT best_score FROM quiz_results WHERE account_id=?', [account.id]);
      const [[submission]] = await db.execute('SELECT id,verdict,feedback FROM submissions WHERE account_id=? ORDER BY submitted_at DESC,id DESC LIMIT 1', [account.id]);
      const [[certificate]] = await db.execute('SELECT id,issued_at FROM certificates WHERE account_id=?', [account.id]);
      json(response, 200, { enrolled: !!enrollment && lessons.length > 0, bestScore: score?.best_score ?? null, submission: submission ?? null, certificate: certificate ?? null });
      return true;
    }
    requireCondition(enrollment && lessons.length, 409, 'Enroll in a published course first.');
    if (path === '/api/learning/review-practice' && method === 'GET') {
      const [items] = await db.execute(
        'SELECT lesson_id,stage,due_at,(due_at<=UTC_TIMESTAMP()) AS due FROM review_practice WHERE account_id=? ORDER BY due_at',
        [account.id],
      );
      json(response, 200, { items });
      return true;
    }
    const practice = /^\/api\/learning\/review-practice\/([a-z0-9-]{1,64})$/.exec(path);
    if (practice && method === 'POST') {
      const lesson = lessons.find(({ id }) => id === practice[1]);
      requireCondition(lesson, 404, 'Lab not found.');
      const { reflection, rating } = await body(request);
      requireCondition(typeof reflection === 'string' && reflection.trim().length >= 10 && reflection.length <= 2000 &&
        (rating === 'recalled' || rating === 'practice'), 400, 'Write a short explanation and choose a recall rating.');
      const intervals = [1, 3, 7, 14, 30];
      const connection = await db.getConnection();
      try {
        await connection.beginTransaction();
        await connection.execute('SELECT account_id FROM enrollments WHERE account_id=? FOR UPDATE', [account.id]);
        const [[prior]] = await connection.execute(
          'SELECT stage,(due_at<=UTC_TIMESTAMP()) AS due FROM review_practice WHERE account_id=? AND lesson_id=?',
          [account.id, lesson.id],
        );
        requireCondition(!prior || prior.due, 409, 'This lab is already scheduled. Review it when it is due.');
        const stage = rating === 'recalled' && prior ? Math.min(prior.stage + 1, intervals.length - 1) : 0;
        await connection.execute(
          'INSERT INTO review_practice (account_id,lesson_id,stage,due_at,reflection) VALUES (?,?,?,TIMESTAMPADD(DAY,?,UTC_TIMESTAMP()),?) ON DUPLICATE KEY UPDATE stage=?,due_at=TIMESTAMPADD(DAY,?,UTC_TIMESTAMP()),reflection=?',
          [account.id, lesson.id, stage, intervals[stage], reflection.trim(), stage, intervals[stage], reflection.trim()],
        );
        await connection.commit();
        json(response, 200, { days: intervals[stage] });
      } catch (error) {
        await connection.rollback();
        throw error;
      } finally {
        connection.release();
      }
      return true;
    }

    if (path === '/api/learning/quiz' && method === 'GET') {
      json(response, 200, { questions: questions.map(({ prompt, choices }) => ({ prompt, choices })) });
      return true;
    }
    if (path === '/api/learning/quiz' && method === 'POST') {
      const { answers } = await body(request);
      requireCondition(Array.isArray(answers) && answers.length === questions.length &&
        answers.every((answer,index) => Number.isInteger(answer) && answer >= 0 && answer < questions[index].choices.length), 400, 'Answer each question.');
      const score = answers.reduce((total, answer, index) => total + Number(answer === questions[index].answer), 0);
      await db.execute('INSERT INTO quiz_results (account_id,best_score) VALUES (?,?) ON DUPLICATE KEY UPDATE best_score=GREATEST(best_score,?)', [account.id,score,score]);
      json(response, 200, { score, total: questions.length, passed: score === questions.length });
      return true;
    }
    if (path === '/api/learning/submissions' && method === 'POST') {
      const { evidence } = await body(request);
      requireCondition(typeof evidence === 'string' && evidence.trim().length >= 20 && evidence.length <= 4000, 400, 'Enter 20 to 4,000 characters describing the lab evidence.');
      const id = randomUUID();
      await db.execute('INSERT INTO submissions (id,account_id,evidence) VALUES (?,?,?)', [id,account.id,evidence.trim()]);
      json(response, 201, { id });
      return true;
    }
    if (path === '/api/learning/certificate' && method === 'POST') {
      const [[existing]] = await db.execute('SELECT id FROM certificates WHERE account_id=?', [account.id]);
      if (existing) { json(response, 200, existing); return true; }
      const [completed] = await db.execute('SELECT lesson FROM completed WHERE learner=?', [account.id]);
      const [[score]] = await db.execute('SELECT best_score FROM quiz_results WHERE account_id=?', [account.id]);
      const [[submission]] = await db.execute("SELECT id FROM submissions WHERE account_id=? AND verdict='passed' LIMIT 1", [account.id]);
      requireCondition(lessons.length > 0 && questions.length > 0 && lessons.every(({id}) => completed.some(({lesson}) => lesson === id)) &&
        score?.best_score === questions.length && submission, 409, 'Complete all labs, pass the quiz, and earn a passing lab review.');
      await db.execute('INSERT INTO certificates (id,account_id) VALUES (?,?) ON DUPLICATE KEY UPDATE account_id=account_id', [randomUUID(),account.id]);
      const [[certificate]] = await db.execute('SELECT id FROM certificates WHERE account_id=?', [account.id]);
      json(response, 200, certificate);
      return true;
    }
    return false;
  } catch (error) {
    if (!(error instanceof HttpError)) throw error;
    json(response, error.status, { error: error.message });
    return true;
  }
}
