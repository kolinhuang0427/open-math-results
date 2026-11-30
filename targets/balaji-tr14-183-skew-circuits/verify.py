#!/usr/bin/env python3
"""
Pure zero-float verification suite for `targets/balaji-tr14-183-skew-circuits/PROOF.md`:
- Suite 1: B_3 two-sided ideal B_3 \\ S_3 (506/512 matrices), all 122 ideal idempotents (|H_E| in {1,2}),
           and exact 11-J-class poset (max chain height 6, group-depth 2).
- Suite 2: All 65,536 matrices and 2,359 ideal idempotents of B_4 \\ S_4 (Lemma 3 antichain check),
           plus exhaustive 169,911 five-tuple census confirming 0 Z_5-carrying idempotents in B_5 \\ S_5.
- Suite 3: Bit-for-bit verification of Lemma 1 (affine representation) and Lemma 4 (AC^0 run collapse)
           across 1,000 random adversarial w=4 skew circuits (16,000 evals) and 1,000 w=6 circuits
           (16,000 evals), including input-free intermediate width-w layers and multi-literal layers.
- Suite 4: Explicit (4n-2)-layer width-5 skew circuit for MOD_{3,n} (n=1..8, no constants, fan-in <= 2)
           verified exhaustively across all 2^n inputs.
"""

import random
from itertools import combinations, permutations


def bmat_mul(A, B, m):
    C = [0] * m
    for i in range(m):
        row = A[i]
        acc = 0
        for k in range(m):
            if (row >> k) & 1:
                acc |= B[k]
        C[i] = acc
    return tuple(C)


def aff_mul(M1, M2, m):
    c1, A1 = M1
    c2, A2 = M2
    nc = c2
    for k in range(m):
        if (c1 >> k) & 1:
            nc |= A2[k]
    return (nc, bmat_mul(A1, A2, m))


def suite1_b3_ideal_and_jposet():
    print("Suite 1: B_3 \\ S_3 ideal, H-classes, and exact J-poset")
    m = 3
    all_b3 = [tuple((code >> (i * m)) & 7 for i in range(m)) for code in range(1 << (m * m))]
    idx_of = {M: i for i, M in enumerate(all_b3)}
    s3 = {tuple(1 << p[i] for i in range(m)) for p in permutations(range(m))}
    assert len(s3) == 6
    ideal = [M for M in all_b3 if M not in s3]
    assert len(ideal) == 506

    for A in all_b3:
        for B in all_b3:
            P = bmat_mul(A, B, m)
            if P in s3:
                assert A in s3 and B in s3

    idems = [E for E in ideal if bmat_mul(E, E, m) == E]
    assert len(idems) == 122
    h_sizes = {}
    for E in idems:
        he = []
        for A in ideal:
            if bmat_mul(E, A, m) == A and bmat_mul(A, E, m) == A:
                cur = A
                ok = False
                for _ in range(1, 8):
                    if cur == E:
                        ok = True
                        break
                    cur = bmat_mul(cur, A, m)
                if ok:
                    he.append(A)
        h_sizes[len(he)] = h_sizes.get(len(he), 0) + 1
    assert h_sizes == {1: 92, 2: 30}

    ideals = []
    for A in all_b3:
        left = {bmat_mul(L, A, m) for L in all_b3}
        twosided = frozenset(idx_of[bmat_mul(X, R, m)] for X in left for R in all_b3)
        ideals.append(twosided)
    ideal_to_j = {}
    j_classes = []
    for i, idl in enumerate(ideals):
        if idl not in ideal_to_j:
            ideal_to_j[idl] = len(j_classes)
            j_classes.append([])
        j_classes[ideal_to_j[idl]].append(i)
    assert len(j_classes) == 11

    j_ideals = [ideals[jc[0]] for jc in j_classes]
    non_triv = []
    is_g_flag = []
    for jid, elems in enumerate(j_classes):
        j_idems = [e for e in elems if bmat_mul(all_b3[e], all_b3[e], m) == all_b3[e]]
        if not j_idems:
            is_g_flag.append(0)
            continue
        E = all_b3[j_idems[0]]
        he_cnt = sum(1 for x in elems if bmat_mul(E, all_b3[x], m) == all_b3[x] and bmat_mul(all_b3[x], E, m) == all_b3[x])
        is_g_flag.append(1 if (he_cnt == 2 and E not in s3) else 0)
        if he_cnt > 1 and E not in s3:
            assert he_cnt == 2
            non_triv.append(jid)
    assert len(non_triv) == 3

    order = sorted(range(len(j_classes)), key=lambda j: -len(j_ideals[j]))
    dp_all = [0] * len(j_classes)
    dp_grp = [0] * len(j_classes)
    for j in order:
        if all_b3[j_classes[j][0]] in s3:
            continue
        best_a = 1
        best_g = is_g_flag[j]
        for p in order:
            if p == j or all_b3[j_classes[p][0]] in s3:
                continue
            if j_ideals[j].issubset(j_ideals[p]):
                best_a = max(best_a, dp_all[p] + 1)
                best_g = max(best_g, dp_grp[p] + is_g_flag[j])
        dp_all[j] = best_a
        dp_grp[j] = best_g
    assert max(dp_all) == 6 and max(dp_grp) == 2
    print(f"  B_3\\S_3: 506 ideal elems, 122 idempotents {h_sizes}, 10 ideal J-classes, height=6, group_depth=2: PASS")


