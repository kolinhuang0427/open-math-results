#!/usr/bin/env python3
"""
Exact zero-float, zero-truediv verifier for:
  Stefan Dantchev & Barnaby Martin, "Relativization makes contradictions harder
  for Resolution" (arXiv:1304.4287v2 / APAL 165(3):837-857, 2014, Section 6,
  APALfinal.tex lines 1063-1072).

Pure Python standard library; zero float literals, zero float() calls, zero `/` (ast.Div).

Verifies:
  0. Self-AST zero-float and zero-truediv audit.
  1. Primary-source specification & typo check:
     - Literal line 1068 (`i in [k]`) is satisfiable for all k >= 1, n >= k (explicit witness,
       even with line 1069 middle-layer propagation quantified over all i in [k+1]).
     - Intended PHP_{k+1,n,k} (`i in [k+1]`) has exact clause count C(k+1,2)*n + k*C(n,2) + (k+1) + (k+1)*n.
  2. Theorem 1 (Disproof of Dantchev-Martin Conjecture — FPT Pure Binary Resolution):
     - Builds explicit pure binary Resolution refutations (ZERO weakening steps,
       ZERO parameterized axioms, ZERO tautological resolvents) for:
         k in {1, 2, 3, 4}, n in {1, 2, 3, 4, 5, 6, 8, 10, 12}
         and k = 5, n in {1, 3, 6, 8}.
     - Independently checks every step of every proof from axioms to the empty clause.
     - Verifies exact closed-form step bound, max clause width <= (k+1)*n + k + 1,
       and exact quadratic growth (constant second differences) in n for fixed k.
  3. Theorem 2 (Tree-Like p-Res*(1) Non-FPT Lower Bound — Lemmas 1 & 2):
     - Lemma 1(1): Exact verification that rho(PHP_{k+1,n,k}) == PHP_{k'+1,m,k'}
       exhaustively on (k=2,n=4,m=2) & (k=3,n=5,m=2), and on 200 random restrictions
       for (k=4,n=16,m=4) & (k=5,n=20,m=4).
     - Lemma 1(2): Exact integer cross-multiplied survival probability verification
       over ALL 1,120 restrictions at (k=4,n=8,m=3) for Case 1, Case 2 distinct,
       and Case 2 single-hole parameterized clauses, plus arithmetic check for k=1..200.
     - Lemma 2: Exact Fraction verification of Delayer consistency, leaf probabilities
       summing to 1, and max leaf probability <= max(q^t, (1-q)^(m-t)) across both
       pigeon-first and hole-killing Q-first Prover decision trees on PHP_{2,4,1} & PHP_{3,4,2}.
"""

import ast
import math
import os
import random
from fractions import Fraction
from itertools import combinations, permutations


# ---------------------------------------------------------------------------
# 0. Self-AST Zero-Float and Zero-TrueDiv Audit
# ---------------------------------------------------------------------------

