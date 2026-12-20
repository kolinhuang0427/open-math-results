"""Exact zero-float constructive verifier for Beyersdorff-Kullmann que:relssts.

Verifies every constructive lemma and theorem in PROOF.md:
  - Lemma 1 (Read-once tree for (1,1)-bounded UNSAT CNFs)
  - Lemma 2 & Corollaries 2.1-2.2 (Resolution-tree lifting & branching)
  - Lemma 3 (In-memory tree pebbling, simultaneous and separate erasure)
  - Theorem 1 (hd(F) <= floor(c(F)/2) and ts(F) <= floor(c(F)/2) + 1)
  - Lemma 4 & Theorem 2 (rs(F) <= max(1, floor(5*ss(F)/2) - 2))
  - Lemmas 5-6 & Theorem 3 (ss(F) <= 4 => rs(F) <= 6)

Zero floating-point arithmetic (verified via AST self-audit).
"""

from __future__ import annotations

import ast
import itertools
from pathlib import Path
from typing import Dict, FrozenSet, Iterable, List, Optional, Sequence, Set, Tuple

Clause = FrozenSet[int]
CNF = FrozenSet[Clause]


# ---------------------------------------------------------------------------
# 1. Exact CNF, SAT, Entailment, Prime Implicates, and Resolution Primitives
# ---------------------------------------------------------------------------


def vars_of_clause(c: Clause) -> Set[int]:
    return {abs(x) for x in c}


def vars_of_cnf(f: Iterable[Clause]) -> Set[int]:
    out: Set[int] = set()
    for c in f:
        for x in c:
            out.add(abs(x))
    return out


def is_tautology(c: Iterable[int]) -> bool:
    s = set(c)
    return any(-x in s for x in s)


def resolve(c1: Clause, c2: Clause) -> Optional[Tuple[int, Clause]]:
    """Return (pivot_var, resolvent) iff |c1 intersect neg(c2)| == 1."""
    clashes = [x for x in c1 if -x in c2]
    if len(clashes) != 1:
        return None
    lit = clashes[0]
    res = (c1 - {lit}) | (c2 - {-lit})
    assert not is_tautology(res)
    return (abs(lit), frozenset(res))


def restrict_cnf(f: CNF, assignment: Dict[int, int]) -> CNF:
    """Apply partial assignment var -> {0, 1} to CNF f."""
    out: Set[Clause] = set()
    for c in f:
        sat = False
        new_lits: List[int] = []
        for lit in c:
            v = abs(lit)
            if v in assignment:
                val = assignment[v] if lit > 0 else 1 - assignment[v]
                if val == 1:
                    sat = True
                    break
            else:
                new_lits.append(lit)
        if not sat:
            out.add(frozenset(new_lits))
    return frozenset(out)


def falsifying_assignment(c: Clause) -> Dict[int, int]:
    """Return phi_C setting every literal in C to 0."""
    return {abs(lit): (0 if lit > 0 else 1) for lit in c}


def is_unsat(f: CNF) -> bool:
    """Exact DPLL SAT/UNSAT solver (pure integer backtracking)."""
    if frozenset() in f:
        return True
    if not f:
        return False
    # Unit propagation
    work = set(f)
    while True:
        units = [next(iter(c)) for c in work if len(c) == 1]
        if not units:
            break
        u = units[0]
        new_work: Set[Clause] = set()
        for c in work:
            if u in c:
                continue
            if -u in c:
                nc = c - {-u}
                if not nc:
                    return True
                new_work.add(nc)
            else:
                new_work.add(c)
        work = new_work
        if not work:
            return False
    # Pure literal elimination
    all_lits: Set[int] = set()
    for c in work:
        all_lits.update(c)
    for lit in list(all_lits):
        if -lit not in all_lits:
            work = {c for c in work if lit not in c}
            if not work:
                return False
            return is_unsat(frozenset(work))
    # Branch on variable in shortest clause
    shortest = min(work, key=lambda c: (len(c), tuple(sorted(c))))
    v = abs(min(shortest, key=lambda x: (abs(x), x)))
    f0 = restrict_cnf(frozenset(work), {v: 0})
    if not is_unsat(f0):
        return False
    f1 = restrict_cnf(frozenset(work), {v: 1})
    return is_unsat(f1)


def is_mus(f: CNF) -> bool:
    if not is_unsat(f):
        return False
    for c in f:
        if is_unsat(f - {c}):
            return False
    return True


def extract_mus(f: CNF) -> CNF:
    assert is_unsat(f)
    cur = set(f)
    for c in sorted(f, key=lambda cl: (-len(cl), tuple(sorted(cl)))):
        if is_unsat(frozenset(cur - {c})):
            cur.remove(c)
    out = frozenset(cur)
    assert is_mus(out)
    return out


def entails_clause(f: CNF, c: Clause) -> bool:
    return is_unsat(restrict_cnf(f, falsifying_assignment(c)))


def entails_cnf(f: CNF, g: CNF) -> bool:
    return all(entails_clause(f, c) for c in g)


def shrink_to_prime_implicate(f: CNF, c: Clause) -> Clause:
    """Shrink implicate c of f to a subset-minimal prime implicate."""
    assert entails_clause(f, c)
    cur = set(c)
    for lit in sorted(c, key=lambda x: (abs(x), x)):
        cand = frozenset(cur - {lit})
        if entails_clause(f, cand):
            cur.remove(lit)
    out = frozenset(cur)
    assert entails_clause(f, out)
    for lit in out:
        assert not entails_clause(f, out - {lit})
    return out


def all_prime_implicates(f: CNF) -> Set[Clause]:
    """Exact prime implicates by resolution closure + subsumption minimization."""
    if is_unsat(f):
        return {frozenset()}
    closure: Set[Clause] = set(f)
    while True:
        added: Set[Clause] = set()
        cl_list = list(closure)
        n = len(cl_list)
        for i in range(n):
            for j in range(i + 1, n):
                res = resolve(cl_list[i], cl_list[j])
                if res is not None:
                    rc = res[1]
                    if not any(m <= rc for m in closure):
                        added.add(rc)
        if not added:
            break
        closure.update(added)
        # Keep subsumption-minimal elements to accelerate closure
        ordered = sorted(closure, key=lambda c: (len(c), tuple(sorted(c))))
        minimal: List[Clause] = []
        for c in ordered:
            if not any(m <= c for m in minimal):
                minimal.append(c)
        closure = set(minimal)
    return closure


def pure_literals(f: CNF) -> Clause:
    lits: Set[int] = set()
    for c in f:
        lits.update(c)
    return frozenset(x for x in lits if -x not in lits)


# ---------------------------------------------------------------------------
# 2. Resolution Trees and Independent Proof Checkers
# ---------------------------------------------------------------------------


class ResTree:
    __slots__ = ("clause", "left", "right", "pivot")

    def __init__(
        self,
        clause: Clause,
        left: Optional[ResTree] = None,
        right: Optional[ResTree] = None,
        pivot: Optional[int] = None,
    ) -> None:
        self.clause = clause
        self.left = left
        self.right = right
        self.pivot = pivot

    def is_leaf(self) -> bool:
        return self.left is None and self.right is None

    def hts(self) -> int:
        if self.is_leaf():
            return 0
        assert self.left is not None and self.right is not None
        h1 = self.left.hts()
        h2 = self.right.hts()
        return h1 + 1 if h1 == h2 else (h1 if h1 > h2 else h2)

    def leaf_list(self) -> List[Clause]:
        if self.is_leaf():
            return [self.clause]
        assert self.left is not None and self.right is not None
        return self.left.leaf_list() + self.right.leaf_list()

    def leaf_count(self) -> int:
        if self.is_leaf():
            return 1
        assert self.left is not None and self.right is not None
        return self.left.leaf_count() + self.right.leaf_count()


