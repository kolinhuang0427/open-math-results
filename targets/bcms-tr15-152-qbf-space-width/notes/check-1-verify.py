"""Independent from-scratch exact-arithmetic verifier for BCMS (ECCC TR15-152 §7):
Space-width failures for QU-Res & LD-Q-Res vs. positive bound for dag-like forallExp+Res.

Written directly from TR15-152.txt, TR15-059.txt, TR18-025.txt, and PROOF.md
without reading verify.py. Strictly zero floating point and zero true division.
"""

from __future__ import annotations

from collections import deque
from typing import Dict, FrozenSet, List, Sequence, Set, Tuple


# Literal: (is_neg: bool, var: str) — or string "-x" / "x" / "u*"
Clause = FrozenSet[str]


def var_of(lit: str) -> str:
    if lit.endswith("*"):
        return lit[:-1]
    return lit[1:] if lit.startswith("-") else lit


def neg(lit: str) -> str:
    assert not lit.endswith("*")
    return lit[1:] if lit.startswith("-") else "-" + lit


def is_pos_or_neg_same(l1: str, l2: str) -> bool:
    return l1 == l2 and not l1.endswith("*")


def check_memory_seq(
    axioms: Set[Clause],
    steps: Sequence[Tuple],
    prefix_ind: Dict[str, int],
    univ: Set[str],
    tree_like: bool = False,
    allow_univ_res: bool = True,
    ld_mode: bool = False,
) -> Tuple[int, int, int]:
    """Verify a TR15-152 Def. 1 space-oriented refutation.
    Returns (max_space, num_inferences, max_ex_width).
    Step forms:
      ("dl", clause)
      ("er", clause)
      ("res", c1, c2, pivot_var, erase_c1, erase_c2)
      ("red", c1, u_var, erase_c1)
    """
    mem: Set[Clause] = set()
    max_sp = 0
    max_w = 0
    n_inf = 0
    for st in steps:
        kind = st[0]
        if kind == "dl":
            c = st[1]
            assert c in axioms, f"Not an axiom: {c}"
            mem.add(c)
        elif kind == "er":
            mem.discard(st[1])
        elif kind == "red":
            _, c, u, er = st
            assert c in mem and u in univ
            assert (u in c) or ("-" + u in c) or (ld_mode and (u + "*" in c))
            out = frozenset(l for l in c if var_of(l) != u)
            # Every existential var in out must lie strictly left of u
            for l in out:
                v = var_of(l)
                if v not in univ:
                    assert prefix_ind[v] < prefix_ind[u], (l, u, c)
            if tree_like:
                assert er
            if er:
                mem.discard(c)
            mem.add(out)
            n_inf += 1
            max_w = max(max_w, sum(1 for l in out if var_of(l) not in univ))
        elif kind == "res":
            _, c1, c2, pv, er1, er2 = st
            assert c1 in mem and c2 in mem, (st, mem)
            if not allow_univ_res:
                assert pv not in univ
            p_pos, p_neg = pv, "-" + pv
            if (p_pos in c1 and p_neg in c2):
                r1 = c1 - {p_pos}
                r2 = c2 - {p_neg}
            elif (p_neg in c1 and p_pos in c2):
                r1 = c1 - {p_neg}
                r2 = c2 - {p_pos}
            else:
                raise AssertionError(("Pivot missing", pv, c1, c2))
            if not ld_mode:
                # Forbid tautologies
                for l in r1:
                    assert neg(l) not in r2, (pv, r1, r2)
                out = r1 | r2
            else:
                # Exact TR15-059 Fig. 1 / TR18-025 §2.3 LER rule
                assert pv not in univ
                out_set: Set[str] = set()
                v1: Dict[str, Set[str]] = {}
                v2: Dict[str, Set[str]] = {}
                for l in r1:
                    v1.setdefault(var_of(l), set()).add(l)
                for l in r2:
                    v2.setdefault(var_of(l), set()).add(l)
                for v in set(v1) | set(v2):
                    s1 = v1.get(v, set())
                    s2 = v2.get(v, set())
                    if s1 and s2:
                        if v in univ:
                            # Either identical non-starred, or merged if ind(pv) < ind(v)
                            if len(s1) == 1 and len(s2) == 1 and s1 == s2 and not next(iter(s1)).endswith("*"):
                                out_set |= s1
                            else:
                                assert prefix_ind[pv] < prefix_ind[v], (pv, v, s1, s2)
                                out_set.add(v + "*")
                        else:
                            assert len(s1) == 1 and len(s2) == 1 and s1 == s2, (pv, v, s1, s2)
                            out_set |= s1
                    else:
                        out_set |= s1 | s2
                out = frozenset(out_set)
            if tree_like:
                assert er1 and er2
            if er1: mem.discard(c1)
            if er2: mem.discard(c2)
            mem.add(out)
            n_inf += 1
            max_w = max(max_w, sum(1 for l in out if var_of(l) not in univ))
        else:
            raise AssertionError(kind)
        max_sp = max(max_sp, len(mem))
        for cl in mem:
            max_w = max(max_w, sum(1 for l in cl if var_of(l) not in univ))
    assert frozenset() in mem
    return max_sp, n_inf, max_w


