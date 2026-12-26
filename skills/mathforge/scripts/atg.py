"""Small exact checks for arithmetic tensor geometry. JSON in, JSON out, standard library only."""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from functools import cmp_to_key, lru_cache
from itertools import permutations
from math import ceil, floor, gcd, isqrt, lcm, prod
import json
import sys


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def nat(x, lo=1):
    require(type(x) is int and x >= lo, f"Expected integer ≥ {lo}")
    return x


def rat(x):
    require(type(x) in (str, int) or isinstance(x, Q), "Use an integer or a rational string such as 1/10")
    return Q(x)


def pair(x):
    require(len(x) == 2, "Use planar coordinates [x,y]")
    return tuple(map(rat, x))


def interval(a):
    return a if isinstance(a, tuple) else (Q(a), Q(a))


def add(*terms):
    ab = [interval(x) for x in terms]
    return sum((x[0] for x in ab), Q()), sum((x[1] for x in ab), Q())


def mul(a, b):
    v = [x*y for x in interval(a) for y in interval(b)]
    return min(v), max(v)


def sub(a, b):
    return add(a, mul(-1, b))


def div(a, b):
    lo, hi = interval(b)
    require(lo > 0, "Division requires a positive lower endpoint")
    return mul(a, (1/hi, 1/lo))


def fixed(i):
    return ("-" if i < 0 else "") + f"{abs(i)//10**14}.{abs(i)%10**14:014}"


def show(a):
    lo, hi = interval(a)
    if lo == hi:
        return str(lo)
    return [fixed(floor(lo*10**14)), fixed(ceil(hi*10**14))]


@lru_cache(maxsize=4096)
def ln_int(n):
    if n == 1:
        return interval(0)
    # Decimal.ln is correctly rounded. The two adjacent decimals enclose the value.
    with localcontext() as ctx:
        ctx.prec = 60
        x = Decimal(n).ln()
        return Q(x.next_minus()), Q(x.next_plus())


def log2(x):
    x = Q(x)
    require(x > 0, "Log needs a positive argument")
    n, d = x.numerator, x.denominator
    if n & (n-1) == 0 and d & (d-1) == 0:
        return interval(n.bit_length()-d.bit_length())
    return div(sub(ln_int(n), ln_int(d)), ln_int(2))


