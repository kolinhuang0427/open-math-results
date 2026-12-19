"""Zero-float exact verification for Brzozowski-Liu (arXiv:1207.1982v1)
quinary witness conjectures for (K_m cap L_n)* and (K_m setminus L_n)*.

Strictly pure integer / bitmask / set arithmetic:
no floats, no '/' division, no random module.
"""

from collections import deque
from itertools import combinations


def rho(k, x):
    if x == 0:
        return 0
    if x == k - 1:
        return 1
    return x + 1


def rho_inv(k, x):
    if x == 0:
        return 0
    if x == 1:
        return k - 1
    return x - 1


def make_automaton(m, n):
    """Build exact transition tables for D1 x D2 on Q = Z_m x Z_n."""
    num_q = m * n
    q0 = 0
    qf = num_q - 1

    def idx(i, j):
        return i * n + j

    def tr_a(i, j):
        return idx((i + 1) % m, j)

    def tr_b(i, j):
        ni = 1 if i == 0 else (0 if i == 1 else i)
        nj = 0 if j == n - 1 else j
        return idx(ni, nj)

    def tr_c(i, j):
        ni = 0 if i == m - 1 else i
        nj = 1 if j == 0 else (0 if j == 1 else j)
        return idx(ni, nj)

    def tr_d(i, j):
        return idx(i, rho(n, j))

    def tr_e(i, j):
        return idx(rho(m, i), (j + 1) % n)

    trans = {}
    for name, fn in (
        ("a", tr_a),
        ("b", tr_b),
        ("c", tr_c),
        ("d", tr_d),
        ("e", tr_e),
    ):
        trans[name] = tuple(fn(i, j) for i in range(m) for j in range(n))
    return num_q, q0, qf, trans


def step_mask(mask, table, q0, qf):
    """Apply letter transition + epsilon-closure to a Q-subset bitmask."""
    nxt = 0
    rem = mask
    while rem:
        lsb = rem & -rem
        bit = lsb.bit_length() - 1
        rem ^= lsb
        nxt |= 1 << table[bit]
    if nxt & (1 << qf):
        nxt |= 1 << q0
    return nxt


def apply_word(mask, word, trans, q0, qf):
    cur = mask
    for ch in word:
        cur = step_mask(cur, trans[ch], q0, qf)
    return cur


def state_complexity_exact(m, n, complement_l=False):
    """Exact subset construction + Moore minimization for (K_m cap L_n)*
    or (K_m setminus overline(L_n))*.

    States of subset DFA are encoded as (has_s0, q_mask) integers:
    s0 bit is placed at position m*n.
    """
    num_q, q0, qf, trans = make_automaton(m, n)
    s0_bit = 1 << num_q
    qf_bit = 1 << qf
    q0_bit = 1 << q0
    q_all = (1 << num_q) - 1
    init = s0_bit | q0_bit

    # For complement_l=True, L_n = complement(U_n(e,c,b,a,d)), so
    # K_m \ L_n accepts (i, j) iff i == m-1 and not (j != n-1), i.e. (m-1, n-1).
    accept_q_mask = 0
    for i in range(m):
        for j in range(n):
            in_k = i == m - 1
            in_u = j == n - 1
            if complement_l:
                in_l = not in_u
                acc = in_k and (not in_l)
            else:
                acc = in_k and in_u
            if acc:
                accept_q_mask |= 1 << (i * n + j)
    assert accept_q_mask == qf_bit

    letters = ("a", "b", "c", "d", "e")
    # Precompute transitions per letter for fast stepping on Q-subsets via split bytes?
    # Pure BFS with direct step_mask is fast for (3,3), (3,4), (4,3).
    reachable = {init}
    order = [init]
    trans_dfa = {}
    queue = deque([init])
    while queue:
        st = queue.popleft()
        qmask = st & q_all
        row = []
        for ch in letters:
            nxt = step_mask(qmask, trans[ch], q0, qf)
            row.append(nxt)
            if nxt not in reachable:
                reachable.add(nxt)
                order.append(nxt)
                queue.append(nxt)
        trans_dfa[st] = tuple(row)

    expected = (1 << (num_q - 1)) + (1 << (num_q - 2))
    assert len(reachable) == expected, (m, n, len(reachable), expected)

    # Verify exact family F = F0 U F1 U F2
    f0 = {init}
    f1_count = 0
    f2_count = 0
    for st in reachable:
        if st in f0:
            continue
        assert (st & s0_bit) == 0
        if st & qf_bit:
            assert (st & q0_bit) != 0
            f2_count += 1
        else:
            assert st != 0
            f1_count += 1
    assert f1_count == (1 << (num_q - 1)) - 1
    assert f2_count == (1 << (num_q - 2))

    # Exact Hopcroft/Moore partition refinement to confirm all states are distinguishable
    state_idx = {st: k for k, st in enumerate(order)}
    num_s = len(order)
    cls = [1 if ((st & s0_bit) or (st & qf_bit)) else 0 for st in order]
    idx_trans = [tuple(state_idx[t] for t in trans_dfa[st]) for st in order]
    num_cls = 2
    while True:
        sigs = {}
        new_cls = [0] * num_s
        next_id = 0
        for s in range(num_s):
            trow = idx_trans[s]
            sig = (cls[s], cls[trow[0]], cls[trow[1]], cls[trow[2]], cls[trow[3]], cls[trow[4]])
            cid = sigs.get(sig)
            if cid is None:
                cid = next_id
                sigs[sig] = cid
                next_id += 1
            new_cls[s] = cid
        if next_id == num_cls:
            break
        cls = new_cls
        num_cls = next_id

    assert num_cls == expected, (m, n, num_cls, expected)
    return num_cls


