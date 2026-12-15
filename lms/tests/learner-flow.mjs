import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';

const origin = process.env.LMS_SMOKE_ORIGIN;
if (!origin) throw Error('Set LMS_SMOKE_ORIGIN to a test instance. This check creates learner accounts.');
const base = origin.replace(/\/?$/, '/');
function client() {
  let cookie = '';
  return async (action, payload, status = 200) => {
    const response = await fetch(base + 'studio.json?action=' + action, {
      method: payload ? 'POST' : 'GET',
      headers: { ...(payload ? { 'Content-Type': 'application/json' } : {}), ...(cookie ? { Cookie: cookie } : {}) },
      body: payload ? JSON.stringify(payload) : undefined,
    });
    const next = response.headers.getSetCookie().at(-1);
    if (next) cookie = next.split(';')[0];
    const data = await response.json();
    assert.equal(response.status, status, action + ': ' + JSON.stringify(data));
    return data;
  };
}

const get = async (path) => {
  const response = await fetch(base + path);
  assert.equal(response.status, 200);
  return response.json();
};
const library = await get('data/catalog.json');
const chapter = library.flatMap(course => course.chapters).find(item => item.questions > 0);
assert.ok(chapter);
const material = await get('data/chapters/' + chapter.id + '.json');
assert.ok(material.html.length > 0);
const learner = client(), other = client();
const account = {email: randomUUID() + '@example.test',password:randomUUID()};
await learner('register',account);
await other('register',{email:randomUUID()+'@example.test',password:randomUUID()});
const path = await learner('createPath',{title:'Smoke study path',chapters:[chapter.id,chapter.id],published:false},201);
assert.deepEqual((await learner('paths',{})).paths.find(item=>item.id===path.id).chapters,[chapter.id]);
assert.ok(!(await other('paths',{})).paths.some(item=>item.id===path.id));
await learner('save',{id:chapter.id,patch:{done:true,note:'A saved reflection.',due:Date.now(),stage:0}});
await learner('save',{id:chapter.id,patch:{score:100}},400);
const grade = await learner('quiz',{id:chapter.id,answers:material.quiz.map(question=>question.answer)});
assert.equal(grade.record.score,100);
const submission = await learner('submit',{chapter:chapter.id,evidence:'Completed the chapter exercise and checked the result.'},201);
await other('review',{id:submission.id,verdict:'passed',feedback:'Reviewed.'},403);
assert.ok(!(await other('submissions',{})).items.some(item=>item.id===submission.id));
await learner('logout',{});
await learner('save',{id:chapter.id,patch:{done:false}},401);
await learner('login',account);
assert.equal((await learner('state')).progress[chapter.id].note,'A saved reflection.');
assert.ok(!(chapter.id in (await other('state')).progress));
console.log('Catalog, registration, multi-course paths, progress, scoring, submissions and session isolation passed.');

const round = {topic:'pairs',checks:3,note:'Trace duplicate inputs.'};
await learner('practice',{...round,checks:4},400);
await learner('practice',{...round,note:'  '},400);
const first = (await learner('practice',round)).record;
assert.equal(first.attempts,1);
assert.equal(first.stage,0);
assert.ok(first.due > Date.now());
const second = (await learner('practice',round)).record;
assert.equal(second.stage,0);
assert.equal(second.attempts,2);
assert.deepEqual((await learner('state')).practice.pairs,second);
assert.equal((await other('state')).practice.pairs,undefined);
console.log('Interview reflection, early retry and account isolation passed.');