def join_irreducible_rows(E, m):
    rows_nz = sorted({r for r in E if r != 0}, key=lambda x: bin(x).count("1"))
    basis = []
    for r in rows_nz:
        acc = 0
        for b in basis:
            if (b & r) == b:
                acc |= b
        if acc != r:
            basis.append(r)
    return basis


def suite2_b4_and_b5_lemma3():
    print("Suite 2: B_4 \\ S_4 all 2,359 ideal idempotents & B_5 \\ S_5 169,911-tuple Z_5 census")
    m = 4
    s4 = {tuple(1 << p[i] for i in range(m)) for p in permutations(range(m))}
    assert len(s4) == 24
    all_b4 = [tuple((code >> (i * m)) & 15 for i in range(m)) for code in range(1 << (m * m))]
    idems_b4 = [M for M in all_b4 if bmat_mul(M, M, m) == M]
    assert len(idems_b4) == 2360
    ideal_idems_b4 = [E for E in idems_b4 if E not in s4]
    assert len(ideal_idems_b4) == 2359

    # Verify Lemma 3 antichain check on all 2,359 ideal idempotents of B_4 \ S_4:
    # No ideal idempotent has 4 pairwise-incomparable join-irreducible rows.
    for E in ideal_idems_b4:
        basis = join_irreducible_rows(E, m)
        assert len(basis) <= 4
        if len(basis) == 4:
            has_comp = False
            for a in range(4):
                for b in range(a + 1, 4):
                    if (basis[a] & basis[b]) == basis[a] or (basis[a] & basis[b]) == basis[b]:
                        has_comp = True
                        break
                if has_comp:
                    break
            assert has_comp, f"Found 4-antichain ideal idempotent in B_4\\S_4: {E}"

    # Verify S_4 left/right closure and 20,000 random pairs for B_4 \ S_4 ideal
    for P in s4:
        for A in all_b4:
            if A not in s4:
                assert bmat_mul(P, A, m) not in s4 and bmat_mul(A, P, m) not in s4
    rng = random.Random(101)
    for _ in range(20000):
        A = rng.choice(all_b4)
        B = rng.choice(all_b4)
        if bmat_mul(A, B, m) in s4:
            assert A in s4 and B in s4

    # Exhaustive B_5 \ S_5 check over all (31 choose 5) = 169,911 five-tuples for Z_5-carrying idempotents
    cands = list(range(1, 32))
    pi5 = (1, 2, 3, 4, 0)
    s5 = {tuple(1 << p[r] for r in range(5)) for p in permutations(range(5))}
    checked = 0
    z5_hits = 0
    for comb in combinations(cands, 5):
        checked += 1
        ok_ac = True
        for a in range(5):
            va = comb[a]
            for b in range(a + 1, 5):
                vb = comb[b]
                if (va & vb) == va or (va & vb) == vb:
                    ok_ac = False
                    break
            if not ok_ac:
                break
        if not ok_ac:
            continue
        M5 = [0] * 5
        for in_c in range(5):
            mask_out = 31
            for i in range(5):
                if (comb[i] >> in_c) & 1:
                    mask_out &= comb[pi5[i]]
            M5[in_c] = mask_out
        ok_m5 = True
        for i in range(5):
            acc = 0
            for in_c in range(5):
                if (comb[i] >> in_c) & 1:
                    acc |= M5[in_c]
            if acc != comb[pi5[i]]:
                ok_m5 = False
                break
        if ok_m5:
            for tau in permutations(range(5)):
                E = tuple(comb[tau[r]] for r in range(5))
                if bmat_mul(E, E, 5) == E and E not in s5:
                    z5_hits += 1
    assert checked == 169911 and z5_hits == 0
    print("  B_4\\S_4: all 2,359 ideal idempotents pass Lemma 3; B_5\\S_5: 0/169,911 Z_5 idempotents: PASS")


