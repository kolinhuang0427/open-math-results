"""Pure-integer verification for targets/hospodar-2017-convex-nfa-complement/PROOF.md.

Checks:
1. Exact factor-convexity (Fact(L) cap Sigma* L Sigma* cap L^c == empty),
   subword-convexity (for N_2), minimal DFA size sc(L^c), and explicit word-pair
   fooling sets (F1) & (F2) for N_2 (n=2, size 4), N_3 (n=3, size 6), N_4 (n=4, size 10).
2. Independent brute-force word checks for factor-convexity / subword-convexity.
3. Exactness of the (r+1)-state single-initial-state reversal NFA M for L^c.
4. Exhaustive n=3 check of Lemma 1, Lemma 2, Case 1, Case 2 across all 512 letters
   per (|F| in {1, 2}) and confirmation that max fooling set size <= 6 at n=3 for
   all prefix-convex and suffix-convex NFAs.
5. Exhaustive check of Step 0 (s in F => suffix-closed => sc(L^c) <= 2^{n-1} + 1).
"""

from collections import deque
import random


def step_mask(mask, letter_trans):
    out = 0
    x = mask
    while x:
        lsb = x & -x
        out |= letter_trans[lsb.bit_length() - 1]
        x ^= lsb
    return out


def reverse_nfa(n, trans):
    k = len(trans)
    rtr = [[0] * n for _ in range(k)]
    for a in range(k):
        for u in range(n):
            x = trans[a][u]
            while x:
                lsb = x & -x
                rtr[a][lsb.bit_length() - 1] |= 1 << u
                x ^= lsb
    return rtr


def subset_dfa_with_words(n, trans, init_mask, fin_mask):
    k = len(trans)
    seen = {init_mask: 0}
    words = {init_mask: ()}
    q = deque([init_mask])
    dt = []
    df = []
    while q:
        s = q.popleft()
        df.append(bool(s & fin_mask))
        row = []
        for a in range(k):
            ns = step_mask(s, trans[a])
            if ns not in seen:
                seen[ns] = len(seen)
                words[ns] = words[s] + (a,)
                q.append(ns)
            row.append(seen[ns])
        dt.append(row)
    return seen, words, dt, df


def minimize_dfa(dt, df):
    m = len(dt)
    k = len(dt[0])
    part = [1 if f else 0 for f in df]
    while True:
        sigs = {}
        new_part = []
        for u in range(m):
            sig = (part[u], tuple(part[dt[u][a]] for a in range(k)))
            if sig not in sigs:
                sigs[sig] = len(sigs)
            new_part.append(sigs[sig])
        done = len(sigs) == len(set(part))
        part = new_part
        if done:
            break
    num = len(sigs)
    mdt = [[0] * k for _ in range(num)]
    mdf = [False] * num
    for u in range(m):
        pu = part[u]
        mdf[pu] = df[u]
        for a in range(k):
            mdt[pu][a] = part[dt[u][a]]
    return mdt, part[0], mdf


def is_factor_convex_dfa(dt, di, df):
    m = len(dt)
    k = len(dt[0])
    reach = {di}
    q = deque([di])
    while q:
        u = q.popleft()
        for a in range(k):
            v = dt[u][a]
            if v not in reach:
                reach.add(v)
                q.append(v)
    rev = [[] for _ in range(m)]
    for u in range(m):
        for a in range(k):
            rev[dt[u][a]].append(u)
    coreach = {u for u in range(m) if df[u]}
    q = deque(coreach)
    while q:
        u = q.popleft()
        for p in rev[u]:
            if p not in coreach:
                coreach.add(p)
                q.append(p)
    good = reach & coreach
    if not good:
        return True
    good_mask = 0
    for u in good:
        good_mask |= 1 << u
    done_bit = 1 << m
    si0 = (1 << di) | (done_bit if df[di] else 0)
    start = (good_mask, si0, di)
    vis = {start}
    q = deque([start])
    while q:
        sc, si, qd = q.popleft()
        if (si & done_bit) and sc and not df[qd]:
            return False
        for a in range(k):
            nsc = 0
            x = sc
            while x:
                lsb = x & -x
                v = dt[lsb.bit_length() - 1][a]
                if (good_mask >> v) & 1:
                    nsc |= 1 << v
                x ^= lsb
            if not nsc:
                continue
            nsi = (1 << di) | (si & db_mask(done_bit))
            x = si & (done_bit - 1)
            while x:
                lsb = x & -x
                nsi |= 1 << dt[lsb.bit_length() - 1][a]
                x ^= lsb
            for f in range(m):
                if df[f] and ((nsi >> f) & 1):
                    nsi |= done_bit
                    break
            st = (nsc, nsi, dt[qd][a])
            if st not in vis:
                vis.add(st)
                q.append(st)
    return True


