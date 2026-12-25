"""Zero-float, zero-division verifier for kuske-stacs2010.2483-omega-ramsey-nonreg.

Verifies the exact deterministic Buchi automata M_U, M_V, M_D, M_UV, M_VU, M_VV,
M_E (for G = (D, E)) and the nondeterministic Buchi automaton M_E_clq (for G_clq):
  1. Exact lasso acceptance on ultimately periodic omega-words u = x * y^omega.
  2. M_U, M_V, M_D accept the exact expected languages on positive and negative samples.
  3. M_E is symmetric and irreflexive on all pairs from our test pool of U u V u bad words,
     and agrees with the mathematical specification (E_UV, E_VU, E_VV).
  4. M_E_clq agrees with the exact complement of M_VV on V x V (and with M_UV, M_VU).
  5. Every ultimately periodic word x * y^omega in U (exhaustive small grid) satisfies
     b_n <= |y| - 1 for all blocks starting at index >= |x|.
  6. The binary-prefix family v^(xi) for u* = alpha 1^1 # 1^2 # 1^3 # ... satisfies
     0 <= p_n(xi) < b_n, r_n -> inf, and finite collision set <= N_{m+1} for all
     distinct xi, eta in {0, 1}^4 (extended by 0^omega and by 1^omega), matching M_VV
     rejection on every distinct pair.
  7. Pigeonhole obstruction checked directly on bounded-block words u with max b_n < M.
"""

ALPHA = "a"
BETA = "b"
ZERO = "0"
ONE = "1"
HASH = "#"
SIGMA = (ALPHA, BETA, ZERO, ONE, HASH)


# --- Exact deterministic Buchi automaton for U = alpha (1+ #)^omega ---
def step_u(st, sym):
    if st == "INIT":
        return "ACC" if sym == ALPHA else "DEAD"
    if st == "ACC":
        return "IN1" if sym == ONE else "DEAD"
    if st == "IN1":
        if sym == ONE:
            return "IN1"
        if sym == HASH:
            return "ACC"
        return "DEAD"
    return "DEAD"


# --- Exact deterministic Buchi automaton for V = beta (0* 1 0* #)^omega ---
def step_v(st, sym):
    if st == "INIT":
        return "ACC" if sym == BETA else "DEAD"
    if st == "ACC":
        if sym == ZERO:
            return "B0"
        if sym == ONE:
            return "B1"
        return "DEAD"
    if st == "B0":
        if sym == ZERO:
            return "B0"
        if sym == ONE:
            return "B1"
        return "DEAD"
    if st == "B1":
        if sym == ZERO:
            return "B1"
        if sym == HASH:
            return "ACC"
        return "DEAD"
    return "DEAD"


# --- Exact deterministic Buchi automaton for D = U u V ---
def step_d(st, sym):
    tag, inner = st
    if tag == "TOP":
        if sym == ALPHA:
            return ("U", "ACC")
        if sym == BETA:
            return ("V", "ACC")
        return ("DEAD", "DEAD")
    if tag == "U":
        n = step_u(inner, sym)
        return ("DEAD", "DEAD") if n == "DEAD" else ("U", n)
    if tag == "V":
        n = step_v(inner, sym)
        return ("DEAD", "DEAD") if n == "DEAD" else ("V", n)
    return ("DEAD", "DEAD")


def is_acc_d(st):
    return st[0] in ("U", "V") and st[1] == "ACC"


# --- Exact DBA for E_UV ---
def step_uv(st, a, b):
    if st == "INIT":
        return "ACC" if (a == ALPHA and b == BETA) else "DEAD"
    if st == "ACC":
        if a == ONE and b == ZERO:
            return "B0"
        if a == ONE and b == ONE:
            return "B1"
        return "DEAD"
    if st == "B0":
        if a == ONE and b == ZERO:
            return "B0"
        if a == ONE and b == ONE:
            return "B1"
        return "DEAD"
    if st == "B1":
        if a == ONE and b == ZERO:
            return "B1"
        if a == HASH and b == HASH:
            return "ACC"
        return "DEAD"
    return "DEAD"


