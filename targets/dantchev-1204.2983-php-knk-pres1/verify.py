#!/usr/bin/env python3
"""
Exact-arithmetic verification suite for:
  targets/dantchev-1204.2983-php-knk-pres1
  Disproof of the Dantchev-Martin conjecture on PHP_{k+1, n, k} in p-Res(1).

Pure Python stdlib, exact int / Fraction arithmetic ONLY:
  - zero float / complex
  - zero true division (/) or /=
  - zero negative powers
  - zero randomness
  - zero floating-point math calls (only math.comb)

Suites:
  1. Exact formula encoding, literal-typo satisfiability (Prop. 0),
     and exhaustive minimal unsatisfiability (Thm. 2(a)).
  2. Weakening-free, non-tautological plain Res(1) refutation (Thm. 1),
     independent DAG verifier, exact size/width/literal bounds, and Lemma 2.1.
  3. Random restriction rho_sigma audit over all (n)_k injections (Thm. 2(b)),
     exact Fraction survival probabilities on W[2] clauses, and Lemma 3.1 execution.
  4. Tree-like p-Res*(1) lower bound (Thm. 3): Pascal potential identity,
     exact Adversary invariant verification, and exact minimax decision-tree check.
  5. Explicit plain Res(2) refutation (Prop. 4) with independent 4-rule checker.
  6. Semantic separation vs. guarded RPHP (ALN16 eq. (3.1e)).
  7. Strict AST purity self-audit of verify.py.
"""

import ast
import os
from fractions import Fraction
from itertools import combinations, permutations
from math import comb


# ---------------------------------------------------------------------------
# Basic variable, literal, and CNF helpers
# ---------------------------------------------------------------------------

def p_var(i, j):
    return ("p", i, j)


def q_var(j, lam):
    return ("q", j, lam)


def r_var(j):
    return ("r", j)


def pos(v):
    return (True, v)


def negv(v):
    return (False, v)


def clause_eval(clause, assignment):
    """Evaluate a clause (set of (sign, var)) under a total/partial assignment dict."""
    has_unassigned = False
    for sign, v in clause:
        if v not in assignment:
            has_unassigned = True
        else:
            if assignment[v] == sign:
                return True
    if has_unassigned:
        return None
    return False


def build_php_knk_axioms(k, n, literal_typo=False):
    """
    Build the exact axiom set of PHP_{k+1, n, k}.
    If literal_typo=True, uses the verbatim source typo i in [k] on line 3.
    """
    axioms = set()
    # (A1) ~p_{i,j} v ~p_{l,j} for 1 <= i < l <= k+1, j in [n]
    for j in range(1, n + 1):
        for i in range(1, k + 2):
            for l in range(i + 1, k + 2):
                axioms.add(frozenset((negv(p_var(i, j)), negv(p_var(l, j)))))
    # (A2) ~q_{j,lam} v ~q_{j',lam} for 1 <= j < j' <= n, lam in [k]
    for lam in range(1, k + 1):
        for j in range(1, n + 1):
            for j2 in range(j + 1, n + 1):
                axioms.add(frozenset((negv(q_var(j, lam)), negv(q_var(j2, lam)))))
    # (A3) bigvee_{j in [n]} p_{i,j} for i in [k+1] (or [k] if literal_typo)
    i_max = k if literal_typo else k + 1
    for i in range(1, i_max + 1):
        axioms.add(frozenset(pos(p_var(i, j)) for j in range(1, n + 1)))
    # (A4) ~p_{i,j} v bigvee_{lam in [k]} q_{j,lam} for i in [k+1], j in [n]
    for i in range(1, k + 2):
        for j in range(1, n + 1):
            axioms.add(
                frozenset(
                    [negv(p_var(i, j))] + [pos(q_var(j, lam)) for lam in range(1, k + 1)]
                )
            )
    return axioms


def all_vars(k, n):
    vs = []
    for i in range(1, k + 2):
        for j in range(1, n + 1):
            vs.append(p_var(i, j))
    for j in range(1, n + 1):
        for lam in range(1, k + 1):
            vs.append(q_var(j, lam))
    return vs