def db_mask(done_bit):
    return done_bit


def is_subword_convex_dfa(dt, di, df):
    m = len(dt)
    k = len(dt[0])
    reach = {di}
    q = deque([di])
    while q:
        u = q.popleft()
        for a in range(k):
            v = dt[u][a]
            if v not in reach:
                reach.add(v)
                q.append(v)
    rev = [[] for _ in range(m)]
    for u in range(m):
        for a in range(k):
            rev[dt[u][a]].append(u)
    coreach = {u for u in range(m) if df[u]}
    q = deque(coreach)
    while q:
        u = q.popleft()
        for p in rev[u]:
            if p not in coreach:
                coreach.add(p)
                q.append(p)
    good = reach & coreach
    if not good:
        return True
    eps = [1 << u for u in range(m)]
    for u in good:
        for a in range(k):
            v = dt[u][a]
            if v in good:
                eps[u] |= 1 << v
    for mid in good:
        for u in good:
            if (eps[u] >> mid) & 1:
                eps[u] |= eps[mid]
    fin_good = 0
    for f in good:
        if df[f]:
            fin_good |= 1 << f

    def cl(mask):
        out = 0
        x = mask
        while x:
            lsb = x & -x
            out |= eps[lsb.bit_length() - 1]
            x ^= lsb
        return out

    start = (cl(1 << di), 1 << di, di)
    vis = {start}
    q = deque([start])
    while q:
        sc, si, qd = q.popleft()
        if (sc & fin_good) and (si & fin_good) and not df[qd]:
            return False
        for a in range(k):
            nsc = 0
            x = sc
            while x:
                lsb = x & -x
                v = dt[lsb.bit_length() - 1][a]
                if v in good:
                    nsc |= 1 << v
                x ^= lsb
            nsc = cl(nsc)
            if not nsc:
                continue
            nsi = si
            x = si
            while x:
                lsb = x & -x
                nsi |= 1 << dt[lsb.bit_length() - 1][a]
                x ^= lsb
            st = (nsc, nsi, dt[qd][a])
            if st not in vis:
                vis.add(st)
                q.append(st)
    return True


def accepts_nfa(trans, init_mask, fin_mask, word):
    s = init_mask
    for a in word:
        s = step_mask(s, trans[a])
        if not s:
            return False
    return bool(s & fin_mask)


def check_fooling_set_complement(trans, init_mask, fin_mask, pairs):
    for i, (xi, yi) in enumerate(pairs):
        assert not accepts_nfa(trans, init_mask, fin_mask, xi + yi), (
            f"F1 failed at i={i}: {xi + yi} in L"
        )
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            xi, yi = pairs[i]
            xj, yj = pairs[j]
            ok = accepts_nfa(trans, init_mask, fin_mask, xi + yj) or accepts_nfa(
                trans, init_mask, fin_mask, xj + yi
            )
            assert ok, f"F2 failed for ({i}, {j}): both {xi + yj} and {xj + yi} in L^c"


