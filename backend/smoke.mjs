import {spawn} from 'node:child_process';
import {once} from 'node:events';
import assert from 'node:assert/strict';
import {setTimeout as wait} from 'node:timers/promises';
import {randomBytes} from 'node:crypto';

const origin = 'http://127.0.0.1:18762';
const token = randomBytes(32).toString('hex');
for (const current of [token, randomBytes(32).toString('hex')]) {
  const server = spawn('target/debug/study-api', ['serve','--host','127.0.0.1','--port','18762'], {
    env: {...process.env, LMS_PILOT_TOKEN: current}, stdio: 'inherit'
  });
  const exited = once(server, 'exit');
  try {
    for (let i=0; i<80; i++) {
      if (server.exitCode !== null) throw Error('Server failed to start');
      if (await fetch(origin+'/up').then(r=>r.ok).catch(()=>false)) break;
      await wait(100);
    }
    const lesson = key => fetch(origin+'/api/v1/lessons/kadane', {
      headers: key ? {Authorization:'Bearer '+key} : {}
    });
    assert.equal((await lesson()).status,401);
    assert.equal((await lesson('wrong')).status,401);
    if (current !== token) assert.equal((await lesson(token)).status,401);
    const response = await lesson(current);
    assert.equal(response.status,200);
    assert.deepEqual((await response.json()).drills, [[5,-3,5],[-2,-3,-1],[1,-2,3,-1,2]]);
  } finally {
    server.kill();
    await exited;
  }
}
console.log('Lesson, restart and token rotation passed');