def random_skew_circuit(rng, n, w, depth):
    lits = [f"x{i}" for i in range(n)] + [f"~x{i}" for i in range(n)] + ["1"]
    layers = [[("LIT", rng.choice(lits)) for _ in range(w)]]
    for t in range(1, depth):
        prev = layers[t - 1]
        lit_indices = [k for k, g in enumerate(prev) if g[0] == "LIT"]
        row = []
        mode = rng.choice(["0lit", "1lit", "1lit", "2lit"])
        n_lits = 0 if mode == "0lit" else (1 if mode == "1lit" else rng.randint(2, min(w, 3)))
        lit_slots = set(rng.sample(range(w), n_lits))
        for j in range(w):
            if j in lit_slots:
                row.append(("LIT", rng.choice(lits)))
            else:
                if lit_indices and rng.randrange(2) == 0:
                    row.append(("AND", rng.randrange(w), rng.choice(lit_indices)))
                else:
                    k_cnt = rng.randint(0, min(3, w))
                    row.append(("OR", tuple(rng.sample(range(w), k_cnt))))
        layers.append(row)
    return layers


def eval_circuit_direct(layers, x_bits):
    w = len(layers[0])

    def lit_val(name):
        if name == "1":
            return 1
        if name[0] == "~":
            return 1 - ((x_bits >> int(name[2:])) & 1)
        return (x_bits >> int(name[1:])) & 1

    vals = [lit_val(g[1]) if g[0] == "LIT" else 0 for g in layers[0]]
    for t in range(1, len(layers)):
        nxt = [0] * w
        for j, g in enumerate(layers[t]):
            if g[0] == "LIT":
                nxt[j] = lit_val(g[1])
            elif g[0] == "OR":
                v = 0
                for k in g[1]:
                    v |= vals[k]
                nxt[j] = v
            else:
                nxt[j] = vals[g[1]] & vals[g[2]]
        vals = nxt
    return vals[0]


