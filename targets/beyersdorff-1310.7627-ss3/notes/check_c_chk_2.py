"""Independent exact-arithmetic verifier for targets/beyersdorff-1310.7627-ss3.

Written solely from arXiv:1310.7627v2 §3.2 (con:ss3, def:spaceresprop, L2201-2246)
and PROOF.md, without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-ss3/notes/check_c_chk_2.py
"""

import ast
import itertools
import random
import sys


# Clause: frozenset of nonzero ints (v = pos, -v = neg).

def is_taut(C):
    return any(-x in C for x in C)


def try_resolve(C, D):
    """If C and D clash uniquely on one var, return (lit_in_C, resolvent); else None."""
    clashes = [x for x in C if -x in D]
    if len(clashes) != 1:
        return None
    x = clashes[0]
    res = (C - {x}) | (D - {-x})
    assert not is_taut(res)
    return x, res


def subsumes_set(G, H):
    return all(any(C.issubset(D) for C in G) for D in H)


def models_clause(G, D, all_vars):
    """Exact truth-table check of G |= D."""
    vs = sorted(all_vars | {abs(x) for C in G for x in C} | {abs(x) for x in D})
    for vals in itertools.product((0, 1), repeat=len(vs)):
        env = dict(zip(vs, vals))
        # Does env satisfy every clause of G?
        g_sat = True
        for C in G:
            if not any((env[abs(x)] == 1) if x > 0 else (env[abs(x)] == 0) for x in C):
                g_sat = False
                break
        if g_sat:
            if not any((env[abs(x)] == 1) if x > 0 else (env[abs(x)] == 0) for x in D):
                return False
    return True


def all_prime_implicates(G):
    """Compute prc_0(G) directly by exact truth-table entailment (for |var(G)| <= 5)."""
    vs = sorted({abs(x) for C in G for x in C})
    assert len(vs) <= 5
    # Generate all non-tautological clauses over vs up to size len(vs)
    implicates = []
    for sz in range(len(vs) + 1):
        for comb in itertools.combinations(vs, sz):
            for signs in itertools.product((1, -1), repeat=sz):
                D = frozenset(v * s for v, s in zip(comb, signs))
                # Skip if already subsumed by a smaller prime implicate
                if any(pi.issubset(D) for pi in implicates):
                    continue
                if models_clause(G, D, set(vs)):
                    implicates.append(D)
    return implicates


def classify_pi(G, D):
    """Classify D in prc_0(G) (|G| <= 3) into Type 1, 2, 3a, or 3b per Lemma 1."""
    gl = list(G)
    # Type 1
    for i, C in enumerate(gl):
        if D == C:
            return ("1", (i,))
    # Type 2
    for i in range(len(gl)):
        for j in range(i + 1, len(gl)):
            r = try_resolve(gl[i], gl[j])
            if r is not None and r[1] == D:
                return ("2", (i, j))
    # Type 3a / 3b (only when |G| == 3)
    assert len(gl) == 3
    for i1, i2, i3 in itertools.permutations(range(3)):
        C1, C2, C3 = gl[i1], gl[i2], gl[i3]
        # Try Type 3a: C1-C2 unique x, C1-C3 unique x, C2-C3 unique y
        r12 = try_resolve(C1, C2)
        r13 = try_resolve(C1, C3)
        r23 = try_resolve(C2, C3)
        if r12 and r13 and r23:
            x1, R12 = r12
            x2, R13 = r13
            y, R23 = r23
            if x1 == x2 and abs(x1) != abs(y):
                if y not in C1 and -y not in C1:
                    r_a = try_resolve(C1, R23)
                    r_b = try_resolve(R12, R13)
                    if r_a and r_b and r_a[1] == D and r_b[1] == D:
                        return ("3a", (i1, i2, i3, x1, y, R12, R13, R23))
        # Try Type 3b: C1-C2 no clash, C1-C3 unique x, C2-C3 unique y
        if not any(-l in C2 for l in C1) and r13 and r23:
            x, R13 = r13
            y, R23 = r23
            if abs(x) != abs(y) and y not in C1 and -y not in C1 and x not in C2 and -x not in C2:
                r_a = try_resolve(C1, R23)
                r_b = try_resolve(C2, R13)
                if r_a and r_b and r_a[1] == D and r_b[1] == D:
                    return ("3b", (i1, i2, i3, x, y, R13, R23))
    raise AssertionError(f"Could not classify prime implicate {D} of {G}")


