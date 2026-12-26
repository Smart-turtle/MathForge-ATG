"use strict";
const assert = require("node:assert/strict");
const {Forge: F} = require("../docs/math.js");
const {spawnSync} = require("node:child_process");
const path = require("node:path");
let cuts = 0, ranks = 0, checks = [];
for (let r=2;r<=16;r++) for (let d=1;d<=16;d++) for (let e=0;e<=95;e++) {
  for (const order of ["ABCD","BADC"]) {
    const t = F.joint(r,d,e,order);
    assert.equal(t.checks.length,7);
    assert.equal(t.passed,(d+1>=t.required?2:0)+(2*d>=t.required?5:0));
    assert.equal(t.excluded,20000*(order==="ABCD"?1:d)<r*(10000-e*e));
    assert.deepEqual(t.rows,order==="ABCD"?[[d,d,1],[1,d,d]]:[[d,d,d],[d,d,d]]);
    if (++cuts%313===0) checks.push(t);
  }
}
for (let r=4;r<=100;r++) for (let h of [1,2,4,8]) for (let e=0;e<=95;e++) {
  const t=F.rank(r,h,e);
  assert.ok(1<=t.lower&&t.lower<=t.upper&&t.upper<=r);
  if (h===1||e===0) assert.ok(t.exact);
  if (++ranks%211===0) checks.push(t);
}
let seed = 231;
function random(n) {
  seed = Math.imul(seed,1664525)+1013904223>>>0;
  return 1+seed%n;
}
for (let i=0;i<100;i++) {
  const points = new Map();
  while (points.size<4) {
    const p=[random(13),random(7)];
    points.set(String(p),p);
  }
  checks.push(F.geometry([...points.values()],i%9));
}
checks.push(F.geometry([[1,4],[13,4],[5,4],[9,4]],2));
checks.push(F.geometry([[1,1],[9,1],[1,7],[3,3]],2));
const pythonTest = `
import sys,json
from fractions import Fraction as Q
sys.path.insert(0,'skills/mathforge/scripts')
import atg
for t in json.load(sys.stdin):
    name = t["command"]
    out = atg.ACTIONS[name](**t["input"])
    if name=="chain":
        assert out["excluded_by_joint_bound"]==t["excluded"]
        assert out["sum_min"]==t["ratio"] and out["required"]==t["threshold"]
    elif name=="rank":
        assert max(1,out["grid_bound"])==t["lower"]
        assert out["truncation_rank_suffices_one_cut"]==t["upper"]
        assert out["rank_at_least"]>=t["lower"]
    elif name=="network":
        for a,b in [("price_bits","price"),("width","width")]:
            lo,hi=out[a] if isinstance(out[a],list) else (out[a],out[a])
            assert float(Q(lo))-1e-10<=t[b]<=float(Q(hi))+1e-10
    else:
        raise ValueError(name)
`;
const run=spawnSync(process.env.PYTHON||"python",["-B","-c",pythonTest],{
  cwd:path.resolve(__dirname,".."),input:JSON.stringify(checks),encoding:"utf8"
});
if (run.error) throw run.error;
assert.equal(run.status,0,run.stderr);
console.log(cuts+" joint settings, "+ranks+" rank settings, "+checks.length+" Python cross-checks OK");