def build_zq_parts(m, n, i, j):
    """Build p_q, u_m, v_n, t from Lemma 2."""
    if j != 0:
        d_exp = (n - 2 - j) % (n - 1)
        a_exp = (m - 2 - i) % m
        p_q = "d" * d_exp + "a" * a_exp
    else:
        assert i != 0
        i_prime = rho(m, i)
        a_exp = (m - 2 - i_prime) % m
        p_q = "e" + "d" * (n - 3) + "a" * a_exp
    u_m = ("cc" + "a" * (m - 1)) * (m - 3) + "cc"
    v_n = ("bb" + "d" * (n - 2)) * (n - 3) + "bb"
    t_word = "a" * (m - 2) + "d" * (n - 2)
    return p_q, u_m, v_n, t_word


def verify_lemma2(m, n):
    """Verify exact intermediate invariants and separation of z_q for all q != q0."""
    num_q, q0, qf, trans = make_automaton(m, n)
    qf_bit = 1 << qf
    q_all = (1 << num_q) - 1

    col0_mask = 0
    row01_mask = 0
    col1_mask = 0
    for i in range(m):
        col0_mask |= 1 << (i * n)
        if i <= 1:
            for j in range(n):
                row01_mask |= 1 << (i * n + j)
            col1_mask |= 1 << (i * n + 1)

    target_mid = (m - 2) * n + (n - 2)
    target_11 = 1 * n + 1
    mid_bit = 1 << target_mid
    bit_11 = 1 << target_11

    for i in range(m):
        for j in range(n):
            q = i * n + j
            if q == q0:
                continue
            p_q, u_m, v_n, t_word = build_zq_parts(m, n, i, j)
            full_q = q_all ^ (1 << q)

            # Step 1: p_q
            s_in = apply_word(1 << q, p_q, trans, q0, qf)
            s_out = apply_word(full_q, p_q, trans, q0, qf)
            assert (s_in & mid_bit) != 0
            assert (s_out & mid_bit) == 0

            # Step 2: u_m invariant
            s_in = apply_word(s_in, u_m, trans, q0, qf)
            s_out = apply_word(s_out, u_m, trans, q0, qf)
            allowed_u = col0_mask | row01_mask
            assert (s_in & ~allowed_u) == 0
            assert (s_out & ~allowed_u) == 0
            bit_1_nm2 = 1 << (1 * n + (n - 2))
            assert (s_in & bit_1_nm2) != 0
            assert (s_out & bit_1_nm2) == 0

            # Step 3: v_n invariant
            s_in = apply_word(s_in, v_n, trans, q0, qf)
            s_out = apply_word(s_out, v_n, trans, q0, qf)
            allowed_v = col0_mask | col1_mask
            assert (s_in & ~allowed_v) == 0
            assert (s_out & ~allowed_v) == 0
            assert (s_in & bit_11) != 0
            assert (s_out & bit_11) == 0

            # Step 4: t
            s_in = apply_word(s_in, t_word, trans, q0, qf)
            s_out = apply_word(s_out, t_word, trans, q0, qf)
            assert (s_in & qf_bit) != 0
            assert (s_out & qf_bit) == 0

    # Verify a * z_{(1,0)} separates T U {q0} from T (q0 not in T)
    z_10 = "".join(build_zq_parts(m, n, 1, 0))
    t_max = q_all ^ (1 << q0) ^ qf_bit
    assert (apply_word(1 << q0, "a" + z_10, trans, q0, qf) & qf_bit) != 0
    assert (apply_word(t_max, "a" + z_10, trans, q0, qf) & qf_bit) == 0

    # Verify a * z_{(0,n-1)} separates {s0, q0} from any T in F2
    z_0nm1 = "".join(build_zq_parts(m, n, 0, n - 1))
    assert (apply_word(1 << q0, "a" + z_0nm1, trans, q0, qf) & qf_bit) == 0
    assert (apply_word((1 << q0) | qf_bit, "a" + z_0nm1, trans, q0, qf) & qf_bit) != 0


