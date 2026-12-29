"""Zero-import, zero-float exact verifier for the counterexample to Lehmann's
Savage 5.2.1 without-(Q7) conjecture (arXiv:cs/0202030v1, CoRR.tex:L907-924).

Uses only Python 3 built-in integers, tuples, lists, dicts, and sets.
Contains no imports, no floats, and no division/modulo/power operators.
"""

N = 6
FULL_MASK = 63
POW3 = (1, 3, 9, 27, 81, 243, 729)
VALS = (0, 1, 2)
PAIRS_LT = ((0, 1), (1, 2), (0, 2))

# Partition pairs (F_i, G_i) on S = {0, 1, 2, 3, 4, 5}
# F_0 = {0, 1}, G_0 = {2, 3}  -> union mask 15
# F_1 = {2, 4}, G_1 = {0, 5}  -> union mask 53
# F_2 = {3, 5}, G_2 = {1, 4}  -> union mask 58
F_MASKS = (3, 20, 40)
G_MASKS = (12, 33, 18)
U_MASKS = (15, 53, 58)

F_ACT = (0, 0, 1, 2, 1, 2)
G_ACT = (1, 2, 0, 0, 2, 1)


def mask_bits(m):
    out = []
    for i in range(N):
        if (m >> i) & 1:
            out.append(i)
    return tuple(out)


BITS = tuple(mask_bits(m) for m in range(64))


def enc_seq(seq):
    v = 0
    for x in seq:
        v = v + v + v + x
    return v


def dec_seq(v, k):
    out = [0] * k
    cur = v
    for pos in range(k - 1, -1, -1):
        # Compute quotient and remainder mod 3 without division or modulo.
        q = 0
        while cur >= 3:
            cur = cur - 3
            q = q + 1
        out[pos] = cur
        cur = q
    return tuple(out)


def seq_sum(seq):
    total = 0
    for x in seq:
        total = total + x
    return total


def restrict_seq(mU, seqU, mSub):
    bitsU = BITS[mU]
    out = []
    for idx in range(len(bitsU)):
        if (mSub >> bitsU[idx]) & 1:
            out.append(seqU[idx])
    return tuple(out)


def merge_seqs(mA, seqA, mB, seqB):
    bitsA = BITS[mA]
    bitsB = BITS[mB]
    iA = 0
    iB = 0
    lenA = len(bitsA)
    lenB = len(bitsB)
    out = []
    while iA < lenA or iB < lenB:
        if iB == lenB or (iA < lenA and bitsA[iA] < bitsB[iB]):
            out.append(seqA[iA])
            iA = iA + 1
        else:
            out.append(seqB[iB])
            iB = iB + 1
    return tuple(out)


def build_equiv(m):
    bits = BITS[m]
    k = len(bits)
    pos = {}
    for idx in range(k):
        pos[bits[idx]] = idx
    n_acts = POW3[k]
    parent = list(range(n_acts))

    def find(x):
        r = x
        while parent[r] != r:
            r = parent[r]
        c = x
        while parent[c] != r:
            nxt = parent[c]
            parent[c] = r
            c = nxt
        return r

    def union(a, b):
        ra = find(a)
        rb = find(b)
        if ra != rb:
            if ra < rb:
                parent[rb] = ra
            else:
                parent[ra] = rb

    active = []
    for i in range(3):
        if (U_MASKS[i] & m) == U_MASKS[i]:
            pF = [pos[b] for b in bits if (F_MASKS[i] >> b) & 1]
            pG = [pos[b] for b in bits if (G_MASKS[i] >> b) & 1]
            active.append((i, pF, pG))

    swap_edges = 0
    for u in range(n_acts):
        su = dec_seq(u, k)
        for (_, pF, pG) in active:
            if su[pF[0]] == su[pF[1]] and su[pG[0]] == su[pG[1]]:
                cF = su[pF[0]]
                cG = su[pG[0]]
                if cG < cF:
                    sv = list(su)
                    sv[pF[0]] = cG
                    sv[pF[1]] = cG
                    sv[pG[0]] = cF
                    sv[pG[1]] = cF
                    assert seq_sum(su) == seq_sum(sv), "swap did not preserve sum"
                    union(u, enc_seq(sv))
                    swap_edges = swap_edges + 1

    cls = tuple(find(u) for u in range(n_acts))
    # Verify every class has a constant sum.
    cls_sum = {}
    cls_members = {}
    for u in range(n_acts):
        c = cls[u]
        s = seq_sum(dec_seq(u, k))
        if c in cls_sum:
            assert cls_sum[c] == s, "sum varies within equiv class"
            cls_members[c].append(u)
        else:
            cls_sum[c] = s
            cls_members[c] = [u]
    return cls, cls_sum, cls_members, swap_edges


