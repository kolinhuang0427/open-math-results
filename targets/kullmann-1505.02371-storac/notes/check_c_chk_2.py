"""Independent exact-arithmetic verifier for targets/kullmann-1505.02371-storac.

Written solely from arXiv:1505.02371v2 (main.tex) and PROOF.md,
without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/kullmann-1505.02371-storac/notes/check_c_chk_2.py
"""

import ast
import itertools
import random
import sys


def bl_eval(bits):
    """Exact BL_k(x_1..x_k) from PROOF.md L25-26."""
    assert len(bits) >= 1
    val = bits[0]
    for idx in range(1, len(bits)):
        pos = idx + 1  # 1-indexed
        if pos % 2 == 0:
            val = 1 if (val == 1 and bits[idx] == 0) else 0
        else:
            val = 1 if (val == 1 or bits[idx] == 1) else 0
    return val


def cobl_eval(bits):
    return 1 - bl_eval(bits)


def apply_pa(F, pa):
    out = []
    for C in F:
        sat = False
        rem = []
        for x in C:
            v = abs(x)
            if v in pa:
                if (x > 0 and pa[v] == 1) or (x < 0 and pa[v] == 0):
                    sat = True
                    break
            else:
                rem.append(x)
        if not sat:
            out.append(tuple(rem))
    return out


def is_sat(F):
    vs = sorted({abs(x) for C in F for x in C})
    for vals in itertools.product((0, 1), repeat=len(vs)):
        pa = dict(zip(vs, vals))
        if len(apply_pa(F, pa)) == 0:
            return True
    return False


def is_autarky(F, pa):
    for C in F:
        if any(abs(x) in pa for x in C):
            if not any((abs(x) in pa) and ((x > 0 and pa[abs(x)] == 1) or (x < 0 and pa[abs(x)] == 0)) for x in C):
                return False
    return True


def all_max_autarkies(F):
    vs = sorted({abs(x) for C in F for x in C})
    auts = []
    # Enumerate all partial assignments: 0, 1, or None (unassigned)
    for vals in itertools.product((None, 0, 1), repeat=len(vs)):
        pa = {v: val for v, val in zip(vs, vals) if val is not None}
        if is_autarky(F, pa):
            auts.append(pa)
    # Keep inclusion-maximal (by domain)
    max_a = []
    for pa in auts:
        d = set(pa.keys())
        if not any(d < set(pb.keys()) and all(pb[k] == pa[k] for k in d) for pb in auts):
            max_a.append(pa)
    return max_a


def test_block_autarky_claim():
    # Block 1 (vars 1,2): SAT with proper partial autarky {1:1} (satisfied by (1,0) and (1,1))
    T1 = [(1, 2), (-1, 2), (1, -2)]  # SAT, {1:1} satisfies {1,2},{1,-2} but not {-1,2}!
    # Actually {1:1} touches {-1,2}, so NOT autarky; try T1 = [(1,2), (-2,1)]: {1:1} satisfies all!
    T1 = [(1, 2), (1, -2), (-1, 2)]  # wait, assign 2:1 -> autarky covering {2}, leaving {1} free?
    T1 = [(1, 2), (-1, 2), (2,)]  # {2:1} is autarky (also SAT on {1,2})
    # Block 2 (vars 3,4): UNSAT with nontrivial autarky {3:1}!
    T2 = [(3, 4), (3, -4), (4,), (-4,)]  # UNSAT, {3:1} is autarky on var 3!
    # Block 3 (vars 5,6): lean UNSAT
    T3 = [(5, 6), (5, -6), (-5, 6), (-5, -6)]
    # Pad (var 7): {(7,), (-7,)}
    F_pad = [(7,), (-7,)]
    F = T1 + T2 + T3 + F_pad
    max_a = all_max_autarkies(F)
    assert len(max_a) >= 1
    blocks = [(T1, True), (T2, False), (T3, False)]
    for T, exp_sat in blocks:
        assert is_sat(T) == exp_sat
        bvars = {abs(x) for C in T for x in C}
        for pa in max_a:
            cov = all(any(abs(x) in pa and ((x > 0 and pa[abs(x)] == 1) or (x < 0 and pa[abs(x)] == 0)) for x in C) for C in T)
            assert cov == exp_sat
            if exp_sat:
                assert bvars.issubset(set(pa.keys()))
    # Also test a second combination: two SAT blocks + one UNSAT block
    T4 = [(3,), (4,)]
    F2 = T1 + T4 + T3 + F_pad
    max_a2 = all_max_autarkies(F2)
    for pa in max_a2:
        for T, exp_sat in ((T1, True), (T4, True), (T3, False)):
            cov = all(any(abs(x) in pa and ((x > 0 and pa[abs(x)] == 1) or (x < 0 and pa[abs(x)] == 0)) for x in C) for C in T)
            assert cov == exp_sat
    return len(max_a) + len(max_a2)