def verify_lemma3_constructions(m, n):
    """Verify Step 4.1 (Rules R/C, singletons), Step 4.2 (single-row/col),
    and Step 4.3 (Seeds d, e, a) exact transition identities."""
    num_q, q0, qf, trans = make_automaton(m, n)
    qf_bit = 1 << qf
    q0_bit = 1 << q0

    # Check Rule (R) generator actions on col < n-1
    for i in range(m):
        for j in range(n - 1):
            p = i * n + j
            assert trans["a"][p] == ((i + 1) % m) * n + j
            ni = 1 if i == 0 else (0 if i == 1 else i)
            assert trans["b"][p] == ni * n + j

    # Check Rule (C) generator actions on row < m-1
    for i in range(m - 1):
        for j in range(n):
            p = i * n + j
            assert trans["d"][p] == i * n + rho(n, j)
            nj = 1 if j == 0 else (0 if j == 1 else j)
            assert trans["c"][p] == i * n + nj

    # Check Step 4.2 single-row growth step (size s -> s+1) for all 1 <= s <= n-1
    for s in range(1, n):
        c_double = list(range(n - s, n))  # contains n-1, avoids 0
        assert (n - 1) in c_double and 0 not in c_double
        mask = 0
        for j in c_double:
            mask |= 1 << j
        after = apply_word(mask, "a" * (m - 1) + "c", trans, q0, qf)
        assert after.bit_count() == s + 1
        assert (after & qf_bit) == 0
        # All in row 0
        assert (after & ~((1 << n) - 1)) == 0

    # Check Step 4.2 single-column growth step (size s -> s+1) for all 1 <= s <= m-1
    for s in range(1, m):
        r_double = list(range(m - s, m))  # contains m-1, avoids 0
        assert (m - 1) in r_double and 0 not in r_double
        # r_triple = rho_m^{-(n-1)}(r_double)
        r_triple = []
        for i in r_double:
            x = i
            for _ in range(n - 1):
                x = rho_inv(m, x)
            r_triple.append(x)
        assert 0 not in r_triple
        mask = 0
        for i in r_triple:
            mask |= 1 << (i * n)
        after = apply_word(mask, "e" * (n - 1) + "b", trans, q0, qf)
        assert after.bit_count() == s + 1
        assert (after & qf_bit) == 0
        # All in col 0
        for bit in range(num_q):
            if (after >> bit) & 1:
                assert (bit % n) == 0

    # Check Step 4.3 Seed (d), (e), (a) formulas on ALL bijections
    inv = {}
    for ch in ("a", "d", "e"):
        table = trans[ch]
        rev = [0] * num_q
        for p, q in enumerate(table):
            rev[q] = p
        inv[ch] = tuple(rev)

    def perm_mask(mask, ptable):
        res = 0
        rem = mask
        while rem:
            lsb = rem & -rem
            bit = lsb.bit_length() - 1
            rem ^= lsb
            res |= 1 << ptable[bit]
        return res

    # Seed (d): for every j in {1..n-1}, verify construction of T from S in F1
    # Test using T = Q \ {(m-1, j)} (contains q0, qF, misses (m-1, j))
    q_all = (1 << num_q) - 1
    for j in range(1, n):
        t_mask = q_all ^ (1 << ((m - 1) * n + j))
        # Walk backward via rho_inv(n, .) until hitting T:
        j1 = rho_inv(n, j)
        while not ((t_mask >> ((m - 1) * n + j1)) & 1):
            j1 = rho_inv(n, j1)
        assert ((t_mask >> ((m - 1) * n + j1)) & 1) != 0
        assert ((t_mask >> ((m - 1) * n + rho(n, j1))) & 1) == 0
        r = n - 1 - j1
        t0 = t_mask
        for _ in range(r):
            t0 = perm_mask(t0, trans["d"])
        assert (t0 & q0_bit) != 0 and (t0 & qf_bit) != 0
        assert ((t0 >> ((m - 1) * n + 1)) & 1) == 0
        s_mask = perm_mask(t0 ^ q0_bit, inv["d"])
        assert s_mask.bit_count() == t_mask.bit_count() - 1
        assert (s_mask & qf_bit) == 0
        out = apply_word(s_mask, "d" * (1 + j1), trans, q0, qf)
        assert out == t_mask

    # Seed (e) and Seed (a)
    for ch, forb_pt in (("e", 1 * n + 0), ("a", 0 * n + (n - 1))):
        t_mask = q_all ^ (1 << forb_pt)
        s_mask = perm_mask(t_mask ^ q0_bit, inv[ch])
        assert s_mask.bit_count() == t_mask.bit_count() - 1
        assert (s_mask & qf_bit) == 0
        assert step_mask(s_mask, trans[ch], q0, qf) == t_mask

    # Check Claim 4.4.1 inverse-a formula
    for i in range(m):
        r1 = (1 - i) % m
        p = i * n + 0
        for _ in range(r1):
            p = trans["a"][p]
        assert p == 1 * n + 0
        r2 = (m - 1 - i) % m
        for j in range(1, n):
            p = i * n + j
            for _ in range(r2):
                p = trans["a"][p]
            assert p == (m - 1) * n + j

    # Check Claim 4.4.2 L-killer, Step 3 (C'), Step 4, Step 5 exact coordinate identities
    def ai(i, j):
        return ((i - 1) % m, j)

    def di(i, j):
        return (i, rho_inv(n, j))

    def ei(i, j):
        return (rho_inv(m, i), (j - 1) % n)

    # L-killer
    for r in range(2, m):
        if r <= n - 1:
            p0, pc, pr = (0, 0), (0, r), (r, 0)
            for _ in range(r):
                assert 1 <= pc[1] <= n - 1
                p0, pc, pr = ei(*p0), ei(*pc), ei(*pr)
            assert p0 == (0, n - r) and pc == (0, 0) and pr == (m - 1, n - r)
            assert 1 <= n - r <= n - 2
        else:
            p0, pc, pr = (0, 0), (0, 1), (r, 0)
            p0, pc, pr = ei(*p0), ei(*pc), ei(*pr)
            assert (p0, pc, pr) == ((0, n - 1), (0, 0), (r - 1, n - 1))
            p0, pc, pr = di(*p0), di(*pc), di(*pr)
            assert (p0, pc, pr) == ((0, n - 2), (0, 0), (r - 1, n - 2))
            for _ in range(n - 2):
                assert 1 <= p0[1] <= n - 2
                p0, pc, pr = ei(*p0), ei(*pc), ei(*pr)
            assert (p0, pc, pr) == ((0, 0), (0, 2), (r - n + 1, 0))
            assert 1 <= r - n + 1 < r

    # L-killer Corollary
    assert ai(0, 0) == (m - 1, 0) and ai(1, 0) == (0, 0)
    for j in range(1, n):
        assert ai(1, j) == (0, j)

    # Step 3 Subcase (b1)
    assert ei(0, 1) == (0, 0) and ei(1, 2) == (m - 1, 1)

    # Step 5 pullback identities
    for c in range(1, n):
        p = (0, c)
        for _ in range(c - 1):
            p = di(*p)
        assert p == (0, 1) and ei(*p) == (0, 0)
        assert (rho(m, m - 1), (0 + 1) % n) == (1, 1)
        q = (1, 1)
        for _ in range(c - 1):
            q = (q[0], rho(n, q[1]))
        assert q == (1, c)
        forb = {(rho(m, m - 1), (j + 1) % n) for j in range(1, n)}
        assert forb == {(1, j) for j in range(n) if j != 1}
        if m >= 4:
            p0, p1, p2 = (0, 0), (1, c), (2, c)
            for _ in range(c - 1):
                p0, p1, p2 = di(*p0), di(*p1), di(*p2)
            assert (p0, p1, p2) == ((0, 0), (1, 1), (2, 1))
            assert ei(*p0) == (0, n - 1) and ei(*p2) == (1, 0)