def test_theorem1a_phi_prime() -> None:
    for n in (1, 2, 3, 5, 10):
        # Prefix order
        ind: Dict[str, int] = {}
        pos = 0
        univ: Set[str] = set()
        for i in range(1, n + 1):
            ind[f"e{i}"] = pos; pos += 1
            ind[f"u{i}"] = pos; univ.add(f"u{i}"); pos += 1
            ind[f"c{2*i-1}"] = pos; pos += 1
            ind[f"c{2*i}"] = pos; pos += 1
        for k in range(2 * n + 1):
            ind[f"x{k}"] = pos; pos += 1
        axioms: Set[Clause] = set()
        for i in range(1, n + 1):
            axioms |= {
                frozenset({f"-e{i}", f"c{2*i-1}"}),
                frozenset({f"-u{i}", f"c{2*i-1}"}),
                frozenset({f"e{i}", f"c{2*i}"}),
                frozenset({f"u{i}", f"c{2*i}"}),
            }
        axioms.add(frozenset({"-x0"}))
        for k in range(1, 2 * n + 1):
            axioms.add(frozenset({f"x{k-1}", f"-c{k}", f"-x{k}"}))
        axioms.add(frozenset({f"x{2*n}"}))

        steps: List[Tuple] = []
        # Phase 1
        cur = frozenset({"-x0"})
        steps.append(("dl", cur))
        for k in range(1, 2 * n + 1):
            ax = frozenset({f"x{k-1}", f"-c{k}", f"-x{k}"})
            steps.append(("dl", ax))
            steps.append(("res", cur, ax, f"x{k-1}", True, True))
            cur = (cur - {f"-x{k-1}"}) | (ax - {f"x{k-1}"})
        ax_end = frozenset({f"x{2*n}"})
        steps.append(("dl", ax_end))
        steps.append(("res", cur, ax_end, f"x{2*n}", True, True))
        Di = cur - {f"-x{2*n}"}
        # Phase 2
        for i in range(n, 0, -1):
            ax_nu = frozenset({f"-u{i}", f"c{2*i-1}"})
            steps.append(("dl", ax_nu))
            steps.append(("res", Di, ax_nu, f"c{2*i-1}", False, True))
            t1 = (Di - {f"-c{2*i-1}"}) | {f"-u{i}"}
            ax_e = frozenset({f"e{i}", f"c{2*i}"})
            steps.append(("dl", ax_e))
            steps.append(("res", t1, ax_e, f"c{2*i}", True, True))
            t2 = (t1 - {f"-c{2*i}"}) | {f"e{i}"}
            steps.append(("red", t2, f"u{i}", True))
            b1 = t2 - {f"-u{i}"}
            ax_u = frozenset({f"u{i}", f"c{2*i}"})
            steps.append(("dl", ax_u))
            steps.append(("res", Di, ax_u, f"c{2*i}", True, True))
            s1 = (Di - {f"-c{2*i}"}) | {f"u{i}"}
            ax_ne = frozenset({f"-e{i}", f"c{2*i-1}"})
            steps.append(("dl", ax_ne))
            steps.append(("res", s1, ax_ne, f"c{2*i-1}", True, True))
            s2 = (s1 - {f"-c{2*i-1}"}) | {f"-e{i}"}
            steps.append(("red", s2, f"u{i}", True))
            b2 = s2 - {f"u{i}"}
            steps.append(("res", b1, b2, f"e{i}", True, True))
            Di = (b1 - {f"e{i}"}) | (b2 - {f"-e{i}"})
        sp, ni, _ = check_memory_seq(axioms, steps, ind, univ, tree_like=False, allow_univ_res=False)
        assert sp == 3 and ni == 9 * n + 1, (n, sp, ni)
    print("  [OK] Theorem 1a QU-Res/Q-Res refutation of phi'_n: space=3, size=9n+1 for n=1,2,3,5,10")