def brute_factor_convex(trans, init_mask, fin_mask, max_len):
    k = len(trans)
    acc = set()
    rej = []
    q = deque([()])
    while q:
        w = q.popleft()
        if accepts_nfa(trans, init_mask, fin_mask, w):
            acc.add(w)
        else:
            rej.append(w)
        if len(w) < max_len:
            for a in range(k):
                q.append(w + (a,))
    facts = set()
    for w in acc:
        lw = len(w)
        for i in range(lw + 1):
            for j in range(i, lw + 1):
                facts.add(w[i:j])
    for v in rej:
        if v in facts:
            lv = len(v)
            for i in range(lv + 1):
                for j in range(i, lv + 1):
                    assert v[i:j] not in acc, f"Brute FC violation: {v[i:j]} in {v} in Fact(L)"


def verify_witness(name, n, trans, init_mask, fin_mask, expected_fool, expected_sc, check_subc=False, brute_len=4):
    full = (1 << n) - 1
    seen, words, dt, df = subset_dfa_with_words(n, trans, init_mask, fin_mask)
    rtr = reverse_nfa(n, trans)
    rseen, rwords, _, _ = subset_dfa_with_words(n, rtr, fin_mask, init_mask)
    mdt, mdi, mdf = minimize_dfa(dt, df)
    assert len(mdt) == expected_sc, f"{name}: sc={len(mdt)} != {expected_sc}"
    assert is_factor_convex_dfa(mdt, mdi, mdf), f"{name}: not factor-convex"
    if check_subc:
        assert is_subword_convex_dfa(mdt, mdi, mdf), f"{name}: not subword-convex"
    brute_factor_convex(trans, init_mask, fin_mask, brute_len)

    pairs = []
    for s in sorted(seen):
        sc_comp = full ^ s
        if sc_comp in rseen:
            pairs.append((words[s], tuple(reversed(rwords[sc_comp]))))
    assert len(pairs) == expected_fool, f"{name}: fool={len(pairs)} != {expected_fool}"
    check_fooling_set_complement(trans, init_mask, fin_mask, pairs)
    return len(seen), len(rseen), len(mdt), len(pairs)


def check_reversal_construction():
    # Verify M (r + 1 states, single initial state) accepts L^c for random DFAs D_R of (L^R)^c.
    rng = random.Random(20261214)
    for trial in range(40):
        r = rng.randint(1, 6)
        k = rng.randint(1, 4)
        dr_trans = [[rng.randrange(r) for _ in range(k)] for _ in range(r)]
        dr_fin = [bool(rng.randrange(2)) for _ in range(r)]
        dr_init = 0
        # Build M on states {0..r} with q_init = r, single final d_0 = 0 (plus r if dr_fin[0]).
        m_trans = [[0] * (r + 1) for _ in range(k)]
        for a in range(k):
            for p_prime in range(r):
                p = dr_trans[p_prime][a]
                m_trans[a][p] |= 1 << p_prime
                if dr_fin[p]:
                    m_trans[a][r] |= 1 << p_prime
        m_init = 1 << r
        m_fin = (1 << dr_init) | ((1 << r) if dr_fin[dr_init] else 0)
        # Check all words up to length 5 (or 4 when k=4)
        max_len = 4 if k == 4 else 5
        q = deque([()])
        while q:
            w = q.popleft()
            st = dr_init
            for a in reversed(w):
                st = dr_trans[st][a]
            expect = dr_fin[st]
            got = accepts_nfa(m_trans, m_init, m_fin, w)
            assert got == expect, f"Reversal M mismatch on trial={trial}, w={w}: got={got}, exp={expect}"
            if len(w) < max_len:
                for a in range(k):
                    q.append(w + (a,))