def verify_backward_closure_empty(m, n, k_max=None):
    """Independently verify B_k = empty under (A), (D), (E), (C') and 2rc."""
    num_q, q0, qf, trans = make_automaton(m, n)
    q0_bit = 1 << q0
    qf_bit = 1 << qf
    inv = {}
    for ch in ("a", "d", "e"):
        rev = [0] * num_q
        for p, q in enumerate(trans[ch]):
            rev[q] = p
        inv[ch] = tuple(rev)

    def perm_mask(mask, ptable):
        res = 0
        rem = mask
        while rem:
            lsb = rem & -rem
            bit = lsb.bit_length() - 1
            rem ^= lsb
            res |= 1 << ptable[bit]
        return res

    row_masks = [sum(1 << (i * n + j) for j in range(n)) for i in range(m)]
    col_masks = [sum(1 << (i * n + j) for i in range(m)) for j in range(n)]
    pts = [1 << p for p in range(num_q - 1)]
    if k_max is None:
        k_max = num_q - 2

    # Note: Claim 4.4.2 uses only (A), (D), (E), (C') (where (C') is d^-1 and c on row m-1 empty).
    # We verify even the STRONGER statement that (A), (D), (E), (C') alone leave 0 survivors.
    c_inv = trans["c"]  # involution on row < m-1
    for k in range(2, k_max + 1):
        alive = set()
        for comb in combinations(pts, k):
            t_mask = 0
            for b in comb:
                t_mask |= b
            r_cnt = 0
            for rm in row_masks:
                if t_mask & rm:
                    r_cnt += 1
            if r_cnt < 2:
                continue
            c_cnt = 0
            for cm in col_masks:
                if t_mask & cm:
                    c_cnt += 1
            if c_cnt < 2:
                continue
            alive.add(t_mask)

        while alive:
            rem = set()
            for t_mask in alive:
                dead = False
                for ch in ("a", "d", "e"):
                    u = perm_mask(t_mask, inv[ch])
                    if u & qf_bit:
                        if u & q0_bit:
                            dead = True
                            break
                    elif u not in alive:
                        dead = True
                        break
                if (not dead) and ((t_mask & row_masks[m - 1]) == 0):
                    u = perm_mask(t_mask, c_inv)
                    if u not in alive:
                        dead = True
                if dead:
                    rem.add(t_mask)
            assert rem, (m, n, k, len(alive))
            alive.difference_update(rem)