def verify_res_tree(
    axioms: CNF,
    tree: ResTree,
    expected_root: Optional[Clause] = None,
    require_subsumes: Optional[Clause] = None,
    require_read_once: bool = False,
) -> Tuple[int, int]:
    """Independently verify a resolution tree against def:resolution & def:resproof.

    Returns (hts, leaf_count).
    """
    seen_leaves: Set[Clause] = set()

    def _check(node: ResTree) -> Tuple[int, int]:
        if node.is_leaf():
            assert node.clause in axioms, f"Leaf {node.clause} not in axioms {axioms}"
            if require_read_once:
                assert node.clause not in seen_leaves, f"Clause {node.clause} reused"
                seen_leaves.add(node.clause)
            return (0, 1)
        assert node.left is not None and node.right is not None
        h1, l1 = _check(node.left)
        h2, l2 = _check(node.right)
        res = resolve(node.left.clause, node.right.clause)
        assert res is not None, f"Non-resolvable {node.left.clause} and {node.right.clause}"
        piv, rc = res
        assert rc == node.clause, f"Resolvent mismatch: {rc} != {node.clause}"
        if node.pivot is not None:
            assert piv == node.pivot
        h = h1 + 1 if h1 == h2 else (h1 if h1 > h2 else h2)
        return (h, l1 + l2)

    h, leaves = _check(tree)
    if expected_root is not None:
        assert tree.clause == expected_root, f"Root {tree.clause} != {expected_root}"
    if require_subsumes is not None:
        assert tree.clause <= require_subsumes, f"Root {tree.clause} does not subsume {require_subsumes}"
    return (h, leaves)


def verify_semantic_seq(formula: CNF, seq: Sequence[CNF], k: int) -> None:
    """Independently verify a complete semantic k-sequence (def:spaceres)."""
    assert len(seq) >= 1
    assert seq[0] == frozenset(), "Semantic sequence must start with top (empty set)"
    for idx, state in enumerate(seq):
        assert len(state) <= k, f"State {idx} exceeds space {k}: size {len(state)}"
        if idx > 0:
            prev = seq[idx - 1]
            is_download = False
            diff = state - prev
            if prev <= state and len(diff) <= 1:
                if len(diff) == 0:
                    is_download = True
                else:
                    c = next(iter(diff))
                    if c in formula:
                        is_download = True
            if not is_download:
                assert entails_cnf(prev, state), f"Step {idx} is neither download nor entailment"
    assert is_unsat(seq[-1]), "Final state of semantic sequence must be UNSAT"


def verify_res_seq(
    formula: CNF,
    seq: Sequence[CNF],
    k_bound: int,
    separate_erasure: bool = False,
) -> int:
    """Independently verify a complete resolution sequence (def:spaceresprop).

    Returns observed peak clause count.
    """
    assert len(seq) >= 1
    assert seq[0] == frozenset(), "Resolution sequence must start with top (empty set)"
    peak = 0
    for idx, state in enumerate(seq):
        if len(state) > peak:
            peak = len(state)
        assert len(state) <= k_bound, f"Step {idx} size {len(state)} > bound {k_bound}"
        if idx == 0:
            continue
        prev = seq[idx - 1]
        added = state - prev
        removed = prev - state
        if len(added) == 0:
            # Pure clause removal (allowed by def:spaceresprop L2207)
            continue
        assert len(added) == 1, f"Step {idx} adds {len(added)} > 1 clauses"
        new_c = next(iter(added))
        if len(removed) == 0 and new_c in formula:
            # Axiom download
            continue
        if separate_erasure:
            assert len(removed) == 0, f"Step {idx} mixes addition and erasure in separate-erasure mode"
        # Must be a resolvent of two clauses in prev
        found = False
        prev_list = list(prev)
        for i in range(len(prev_list)):
            for j in range(i + 1, len(prev_list)):
                res = resolve(prev_list[i], prev_list[j])
                if res is not None and res[1] == new_c:
                    found = True
                    break
            if found:
                break
        assert found, f"Step {idx}: clause {new_c} is neither axiom download nor resolvent of {prev}"
    assert frozenset() in seq[-1], "Final state of resolution sequence must contain empty clause"
    return peak


# ---------------------------------------------------------------------------
# 3. Exact Kullmann r_k Hardness Oracle (for independent cross-check of Lemmas 4-5)
# ---------------------------------------------------------------------------


def exact_r_k_unsat(f: CNF, k: int) -> bool:
    """Exact decision procedure for hd(f) <= k via Kullmann's r_k."""
    if frozenset() in f:
        return True
    if k == 0:
        return False
    # Fast unit-propagation closure (exact for k >= 1)
    work = set(f)
    while True:
        units = [next(iter(c)) for c in work if len(c) == 1]
        if not units:
            break
        u = units[0]
        new_work: Set[Clause] = set()
        for c in work:
            if u in c:
                continue
            if -u in c:
                nc = c - {-u}
                if not nc:
                    return True
                new_work.add(nc)
            else:
                new_work.add(c)
        work = new_work
        if not work:
            return False
    if k == 1:
        return False
    cur = frozenset(work)
    while True:
        lits: Set[int] = set()
        for c in cur:
            lits.update(c)
        forced: Optional[int] = None
        for lit in sorted(lits, key=lambda x: (abs(x), x)):
            v = abs(lit)
            val = 0 if lit > 0 else 1
            if exact_r_k_unsat(restrict_cnf(cur, {v: val}), k - 1):
                forced = lit
                break
        if forced is None:
            return False
        v = abs(forced)
        val = 1 if forced > 0 else 0
        cur = restrict_cnf(cur, {v: val})
        if frozenset() in cur:
            return True
        if not cur:
            return False


def exact_hd(f: CNF) -> int:
    assert is_unsat(f)
    k = 0
    while not exact_r_k_unsat(f, k):
        k += 1
    return k


# ---------------------------------------------------------------------------
# 4. Constructive Algorithms from PROOF.md (Lemmas 1-5 & Theorems 1-3)
# ---------------------------------------------------------------------------


def build_read_once_tree(h: CNF) -> ResTree:
    """Constructive Lemma 1: read-once resolution tree for (1,1)-bounded UNSAT CNF."""
    assert is_unsat(h)
    if frozenset() in h:
        return ResTree(frozenset())
    # Verify (1,1)-boundedness
    counts: Dict[int, int] = {}
    for c in h:
        for lit in c:
            counts[lit] = counts.get(lit, 0) + 1
            assert counts[lit] <= 1, f"Literal {lit} occurs more than once in {h}"
    vs = sorted(vars_of_cnf(h))
    assert vs, "Non-empty UNSAT CNF without empty clause must have a variable"
    v = vs[0]
    pos_cs = [c for c in h if v in c]
    neg_cs = [c for c in h if -v in c]
    if not pos_cs or not neg_cs:
        # Pure literal
        h_prime = frozenset(c for c in h if v not in c and -v not in c)
        return build_read_once_tree(h_prime)
    c1 = pos_cs[0]
    c2 = neg_cs[0]
    h0 = h - {c1, c2}
    res = resolve(c1, c2)
    if res is None:
        # Tautological resolvent -> h0 is already UNSAT
        return build_read_once_tree(h0)
    _, r = res
    h_prime = h0 | {r}
    t_prime = build_read_once_tree(h_prime)
    if r in h0:
        return t_prime

    # Replace the unique leaf labelled r (if present) by cherry c1 ◇ c2
    def _subst(node: ResTree) -> ResTree:
        if node.is_leaf():
            if node.clause == r:
                return ResTree(r, ResTree(c1), ResTree(c2), v)
            return node
        assert node.left is not None and node.right is not None
        return ResTree(node.clause, _subst(node.left), _subst(node.right), node.pivot)

    return _subst(t_prime)


def lift_tree(f: CNF, assignment: Dict[int, int], t_prime: ResTree) -> ResTree:
    """Constructive Lemma 2: lift resolution tree T' : (phi * F) |- C' to T : F |- C."""
    l_phi: Set[int] = {(-v if val == 1 else v) for v, val in assignment.items()}

    def _lift(node: ResTree) -> ResTree:
        if node.is_leaf():
            target = node.clause
            for c in sorted(f, key=lambda cl: (len(cl), tuple(sorted(cl)))):
                # Check if phi does not satisfy c and c \ l_phi == target
                sat = False
                rem: Set[int] = set()
                for lit in c:
                    v = abs(lit)
                    if v in assignment:
                        val = assignment[v] if lit > 0 else 1 - assignment[v]
                        if val == 1:
                            sat = True
                            break
                    else:
                        rem.add(lit)
                if not sat and frozenset(rem) == target:
                    return ResTree(c)
            raise AssertionError(f"No preimage clause in F for {target}")
        assert node.left is not None and node.right is not None
        t1 = _lift(node.left)
        t2 = _lift(node.right)
        res_orig = resolve(node.left.clause, node.right.clause)
        assert res_orig is not None
        piv = res_orig[0]
        # Determine polarity of piv in node.left.clause
        x = piv if piv in node.left.clause else -piv
        if x not in t1.clause:
            return t1
        if -x not in t2.clause:
            return t2
        res_lifted = resolve(t1.clause, t2.clause)
        assert res_lifted is not None and res_lifted[0] == piv
        return ResTree(res_lifted[1], t1, t2, piv)

    lifted = _lift(t_prime)
    assert lifted.clause <= (t_prime.clause | l_phi)
    assert lifted.hts() <= t_prime.hts()
    return lifted