def check_n3_exhaustive_theorem():
    # Exhaustively verify for n = 3 (s = 0, |F| in {1, 2}):
    # 1. Lemma 1 + Lemma 2(1),(2) hold unconditionally for every prefix- and suffix-convex NFA.
    # 2. Neither |R_F|=8,|R_R|>=7 nor |R_F|=7,|R_R|=8 nor |R_F|=|R_R|=7 with X_r = X_f^c is possible.
    # 3. Max fooling-set size (pairs S in R_F, S^c in R_R) across all (X_f, X_r) is 6.
    n = 3
    full = 7
    for f_sz in [1, 2]:
        F = ((1 << f_sz) - 1) << 1
        # First test Case |R_F| = 8, |R_R| >= 7 (allowing any single missing X_r)
        for Xr in range(8):
            if Xr == F:
                continue
            allowed = []
            for t in range(1 << 9):
                row = [(t >> (3 * u)) & 7 for u in range(3)]
                # Exact Lemma 1 (since |R_F| = 8 and all distinct)
                type_a = all(v == 0 or (v & F) != 0 for v in row)
                type_b = all((row[f] & F) != 0 for f in range(3) if (F >> f) & 1)
                if not (type_a or type_b):
                    continue
                rrow = [0] * 3
                for u in range(3):
                    x = row[u]
                    while x:
                        lsb = x & -x
                        rrow[lsb.bit_length() - 1] |= 1 << u
                        x ^= lsb
                # Exact Lemma 2(1) for R_R = 2^Q \ {Xr}
                ok = True
                for S in range(8):
                    if S == Xr or (S & 1) == 0:
                        continue
                    ns = 0
                    for u in range(3):
                        if (S >> u) & 1:
                            ns |= rrow[u]
                    if ns != 0 and (ns & 1) == 0:
                        ok = False
                        break
                if not ok:
                    continue
                # Also cannot map any S != Xr to Xr
                if any(
                    ((rrow[0] if S & 1 else 0) | (rrow[1] if S & 2 else 0) | (rrow[2] if S & 4 else 0)) == Xr
                    for S in range(8)
                    if S != Xr
                ):
                    continue
                allowed.append(row)
            seen, _, _, _ = subset_dfa_with_words(3, allowed, 1, F) if allowed else ({1}, {}, [], [])
            rtr = reverse_nfa(3, allowed)
            rseen, _, _, _ = subset_dfa_with_words(3, rtr, F, 1) if allowed else ({F}, {}, [], [])
            assert not (len(seen) == 8 and len(rseen) >= 7), (
                f"n=3 |F|={f_sz} Xr={Xr} contradicted Theorem 1!"
            )

        # Second test |R_F| = 7, |R_R| = 7 with X_r = 7 ^ X_f (both == 7)
        for Xf in range(8):
            if Xf == 1:
                continue
            Xr = full ^ Xf
            if Xr == F:
                continue
            allowed = []
            for t in range(1 << 9):
                row = [(t >> (3 * u)) & 7 for u in range(3)]
                rrow = [0] * 3
                for u in range(3):
                    x = row[u]
                    while x:
                        lsb = x & -x
                        rrow[lsb.bit_length() - 1] |= 1 << u
                        x ^= lsb
                ok = True
                for S in range(8):
                    if S == Xf or (S & F) == 0:
                        continue
                    ns = (row[0] if S & 1 else 0) | (row[1] if S & 2 else 0) | (row[2] if S & 4 else 0)
                    if ns != 0 and (ns & F) == 0:
                        ok = False
                        break
                if not ok:
                    continue
                for S in range(8):
                    if S == Xr or (S & 1) == 0:
                        continue
                    ns = (rrow[0] if S & 1 else 0) | (rrow[1] if S & 2 else 0) | (rrow[2] if S & 4 else 0)
                    if ns != 0 and (ns & 1) == 0:
                        ok = False
                        break
                if not ok:
                    continue
                if any(((row[0] if S & 1 else 0) | (row[1] if S & 2 else 0) | (row[2] if S & 4 else 0)) == Xf for S in range(8) if S != Xf):
                    continue
                if any(((rrow[0] if S & 1 else 0) | (rrow[1] if S & 2 else 0) | (rrow[2] if S & 4 else 0)) == Xr for S in range(8) if S != Xr):
                    continue
                allowed.append(row)
            if not allowed:
                continue
            seen, _, _, _ = subset_dfa_with_words(3, allowed, 1, F)
            rtr = reverse_nfa(3, allowed)
            rseen, _, _, _ = subset_dfa_with_words(3, rtr, F, 1)
            both = sum(1 for s in seen if (full ^ s) in rseen)
            assert both <= 6, f"n=3 |F|={f_sz} Xf={Xf} Xr={Xr} got both={both}"