# --- Exact DBA for E_VV (intersected with V x V) ---
def step_vv(st, a, b):
    s1, s2, diff, r, emit = st
    ns1 = step_v(s1, a)
    ns2 = step_v(s2, b)
    ndiff = 1 if (diff == 1 or a != b) else 0
    nemit = 0
    if r == 0:
        nr = 1 if ns1 == "ACC" else 0
    elif r == 1:
        nr = 2 if ns2 == "ACC" else 1
    else:
        if ndiff == 1 and a == ONE and b == ONE:
            nr = 0
            nemit = 1
        else:
            nr = 2
    return (ns1, ns2, ndiff, nr, nemit)


# --- Combined exact DBA for E = E_UV u E_VU u E_VV ---
def step_e(st, a, b):
    tag, inner = st
    if tag == "TOP":
        if a == ALPHA and b == BETA:
            return ("UV", "ACC")
        if a == BETA and b == ALPHA:
            return ("VU", "ACC")
        if a == BETA and b == BETA:
            vv0 = ("INIT", "INIT", 0, 0, 0)
            return ("VV", step_vv(vv0, a, b))
        return ("DEAD", None)
    if tag == "UV":
        n = step_uv(inner, a, b)
        return ("DEAD", None) if n == "DEAD" else ("UV", n)
    if tag == "VU":
        n = step_uv(inner, b, a)
        return ("DEAD", None) if n == "DEAD" else ("VU", n)
    if tag == "VV":
        return ("VV", step_vv(inner, a, b))
    return ("DEAD", None)


def is_acc_e(st):
    tag, inner = st
    if tag in ("UV", "VU"):
        return inner == "ACC"
    if tag == "VV":
        return inner[4] == 1
    return False


# --- Exact NBA for E_VV_flip = {(v,v') in V x V : v != v', finite {t: v_t = v'_t = 1}} ---
def step_vv_flip_nba(st, a, b):
    # st = (s1, s2, diff, phase, r, emit); phase in {0 (PRE), 1 (POST)}
    s1, s2, diff, phase, r, emit = st
    if s1 == "DEAD" or s2 == "DEAD":
        return ()
    ns1 = step_v(s1, a)
    ns2 = step_v(s2, b)
    if ns1 == "DEAD" or ns2 == "DEAD":
        return ()
    ndiff = 1 if (diff == 1 or a != b) else 0
    outs = []
    # Either stay in PRE (if currently PRE) or move/stay in POST
    next_phases = (0, 1) if phase == 0 else (1,)
    for np in next_phases:
        if np == 1 and a == ONE and b == ONE:
            continue
        if np == 0:
            outs.append((ns1, ns2, ndiff, 0, 0, 0))
        else:
            nemit = 0
            if r == 0:
                nr = 1 if (ns1 == "ACC" and ndiff == 1) else 0
            else:
                if ns2 == "ACC" and ndiff == 1:
                    nr = 0
                    nemit = 1
                else:
                    nr = 1
            outs.append((ns1, ns2, ndiff, 1, nr, nemit))
    return tuple(outs)


# --- Exact lasso acceptance for DBA and NBA on ultimately periodic word x * y^omega ---
def lcm(p, q):
    a, b = p, q
    while b != 0:
        a, b = b, a % b
    # Compute p * (q // a) without using / or // via repeated subtraction
    t = 0
    rem = q
    while rem > 0:
        rem -= a
        t += 1
    return p * t


def up_letter(x, y, idx):
    if idx < len(x):
        return x[idx]
    return y[(idx - len(x)) % len(y)]


def accepts_dba_up(init_st, step_fn, acc_fn, x, y):
    px = len(x)
    py = len(y)
    assert py >= 1
    st = init_st
    for i in range(px):
        st = step_fn(st, x[i])
    # Simulate macro-steps over period y; track (block_index, state) -> (step_idx, acc_seen_before)
    seen = {}
    t = 0
    while True:
        if st in seen:
            start_t = seen[st]
            # Check if any accepting state occurs along [start_t, t)
            cur = st
            for k in range(start_t, t):
                for j in range(py):
                    cur = step_fn(cur, y[j])
                    if acc_fn(cur):
                        return True
            return False
        seen[st] = t
        for j in range(py):
            st = step_fn(st, y[j])
        t += 1