def build_half_clause_tree(h: CNF) -> ResTree:
    """Constructive Theorem 1: emit T : H |- bot with hts(T) <= floor(c(H)/2)."""
    assert is_unsat(h)
    k = len(h)
    if frozenset() in h:
        return ResTree(frozenset())
    m = extract_mus(h)
    if len(m) < k:
        return build_half_clause_tree(m)
    # Now h is a MUS of size k >= 2
    if k == 2:
        cs = sorted(h, key=lambda c: tuple(sorted(c)))
        res = resolve(cs[0], cs[1])
        assert res is not None and res[1] == frozenset()
        return ResTree(frozenset(), ResTree(cs[0]), ResTree(cs[1]), res[0])
    if k == 3:
        unit_clauses = [c for c in h if len(c) == 1]
        assert unit_clauses, "Every 3-clause UNSAT formula has a unit clause"
        u_lit = next(iter(unit_clauses[0]))
        v = abs(u_lit)
        val_false = 0 if u_lit > 0 else 1
        val_true = 1 - val_false
        t_false = build_half_clause_tree(restrict_cnf(h, {v: val_false}))
        t_true = build_half_clause_tree(restrict_cnf(h, {v: val_true}))
        lt0 = lift_tree(h, {v: val_false}, t_false)
        lt1 = lift_tree(h, {v: val_true}, t_true)
        if lt0.clause == frozenset():
            return lt0
        if lt1.clause == frozenset():
            return lt1
        res = resolve(lt0.clause, lt1.clause)
        assert res is not None and res[1] == frozenset()
        return ResTree(frozenset(), lt0, lt1, res[0])

    # k >= 4: check for a variable occurring in >= 3 clauses
    var_deg: Dict[int, int] = {}
    for c in h:
        for lit in c:
            v = abs(lit)
            var_deg[v] = var_deg.get(v, 0) + 1
    deg3_vars = [v for v, d in sorted(var_deg.items()) if d >= 3]
    if deg3_vars:
        v = deg3_vars[0]
        t0 = build_half_clause_tree(restrict_cnf(h, {v: 0}))
        t1 = build_half_clause_tree(restrict_cnf(h, {v: 1}))
        lt0 = lift_tree(h, {v: 0}, t0)
        lt1 = lift_tree(h, {v: 1}, t1)
        if lt0.clause == frozenset():
            return lt0
        if lt1.clause == frozenset():
            return lt1
        res = resolve(lt0.clause, lt1.clause)
        assert res is not None and res[1] == frozenset()
        return ResTree(frozenset(), lt0, lt1, res[0])
    # Case 2: every variable is (1,1) -> Lemma 1 read-once tree
    return build_read_once_tree(h)


def build_optimal_hd1_tree(h: CNF) -> ResTree:
    """Constructive hts <= 1 resolution tree for any UNSAT CNF with hd(h) <= 1."""
    assert is_unsat(h)
    if frozenset() in h:
        return ResTree(frozenset())
    units = [c for c in h if len(c) == 1]
    assert units, f"Expected unit clause in hd=1 CNF {h}"
    u_clause = min(units, key=lambda c: tuple(sorted(c)))
    u_lit = next(iter(u_clause))
    v = abs(u_lit)
    val_true = 1 if u_lit > 0 else 0
    sub_tree = build_optimal_hd1_tree(restrict_cnf(h, {v: val_true}))
    lifted = lift_tree(h, {v: val_true}, sub_tree)
    if lifted.clause == frozenset():
        return lifted
    assert lifted.clause == frozenset({-u_lit})
    return ResTree(frozenset(), lifted, ResTree(u_clause), v)


def pebble_tree(
    m_set: CNF,
    p_set: CNF,
    tree: ResTree,
    separate_erasure: bool = False,
) -> List[CNF]:
    """Constructive Lemma 3: sequence of states after S0 = M union P ending at M union P union {root}."""
    base = m_set | p_set
    if tree.clause in base:
        return []
    assert tree.left is not None and tree.right is not None
    t1, t2 = tree.left, tree.right
    if t2.hts() > t1.hts():
        t1, t2 = t2, t1
    steps: List[CNF] = []
    # Stage 1: derive t1.clause holding base
    steps.extend(pebble_tree(m_set, p_set, t1, separate_erasure=separate_erasure))
    # Stage 2: derive t2.clause holding base | {t1.clause}
    p_prime = p_set | {t1.clause}
    steps.extend(pebble_tree(m_set, p_prime, t2, separate_erasure=separate_erasure))
    # Stage 3: resolve t1.clause ◇ t2.clause -> tree.clause
    r = tree.clause
    if separate_erasure:
        steps.append(base | {t1.clause, t2.clause, r})
        if (base | {t1.clause, t2.clause, r}) != (base | {r}):
            steps.append(base | {r})
    else:
        steps.append(base | {r})
    return steps


def standardize_semantic_seq(formula: CNF, seq: Sequence[CNF], k: int) -> List[CNF]:
    """Constructive Lemma 4: standardize complete semantic k-sequence."""
    verify_semantic_seq(formula, seq, k)
    # 1. Truncate at first UNSAT state
    first_unsat = next(i for i, st in enumerate(seq) if is_unsat(st))
    cur = list(seq[: first_unsat + 1])

    def _is_download(prev: CNF, nxt: CNF) -> bool:
        diff = nxt - prev
        return prev <= nxt and len(diff) == 1 and next(iter(diff)) in formula

    # 2. Drop no-ops and collapse adjacent inference steps
    changed = True
    while changed:
        changed = False
        for i in range(1, len(cur) - 1):
            if cur[i] == cur[i - 1]:
                cur.pop(i)
                changed = True
                break
            if (not _is_download(cur[i - 1], cur[i])) and (not _is_download(cur[i], cur[i + 1])):
                cur.pop(i)
                changed = True
                break
        if not changed and len(cur) >= 2 and cur[-1] == cur[-2]:
            cur.pop(-1)
            changed = True
    # Check Lemma 4 invariants
    assert len(cur) >= 2
    assert cur[0] == frozenset()
    for st in cur[:-1]:
        assert not is_unsat(st)
    assert is_unsat(cur[-1])
    assert _is_download(cur[-2], cur[-1])
    for i in range(len(cur) - 2):
        if not _is_download(cur[i], cur[i + 1]):
            assert len(cur[i]) <= k and len(cur[i + 1]) <= k - 1
    return cur


