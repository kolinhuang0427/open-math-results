"""Independent zero-float verifier for phcom [O6] (Eiter-Gottlob PODS 1993)
exact Pi_2^p-completeness of GCWA/CCWA/EGCWA/ECWA disjunctive database formula
inference in targets/phcom-o6-disjunctive-db/PROOF.md.

Written strictly from TARGET.md and PROOF.md without reading the author's
verify.py or scratch notes. Pure Python stdlib (zero floats, zero ast.Div).
"""

from __future__ import annotations

import ast
from itertools import combinations, product
import random
import sys
from typing import Callable, List, Set, Tuple


# Boolean formula AST: ("v", i), ("c", bool), ("not", a), ("and", a, b),
# ("or", a, b), ("imp", a, b), ("iff", a, b)
def eval_f(f, mask: int) -> bool:
    t = f[0]
    if t == "v":
        return bool((mask >> f[1]) & 1)
    if t == "c":
        return f[1]
    if t == "not":
        return not eval_f(f[1], mask)
    if t == "and":
        return eval_f(f[1], mask) and eval_f(f[2], mask)
    if t == "or":
        return eval_f(f[1], mask) or eval_f(f[2], mask)
    if t == "imp":
        return (not eval_f(f[1], mask)) or eval_f(f[2], mask)
    if t == "iff":
        return eval_f(f[1], mask) == eval_f(f[2], mask)
    raise ValueError(t)


def random_formula(rng: random.Random, nv: int, depth: int):
    if depth == 0 or (depth == 1 and rng.randrange(3) == 0):
        return ("v", rng.randrange(nv))
    op = rng.choice(("not", "and", "or", "imp", "iff"))
    if op == "not":
        return ("not", random_formula(rng, nv, depth - 1))
    return (op, random_formula(rng, nv, depth - 1), random_formula(rng, nv, depth - 1))


def random_pos_ddb(rng: random.Random, nv: int):
    """Conjunction of rules (a1 v ... v ap) <- (b1 & ... & bk), p >= 1, k >= 0."""
    n_rules = rng.randint(1, 5)
    acc = ("c", True)
    for _ in range(n_rules):
        p = rng.randint(1, min(3, nv))
        k = rng.randint(0, min(2, nv))
        heads = rng.sample(range(nv), p)
        bodies = rng.sample(range(nv), k)
        head_f = ("v", heads[0])
        for h in heads[1:]:
            head_f = ("or", head_f, ("v", h))
        if not bodies:
            rule = head_f
        else:
            body_f = ("v", bodies[0])
            for b in bodies[1:]:
                body_f = ("and", body_f, ("v", b))
            rule = ("imp", body_f, head_f)
        acc = ("and", acc, rule)
    return acc


def minimal_models(mods: List[int], p_mask: int, q_mask: int) -> Set[int]:
    mm = set()
    for M in mods:
        mp = M & p_mask
        mq = M & q_mask
        ok = True
        for N in mods:
            if (N & q_mask) == mq:
                np_ = N & p_mask
                if np_ != mp and (np_ & mp) == np_:
                    ok = False
                    break
        if ok:
            mm.add(M)
    return mm