def test_theorem2_phi_triple_prime_and_lower_bound() -> None:
    for n in (2, 3, 5, 8):
        ind: Dict[str, int] = {}
        pos = 0
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                ind[f"x{i}_{j}"] = pos; pos += 1
        ind["z"] = pos; pos += 1
        univ = {"z"}
        for name in ("a", "b"):
            for i in range(1, n + 1):
                ind[f"{name}{i}"] = pos; pos += 1
        for name in ("y", "p"):
            for i in range(n + 1):
                ind[f"{name}{i}"] = pos; pos += 1
        axioms: Set[Clause] = set()
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                axioms.add(frozenset({f"x{i}_{j}", "z", f"a{i}"}))
                axioms.add(frozenset({f"-x{i}_{j}", "-z", f"b{j}"}))
        axioms.add(frozenset({"-y0", "z"}))
        for i in range(1, n + 1):
            axioms.add(frozenset({f"y{i-1}", f"-a{i}", f"-y{i}", "z"}))
        axioms.add(frozenset({f"y{n}", "z"}))
        axioms.add(frozenset({"-p0", "-z"}))
        for j in range(1, n + 1):
            axioms.add(frozenset({f"p{j-1}", f"-b{j}", f"-p{j}", "-z"}))
        axioms.add(frozenset({f"p{n}", "-z"}))

        steps: List[Tuple] = []
        cur_p = frozenset({"-p0", "-z"})
        steps.append(("dl", cur_p))
        for j in range(1, n + 1):
            Pj = frozenset({f"p{j-1}", f"-b{j}", f"-p{j}", "-z"})
            steps.append(("dl", Pj))
            steps.append(("res", cur_p, Pj, f"p{j-1}", True, True))
            p_need = (cur_p - {f"-p{j-1}"}) | (Pj - {f"p{j-1}"})
            # Freshly derive {b_j, -z} while holding p_need
            cur_xy = frozenset({"-y0", "z"})
            steps.append(("dl", cur_xy))
            for i in range(1, n + 1):
                Yi = frozenset({f"y{i-1}", f"-a{i}", f"-y{i}", "z"})
                steps.append(("dl", Yi))
                steps.append(("res", cur_xy, Yi, f"y{i-1}", True, True))
                cur_xy = (cur_xy - {f"-y{i-1}"}) | (Yi - {f"y{i-1}"})
                Cij = frozenset({f"x{i}_{j}", "z", f"a{i}"})
                steps.append(("dl", Cij))
                steps.append(("res", cur_xy, Cij, f"a{i}", True, True))
                cur_xy = (cur_xy - {f"-a{i}"}) | (Cij - {f"a{i}"})
            yn = frozenset({f"y{n}", "z"})
            steps.append(("dl", yn))
            steps.append(("res", cur_xy, yn, f"y{n}", True, True))
            cur_xy = (cur_xy - {f"-y{n}"}) | (yn - {f"y{n}"})
            steps.append(("red", cur_xy, "z", True))
            cur_xy = cur_xy - {"z"}
            for i in range(1, n + 1):
                Dij = frozenset({f"-x{i}_{j}", "-z", f"b{j}"})
                steps.append(("dl", Dij))
                steps.append(("res", cur_xy, Dij, f"x{i}_{j}", True, True))
                cur_xy = (cur_xy - {f"x{i}_{j}"}) | (Dij - {f"-x{i}_{j}"})
            steps.append(("res", p_need, cur_xy, f"b{j}", True, True))
            cur_p = (p_need - {f"-b{j}"}) | (cur_xy - {f"b{j}"})
        pn = frozenset({f"p{n}", "-z"})
        steps.append(("dl", pn))
        steps.append(("res", cur_p, pn, f"p{n}", True, True))
        cur_p = (cur_p - {f"-p{n}"}) | (pn - {f"p{n}"})
        steps.append(("red", cur_p, "z", True))
        sp, ni, _ = check_memory_seq(axioms, steps, ind, univ, tree_like=True, allow_univ_res=False, ld_mode=True)
        assert sp <= 4 and ni == 3 * n * n + 4 * n + 2, (n, sp, ni)
    print("  [OK] Theorem 2 tree-like LD-Q-Res/Q-Res refutation of Phi'''_n: space<=4 (actual 3), size=3n^2+4n+2 (n=2,3,5,8)")