def verify_res3_seq(start_G, seq):
    """Verify seq is a valid pure resolution 3-sequence starting from start_G (no downloads)."""
    cur = frozenset(start_G)
    assert len(cur) <= 3
    for nxt in seq:
        nxt = frozenset(nxt)
        assert len(nxt) <= 3
        diff = nxt - cur
        assert len(diff) <= 1
        if len(diff) == 1:
            R = next(iter(diff))
            ok = False
            cl = list(cur)
            for i in range(len(cl)):
                for j in range(i + 1, len(cl)):
                    rr = try_resolve(cl[i], cl[j])
                    if rr is not None and rr[1] == R:
                        ok = True
                        break
                if ok:
                    break
            assert ok, f"Invalid resolution step {R} from {cur}"
        cur = nxt
    return cur


def simulate_lemma2(G, H):
    """Constructive Lemma 2 simulation from G (|G|<=3) to G' <= H (|G'|<=|H|<=2)."""
    G = frozenset(G)
    H = frozenset(H)
    assert len(G) <= 3 and len(H) <= 2
    pis = all_prime_implicates(G)
    # Verify uniqueness of Type 3 across ALL prime implicates of G
    t3 = [D for D in pis if classify_pi(G, D)[0] in ("3a", "3b")]
    assert len(t3) <= 1, f"Multiple Type-3 PIs in {G}: {t3}"

    chosen = []
    for C in H:
        p = next(D for D in pis if D.issubset(C))
        if p not in chosen:
            chosen.append(p)
    if frozenset() in chosen:
        chosen = [frozenset()]
    gl = list(G)

    if len(chosen) == 0:
        seq = [frozenset()]
    elif len(chosen) == 1:
        D = chosen[0]
        kind, info = classify_pi(G, D)
        if kind in ("1", "2"):
            seq = [frozenset([D])]
        else:
            i1, i2, i3 = info[0], info[1], info[2]
            R23 = info[-1]
            seq = [frozenset([gl[i1], R23]), frozenset([D])]
    else:
        D1, D2 = chosen[0], chosen[1]
        k1, inf1 = classify_pi(G, D1)
        k2, inf2 = classify_pi(G, D2)
        if len(gl) == 2:
            seq = [] if frozenset(chosen) == G else [frozenset(chosen)]
        else:
            # Order so Type 3 (if any) is D2, and Type 2 before Type 1 if mixed? Keep explicit cases:
            order = {"1": 1, "2": 2, "3a": 3, "3b": 4}
            if order[k1] > order[k2]:
                D1, D2 = D2, D1
                k1, k2 = k2, k1
                inf1, inf2 = inf2, inf1
            if k1 == "1" and k2 == "1":
                seq = [frozenset([D1, D2])]
            elif k1 == "1" and k2 == "2":
                seq = [frozenset([D1, D2])]
            elif k1 == "1" and k2 == "3a":
                i1, i2, i3, x, y, R12, R13, R23 = inf2
                k_idx = inf1[0]
                if k_idx == i1:
                    seq = [frozenset([gl[i1], R23]), frozenset([gl[i1], D2])]
                elif k_idx == i2:
                    seq = [frozenset([gl[i1], gl[i2], R13]), frozenset([gl[i2], R12, R13]), frozenset([gl[i2], D2])]
                else:
                    seq = [frozenset([gl[i1], gl[i3], R12]), frozenset([gl[i3], R12, R13]), frozenset([gl[i3], D2])]
            elif k1 == "1" and k2 == "3b":
                i1, i2, i3, x, y, R13, R23 = inf2
                k_idx = inf1[0]
                if k_idx == i1:
                    seq = [frozenset([gl[i1], R23]), frozenset([gl[i1], D2])]
                elif k_idx == i2:
                    seq = [frozenset([gl[i2], R13]), frozenset([gl[i2], D2])]
                else:
                    seq = [frozenset([gl[i1], gl[i3], R23]), frozenset([gl[i3], D2])]
            elif k1 == "2" and k2 == "2":
                s1, s2 = set(inf1), set(inf2)
                common = s1 & s2
                assert len(common) == 1
                c_i = next(iter(common))
                o2 = next(iter(s2 - common))
                seq = [frozenset([gl[c_i], gl[o2], D1]), frozenset([D1, D2])]
            elif k1 == "2" and k2 == "3a":
                i1, i2, i3, x, y, R12, R13, R23 = inf2
                pair = set(inf1)
                if pair == {i2, i3}:
                    seq = [frozenset([gl[i1], D1]), frozenset([D1, D2])]
                elif pair == {i1, i2}:
                    seq = [frozenset([gl[i1], gl[i3], D1]), frozenset([D1, R13]), frozenset([D1, D2])]
                else:
                    assert pair == {i1, i3}
                    seq = [frozenset([gl[i1], gl[i2], D1]), frozenset([D1, R12]), frozenset([D1, D2])]
            elif k1 == "2" and k2 == "3b":
                i1, i2, i3, x, y, R13, R23 = inf2
                pair = set(inf1)
                if pair == {i2, i3}:
                    seq = [frozenset([gl[i1], D1]), frozenset([D1, D2])]
                else:
                    assert pair == {i1, i3}
                    seq = [frozenset([gl[i2], D1]), frozenset([D1, D2])]
            else:
                raise AssertionError(f"Unexpected pair {(k1, k2)}")
            pair_tag = f"{k1}+{k2}"
            assert pair_tag in ("1+1", "1+2", "1+3a", "1+3b", "2+2", "2+3a", "2+3b")
    end_G = verify_res3_seq(G, seq)
    assert len(end_G) <= len(H) <= 2
    assert subsumes_set(end_G, H)
    return seq