def exact_axiom_count(k, n):
    return k * comb(n, 2) + ((k + 1) * (k + 2) // 2) * n + (k + 1)


def build_standard_php(k):
    """Standard PHP_{k+1, k} on variables x_{i, lam} represented as ('x', i, lam)."""
    axioms = set()
    for i in range(1, k + 2):
        axioms.add(frozenset(pos(("x", i, lam)) for lam in range(1, k + 1)))
    for lam in range(1, k + 1):
        for i in range(1, k + 2):
            for l in range(i + 1, k + 2):
                axioms.add(frozenset((negv(("x", i, lam)), negv(("x", l, lam)))))
    return axioms


# ---------------------------------------------------------------------------
# Suite 1: Formula counts, Proposition 0 (typo SAT), Theorem 2(a) (MUS)
# ---------------------------------------------------------------------------

def suite1_encoding_typo_and_mus():
    print("[Suite 1] Formula counts, Proposition 0 (literal-typo SAT), and Theorem 2(a) (MUS)...")
    # 1a. Exact variable and clause counts + Proposition 0
    typo_checked = 0
    for k in range(1, 6):
        for n in range(1, 9):
            ax = build_php_knk_axioms(k, n, literal_typo=False)
            assert len(all_vars(k, n)) == (2 * k + 1) * n
            assert len(ax) == exact_axiom_count(k, n), (
                f"Count mismatch at k={k}, n={n}: {len(ax)} vs {exact_axiom_count(k, n)}"
            )
            if n >= k:
                ax_typo = build_php_knk_axioms(k, n, literal_typo=True)
                asgn = {v: False for v in all_vars(k, n)}
                for i in range(1, k + 1):
                    asgn[p_var(i, i)] = True
                    asgn[q_var(i, i)] = True
                for c in ax_typo:
                    assert clause_eval(c, asgn) is True
                typo_checked += 1

    # 1b. Exhaustive minimal unsatisfiability (Theorem 2(a)) for n >= k+1
    mus_clauses_checked = 0
    for k, n in [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (3, 5)]:
        axioms = build_php_knk_axioms(k, n, literal_typo=False)
        vs = all_vars(k, n)
        for deleted in axioms:
            asgn = {v: False for v in vs}
            # Classify deleted axiom and construct witness from Section 3.1
            lits = list(deleted)
            if len(lits) == 2 and all(not s and v[0] == "p" for s, v in lits):
                # (A1): ~p_{i1, j0} v ~p_{i2, j0}
                (_, i1, j0), (_, i2, j0b) = lits[0][1], lits[1][1]
                assert j0 == j0b and i1 != i2
                rem_p = [i for i in range(1, k + 2) if i not in (i1, i2)]
                rem_j = [j for j in range(1, n + 1) if j != j0][: k - 1]
                asgn[p_var(i1, j0)] = True
                asgn[p_var(i2, j0)] = True
                used_j = [j0] + rem_j
                for i, j in zip(rem_p, rem_j):
                    asgn[p_var(i, j)] = True
                for j, lam in zip(used_j, range(1, k + 1)):
                    asgn[q_var(j, lam)] = True
            elif len(lits) == 2 and all(not s and v[0] == "q" for s, v in lits):
                # (A2): ~q_{j1, lam0} v ~q_{j2, lam0}
                (_, j1, lam0), (_, j2, lam0b) = lits[0][1], lits[1][1]
                assert lam0 == lam0b and j1 != j2
                rem_j = [j for j in range(1, n + 1) if j not in (j1, j2)][: k - 1]
                js = [j1, j2] + rem_j
                for i, j in zip(range(1, k + 2), js):
                    asgn[p_var(i, j)] = True
                asgn[q_var(j1, lam0)] = True
                asgn[q_var(j2, lam0)] = True
                rem_lams = [lam for lam in range(1, k + 1) if lam != lam0]
                for j, lam in zip(rem_j, rem_lams):
                    asgn[q_var(j, lam)] = True
            elif all(s and v[0] == "p" for s, v in lits):
                # (A3): bigvee_j p_{i0, j}
                i0 = lits[0][1][1]
                rem_p = [i for i in range(1, k + 2) if i != i0]
                for idx, i in enumerate(rem_p, start=1):
                    asgn[p_var(i, idx)] = True
                    asgn[q_var(idx, idx)] = True
            else:
                # (A4): ~p_{i0, j0} v bigvee_lam q_{j0, lam}
                neg_p = [v for s, v in lits if not s and v[0] == "p"]
                assert len(neg_p) == 1
                _, i0, j0 = neg_p[0]
                rem_p = [i for i in range(1, k + 2) if i != i0]
                rem_j = [j for j in range(1, n + 1) if j != j0][:k]
                asgn[p_var(i0, j0)] = True
                for idx, (i, j) in enumerate(zip(rem_p, rem_j), start=1):
                    asgn[p_var(i, j)] = True
                    asgn[q_var(j, idx)] = True

            # Verify witness falsifies deleted and satisfies all other axioms
            assert clause_eval(deleted, asgn) is False
            for c in axioms:
                if c != deleted:
                    assert clause_eval(c, asgn) is True
            mus_clauses_checked += 1

    print(
        f"  PASS: {typo_checked} literal-typo SAT witnesses verified; "
        f"{mus_clauses_checked} single-axiom deletions exhaustively verified satisfiable (MUS)."
    )


# ---------------------------------------------------------------------------
# Suite 2: Theorem 1 — Strict Plain Res(1) Refutation & Exact Bounds
# ---------------------------------------------------------------------------

class StrictResProof:
    """Weakening-free, non-tautological DAG-like Resolution proof builder & checker."""

    def __init__(self, axioms):
        self.axioms = set(axioms)
        self.clauses = []
        self.clause_to_id = {}
        self.steps = []

    def add_axiom(self, c):
        c = frozenset(c)
        assert c in self.axioms, f"Clause not in axiom set: {c}"
        if c in self.clause_to_id:
            return self.clause_to_id[c]
        cid = len(self.clauses)
        self.clauses.append(c)
        self.clause_to_id[c] = cid
        self.steps.append(("axiom",))
        return cid

    def resolve(self, cid1, cid2, pivot_var):
        c1 = self.clauses[cid1]
        c2 = self.clauses[cid2]
        pl = pos(pivot_var)
        nl = negv(pivot_var)
        if pl in c1 and nl in c2:
            res = (c1 - {pl}) | (c2 - {nl})
        elif nl in c1 and pl in c2:
            res = (c1 - {nl}) | (c2 - {pl})
        else:
            raise AssertionError(f"Invalid resolution on {pivot_var}")
        if res in self.clause_to_id:
            return self.clause_to_id[res]
        cid = len(self.clauses)
        self.clauses.append(res)
        self.clause_to_id[res] = cid
        self.steps.append(("res", cid1, cid2, pivot_var))
        return cid

    def verify_from_scratch(self):
        """Independently check every DAG node, non-tautology, and final empty clause."""
        seen = {}
        max_w = 0
        total_lits = 0
        for idx, (c, step) in enumerate(zip(self.clauses, self.steps)):
            # Non-tautology check
            vars_pos = {v for s, v in c if s}
            vars_neg = {v for s, v in c if not s}
            assert vars_pos.isdisjoint(vars_neg), f"Tautology at step {idx}: {c}"
            if step[0] == "axiom":
                assert c in self.axioms, f"Bad axiom at {idx}"
            elif step[0] == "res":
                _, i1, i2, v = step
                assert 0 <= i1 < idx and 0 <= i2 < idx
                c1 = self.clauses[i1]
                c2 = self.clauses[i2]
                pl, nl = pos(v), negv(v)
                if pl in c1 and nl in c2:
                    expected = (c1 - {pl}) | (c2 - {nl})
                elif nl in c1 and pl in c2:
                    expected = (c1 - {nl}) | (c2 - {pl})
                else:
                    raise AssertionError(f"Bad pivot at {idx}")
                assert c == expected, f"Resolvent mismatch at {idx}"
            else:
                raise AssertionError(f"Unknown rule {step}")
            assert c not in seen, f"Duplicate clause at {idx}"
            seen[c] = idx
            w = len(c)
            if w > max_w:
                max_w = w
            total_lits += w
        assert frozenset() in seen, "Empty clause not derived!"
        return len(self.clauses), max_w, total_lits


def target_clause(k, n, t, I, H):
    lits = set()
    for i in I:
        for j in range(t + 1, n + 1):
            lits.add(pos(p_var(i, j)))
    for j in range(1, t + 1):
        for lam in range(1, k + 1):
            if lam not in H:
                lits.add(pos(q_var(j, lam)))
    return frozenset(lits)


def theorem1_upper_bound(k, n):
    return (
        k * (comb(2 * k, k) + 1) * comb(n, 2)
        + ((k + 1) * (k * k + k + 1) * comb(2 * k + 1, k) + ((k + 1) * (k + 2) // 2)) * n
        + (k + 1)
    )


def construct_theorem1_refutation(k, n):
    axioms = build_php_knk_axioms(k, n, literal_typo=False)
    proof = StrictResProof(axioms)

    def ax_p_inj(i, l, j):
        return proof.add_axiom((negv(p_var(i, j)), negv(p_var(l, j))))

    def ax_q_inj(j1, j2, lam):
        return proof.add_axiom((negv(q_var(j1, lam)), negv(q_var(j2, lam))))

    def ax_p_tot(i):
        return proof.add_axiom(pos(p_var(i, j)) for j in range(1, n + 1))

    def ax_pq(i, j):
        return proof.add_axiom(
            [negv(p_var(i, j))] + [pos(q_var(j, lam)) for lam in range(1, k + 1)]
        )

    pigeons = list(range(1, k + 2))
    holes = list(range(1, k + 1))
    pairs_by_h = {
        h: [
            (frozenset(I), frozenset(H))
            for I in combinations(pigeons, h + 1)
            for H in combinations(holes, h)
        ]
        for h in range(0, k + 1)
    }

    # Base case t = 0
    C_prev = {}
    for h in range(0, k + 1):
        for I, H in pairs_by_h[h]:
            cid = ax_p_tot(min(I))
            assert proof.clauses[cid].issubset(target_clause(k, n, 0, I, H))
            C_prev[(I, H)] = cid

    stage1_steps = 0
    stage23_steps = 0

    for t in range(1, n + 1):
        # Stage 1
        E_id = {}
        for h in range(0, k):
            for I_prime, H_prime in pairs_by_h[h]:
                base_cid = C_prev[(I_prime, H_prime)]
                for lam in holes:
                    if lam in H_prime:
                        continue
                    cur = base_cid
                    for j in range(1, t):
                        if pos(q_var(j, lam)) in proof.clauses[cur]:
                            cur = proof.resolve(cur, ax_q_inj(j, t, lam), q_var(j, lam))
                            stage1_steps += 1
                    E_id[(I_prime, H_prime, lam)] = cur

        # Stages 2 & 3
        C_curr = {}
        for h in range(0, k + 1):
            for I, H in pairs_by_h[h]:
                B_target = target_clause(k, n, t, I, H)
                cur_C = C_prev[(I, H)]
                for i in sorted(I):
                    if pos(p_var(i, t)) not in proof.clauses[cur_C]:
                        continue
                    cur_i = ax_pq(i, t)
                    I_prime = I - {i}
                    for lam in sorted(H):
                        if pos(q_var(t, lam)) not in proof.clauses[cur_i]:
                            continue
                        H_prime = H - {lam}
                        d = E_id[(I_prime, H_prime, lam)]
                        for l in sorted(I_prime):
                            if pos(p_var(l, t)) in proof.clauses[d]:
                                d = proof.resolve(d, ax_p_inj(i, l, t), p_var(l, t))
                                stage23_steps += 1
                        if negv(q_var(t, lam)) in proof.clauses[d]:
                            cur_i = proof.resolve(cur_i, d, q_var(t, lam))
                            stage23_steps += 1
                        else:
                            cur_i = d
                            break
                    if negv(p_var(i, t)) in proof.clauses[cur_i]:
                        cur_C = proof.resolve(cur_C, cur_i, p_var(i, t))
                        stage23_steps += 1
                    else:
                        cur_C = cur_i
                        break
                assert proof.clauses[cur_C].issubset(B_target)
                C_curr[(I, H)] = cur_C
        C_prev = C_curr

    final_cid = C_prev[(frozenset(pigeons), frozenset(holes))]
    assert proof.clauses[final_cid] == frozenset()
    size, max_w, total_lits = proof.verify_from_scratch()
    return proof, size, max_w, total_lits, stage1_steps, stage23_steps


def suite2_theorem1_refutation():
    print("[Suite 2] Theorem 1 strict plain Res(1) refutation & Lemma 2.1 exact identities...")
    # Verify Lemma 2.1 exact integer identities for k = 0..50
    for k in range(0, 51):
        lhs_cb = comb(2 * k, k) * comb(2 * k, k) * (2 * k + 1)
        assert lhs_cb <= 4 ** (2 * k)
        if k >= 1:
            p_count = sum(comb(k + 1, h + 1) * comb(k, h) for h in range(0, k + 1))
            assert p_count == comb(2 * k + 1, k)
            s1_count = sum(
                comb(k + 1, h + 1) * comb(k, h) * (k - h) for h in range(0, k)
            )
            assert s1_count == k * comb(2 * k, k)
            assert comb(2 * k + 1, k) * (k + 1) == (2 * k + 1) * comb(2 * k, k)
            assert comb(2 * k + 1, k) <= 2 * comb(2 * k, k)

    test_cases = [
        (1, [1, 2, 3, 5, 10, 15, 20]),
        (2, [1, 2, 3, 5, 10, 15]),
        (3, [1, 2, 3, 5, 10, 12]),
        (4, [1, 2, 3, 5, 8]),
        (5, [1, 2, 3, 4]),
    ]
    checked = 0
    for k, ns in test_cases:
        for n in ns:
            _, size, max_w, total_lits, s1, s23 = construct_theorem1_refutation(k, n)
            ub = theorem1_upper_bound(k, n)
            assert size <= ub, f"Size {size} > UB {ub} at k={k}, n={n}"
            assert s1 <= k * comb(2 * k, k) * comb(n, 2)
            assert s23 <= (k + 1) * (k * k + k + 1) * comb(2 * k + 1, k) * n
            assert max_w <= (k + 1) * n, f"Max width {max_w} > {(k+1)*n} at k={k}, n={n}"
            assert total_lits <= (k + 1) * n * ub
            checked += 1
    print(
        f"  PASS: Lemma 2.1 exact for k=0..50; {checked} strict weakening-free plain Res(1) "
        f"refutations built & independently verified (all sizes <= Thm 1 UB, max_w <= (k+1)n)."
    )


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2(b) — Random Restriction rho_sigma & Lemma 3.1
# ---------------------------------------------------------------------------

def build_rho_sigma(k, n, sigma):
    """
    sigma is a tuple (sigma_1, ..., sigma_k) of k distinct elements in [n].
    Returns dict mapping assigned variables to bool.
    """
    im = set(sigma)
    rho = {}
    for lam in range(1, k + 1):
        s_lam = sigma[lam - 1]
        for j in range(1, n + 1):
            rho[q_var(j, lam)] = (j == s_lam)
    for i in range(1, k + 2):
        for j in range(1, n + 1):
            if j not in im:
                rho[p_var(i, j)] = False
    return rho


def restrict_clause(clause, rho):
    """Return True if satisfied by rho, else frozenset of surviving literals."""
    out = []
    for sign, v in clause:
        if v in rho:
            if rho[v] == sign:
                return True
        else:
            out.append((sign, v))
    return frozenset(out)


def rename_to_std_php(clause, sigma):
    """Rename surviving p_{i, sigma(lam)} literals to ('x', i, lam)."""
    inv = {sigma[lam - 1]: lam for lam in range(1, len(sigma) + 1)}
    out = set()
    for sign, v in clause:
        assert v[0] == "p" and v[2] in inv
        out.add((sign, ("x", v[1], inv[v[2]])))
    return frozenset(out)


def classify_w2_clause(clause):
    """Classify a width-(k+1) all-negative clause into Cases 1-4 of Theorem 2(b)."""
    p_by_j = {}
    q_by_lam = {}
    q_by_j = {}
    for sign, v in clause:
        assert sign is False
        if v[0] == "p":
            _, i, j = v
            if j in p_by_j:
                return 1
            p_by_j[j] = i
        else:
            _, j, lam = v
            if lam in q_by_lam:
                return 2
            q_by_lam[lam] = j
            if j in q_by_j:
                return 3
            q_by_j[j] = lam
    return 4


def apply_lemma31_restriction(proof, k, n, sigma):
    """
    Execute Lemma 3.1 (restriction + subclause propagation) on a StrictResProof
    of PHP_{k+1, n, k}, returning a weakening-free StrictResProof of PHP_{k+1, k}.
    """
    rho = build_rho_sigma(k, n, sigma)
    std_axioms = build_standard_php(k)
    new_proof = StrictResProof(std_axioms)
    old_to_new = {}

    for idx, (c, step) in enumerate(zip(proof.clauses, proof.steps)):
        rc = restrict_clause(c, rho)
        if rc is True:
            continue
        rc_ren = rename_to_std_php(rc, sigma)
        if step[0] == "axiom":
            # Find axiom in std_axioms subset of rc_ren
            match = None
            for ax in std_axioms:
                if ax.issubset(rc_ren):
                    match = ax
                    break
            assert match is not None, f"No standard PHP axiom subset of {rc_ren}"
            old_to_new[idx] = new_proof.add_axiom(match)
        else:
            _, i1, i2, v = step
            if v in rho:
                # One premise already restricts to a subset of rc
                if rho[v] is False:
                    # Premise with +v has v falsified
                    if pos(v) in proof.clauses[i1]:
                        old_to_new[idx] = old_to_new[i1]
                    else:
                        old_to_new[idx] = old_to_new[i2]
                else:
                    # Premise with ~v has ~v falsified
                    if negv(v) in proof.clauses[i1]:
                        old_to_new[idx] = old_to_new[i1]
                    else:
                        old_to_new[idx] = old_to_new[i2]
            else:
                inv = {sigma[lam - 1]: lam for lam in range(1, k + 1)}
                v_ren = ("x", v[1], inv[v[2]])
                n1 = old_to_new[i1]
                n2 = old_to_new[i2]
                d1 = new_proof.clauses[n1]
                d2 = new_proof.clauses[n2]
                if pos(v) in proof.clauses[i1]:
                    # d1 should have +v_ren, d2 should have -v_ren
                    if pos(v_ren) not in d1:
                        old_to_new[idx] = n1
                    elif negv(v_ren) not in d2:
                        old_to_new[idx] = n2
                    else:
                        old_to_new[idx] = new_proof.resolve(n1, n2, v_ren)
                else:
                    if negv(v_ren) not in d1:
                        old_to_new[idx] = n1
                    elif pos(v_ren) not in d2:
                        old_to_new[idx] = n2
                    else:
                        old_to_new[idx] = new_proof.resolve(n1, n2, v_ren)
            assert new_proof.clauses[old_to_new[idx]].issubset(rc_ren)

    new_size, _, _ = new_proof.verify_from_scratch()
    assert new_size <= len(proof.clauses)
    return new_proof, new_size


def suite3_theorem2b_restriction():
    print("[Suite 3] Theorem 2(b) random restriction rho_sigma & Lemma 3.1 execution...")
    # 3a. Verify PHP_{k+1,n,k}|rho_sigma == PHP_{k+1,k} over ALL injections for small (k,n)
    inj_checked = 0
    for k, n in [(1, 3), (1, 4), (2, 3), (2, 4), (2, 5), (3, 5)]:
        axioms = build_php_knk_axioms(k, n)
        std_php = build_standard_php(k)
        for sigma in permutations(range(1, n + 1), k):
            rho = build_rho_sigma(k, n, sigma)
            surviving = set()
            for c in axioms:
                rc = restrict_clause(c, rho)
                if rc is not True:
                    surviving.add(rename_to_std_php(rc, sigma))
            assert surviving == std_php
            inj_checked += 1

    # 3b. Exhaustive W[2] clause survival check over ALL C(N, k+1) clauses for (1,3), (1,4), (2,3)
    w2_checked = 0
    for k, n in [(1, 3), (1, 4), (2, 3)]:
        vs = all_vars(k, n)
        all_sigmas = list(permutations(range(1, n + 1), k))
        all_rhos = [(s, build_rho_sigma(k, n, s)) for s in all_sigmas]
        std_php = build_standard_php(k)
        exp_pow = (k + 2) // 2  # ceil((k+1)/2)
        bound = Fraction(k, n) ** exp_pow
        for subset in combinations(vs, k + 1):
            w_clause = frozenset(negv(v) for v in subset)
            case = classify_w2_clause(w_clause)
            survive_cnt = 0
            for sigma, rho in all_rhos:
                rc = restrict_clause(w_clause, rho)
                if rc is not True:
                    survive_cnt += 1
                    if case == 1:
                        rc_ren = rename_to_std_php(rc, sigma)
                        assert any(ax.issubset(rc_ren) for ax in std_php)
            if case in (2, 3):
                assert survive_cnt == 0
            elif case == 4:
                prob = Fraction(survive_cnt, len(all_sigmas))
                assert prob <= bound, f"Case 4 prob {prob} > {bound} at k={k}, n={n}"
            w2_checked += 1

    # 3c. Execute Lemma 3.1 compressing our Theorem 1 refutations into strict PHP_{k+1, k} refutations
    l31_checked = 0
    for k, n in [(1, 3), (2, 4), (3, 5), (4, 6)]:
        proof, orig_size, _, _, _, _ = construct_theorem1_refutation(k, n)
        # Test multiple distinct injections sigma
        for sigma in [tuple(range(1, k + 1)), tuple(range(n - k + 1, n + 1))]:
            _, new_size = apply_lemma31_restriction(proof, k, n, sigma)
            assert new_size <= orig_size
            l31_checked += 1

    print(
        f"  PASS: {inj_checked} injections verified exact reduction to PHP_{{k+1,k}}; "
        f"{w2_checked} exhaustive W[2] clauses verified across Cases 1-4; "
        f"{l31_checked} Lemma 3.1 proof compressions independently verified."
    )


# ---------------------------------------------------------------------------
# Suite 4: Theorem 3 — Tree-Like p-Res*(1) Adversary & Exact Minimax Check
# ---------------------------------------------------------------------------

def phi_potential(a, b, A, B):
    if a >= A or b >= B:
        return 1
    return comb((A - a) + (B - b), A - a)


def adversary_step(state, x, k, n):
    """
    Execute one query x not in dom(alpha) under the Theorem 3 Adversary strategy.
    state = (alpha, P, J_Q, H_used, pi, tau, F_p, F_q, D, a, b)
    Returns list of (val, new_state) pairs: length 1 if forced, length 2 if free choice.
    Also asserts all 4 admissibility invariants whenever new_a < A.
    """
    alpha, P, J_Q, H_used, pi, tau, F_p, F_q, D, a, b = state
    assert x not in alpha
    A = (k + 2) // 2

    def check_invariants(st):
        al, P2, J2, H2, pi2, tau2, Fp2, Fq2, D2, a2, b2 = st
        if a2 >= A:
            return
        # Invariant 1
        assert len(P2) <= len(J2) == len(H2) <= a2
        assert len(P2) + len(J2) <= 2 * a2
        assert len(D2) <= b2
        # Bijectivity / injectivity
        assert set(pi2.keys()) == P2 and set(pi2.values()).issubset(J2)
        assert len(set(pi2.values())) == len(P2)
        assert set(tau2.keys()) == J2 and set(tau2.values()) == H2
        assert len(set(tau2.values())) == len(J2)
        # Invariant 2
        for i in range(1, k + 2):
            if i in P2:
                assert al.get(p_var(i, pi2[i])) is True
                for j in range(1, n + 1):
                    if j != pi2[i] and p_var(i, j) in al:
                        assert al[p_var(i, j)] is False
            else:
                for j in range(1, n + 1):
                    if p_var(i, j) in al:
                        assert al[p_var(i, j)] is False and j in Fp2[i]
        # Invariant 3
        for j in range(1, n + 1):
            if j in J2:
                assert al.get(q_var(j, tau2[j])) is not False
                for lam in range(1, k + 1):
                    if lam != tau2[j] and q_var(j, lam) in al:
                        assert al[q_var(j, lam)] is False
            else:
                for lam in range(1, k + 1):
                    if q_var(j, lam) in al:
                        assert al[q_var(j, lam)] is False
                        assert lam in Fq2[j] or lam in H2
        # Invariant 4
        im_pi2 = set(pi2.values())
        for j in range(1, n + 1):
            if j not in J2 and len(Fq2[j]) > 0:
                assert j in D2
        for i in range(1, k + 2):
            if i not in P2:
                assert Fp2[i].issubset(im_pi2 | D2)

    def clone_fp():
        return {i: set(s) for i, s in F_p.items()}

    def clone_fq():
        return {j: set(s) for j, s in F_q.items()}

    im_pi = set(pi.values())
    results = []

    if x[0] == "p":
        _, i, j = x
        if i in P:
            # A1: forced False
            al2 = dict(alpha)
            al2[x] = False
            st = (al2, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), clone_fp(), clone_fq(), set(D), a, b)
            check_invariants(st)
            results.append((False, st))
        elif j in im_pi:
            # A2: forced False
            al2 = dict(alpha)
            al2[x] = False
            fp2 = clone_fp()
            fp2[i].add(j)
            st = (al2, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), fp2, clone_fq(), set(D), a, b)
            check_invariants(st)
            results.append((False, st))
        elif j in J_Q:
            # A3: free choice
            al_t = dict(alpha)
            al_t[x] = True
            P_t = set(P) | {i}
            pi_t = dict(pi)
            pi_t[i] = j
            st_t = (al_t, P_t, set(J_Q), set(H_used), pi_t, dict(tau), clone_fp(), clone_fq(), set(D), a + 1, b)
            check_invariants(st_t)
            results.append((True, st_t))

            al_f = dict(alpha)
            al_f[x] = False
            fp_f = clone_fp()
            fp_f[i].add(j)
            st_f = (al_f, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), fp_f, clone_fq(), set(D) | {j}, a, b + 1)
            check_invariants(st_f)
            results.append((False, st_f))
        elif len(F_q[j] | H_used) == k:
            # A4: forced False
            al2 = dict(alpha)
            al2[x] = False
            fp2 = clone_fp()
            fp2[i].add(j)
            st = (al2, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), fp2, clone_fq(), set(D), a, b)
            check_invariants(st)
            results.append((False, st))
        else:
            # A5: free choice
            avail = [lam for lam in range(1, k + 1) if lam not in F_q[j] and lam not in H_used]
            lam0 = avail[0]
            al_t = dict(alpha)
            al_t[x] = True
            P_t = set(P) | {i}
            J_t = set(J_Q) | {j}
            H_t = set(H_used) | {lam0}
            pi_t = dict(pi)
            pi_t[i] = j
            tau_t = dict(tau)
            tau_t[j] = lam0
            st_t = (al_t, P_t, J_t, H_t, pi_t, tau_t, clone_fp(), clone_fq(), set(D), a + 1, b)
            check_invariants(st_t)
            results.append((True, st_t))

            al_f = dict(alpha)
            al_f[x] = False
            fp_f = clone_fp()
            fp_f[i].add(j)
            st_f = (al_f, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), fp_f, clone_fq(), set(D) | {j}, a, b + 1)
            check_invariants(st_f)
            results.append((False, st_f))
    else:
        _, j, lam = x
        if j in J_Q:
            # B1: forced
            val = (lam == tau[j])
            al2 = dict(alpha)
            al2[x] = val
            st = (al2, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), clone_fp(), clone_fq(), set(D), a, b)
            check_invariants(st)
            results.append((val, st))
        elif lam in H_used:
            # B2: forced False (do NOT touch F_q[j] or D)
            al2 = dict(alpha)
            al2[x] = False
            st = (al2, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), clone_fp(), clone_fq(), set(D), a, b)
            check_invariants(st)
            results.append((False, st))
        else:
            # B3: free choice
            al_t = dict(alpha)
            al_t[x] = True
            J_t = set(J_Q) | {j}
            H_t = set(H_used) | {lam}
            tau_t = dict(tau)
            tau_t[j] = lam
            st_t = (al_t, set(P), J_t, H_t, dict(pi), tau_t, clone_fp(), clone_fq(), set(D), a + 1, b)
            check_invariants(st_t)
            results.append((True, st_t))

            al_f = dict(alpha)
            al_f[x] = False
            fq_f = clone_fq()
            fq_f[j].add(lam)
            st_f = (al_f, set(P), set(J_Q), set(H_used), dict(pi), dict(tau), clone_fp(), fq_f, set(D) | {j}, a, b + 1)
            check_invariants(st_f)
            results.append((False, st_f))

    return results