def compile_lemma1(layers):
    w = len(layers[0])
    depth = len(layers)
    X = [t for t in range(depth) if any(g[0] == "LIT" for g in layers[t])]
    assert X[0] == 0

    def lit_val(name, x_bits):
        if name == "1":
            return 1
        if name[0] == "~":
            return 1 - ((x_bits >> int(name[2:])) & 1)
        return (x_bits >> int(name[1:])) & 1

    non_lits = []
    for t in X:
        nl = [k for k, g in enumerate(layers[t]) if g[0] != "LIT"]
        assert len(nl) <= w - 1
        non_lits.append(nl)

    s_wm1 = {tuple(1 << p[r] for r in range(w - 1)) for p in permutations(range(w - 1))}
    stages = []
    for idx in range(len(X)):
        t0 = X[idx]
        t1 = X[idx + 1] if idx + 1 < len(X) else depth - 1
        nl0 = non_lits[idx]
        is_final = idx + 1 == len(X)
        target_slots = [0] if is_final else non_lits[idx + 1]

        def empty_dep():
            return [set(), [set() for _ in range(w - 1)]]

        cur = [empty_dep() for _ in range(w)]
        nl0_pos = {slot: s_idx for s_idx, slot in enumerate(nl0)}
        for k, g in enumerate(layers[t0]):
            if g[0] == "LIT":
                cur[k][0].add((k,))
            else:
                cur[k][1][nl0_pos[k]].add(())

        for t in range(t0 + 1, t1 + 1):
            nxt = [empty_dep() for _ in range(w)]
            for j_slot, g in enumerate(layers[t]):
                if g[0] == "LIT":
                    nxt[j_slot][0].add(("LIT_NEXT", t, j_slot))
                elif g[0] == "OR":
                    for ch in g[1]:
                        nxt[j_slot][0] |= cur[ch][0]
                        for s_i in range(w - 1):
                            nxt[j_slot][1][s_i] |= cur[ch][1][s_i]
                else:
                    assert t == t0 + 1 and layers[t0][g[2]][0] == "LIT"
                    kb = g[2]
                    ka = g[1]
                    for term in cur[ka][0]:
                        nxt[j_slot][0].add(tuple(sorted(set(term) | {kb})))
                    for s_i in range(w - 1):
                        for term in cur[ka][1][s_i]:
                            nxt[j_slot][1][s_i].add(tuple(sorted(set(term) | {kb})))
            cur = nxt

        lit_slots_t0 = [k for k, g in enumerate(layers[t0]) if g[0] == "LIT"]
        num_l0 = len(lit_slots_t0)

        def eval_expr_set(expr_set, t0_lv):
            for term in expr_set:
                if term and term[0] == "LIT_NEXT":
                    continue
                if all(t0_lv[lk] for lk in term):
                    return 1
            return 0

        s_perms = set()
        if not is_final:
            for mask_l in range(1 << num_l0):
                lv = {lit_slots_t0[b]: ((mask_l >> b) & 1) for b in range(num_l0)}
                A = [0] * (w - 1)
                for s_i in range(w - 1):
                    rm = 0
                    for col_j, slot_out in enumerate(target_slots):
                        if eval_expr_set(cur[slot_out][1][s_i], lv):
                            rm |= 1 << col_j
                    A[s_i] = rm
                tA = tuple(A)
                if tA in s_wm1:
                    s_perms.add(tA)
            assert len(s_perms) <= 1
        perm_found = next(iter(s_perms)) if len(s_perms) == 1 else None
        stages.append((t0, lit_slots_t0, cur, target_slots, perm_found))
    return stages, s_wm1, lit_val


def eval_stage(stage, layers, x_bits, w, lit_val):
    t0, lit_slots_t0, cur, target_slots, _ = stage
    lv = {lk: lit_val(layers[t0][lk][1], x_bits) for lk in lit_slots_t0}

    def eval_es(es):
        for term in es:
            if term and term[0] == "LIT_NEXT":
                if lit_val(layers[term[1]][term[2]][1], x_bits):
                    return 1
            elif all(lv[lk] for lk in term):
                return 1
        return 0

    c_vec = 0
    A = [0] * (w - 1)
    for col_j, slot_out in enumerate(target_slots):
        if eval_es(cur[slot_out][0]):
            c_vec |= 1 << col_j
        for s_i in range(w - 1):
            if eval_es(cur[slot_out][1][s_i]):
                A[s_i] |= 1 << col_j
    return c_vec, tuple(A)


def run_lemma4_collapse(stages, layers, x_bits, w, s_wm1, lit_val):
    m = len(stages)
    wm1 = w - 1
    I_wm1 = tuple(1 << i for i in range(wm1))
    Ms = [eval_stage(st, layers, x_bits, w, lit_val) for st in stages]
    zs = []
    for j, (_, Aj) in enumerate(Ms):
        if Aj in s_wm1:
            assert Aj == stages[j][4]
            zs.append(0)
        else:
            zs.append(1)

    word = []
    for t in range(m):
        if zs[t] == 0:
            word.append((0, I_wm1))
        else:
            p_prev = -1
            for k in range(t - 1, -1, -1):
                if zs[k] == 1:
                    p_prev = k
                    break
            Q = I_wm1
            c_run = 0
            for j in range(p_prev + 1, t):
                Pj = stages[j][4]
                assert Pj is not None
                nc = Ms[j][0]
                for k in range(wm1):
                    if (c_run >> k) & 1:
                        nc |= Pj[k]
                c_run = nc
                Q = bmat_mul(Q, Pj, wm1)
            Bt = aff_mul((c_run, Q), Ms[t], wm1)
            assert Bt[1] not in s_wm1
            word.append(Bt)

    last_mark = -1
    for k in range(m - 1, -1, -1):
        if zs[k] == 1:
            last_mark = k
            break
    Q_tail = I_wm1
    c_tail = 0
    for j in range(last_mark + 1, m):
        Pj = stages[j][4]
        assert Pj is not None
        nc = Ms[j][0]
        for k in range(wm1):
            if (c_tail >> k) & 1:
                nc |= Pj[k]
        c_tail = nc
        Q_tail = bmat_mul(Q_tail, Pj, wm1)

    prod = (0, I_wm1)
    for elem in word:
        prod = aff_mul(prod, elem, wm1)
    prod = aff_mul(prod, (c_tail, Q_tail), wm1)
    return prod[0] & 1, Ms