def simulate_sem3_to_res3(F, sem_seq):
    """Full Theorem simulation of a complete semantic 3-sequence into pure resolution 3-sequence."""
    F = frozenset(F)
    assert sem_seq[0] == frozenset()
    assert frozenset() in sem_seq[-1]
    clean = [frozenset(C for C in S if not is_taut(C)) for S in sem_seq]
    assert all(len(S) <= 3 for S in clean)

    cur_G = frozenset()
    full_res = [cur_G]
    i = 1
    p = len(clean)
    while i < p:
        prev_F = clean[i - 1]
        nxt_F = clean[i]
        assert len(cur_G) <= len(prev_F) <= 3 and subsumes_set(cur_G, prev_F)
        # Check if download step (strictly one new clause in F)
        added = nxt_F - prev_F
        removed = prev_F - nxt_F
        if len(removed) == 0 and len(added) == 0:
            i += 1
            continue
        if len(removed) == 0 and len(added) == 1 and next(iter(added)) in F:
            C = next(iter(added))
            if not any(g.issubset(C) for g in cur_G):
                cur_G = cur_G | {C}
                assert len(cur_G) <= 3
                full_res.append(cur_G)
            i += 1
            continue
        # Inference step: verify prev_F |= nxt_F
        assert all(models_clause(prev_F, D, set()) for D in nxt_F)
        if frozenset() in nxt_F:
            seq = simulate_lemma2(cur_G, frozenset([frozenset()]))
            full_res.extend(seq)
            cur_G = seq[-1] if seq else cur_G
            break
        # If |nxt_F| == 3, skip forward to first j >= i with bot in clean[j] or |clean[j]| <= 2
        j = i
        while len(clean[j]) == 3 and frozenset() not in clean[j]:
            assert all(models_clause(clean[j], D, set()) for D in clean[j + 1])
            j += 1
        target = frozenset([frozenset()]) if frozenset() in clean[j] else clean[j]
        seq = simulate_lemma2(cur_G, target)
        full_res.extend(seq)
        cur_G = seq[-1] if seq else cur_G
        if frozenset() in target:
            break
        i = j + 1

    # Verify full_res is a valid complete resolution 3-sequence for F
    assert full_res[0] == frozenset()
    assert frozenset() in full_res[-1]
    for idx in range(1, len(full_res)):
        prev = full_res[idx - 1]
        nxt = full_res[idx]
        assert len(nxt) <= 3
        diff = nxt - prev
        assert len(diff) <= 1
        if len(diff) == 1:
            R = next(iter(diff))
            if R in F and len(prev - nxt) == 0:
                continue
            verify_res3_seq(prev, [nxt])
    return full_res