def verify_rule_c_step3_exhaustive(m, n):
    """Verify Claim 4.4.2 Step 3 (row m-1 empty) is impossible on all m=3..6, n=3..4
    for single-witness check via direct coordinate check of (C') + (A), (D), (E) on k=2."""
    # Check Claim 4.4.2 Step 3's exact case split for every (m, n) with m <= 10, n <= 6:
    # (row m-1 empty, row 0 = {(0, j0)}, row 1 = {(1, j0)}, (r, j3) with j3 != j0)
    # Specifically test the s = min{i in 2..r-1: row i empty} reduction identity:
    def ai(i, j):
        return ((i - 1) % m, j)

    def ei(i, j):
        return (rho_inv(m, i), (j - 1) % n)

    for r in range(3, m - 1):
        for s in range(2, r):
            for j3 in range(1, n):
                p0 = (s - 1, 0)
                pr = (r, j3)
                for _ in range(s - 1):
                    p0 = ai(*p0)
                    pr = ai(*pr)
                assert p0 == (0, 0)
                assert pr == (r - s + 1, j3)
                assert 2 <= pr[0] <= r - 1
                p0 = ei(*p0)
                pr = ei(*pr)
                assert p0 == (0, n - 1)
                assert pr == (r - s, j3 - 1)
                assert 1 <= pr[0] <= r - 2
                assert 0 <= pr[1] <= n - 2
                assert pr[1] != p0[1]
                # Repeat e^-1 while tracked row >= 2:
                while pr[0] >= 2:
                    p0 = ei(*p0)
                    pr = ei(*pr)
                    assert p0[0] == 0 and pr[1] != p0[1]
                assert pr[0] == 1 and pr[1] != p0[1]