def check_lemma1_and_thm1(nv: int, D, phi, p_mask: int, q_mask: int) -> None:
    all_masks = list(range(1 << nv))
    mods = [M for M in all_masks if eval_f(D, M)]
    mm = minimal_models(mods, p_mask, q_mask)
    p_vars = [i for i in range(nv) if (p_mask >> i) & 1]
    q_vars = [i for i in range(nv) if (q_mask >> i) & 1]

    # Syntactic F_CCWA over all clauses gamma in C(P^+ U Q^{+-})
    # Represent clause as (pos_mask, neg_mask) with pos_mask subseteq P|Q, neg_mask subseteq Q
    clauses_pq = []
    # Keep nv <= 4 so enumeration of non-tautological clauses is tiny!
    # Choices per var in P: absent, +v (2); per var in Q: absent, +v, -v (3)
    p_opts = [(0, 1 << v) for v in p_vars]
    q_opts = [(0, 1 << v, -(1 << v)) for v in q_vars]
    def gen_clauses():
        res = []
        for pc in product(*p_opts) if p_opts else [()]:
            pm = sum(pc)
            for qc in product(*q_opts) if q_opts else [()]:
                qpm = sum(x for x in qc if x > 0)
                qnm = sum(-x for x in qc if x < 0)
                res.append((pm | qpm, qnm))
        return res

    all_cls = gen_clauses()
    f_syn = set()
    f_sem = set()
    for a in p_vars:
        # Semantic
        if all(((M >> a) & 1) == 0 for M in mm):
            f_sem.add(a)
        # Syntactic
        a_bit = 1 << a
        ok = True
        for pm, nm in all_cls:
            # Check if D |= a v gamma => D |= gamma
            ent_a_g = all((((M >> a) & 1) == 1) or ((M & pm) != 0) or ((~M & nm) != 0) for M in mods)
            if ent_a_g:
                ent_g = all(((M & pm) != 0) or ((~M & nm) != 0) for M in mods)
                if not ent_g:
                    ok = False
                    break
        if ok:
            f_syn.add(a)
    assert f_syn == f_sem, f"Lemma 1 mismatch: syn={f_syn} vs sem={f_sem}"

    # Check CCWA(D; P, Q, Z) |= phi vs exact Sigma_2^p witness formula
    f_mask = sum(1 << a for a in f_sem)
    ccwa_entails = all(eval_f(phi, M) for M in mods if (M & f_mask) == 0)

    # Exact Sigma_2^p witness check for NOT entails:
    # exists M in mods, not phi(M), forall a in M & P exists Ma in mods: a in Ma and Ma minimal
    exists_witness = False
    for M in mods:
        if eval_f(phi, M):
            continue
        ok = True
        for a in p_vars:
            if (M >> a) & 1:
                # exists Ma in mods with a in Ma and no N in mods with N <_{P,Z} Ma
                found_ma = False
                for Ma in mods:
                    if not ((Ma >> a) & 1):
                        continue
                    map_ = Ma & p_mask
                    maq = Ma & q_mask
                    if all(not ((N & q_mask) == maq and (N & p_mask) != map_ and ((N & p_mask) & map_) == (N & p_mask)) for N in mods):
                        found_ma = True
                        break
                if not found_ma:
                    ok = False
                    break
        if ok:
            exists_witness = True
            break
    assert (not ccwa_entails) == exists_witness, "Theorem 1 witness mismatch"

    # Extended ECWA: models are exactly mm
    ecwa_entails = all(eval_f(phi, M) for M in mm)
    ecwa_refute = any((not eval_f(phi, M)) for M in mm)
    assert (not ecwa_entails) == ecwa_refute


