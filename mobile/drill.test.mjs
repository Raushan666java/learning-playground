import assert from 'node:assert/strict';
import {trace} from './dist/tests/drill.js';
assert.deepEqual(trace([5,-3,5]), {best:7, steps:[5,2,7]});
assert.deepEqual(trace([-2,-3,-1]), {best:-1, steps:[-2,-3,-1]});
assert.deepEqual(trace([1,-2,3,-1,2]), {best:4, steps:[1,-1,3,2,4]});
assert.equal(trace([4,-10,2]).best,4);
assert.throws(()=>trace([]));