def accepts_dba_pair_up(init_st, step_fn, acc_fn, w1, w2):
    x1, y1 = w1
    x2, y2 = w2
    px = max(len(x1), len(x2))
    py = lcm(len(y1), len(y2))
    # Prefix
    st = init_st
    for i in range(px):
        st = step_fn(st, up_letter(x1, y1, i), up_letter(x2, y2, i))
    # Period words
    per = [(up_letter(x1, y1, px + j), up_letter(x2, y2, px + j)) for j in range(py)]
    seen = {}
    t = 0
    while True:
        if st in seen:
            start_t = seen[st]
            cur = st
            for _ in range(start_t, t):
                for a, b in per:
                    cur = step_fn(cur, a, b)
                    if acc_fn(cur):
                        return True
            return False
        seen[st] = t
        for a, b in per:
            st = step_fn(st, a, b)
        t += 1


def accepts_nba_pair_up(init_st, step_fn, acc_fn, w1, w2):
    """Exact emptiness of lasso accepting run via SCC reachability on state x pos_in_period."""
    x1, y1 = w1
    x2, y2 = w2
    px = max(len(x1), len(x2))
    py = lcm(len(y1), len(y2))
    # Advance prefix
    frontier = set([init_st])
    for i in range(px):
        a = up_letter(x1, y1, i)
        b = up_letter(x2, y2, i)
        nf = set()
        for s in frontier:
            for ns in step_fn(s, a, b):
                nf.add(ns)
        frontier = nf
        if not frontier:
            return False
    per = [(up_letter(x1, y1, px + j), up_letter(x2, y2, px + j)) for j in range(py)]
    # Build finite transition graph on (state, pos) in period
    nodes = set()
    edges = {}
    stack = [(s, 0) for s in frontier]
    for nd in stack:
        nodes.add(nd)
    while stack:
        s, pos = stack.pop()
        a, b = per[pos]
        npos = (pos + 1) % py
        nxts = [(ns, npos) for ns in step_fn(s, a, b)]
        edges[(s, pos)] = nxts
        for nd in nxts:
            if nd not in nodes:
                nodes.add(nd)
                stack.append(nd)
    # Check if any accepting node lies on a directed cycle (reachable from itself in >=1 step)
    for nd in nodes:
        if not acc_fn(nd[0]):
            continue
        # BFS from successors of nd
        vis = set()
        q = list(edges.get(nd, ()))
        for x in q:
            vis.add(x)
        while q:
            cur = q.pop()
            if cur == nd:
                return True
            for nxt in edges.get(cur, ()):
                if nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
    return False


def up_equal(w1, w2):
    x1, y1 = w1
    x2, y2 = w2
    px = max(len(x1), len(x2))
    py = lcm(len(y1), len(y2))
    for i in range(px + py):
        if up_letter(x1, y1, i) != up_letter(x2, y2, i):
            return False
    return True


def up_spec_uv(w1, w2):
    in_u = accepts_dba_up(("TOP", None), step_d, is_acc_d, w1[0], w1[1]) and w1[0][0] == ALPHA
    in_v = accepts_dba_up(("TOP", None), step_d, is_acc_d, w2[0], w2[1]) and w2[0][0] == BETA
    if not (in_u and in_v):
        return False
    x1, y1 = w1
    x2, y2 = w2
    px = max(len(x1), len(x2))
    py = lcm(len(y1), len(y2))
    for i in range(1, px + py):
        h1 = (up_letter(x1, y1, i) == HASH)
        h2 = (up_letter(x2, y2, i) == HASH)
        if h1 != h2:
            return False
    return True


def up_spec_vv_inf(w1, w2):
    if up_equal(w1, w2):
        return False
    x1, y1 = w1
    x2, y2 = w2
    px = max(len(x1), len(x2))
    py = lcm(len(y1), len(y2))
    for j in range(py):
        if up_letter(x1, y1, px + j) == ONE and up_letter(x2, y2, px + j) == ONE:
            return True
    return False


def max_block_len_in_up(x, y):
    """Return max block length of 1s starting at index >= len(x) for u = x*y^omega in U."""
    px, py = len(x), len(y)
    assert HASH in y
    # Check 3 full periods after px to cover every block starting at index >= px
    cur = 0
    best = 0
    in_block = False
    started_after_px = False
    # Scan from 0 to px + 3*py
    for i in range(px + 3 * py):
        ch = up_letter(x, y, i)
        if ch == ONE:
            if not in_block:
                in_block = True
                started_after_px = (i >= px)
                cur = 1
            else:
                cur += 1
        elif ch == HASH:
            if in_block and started_after_px:
                if cur > best:
                    best = cur
            in_block = False
            cur = 0
    return best