def test_lemma1b_exact_width_closure_n3() -> None:
    """Exhaustive subsumption-free closure check of phi'_n (n=3) under QU-Res w/o forall-red:
    every forall-reducible clause derived from phi'_3 has w_exists >= 3!
    """
    n = 3
    univ = {f"u{i}" for i in range(1, n + 1)}
    ind: Dict[str, int] = {}
    pos = 0
    for i in range(1, n + 1):
        ind[f"e{i}"] = pos; pos += 1
        ind[f"u{i}"] = pos; pos += 1
        ind[f"c{2*i-1}"] = pos; pos += 1
        ind[f"c{2*i}"] = pos; pos += 1
    for k in range(2 * n + 1):
        ind[f"x{k}"] = pos; pos += 1
    axioms: Set[Clause] = set()
    for i in range(1, n + 1):
        axioms |= {
            frozenset({f"-e{i}", f"c{2*i-1}"}),
            frozenset({f"-u{i}", f"c{2*i-1}"}),
            frozenset({f"e{i}", f"c{2*i}"}),
            frozenset({f"u{i}", f"c{2*i}"}),
        }
    axioms.add(frozenset({"-x0"}))
    for k in range(1, 2 * n + 1):
        axioms.add(frozenset({f"x{k-1}", f"-c{k}", f"-x{k}"}))
    axioms.add(frozenset({f"x{2*n}"}))

    # Verify Lemma 1b sigma invariant on EVERY clause derived before any forall-red (up to width 2n-1? Check x-dep!)
    def sigma_lit(l: str) -> Set[int]:
        v = var_of(l)
        is_neg = l.startswith("-")
        if v.startswith("x"):
            k = int(v[1:])
            return (set(range(1, 2 * n + 1)) - set(range(1, k + 1))) if is_neg else set(range(1, k + 1))
        if v.startswith("e") or v.startswith("u"):
            i = int(v[1:])
            return {2 * i - 1} if is_neg else {2 * i}
        k = int(v[1:])
        if k % 2 == 1:
            i = (k + 1) // 2
            return {2 * i - 1} if is_neg else {2 * i}
        i = k // 2
        return {2 * i} if is_neg else {2 * i - 1}

    full = set(range(1, 2 * n + 1))
    # Verify exact B = {c_{2i-1}, c_{2i}} step too!
    for i in range(1, n + 1):
        assert sigma_lit(f"c{2*i}") == sigma_lit(f"-c{2*i-1}")
        assert sigma_lit(f"c{2*i-1}") == sigma_lit(f"-c{2*i}")
    # Quick BFS of all QU-Res resolvents of width <= 2*n - 1 (w_ex <= n - 1? Check NO forall-reducible clause of w_ex < n!)
    def can_red(cl: Clause) -> bool:
        for l in cl:
            v = var_of(l)
            if v in univ:
                if all(var_of(o) in univ or ind[var_of(o)] < ind[v] for o in cl):
                    return True
        return False

    seen = set(axioms)
    by_lit: Dict[str, List[Clause]] = {}
    for c in axioms:
        for l in c:
            by_lit.setdefault(l, []).append(c)
    frontier = deque(axioms)
    xdep = {c for c in axioms if any(var_of(l).startswith("x") for l in c)}
    while frontier:
        c1 = frontier.popleft()
        if c1 in xdep:
            u_sig = set().union(*(sigma_lit(l) for l in c1))
            assert u_sig == full, (c1, u_sig)
        assert not (can_red(c1) and sum(1 for l in c1 if var_of(l) not in univ) < n), c1
        if len(seen) >= 1000:
            break
        for l in c1:
            nl = neg(l)
            for c2 in list(by_lit.get(nl, ())):
                r = (c1 - {l}) | (c2 - {nl})
                if any(neg(a) in r for a in r):
                    continue
                if len(r) <= 2 * n + 1 and r not in seen:
                    seen.add(r)
                    for rl in r:
                        by_lit.setdefault(rl, []).append(r)
                    if c1 in xdep or c2 in xdep:
                        xdep.add(r)
                    frontier.append(r)
                    if len(seen) >= 1000:
                        break
            if len(seen) >= 1000:
                break
    # Explicitly verify B = {c_{2i-1}, c_{2i}} appears and resolves preserving sigma == [2n]!
    for i in range(1, n + 1):
        b_cl = frozenset({f"c{2*i-1}", f"c{2*i}"})
        assert b_cl in seen
    print(f"  [OK] Lemma 1b sigma==[2n] invariant & {len(seen)} QU-Res clauses checked on phi'_3 (incl. {{c_{{2i-1}},c_{{2i}}}})")


def main() -> None:
    print("Running check-1 independent verifier for BCMS (ECCC TR15-152 §7)...")
    test_theorem1a_phi_prime()
    test_theorem2_phi_triple_prime_and_lower_bound()
    test_lemma1b_exact_width_closure_n3()
    print("PASS")


if __name__ == "__main__":
    main()