def root(x):
    x = Q(x)
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    if Q(a, b)**2 == x:
        return interval(Q(a, b))
    scale = 10**60
    m = isqrt(x.numerator*scale**2//x.denominator)
    return Q(m, scale), Q(m+1, scale)


def minus(p, q):
    return p[0]-q[0], p[1]-q[1]


def cross(p, q):
    return p[0]*q[1]-p[1]*q[0]


def norm(v):
    return root(v[0]**2 + v[1]**2)


def width(points):
    pts = sorted(set(points))
    if len(pts) <= 1:
        return interval(0)
    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and cross(minus(out[-1], out[-2]), minus(p, out[-1])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    hull = half(pts)+half(reversed(pts))
    return div(add(*(norm(minus(x, hull[i-1])) for i, x in enumerate(hull))), 2)


def factors(labels, sites):
    for support, d in labels:
        require(isinstance(support, list) and len(support) > 0 and len(set(support)) == len(support)
                and set(support) <= set(sites), "Use a nonempty list of distinct, declared sites")
        yield set(support), nat(d)


def crossing(f, cut):
    return prod(d for s, d in f if s & cut and s - cut)


def gamma(e, h, m):
    nat(h)
    nat(m, 2)
    require(0 <= e < 1, "Require 0 ≤ ε < 1")
    if not e:
        return interval(1)  # the total approximant is integral
    if h == 1:
        return interval(1-e*e)
    return mul(1-e*e, div(sub(log2(m), log2(1+e)), log2(m*h)))


def rank(r, eps, h=1, m=2):
    """Necessary real rank of Z for one cut of a product of standard shared labels."""
    nat(r)
    e = rat(eps)
    low, high = gamma(e, h, m)
    grid = r-floor(r*e*e*h*h)
    lower = max(1, grid, ceil(r*low))
    out = dict(rank_at_least=lower, grid_bound=max(0, grid), gamma=show((low, high)),
               truncation_rank_suffices_one_cut=ceil((1-e*e)*r))
    out["optimum_one_cut"] = lower if lower == out["truncation_rank_suffices_one_cut"] else None
    return out


def chain(sites, labels, widths, eps="0", h=1, m=2):
    require(len(sites) >= 2 and len(set(sites)) == len(sites), "At least two distinct sites in order")
    f = list(factors(labels, sites))
    r = [crossing(f, set(sites[:i])) for i in range(1, len(sites))]
    require(widths and all(len(row) == len(r) for row in widths), "Give one bound per prefix cut per branch")
    ratios = [min(Q(nat(w, 0), a) for w, a in zip(row, r)) for row in widths]
    lo, hi = gamma(rat(eps), h, m)
    bounds = [rank(a, eps, h, m)["rank_at_least"] for a in r]
    bad = [i+1 for i, col in enumerate(zip(*widths)) if sum(col) < bounds[i]]
    return dict(prefix_ranks=r, rank_lower=bounds, individually_failed=bad,
                minima=list(map(str, ratios)), sum_min=str(sum(ratios)), required=show((lo, hi)),
                excluded_by_joint_bound=sum(ratios) < lo)


def search(sites, labels, branches, eps="0", h=1, m=2, max_orders=4096):
    """Search a common order for all terms. Replay a certificate with chain()."""
    n = len(sites)
    require(n >= 2 and len(set(sites)) == n and branches, "At least two sites and one branch")
    nat(max_orders)
    f = list(factors(labels, sites))
    fs = [list(factors(row, sites)) for row in branches]
    e = rat(eps)
    lo, _ = gamma(e, h, m)
    universe = frozenset(sites)

    @lru_cache(maxsize=8192)
    def details(side):
        r = crossing(f, side)
        col = [crossing(row, side) for row in fs]
        minimum = max(1, r-floor(r*e*e*h*h), ceil(lo*r))
        return minimum, col, [Q(x, r) for x in col]

    tested = 0
    # The last site is fixed on the complementary side when caching a cut.
    # Reversing the order only permutes the list of prefix cuts.
    for order in permutations(range(n)):
        if order[0] > order[-1]:
            continue
        if tested == max_orders:
            return dict(excluded=False, orders_tested=tested, exhausted=False)
        tested += 1
        seq = [sites[i] for i in order]
        left = set()
        cols, mins, failed = [], None, False
        for site in seq[:-1]:
            left.add(site)
            side = universe-left if sites[-1] in left else frozenset(left)
            lower, col, ratios = details(side)
            failed |= sum(col) < lower
            cols.append(col)
            mins = ratios if mins is None else list(map(min, mins, ratios))
        if failed or sum(mins) < lo:
            widths = [list(row) for row in zip(*cols)]
            check = chain(seq, labels, widths, e, h, m)
            return dict(excluded=True, orders_tested=tested, order=seq,
                        widths=widths, certificate=check)
    return dict(excluded=False, orders_tested=tested, exhausted=True)


def network(points, labels, branches=None, cut=None, error=None):
    """Planar diagonal product and upper bounds for sums of local restrictions."""
    require(points, "Missing sites")
    pts = {k: pair(v) for k, v in points.items()}
    require(len(set(pts.values())) == len(pts), "Group coincident factors first")
    f = list(factors(labels, pts))
    def price(fs):
        return add(*(mul(width(pts[i] for i in s), log2(d)) for s, d in fs))
    w, delta = price(f), width(pts.values())
    slots, support = prod(d**len(s) for s, d in f), prod(d for s, d in f)
    out = dict(width=show(delta), price_bits=show(w), slots=slots, norm_squared=support)
    if cut is not None:
        require(set(cut) <= set(pts), "Undeclared site in cut")
        out["cut_rank"] = crossing(f, set(cut))
    lower = w[0]
    if error is not None:
        b, q, eps = error["b"], error["q"], rat(error["eps"])
        nat(b, 0)
        nat(q)
        require(0 <= eps < 1, "Require 0 ≤ ε < 1")
        size = eps**2*support
        if not size or (2*b < size.denominator.bit_length() and size*4**b < 1):
            out["method"] = "L=0, integral congruence"
        else:
            alpha = log2(1+3*eps)
            u = alpha[1] + Q(b, b+q)
            if u >= 1:
                lower = None
                out["method"] = "theta>0 not certified"
            else:
                # Valid for an upper bound eps, using entropy <= log2(3).
                center = pair(error.get("center", [0, 0]))
                gather = add(*(mul(log2(d), norm(minus(pts[i], center))) for s, d in f for i in s))
                chi = max(0, gather[1]-w[0])
                loss = (u*chi + delta[1]*log2(3)[1])/(1-u)
                lower = max(Q(0), w[0]-loss)
                out.update(method="modular-hyper, entropy <= log2(3)", gather=show(gather))
    out["lower_bits"] = fixed(floor(lower*10**14)) if lower is not None else None
    if branches is not None:
        require(branches, "If specified, supply at least one branch. Use [] for a unit term")
        fs = [list(factors(row, pts)) for row in branches]
        costs = [price(row) for row in fs]
        upper = add((max(c[0] for c in costs), max(c[1] for c in costs)), mul(delta, log2(len(fs))))
        out.update(branch_bits=[show(c) for c in costs], upper_bits=show(upper),
                   excluded_by_price=(upper[1] < lower if lower is not None else None))
        if cut is not None:
            out["cut_rank_upper"] = sum(crossing(row, set(cut)) for row in fs)
    return out


def code(points, moduli, words):
    """Full finite abelian subgroup/coset table. Exact angular integration up to enclosed radicals."""
    n = len(points)
    require(n == len(moduli) and n and words, "Expected nonempty words matching points and moduli")
    pts = list(map(pair, points))
    for m in moduli:
        nat(m)
    require(all(len(row) == n and all(type(x) is int and 0 <= x < m for x, m in zip(row, moduli))
                for row in words), "Use canonical residues")
    def diff(a, b):
        return tuple((x-y) % m for x, y, m in zip(a, b, moduli))
    c = {diff(w, words[0]) for w in words}
    require(len(c) == len(words), "Duplicate word")
    require(all(diff(x, y) in c for x in c for y in c), "Not closed under differences after translation")
    def count(side):
        return len({tuple(row[i] for i in sorted(side)) for row in c})
    @lru_cache(None)
    def rho(side):
        return count(side)*count(set(range(n))-side)//len(c)
    # Split the unit circle at all normal rays to differences. Within a sector the
    # order is constant and integral(u(theta) dtheta) = (sin theta, -cos theta)|_a^b.
    rays = {(Q(1), Q(0)), (Q(0), Q(1)), (Q(-1), Q(0)), (Q(0), Q(-1))}
    for p in pts:
        for q in pts:
            if p != q:
                x, y = minus(p, q)
                t = abs(x) or abs(y)
                rays.add((-y/t, x/t))
    def compare(a, b):
        def half(z):
            return int(z[1] < 0 or (z[1] == 0 and z[0] < 0))
        z = cross(a, b)
        return half(a)-half(b) or (z < 0)-(z > 0)
    seq = sorted(rays, key=cmp_to_key(compare))
    total = interval(0)
    for a, b in zip(seq, seq[1:]+seq[:1]):
        mid = (a[0]+b[0], a[1]+b[1])
        order = sorted(range(n), key=lambda i: pts[i][0]*mid[0]+pts[i][1]*mid[1])
        for j in range(1, n):
            v = minus(pts[order[j]], pts[order[j-1]])
            if v == (0, 0):
                continue
            gap = sub(div(cross(v, b), norm(b)), div(cross(v, a), norm(a)))
            total = add(total, mul(gap, log2(rho(frozenset(order[:j])))))
    return dict(price_bits=show(div(total, 4)), group_order=len(c), sectors=len(seq))


def height(entries):
    """Absolute projective height using the Euclidean norm at infinity, for a rational array."""
    vals = list(map(rat, entries))
    require(any(vals), "Zero has no projective height")
    den = lcm(*(x.denominator for x in vals))
    v = [int(x*den) for x in vals]
    g = gcd(*v)
    prim = [x//g for x in v]
    s = sum(x*x for x in prim)
    return dict(primitive=prim, scale=str(Q(g, den)), height=f"ln({s})/2", nats=show(div(ln_int(s), 2)))


def amplify(eps, b, q, gap_over_width, zero_excess, limit=128):
    """Fixed modulus, a certified lower bound on (w-P(X))/W, and geometrically proven chi=0."""
    require(zero_excess is True, "First establish zero gathering excess")
    nat(b, 0)
    nat(q)
    nat(limit)
    e, g = rat(eps), rat(gap_over_width)
    require(0 <= e < 1, "Require 0 ≤ ε < 1")
    if not e:
        return dict(excluded=g>0, method="integral congruence")
    power = Q(1)
    for k in range(1, limit+1):
        margin = g-log2(k)[1]
        if margin <= 0:
            break
        power *= e
        theta_low = Q(q, k*b+q)-log2(1+3*power)[1]
        if theta_low*margin > log2(3)[1]:
            return dict(excluded=True, k=k, denominator_bits=k*b, modulus_bits=q,
                        theta_lower=fixed(floor(theta_low*10**14)))
    return dict(excluded=False, method="no strict certificate in search range")


def window(mass, f, g):
    """Rectangular profiles above one common floor on one common angular sector."""
    mass = rat(mass)
    require(0 < mass <= 1, "Angular mass must be in (0,1]")
    def pieces(data):
        seq = sorted(tuple(map(rat, item)) for item in data)
        last = Q()
        for lo, hi, height in seq:
            require(0 < lo < hi and last <= lo and height >= 0, "Use disjoint positive radial intervals and nonnegative excesses")
            last = hi
        return seq
    f, g = pieces(f), pieces(g)
    ends = sorted({r for lo, hi, _ in f+g for r in (lo, hi)})
    def val(seq, left):
        return next((h for a,b,h in seq if a <= left < b), Q(0))
    result = {name:interval(0) for name in ("f", "g", "g_given_f", "join", "meet")}
    for left, right in zip(ends, ends[1:]):
        a, b = val(f, left), val(g, left)
        size = mul(mass, mul(log2(right/left), ln_int(2)))
        for name, x in zip(result, (a,b,max(0,b-a),max(a,b),min(a,b))):
            result[name] = add(result[name], mul(x, size))
    return {k: show(v) for k,v in result.items()}


def select(mass, tests):
    """Tests are [upper bound on weighted nonnegative deficit, positive threshold]."""
    mass = rat(mass)
    require(mass > 0, "Positive candidate mass required")
    bound = Q(0)
    for b, tau in tests:
        b, tau = rat(b), rat(tau)
        require(b >= 0 and tau > 0, "Budgets nonnegative, thresholds positive")
        bound += b/tau
    return dict(bad_mass_at_most=str(bound), strict_selection=bound < mass)


def matrix_rank(rows):
    basis = {}
    for row in rows:
        work = list(map(rat, row))
        for i in range(len(work)):
            if not work[i]:
                continue
            if i not in basis:
                basis[i] = [z/work[i] for z in work]
                break
            work = [z-work[i]*w for z, w in zip(work, basis[i])]
    return len(basis)


def sparse_cut_rank(words, cut):
    """Exact rank over Q of a 0/1 flattening, with zero rows/columns implicit."""
    rows, columns, basis = {}, {}, {}
    for word in words:
        left, right = word[:cut], word[cut:]
        j = columns.setdefault(right, len(columns))
        rows.setdefault(left, {})[j] = Q(1)
    for v in rows.values():
        while v:
            j = min(v)
            a = v[j]
            if j not in basis:
                basis[j] = {i: x/a for i, x in v.items()}
                break
            for k, value in basis[j].items():
                x = v.get(k, Q(0)) - a*value
                if x:
                    v[k] = x
                else:
                    v.pop(k, None)
    return len(basis)


def realize(sites, labels, widths, kept):
    """Verify disjoint 0/1 truncations under prefix-rank budgets. Labels use zero-based values."""
    require(isinstance(kept, list) and len(kept) == len(widths), "One assignment list per branch")
    base = chain(sites, labels, widths)
    f = list(factors(labels, sites))
    local = [[i for i, (support, _) in enumerate(f) if x in support] for x in sites]
    total = prod(d for _, d in f)
    seen, profiles, failures = set(), [], []
    for j, (rows, budget) in enumerate(zip(kept, widths), 1):
        require(isinstance(rows, list), "Expected a list of assignments")
        words = []
        for row in rows:
            require(isinstance(row, list) and len(row) == len(f)
                    and all(type(x) is int and 0 <= x < d for x, (_, d) in zip(row, f)),
                    "One zero-based integer in range per independent label")
            key = tuple(row)
            require(key not in seen, "Assignments must be disjoint, including within branches")
            seen.add(key)
            words.append(tuple(tuple(row[i] for i in indices) for indices in local))
        ranks = [sparse_cut_rank(words, k) for k in range(1, len(sites))]
        profiles.append(ranks)
        failures.extend([j, k] for k, (r, w) in enumerate(zip(ranks, budget), 1) if r > w)
    floor_sq = max(Q(0), 1-Q(base["sum_min"]))
    sq = Q(total-len(seen), total)
    return dict(target_ranks=base["prefix_ranks"], branch_ranks=profiles,
                failed_branch_cut=failures, within_budgets=not failures,
                kept=len(seen), total=total, relative_squared=str(sq),
                joint_lower_squared_integral=str(floor_sq),
                sharp_for_integral_rank_budgets=not failures and floor_sq == sq)


def witness(z, h, m, target=None, g=None):
    """Verify an explicit rational matrix and (optionally) pick a closest divisible correction."""
    nat(h)
    nat(m, 2)
    require(z and z[0], "Empty matrix")
    rows, cols = len(z), len(z[0])
    def check(x):
        require(len(x) == rows and all(len(row) == cols for row in x), "Shape mismatch")
        return [list(map(rat, row)) for row in x]
    z = check(z)
    require(all((a*h).denominator == 1 for row in z for a in row), "Z violates the denominator bound")
    if target is None:
        require(rows == cols, "Only square matrices default to identity")
        target = [[int(i == j) for j in range(cols)] for i in range(rows)]
    y = check(target)
    diff = [[a-b for a, b in zip(u, v)] for u, v in zip(y, z)]
    auto = g is None
    if auto:
        g = [[round(x/m)*m for x in row] for row in diff]
    g = check(g)
    require(all((x/m).denominator == 1 for row in g for x in row), "G violates divisibility")
    error = sum((a-b)**2 for u, v in zip(diff, g) for a, b in zip(u, v))
    norm2 = sum(x*x for row in y for x in row)
    return dict(rank=matrix_rank(z), target_rank=matrix_rank(y), correction=[[int(a) for a in row] for row in g],
                nearest_chosen=auto, error_squared=str(error),
                relative_squared=str(error/norm2) if norm2 else None)


ACTIONS = {f.__name__: f for f in (rank, network, chain, search, realize, code, height, select, witness, amplify, window)}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ACTIONS:
        print("python atg.py {" + ",".join(ACTIONS) + "} [JSON object, default stdin]")
        if len(sys.argv) == 2 and sys.argv[1] in ("-h","--help"):
            return
        sys.exit(2)
    require(len(sys.argv) <= 3, "Use one JSON object")
    obj = json.loads(sys.argv[2] if len(sys.argv) == 3 else sys.stdin.read(), parse_float=Q)
    print(json.dumps(ACTIONS[sys.argv[1]](**obj), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, ArithmeticError) as exc:
        sys.exit(f"Invalid input / {exc}")