def test_lemma1_and_lemma2(rng):
    # Test handcrafted Type 3a and 3b + ALL 7 pairs + edge cases
    c1_3a = frozenset([1, 3])
    c2_3a = frozenset([-1, 2, 4])
    c3_3a = frozenset([-1, -2, 5])
    G_3a = frozenset([c1_3a, c2_3a, c3_3a])
    D_3a = frozenset([3, 4, 5])
    R12 = frozenset([2, 3, 4])
    R13 = frozenset([-2, 3, 5])
    R23 = frozenset([-1, 4, 5])
    assert classify_pi(G_3a, D_3a)[0] == "3a"
    for H in [
        frozenset(),
        frozenset([D_3a]),
        frozenset([c1_3a, D_3a]),
        frozenset([c2_3a, D_3a]),
        frozenset([c3_3a, D_3a]),
        frozenset([R23, D_3a]),
        frozenset([R12, D_3a]),
        frozenset([R13, D_3a]),
        frozenset([R12, R13]),
    ]:
        simulate_lemma2(G_3a, H)

    c1_3b = frozenset([1, 3])
    c2_3b = frozenset([2, 4])
    c3_3b = frozenset([-1, -2, 5])
    G_3b = frozenset([c1_3b, c2_3b, c3_3b])
    D_3b = frozenset([3, 4, 5])
    R13b = frozenset([-2, 3, 5])
    R23b = frozenset([-1, 4, 5])
    assert classify_pi(G_3b, D_3b)[0] == "3b"
    for H in [
        frozenset([D_3b]),
        frozenset([c1_3b, D_3b]),
        frozenset([c2_3b, D_3b]),
        frozenset([c3_3b, D_3b]),
        frozenset([R23b, D_3b]),
        frozenset([R13b, D_3b]),
    ]:
        simulate_lemma2(G_3b, H)

    # Also test random 3-clause sets over 4 vars (exhaustive prime implicate classification + pair sim)
    checked_G = 0
    checked_pairs = 0
    pair_counts = {}
    vs = [1, 2, 3, 4]
    clause_pool = []
    for sz in (1, 2, 3):
        for comb in itertools.combinations(vs, sz):
            for signs in itertools.product((1, -1), repeat=sz):
                clause_pool.append(frozenset(v * s for v, s in zip(comb, signs)))
    # Include clash-rich 3-clause sets
    for _ in range(250):
        if checked_G < 100:
            # Sample 3 clauses over {1,2,3}
            pool = [c for c in clause_pool if all(abs(x) <= 3 for x in c)]
        else:
            pool = clause_pool
        G = frozenset(rng.sample(pool, rng.choice([2, 3, 3, 3])))
        pis = all_prime_implicates(G)
        kinds = [classify_pi(G, D)[0] for D in pis]
        assert sum(1 for k in kinds if k in ("3a", "3b")) <= 1
        for D in pis:
            simulate_lemma2(G, frozenset([D]))
            checked_pairs += 1
        for i in range(len(pis)):
            for j in range(i + 1, min(len(pis), i + 4)):
                D1, D2 = pis[i], pis[j]
                simulate_lemma2(G, frozenset([D1, D2]))
                k1, k2 = sorted([kinds[i], kinds[j]])
                tag = f"{k1}+{k2}"
                pair_counts[tag] = pair_counts.get(tag, 0) + 1
                checked_pairs += 1
        checked_G += 1
    return checked_G, checked_pairs, pair_counts