def check_ast_zero_float_and_truediv(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True division '/' (ast.Div) at line {node.lineno}")
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "float":
                raise AssertionError(f"float() call at line {node.lineno}")
            if isinstance(fn, ast.Attribute) and fn.attr == "float":
                raise AssertionError(f".float() call at line {node.lineno}")
    print("[0] AST_ZERO_FLOAT_AND_TRUEDIV_OK")


# ---------------------------------------------------------------------------
# 1. Formula Builder & Primary-Source Typo Verification
# ---------------------------------------------------------------------------

def var_P(k, n, i, j):
    """1-indexed literal ID for P_{i,j} with 0 <= i <= k, 0 <= j < n."""
    return 1 + i * n + j


def var_Q(k, n, j, l):
    """1-indexed literal ID for Q_{j,l} with 0 <= j < n, 0 <= l < k."""
    return 1 + (k + 1) * n + j * k + l


def build_php_3layer(k, n, literal_typo=False):
    """Returns exact list of frozenset clauses of PHP_{k+1,n,k}."""
    clauses = []
    # (1) Layer-1 injectivity: ~P_{i,j} v ~P_{i',j}
    for j in range(n):
        for i in range(k + 1):
            for i2 in range(i + 1, k + 1):
                clauses.append(frozenset([-var_P(k, n, i, j), -var_P(k, n, i2, j)]))
    # (2) Layer-2 injectivity: ~Q_{j,l} v ~Q_{j',l}
    for l in range(k):
        for j in range(n):
            for j2 in range(j + 1, n):
                clauses.append(frozenset([-var_Q(k, n, j, l), -var_Q(k, n, j2, l)]))
    p_cnt = k if literal_typo else k + 1
    # (3) Pigeon totality: \/_{j} P_{i,j}
    for i in range(p_cnt):
        clauses.append(frozenset(var_P(k, n, i, j) for j in range(n)))
    # (4) Middle-layer propagation: ~P_{i,j} v \/_{l} Q_{j,l} (quantified over all i in [k+1])
    for i in range(k + 1):
        for j in range(n):
            clauses.append(frozenset([-var_P(k, n, i, j)] + [var_Q(k, n, j, l) for l in range(k)]))
    return clauses


def verify_primary_source_spec():
    print("\n=== [1] Primary-Source Specification & Typo Verification ===")
    for k in range(1, 6):
        for n in range(k, k + 5):
            # Literal typo i in [k] is SAT via explicit witness P_{i,i}=Q_{i,i}=1 for i < k
            cls_typo = build_php_3layer(k, n, literal_typo=True)
            true_vars = {var_P(k, n, i, i) for i in range(k)} | {var_Q(k, n, i, i) for i in range(k)}
            for c in cls_typo:
                sat = any((lit > 0 and lit in true_vars) or (lit < 0 and (-lit) not in true_vars) for lit in c)
                assert sat, f"Literal typo witness failed at k={k}, n={n}, c={c}"
            # Intended i in [k+1] exact clause count
            cls_int = build_php_3layer(k, n, literal_typo=False)
            expected = math.comb(k + 1, 2) * n + k * math.comb(n, 2) + (k + 1) + (k + 1) * n
            assert len(cls_int) == expected and len(set(cls_int)) == expected
    print("  PASS: Literal typo (`i in [k]`) explicitly SAT for k=1..5, n=k..k+4; intended clause counts exact.")


# ---------------------------------------------------------------------------
# 2. Theorem 1: Pure Binary Resolution Generator & Independent Verifier
# ---------------------------------------------------------------------------

def generate_fpt_res1_proof(k, n):
    """Generates explicit pure binary Resolution refutation (ZERO weakening, ZERO param axioms).

    Returns (axioms_set, proof_steps) where each entry of proof_steps is
      ("AX", clause) or ("RES", clause, idx1, idx2, pivot).
    """
    axioms_list = build_php_3layer(k, n, literal_typo=False)
    axioms_set = set(axioms_list)
    proof = []
    clause_to_idx = {}

    def ensure_ax(c):
        if c not in clause_to_idx:
            assert c in axioms_set
            clause_to_idx[c] = len(proof)
            proof.append(("AX", c))
        return clause_to_idx[c]

    def resolve(idx1, idx2, piv):
        c1 = proof[idx1][1]
        c2 = proof[idx2][1]
        assert piv in c1 and (-piv) in c2
        out = (c1 - {piv}) | (c2 - {-piv})
        assert not any((-x) in out for x in out), "Tautological resolvent!"
        if out not in clause_to_idx:
            clause_to_idx[out] = len(proof)
            proof.append(("RES", out, idx1, idx2, piv))
        return clause_to_idx[out]

    D = {}
    all_L = frozenset(range(k))

    # Base s = 1
    for i in range(k + 1):
        S = frozenset([i])
        cur = ensure_ax(frozenset(var_P(k, n, i, j) for j in range(n)))
        D[(S, 0, all_L)] = cur
        for t in range(1, n + 1):
            j_star = t - 1
            piv = var_P(k, n, i, j_star)
            if piv in proof[cur][1]:
                ax = ensure_ax(frozenset([-piv] + [var_Q(k, n, j_star, l) for l in range(k)]))
                cur = resolve(cur, ax, piv)
            D[(S, t, all_L)] = cur

    # Inductive step s = 2 .. k + 1
    for s in range(2, k + 2):
        for S_tup in combinations(range(k + 1), s):
            S = frozenset(S_tup)
            for L0_tup in combinations(range(k), k + 1 - s):
                L0 = frozenset(L0_tup)
                i0 = S_tup[0]
                cur = ensure_ax(frozenset(var_P(k, n, i0, j) for j in range(n)))
                D[(S, 0, L0)] = cur
                for t in range(1, n + 1):
                    j_star = t - 1
                    for i_star in S_tup:
                        p_piv = var_P(k, n, i_star, j_star)
                        if p_piv not in proof[cur][1]:
                            continue
                        E = ensure_ax(frozenset([-p_piv] + [var_Q(k, n, j_star, l) for l in range(k)]))
                        S_sub = S - {i_star}
                        for l_star in range(k):
                            if l_star in L0:
                                continue
                            q_piv = var_Q(k, n, j_star, l_star)
                            if q_piv not in proof[E][1]:
                                continue
                            F = D[(S_sub, t - 1, L0 | {l_star})]
                            for j in range(t - 1):
                                q_old = var_Q(k, n, j, l_star)
                                if q_old in proof[F][1]:
                                    ax_q = ensure_ax(frozenset([-q_old, -q_piv]))
                                    F = resolve(F, ax_q, q_old)
                            for i in S_sub:
                                p_old = var_P(k, n, i, j_star)
                                if p_old in proof[F][1]:
                                    ax_p = ensure_ax(frozenset([-p_old, -p_piv]))
                                    F = resolve(F, ax_p, p_old)
                            if (-q_piv) in proof[F][1]:
                                E = resolve(E, F, q_piv)
                            else:
                                E = F
                                break
                        if (-p_piv) in proof[E][1]:
                            cur = resolve(cur, E, p_piv)
                        else:
                            cur = E
                            break
                    D[(S, t, L0)] = cur

    final_idx = D[(frozenset(range(k + 1)), n, frozenset())]
    return axioms_set, proof, final_idx


def independent_check_res1_proof(axioms_set, proof, final_idx):
    """Independent from-scratch verifier for pure binary Resolution proofs."""
    res_steps = 0
    max_width = 0
    total_symbols = 0
    for idx, step in enumerate(proof):
        kind = step[0]
        cl = step[1]
        assert not any((-x) in cl for x in cl), f"Tautology at step {idx}"
        w = len(cl)
        if w > max_width:
            max_width = w
        total_symbols += w
        if kind == "AX":
            assert cl in axioms_set, f"Non-axiom at step {idx}"
        elif kind == "RES":
            _, _, i1, i2, piv = step
            assert 0 <= i1 < idx and 0 <= i2 < idx
            c1 = proof[i1][1]
            c2 = proof[i2][1]
            assert piv in c1 and (-piv) in c2
            expected = (c1 - {piv}) | (c2 - {-piv})
            assert cl == expected, f"Bad resolvent at step {idx}"
            res_steps += 1
        else:
            raise AssertionError(f"Unknown rule {kind}")
    assert proof[final_idx][1] == frozenset(), "Final clause is not empty!"
    return res_steps, max_width, total_symbols


def exact_step_upper_bound(k, n):
    """Closed-form integer bound from Theorem 1."""
    exact_sum = (k + 1) * n
    for s in range(2, k + 2):
        exact_sum += math.comb(k + 1, s) * math.comb(k, k + 1 - s) * ((s * (s - 1) // 2) * n * n + (s ** 3) * n)
    coarse = math.comb(2 * k + 1, k + 1) * ((k * (k + 1) // 2) * n * n + ((k + 1) ** 3) * n)
    assert exact_sum <= coarse
    return exact_sum, coarse


def verify_theorem_1():
    print("\n=== [2] Verifying Theorem 1 (FPT Pure Binary Resolution Refutation of PHP_{k+1,n,k}) ===")
    for k in [1, 2, 3, 4]:
        counts = []
        for n in [1, 2, 3, 4, 5, 6, 8, 10, 12]:
            ax, proof, fidx = generate_fpt_res1_proof(k, n)
            steps, max_w, tot_sym = independent_check_res1_proof(ax, proof, fidx)
            exact_ub, coarse_ub = exact_step_upper_bound(k, n)
            assert steps <= exact_ub <= coarse_ub, f"Bound failed at k={k}, n={n}: {steps} > {exact_ub}"
            assert max_w <= (k + 1) * n + k + 1, f"Width failed at k={k}, n={n}: {max_w}"
            counts.append((n, steps, max_w))
        # Verify exact quadratic growth in n for n in [6, 8, 10, 12] (constant 2nd differences!)
        s6, s8, s10, s12 = counts[5][1], counts[6][1], counts[7][1], counts[8][1]
        d2_a = (s10 - s8) - (s8 - s6)
        d2_b = (s12 - s10) - (s10 - s8)
        assert d2_a == d2_b, f"Expected constant 2nd difference at k={k}, got {d2_a} vs {d2_b}"
        print(f"  PASS k={k}: n=1..12 verified (0 weakening, 0 param); n=12 steps={s12} <= bound={exact_step_upper_bound(k, 12)[0]}, 2nd-diff={d2_a}")

    for n in [1, 3, 6, 8]:
        ax, proof, fidx = generate_fpt_res1_proof(5, n)
        steps, max_w, _ = independent_check_res1_proof(ax, proof, fidx)
        exact_ub, _ = exact_step_upper_bound(5, n)
        assert steps <= exact_ub and max_w <= 6 * n + 6
    print(f"  PASS k=5: n in {{1,3,6,8}} independently verified (n=8 steps={steps} <= bound={exact_ub}).")


# ---------------------------------------------------------------------------
# 3. Theorem 2: Exact Verification of Lemma 1 & Lemma 2
# ---------------------------------------------------------------------------

def apply_restriction_to_clauses(clauses, rho):
    """Apply partial assignment rho (dict var -> 0/1) to CNF clauses."""
    out = set()
    for c in clauses:
        sat = False
        rem = []
        for lit in c:
            v = abs(lit)
            if v in rho:
                val = rho[v] if lit > 0 else (1 - rho[v])
                if val == 1:
                    sat = True
                    break
            else:
                rem.append(lit)
        if not sat:
            out.add(frozenset(rem))
    return out


def make_lemma1_restriction(k, n, pi, S_set):
    """Build exact restriction rho(pi, S) from Lemma 1 (0-indexed)."""
    r = k // 2
    rho = {}
    for i in range(r):
        j_hit = pi[i]
        rho[var_P(k, n, i, j_hit)] = 1
        rho[var_Q(k, n, j_hit, i)] = 1
        for j in range(n):
            if j != j_hit:
                rho[var_P(k, n, i, j)] = 0
                rho[var_Q(k, n, j, i)] = 0
    for i in range(r, k + 1):
        for j in range(n):
            if j not in S_set:
                rho[var_P(k, n, i, j)] = 0
    for l in range(r, k):
        for j in range(n):
            if j not in S_set:
                rho[var_Q(k, n, j, l)] = 0
    return rho


def verify_lemma_1():
    print("\n=== [3a] Verifying Lemma 1 (Matching-and-Deletion Random Restriction) ===")
    # 1. Arithmetic identity floor(k/2) - ceil(k/4) + 2 >= ceil(k/4) for all k = 1..200
    for k in range(1, 201):
        c = (k + 3) // 4
        assert (k // 2) - c + 2 >= c

    # 2. Exact formula identity rho(PHP_{k+1,n,k}) == PHP_{k'+1,m,k'}
    def check_formula_equiv(k, n, m, pi, S_list):
        r = k // 2
        kp = k - r
        S_set = set(S_list)
        cls = build_php_3layer(k, n, literal_typo=False)
        rho = make_lemma1_restriction(k, n, pi, S_set)
        red = apply_restriction_to_clauses(cls, rho)
        # Rename surviving variables to canonical PHP_{kp+1, m, kp}
        s_idx = {j: idx for idx, j in enumerate(sorted(S_list))}
        vmap = {}
        for i in range(r, k + 1):
            for j in S_list:
                vmap[var_P(k, n, i, j)] = var_P(kp, m, i - r, s_idx[j])
        for l in range(r, k):
            for j in S_list:
                vmap[var_Q(k, n, j, l)] = var_Q(kp, m, s_idx[j], l - r)
        renamed = {frozenset(vmap[lit] if lit > 0 else -vmap[-lit] for lit in c) for c in red}
        expected = set(build_php_3layer(kp, m, literal_typo=False))
        assert renamed == expected

    # Exhaustive check on (k=2, n=4, m=2) and (k=3, n=5, m=2)
    ex_cnt = 0
    for k, n, m in [(2, 4, 2), (3, 5, 2)]:
        r = k // 2
        for pi in permutations(range(n), r):
            rem = [j for j in range(n) if j not in pi]
            for S_tup in combinations(rem, m):
                check_formula_equiv(k, n, m, pi, S_tup)
                ex_cnt += 1
    rng = random.Random(20261304)
    for k, n, m in [(4, 16, 4), (5, 20, 4)]:
        r = k // 2
        for _ in range(100):
            pi = rng.sample(range(n), r)
            rem = [j for j in range(n) if j not in pi]
            S_tup = rng.sample(rem, m)
            check_formula_equiv(k, n, m, pi, S_tup)
    print(f"  PASS: rho(PHP_{{k+1,n,k}}) == PHP_{{k'+1,m,k'}} verified exhaustively ({ex_cnt} cases) + 200 larger trials.")

    # 3. Exact survival probability over ALL 1,120 restrictions at (k=4, n=8, m=3), r=2, c=ceil(4/4)=1
    k, n, m = 4, 8, 3
    r = k // 2
    c_exp = (k + 3) // 4
    # Three representative non-subsumed parameterized 5-clauses:
    # (A) Case 1 (a=3 P-lits on distinct holes {0,1,2} with i>=r, b=2 Q-lits with l>=r): non-zero exact survival!
    c_case1 = frozenset([-var_P(k, n, 2, 0), -var_P(k, n, 3, 1), -var_P(k, n, 4, 2), -var_Q(k, n, 0, 2), -var_Q(k, n, 1, 3)])
    # (B) Case 2 single-hole (a=1 P-lit, b=4 Q-lits all on hole 0 — scout-1's bottleneck): 0 survivors!
    c_single = frozenset([-var_P(k, n, 2, 0), -var_Q(k, n, 0, 0), -var_Q(k, n, 0, 1), -var_Q(k, n, 0, 2), -var_Q(k, n, 0, 3)])
    # (C) Case 2 distinct holes (a=1 P-lit on hole 0 with i>=r, b=4 Q-lits with distinct holes 1,2 on l=0,1): non-zero exact survival!
    c_case2d = frozenset([-var_P(k, n, 2, 0), -var_Q(k, n, 1, 0), -var_Q(k, n, 2, 1), -var_Q(k, n, 0, 2), -var_Q(k, n, 0, 3)])
    tot = 0
    surv = [0, 0, 0]
    for pi in permutations(range(n), r):
        rem = [j for j in range(n) if j not in pi]
        for S_tup in combinations(rem, m):
            rho = make_lemma1_restriction(k, n, pi, set(S_tup))
            tot += 1
            for idx, cl in enumerate((c_case1, c_single, c_case2d)):
                if apply_restriction_to_clauses([cl], rho):
                    surv[idx] += 1
    assert tot == 1120 and surv[0] == 20 and surv[1] == 0 and surv[2] == 10
    for sc in surv:
        # Exact integer cross-multiplication: sc / tot <= ((m + r) / n)^c_exp
        assert sc * (n ** c_exp) <= tot * ((m + r) ** c_exp)
    print(f"  PASS: Exact survival counts over all {tot} restrictions (k=4,n=8,m=3): Case1={surv[0]}/{tot}, SingleHole={surv[1]}/{tot} (0!), Case2Dist={surv[2]}/{tot}.")


def verify_lemma_2():
    print("\n=== [3b] Verifying Lemma 2 (Asymmetric Prover-Delayer on Tree-Like Res*(1)) ===")

    def run_delayer_on_tree(t, m, q_frac, prover_policy):
        """Explores the ENTIRE decision tree generated by prover_policy against Lemma 2's Delayer.

        Uses exact Fraction probabilities (zero floats) and checks:
          - Consistency invariant (never falsifies injectivity or propagation axioms),
          - Total leaf probability == 1,
          - Every leaf probability <= max(q^t, (1 - q)^(m - t)).
        """
        clauses = build_php_3layer(t, m, literal_typo=False)
        bound = max(q_frac ** t, (1 - q_frac) ** (m - t))
        leaf_probs = []

        def dfs(I_map, M_map, L_map, ZP, ZQ, queried_vals, prob):
            # Check if queried_vals ALREADY falsifies any axiom of PHP_{t+1,m,t}
            for c in clauses:
                if all(((lit > 0 and queried_vals.get(lit) == 0) or (lit < 0 and queried_vals.get(-lit) == 1)) for lit in c):
                    # Verify consistency: if |I_map| < t, must ONLY falsify a pigeon totality axiom!
                    if len(I_map) < t:
                        assert all(lit > 0 for lit in c) and len(c) == m, f"Non-totality axiom falsified early: {c}"
                    assert prob <= bound, f"Leaf prob {prob} exceeded bound {bound}!"
                    leaf_probs.append(prob)
                    return

            # Helper for determined value under (alpha, ZP, ZQ)
            def det_val(var):
                if var in queried_vals:
                    return queried_vals[var]
                if var <= (t + 1) * m:
                    u = var - 1
                    i, j = u // m, u % m
                    if i in I_map:
                        return 1 if I_map[i] == j else 0
                    if j in M_map:
                        return 0
                    if (i, j) in ZP:
                        return 0
                    return None
                else:
                    u = var - 1 - (t + 1) * m
                    j, l = u // t, u % t
                    if j in M_map:
                        return 1 if M_map[j][1] == l else 0
                    if l in L_map:
                        return 0
                    if (j, l) in ZQ:
                        return 0
                    return None

            v = prover_policy(t, m, queried_vals)
            assert v is not None and v not in queried_vals
            dv = det_val(v)
            if len(I_map) == t:
                ans = 0 if dv is None else dv
                nv = dict(queried_vals)
                nv[v] = ans
                dfs(I_map, M_map, L_map, ZP, ZQ, nv, prob)
                return
            if dv is not None:
                nv = dict(queried_vals)
                nv[v] = dv
                dfs(I_map, M_map, L_map, ZP, ZQ, nv, prob)
                return

            if v <= (t + 1) * m:
                u = v - 1
                i, j = u // m, u % m
                free_ls = [l for l in range(t) if l not in L_map and (j, l) not in ZQ]
                if not free_ls:
                    nv = dict(queried_vals)
                    nv[v] = 0
                    dfs(I_map, M_map, L_map, ZP | {(i, j)}, ZQ, nv, prob)
                else:
                    l_star = free_ls[0]
                    # Branch 1 (prob q)
                    nI = dict(I_map); nI[i] = j
                    nM = dict(M_map); nM[j] = (i, l_star)
                    nL = dict(L_map); nL[l_star] = j
                    nZP = {(a, b) for a, b in ZP if a != i and b != j}
                    nZQ = {(a, b) for a, b in ZQ if a != j and b != l_star}
                    nv1 = dict(queried_vals); nv1[v] = 1
                    dfs(nI, nM, nL, nZP, nZQ, nv1, prob * q_frac)
                    # Branch 0 (prob 1 - q)
                    nv0 = dict(queried_vals); nv0[v] = 0
                    dfs(I_map, M_map, L_map, ZP | {(i, j)}, ZQ, nv0, prob * (1 - q_frac))
            else:
                u = v - 1 - (t + 1) * m
                j, l = u // t, u % t
                free_is = [i for i in range(t + 1) if i not in I_map and (i, j) not in ZP]
                if not free_is:
                    nv = dict(queried_vals)
                    nv[v] = 0
                    dfs(I_map, M_map, L_map, ZP, ZQ | {(j, l)}, nv, prob)
                else:
                    i_star = free_is[0]
                    nI = dict(I_map); nI[i_star] = j
                    nM = dict(M_map); nM[j] = (i_star, l)
                    nL = dict(L_map); nL[l] = j
                    nZP = {(a, b) for a, b in ZP if a != i_star and b != j}
                    nZQ = {(a, b) for a, b in ZQ if a != j and b != l}
                    nv1 = dict(queried_vals); nv1[v] = 1
                    dfs(nI, nM, nL, nZP, nZQ, nv1, prob * q_frac)
                    nv0 = dict(queried_vals); nv0[v] = 0
                    dfs(I_map, M_map, L_map, ZP, ZQ | {(j, l)}, nv0, prob * (1 - q_frac))

        dfs({}, {}, {}, frozenset(), frozenset(), {}, Fraction(1, 1))
        assert sum(leaf_probs) == Fraction(1, 1)
        return len(leaf_probs), max(leaf_probs), bound

    # Policy A: query P variables first (pigeon-by-pigeon), then Q
    def policy_p_first(t, m, qv):
        tot_v = (t + 1) * m + m * t
        for v in range(1, tot_v + 1):
            if v not in qv:
                return v
        return None

    # Policy B: adversarial hole-killing policy (query ALL Q_{j,l} FIRST to kill holes, then P!)
    def policy_q_first(t, m, qv):
        for j in range(m):
            for l in range(t):
                v = var_Q(t, m, j, l)
                if v not in qv:
                    return v
        for i in range(t + 1):
            for j in range(m):
                v = var_P(t, m, i, j)
                if v not in qv:
                    return v
        return None

    for t, m in [(1, 4), (2, 4)]:
        q_fr = Fraction(1, math.isqrt(m))
        for pname, pol in [("P-first", policy_p_first), ("Q-first (hole-killer)", policy_q_first)]:
            n_leaves, max_p, bnd = run_delayer_on_tree(t, m, q_fr, pol)
            print(f"  PASS: PHP_{{{t+1},{m},{t}}} ({pname:21s}): leaves={n_leaves:4d}, sum(p)=1, max_p={max_p} <= bound={bnd}.")


def main():
    check_ast_zero_float_and_truediv(os.path.abspath(__file__))
    verify_primary_source_spec()
    verify_theorem_1()
    verify_lemma_1()
    verify_lemma_2()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