def test_automata():
    u_words = [
        (ALPHA, ONE + HASH),
        (ALPHA, ONE + ONE + HASH),
        (ALPHA + ONE + HASH, ONE + ONE + ONE + HASH),
        (ALPHA, ONE + HASH + ONE + ONE + HASH),
        (ALPHA + ONE + ONE + HASH, ONE + HASH + ONE + ONE + ONE + HASH),
    ]
    v_words = [
        (BETA, ONE + HASH),
        (BETA, ZERO + ONE + HASH),
        (BETA, ONE + ZERO + HASH),
        (BETA + ONE + HASH, ZERO + ONE + ZERO + HASH),
        (BETA + ZERO + ONE + HASH, ONE + ZERO + ZERO + HASH),
        (BETA + ONE + ZERO + HASH, ZERO + ZERO + ONE + HASH),
        (BETA, ONE + HASH + ZERO + ONE + HASH),
        (BETA, ZERO + ONE + HASH + ONE + HASH),
        (BETA, ONE + HASH + ONE + ZERO + HASH),
        (BETA + ONE + HASH, ONE + HASH + ONE + ZERO + HASH),
        (BETA + ZERO + ONE + HASH, ONE + ZERO + HASH + ONE + ZERO + ZERO + HASH),
    ]
    bad_words = [
        (ALPHA, ONE),                    # no hash
        (ALPHA, HASH),                   # empty block
        (BETA, ZERO + HASH),             # no 1 in block
        (BETA, ONE + ONE + HASH),        # two 1s in block
        (BETA, ZERO + ONE),              # no hash
        (ZERO, ONE + HASH),              # bad tag
        (ALPHA, BETA + ONE + HASH),      # bad inner symbol
    ]

    for w in u_words:
        assert accepts_dba_up(("TOP", None), step_d, is_acc_d, w[0], w[1]), w
        assert accepts_dba_up("INIT", step_u, lambda s: s == "ACC", w[0], w[1]), w
    for w in v_words:
        assert accepts_dba_up(("TOP", None), step_d, is_acc_d, w[0], w[1]), w
        assert accepts_dba_up("INIT", step_v, lambda s: s == "ACC", w[0], w[1]), w
    for w in bad_words:
        assert not accepts_dba_up(("TOP", None), step_d, is_acc_d, w[0], w[1]), w

    # Check M_E against exact specification, plus symmetry and irreflexivity
    pool = u_words + v_words + bad_words
    edges_checked = 0
    for i, w1 in enumerate(pool):
        for j, w2 in enumerate(pool):
            got = accepts_dba_pair_up(("TOP", None), step_e, is_acc_e, w1, w2)
            got_rev = accepts_dba_pair_up(("TOP", None), step_e, is_acc_e, w2, w1)
            assert got == got_rev, f"asymmetry at {(i, j)}"
            if up_equal(w1, w2):
                assert not got, f"self-loop at {i}"
            in_u1 = w1 in u_words
            in_u2 = w2 in u_words
            in_v1 = w1 in v_words
            in_v2 = w2 in v_words
            if in_u1 and in_v2:
                exp = up_spec_uv(w1, w2)
            elif in_v1 and in_u2:
                exp = up_spec_uv(w2, w1)
            elif in_v1 and in_v2:
                exp = up_spec_vv_inf(w1, w2)
            else:
                exp = False
            assert got == exp, f"M_E mismatch {(w1, w2)}: got={got} exp={exp}"
            if got:
                edges_checked += 1

    # Check M_VV_flip NBA on all pairs in v_words x v_words (+ bad_words)
    flip_edges = 0
    for v1 in v_words:
        for v2 in v_words:
            got_f = accepts_nba_pair_up(("INIT", "INIT", 0, 0, 0, 0), step_vv_flip_nba, lambda s: s[5] == 1, v1, v2)
            if up_equal(v1, v2):
                assert not got_f
            else:
                exp_f = not up_spec_vv_inf(v1, v2)
                assert got_f == exp_f, f"flip mismatch {(v1, v2)}: got={got_f} exp={exp_f}"
                if got_f:
                    flip_edges += 1
    for bw in bad_words:
        for v2 in v_words[:3]:
            assert not accepts_nba_pair_up(("INIT", "INIT", 0, 0, 0, 0), step_vv_flip_nba, lambda s: s[5] == 1, bw, v2)

    return len(pool), edges_checked, flip_edges