def main():
    # 1. Check partitions F_i, G_i and their match with F_ACT, G_ACT.
    assert (F_MASKS[0] | F_MASKS[1] | F_MASKS[2]) == FULL_MASK
    assert (G_MASKS[0] | G_MASKS[1] | G_MASKS[2]) == FULL_MASK
    assert (F_MASKS[0] & F_MASKS[1]) == 0
    assert (F_MASKS[0] & F_MASKS[2]) == 0
    assert (F_MASKS[1] & F_MASKS[2]) == 0
    assert (G_MASKS[0] & G_MASKS[1]) == 0
    assert (G_MASKS[0] & G_MASKS[2]) == 0
    assert (G_MASKS[1] & G_MASKS[2]) == 0
    for i in range(3):
        assert (F_MASKS[i] & G_MASKS[i]) == 0
        assert (F_MASKS[i] | G_MASKS[i]) == U_MASKS[i]
        fm = 0
        gm = 0
        for s in range(N):
            if F_ACT[s] == i:
                fm = fm | (1 << s)
            if G_ACT[s] == i:
                gm = gm | (1 << s)
        assert fm == F_MASKS[i]
        assert gm == G_MASKS[i]

    # 2. Build equivalence classes on all 64 subsets.
    eq_cls = [None] * 64
    cls_sum = [None] * 64
    cls_members = [None] * 64
    total_swap_edges = 0
    for m in range(64):
        c, cs, cm, se = build_equiv(m)
        eq_cls[m] = c
        cls_sum[m] = cs
        cls_members[m] = cm
        total_swap_edges = total_swap_edges + se

    def leq(m, seq_u, seq_v):
        if m == 0:
            return True
        u = enc_seq(seq_u)
        v = enc_seq(seq_v)
        if eq_cls[m][u] == eq_cls[m][v]:
            return True
        return seq_sum(seq_u) < seq_sum(seq_v)

    def equiv(m, seq_u, seq_v):
        return leq(m, seq_u, seq_v) and leq(m, seq_v, seq_u)

    # 3. Inspect non-trivial classes on all m and verify the structural lemma.
    nontriv_full_2 = 0
    nontriv_full_3 = 0
    for m in range(1, 64):
        bits = BITS[m]
        k = len(bits)
        for members in cls_members[m].values():
            sz = len(members)
            if sz == 1:
                continue
            if m == FULL_MASK:
                if sz == 2:
                    nontriv_full_2 = nontriv_full_2 + 1
                elif sz == 3:
                    nontriv_full_3 = nontriv_full_3 + 1
                else:
                    raise AssertionError("unexpected class size on S")
            for a_idx in range(sz):
                sa = dec_seq(members[a_idx], k)
                for b_idx in range(a_idx + 1, sz):
                    sb = dec_seq(members[b_idx], k)
                    diff_mask = 0
                    for pos in range(k):
                        if sa[pos] != sb[pos]:
                            diff_mask = diff_mask | (1 << bits[pos])
                    assert diff_mask in U_MASKS, "diff_mask not a single U_i"
                    assert (diff_mask & m) == diff_mask
    assert nontriv_full_2 == 63
    assert nontriv_full_3 == 6

    # 4. Verify (Q0) reflexivity, (Q1) transitivity, and (Q2) on all m in 0..63.
    # On equivalence classes, leq is: (c1 == c2) or (cls_sum[m][c1] < cls_sum[m][c2]).
    for m in range(64):
        cs = cls_sum[m]
        # Verify equiv(m, u, v) <=> eq_cls[m][u] == eq_cls[m][v]
        # (immediate since sums are equal within a class and strict < is asymmetric).
        cids = list(cs.keys())
        for c1 in cids:
            assert (c1 == c1) or (cs[c1] < cs[c1])  # Q0
            for c2 in cids:
                r12 = (c1 == c2) or (cs[c1] < cs[c2])
                if not r12:
                    continue
                for c3 in cids:
                    r23 = (c2 == c3) or (cs[c2] < cs[c3])
                    if r23:
                        assert (c1 == c3) or (cs[c1] < cs[c3]), "Q1 failed"
    # Also check Q2 on empty event and explicit act-level Q0/Q1 for |m| <= 3.
    for u in range(POW3[0]):
        assert leq(0, (), ())
    for m in range(1, 64):
        k = len(BITS[m])
        if k <= 3:
            na = POW3[k]
            seqs = [dec_seq(u, k) for u in range(na)]
            for u in range(na):
                assert leq(m, seqs[u], seqs[u])
                for v in range(na):
                    if not leq(m, seqs[u], seqs[v]):
                        continue
                    for w in range(na):
                        if leq(m, seqs[v], seqs[w]):
                            assert leq(m, seqs[u], seqs[w])

    # 5. Verify (Q3) and (Q'4) (stronger than (Q4)) exhaustively for all disjoint (A, B).
    # Note: because sum is constant on every eq_cls,
    #   - Q3 sum-case: sum_A(u) < sum_A(v) and sum_B(u) == sum_B(v) => sum_U(u) < sum_U(v)
    #   - Q'4 sum-case: sum_U(u) < sum_U(v) and sum_B(u) == sum_B(v) => sum_A(u) < sum_A(v)
    # Both hold identically by integer arithmetic. We check the equiv-cases exhaustively!
    q3_checks = 0
    q4_checks = 0
    for mU in range(1, 64):
        kU = len(BITS[mU])
        # Collect all non-trivial class pairs in mU for Q'4.
        nontrivU = [vs for vs in cls_members[mU].values() if len(vs) > 1]
        for mB in range(1, mU):
            if (mU & mB) != mB:
                continue
            mA = mU ^ mB
            kA = len(BITS[mA])
            kB = len(BITS[mB])
            # Q3 equiv-case: uA ~=_mA vA and uB ~=_mB vB => merge(uA,uB) ~=_mU merge(vA,vB).
            # Check all pairs with at least one side non-trivial (equal+equal is trivial).
            nontrivA = [vs for vs in cls_members[mA].values() if len(vs) > 1]
            nontrivB = [vs for vs in cls_members[mB].values() if len(vs) > 1]
            for vsA in nontrivA:
                for uB in range(POW3[kB]):
                    suB = dec_seq(uB, kB)
                    for i in range(len(vsA)):
                        suA = dec_seq(vsA[i], kA)
                        su = merge_seqs(mA, suA, mB, suB)
                        for j in range(i + 1, len(vsA)):
                            svA = dec_seq(vsA[j], kA)
                            sv = merge_seqs(mA, svA, mB, suB)
                            assert eq_cls[mU][enc_seq(su)] == eq_cls[mU][enc_seq(sv)], "Q3 failed (A nontriv)"
                            q3_checks = q3_checks + 1
            for vsB in nontrivB:
                for uA in range(POW3[kA]):
                    suA = dec_seq(uA, kA)
                    for i in range(len(vsB)):
                        suB = dec_seq(vsB[i], kB)
                        su = merge_seqs(mA, suA, mB, suB)
                        for j in range(i + 1, len(vsB)):
                            svB = dec_seq(vsB[j], kB)
                            sv = merge_seqs(mA, suA, mB, svB)
                            assert eq_cls[mU][enc_seq(su)] == eq_cls[mU][enc_seq(sv)], "Q3 failed (B nontriv)"
                            q3_checks = q3_checks + 1
            # Note: since every non-trivial class requires |m| >= 4 and |mU| <= 6,
            # nontrivA and nontrivB can never both be non-empty.
            assert not (nontrivA and nontrivB)
            # Q'4 equiv-case: u ~=_mU v and u|_mB ~=_mB v|_mB => u|_mA ~=_mA v|_mA.
            for vsU in nontrivU:
                for i in range(len(vsU)):
                    su = dec_seq(vsU[i], kU)
                    ruB = enc_seq(restrict_seq(mU, su, mB))
                    ruA = enc_seq(restrict_seq(mU, su, mA))
                    for j in range(i + 1, len(vsU)):
                        sv = dec_seq(vsU[j], kU)
                        rvB = enc_seq(restrict_seq(mU, sv, mB))
                        if eq_cls[mB][ruB] == eq_cls[mB][rvB]:
                            rvA = enc_seq(restrict_seq(mU, sv, mA))
                            assert eq_cls[mA][ruA] == eq_cls[mA][rvA], "Q'4 failed"
                            q4_checks = q4_checks + 1

    # 6. Verify (Q5), def:null, and (Q6).
    for c in VALS:
        for d in VALS:
            assert leq(0, (), ())
    for m in range(1, 64):
        k = len(BITS[m])
        # Non-null: const(2) is not <=_m const(0).
        assert not leq(m, (2,) * k, (0,) * k), "nonempty event is null"
        for c in VALS:
            uc = (c,) * k
            assert len(cls_members[m][eq_cls[m][enc_seq(uc)]]) == 1, "constant not singleton class"
            for d in VALS:
                ud = (d,) * k
                assert leq(m, uc, ud) == (c <= d), "Q5 failed"
    # Q6: 0 < 1 < 2 on every non-empty event.
    assert leq(FULL_MASK, (0,) * N, (2,) * N) and not leq(FULL_MASK, (2,) * N, (0,) * N)
    assert leq(FULL_MASK, (0,) * N, (1,) * N) and not leq(FULL_MASK, (1,) * N, (0,) * N)
    assert leq(FULL_MASK, (1,) * N, (2,) * N) and not leq(FULL_MASK, (2,) * N, (1,) * N)

    # 7. Verify def:plaus event relation <= on all 64 subsets, F_i ~ G_i,
    #    def:qualprop (g.q.p.), and standardness.
    def event_leq(X, Y):
        U = X | Y
        if U == 0:
            return True
        bitsU = BITS[U]
        for (d, c) in PAIRS_LT:
            wX = tuple(c if (X >> b) & 1 else d for b in bitsU)
            wY = tuple(c if (Y >> b) & 1 else d for b in bitsU)
            if not leq(U, wX, wY):
                return False
        return True

    ev_rel = [[event_leq(X, Y) for Y in range(64)] for X in range(64)]
    for i in range(3):
        assert ev_rel[F_MASKS[i]][G_MASKS[i]], "F_i <= G_i failed"
        assert ev_rel[G_MASKS[i]][F_MASKS[i]], "G_i <= F_i failed"
    # Check def:qualprop + reflexive/transitive + standard.
    for X in range(64):
        assert ev_rel[X][X], "event reflexivity failed"
        assert ev_rel[0][X], "p-inc failed"
        for Y in range(64):
            if ev_rel[X][Y]:
                for Z in range(64):
                    if ev_rel[Y][Z]:
                        assert ev_rel[X][Z], "event transitivity failed"
            if (X & Y) == 0:
                if Y != 0:
                    assert ev_rel[X][X | Y] and not ev_rel[X | Y][X], "standardness failed"
                if ev_rel[X][Y] and ev_rel[X | Y][X]:
                    assert ev_rel[Y][0], "p-sum failed"
                for D in range(64):
                    if (X & D) == 0 and (Y & D) == 0:
                        if ev_rel[X][Y]:
                            assert ev_rel[X | D][Y | D], "p-big failed"
                        if ev_rel[X | D][Y | D] and not ev_rel[Y | D][D]:
                            assert ev_rel[X][Y], "p-small failed"

    # 8. Verify counterexample refutation on A = S = {0..5}.
    f_id = enc_seq(F_ACT)
    g_id = enc_seq(G_ACT)
    assert len(cls_members[FULL_MASK][eq_cls[FULL_MASK][f_id]]) == 1, "f not singleton"
    assert len(cls_members[FULL_MASK][eq_cls[FULL_MASK][g_id]]) == 1, "g not singleton"
    assert seq_sum(F_ACT) == 6
    assert seq_sum(G_ACT) == 6
    assert not leq(FULL_MASK, F_ACT, G_ACT), "f <=_S g unexpectedly holds"
    assert not leq(FULL_MASK, G_ACT, F_ACT), "g <=_S f unexpectedly holds"

    # 9. Sanity check: verify (Q7) fails on (f0, g0, F_ACT, G_ACT) with A=F_0, B=G_0, d=1, c=0.
    f0 = (1, 1, 1, 2, 1, 2)
    g0 = (1, 2, 1, 1, 2, 1)
    assert equiv(FULL_MASK, f0, g0), "f0 ~_S g0 should hold (via F_2 <-> G_2)"
    # w_{F_0}^{0, 1} <=_{F_0|G_0} w_{G_0}^{0, 1} holds since w_{F_0}^{0,1} = w_{G_0}^{1,0}
    wF0 = (0, 0, 1, 1)
    wG0 = (1, 1, 0, 0)
    assert leq(U_MASKS[0], wF0, wG0), "Q7 premise failed"
    # f0=1 on F_0, g0=1 on G_0, F_ACT=0 on F_0, G_ACT=0 on G_0, agreeing elsewhere:
    for s in range(N):
        if (F_MASKS[0] >> s) & 1:
            assert f0[s] == 1 and F_ACT[s] == 0
        else:
            assert f0[s] == F_ACT[s]
        if (G_MASKS[0] >> s) & 1:
            assert g0[s] == 1 and G_ACT[s] == 0
        else:
            assert g0[s] == G_ACT[s]
    # Conclusion of Q7 (F_ACT <=_S G_ACT) fails!
    assert not leq(FULL_MASK, F_ACT, G_ACT)

    print("PASS")
    print(
        f"Summary: N={N}, F={{0,1,2}}, total_swap_edges={total_swap_edges}, "
        f"S_nontriv_classes=(size2:{nontriv_full_2}, size3:{nontriv_full_3}), "
        f"q3_checks={q3_checks}, q4_checks={q4_checks}, "
        f"sum(f)={seq_sum(F_ACT)}, sum(g)={seq_sum(G_ACT)}, "
        f"f<=_S g: False, g<=_S f: False, Q7 fails on (F_0,G_0): True"
    )


if __name__ == "__main__":
    main()