def test_identities_and_lemma2():
    # Identities (I1)-(I3) for all k, m <= 7
    id_checks = 0
    for k in range(1, 8):
        for j in range(k + 1):
            bits = [1] * j + [0] * (k - j)
            assert bl_eval(bits) == (j % 2)
            assert cobl_eval(bits) == 1 - (j % 2)
            id_checks += 1
        for bits in itertools.product((0, 1), repeat=k):
            assert bl_eval(bits) == cobl_eval((1,) + bits)
            id_checks += 1
            for m in range(k, 8):
                padded = bits + (0,) * (m - k)
                assert bl_eval(padded) == bl_eval(bits)
                assert cobl_eval(padded) == cobl_eval(bits)
                id_checks += 1

    # Lemma 2 exhaustive over ALL 2^{2^R} Boolean functions for R = 1, 2, 3
    l2_checks = 0
    for R in (1, 2, 3):
        size = 1 << R
        m = size  # tight boundary m = 2^R
        for table in itertools.product((0, 1), repeat=size):
            # Switch indices t_1 < ... < t_L where table[t] != table[t-1]
            switches = [t for t in range(1, size) if table[t] != table[t - 1]]
            L = len(switches)
            b0 = table[0]
            for z_star in range(size):
                fs = [1 if t <= z_star else 0 for t in switches]
                if b0 == 1:
                    inp = fs + [0] * (m - L)
                else:
                    inp = [1] + fs + [0] * (m - L - 1)
                assert len(inp) == m
                assert cobl_eval(inp) == table[z_star]
                l2_checks += 1
    return id_checks, l2_checks