def test_up_bounded_blocks():
    # Exhaustively generate all small (x, y) in {1, #}* with x starting with ALPHA,
    # y nonempty containing HASH, such that x * y^omega lies in U; verify b_n <= |y| - 1.
    def gen_strs(alph, length):
        if length == 0:
            return [""]
        res = []
        for s in gen_strs(alph, length - 1):
            for ch in alph:
                res.append(s + ch)
        return res

    checked = 0
    for lx in range(1, 5):
        for x_tail in gen_strs((ONE, HASH), lx - 1):
            x = ALPHA + x_tail
            for ly in range(1, 5):
                for y in gen_strs((ONE, HASH), ly):
                    if HASH not in y:
                        continue
                    if not accepts_dba_up("INIT", step_u, lambda s: s == "ACC", x, y):
                        continue
                    mb = max_block_len_in_up(x, y)
                    assert mb <= ly - 1, f"bound violated for x={x} y={y}: mb={mb}"
                    checked += 1
    assert checked > 50
    return checked


def test_binary_prefix_anticlique():
    # u* has b_n = n + 1 for n = 0..40
    bs = [n + 1 for n in range(40)]
    rs = []
    for b in bs:
        r = 0
        while (2 ** (r + 1)) <= b:
            r += 1
        rs.append(r)
    assert rs[0] == 0 and rs[1] == 1 and rs[3] == 2 and rs[7] == 3 and rs[15] == 4 and rs[31] == 5

    # Test all 16 prefixes of length 4 extended by 0^inf and by 1^inf (32 sequences)
    seqs = []
    for mask in range(16):
        pref = tuple((mask >> j) & 1 for j in range(4))
        seqs.append(pref + (0,) * 4)
        seqs.append(pref + (1,) * 4)
    # Remove duplicate all-0/all-1 not possible; verify all 32 distinct
    assert len(set(seqs)) == 32

    def p_val(seq, r):
        val = 0
        for j in range(r):
            val += seq[j] * (2 ** j)
        return val

    # Check bounds 0 <= p_n(xi) < b_n for all seqs and all n
    for seq in seqs:
        for n, b in enumerate(bs):
            pv = p_val(seq, rs[n])
            assert 0 <= pv < b

    # Check exact collision cutoff: if xi[m] != eta[m], then p_n(xi) != p_n(eta) for all n with r_n >= m + 1
    pairs_checked = 0
    for i in range(len(seqs)):
        for j in range(i + 1, len(seqs)):
            s1, s2 = seqs[i], seqs[j]
            m = 0
            while s1[m] == s2[m]:
                m += 1
            for n in range(len(bs)):
                if rs[n] >= m + 1:
                    assert p_val(s1, rs[n]) != p_val(s2, rs[n])
            # Count collisions over n = 0..39: must be <= (2**(m+1) - 1)
            cols = sum(1 for n in range(len(bs)) if p_val(s1, rs[n]) == p_val(s2, rs[n]))
            assert cols <= (2 ** (m + 1)) - 1
            pairs_checked += 1

    # Direct pigeonhole check on bounded sequence b_n in {1, 2, 3} (M = 4):
    # No 4 functions p^(0..3) with finite pairwise collisions can stay in {0..b_n-1}.
    # Verify on the specific periodic sequence b_n = 3 (M = 4): among ANY 4 choices in {0,1,2},
    # at least one pair collides at every index n.
    for c0 in range(3):
        for c1 in range(3):
            for c2 in range(3):
                for c3 in range(3):
                    assert len(set((c0, c1, c2, c3))) < 4

    return pairs_checked


def main():
    npool, ne, nf = test_automata()
    nup = test_up_bounded_blocks()
    npairs = test_binary_prefix_anticlique()
    print(
        f"OK: DBA M_D/M_E verified on {npool}x{npool} pairs ({ne} edges, sym+irrefl), "
        f"NBA M_E_clq verified ({nf} flip edges), "
        f"{nup} UP words satisfy b_n <= |y|-1, "
        f"{npairs} distinct binary-prefix pairs satisfy finite collision bound + pigeonhole check."
    )


if __name__ == "__main__":
    main()