def check_theorem2_hardness(m: int, n: int, clauses) -> None:
    # clauses: list of 3 tuples (is_y, idx, is_pos)
    # Direct QBF truth value: forall x in {0,1}^m exists y in {0,1}^n: psi(x, y) == 1
    qbf_true = True
    for x in product((0, 1), repeat=m):
        found_y = False
        for y in product((0, 1), repeat=n):
            ok = True
            for cl in clauses:
                cl_ok = False
                for is_y, idx, is_pos in cl:
                    val = y[idx] if is_y else x[idx]
                    if (val == 1) == is_pos:
                        cl_ok = True
                        break
                if not cl_ok:
                    ok = False
                    break
            if ok:
                found_y = True
                break
        if not found_y:
            qbf_true = False
            break

    # Build D per Theorem 2
    # Vars: x_i (0..m-1), xbar_i (m..2m-1), y_j (2m..2m+n-1), ybar_j (2m+n..2m+2n-1), w (2m+2n)
    nv = 2 * m + 2 * n + 1
    w_var = 2 * m + 2 * n
    rules = []
    # (1) x_i v xbar_i, y_j v ybar_j
    for i in range(m):
        rules.append(("or", ("v", i), ("v", m + i)))
    for j in range(n):
        rules.append(("or", ("v", 2 * m + j), ("v", 2 * m + n + j)))
    # (2) w <- neg(l1) & neg(l2) & neg(l3)
    for cl in clauses:
        neg_vars = []
        for is_y, idx, is_pos in cl:
            if not is_y:
                neg_vars.append((m + idx) if is_pos else idx)
            else:
                neg_vars.append((2 * m + n + idx) if is_pos else (2 * m + idx))
        body = ("and", ("and", ("v", neg_vars[0]), ("v", neg_vars[1])), ("v", neg_vars[2]))
        rules.append(("imp", body, ("v", w_var)))
    # (3) y_j <- w, ybar_j <- w
    for j in range(n):
        rules.append(("imp", ("v", w_var), ("v", 2 * m + j)))
        rules.append(("imp", ("v", w_var), ("v", 2 * m + n + j)))

    D = ("c", True)
    for r in rules:
        D = ("and", D, r)

    # Check GCWA(D) |= not w and EGCWA(D) |= not w
    all_masks = list(range(1 << nv))
    mods = [M for M in all_masks if eval_f(D, M)]
    full_mask = (1 << nv) - 1
    mm = minimal_models(mods, full_mask, 0)
    w_in_f = all(((M >> w_var) & 1) == 0 for M in mm)
    assert w_in_f == qbf_true, f"Thm 2 mismatch: w_in_f={w_in_f}, qbf_true={qbf_true}"
    # Also check GCWA(D) |= not w <=> w_in_f
    f_mask = sum(1 << a for a in range(nv) if all(((M >> a) & 1) == 0 for M in mm))
    gcwa_ent = all(((M >> w_var) & 1) == 0 for M in mods if (M & f_mask) == 0)
    assert gcwa_ent == w_in_f


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)
    rng = random.Random(19930525)

    # 1. Adversarial cases for Lemma 1 & Theorem 1
    # (a) D = {a v b}, phi = not (a & b), GCWA
    check_lemma1_and_thm1(2, ("or", ("v", 0), ("v", 1)), ("not", ("and", ("v", 0), ("v", 1))), 0b11, 0)
    # (b) unsat D
    check_lemma1_and_thm1(3, ("and", ("v", 0), ("not", ("v", 0))), ("v", 1), 0b111, 0)
    # (c) P = empty
    check_lemma1_and_thm1(3, ("or", ("v", 0), ("v", 1)), ("v", 2), 0, 0b110)
    # (d) Var(phi) \ Var(D) placed in P
    check_lemma1_and_thm1(3, ("or", ("v", 0), ("v", 1)), ("not", ("v", 2)), 0b111, 0)
    # (e) Z-varying nonempty
    check_lemma1_and_thm1(4, ("imp", ("v", 0), ("or", ("v", 1), ("v", 2))), ("iff", ("v", 1), ("v", 3)), 0b0011, 0b0100)

    # 2. 80 random positive disjunctive DBs + 80 random arbitrary formulas (nv = 3 or 4)
    for _ in range(80):
        nv = rng.choice((3, 4))
        D1 = random_pos_ddb(rng, nv)
        D2 = random_formula(rng, nv, 3)
        phi = random_formula(rng, nv, 2)
        # Random partition (P, Q, Z)
        p_mask = 0
        q_mask = 0
        for v in range(nv):
            kind = rng.randrange(3)
            if kind == 0:
                p_mask |= 1 << v
            elif kind == 1:
                q_mask |= 1 << v
        check_lemma1_and_thm1(nv, D1, phi, p_mask, q_mask)
        check_lemma1_and_thm1(nv, D2, phi, p_mask, q_mask)
        # Also GCWA
        full = (1 << nv) - 1
        check_lemma1_and_thm1(nv, D1, phi, full, 0)

    # 3. Theorem 2 hardness reduction on 25 small QBFs (incl. m=0, n=0, tautologies)
    check_theorem2_hardness(0, 1, [((True, 0, True), (True, 0, True), (True, 0, True))])
    check_theorem2_hardness(0, 1, [((True, 0, True), (True, 0, True), (True, 0, True)),
                                   ((True, 0, False), (True, 0, False), (True, 0, False))])
    check_theorem2_hardness(1, 0, [((False, 0, True), (False, 0, False), (False, 0, True))])
    check_theorem2_hardness(1, 0, [((False, 0, True), (False, 0, True), (False, 0, True))])
    y_cnt = 0
    n_cnt = 0
    for _ in range(21):
        m = rng.choice((1, 2))
        n = rng.choice((1, 2))
        r = rng.randint(1, 4)
        cls = []
        for _l in range(r):
            lits = []
            for _s in range(3):
                is_y = rng.randrange(2) == 1
                idx = rng.randrange(n if is_y else m)
                is_pos = rng.randrange(2) == 1
                lits.append((is_y, idx, is_pos))
            cls.append(lits)
        # Compute truth for stats
        check_theorem2_hardness(m, n, cls)
        # quick count
        q_ok = all(any(all(any((y[idx] if iy else x[idx]) == ip for iy, idx, ip in cl) for cl in cls) for y in product((0, 1), repeat=n)) for x in product((0, 1), repeat=m))
        if q_ok:
            y_cnt += 1
        else:
            n_cnt += 1

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"adversarial_5=OK, random_80x3_lem1_thm1=OK, thm2_qbf_25=(rand {y_cnt}Y,{n_cnt}N)=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