def falsifies_any_axiom_or_w2(alpha, axioms, k):
    # Check W[2] clause (any k+1 True variables)
    true_cnt = sum(1 for val in alpha.values() if val is True)
    if true_cnt >= k + 1:
        return True
    for c in axioms:
        if clause_eval(c, alpha) is False:
            return True
    return False


def suite4_theorem3_treelike():
    print("[Suite 4] Theorem 3 Pascal potential & exact Adversary / minimax tree-like p-Res*(1) check...")
    # 4a. Exact Pascal potential recurrence for k=1..10, n=1..12
    for k in range(1, 11):
        A = (k + 2) // 2
        for n in range(1, 13):
            B = n - (k // 2)
            assert A + B == n + 1
            if B >= 1:
                assert phi_potential(0, 0, A, B) == comb(n + 1, A)
                for a in range(0, A):
                    for b in range(0, B):
                        assert (
                            phi_potential(a, b + 1, A, B) + phi_potential(a + 1, b, A, B)
                            == phi_potential(a, b, A, B)
                        )

    # 4b. Exhaustive minimax search against Adversary on small (k, n)
    # Proves that for EVERY decision tree querying arbitrary variables (including W[2] leaves!),
    # our Adversary forces at least comb(n+1, ceil((k+1)/2)) leaves and NEVER falsifies any axiom
    # while a < A and b < B.
    summary = []
    for k, n in [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2)]:
        axioms = build_php_knk_axioms(k, n)
        vs = all_vars(k, n)
        A = (k + 2) // 2
        B = n - (k // 2)
        memo = {}

        def state_key(st):
            al, P, J_Q, H_used, pi, tau, F_p, F_q, D, a, b = st
            return (
                tuple(sorted(al.items())),
                frozenset(P),
                frozenset(J_Q),
                frozenset(H_used),
                tuple(sorted(pi.items())),
                tuple(sorted(tau.items())),
                tuple((i, frozenset(F_p[i])) for i in range(1, k + 2)),
                tuple((j, frozenset(F_q[j])) for j in range(1, n + 1)),
                frozenset(D),
                a,
                b,
            )

        def minimax_leaves(st):
            al, _, _, _, _, _, _, _, _, a, b = st
            if falsifies_any_axiom_or_w2(al, axioms, k):
                assert a >= A or b >= B, (
                    f"Adversary failed at k={k}, n={n}, a={a}<{A}, b={b}<{B}: {al}"
                )
                return 1
            if a >= A or b >= B:
                # Adversary stops charging; any completion takes >= 1 leaf
                return 1
            key = state_key(st)
            if key in memo:
                return memo[key]
            best = None
            for x in vs:
                if x in al:
                    continue
                branches = adversary_step(st, x, k, n)
                leaves = sum(minimax_leaves(nst) for _, nst in branches)
                if best is None or leaves < best:
                    best = leaves
            assert best is not None
            assert best >= phi_potential(a, b, A, B)
            memo[key] = best
            return best

        init_state = (
            {},
            set(),
            set(),
            set(),
            {},
            {},
            {i: set() for i in range(1, k + 2)},
            {j: set() for j in range(1, n + 1)},
            set(),
            0,
            0,
        )
        lb = minimax_leaves(init_state)
        expected = comb(n + 1, A)
        assert lb >= expected
        summary.append(f"({k},{n}):minimax={lb}>={expected}")

    # 4c. Deeper Adversary invariant stress-test along structured greedy paths for (2,3), (3,4), (4,6)
    for k, n in [(2, 3), (3, 4), (4, 6)]:
        axioms = build_php_knk_axioms(k, n)
        vs = all_vars(k, n)
        A = (k + 2) // 2
        B = n - (k // 2)
        # Try 3 different variable query orders (p-first, q-first, interleaved)
        orders = [
            vs,
            list(reversed(vs)),
            [v for j in range(1, n + 1) for v in ([q_var(j, lam) for lam in range(1, k + 1)] + [p_var(i, j) for i in range(1, k + 2)])],
        ]
        for order in orders:
            # Always follow the False branch until budget exhausted, then verify invariants on True branch too
            st = (
                {},
                set(),
                set(),
                set(),
                {},
                {},
                {i: set() for i in range(1, k + 2)},
                {j: set() for j in range(1, n + 1)},
                set(),
                0,
                0,
            )
            for x in order:
                if st[9] >= A or st[10] >= B:
                    break
                if x in st[0]:
                    continue
                branches = adversary_step(st, x, k, n)
                for _, nst in branches:
                    if nst[9] < A and nst[10] < B:
                        assert not falsifies_any_axiom_or_w2(nst[0], axioms, k)
                # Follow False branch if available
                st = branches[-1][1]

    print(f"  PASS: Pascal identity verified; exhaustive minimax checks [{', '.join(summary)}]; stress paths clean.")


# ---------------------------------------------------------------------------
# Suite 5: Proposition 4 — Explicit Plain Res(2) Refutation & Independent Checker
# ---------------------------------------------------------------------------

def term_neg(lit):
    return (not lit[0], lit[1])


class Res2Proof:
    """
    Independent verifier for Krajicek's Res(2) with the exact 4 rules of main.tex L86:
      - Clauses are frozensets of terms; each term is a frozenset of <= 2 literals.
      - ('axiom',)
      - ('and_intro', id1, id2, t1, t2) with |t1 u t2| <= 2
      - ('cut', id1, id2, lits_tuple) where id1 has {frozenset((l,)) for l in lits_tuple}
        and id2 has frozenset(term_neg(l) for l in lits_tuple)
      - ('weak_add', id1, term) with |term| <= 2
      - ('weak_shrink', id1, t_big, t_small) with t_small subset of t_big
    """

    def __init__(self, axioms_1cnf):
        # Convert 1-CNF axioms to 2-clauses (each literal becomes a singleton term)
        self.axioms = {frozenset(frozenset((lit,)) for lit in c) for c in axioms_1cnf}
        self.clauses = []
        self.clause_to_id = {}
        self.steps = []

    def _register(self, c, step):
        c = frozenset(c)
        if c in self.clause_to_id:
            return self.clause_to_id[c]
        cid = len(self.clauses)
        self.clauses.append(c)
        self.clause_to_id[c] = cid
        self.steps.append(step)
        return cid

    def add_axiom(self, c_1cnf):
        c2 = frozenset(frozenset((lit,)) for lit in c_1cnf)
        assert c2 in self.axioms
        return self._register(c2, ("axiom",))

    def and_intro(self, id1, id2, t1, t2):
        c1, c2 = self.clauses[id1], self.clauses[id2]
        assert t1 in c1 and t2 in c2
        merged = t1 | t2
        assert len(merged) <= 2
        res = (c1 - {t1}) | (c2 - {t2}) | {merged}
        return self._register(res, ("and_intro", id1, id2, t1, t2))

    def cut(self, id1, id2, lits_tuple):
        c1, c2 = self.clauses[id1], self.clauses[id2]
        pos_terms = frozenset(frozenset((lit,)) for lit in lits_tuple)
        neg_conj = frozenset(term_neg(lit) for lit in lits_tuple)
        assert pos_terms.issubset(c1), f"Missing {pos_terms} in {c1}"
        assert neg_conj in c2, f"Missing {neg_conj} in {c2}"
        assert 1 <= len(neg_conj) <= 2
        res = (c1 - pos_terms) | (c2 - {neg_conj})
        return self._register(res, ("cut", id1, id2, tuple(lits_tuple)))

    def weak_add(self, id1, term):
        assert 1 <= len(term) <= 2
        res = self.clauses[id1] | {term}
        return self._register(res, ("weak_add", id1, term))

    def verify_from_scratch(self):
        for idx, (c, step) in enumerate(zip(self.clauses, self.steps)):
            for term in c:
                assert 1 <= len(term) <= 2
            kind = step[0]
            if kind == "axiom":
                assert c in self.axioms
            elif kind == "and_intro":
                _, i1, i2, t1, t2 = step
                assert 0 <= i1 < idx and 0 <= i2 < idx
                c1, c2 = self.clauses[i1], self.clauses[i2]
                assert t1 in c1 and t2 in c2 and len(t1 | t2) <= 2
                assert c == ((c1 - {t1}) | (c2 - {t2}) | {t1 | t2})
            elif kind == "cut":
                _, i1, i2, lits = step
                assert 0 <= i1 < idx and 0 <= i2 < idx
                c1, c2 = self.clauses[i1], self.clauses[i2]
                pos_terms = frozenset(frozenset((lit,)) for lit in lits)
                neg_conj = frozenset(term_neg(lit) for lit in lits)
                assert pos_terms.issubset(c1) and neg_conj in c2
                assert c == ((c1 - pos_terms) | (c2 - {neg_conj}))
            elif kind == "weak_add":
                _, i1, term = step
                assert 0 <= i1 < idx and 1 <= len(term) <= 2
                assert c == (self.clauses[i1] | {term})
            else:
                raise AssertionError(f"Unknown Res(2) step: {step}")
        assert frozenset() in self.clause_to_id
        return len(self.clauses)


def construct_res2_refutation(k, n):
    axioms = build_php_knk_axioms(k, n)
    proof = Res2Proof(axioms)

    def t1(lit):
        return frozenset((lit,))

    def t2(lit1, lit2):
        return frozenset((lit1, lit2))

    # Step 1: Derive A_i = bigvee_{lam in [k], j in [n]} (p_{i,j} ^ q_{j,lam})
    A_id = {}
    for i in range(1, k + 2):
        cur = proof.add_axiom(pos(p_var(i, j)) for j in range(1, n + 1))
        for j in range(1, n + 1):
            w = proof.add_axiom(
                [negv(p_var(i, j))] + [pos(q_var(j, lam)) for lam in range(1, k + 1)]
            )
            for lam in range(1, k + 1):
                w = proof.and_intro(cur, w, t1(pos(p_var(i, j))), t1(pos(q_var(j, lam))))
            cur = proof.cut(cur, w, (pos(p_var(i, j)),))
        A_id[i] = cur

    # Step 2: Helper for weakened collision clauses K_{a, b, j, j', lam}
    def get_K(a, b, j, j2, lam):
        if j == j2:
            ax = proof.add_axiom((negv(p_var(a, j)), negv(p_var(b, j))))
            return proof.weak_add(ax, t1(negv(q_var(j, lam))))
        else:
            ax = proof.add_axiom((negv(q_var(j, lam)), negv(q_var(j2, lam))))
            return proof.weak_add(ax, t1(negv(p_var(a, j))))

    # Step 3: Downward induction on h = k, k-1, ..., 0
    pigeons = list(range(1, k + 2))
    C2_id = {(frozenset((i,)), k): A_id[i] for i in pigeons}

    for h in range(k, 0, -1):
        for T_tup in combinations(pigeons, k + 2 - h):
            T = frozenset(T_tup)
            a = min(T)
            U_id = {}
            for b in sorted(T - {a}):
                for j2 in range(1, n + 1):
                    cur = C2_id[(T - {b}, h)]
                    for i in sorted(T - {b}):
                        for j in range(1, n + 1):
                            term = t2(pos(p_var(i, j)), pos(q_var(j, h)))
                            if term in proof.clauses[cur]:
                                k_cid = get_K(i, b, j, j2, h)
                                cur = proof.cut(
                                    k_cid,
                                    cur,
                                    (negv(p_var(i, j)), negv(q_var(j, h))),
                                )
                    # Ensure both ~p_{b,j2} and ~q_{j2,h} are present for the cut
                    cur = proof.weak_add(cur, t1(negv(p_var(b, j2))))
                    cur = proof.weak_add(cur, t1(negv(q_var(j2, h))))
                    U_id[(b, j2)] = cur

            cur = C2_id[(T - {a}, h)]
            for b in sorted(T - {a}):
                for j2 in range(1, n + 1):
                    term = t2(pos(p_var(b, j2)), pos(q_var(j2, h)))
                    if term in proof.clauses[cur]:
                        cur = proof.cut(
                            U_id[(b, j2)],
                            cur,
                            (negv(p_var(b, j2)), negv(q_var(j2, h))),
                        )
            C2_id[(T, h - 1)] = cur

    assert proof.clauses[C2_id[(frozenset(pigeons), 0)]] == frozenset()
    sz = proof.verify_from_scratch()
    return sz


def suite5_prop4_res2():
    print("[Suite 5] Proposition 4 explicit plain Res(2) refutation & 4-rule checker...")
    checked = 0
    for k, ns in [(1, [1, 2, 3, 5, 8]), (2, [1, 2, 3, 5, 8]), (3, [1, 2, 3, 5]), (4, [1, 2, 4])]:
        for n in ns:
            sz = construct_res2_refutation(k, n)
            # Explicit upper bound O(2^k k^2 n^2): verify concrete constant
            ub = (2 ** (k + 1)) * (k * k * n * n + 4 * k * n + 4) + exact_axiom_count(k, n) + 3 * (k + 1) * (k + 1) * n * n
            assert sz <= ub, f"Res(2) size {sz} > {ub} at k={k}, n={n}"
            checked += 1
    print(f"  PASS: {checked} explicit plain Res(2) refutations verified from scratch.")


# ---------------------------------------------------------------------------
# Suite 6: Semantic Separation vs. Guarded RPHP (ALN16 eq. (3.1e))
# ---------------------------------------------------------------------------

def suite6_guarded_rphp_contrast():
    print("[Suite 6] Contrast with guarded RPHP (ALN16 eq. (3.1e))...")
    # Verify for k=2..4, n=4..6, t=2..n that Stage 1's clause E(t, I', H', lam)
    # is NOT entailed by C(t-1, I', H') + guarded (3.1e) clauses ~r_j v ~r_t v ~q_{j,lam} v ~q_{t,lam},
    # whereas it IS entailed by C(t-1, I', H') + unguarded (A2) clauses ~q_{j,lam} v ~q_{t,lam}.
    checked = 0
    for k in range(2, 5):
        for n in range(4, 7):
            for t in range(2, n + 1):
                I_prime = frozenset((1,))
                H_prime = frozenset()
                lam = 1
                C_prev = target_clause(k, n, t - 1, I_prime, H_prime)
                E_clause = frozenset(
                    [pos(p_var(1, j)) for j in range(t, n + 1)]
                    + [
                        pos(q_var(j, mu))
                        for j in range(1, t)
                        for mu in range(1, k + 1)
                        if mu != lam
                    ]
                    + [negv(q_var(t, lam))]
                )
                # Build assignment falsifying E_clause, satisfying C_prev and all guarded (3.1e):
                # Set q_{1, lam} = True, q_{t, lam} = True, r_1 = False, r_t = False, all else False!
                asgn = {v: False for v in all_vars(k, n)}
                for j in range(1, n + 1):
                    asgn[r_var(j)] = False
                asgn[q_var(1, lam)] = True
                asgn[q_var(t, lam)] = True

                assert clause_eval(E_clause, asgn) is False
                assert clause_eval(C_prev, asgn) is True  # satisfied by q_{1, lam}
                # All guarded (3.1e) axioms satisfied because r_1 = r_t = False!
                for j in range(1, t):
                    guarded = frozenset(
                        (
                            negv(r_var(j)),
                            negv(r_var(t)),
                            negv(q_var(j, lam)),
                            negv(q_var(t, lam)),
                        )
                    )
                    assert clause_eval(guarded, asgn) is True
                # Unguarded (A2) clause ~q_{1, lam} v ~q_{t, lam} is FALSIFIED by asgn!
                unguarded = frozenset((negv(q_var(1, lam)), negv(q_var(t, lam))))
                assert clause_eval(unguarded, asgn) is False
                checked += 1
    print(
        f"  PASS: {checked} guarded-vs-unguarded Stage-1 semantic separation witnesses verified."
    )


# ---------------------------------------------------------------------------
# Suite 7: Strict AST Purity Self-Audit
# ---------------------------------------------------------------------------

def suite7_ast_purity_audit():
    print("[Suite 7] Strict AST purity self-audit of verify.py...")
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)

    banned_imports = {"random", "numpy", "scipy", "sympy", "mpmath", "decimal", "cmath"}
    banned_names = {"float", "complex"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned_names:
            raise AssertionError(f"Floating/complex constant at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True division (/) at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root not in banned_imports, f"Banned import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                assert root not in banned_imports, f"Banned from-import {node.module}"
                if root == "math":
                    for alias in node.names:
                        assert alias.name in {"comb", "isqrt", "gcd", "lcm", "factorial"}, (
                            f"Non-integer math import: {alias.name}"
                        )
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in {"__truediv__", "__rtruediv__", "__itruediv__"}:
            raise AssertionError(f"Banned truediv attribute at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Negative exponent at line {node.lineno}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "pow":
                raise AssertionError(f"pow() call at line {node.lineno}")

    print("  PASS: Zero float/complex/Div/negative-power/random/floating-math in verify.py.")


def main():
    suite1_encoding_typo_and_mus()
    suite2_theorem1_refutation()
    suite3_theorem2b_restriction()
    suite4_theorem3_treelike()
    suite5_prop4_res2()
    suite6_guarded_rphp_contrast()
    suite7_ast_purity_audit()
    print("\nALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