def suite3_lemma1_and_lemma4():
    print("Suite 3: Lemma 1 & Lemma 4 exact equivalence on 2,000 adversarial w=4, w=6 circuits")
    rng = random.Random(20261130)
    for w in (4, 6):
        n = 4
        I_wm1 = tuple(1 << i for i in range(w - 1))
        total = 0
        for _ in range(1000):
            depth = rng.randint(4, 14)
            layers = random_skew_circuit(rng, n, w, depth)
            stages, s_wm1, lit_val = compile_lemma1(layers)
            for x in range(1 << n):
                y_dir = eval_circuit_direct(layers, x)
                y_col, Ms = run_lemma4_collapse(stages, layers, x, w, s_wm1, lit_val)
                p_l1 = (0, I_wm1)
                for Mj in Ms:
                    p_l1 = aff_mul(p_l1, Mj, w - 1)
                y_l1 = p_l1[0] & 1
                assert y_dir == y_l1 == y_col
                total += 1
        print(f"  w={w}: 1,000 random circuits ({total} evaluations) Direct == Lemma1 == Lemma4: PASS")


def suite4_mod3_sk5():
    print("Suite 4: Theorem 2 explicit (4n-2)-layer SK^5 circuit for MOD_{3,n} (n=1..8)")
    total_evals = 0
    for n in range(1, 9):
        layers = [[("LIT", "~x0"), ("LIT", "x0"), ("LIT", "x0"), ("LIT", "~x0"), ("LIT", "x0")]]
        if n == 1:
            layers.append([("OR", (0,)), ("OR", (1,)), ("AND", 2, 3), ("OR", (0,)), ("OR", (0,))])
        else:
            layers.append([("OR", (0,)), ("OR", (1,)), ("AND", 2, 3), ("LIT", "x1"), ("LIT", "~x1")])
            for i in range(1, n):
                xi = f"x{i}"
                nxi = f"~x{i}"
                layers.append([("OR", (2,)), ("AND", 0, 4), ("AND", 1, 3), ("AND", 1, 4), ("AND", 0, 3)])
                layers.append([("OR", (1, 2)), ("OR", (3, 4)), ("OR", (0,)), ("LIT", xi), ("LIT", nxi)])
                layers.append([("OR", (1,)), ("AND", 0, 4), ("AND", 2, 3), ("AND", 2, 4), ("AND", 0, 3)])
                if i + 1 < n:
                    layers.append([("OR", (1, 2)), ("OR", (0,)), ("OR", (3, 4)), ("LIT", f"x{i + 1}"), ("LIT", f"~x{i + 1}")])
                else:
                    layers.append([("OR", (1, 2)), ("OR", (0,)), ("OR", (3, 4)), ("OR", (0,)), ("OR", (0,))])
        assert len(layers) == 4 * n - 2
        for row in layers:
            assert len(row) == 5
            for g in row:
                if g[0] == "LIT":
                    assert g[1] != "1"
                elif g[0] == "OR":
                    assert 1 <= len(g[1]) <= 2
        for t in range(1, len(layers)):
            for g in layers[t]:
                if g[0] == "AND":
                    assert layers[t - 1][g[2]][0] == "LIT"
        for x in range(1 << n):
            got = eval_circuit_direct(layers, x)
            exp = 1 if (bin(x).count("1") % 3 == 0) else 0
            assert got == exp
            total_evals += 1
    print(f"  Verified n=1..8 (width=5, length=4n-2, no consts, fan-in<=2, {total_evals} evals): PASS")


def main():
    suite1_b3_ideal_and_jposet()
    suite2_b4_and_b5_lemma3()
    suite3_lemma1_and_lemma4()
    suite4_mod3_sk5()
    print("PASS")


if __name__ == "__main__":
    main()