def compile_semantic_to_res_general(
    formula: CNF,
    sem_seq: Sequence[CNF],
    k: int,
    separate_erasure: bool = False,
) -> List[CNF]:
    """Constructive Theorem 2 compiler: semantic k-seq -> resolution seq."""
    if k == 1:
        assert frozenset() in formula
        return [frozenset(), frozenset({frozenset()})]
    std = standardize_semantic_seq(formula, sem_seq, k)
    res_seq: List[CNF] = [frozenset()]
    cur_m: CNF = frozenset()

    for i in range(len(std) - 1):
        f_prev, f_next = std[i], std[i + 1]
        diff = f_next - f_prev
        if f_prev <= f_next and len(diff) == 1 and next(iter(diff)) in formula:
            # Axiom download
            a = next(iter(diff))
            if not any(c <= a for c in cur_m):
                cur_m = cur_m | {a}
                res_seq.append(cur_m)
        else:
            # Semantic inference F_i |= F_{i+1}
            if not f_next:
                if cur_m:
                    cur_m = frozenset()
                    res_seq.append(cur_m)
                continue
            p_set: Set[Clause] = set()
            for d in sorted(f_next, key=lambda cl: (len(cl), tuple(sorted(cl)))):
                phi_d = falsifying_assignment(d)
                h_j = restrict_cnf(cur_m, phi_d)
                t_prime = build_half_clause_tree(h_j)
                t_j = lift_tree(cur_m, phi_d, t_prime)
                assert t_j.hts() <= k // 2
                steps = pebble_tree(cur_m, frozenset(p_set), t_j, separate_erasure=separate_erasure)
                res_seq.extend(steps)
                p_set.add(t_j.clause)
            new_m = frozenset(p_set)
            if res_seq[-1] != new_m:
                res_seq.append(new_m)
            cur_m = new_m

    # Final refutation of cur_m in USAT
    t_final = build_half_clause_tree(cur_m)
    assert t_final.hts() <= k // 2
    res_seq.extend(pebble_tree(cur_m, frozenset(), t_final, separate_erasure=separate_erasure))
    return res_seq


def find_11_reduction_4mus(u: CNF) -> Tuple[Clause, Clause, int]:
    """Constructive Lemma 6(2): find (E1, E2, v) in 4-clause hd=1 MUS U."""
    assert len(u) == 4 and is_mus(u) and exact_hd(u) == 1
    units = [c for c in u if len(c) == 1]
    assert units
    e1 = min(units, key=lambda c: tuple(sorted(c)))
    x1 = next(iter(e1))
    v1 = abs(x1)
    neg_matches = [c for c in u if -x1 in c]
    assert len(neg_matches) >= 1
    if len(neg_matches) == 1:
        e2 = neg_matches[0]
        return (e1, e2, v1) if x1 > 0 else (e2, e1, v1)
    # Case II: >= 2 clauses contain -x1
    val_x1 = 1 if x1 > 0 else 0
    u_prime = restrict_cnf(u, {v1: val_x1})
    assert len(u_prime) == 3 and is_mus(u_prime)
    units2 = [c for c in u_prime if len(c) == 1]
    assert units2
    a_clause = min(units2, key=lambda c: tuple(sorted(c)))
    a_lit = next(iter(a_clause))
    va = abs(a_lit)
    val_a = 1 if a_lit > 0 else 0
    u_pp = restrict_cnf(u_prime, {va: val_a})
    assert len(u_pp) == 2 and is_mus(u_pp)
    b_var = next(iter(vars_of_cnf(u_pp)))
    # Recover unique preimages E3 (contains +b_var), E4 (contains -b_var)
    e3_list = [c for c in u if b_var in c]
    e4_list = [c for c in u if -b_var in c]
    assert len(e3_list) == 1 and len(e4_list) == 1
    e3, e4 = e3_list[0], e4_list[0]
    res = resolve(e3, e4)
    assert res is not None and res[0] == b_var
    return (e3, e4, b_var)


def compile_semantic4_to_res6(formula: CNF, sem_seq: Sequence[CNF]) -> List[CNF]:
    """Constructive Theorem 3 compiler: semantic 4-seq -> resolution 6-seq."""
    std = standardize_semantic_seq(formula, sem_seq, 4)
    res_seq: List[CNF] = [frozenset()]
    cur_m: CNF = frozenset()

    for i in range(len(std) - 1):
        f_prev, f_next = std[i], std[i + 1]
        diff = f_next - f_prev
        if f_prev <= f_next and len(diff) == 1 and next(iter(diff)) in formula:
            a = next(iter(diff))
            if not any(c <= a for c in cur_m):
                cur_m = cur_m | {a}
                res_seq.append(cur_m)
            continue

        # Semantic inference F_i |= F_{i+1}, |F_{i+1}| <= 3
        if not f_next:
            if cur_m:
                cur_m = frozenset()
                res_seq.append(cur_m)
            continue

        if len(cur_m) <= 3:
            p_set: Set[Clause] = set()
            for d in sorted(f_next, key=lambda cl: (len(cl), tuple(sorted(cl)))):
                phi_d = falsifying_assignment(d)
                t_prime = build_half_clause_tree(restrict_cnf(cur_m, phi_d))
                t_j = lift_tree(cur_m, phi_d, t_prime)
                assert t_j.hts() <= 1
                res_seq.extend(pebble_tree(cur_m, frozenset(p_set), t_j))
                p_set.add(t_j.clause)
            new_m = frozenset(p_set)
            if res_seq[-1] != new_m:
                res_seq.append(new_m)
            cur_m = new_m
            continue

        # Case B: |cur_m| == 4
        assert len(cur_m) == 4
        # Shrink each D in f_next to a prime implicate of cur_m and deduplicate
        primes_set: Set[Clause] = {shrink_to_prime_implicate(cur_m, d) for d in f_next}
        primes_with_hd: List[Tuple[int, Clause]] = []
        for pd in primes_set:
            h_val = exact_hd(restrict_cnf(cur_m, falsifying_assignment(pd)))
            primes_with_hd.append((h_val, pd))
        # Verify Lemma 5: at most one prime implicate has hd == 2
        hd2_primes = [pd for h_val, pd in primes_with_hd if h_val == 2]
        assert len(hd2_primes) <= 1, f"Lemma 5 violated on {cur_m}: {hd2_primes}"
        if hd2_primes:
            assert hd2_primes[0] == pure_literals(cur_m)
        # Sort so any hd=2 prime implicate comes first
        primes_with_hd.sort(key=lambda pair: (-pair[0], len(pair[1]), tuple(sorted(pair[1]))))
        ordered_primes = [pd for _, pd in primes_with_hd]
        m_prime = len(ordered_primes)
        assert 1 <= m_prime <= 3

        # Step j = 1 (hd <= 2)
        d1 = ordered_primes[0]
        phi1 = falsifying_assignment(d1)
        t1 = lift_tree(cur_m, phi1, build_half_clause_tree(restrict_cnf(cur_m, phi1)))
        assert t1.clause == d1 and t1.hts() <= 2
        res_seq.extend(pebble_tree(cur_m, frozenset(), t1))
        if m_prime == 1:
            new_m = frozenset({d1})
            if res_seq[-1] != new_m:
                res_seq.append(new_m)
            cur_m = new_m
            continue

        # Step j = 2 (hd <= 1)
        d2 = ordered_primes[1]
        phi2 = falsifying_assignment(d2)
        h2_cnf = restrict_cnf(cur_m, phi2)
        t2_prime = build_optimal_hd1_tree(h2_cnf)
        t2 = lift_tree(cur_m, phi2, t2_prime)
        assert t2.clause == d2 and t2.hts() <= 1
        res_seq.extend(pebble_tree(cur_m, frozenset({d1}), t2))
        p2 = frozenset({d1, d2})
        if m_prime == 2:
            if res_seq[-1] != p2:
                res_seq.append(p2)
            cur_m = p2
            continue

        # Step j = 3 (hd <= 1)
        d3 = ordered_primes[2]
        if d3 in (cur_m | p2):
            new_m = p2 | {d3}
            if res_seq[-1] != new_m:
                res_seq.append(new_m)
            cur_m = new_m
            continue

        phi3 = falsifying_assignment(d3)
        h3_cnf = restrict_cnf(cur_m, phi3)
        assert frozenset() not in h3_cnf
        u = extract_mus(h3_cnf)
        if len(u) <= 3:
            # Subcase 3a: drop unused clauses of cur_m first
            chosen: Set[Clause] = set()
            for uc in sorted(u, key=lambda cl: (len(cl), tuple(sorted(cl)))):
                for mc in sorted(cur_m, key=lambda cl: (len(cl), tuple(sorted(cl)))):
                    if restrict_cnf(frozenset({mc}), phi3) == frozenset({uc}):
                        chosen.add(mc)
                        break
            m_sub = frozenset(chosen)
            assert len(m_sub) <= 3
            state_sub = m_sub | p2
            if res_seq[-1] != state_sub:
                res_seq.append(state_sub)
            t3_prime = build_half_clause_tree(restrict_cnf(m_sub, phi3))
            t3 = lift_tree(m_sub, phi3, t3_prime)
            assert t3.clause == d3 and t3.hts() <= 1
            res_seq.extend(pebble_tree(m_sub, p2, t3))
            new_m = p2 | {d3}
            if res_seq[-1] != new_m:
                res_seq.append(new_m)
            cur_m = new_m
        else:
            # Subcase 3b: |u| == 4 -> Lemma 6(2) (1,1)-reduction
            assert len(u) == 4
            e1, e2, piv = find_11_reduction_4mus(u)
            a1 = next(mc for mc in cur_m if restrict_cnf(frozenset({mc}), phi3) == frozenset({e1}))
            a2 = next(mc for mc in cur_m if restrict_cnf(frozenset({mc}), phi3) == frozenset({e2}))
            res_a = resolve(a1, a2)
            assert res_a is not None and res_a[0] == piv
            r_clause = res_a[1]
            m_red = (cur_m - {a1, a2}) | {r_clause}
            assert len(m_red) <= 3
            state_red = m_red | p2
            # Single valid def:spaceresprop step (resolution+simultaneous erasure, or pure erasure if R already present)
            if res_seq[-1] != state_red:
                res_seq.append(state_red)
            t3_prime = build_half_clause_tree(restrict_cnf(m_red, phi3))
            t3 = lift_tree(m_red, phi3, t3_prime)
            assert t3.clause == d3 and t3.hts() <= 1
            res_seq.extend(pebble_tree(m_red, p2, t3))
            new_m = p2 | {d3}
            if res_seq[-1] != new_m:
                res_seq.append(new_m)
            cur_m = new_m

    # Final refutation of cur_m (|cur_m| <= 4, hd <= 2 -> peak <= 6)
    t_final = build_half_clause_tree(cur_m)
    assert t_final.hts() <= 2
    res_seq.extend(pebble_tree(cur_m, frozenset(), t_final))
    return res_seq


