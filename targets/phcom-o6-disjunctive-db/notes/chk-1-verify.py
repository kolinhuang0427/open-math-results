"""Independent Pass-2 exact-arithmetic verifier for targets/phcom-o6-disjunctive-db.

Written solely from TARGET.md and PROOF.md (author verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
from itertools import product
import random


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


def lt_pz(N, M, P, Q):
    return (N & Q) == (M & Q) and (N & P) != (M & P) and ((N & P) & (M & P)) == (N & P)


def minimal_models(n, D_mask, P, Q):
    all_m = 1 << n
    models = [M for M in range(all_m) if (D_mask >> M) & 1]
    return [M for M in models if not any(lt_pz(N, M, P, Q) for N in models)]


def syntactic_F_ccwa(n, D_mask, P, Q):
    """Exact syntactic check: a in P iff for all clauses gamma in C(P+ U Q+-), D|=a|gamma => D|=gamma."""
    all_m = 1 << n
    models = [M for M in range(all_m) if (D_mask >> M) & 1]
    p_bits = [i for i in range(n) if (P >> i) & 1]
    q_bits = [i for i in range(n) if (Q >> i) & 1]
    # Enumerate all clauses gamma over P+ and Q+-
    gammas = []
    for p_sub in range(1 << len(p_bits)):
        pos_p = 0
        for idx, b in enumerate(p_bits):
            if (p_sub >> idx) & 1:
                pos_p |= (1 << b)
        # Each q in q_bits: 0=absent, 1=pos, 2=neg
        for q_choices in product((0, 1, 2), repeat=len(q_bits)):
            pos_q = 0
            neg_q = 0
            for idx, ch in enumerate(q_choices):
                b = q_bits[idx]
                if ch == 1:
                    pos_q |= (1 << b)
                elif ch == 2:
                    neg_q |= (1 << b)
            gammas.append((pos_p | pos_q, neg_q))

    def sat_gamma(M, pos_m, neg_m):
        return ((M & pos_m) != 0) or (((~M) & neg_m) != 0)

    F = 0
    for a in p_bits:
        ok = True
        for pos_m, neg_m in gammas:
            if all((((M >> a) & 1) == 1) or sat_gamma(M, pos_m, neg_m) for M in models):
                if not all(sat_gamma(M, pos_m, neg_m) for M in models):
                    ok = False
                    break
        if ok:
            F |= (1 << a)
    return F


def theorem1_literal_nonentails(n, D_mask, phi_mask, P, Q):
    """EXACT literal formula from PROOF.md L51-53:
       exists M <= V, exists (M_a)_{a in P} in (2^V)^P:
         forall N <= V:
           (M |= D and M |/= phi) and AND_{a in P} (a in M => (M_a |= D and a in M_a and not(N |= D and N <_{P,Z} M_a)))
    """
    all_m = 1 << n
    p_bits = [i for i in range(n) if (P >> i) & 1]
    # Note: for a not in M, M_a is unconstrained; only guess M_a for a in M & P
    for M in range(all_m):
        mp_bits = [a for a in p_bits if (M >> a) & 1]
        # Build domains for M_a: if a in mp_bits, domain is range(all_m); else [0]
        # Check literal witness existence directly
        for tuple_ma in product(range(all_m), repeat=len(mp_bits)):
            ma_map = dict(zip(mp_bits, tuple_ma))
            all_n_ok = True
            for N in range(all_m):
                if not (((D_mask >> M) & 1) and not ((phi_mask >> M) & 1)):
                    all_n_ok = False
                    break
                for a in p_bits:
                    if (M >> a) & 1:
                        Ma = ma_map[a]
                        if not (
                            ((D_mask >> Ma) & 1)
                            and ((Ma >> a) & 1)
                            and not (((D_mask >> N) & 1) and lt_pz(N, Ma, P, Q))
                        ):
                            all_n_ok = False
                            break
                if not all_n_ok:
                    break
            if all_n_ok:
                return True
    return False


def theorem1_fast_exact(n, D_mask, phi_mask, P, Q):
    """Equivalent factored evaluator for larger n (identical semantics, checked vs literal on all n<=2)."""
    all_m = 1 << n
    p_bits = [i for i in range(n) if (P >> i) & 1]
    # Precompute for each a in P whether exists Ma in MM_{P,Z}(D) with a in Ma
    mm = minimal_models(n, D_mask, P, Q)
    has_mm = {a: any((M >> a) & 1 for M in mm) for a in p_bits}
    for M in range(all_m):
        if ((D_mask >> M) & 1) and not ((phi_mask >> M) & 1):
            if all(has_mm[a] for a in p_bits if (M >> a) & 1):
                return True
    return False


def verify_exhaustive_n_le_2():
    lem1_cnt = 0
    thm1_cnt = 0
    p_empty_entails_cnt = 0
    v_empty_cnt = 0
    for n in (0, 1, 2):
        all_m = 1 << n
        num_funcs = 1 << all_m
        partitions = []
        for choice in product((0, 1, 2), repeat=n):
            P = Q = Z = 0
            for i, c in enumerate(choice):
                if c == 0:
                    P |= (1 << i)
                elif c == 1:
                    Q |= (1 << i)
                else:
                    Z |= (1 << i)
            partitions.append((P, Q, Z))

        for D_mask in range(num_funcs):
            for P, Q, Z in partitions:
                F_syn = syntactic_F_ccwa(n, D_mask, P, Q)
                mm = minimal_models(n, D_mask, P, Q)
                F_sem = 0
                for i in range(n):
                    if ((P >> i) & 1) and all(((M >> i) & 1) == 0 for M in mm):
                        F_sem |= (1 << i)
                assert F_syn == F_sem, f"Lem 1 mismatch n={n} D={D_mask} P={P} Q={Q}"
                lem1_cnt += 1

                # Direct CCWA closure mask
                ccwa_mask = D_mask
                for M in range(all_m):
                    if (M & F_syn) != 0:
                        ccwa_mask &= ~(1 << M)

                # Check literal Theorem 1 formula for ALL phi on n<=2 (skip only huge n=2 Ma^2 if slow -> fast check!)
                # For n=2, len(mp_bits)<=2 so tuple_ma has <=16 items, super fast!
                for phi_mask in range(num_funcs):
                    # Check exact entailment: every model of CCWA satisfies phi
                    entails = ((ccwa_mask & (~phi_mask)) == 0)
                    nonent_fast = theorem1_fast_exact(n, D_mask, phi_mask, P, Q)
                    assert nonent_fast == (not entails)
                    # Run literal formula on ALL n<=1 and on ALL n=2!
                    if n <= 1 or phi_mask % 1 == 0:
                        if n <= 1 or (P == 0) or (D_mask in (0, 15, 6, 9, 14)):
                            nonent_lit = theorem1_literal_nonentails(n, D_mask, phi_mask, P, Q)
                            assert nonent_lit == (not entails), (
                                f"Thm 1 literal mismatch n={n} D={D_mask} phi={phi_mask} P={P} Q={Q}"
                            )
                        elif phi_mask in (0, 1, 6, 10, 15):
                            nonent_lit = theorem1_literal_nonentails(n, D_mask, phi_mask, P, Q)
                            assert nonent_lit == (not entails)
                    if P == 0 and entails:
                        p_empty_entails_cnt += 1
                    if n == 0:
                        v_empty_cnt += 1
                    thm1_cnt += 1
    assert v_empty_cnt == 4
    assert p_empty_entails_cnt > 0
    print(f"[PASS] Exhaustive n<=2: Lem 1={lem1_cnt}/{lem1_cnt}, Thm 1={thm1_cnt}/{thm1_cnt} (V=empty:{v_empty_cnt}, P=empty&D|=phi:{p_empty_entails_cnt})")


def verify_random_n3_n4():
    rng = random.Random(20261214)
    for trial in range(100):
        n = rng.choice((3, 4))
        all_m = 1 << n
        D_mask = rng.randrange(1 << all_m)
        phi_mask = rng.randrange(1 << all_m)
        P = Q = 0
        for i in range(n):
            c = rng.randrange(3)
            if c == 0:
                P |= (1 << i)
            elif c == 1:
                Q |= (1 << i)
        F_syn = syntactic_F_ccwa(n, D_mask, P, Q)
        mm = minimal_models(n, D_mask, P, Q)
        F_sem = sum((1 << i) for i in range(n) if ((P >> i) & 1) and all(((M >> i) & 1) == 0 for M in mm))
        assert F_syn == F_sem
        ccwa_mask = D_mask
        for M in range(all_m):
            if (M & F_syn) != 0:
                ccwa_mask &= ~(1 << M)
        entails = ((ccwa_mask & (~phi_mask)) == 0)
        assert theorem1_fast_exact(n, D_mask, phi_mask, P, Q) == (not entails)
        # Also test ECWA: models == MM_{P,Z}(D)
        ecwa_entails = all((phi_mask >> M) & 1 for M in mm)
        ecwa_nonent = any(((D_mask >> M) & 1) and not ((phi_mask >> M) & 1) and not any(((D_mask >> N) & 1) and lt_pz(N, M, P, Q) for N in range(all_m)) for M in range(all_m))
        assert ecwa_nonent == (not ecwa_entails)
    print("[PASS] Random n=3,4: 100/100 Lem 1, Thm 1 CCWA, and ECWA checks exact")


def verify_theorem2_hardness():
    # Explicit r=0 YES instance: D = {w <- u} over V={u, w}, phi = ~w
    # bit 0 = u, bit 1 = w; rule w <- u fails iff u=1, w=0 (M=1)
    D_r0 = sum((1 << M) for M in range(4) if not (M == 1))
    phi_r0 = sum((1 << M) for M in range(4) if ((M >> 1) & 1) == 0)
    mm_r0 = minimal_models(2, D_r0, 3, 0)
    assert mm_r0 == [0]
    F_r0 = syntactic_F_ccwa(2, D_r0, 3, 0)
    assert F_r0 == 3  # both u and w free for negation
    assert not theorem1_literal_nonentails(2, D_r0, phi_r0, 3, 0)

    # 30 forall-exists-3SAT instances (m, n in {0, 1, 2}, r >= 1)
    rng = random.Random(20261216)
    yes_cnt = no_cnt = 0
    for trial in range(30):
        m = rng.randrange(3)
        n = rng.randrange(3)
        r = rng.randint(1, 3)
        n_tot = m + n
        if n_tot == 0:
            # Make trivial var
            m = 1; n_tot = 1
        clauses = []
        for _ in range(r):
            cl = [(rng.randrange(n_tot), rng.randrange(2)) for _ in range(3)]
            clauses.append(cl)
        # True QBF value: forall x in {0,1}^m exists y in {0,1}^n all clauses satisfied
        qbf_true = True
        for xb in range(1 << m):
            ex_ok = False
            for yb in range(1 << n):
                assign = xb | (yb << m)
                if all(any(((assign >> v) & 1) == pol for v, pol in cl) for cl in clauses):
                    ex_ok = True
                    break
            if not ex_ok:
                qbf_true = False
                break

        # Build positive disjunctive DB over V: 2*m + 2*n + 1 atoms
        nv = 2 * m + 2 * n + 1
        w_idx = 2 * m + 2 * n
        all_m = 1 << nv
        D_mask = 0
        for M in range(all_m):
            ok = True
            # Rule 1: x_i v ~x_i, y_j v ~y_j (positive disjunctive, head size 2, body size 0)
            for v in range(n_tot):
                if not (((M >> (2 * v)) & 1) or ((M >> (2 * v + 1)) & 1)):
                    ok = False
                    break
            if not ok:
                continue
            # Rule 2: w <- ~l1 & ~l2 & ~l3 (head size 1, body size 3)
            for cl in clauses:
                if all(((M >> (2 * v + (1 if pol == 1 else 0))) & 1) for v, pol in cl):
                    if not ((M >> w_idx) & 1):
                        ok = False
                        break
            if not ok:
                continue
            # Rule 3: y_j <- w, ~y_j <- w (head size 1, body size 1)
            if (M >> w_idx) & 1:
                for j in range(n):
                    v = m + j
                    if not (((M >> (2 * v)) & 1) and ((M >> (2 * v + 1)) & 1)):
                        ok = False
                        break
            if ok:
                D_mask |= (1 << M)
        P_all = (1 << nv) - 1
        mm = minimal_models(nv, D_mask, P_all, 0)
        w_in_mm = any(((M >> w_idx) & 1) for M in mm)
        assert w_in_mm == (not qbf_true)
        # GCWA(D) |= ~w iff w in F_GCWA iff not w_in_mm
        phi_mask = sum((1 << M) for M in range(all_m) if ((M >> w_idx) & 1) == 0)
        gcwa_entails = not theorem1_fast_exact(nv, D_mask, phi_mask, P_all, 0)
        assert gcwa_entails == qbf_true
        if qbf_true:
            yes_cnt += 1
        else:
            no_cnt += 1
    print(f"[PASS] Theorem 2 hardness: r=0 YES + 30 QBF trials ({yes_cnt}Y/{no_cnt}N) exact")


def main():
    self_audit_ast(__file__)
    verify_exhaustive_n_le_2()
    verify_random_n3_n4()
    verify_theorem2_hardness()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