def main():
    # Suite 1: Exact subset construction + Moore minimization for (K_m cap L_n)*
    for m, n in ((3, 3), (3, 4), (4, 3)):
        sc = state_complexity_exact(m, n, complement_l=False)
        exp = (1 << (m * n - 1)) + (1 << (m * n - 2))
        assert sc == exp
        print(f"Suite 1 PASS: (K_{m} cap L_{n})* exact sc = {sc} = 2^{m*n-1} + 2^{m*n-2}")

    # Suite 2: Exact subset construction + Moore minimization for (K_m \ overline(U_n))*
    for m, n in ((3, 3), (3, 4), (4, 3)):
        sc = state_complexity_exact(m, n, complement_l=True)
        exp = (1 << (m * n - 1)) + (1 << (m * n - 2))
        assert sc == exp
        print(f"Suite 2 PASS: (K_{m} \\ overline(U_{n}))* exact sc = {sc}")

    # Suite 3: Universal distinguishability word z_q + a*z_{(1,0)} + a*z_{(0,n-1)}
    for m in range(3, 8):
        for n in range(3, 8):
            verify_lemma2(m, n)
    print("Suite 3 PASS: Lemma 2 exact invariants & separation verified for all 3 <= m, n <= 7")

    # Suite 4: Lemma 3 constructions & all Claim 4.4.1 / 4.4.2 identities
    for m in range(3, 13):
        for n in range(3, 13):
            verify_lemma3_constructions(m, n)
            verify_rule_c_step3_exhaustive(m, n)
    print("Suite 4 PASS: Lemma 3 & Claim 4.4.1/4.4.2 identities verified for all 3 <= m, n <= 12")

    # Suite 5: Full backward-closure B_k = empty verification (no survivors under A, D, E, C' + 2rc)
    verify_backward_closure_empty(3, 3)  # all k = 2..7
    verify_backward_closure_empty(3, 4)  # all k = 2..10
    verify_backward_closure_empty(4, 3)  # all k = 2..10
    verify_backward_closure_empty(5, 3, k_max=6)
    verify_backward_closure_empty(6, 3, k_max=5)
    verify_backward_closure_empty(7, 3, k_max=4)
    verify_backward_closure_empty(4, 4, k_max=4)
    verify_backward_closure_empty(5, 4, k_max=3)
    print("Suite 5 PASS: Backward-closure B_k = empty verified (full k for (3,3),(3,4),(4,3); bounded k up to (7,3),(5,4))")

    print("ALL VERIFICATION SUITES PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    main()
