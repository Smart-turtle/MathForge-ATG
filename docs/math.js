/* Small, deterministic cases for the browser. All threshold comparisons use
   integer percentages. The general command-line tools handle other inputs. */
(function (root) {
  "use strict";
  const labels = ["ABC", "BCD"];
  const range = n => Array.from({length: n}, (_, i) => i);
  const crosses = (label, side) => [...label].some(x => side.includes(x)) &&
    [...label].some(x => !side.includes(x));
  function fraction(a, b) {
    function gcd(x, y) { return y ? gcd(y, x % y) : x; }
    const k = gcd(a, b);
    return b === k ? String(a / k) : (a / k) + "/" + (b / k);
  }
  function joint(r, d, e, order) {
    const profile = side => labels.map(s => crosses(s, side) ? d : 1);
    const sides = [1, 2, 3].map(i => order.slice(0, i));
    const rows = labels.map((_, j) => sides.map(s => profile(s)[j]));
    const minima = rows.map(row => Math.min(...row));
    const score = minima[0] + minima[1];
    const gamma = 10000 - e * e;
    const required = Math.ceil(r * gamma / 10000);
    const checks = ["A","AB","AC","AD","ABC","ABD","ACD"].map(side => {
      const [x,y] = profile(side);
      return {side, sum:x+y, pass:x+y >= required};
    });
    return {rows, minima, sides, score, gamma, required, checks,
      passed:checks.filter(t => t.pass).length,
      excluded:score * 10000 < gamma * r,
      ratio:fraction(score, r), threshold:fraction(gamma, 10000),
      command:"chain", input:{sites:[...order], labels:[[[..."ABCD"], r]], widths:rows,
        eps:fraction(e, 100), h:1, m:6}};
  }
  function rank(r, h, e) {
    const budget = r*e*e;
    const lower = Math.max(1, r - Math.floor(h*h*budget/10000));
    const upper = r - Math.floor(budget/10000);
    return {lower, upper, exact:lower === upper, command:"rank",
      input:{r, h, m:8, eps:fraction(e, 100)}};
  }
  function hull(points) {
    const cross = (o, p, q) => (p[0]-o[0])*(q[1]-o[1]) - (q[0]-o[0])*(p[1]-o[1]);
    const sorted = [...points].sort((a,b) => a[0]-b[0] || a[1]-b[1]);
    function half(ps) {
      const out = [];
      for (const p of ps) {
        while (out.length > 1 && cross(out[out.length-2], out[out.length-1], p) <= 0) out.pop();
        out.push(p);
      }
      return out.slice(0,-1);
    }
    return half(sorted).concat(half(sorted.reverse()));
  }
  function geometry(points, bits) {
    const sites = [..."ABCD"], polygon = hull(points);
    const lengths = polygon.map(([x,y], i) => {
      const [a,b] = polygon[(i+1)%polygon.length];
      return Math.hypot(x-a, y-b);
    });
    const width = lengths.reduce((a,b) => a+b, 0)/2;
    return {polygon, lengths, width, price:width*bits, command:"network",
      input:{points:Object.fromEntries(sites.map((x,i) => [x,points[i]])),
        labels:[[sites,2**bits]]}};
  }
  root.Forge = {range, joint, rank, geometry, fraction};
})(typeof module === "object" ? module.exports : window);
