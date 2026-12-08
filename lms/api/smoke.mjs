import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import mysql from 'mysql2/promise';

const origin = process.env.LMS_TEST_ORIGIN;
const testDatabase = process.env.MYSQL_DATABASE;
assert.ok(origin && testDatabase?.startsWith('lms_test_'), 'Use a disposable lms_test_ database.');
const db = await mysql.createConnection({
  host: process.env.MYSQL_HOST ?? '127.0.0.1',
  port: Number(process.env.MYSQL_PORT ?? 3306),
  user: process.env.MYSQL_USER,
  password: process.env.MYSQL_PASSWORD ?? '',
  database: testDatabase,
});
let cookie;
async function request(path, expected, { method = 'GET', payload, token, web } = {}) {
  const response = await fetch(origin + '/api/' + path, {
    method,
    headers: {
      ...(payload && { 'Content-Type': 'application/json' }),
      ...(token && { Authorization: 'Bearer ' + token }),
      ...(web && cookie && { Cookie: cookie }),
    },
    ...(payload && { body: JSON.stringify(payload) }),
  });
  const data = await response.json();
  assert.equal(response.status, expected, path + ' ' + JSON.stringify(data));
  if (web && response.headers.has('set-cookie')) cookie = response.headers.get('set-cookie').split(';')[0];
  return data;
}

const email = randomUUID() + '@example.test';
const instructor = randomUUID() + '@example.test';
const password = randomUUID();
try {
  assert.deepEqual((await request('course', 200)).lessons, []);
  await request('account/register', 201, { method: 'POST', payload: { email: instructor, password, client: 'mobile' } });
  await db.execute("UPDATE accounts SET role='instructor' WHERE email=?", [instructor]);
  const teacher = (await request('account/login', 200, { method: 'POST', payload: { email: instructor, password, client: 'mobile' } })).token;
  const fixture = {
    title: 'Integration test course',
    lessons: [{ id: 'python', title: 'Test lesson', objective: 'Compare two structures.', recallPrompt: 'When do you use a dictionary?', source: 'Read the test material.' }],
    questions: [{ prompt: 'Select the first option.', choices: ['First', 'Second'], answer: 0 }],
  };
  assert.equal((await request('learning/draft', 200, { token: teacher })).draft, null);
  await request('learning/draft', 200, { method: 'PUT', token: teacher, payload: fixture });
  assert.equal((await request('learning/draft', 200, { token: teacher })).draft.title, fixture.title);
  assert.deepEqual((await request('course', 200)).lessons, []);
  await request('learning/publish', 201, { method: 'POST', token: teacher, payload: fixture });
  assert.equal((await request('lessons/python/source', 200)).source, fixture.lessons[0].source);
  await request('account/register', 201, { method: 'POST', payload: { email, password }, web: true });
  await request('learning/enroll', 200, { method: 'POST', web: true });
  const initial = await request('course', 200, { web: true });
  assert.equal(initial.lessons.length, 1);
  assert.equal(initial.resume, initial.lessons[0].id);
  assert.ok(initial.lessons.every(({ recallPrompt }) => recallPrompt));
  await request('learning/certificate', 409, { method: 'POST', web: true });
  const { token } = await request('account/login', 200, { method: 'POST', payload: { email, password, client: 'mobile' } });
  await request('learning/reviews', 403, { token });
  for (const lesson of initial.lessons) {
    await request('lessons/' + lesson.id + '/completion', 200, { method: 'PUT', token });
  }
  assert.equal((await request('course', 200, { web: true })).completed.length, 1);
  const { questions } = await request('learning/quiz', 200, { token });
  assert.ok(questions.every((question) => !('answer' in question)));
  assert.equal((await request('learning/quiz', 200, { method: 'POST', payload: { answers: [0] }, token })).passed, true);
  const reviewPath = 'learning/review-practice/python';
  const payload = { reflection: 'A dictionary maps keys to values, unlike a position-indexed list.', rating: 'recalled' };
  assert.equal((await request(reviewPath, 200, { method: 'POST', payload, token })).days, 1);
  await request(reviewPath, 409, { method: 'POST', payload, token });
  await db.query("UPDATE review_practice SET due_at=UTC_TIMESTAMP() WHERE lesson_id='python'");
  assert.deepEqual((await request('course', 200, { token })).dueReviews, ['python']);
  assert.equal((await request(reviewPath, 200, { method: 'POST', payload, token })).days, 3);
  const { id } = await request('learning/submissions', 201, { method: 'POST', payload: { evidence: 'Tracked the lab inputs and verified the resulting agent output.' }, token });

  assert.ok((await request('learning/reviews', 200, { token: teacher })).items.some((item) => item.id === id));
  await request('learning/reviews/' + id, 200, { method: 'PUT', payload: { verdict: 'passed', feedback: 'Evidence verified.' }, token: teacher });
  const certificate = await request('learning/certificate', 200, { method: 'POST', token });
  assert.equal((await request('certificate?id=' + certificate.id, 200)).id, certificate.id);
  await request('learning/publish', 201, { method: 'POST', token: teacher, payload: {
    ...fixture, title: 'Integration test course revised',
  } });
  assert.equal((await request('course', 200, { token })).title, initial.title);
  assert.equal((await request('course', 200)).title, 'Integration test course revised');
  await request('account/logout', 200, { method: 'POST', token });
  await request('learning/dashboard', 401, { token });
  console.log('PASS: sign-in, enrollment, web/mobile sync, quiz, spaced practice, authorization, grading, certificates, and course version pinning.');
} finally {
  await db.end();
}