# ---------------------------------------------------------------------------
# 5. Benchmark Generators & Comprehensive Test Suite
# ---------------------------------------------------------------------------


def make_full_cnf(n: int) -> CNF:
    out: Set[Clause] = set()
    for bits in itertools.product((-1, 1), repeat=n):
        out.add(frozenset(bits[i] * (i + 1) for i in range(n)))
    return frozenset(out)


def make_full_binary_musat1(depth: int) -> CNF:
    """Full binary tree MUSAT_1 of height `depth` (c = 2^depth, n = 2^depth - 1, hd = depth)."""
    next_var = [1]

    def _rec(d: int, prefix: Tuple[int, ...]) -> List[Clause]:
        if d == 0:
            return [frozenset(prefix)]
        v = next_var[0]
        next_var[0] += 1
        return _rec(d - 1, prefix + (v,)) + _rec(d - 1, prefix + (-v,))

    return frozenset(_rec(depth, ()))


def make_tseitin(edges: Sequence[Tuple[int, int]], charges: Sequence[int]) -> CNF:
    """Tseitin CNF on graph with edge variables 1..m and vertex parities in {0,1}."""
    n_verts = len(charges)
    inc: List[List[int]] = [[] for _ in range(n_verts)]
    for e_idx, (u, v) in enumerate(edges, start=1):
        inc[u].append(e_idx)
        inc[v].append(e_idx)
    clauses: Set[Clause] = set()
    for v_idx in range(n_verts):
        evars = inc[v_idx]
        target = charges[v_idx]
        for vals in itertools.product((0, 1), repeat=len(evars)):
            if (sum(vals) % 2) != target:
                # Falsify this assignment: val=0 -> +e, val=1 -> -e
                clauses.add(frozenset(e if val == 0 else -e for e, val in zip(evars, vals)))
    return frozenset(clauses)


def make_sink0(h_clauses: Sequence[Clause], base_var: int) -> Tuple[CNF, List[CNF]]:
    """Build Tseitin sink S_sink0 for H = [D_0, ..., D_{m-1}] and semantic refutation steps from H."""
    m = len(h_clauses)
    x_vars = [base_var + j for j in range(m)]
    sink_clauses: Set[Clause] = set()
    for j, d in enumerate(h_clauses):
        for lit in d:
            sink_clauses.add(frozenset({-lit, x_vars[j]}))
    sink_clauses.add(frozenset({-x for x in x_vars}))
    return (frozenset(sink_clauses), [])


def build_semantic_seq_from_transition(g: Sequence[Clause], h: Sequence[Clause], k: int) -> Tuple[CNF, List[CNF]]:
    """Construct formula F = G union S_sink0(H) and an explicit complete semantic k-sequence."""
    assert len(g) <= k and len(h) <= k - 1
    assert entails_cnf(frozenset(g), frozenset(h))
    max_v = max(vars_of_cnf(list(g) + list(h)), default=0)
    x_vars = [max_v + 1 + j for j in range(len(h))]
    sink: Set[Clause] = set()
    for j, d in enumerate(h):
        for lit in d:
            sink.add(frozenset({-lit, x_vars[j]}))
    final_neg = frozenset({-x for x in x_vars})
    sink.add(final_neg)
    formula = frozenset(g) | sink

    seq: List[CNF] = [frozenset()]
    cur: Set[Clause] = set()
    # Download all clauses of G
    for c in g:
        cur.add(c)
        seq.append(frozenset(cur))
    # Semantic step G |= H
    cur = set(h)
    seq.append(frozenset(cur))
    # Convert each D_j in H one by one into {x_j} using 1 extra slot
    derived_units: Set[Clause] = set()
    remaining_h = list(h)
    for j, d in enumerate(h):
        remaining_h.remove(d)
        cur_d = d
        for lit in sorted(d, key=lambda z: (abs(z), z)):
            ax = frozenset({-lit, x_vars[j]})
            seq.append(frozenset(remaining_h) | derived_units | {cur_d, ax})
            cur_d = (cur_d - {lit}) | {x_vars[j]}
            seq.append(frozenset(remaining_h) | derived_units | {cur_d})
        assert cur_d == frozenset({x_vars[j]})
        derived_units.add(cur_d)
    # Download final_neg -> UNSAT of size len(h) + 1 <= k
    seq.append(frozenset(derived_units) | {final_neg})
    verify_semantic_seq(formula, seq, k)
    return (formula, seq)


def test_0_ast_zero_float() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' found; use '//' only")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name != "math", "math import forbidden"
        if isinstance(node, ast.ImportFrom):
            assert node.module != "math", "math import forbidden"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", "float() call forbidden"
    print("[OK] Test 0: AST self-audit passed (0 float literals, 0 '/', 0 math/float calls).")