def test_end_to_end_sem3_simulations():
    # 1. A_2
    A2 = frozenset([
        frozenset([1, 2]), frozenset([1, -2]),
        frozenset([-1, 2]), frozenset([-1, -2]),
    ])
    sem_A2 = [
        frozenset(),
        frozenset([frozenset([1, 2])]),
        frozenset([frozenset([1, 2]), frozenset([1, -2])]),
        frozenset([frozenset([1])]),
        frozenset([frozenset([1]), frozenset([-1, 2])]),
        frozenset([frozenset([1]), frozenset([-1, 2]), frozenset([-1, -2])]),
        frozenset([frozenset()]),
    ]
    simulate_sem3_to_res3(A2, sem_A2)

    # 2. Forced Type 1+3a (k=2) and Type 2+3a ({1,2}) contraction steps!
    # Start from G_3a = {{1,3}, {-1,2,4}, {-1,-2,5}}, infer {{ -1,2,4}, {3,4,5}} (1+3a k=2),
    # then finish using {-3}, {-4}, {-5}
    c1 = frozenset([1, 3])
    c2 = frozenset([-1, 2, 4])
    c3 = frozenset([-1, -2, 5])
    F = frozenset([c1, c2, c3, frozenset([-3]), frozenset([-4]), frozenset([-5])])
    sem_3a = [
        frozenset(),
        frozenset([c1]),
        frozenset([c1, c2]),
        frozenset([c1, c2, c3]),
        frozenset([c2, frozenset([3, 4, 5])]),  # Type 1+3a k=2!
        frozenset([frozenset([3, 4, 5])]),
        frozenset([frozenset([3, 4, 5]), frozenset([-3])]),
        frozenset([frozenset([4, 5])]),
        frozenset([frozenset([4, 5]), frozenset([-4])]),
        frozenset([frozenset([5])]),
        frozenset([frozenset([5]), frozenset([-5])]),
        frozenset([frozenset()]),
    ]
    simulate_sem3_to_res3(F, sem_3a)

    # 3. Also test merging consecutive |F_i| == 3 inference steps + Type 2+3a ({1,2})
    sem_merge = [
        frozenset(),
        frozenset([c1]),
        frozenset([c1, c2]),
        frozenset([c1, c2, c3]),
        frozenset([c1, c3, frozenset([2, 3, 4])]),  # |F_i|=3 -> skipped & merged!
        frozenset([frozenset([2, 3, 4]), frozenset([3, 4, 5])]),  # Type 2+3a ({1,2})!
        frozenset([frozenset([3, 4, 5])]),
        frozenset([frozenset([3, 4, 5]), frozenset([-3])]),
        frozenset([frozenset([4, 5])]),
        frozenset([frozenset([4, 5]), frozenset([-4])]),
        frozenset([frozenset([5])]),
        frozenset([frozenset([5]), frozenset([-5])]),
        frozenset([frozenset()]),
    ]
    simulate_sem3_to_res3(F, sem_merge)
    return 3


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
    rng = random.Random(131076273)

    ng, np, pc = test_lemma1_and_lemma2(rng)
    print(f"[OK] lemma1_and_lemma2: G_sets={ng}, pairs={np}, pair_counts={sorted(pc.items())}")

    ne = test_end_to_end_sem3_simulations()
    print(f"[OK] end_to_end_sem3_simulations: {ne} formulas")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
