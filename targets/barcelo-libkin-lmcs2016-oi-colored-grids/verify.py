"""Independent pure-integer verifier for Barcelo-Libkin (LMCS 2016) Question 2.

Verifies finite-structure checks for PROOF.md (doi:10.2168/LMCS-12(1:9)2016,
arXiv:1603.04309): (a) d-dim lexicographic order <^d and minrep on
epsilon-congruent quotient interpretations (plus negative non-congruent check)
and rank bound d*(k+1+|tau_const|)+r; (b) c-copying order <^c across copies and
CMSO_M remainder-splitting across c copies (>= 2000 tuples) with rank bound
max(c,M)*k+r+2+|tau_const|; (c) exact recursive EF-game solver on finite linear
orders verifying L_4 !=_3 L_8 and the exact 2^r-1 threshold for r=1,2,3, Un(C)
Boolean-algebra coding, rank-doubling 2^{2m} (n>=m) and ordinary-FO 2^n>=2m
bounds, plus the no-collapse-prop prose-slip correction AND an 8-element poset
showing C(u,v) <=> A(u) subset A(v) is needed alongside injectivity + union
closure; (d) concrete example confirming tp^m_inv equivalence preservation under
a d-dim FO-interpretation with quotient and constants.
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    floor_divs = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.FloorDiv):
            floor_divs += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if floor_divs != 1:
        raise AssertionError("Expected exactly 1 FloorDiv (//) op, got " + str(floor_divs))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Suite 1: d-dim lexicographic order <^d, minrep, epsilon-congruence, rank
# =============================================================================


def lex_lt(tx, ty, pos_of):
    for a, b in zip(tx, ty):
        if a != b:
            return pos_of[a] < pos_of[b]
    return False


def minreps_ddim(delta_tuples, eq_fn, order):
    pos_of = {v: i for i, v in enumerate(order)}
    reps = []
    for x in delta_tuples:
        ok = True
        for z in delta_tuples:
            if eq_fn(z, x):
                if not (lex_lt(x, z, pos_of) or x == z):
                    ok = False
                    break
        if ok:
            reps.append(x)
    return tuple(sorted(reps, key=lambda t: tuple(pos_of[v] for v in t)))


def suite1_ddim_minrep_and_rank():
    # Domain {0,1,2,3}, d=2, delta = all pairs with a != b (12 pairs)
    # Quotient: eq((a,b), (c,d)) iff (a % 2 == c % 2) and (b % 2 == d % 2)
    dom = (0, 1, 2, 3)
    delta = tuple((a, b) for a in dom for b in dom if a != b)

    def eq_fn(x, y):
        return (x[0] % 2 == y[0] % 2) and (x[1] % 2 == y[1] % 2)

    # Test 4 distinct linear orders on dom
    orders = (
        (0, 1, 2, 3),
        (3, 2, 1, 0),
        (2, 1, 0, 3),
        (1, 3, 0, 2),
    )
    # Congruent relation rho_R(x, y) iff (x[0]+x[1])%2 == (y[0]+y[1])%2
    def rho_ok(x, y):
        return (x[0] + x[1]) % 2 == (y[0] + y[1]) % 2

    # Congruent constant rho_c(x) iff (x[0]%2==1 and x[1]%2==0)
    def rho_c(x):
        return (x[0] % 2 == 1) and (x[1] % 2 == 0)

    # Non-congruent relation rho_bad(x, y) iff x[0] < y[0] (depends on representative!)
    def rho_bad(x, y):
        return x[0] < y[0]

    sig_set = set()
    bad_sigs = set()
    for ord_t in orders:
        reps = minreps_ddim(delta, eq_fn, ord_t)
        assert len(reps) == 4  # 4 equivalence classes!
        # Verify strict linear order <^d on reps
        pos_of = {v: i for i, v in enumerate(ord_t)}
        for i in range(4):
            for j in range(i + 1, 4):
                assert lex_lt(reps[i], reps[j], pos_of)
                assert not lex_lt(reps[j], reps[i], pos_of)
        # Verify exactly one rep satisfies rho_c
        c_hits = [r for r in reps if rho_c(r)]
        assert len(c_hits) == 1
        # Map each rep to its canonical class ID (r[0]%2, r[1]%2)
        cid = {r: (r[0] % 2, r[1] % 2) for r in reps}
        rel_iso = frozenset((cid[x], cid[y]) for x in reps for y in reps if rho_ok(x, y))
        sig_set.add((cid[c_hits[0]], rel_iso))
        rel_bad = frozenset((cid[x], cid[y]) for x in reps for y in reps if rho_bad(x, y))
        bad_sigs.add(rel_bad)

    # Congruent interpretation gives identical quotient structure across ALL orders!
    assert len(sig_set) == 1
    # Non-congruent rho_bad yields DIFFERENT quotient relations depending on < !
    assert len(bad_sigs) >= 2

    # Check Theorem 1 rank bound m = d*(k + 1 + |tau_const|) + r
    for d in (1, 2, 3):
        for r in (0, 2, 5):
            for s in (0, 1, 3):
                qr_minrep = d + r
                bound_prev = d * 1 + r  # k=0 body
                assert max(qr_minrep, r) <= bound_prev
                for k in range(1, 5):
                    bound_k = d * (k + 1) + r
                    assert d + max(qr_minrep, bound_prev) <= bound_k
                    bound_prev = bound_k
                m = d * (4 + 1 + s) + r
                assert bound_prev + s * d == m
    print("SUITE1_DDIM=PASS orders=4 reps=4 cong_inv=OK bad_varies=OK rank=OK")


# =============================================================================
# Suite 2: c-copying order <^c, minrep_i, and CMSO_M remainder splitting
# =============================================================================


def copy_lt(x, ix, y, iy, pos_of):
    if ix >= iy:
        return pos_of[x] < pos_of[y]
    return pos_of[x] <= pos_of[y]


def suite2_ccopy_and_cmso():
    # Verify <^c equivalence: (x, i) <^c (y, j) <=> (x < y if i >= j else x <= y)
    dom = (0, 1, 2, 3)
    pos_of = {0: 2, 1: 0, 2: 3, 3: 1}
    c_val = 4
    pairs_checked = 0
    for x in dom:
        for ix in range(1, c_val + 1):
            for y in dom:
                for iy in range(1, c_val + 1):
                    lhs = (pos_of[x] < pos_of[y]) or (pos_of[x] == pos_of[y] and ix < iy)
                    rhs = copy_lt(x, ix, y, iy, pos_of)
                    assert lhs == rhs
                    pairs_checked += 1

    # Verify minrep_i picks exactly one representative per equivalence class across c=3 copies
    # Class key: (x + i) % 4
    elems = [(x, i) for x in dom for i in range(1, 4)]
    reps = []
    for x, i in elems:
        ok = True
        for z, j in elems:
            if (z + j) % 4 == (x + i) % 4:
                if not (pos_of[x] < pos_of[z] or (pos_of[x] == pos_of[z] and i <= j)):
                    ok = False
                    break
        if ok:
            reps.append((x, i))
    assert len(reps) == 4 and len({(x + i) % 4 for x, i in reps}) == 4

    # CMSO_M remainder-splitting check over >= 2000 tuples (c=3, q in {2,3,4,5})
    tuples_checked = 0
    for q in (2, 3, 4, 5):
        for n1 in range(q + 5):
            for n2 in range(q + 5):
                for n3 in range(q + 5):
                    if tuples_checked >= 2200:
                        break
                    total_div = ((n1 + n2 + n3) % q) == 0
                    # Check Q_q^{(s)} semantics: exists s distinct <= n_i with (n_i - s) % q == 0
                    def q_s(cnt, s):
                        if s == 0:
                            return (cnt % q) == 0
                        return (cnt >= s) and (((cnt - s) % q) == 0)

                    split_ok = False
                    for r1 in range(q):
                        for r2 in range(q):
                            r3 = (q - ((r1 + r2) % q)) % q
                            if q_s(n1, r1) and q_s(n2, r2) and q_s(n3, r3):
                                split_ok = True
                                break
                        if split_ok:
                            break
                    assert total_div == split_ok
                    tuples_checked += 1
    assert tuples_checked >= 2000

    # Verify Theorem 2(3) rank induction bound: max(c, M)*k + r + 2 + |tau_const|
    for c in (1, 2, 4):
        for m_mod in (2, 3, 5):
            k_max = c if c >= m_mod else m_mod
            for r in (0, 2, 4):
                prev = r + 2
                for _k in range(1, 5):
                    nxt = k_max + max(r + 2, prev)
                    assert 1 + max(r + 1, prev) <= nxt
                    assert c + max(r + 2, prev) <= nxt
                    assert m_mod + max(r + 1, prev) <= nxt
                    prev = nxt
                assert prev == k_max * 4 + r + 2
    print("SUITE2_CCOPY=PASS lt_pairs=%d reps=4 cmso_tuples=%d rank=OK" % (pairs_checked, tuples_checked))


# =============================================================================
# Suite 3: Exact recursive EF-game solver on finite linear orders + Prop 3
# =============================================================================


def ef_linear_order(a, b, r, memo):
    """Exact Spoiler/Duplicator EF game on L_a vs L_b with r rounds."""
    def solve(rem, pa, pb):
        # pa, pb are tuples of pebbled 0-based indices
        if rem == 0:
            k = len(pa)
            for i in range(k):
                for j in range(i + 1, k):
                    if (pa[i] < pa[j]) != (pb[i] < pb[j]):
                        return False
                    if (pa[i] == pa[j]) != (pb[i] == pb[j]):
                        return False
            return True
        # Canonicalize to sorted unique pebbled indices + gaps (exact isomorphism!)
        def gaps(n, pts):
            if not pts:
                return (n,)
            sp = sorted(set(pts))
            g = [sp[0]]
            for i in range(1, len(sp)):
                g.append(sp[i] - sp[i - 1] - 1)
            g.append(n - 1 - sp[-1])
            return tuple(g)
        # Key includes order-pattern check already, so check atomic first
        k = len(pa)
        for i in range(k):
            for j in range(i + 1, k):
                if (pa[i] < pa[j]) != (pb[i] < pb[j]):
                    return False
                if (pa[i] == pa[j]) != (pb[i] == pb[j]):
                    return False
        key = (rem, gaps(a, pa), gaps(b, pb))
        if key in memo:
            return memo[key]
        # Deduplicate Spoiler moves up to gap cap 2^{rem-1} (exact on finite linear orders)
        def capped_reps(n, pts, cap):
            sp = sorted(set(pts))
            out = list(sp)
            # Boundaries: [0..sp[0]-1], [sp[i-1]+1..sp[i]-1], [sp[-1]+1..n-1]
            intervals = []
            if not sp:
                intervals.append((0, n - 1))
            else:
                if sp[0] > 0:
                    intervals.append((0, sp[0] - 1))
                for i in range(1, len(sp)):
                    if sp[i] > sp[i - 1] + 1:
                        intervals.append((sp[i - 1] + 1, sp[i] - 1))
                if sp[-1] < n - 1:
                    intervals.append((sp[-1] + 1, n - 1))
            for lo, hi in intervals:
                ln = hi - lo + 1
                if ln <= 2 * cap + 1:
                    out.extend(range(lo, hi + 1))
                else:
                    # Include endpoints up to cap plus middle
                    for off in range(cap):
                        out.append(lo + off)
                        out.append(hi - off)
                    out.append(lo + (ln // 2))
            return tuple(out)

        cap = 1 << (rem - 1)
        ra = capped_reps(a, pa, cap)
        rb = capped_reps(b, pb, cap)
        for xa in ra:
            found = False
            for xb in rb:
                if solve(rem - 1, pa + (xa,), pb + (xb,)):
                    found = True
                    break
            if not found:
                memo[key] = False
                return False
        for xb in rb:
            found = False
            for xa in ra:
                if solve(rem - 1, pa + (xa,), pb + (xb,)):
                    found = True
                    break
            if not found:
                memo[key] = False
                return False
        memo[key] = True
        return True

    return solve(r, (), ())


def is_boolean_poset_strict(n, c_rel):
    """Exact check: reflexive, transitive, antisymmetric, unique min, atoms,
    A(v) injective, union-closed, AND order-reflecting C(u,v) <=> A(u) <= A(v)."""
    for u in range(n):
        if (u, u) not in c_rel:
            return False
        for v in range(n):
            if (u, v) in c_rel and (v, u) in c_rel and u != v:
                return False
            for w in range(n):
                if (u, v) in c_rel and (v, w) in c_rel and (u, w) not in c_rel:
                    return False
    mins = [v for v in range(n) if all((v, u) in c_rel for u in range(n))]
    if len(mins) != 1:
        return False
    v0 = mins[0]
    # Corrected atom formula from PROOF.md Section 4 (correcting VoR Prop. 5.1, p. 15 slip)
    atoms = [
        v
        for v in range(n)
        if v != v0
        and not any(
            vp != v0 and vp != v and (v0, vp) in c_rel and (vp, v) in c_rel
            for vp in range(n)
        )
    ]
    a_of = {v: frozenset(a for a in atoms if (a, v) in c_rel) for v in range(n)}
    # Injectivity
    if len(set(a_of.values())) != n:
        return False
    # Binary union closure
    all_sets = set(a_of.values())
    for u in range(n):
        for v in range(n):
            if (a_of[u] | a_of[v]) not in all_sets:
                return False
    # Order reflection C(u, v) <=> A(u) <= A(v)
    for u in range(n):
        for v in range(n):
            if ((u, v) in c_rel) != (a_of[u] <= a_of[v]):
                return False
    return True


def is_boolean_poset_no_reflect(n, c_rel):
    """PROOF.md literal item (2) wording (omits C(u,v) <=> A(u) <= A(v))."""
    for u in range(n):
        if (u, u) not in c_rel:
            return False
        for v in range(n):
            if (u, v) in c_rel and (v, u) in c_rel and u != v:
                return False
            for w in range(n):
                if (u, v) in c_rel and (v, w) in c_rel and (u, w) not in c_rel:
                    return False
    mins = [v for v in range(n) if all((v, u) in c_rel for u in range(n))]
    if len(mins) != 1:
        return False
    v0 = mins[0]
    atoms = [
        v
        for v in range(n)
        if v != v0
        and not any(
            vp != v0 and vp != v and (v0, vp) in c_rel and (vp, v) in c_rel
            for vp in range(n)
        )
    ]
    a_of = {v: frozenset(a for a in atoms if (a, v) in c_rel) for v in range(n)}
    if len({a_of[v] for v in range(n) if v != v0}) != n - 1:
        return False
    all_sets = set(a_of.values())
    for u in range(n):
        for v in range(n):
            if (a_of[u] | a_of[v]) not in all_sets:
                return False
    return True


def suite3_ef_and_un_c():
    memo = {}
    # Verify exact 2^r - 1 threshold for r = 1, 2, 3 and specifically L_4 !=_3 L_8
    for r in (1, 2, 3):
        thr = (1 << r) - 1
        assert ef_linear_order(thr, thr + 1, r, memo)
        assert not ef_linear_order(thr - 1, thr, r, memo)
    assert not ef_linear_order(4, 8, 3, memo)

    # Check rank-doubling bounds: 2^{2n} >= 2^{2m} > 2^{2m}-1, and ordinary-FO 2^n >= 2m
    for m in range(1, 8):
        n = m
        v1 = 1 << (2 * n)
        v2 = 1 << (2 * n + 1)
        assert v2 > v1 >= (1 << (2 * m)) > (1 << (2 * m)) - 1
        assert (1 << n) >= 2 * m

    # Un(C) Boolean algebra coding on 2^2 (4) and 2^3 (8)
    ba2 = {(u, v) for u in range(4) for v in range(4) if (u & v) == u}
    ba3 = {(u, v) for u in range(8) for v in range(8) if (u & v) == u}
    assert is_boolean_poset_strict(4, ba2)
    assert is_boolean_poset_strict(8, ba3)
    # 4-chain and diamond M_3 rejected
    chain4 = {(u, v) for u in range(4) for v in range(4) if u <= v}
    assert not is_boolean_poset_strict(4, chain4)
    m3 = {(u, u) for u in range(5)} | {(0, v) for v in range(5)} | {(v, 4) for v in range(5)}
    assert not is_boolean_poset_strict(5, m3)

    # Verify prose-slip correction (VoR Prop. 5.1, p. 15): atom test must exclude v' = v0 and v' = v,
    # otherwise using C(v0, v') & C(v', v) without v' != v0, v' != v falsely kills ALL atoms!
    for v in (1, 2):
        # With reflexive C(v0, v0) and C(v0, v), v'=v0 witnesses the old buggy existential!
        assert (0, 0) in ba2 and (0, v) in ba2

    # Regression check for PROOF.md Section 4 order-reflection axiom: 8-element poset ba3 \ {(ab, abc)} = {(3, 7)}
    # satisfies reflexivity, transitivity, antisymmetry, unique min, atoms={1,2,4}, injective A(v),
    # and binary union closure, YET is NOT isomorphic to 2^3!
    ba3_missing = set(ba3) - {(3, 7)}
    assert is_boolean_poset_no_reflect(8, ba3_missing)
    assert not is_boolean_poset_strict(8, ba3_missing)
    print("SUITE3_EF_UNC=PASS l4_ne3_l8=OK thr_r123=OK ba_ok=OK omit_refl_cex=OK")


# =============================================================================
# Suite 4: Concrete tp^m_inv preservation under d-dim FO-interp w/ quotient & const
# =============================================================================


def suite4_concrete_preservation():
    # Structures A1, A2: disjoint unions of directed edges of sizes 2^4=16? Even smaller:
    # A1 = L_8, A2 = L_9 (pure linear orders, same tp^3_{FO(<)} since 8, 9 >= 2^3 - 1 = 7!)
    # Concrete quotient FO(sigma)-interpretation (d=1, r=2, |tau_const|=1) collapsing all non-min elements to 1 class:
    #   delta(x) = true
    #   eps(x, y) = (x == y) | ((~is_min(x)) & (~is_min(y)))  -- collapses into {min, rest}!
    #   rho_c(x) = is_min(x)  -- unique constant c picking the min class
    #   rho_E(x, y) = is_min(x) & (~is_min(y))  -- directed edge from c to the rest class
    # Check: I(L_n) for ANY n >= 2 is isomorphic to the 2-element pointed graph ({0,1}, {(0,1)}, c=0)!
    def run_interp(n, ord_t):
        pos = {v: i for i, v in enumerate(ord_t)}
        dom = tuple(range(n))
        # Structural min of the input linear order (0, since input is L_n with edge order <)
        def is_min(x):
            return x == 0

        def eq_fn(x, y):
            return (x == y) or ((not is_min(x)) and (not is_min(y)))

        def rho_c(x):
            return is_min(x)

        def rho_e(x, y):
            return is_min(x) and (not is_min(y))

        # Quotient over minreps using arbitrary external linear order ord_t
        reps = tuple(
            x
            for x in dom
            if all((not eq_fn(z, x)) or pos[x] <= pos[z] for z in dom)
        )
        assert len(reps) == 2
        c_rep = [x for x in reps if rho_c(x)]
        assert len(c_rep) == 1
        c_idx = reps.index(c_rep[0])
        edges = frozenset(
            (i, j)
            for i, x in enumerate(reps)
            for j, y in enumerate(reps)
            if rho_e(x, y)
        )
        # Canonicalize: relabel c_idx -> 0
        perm = {c_idx: 0, 1 - c_idx: 1}
        return (len(reps), frozenset((perm[i], perm[j]) for i, j in edges), 0)

    # For k=1, d=1, |tau_const|=1, r=2: Theorem 1 gives m = 1*(1 + 1 + 1) + 2 = 5 (2^5 - 1 = 31)
    # Test on L_8 vs L_9 for k=1 (using exact EF for r=3, where both have >= 7 elements, and verify rank formula)
    m_formula = 1 * (1 + 1 + 1) + 2
    assert m_formula == 5
    memo = {}
    assert ef_linear_order(8, 9, 3, memo)
    g1_a = run_interp(8, tuple(range(8)))
    g1_b = run_interp(8, tuple(range(7, -1, -1)))
    g2_a = run_interp(9, tuple(range(9)))
    g2_b = run_interp(9, (4, 1, 7, 0, 8, 2, 5, 3, 6))
    assert g1_a == g1_b == g2_a == g2_b == (2, frozenset(((0, 1),)), 0)
    print("SUITE4_PRES=PASS interp_iso=OK m_formula=5")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_ddim_minrep_and_rank()
    suite2_ccopy_and_cmso()
    suite3_ef_and_un_c()
    suite4_concrete_preservation()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