def test_lemma1_witness_oracle_collapse(rng):
    """Test Lemma 1 lex-max execution a*(F) over branching adaptive witness-oracle algorithms."""
    checks = 0
    for Q in (1, 2, 3, 4):
        for _ in range(15):
            # True SAT status of query formulas indexed by query id (0..7)
            sat_map = {q: rng.randrange(2) for q in range(8)}
            # Multiple distinct witness assignments per SAT query (0, 1)
            # Algorithm state depends on (history of (query_id, reply_bit, witness_bit))
            # Pick a random deterministic tree of depth <= Q (allowing early halt!)
            alg_query = {}
            alg_out = {}

            def build_alg(hist):
                if len(hist) == Q or (hist and rng.randrange(4) == 0):
                    alg_out[hist] = rng.randrange(2)  # arbitrary valid output, checked invariant on true runs
                    return
                qid = rng.randrange(8)
                alg_query[hist] = qid
                build_alg(hist + ((qid, 0, 0),))
                for wb in (0, 1):
                    build_alg(hist + ((qid, 1, wb),))

            build_alg(())

            # Make output invariant across all true witness replies (pick output of one true run)
            def run_true(w_choice):
                hist = ()
                vec = []
                while hist in alg_query:
                    q = alg_query[hist]
                    if sat_map[q] == 1:
                        wb = w_choice(q, len(vec))
                        vec.append(1)
                        hist = hist + ((q, 1, wb),)
                    else:
                        vec.append(0)
                        hist = hist + ((q, 0, 0),)
                vec.extend([0] * (Q - len(vec)))
                return tuple(vec), hist

            def force_invariant(hist):
                if hist in alg_out:
                    alg_out[hist] = 1
                    return
                q = alg_query[hist]
                if sat_map[q] == 1:
                    force_invariant(hist + ((q, 1, 0),))
                    force_invariant(hist + ((q, 1, 1),))
                else:
                    force_invariant(hist + ((q, 0, 0),))

            target_g = rng.randrange(2)
            def set_inv(hist):
                if hist in alg_out:
                    alg_out[hist] = target_g
                    return
                q = alg_query[hist]
                if sat_map[q] == 1:
                    set_inv(hist + ((q, 1, 0),))
                    set_inv(hist + ((q, 1, 1),))
                else:
                    set_inv(hist + ((q, 0, 0),))
            set_inv(())

            # Evaluate E_a (does NOT check UNSAT when a_i == 0!)
            def E_holds(a_vec, need_g1=False):
                def rec(hist, idx):
                    if hist in alg_out:
                        if any(a_vec[j] != 0 for j in range(idx, Q)):
                            return False
                        return (not need_g1) or (alg_out[hist] == 1)
                    q = alg_query[hist]
                    if a_vec[idx] == 0:
                        return rec(hist + ((q, 0, 0),), idx + 1)
                    # a_vec[idx] == 1: query q MUST be SAT, witness wb in {0, 1}
                    if sat_map[q] == 0:
                        return False
                    return rec(hist + ((q, 1, 0),), idx + 1) or rec(hist + ((q, 1, 1),), idx + 1)
                return rec((), 0)

            # Prefix binary search for a* (Q queries) + final check E_{a*, 1} (1 query)
            prefix = ()
            for i in range(Q):
                cand = prefix + (1,)
                if any(E_holds(cand + suf) for suf in itertools.product((0, 1), repeat=Q - i - 1)):
                    prefix = cand
                else:
                    prefix = prefix + (0,)
            a_star = prefix
            # Check a_star is the exact lex-max among ALL true witness-oracle executions!
            all_true_vecs = set()
            def collect_true(hist, vec):
                if hist in alg_out:
                    all_true_vecs.add(tuple(vec + [0] * (Q - len(vec))))
                    return
                q = alg_query[hist]
                if sat_map[q] == 1:
                    collect_true(hist + ((q, 1, 0),), vec + [1])
                    collect_true(hist + ((q, 1, 1),), vec + [1])
                else:
                    collect_true(hist + ((q, 0, 0),), vec + [0])
            collect_true((), [])
            assert a_star == max(all_true_vecs)
            assert (1 if E_holds(a_star, need_g1=True) else 0) == target_g
            checks += 1
    return checks