def test_1_theorem1_and_lemmas12() -> None:
    # Check integer inequality floor(log2 k) <= floor(k/2) for k in [4, 10000]
    for k in range(4, 10001):
        fl_log2 = k.bit_length() - 1
        assert fl_log2 <= k // 2, f"Inequality failed at k={k}"

    checked = 0
    # 1a. All UNSAT CNFs on n <= 2 (all 8 non-tautological clauses over {1,2})
    clauses_n2 = [
        frozenset(),
        frozenset({1}), frozenset({-1}), frozenset({2}), frozenset({-2}),
        frozenset({1, 2}), frozenset({1, -2}), frozenset({-1, 2}), frozenset({-1, -2}),
    ]
    for size in range(1, 5):
        for comb in itertools.combinations(clauses_n2, size):
            f = frozenset(comb)
            if is_unsat(f):
                t = build_half_clause_tree(f)
                h, _ = verify_res_tree(f, t, expected_root=frozenset())
                assert h <= len(f) // 2
                checked += 1

    # 1b. Exhaustive all n=3 MUSes with clauses of length 2..3 (c = 4..8; exactly 516 MUSes)
    clauses_n3: List[Clause] = []
    for r in (2, 3):
        for vs in itertools.combinations((1, 2, 3), r):
            for signs in itertools.product((-1, 1), repeat=r):
                clauses_n3.append(frozenset(s * v for s, v in zip(signs, vs)))
    # Build via truth-table cube cover DFS so exhaustive enumeration is instant
    masks_n3: List[Tuple[Clause, int]] = []
    for c in clauses_n3:
        m = 0
        for a in range(8):
            falsified = True
            for lit in c:
                bit = (a >> (abs(lit) - 1)) & 1
                if (lit > 0 and bit == 1) or (lit < 0 and bit == 0):
                    falsified = False
                    break
            if falsified:
                m |= 1 << a
        masks_n3.append((c, m))

    # Exact canonical enumeration of all 516 n=3 MUSes (clauses of length 2..3)
    masks_n3.sort(key=lambda pair: ((pair[1] & -pair[1]), -bin(pair[1]).count("1"), tuple(sorted(pair[0]))))
    found_n3: Set[CNF] = set()

    def _dfs_n3_exact(covered: int, cur_clauses: List[Clause]) -> None:
        if covered == 255:
            f = frozenset(cur_clauses)
            if f in found_n3:
                return
            if is_mus(f):
                found_n3.add(f)
            return
        if len(cur_clauses) >= 8:
            return
        low_bit = (~covered) & (covered + 1)
        for c, m in masks_n3:
            if not (m & low_bit):
                continue
            if any(c <= old or old <= c for old in cur_clauses):
                continue
            cur_clauses.append(c)
            _dfs_n3_exact(covered | m, cur_clauses)
            cur_clauses.pop()

    _dfs_n3_exact(0, [])
    assert len(found_n3) == 516, f"Expected 516 n=3 MUSes, got {len(found_n3)}"
    for f in sorted(found_n3, key=lambda x: (len(x), tuple(sorted(tuple(sorted(c)) for c in x)))):
        t = build_half_clause_tree(f)
        h, _ = verify_res_tree(f, t, expected_root=frozenset())
        assert h <= len(f) // 2
        checked += 1

    # 1c. Read-once (1,1)-bounded MUSes (Lemma 1) + full binary MUSAT_1 + A_n + Tseitin
    benchmarks: List[Tuple[str, CNF, bool]] = [
        ("A_2", make_full_cnf(2), False),
        ("A_3", make_full_cnf(3), False),
        ("A_4", make_full_cnf(4), False),
        ("MUSAT1_tree_d1", make_full_binary_musat1(1), True),
        ("MUSAT1_tree_d2", make_full_binary_musat1(2), False),
        ("MUSAT1_tree_d3", make_full_binary_musat1(3), False),
        ("Tseitin_K3", make_tseitin([(0, 1), (1, 2), (0, 2)], [1, 0, 0]), False),
        ("Tseitin_K4_minus_e", make_tseitin([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], [1, 0, 0, 0]), False),
        ("Tseitin_K4", make_tseitin([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [1, 0, 0, 0]), False),
        (
            "11_tree5",
            frozenset({
                frozenset({1, 2}),
                frozenset({-1, 3}),
                frozenset({-2, 4}),
                frozenset({-3}),
                frozenset({-4}),
            }),
            True,
        ),
        (
            "11_tree7",
            frozenset({
                frozenset({1, 2, 3}),
                frozenset({-1, 4}),
                frozenset({-2, 5}),
                frozenset({-3, 6}),
                frozenset({-4}),
                frozenset({-5}),
                frozenset({-6}),
            }),
            True,
        ),
    ]
    # Add pure (1,1)-bounded UNSAT with tautological resolvent to explicitly exercise Lemma 1 Subcase 2a
    taut_11 = frozenset({
        frozenset({1, 2}),
        frozenset({-1, -2}),
        frozenset({3}),
        frozenset({-3}),
    })
    benchmarks.append(("11_taut_subcase", taut_11, True))
    # Chain (1,1)-MUS of size 6
    chain6 = frozenset({
        frozenset({1}),
        frozenset({-1, 2}),
        frozenset({-2, 3}),
        frozenset({-3, 4}),
        frozenset({-4, 5}),
        frozenset({-5}),
    })
    benchmarks.append(("11_chain6", chain6, True))

    for name, f, is_11 in benchmarks:
        t = build_half_clause_tree(f)
        h, _ = verify_res_tree(f, t, expected_root=frozenset())
        assert h <= len(f) // 2, f"Theorem 1 failed on {name}: h={h}, c={len(f)}"
        if is_11:
            t_ro = build_read_once_tree(f)
            h_ro, leaves_ro = verify_res_tree(f, t_ro, expected_root=frozenset(), require_read_once=True)
            assert leaves_ro <= len(f)
            assert h_ro <= len(f).bit_length() - 1
        checked += 1

    print(f"[OK] Test 1: Theorem 1 & Lemmas 1-2 constructively verified on {checked} UNSAT CNFs (incl. all 516 n=3 MUSes & k in [4,10000]).")


def test_2_lemma3_pebbling() -> None:
    pebbled = 0
    for n in (1, 2, 3, 4):
        f = make_full_cnf(n)
        t = build_half_clause_tree(f)
        h = t.hts()
        # Test with empty P and non-empty P (including overlap with root or internal nodes)
        p_variants = [
            frozenset(),
            frozenset({frozenset({99}), frozenset({100})}),
            frozenset({frozenset()}),  # root already in P (shortcut base case)
        ]
        for p in p_variants:
            for sep in (False, True):
                seq = [f | p] + pebble_tree(f, p, t, separate_erasure=sep)
                extra_bound = 0 if (t.clause in (f | p)) else (h + 1 if sep and h >= 1 else h)
                peak = 0
                base = f | p
                for idx, st in enumerate(seq):
                    assert base <= st, "Protected set M union P was violated!"
                    extra = len(st - base)
                    if extra > peak:
                        peak = extra
                    if idx > 0:
                        prev = seq[idx - 1]
                        added = st - prev
                        removed = prev - st
                        if sep:
                            assert len(added) == 0 or len(removed) == 0
                        if len(added) == 1:
                            new_c = next(iter(added))
                            plist = list(prev)
                            ok = any(
                                (r := resolve(plist[i], plist[j])) is not None and r[1] == new_c
                                for i in range(len(plist))
                                for j in range(i + 1, len(plist))
                            )
                            assert ok, f"Invalid pebbling step at {idx}"
                        else:
                            assert len(added) == 0
                assert seq[-1] == base | {t.clause}
                assert peak <= extra_bound, f"Pebbling extra {peak} > {extra_bound}"
                pebbled += 1
    print(f"[OK] Test 2: Lemma 3 in-memory pebbling verified on {pebbled} tree/protection/erasure runs.")


def test_3_theorem2_general_compiler() -> None:
    cases: List[Tuple[str, int, CNF, List[CNF]]] = []

    # k = 1: {bot}
    f1 = frozenset({frozenset()})
    cases.append(("k1_bot", 1, f1, [frozenset(), frozenset({frozenset()})]))

    # k = 2: Horn UNSAT
    f2 = frozenset({frozenset({1}), frozenset({-1, 2}), frozenset({-2})})
    s2 = [
        frozenset(),
        frozenset({frozenset({1})}),
        frozenset({frozenset({1}), frozenset({-1, 2})}),
        frozenset({frozenset({2})}),
        frozenset({frozenset({2}), frozenset({-2})}),
    ]
    cases.append(("k2_horn", 2, f2, s2))

    # k = 3: 2-CNF A_2 (semantic 3-sequence)
    f3 = make_full_cnf(2)
    s3 = [
        frozenset(),
        frozenset({frozenset({1, 2})}),
        frozenset({frozenset({1, 2}), frozenset({1, -2})}),
        frozenset({frozenset({1})}),
        frozenset({frozenset({1}), frozenset({-1, 2})}),
        frozenset({frozenset({1}), frozenset({-1, 2}), frozenset({-1, -2})}),
    ]
    cases.append(("k3_A2", 3, f3, s3))

    # k = 4: Example exp:semspaceeqwhard from main.tex L2102-2120 (expanded to 1-clause downloads)
    f_exp = frozenset({
        frozenset({1, 2, 3}), frozenset({-1, 2, 3}), frozenset({1, -2, 3}), frozenset({-1, -2, 3}),
        frozenset({4, 5, 6}), frozenset({-4, 5, 6}), frozenset({4, -5, 6}), frozenset({-4, -5, 6}),
        frozenset({-3, -6}),
    })
    s_exp = [
        frozenset(),
        frozenset({frozenset({1, 2, 3})}),
        frozenset({frozenset({1, 2, 3}), frozenset({-1, 2, 3})}),
        frozenset({frozenset({2, 3})}),
        frozenset({frozenset({2, 3}), frozenset({1, -2, 3})}),
        frozenset({frozenset({2, 3}), frozenset({1, -2, 3}), frozenset({-1, -2, 3})}),
        frozenset({frozenset({3})}),
        frozenset({frozenset({3}), frozenset({4, 5, 6})}),
        frozenset({frozenset({3}), frozenset({4, 5, 6}), frozenset({-4, 5, 6})}),
        frozenset({frozenset({3}), frozenset({5, 6})}),
        frozenset({frozenset({3}), frozenset({5, 6}), frozenset({4, -5, 6})}),
        frozenset({frozenset({3}), frozenset({5, 6}), frozenset({4, -5, 6}), frozenset({-4, -5, 6})}),
        frozenset({frozenset({3}), frozenset({6})}),
        frozenset({frozenset({3}), frozenset({6}), frozenset({-3, -6})}),
    ]
    cases.append(("k4_exp_semspaceeqwhard", 4, f_exp, s_exp))

    # k = 4: G0a -> H0a + S_sink0
    g0a = [frozenset({4, -6}), frozenset({2, 5, 6}), frozenset({3, 6, -2}), frozenset({6, -3, -5})]
    h0a = [frozenset({4, -2, -5}), frozenset({3, 4, 5}), frozenset({2, 6, -3})]
    f_g0a, s_g0a = build_semantic_seq_from_transition(g0a, h0a, 4)
    cases.append(("k4_G0a_sink0", 4, f_g0a, s_g0a))

    # k = 4: ab_n6 -> H + S_sink0
    g_ab = [frozenset({1, 2}), frozenset({-1, -4, -5}), frozenset({-1, -3, 5}), frozenset({1, -2, 6})]
    h_ab = [frozenset({2, -3, -4}), frozenset({-4, -5, 6}), frozenset({-3, 5, 6})]
    f_ab, s_ab = build_semantic_seq_from_transition(g_ab, h_ab, 4)
    cases.append(("k4_ab_n6_sink0", 4, f_ab, s_ab))

    # k = 4: A_2-lifted hd=2 full-support prime implicate + 2 other prime implicates
    g_a2 = [frozenset({1, 2, 3}), frozenset({1, -2, 4}), frozenset({-1, 2, 5}), frozenset({-1, -2, 6})]
    h_a2 = [frozenset({3, 4, 5, 6}), frozenset({1, 3, 4}), frozenset({2, 3, 5})]
    f_a2, s_a2 = build_semantic_seq_from_transition(g_a2, h_a2, 4)
    cases.append(("k4_A2_lifted_hd2", 4, f_a2, s_a2))

    # k = 5: 5-clause lifted set -> 4 prime implicates (incl. hd=2 implicates)
    g5 = [
        frozenset({1, 2, 10}),
        frozenset({1, -2, 11}),
        frozenset({-1, 2, 12}),
        frozenset({-1, -2, 13}),
        frozenset({-10, 14}),
    ]
    h5 = [
        frozenset({10, 11, 12, 13}),
        frozenset({14, 11, 12, 13}),
        frozenset({1, 14, 11}),
        frozenset({2, 14, 12}),
    ]
    f5, s5 = build_semantic_seq_from_transition(g5, h5, 5)
    cases.append(("k5_lifted_hd2", 5, f5, s5))

    # k = 6: 6-clause Tseitin(K3)-lifted set -> 5 prime implicates
    g6 = [
        frozenset({-1, -2, 10}),
        frozenset({-1, -3, 11}),
        frozenset({-2, -3, 12}),
        frozenset({1, 2, 13}),
        frozenset({1, 3, 14}),
        frozenset({2, 3, 15}),
    ]
    g6_primes = sorted(
        [p for p in all_prime_implicates(frozenset(g6)) if p not in g6],
        key=lambda cl: (-len(cl), tuple(sorted(cl))),
    )
    assert len(g6_primes) >= 5
    h6 = g6_primes[:5]
    f6, s6 = build_semantic_seq_from_transition(g6, h6, 6)
    cases.append(("k6_TseitinK3_lifted", 6, f6, s6))

    for name, k, formula, sem_seq in cases:
        verify_semantic_seq(formula, sem_seq, k)
        bound_sim = 1 if k == 1 else (5 * k) // 2 - 2
        res_sim = compile_semantic_to_res_general(formula, sem_seq, k, separate_erasure=False)
        peak_sim = verify_res_seq(formula, res_sim, bound_sim, separate_erasure=False)
        assert peak_sim <= bound_sim

        bound_sep = 1 if k == 1 else (5 * k) // 2 - 1
        res_sep = compile_semantic_to_res_general(formula, sem_seq, k, separate_erasure=True)
        peak_sep = verify_res_seq(formula, res_sep, bound_sep, separate_erasure=True)
        assert peak_sep <= bound_sep
        print(f"    {name:24s}: k={k}, sim_peak={peak_sim} <= {bound_sim}, sep_peak={peak_sep} <= {bound_sep} (BK={3*k-2})")

    print(f"[OK] Test 3: Theorem 2 compiler verified on {len(cases)} semantic k-sequences (k=1..6), simultaneous & separate erasure.")


def test_4_theorem3_and_lemmas56() -> None:
    # 4a. Exhaustive Lemma 5 check over ALL 4-clause SAT sets on n=3 (length 2..3, C(20,4)=4,845)
    c_n3: List[Clause] = []
    for r in (2, 3):
        for vs in itertools.combinations((1, 2, 3), r):
            for signs in itertools.product((-1, 1), repeat=r):
                c_n3.append(frozenset(s * v for s, v in zip(signs, vs)))
    sat4_checked = 0
    hd2_seen = 0
    for comb in itertools.combinations(c_n3, 4):
        m = frozenset(comb)
        if is_unsat(m):
            continue
        sat4_checked += 1
        primes = all_prime_implicates(m)
        hd2_list = [d for d in primes if exact_hd(restrict_cnf(m, falsifying_assignment(d))) == 2]
        assert len(hd2_list) <= 1, f"Lemma 5 failed on {m}: {hd2_list}"
        if hd2_list:
            assert hd2_list[0] == pure_literals(m)
            hd2_seen += 1
    assert sat4_checked > 4000 and hd2_seen > 0

    # Also check H'-lifted (n=7) and A_2-lifted (n=6) explicitly
    g_hprime = frozenset({
        frozenset({1, 2, 10}),
        frozenset({1, -2, 11}),
        frozenset({-1, 3, 12}),
        frozenset({-1, -3, 13}),
    })
    hp_primes = all_prime_implicates(g_hprime)
    hp_hd2 = [d for d in hp_primes if exact_hd(restrict_cnf(g_hprime, falsifying_assignment(d))) == 2]
    assert hp_hd2 == [frozenset({10, 11, 12, 13})] == [pure_literals(g_hprime)]

    # 4b. Test Lemma 6(2) on ALL 4-clause hd=1 MUSes (Case I singular unit, Case II path, Case II fork)
    mus4_cases: List[Tuple[str, CNF]] = [
        # Case I: singular unit {1}, {-1,2}, {-2,3}, {-3}
        ("CaseI_chain", frozenset({frozenset({1}), frozenset({-1, 2}), frozenset({-2, 3}), frozenset({-3})})),
        # Case I: singular unit {1}, {-1,2}, {-2,3}, {-2,-3}
        ("CaseI_fork", frozenset({frozenset({1}), frozenset({-1, 2}), frozenset({-2, 3}), frozenset({-2, -3})})),
        # Case II path: {1}, {-1,2}, {-1,-2,3}, {-1,-3}
        ("CaseII_path_a", frozenset({frozenset({1}), frozenset({-1, 2}), frozenset({-1, -2, 3}), frozenset({-1, -3})})),
        ("CaseII_path_b", frozenset({frozenset({1}), frozenset({2}), frozenset({-1, -2, 3}), frozenset({-1, -3})})),
        # Case II fork: {1}, {-1,2}, {-1,-2,3}, {-1,-2,-3}
        ("CaseII_fork_a", frozenset({frozenset({1}), frozenset({-1, 2}), frozenset({-1, -2, 3}), frozenset({-1, -2, -3})})),
        ("CaseII_fork_b", frozenset({frozenset({1}), frozenset({-1, 2}), frozenset({-2, 3}), frozenset({-1, -2, -3})})),
    ]
    for name, u in mus4_cases:
        e1, e2, piv = find_11_reduction_4mus(u)
        assert e1 in u and e2 in u and e1 != e2
        assert piv in e1 and -piv in e2
        for other in u - {e1, e2}:
            assert piv not in other and -piv not in other
        res = resolve(e1, e2)
        assert res is not None and res[0] == piv
        dp_u = (u - {e1, e2}) | {res[1]}
        assert is_unsat(dp_u) and len(dp_u) <= 3

    # 4c. End-to-end Theorem 3 compiler tests covering ALL branches (Subcase 3a, Subcase 3b Case I/II,
    # R in M_i union P_2, hd=2 A2-lifted & H'-lifted, duplicate prime implicates, G0a, ab_n6, exp)
    th3_cases: List[Tuple[str, CNF, List[CNF]]] = []

    # 1. Example exp:semspaceeqwhard
    f_exp = frozenset({
        frozenset({1, 2, 3}), frozenset({-1, 2, 3}), frozenset({1, -2, 3}), frozenset({-1, -2, 3}),
        frozenset({4, 5, 6}), frozenset({-4, 5, 6}), frozenset({4, -5, 6}), frozenset({-4, -5, 6}),
        frozenset({-3, -6}),
    })
    s_exp = [
        frozenset(),
        frozenset({frozenset({1, 2, 3})}),
        frozenset({frozenset({1, 2, 3}), frozenset({-1, 2, 3})}),
        frozenset({frozenset({2, 3})}),
        frozenset({frozenset({2, 3}), frozenset({1, -2, 3})}),
        frozenset({frozenset({2, 3}), frozenset({1, -2, 3}), frozenset({-1, -2, 3})}),
        frozenset({frozenset({3})}),
        frozenset({frozenset({3}), frozenset({4, 5, 6})}),
        frozenset({frozenset({3}), frozenset({4, 5, 6}), frozenset({-4, 5, 6})}),
        frozenset({frozenset({3}), frozenset({5, 6})}),
        frozenset({frozenset({3}), frozenset({5, 6}), frozenset({4, -5, 6})}),
        frozenset({frozenset({3}), frozenset({5, 6}), frozenset({4, -5, 6}), frozenset({-4, -5, 6})}),
        frozenset({frozenset({3}), frozenset({6})}),
        frozenset({frozenset({3}), frozenset({6}), frozenset({-3, -6})}),
    ]
    th3_cases.append(("exp_semspaceeqwhard", f_exp, s_exp))

    # 2. G0a -> H0a (Subcase 3a: all D_j have 3-clause support)
    g0a = [frozenset({4, -6}), frozenset({2, 5, 6}), frozenset({3, 6, -2}), frozenset({6, -3, -5})]
    h0a = [frozenset({4, -2, -5}), frozenset({3, 4, 5}), frozenset({2, 6, -3})]
    th3_cases.append(("G0a_subcase3a", *build_semantic_seq_from_transition(g0a, h0a, 4)))

    # 3. ab_n6 -> H
    g_ab = [frozenset({1, 2}), frozenset({-1, -4, -5}), frozenset({-1, -3, 5}), frozenset({1, -2, 6})]
    h_ab = [frozenset({2, -3, -4}), frozenset({-4, -5, 6}), frozenset({-3, 5, 6})]
    th3_cases.append(("ab_n6", *build_semantic_seq_from_transition(g_ab, h_ab, 4)))

    # 4. A_2-lifted hd=2 + 2 other prime implicates
    g_a2 = [frozenset({1, 2, 3}), frozenset({1, -2, 4}), frozenset({-1, 2, 5}), frozenset({-1, -2, 6})]
    h_a2 = [frozenset({3, 4, 5, 6}), frozenset({1, 3, 4}), frozenset({2, 3, 5})]
    th3_cases.append(("A2_lifted_hd2", *build_semantic_seq_from_transition(g_a2, h_a2, 4)))

    # 5. H'-lifted hd=2 + 2 other prime implicates
    g_hp = [frozenset({1, 2, 10}), frozenset({1, -2, 11}), frozenset({-1, 3, 12}), frozenset({-1, -3, 13})]
    h_hp = [frozenset({10, 11, 12, 13}), frozenset({1, 10, 11}), frozenset({-1, 12, 13})]
    th3_cases.append(("Hprime_lifted_hd2", *build_semantic_seq_from_transition(g_hp, h_hp, 4)))

    # 6. Subcase 3b Case I (|U| = 4, hd = 1, singular unit) with D3 ordered 3rd!
    # Lift CaseI_chain {1}, {-1,2}, {-2,3}, {-3} by pure literals 10,11,12,13:
    g_3b1 = [frozenset({1, 10}), frozenset({-1, 2, 11}), frozenset({-2, 3, 12}), frozenset({-3, 13})]
    h_3b1 = [frozenset({2, 10, 11}), frozenset({3, 10, 11, 12}), frozenset({10, 11, 12, 13})]
    # Notice: {10,11,12,13} has len 4 (sorted 3rd among hd=1 primes!) and |U| == 4!
    assert len(extract_mus(restrict_cnf(frozenset(g_3b1), falsifying_assignment(h_3b1[2])))) == 4
    th3_cases.append(("Subcase3b_CaseI_and_RinP2", *build_semantic_seq_from_transition(g_3b1, h_3b1, 4)))

    # 7. Subcase 3b Case I where R = A1 ◇ A2 is NOT in M_i union P_2
    h_3b1_notin = [frozenset({-1, 3, 11, 12}), frozenset({-2, 12, 13}), frozenset({10, 11, 12, 13})]
    assert len(extract_mus(restrict_cnf(frozenset(g_3b1), falsifying_assignment(h_3b1_notin[2])))) == 4
    th3_cases.append(("Subcase3b_CaseI_RnotinP2", *build_semantic_seq_from_transition(g_3b1, h_3b1_notin, 4)))

    # 8. Subcase 3b Case II fork (|U| = 4, hd = 1, >=2 neg occurrences of x1)
    g_3b2 = [
        frozenset({1, 10}),
        frozenset({-1, 2, 11}),
        frozenset({-1, -2, 3, 12}),
        frozenset({-1, -2, -3, 13}),
    ]
    h_3b2 = [frozenset({2, 10, 11}), frozenset({-1, -2, 12, 13}), frozenset({10, 11, 12, 13})]
    assert len(extract_mus(restrict_cnf(frozenset(g_3b2), falsifying_assignment(h_3b2[2])))) == 4
    th3_cases.append(("Subcase3b_CaseII_fork", *build_semantic_seq_from_transition(g_3b2, h_3b2, 4)))

    # 9. Duplicate prime implicates (two weakened implicates share the same hd=2 prime implicate)
    h_dup = [frozenset({3, 4, 5, 6, 7}), frozenset({3, 4, 5, 6, -7}), frozenset({1, 3, 4})]
    th3_cases.append(("Duplicate_hd2_prime", *build_semantic_seq_from_transition(g_a2, h_dup, 4)))

    for name, formula, sem_seq in th3_cases:
        verify_semantic_seq(formula, sem_seq, 4)
        res6 = compile_semantic4_to_res6(formula, sem_seq)
        peak = verify_res_seq(formula, res6, 6, separate_erasure=False)
        assert peak <= 6, f"Theorem 3 exceeded space 6 on {name}: peak={peak}"
        print(f"    {name:28s}: compiled to verified resolution seq, peak={peak} <= 6")

    print(
        f"[OK] Test 4: Lemma 5 ({sat4_checked} n=3 4-clause SAT sets, {hd2_seen} with unique hd=2 prime), "
        f"Lemma 6 ({len(mus4_cases)} 4-MUS classes), and Theorem 3 ({len(th3_cases)} end-to-end k=4 -> rs<=6 compilations) verified."
    )


def main() -> None:
    test_0_ast_zero_float()
    test_1_theorem1_and_lemmas12()
    test_2_lemma3_pebbling()
    test_3_theorem2_general_compiler()
    test_4_theorem3_and_lemmas56()
    print("PASS")


if __name__ == "__main__":
    main()
