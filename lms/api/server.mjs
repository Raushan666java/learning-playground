import { randomUUID } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import mysql from 'mysql2/promise';
import { accountFor, learningRoute, publishedCourse } from './learning.mjs';

const db = mysql.createPool({
  host: process.env.MYSQL_HOST ?? '127.0.0.1',
  port: Number(process.env.MYSQL_PORT ?? 3306),
  user: process.env.MYSQL_USER ?? 'learning_playground_lms',
  password: process.env.MYSQL_PASSWORD ?? '',
  database: process.env.MYSQL_DATABASE ?? 'learning_playground_lms',
  connectionLimit: 10,
  timezone: 'Z',
  ...(process.env.MYSQL_SERVER_PUBLIC_KEY_FILE && {
    serverPublicKey: await readFile(process.env.MYSQL_SERVER_PUBLIC_KEY_FILE, 'utf8'),
  }),
  ...(process.env.MYSQL_SSL_CA_FILE && {
    ssl: { ca: await readFile(process.env.MYSQL_SSL_CA_FILE, 'utf8'), verifyIdentity: true },
  }),
});
await db.query(await readFile(new URL('./schema.sql', import.meta.url), 'utf8'));

const learningSchema = await readFile(new URL('./learning-schema.sql', import.meta.url), 'utf8');
for (const statement of learningSchema.split(';').map((value) => value.trim()).filter(Boolean)) {
  await db.query(statement);
}

function json(response, status, data) {
  response.writeHead(status, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' });
  response.end(JSON.stringify(data));
}

const server = createServer(async (request, response) => {
  try {
    const path = request.url.split('?')[0];
    const method = request.method;
    if (method === 'POST' && path === '/api/device-session') {
      return json(response, 201, { token: randomUUID() });
    }
    const route = /^\/api\/lessons\/([a-z0-9-]{1,64})\/(source|completion)$/.exec(path);
    const account = await accountFor(db, request);
    if (await learningRoute({ db, request, response, path, json, account })) return;
    const course = await publishedCourse(db, account);
    const lesson = course.lessons.find(({ id }) => id === route?.[1]);
    if (lesson && route?.[2] === 'source' && method === 'GET') {
      return json(response, 200, { source: lesson.source });
    }
    const reading = method === 'GET' && path === '/api/course';
    const updating = lesson && route?.[2] === 'completion' && (method === 'PUT' || method === 'DELETE');
    if (!reading && !updating) return json(response, 404, { error: 'Route not found.' });

    const auth = /^Bearer ([a-f0-9-]{36})$/.exec(request.headers.authorization ?? '')?.[1];
    const cookie = /(?:^|;\s*)lms_learner=([a-f0-9-]{36})(?:;|$)/.exec(request.headers.cookie ?? '')?.[1];
    const learner = account?.id ?? auth ?? cookie ?? randomUUID();
    if (!account && !auth && !cookie) {
      response.setHeader('Set-Cookie', 'lms_learner=' + learner + '; Path=/; HttpOnly; SameSite=Strict; Max-Age=31536000' + (process.env.LMS_SECURE_COOKIES === '1' ? '; Secure' : ''));
    }
    if (updating && method === 'PUT') {
      await db.execute(
        'INSERT INTO completed (learner, lesson) VALUES (?, ?) ON DUPLICATE KEY UPDATE lesson = lesson',
        [learner, lesson.id],
      );
    }
    if (updating && method === 'DELETE') {
      await db.execute('DELETE FROM completed WHERE learner = ? AND lesson = ?', [learner, lesson.id]);
    }
    const [rows] = await db.execute('SELECT lesson FROM completed WHERE learner = ? ORDER BY lesson', [learner]);
    const completed = rows.map((row) => row.lesson).filter((id) => course.lessons.some((item) => item.id === id));
    const [due] = account ? await db.execute(
      'SELECT lesson_id FROM review_practice WHERE account_id=? AND due_at<=UTC_TIMESTAMP() ORDER BY due_at,lesson_id',
      [account.id],
    ) : [[]];
    const dueReviews = due.map(({ lesson_id }) => lesson_id).filter((id) => course.lessons.some((item) => item.id === id));
    const resume = course.lessons.find(({ id }) => !completed.includes(id))?.id ?? null;
    return json(response, 200, { title: course.title, lessons: course.lessons.map(({ id, title, objective, recallPrompt, sourceUrl }) => ({ id, title, objective, recallPrompt, sourceUrl })), completed, dueReviews, resume });
  } catch (error) {
    console.error(error.code ?? error.message);
    return json(response, 500, { error: 'The LMS could not complete this request.' });
  }
});

server.listen(Number(process.env.PORT ?? 4173), process.env.LMS_HOST ?? '127.0.0.1', () => {
  console.log('Learning Playground API listening on port ' + server.address().port);
});