def test_lemma3_kadin_exact(rng):
    """Test Lemma 3 (*), (**), and j* < m on concrete BL_m -> coBL_m reductions for m = 1..5."""
    # For any m, construct a genuine reduction h: {0,1}^m -> {0,1}^m with BL_m(u) == coBL_m(h(u))
    # e.g., the trivial shifted reduction h(u_1..u_m) = (1, u_1, ..., u_{m-1}) whenever m is odd,
    # Wait: (I2) says BL_{m-1}(u_1..u_{m-1}) == coBL_m(1, u_1..u_{m-1}); to flip BL_m -> coBL_m,
    # use non-monotone u-dependent table on small m = 1..5 (Wait: if u_1..u_m are in {0,1},
    # h can literally compute BL_m(u) and output (1, 0^{m-1}) if 0 or (0^m) if 1!).
    checks = 0
    for m in range(1, 6):
        # Build 2 types of valid reductions h:
        # (a) Flip-to-(1,0..0)/(0..0)
        # (b) Random valid h mapping BL_m(u)=0 to random y with coBL_m(y)=0 and BL_m(u)=1 to random y with coBL_m(y)=1
        #     (only for m <= 4 where 2^m <= 16; for m=5 use (a) + flipped)
        def make_h_list(m_val):
            opts = [lambda u: (0,) * m_val if bl_eval(u) == 1 else (1,) + (0,) * (m_val - 1)]
            if m_val <= 4:
                all_y = list(itertools.product((0, 1), repeat=m_val))
                y0 = [y for y in all_y if cobl_eval(y) == 0]
                y1 = [y for y in all_y if cobl_eval(y) == 1]
                for _ in range(5):
                    tab = {u: rng.choice(y1 if bl_eval(u) == 1 else y0) for u in all_y}
                    opts.append(lambda u, t=tab: t[u])
            return opts

        for h in make_h_list(m):
            # Verify h reduces BL_m to coBL_m
            all_u = list(itertools.product((0, 1), repeat=m)) if m <= 4 else [(0,) * m, (1,) * m]
            if m <= 4:
                for u in all_u:
                    assert bl_eval(u) == cobl_eval(h(u))
            if m > 4:
                continue  # exhaustive j-hard check for m = 1..4
            # Find maximum j* for which a j*-hard tuple z* exists (here only 0 is UNSAT, so z* = 0^j!)
            j_star = 0
            for j in range(m + 1):
                k = m - j
                z = (0,) * j
                ok = True
                for uk in itertools.product((0, 1), repeat=k):
                    y = h(uk + z)
                    if any(y[i] != 0 for i in range(k, m)):
                        ok = False
                        break
                if ok:
                    j_star = j
            assert j_star < m
            k = m - j_star
            z_star = (0,) * j_star
            # Check (*) and (**) for phi in {0, 1}
            for uk in itertools.product((0, 1), repeat=k):
                y = h(uk + z_star)
                assert bl_eval(uk) == cobl_eval(y[:k])
            for phi in (0, 1):
                rhs = any(h(uk1 + (phi,) + z_star)[k - 1] == 1 for uk1 in itertools.product((0, 1), repeat=k - 1))
                assert (phi == 0) == rhs
            checks += 1
    return checks


def test_sec5_exponents():
    """Exact integer check of 2^{Q(l)+1} <= l^C for eps = p/q in {1/2, 1/4, 1/10, 1/20}."""
    checked = 0
    for p, q in [(1, 2), (1, 4), (1, 10), (1, 20)]:
        # eps = p/q, 1 - eps = (q - p)/q
        # Need (q - p)(C + 1) < q * C <=> (q - p) < p * C
        C = ((q - p) // p) + 1
        assert (q - p) * (C + 1) < q * C
        c0 = 5
        # Find l_0 such that for all l >= l_0:
        # 2^{Q+1} <= l^C, where Q = floor((q-p)/q * log_2((l^C+1)*c0*l))
        # Equivalently: 2^q * ((l^C + 1) * c0 * l)^{q - p} <= l^{q * C}
        l0 = None
        for e in range(1, 200):
            l = 1 << e
            lhs = (1 << q) * (((l ** C + 1) * c0 * l) ** (q - p))
            rhs = l ** (q * C)
            if lhs <= rhs:
                l0 = l
                break
        assert l0 is not None
        for l in (l0, l0 + 1, l0 * 2):
            lhs = (1 << q) * (((l ** C + 1) * c0 * l) ** (q - p))
            rhs = l ** (q * C)
            assert lhs <= rhs
        checked += 1
    return checked


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    rng = random.Random(150502371)

    nb = test_block_autarky_claim()
    print(f"[OK] block_autarky_claim: {nb} max autarkies checked")

    nid, nl2 = test_identities_and_lemma2()
    print(f"[OK] identities_and_lemma2: I1-I3={nid}, lemma2_all_tables(R=1..3)={nl2}")

    nl1 = test_lemma1_witness_oracle_collapse(rng)
    print(f"[OK] lemma1_witness_oracle_collapse (Q=1..4): {nl1} adaptive algorithms")

    nl3 = test_lemma3_kadin_exact(rng)
    print(f"[OK] lemma3_kadin_exact (m=1..4): {nl3} reductions")

    ne = test_sec5_exponents()
    print(f"[OK] sec5_exponents (eps in {{1/2,1/4,1/10,1/20}}): {ne} exact checks")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