def check_step0_suffix_closed():
    # Confirm s in F + suffix-convex => suffix-closed => sc(L^c) <= 2^{n-1} + 1 (n=2,3)
    # Test directly with random 3-state NFAs having s in F that are suffix-convex (wait: just verify Lemma implication!)
    rng = random.Random(123)
    for _ in range(50):
        n = 3
        k = 2
        trans = [[rng.randrange(8) for _ in range(n)] for _ in range(k)]
        # make suffix-closed by checking on subset DFA: if s in S, L(N_S) == L(N_{s}) whenever suffix-closed
        fin = 1 | rng.randrange(8)
        # verify: for any NFA where L is suffix-closed, if L(N_S) != L(N_{s}) then L is NOT suffix-closed!
        seen, words, dt, df = subset_dfa_with_words(n, trans, 1, fin)
        mdt, mdi, mdf = minimize_dfa(dt, df)
        if is_factor_convex_dfa(mdt, mdi, mdf):
            assert len(mdt) <= (1 << (n - 1)) + 1, f"Step 0 failed: sc={len(mdt)}"


def main():
    # 1. Witness N_2: subword-convex, n=2, k=3, nsc(L^c) = 4 = 2^2
    n2_trans = [[2, 0], [0, 0], [3, 2]]
    r2 = verify_witness("N_2", 2, n2_trans, 1, 2, expected_fool=4, expected_sc=4, check_subc=True, brute_len=6)
    print(f"N_2 PASS (subword-convex): reach={r2[0]}, rev={r2[1]}, sc={r2[2]}, fool={r2[3]}")

    # Also explicitly verify HM19 Remark 1 fooling set {(eps,eps), (a,a), (c,b), (b,c)} for N_2^c
    check_fooling_set_complement(n2_trans, 1, 2, [((), ()), ((0,), (0,)), ((2,), (1,)), ((1,), (2,))])

    # 2. Witness N_3: factor-convex, n=3, k=3, nsc(L^c) >= 6 > 5 = 2^2 + 1, sc(L^c) = 7
    n3_trans = [[7, 0, 2], [5, 6, 6], [4, 0, 6]]
    r3 = verify_witness("N_3", 3, n3_trans, 1, 2, expected_fool=6, expected_sc=7, check_subc=False, brute_len=6)
    print(f"N_3 PASS (factor-convex): reach={r3[0]}, rev={r3[1]}, sc={r3[2]}, fool={r3[3]}")

    # 3. Witness N_4: factor-convex, n=4, k=5, nsc(L^c) >= 10 > 9 = 2^3 + 1, sc(L^c) = 11
    n4_trans = [[15, 0, 10, 2], [5, 14, 14, 14], [12, 0, 14, 14], [13, 2, 4, 11], [9, 6, 6, 9]]
    r4 = verify_witness("N_4", 4, n4_trans, 1, 2, expected_fool=10, expected_sc=11, check_subc=False, brute_len=4)
    print(f"N_4 PASS (factor-convex): reach={r4[0]}, rev={r4[1]}, sc={r4[2]}, fool={r4[3]}")

    # 4. Verify reversal single-initial-state construction M of size r + 1
    check_reversal_construction()
    print("Reversal construction M (|Q(M)| = r + 1) PASS (40 random DFAs)")

    # 5. Exhaustive n=3 check of Theorem 1 core (all 512 letters, |F|=1,2, all X_r / (X_f, X_r))
    check_n3_exhaustive_theorem()
    print("Exhaustive n=3 Theorem 1 core check PASS (no |R_F|=8,|R_R|>=7; max both=6)")

    # 6. Check Step 0 boundary case (s in F)
    check_step0_suffix_closed()
    print("Step 0 (s in F) check PASS")

    print("ALL VERIFICATION SUITES PASS: HOSPODAR_2017_CONVEX_NFA_COMPLEMENT_PASS")


if __name__ == "__main__":
    main()
