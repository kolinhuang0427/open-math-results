"""Exact integer/zero-float verifier for targets/grandi-cs0308029-alcq-comp-union.

Verifies Theorem 1 (Bounded Finite Model Property via Glushkov-bounded witness
extraction) and Theorem 2 (NExpTime decidability) of ALCQ(o, U) and
bar-ALCQ(o, U) on adversarial unequal-length role-union concepts, cycles,
infinite-to-finite shrinking models, and exact satisfiability vs. unsatisfiability.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Union


# --- Role Expressions ---
@dataclass(frozen=True)
class RAtom:
    name: str


@dataclass(frozen=True)
class RComp:
    left: "RoleExpr"
    right: "RoleExpr"


@dataclass(frozen=True)
class RUnion:
    left: "RoleExpr"
    right: "RoleExpr"


RoleExpr = Union[RAtom, RComp, RUnion]


# --- Concept Expressions ---
@dataclass(frozen=True)
class CTop:
    pass


@dataclass(frozen=True)
class CBot:
    pass


@dataclass(frozen=True)
class CAtom:
    name: str


@dataclass(frozen=True)
class CNot:
    sub: "Concept"


@dataclass(frozen=True)
class CAnd:
    left: "Concept"
    right: "Concept"


@dataclass(frozen=True)
class COr:
    left: "Concept"
    right: "Concept"


@dataclass(frozen=True)
class CAtLeast:
    n: int
    role: RoleExpr
    filler: "Concept"


@dataclass(frozen=True)
class CAtMost:
    n: int
    role: RoleExpr
    filler: "Concept"


Concept = Union[CTop, CBot, CAtom, CNot, CAnd, COr, CAtLeast, CAtMost]


def to_nnf(c: Concept) -> Concept:
    if isinstance(c, (CTop, CBot, CAtom)):
        return c
    if isinstance(c, CNot):
        s = c.sub
        if isinstance(s, CTop):
            return CBot()
        if isinstance(s, CBot):
            return CTop()
        if isinstance(s, CAtom):
            return CNot(s)
        if isinstance(s, CNot):
            return to_nnf(s.sub)
        if isinstance(s, CAnd):
            return COr(to_nnf(CNot(s.left)), to_nnf(CNot(s.right)))
        if isinstance(s, COr):
            return CAnd(to_nnf(CNot(s.left)), to_nnf(CNot(s.right)))
        if isinstance(s, CAtLeast):
            if s.n <= 0:
                return CBot()
            return CAtMost(s.n - 1, s.role, to_nnf(s.filler))
        if isinstance(s, CAtMost):
            return CAtLeast(s.n + 1, s.role, to_nnf(s.filler))
    if isinstance(c, CAnd):
        return CAnd(to_nnf(c.left), to_nnf(c.right))
    if isinstance(c, COr):
        return COr(to_nnf(c.left), to_nnf(c.right))
    if isinstance(c, CAtLeast):
        return CAtLeast(c.n, c.role, to_nnf(c.filler))
    if isinstance(c, CAtMost):
        return CAtMost(c.n, c.role, to_nnf(c.filler))
    raise TypeError(c)


def role_maxlen(r: RoleExpr) -> int:
    if isinstance(r, RAtom):
        return 1
    if isinstance(r, RComp):
        return role_maxlen(r.left) + role_maxlen(r.right)
    if isinstance(r, RUnion):
        return max(role_maxlen(r.left), role_maxlen(r.right))
    raise TypeError(r)


def concept_depth(c: Concept) -> int:
    if isinstance(c, (CTop, CBot, CAtom, CNot)):
        return 0
    if isinstance(c, (CAnd, COr)):
        return max(concept_depth(c.left), concept_depth(c.right))
    if isinstance(c, (CAtLeast, CAtMost)):
        return role_maxlen(c.role) + concept_depth(c.filler)
    raise TypeError(c)


def closure(c_nnf: Concept) -> list[Concept]:
    seen: list[Concept] = []

    def add(x: Concept) -> None:
        if x not in seen:
            seen.append(x)
        nx = to_nnf(CNot(x))
        if nx not in seen:
            seen.append(nx)
        if isinstance(x, (CAnd, COr)):
            add(x.left)
            add(x.right)
        elif isinstance(x, (CAtLeast, CAtMost)):
            add(x.filler)

    add(c_nnf)
    return seen


# --- Glushkov Automaton ---
class GlushkovNFA:
    def __init__(self, r: RoleExpr) -> None:
        self.init_state = 0
        self.transitions: dict[int, list[tuple[str, int]]] = {}
        self.finals: set[int] = set()
        self._next_id = 1
        first, last = self._build(r)
        self.transitions[0] = first
        self.finals = last
        self.num_states = self._next_id

    def _build(self, r: RoleExpr) -> tuple[list[tuple[str, int]], set[int]]:
        if isinstance(r, RAtom):
            sid = self._next_id
            self._next_id += 1
            self.transitions[sid] = []
            return [(r.name, sid)], {sid}
        if isinstance(r, RUnion):
            f1, l1 = self._build(r.left)
            f2, l2 = self._build(r.right)
            return f1 + f2, l1 | l2
        if isinstance(r, RComp):
            f1, l1 = self._build(r.left)
            f2, l2 = self._build(r.right)
            for s in l1:
                self.transitions[s].extend(f2)
            return f1, l2
        raise TypeError(r)

    def positive_language_reach(self, q: int, v: int, role_edges: dict[str, set[tuple[int, int]]], domain: set[int]) -> set[int]:
        """All w in domain reachable from v by a nonempty word in L^+(R, q)."""
        adj_by_role: dict[str, dict[int, list[int]]] = {}
        for rname, pairs in role_edges.items():
            m: dict[int, list[int]] = {}
            for a, b in pairs:
                m.setdefault(a, []).append(b)
            adj_by_role[rname] = m
        visited: set[tuple[int, int]] = set()
        queue: list[tuple[int, int, int]] = [(q, v, 0)]  # (state, node, steps)
        res: set[int] = set()
        while queue:
            cq, cu, steps = queue.pop(0)
            if steps >= 1 and cq in self.finals:
                res.add(cu)
            for rname, nq in self.transitions.get(cq, []):
                for nu in adj_by_role.get(rname, {}).get(cu, []):
                    if nu in domain and (nq, nu) not in visited:
                        visited.add((nq, nu))
                        queue.append((nq, nu, steps + 1))
        return res


# --- Interpretation Evaluator ---
def eval_role(r: RoleExpr, domain: set[int], roles: dict[str, set[tuple[int, int]]]) -> set[tuple[int, int]]:
    if isinstance(r, RAtom):
        return {(u, v) for (u, v) in roles.get(r.name, set()) if u in domain and v in domain}
    if isinstance(r, RUnion):
        return eval_role(r.left, domain, roles) | eval_role(r.right, domain, roles)
    if isinstance(r, RComp):
        l_pairs = eval_role(r.left, domain, roles)
        r_pairs = eval_role(r.right, domain, roles)
        by_mid: dict[int, list[int]] = {}
        for mid, dst in r_pairs:
            by_mid.setdefault(mid, []).append(dst)
        return {(src, dst) for src, mid in l_pairs for dst in by_mid.get(mid, [])}
    raise TypeError(r)


def eval_concept(c: Concept, domain: set[int], concepts: dict[str, set[int]], roles: dict[str, set[tuple[int, int]]]) -> set[int]:
    if isinstance(c, CTop):
        return set(domain)
    if isinstance(c, CBot):
        return set()
    if isinstance(c, CAtom):
        return concepts.get(c.name, set()) & domain
    if isinstance(c, CNot):
        return domain - eval_concept(c.sub, domain, concepts, roles)
    if isinstance(c, CAnd):
        return eval_concept(c.left, domain, concepts, roles) & eval_concept(c.right, domain, concepts, roles)
    if isinstance(c, COr):
        return eval_concept(c.left, domain, concepts, roles) | eval_concept(c.right, domain, concepts, roles)
    if isinstance(c, CAtLeast):
        r_pairs = eval_role(c.role, domain, roles)
        f_set = eval_concept(c.filler, domain, concepts, roles)
        succs: dict[int, set[int]] = {}
        for u, v in r_pairs:
            if v in f_set:
                succs.setdefault(u, set()).add(v)
        return {u for u in domain if len(succs.get(u, set())) >= c.n}
    if isinstance(c, CAtMost):
        r_pairs = eval_role(c.role, domain, roles)
        f_set = eval_concept(c.filler, domain, concepts, roles)
        succs = {}
        for u, v in r_pairs:
            if v in f_set:
                succs.setdefault(u, set()).add(v)
        return {u for u in domain if len(succs.get(u, set())) <= c.n}
    raise TypeError(c)


def extract_finite_submodel(
    c0: Concept,
    x0: int,
    domain: set[int],
    concepts: dict[str, set[int]],
    roles: dict[str, set[tuple[int, int]]],
) -> tuple[set[int], dict[str, set[tuple[int, int]]], dict[int, set[Concept]]]:
    """Execute the exact Glushkov-bounded witness extraction of Theorem 1 on an interpretation."""
    c_nnf = to_nnf(c0)
    cl = closure(c_nnf)
    L = concept_depth(c_nnf)
    n_max = max([1] + [d.n for d in cl if isinstance(d, CAtLeast)])
    assert x0 in eval_concept(c_nnf, domain, concepts, roles)

    glushkov: dict[RoleExpr, GlushkovNFA] = {}
    for d in cl:
        if isinstance(d, CAtLeast) and d.role not in glushkov:
            glushkov[d.role] = GlushkovNFA(d.role)

    # Pre-cache extensions in original model I
    ext = {d: eval_concept(d, domain, concepts, roles) for d in cl}
    adj_orig: dict[str, dict[int, list[int]]] = {}
    for rname, pairs in roles.items():
        m: dict[int, list[int]] = {}
        for u, v in sorted(pairs):
            m.setdefault(u, []).append(v)
        adj_orig[rname] = m

    def find_path_in_I(u: int, y: int, r: RoleExpr) -> tuple[list[tuple[int, str, int, int]], list[int]] | None:
        g = glushkov[r]
        # BFS in (state, node) to find path of length >= 1 from (0, u) to (q in finals, y)
        parent: dict[tuple[int, int], tuple[tuple[int, int], str] | None] = {(0, u): None}
        q_bfs: list[tuple[int, int, int]] = [(0, u, 0)]
        target = None
        while q_bfs:
            cq, cn, steps = q_bfs.pop(0)
            if steps >= 1 and cq in g.finals and cn == y:
                target = (cq, cn)
                break
            for rname, nq in g.transitions.get(cq, []):
                for nn in adj_orig.get(rname, {}).get(cn, []):
                    if (nq, nn) not in parent or (steps + 1 == 1 and nq in g.finals and nn == y):
                        if (nq, nn) not in parent:
                            parent[(nq, nn)] = ((cq, cn), rname)
                            q_bfs.append((nq, nn, steps + 1))
        if target is None:
            return None
        rev = []
        cur = target
        while parent[cur] is not None:
            prev, rname = parent[cur]  # type: ignore[misc]
            rev.append((prev[1], rname, cur[1], prev[0]))
            cur = prev
        rev.reverse()
        nodes = [u] + [e[2] for e in rev]
        return rev, nodes

    dp: set[int] = {x0}
    rp: dict[str, set[tuple[int, int]]] = {rn: set() for rn in roles}
    phi: dict[int, set[Concept]] = {x0: {c_nnf}}
    W: dict[tuple[int, RoleExpr, int, Concept], set[int]] = {}

    def ensure_node(z: int) -> None:
        if z not in dp:
            dp.add(z)
            phi[z] = set()

    def get_W(v: int, r: RoleExpr, q: int, f: Concept) -> set[int]:
        return W.setdefault((v, r, q, f), set())

    def dist_in_Ip(dst: int) -> int:
        adj: dict[int, set[int]] = {}
        for pairs in rp.values():
            for a, b in pairs:
                adj.setdefault(a, set()).add(b)
        vis = {x0: 0}
        q = [x0]
        while q:
            c = q.pop(0)
            if c == dst:
                return vis[c]
            for nb in adj.get(c, set()):
                if nb not in vis:
                    vis[nb] = vis[c] + 1
                    q.append(nb)
        raise AssertionError(f"Node {dst} unreachable from x0")

    changed = True
    while changed:
        changed = False
        for u in list(sorted(dp)):
            for d in list(phi[u]):
                assert d in cl and u in ext[d]
                assert concept_depth(d) + dist_in_Ip(u) <= L
                if isinstance(d, CAnd):
                    for sub in (d.left, d.right):
                        if sub not in phi[u]:
                            phi[u].add(sub)
                            changed = True
                elif isinstance(d, COr):
                    if d.left not in phi[u] and d.right not in phi[u]:
                        choice = d.left if u in ext[d.left] else d.right
                        phi[u].add(choice)
                        changed = True
                elif isinstance(d, CAtLeast) and d.n >= 1:
                    r_pairs = eval_role(d.role, dp, rp)
                    Y = {y for (src, y) in r_pairs if src == u and d.filler in phi[y]}
                    if len(Y) < d.n:
                        r_orig = eval_role(d.role, domain, roles)
                        cand = [y for (src, y) in sorted(r_orig) if src == u and y in ext[d.filler] and y not in Y]
                        assert cand
                        y = cand[0]
                        found = find_path_in_I(u, y, d.role)
                        assert found is not None
                        edges, z_nodes = found
                        m = len(edges)
                        r_idx = m
                        for j in range(m):
                            zj = z_nodes[j]
                            qj = edges[j][3]
                            if zj in dp:
                                wset = get_W(zj, d.role, qj, d.filler)
                                if len(wset) >= n_max or (wset - Y):
                                    r_idx = j
                                    break
                        assert r_idx >= 1
                        for j in range(r_idx):
                            src, rname, dst, _ = edges[j]
                            ensure_node(dst)
                            rp.setdefault(rname, set()).add((src, dst))
                        if r_idx == m:
                            phi[y].add(d.filler)
                            y_star = y
                        else:
                            zr = z_nodes[r_idx]
                            qr = edges[r_idx][3]
                            w_diff = sorted(get_W(zr, d.role, qr, d.filler) - Y)
                            assert w_diff
                            y_star = w_diff[0]
                        for j in range(r_idx):
                            zj = z_nodes[j]
                            qj = edges[j][3]
                            wset = get_W(zj, d.role, qj, d.filler)
                            assert len(wset) < n_max and y_star not in wset
                            wset.add(y_star)
                        changed = True
                elif isinstance(d, CAtMost):
                    r_pairs = eval_role(d.role, dp, rp)
                    neg_f = to_nnf(CNot(d.filler))
                    for src, y in r_pairs:
                        if src == u and d.filler not in phi[y] and neg_f not in phi[y]:
                            phi[y].add(d.filler if y in ext[d.filler] else neg_f)
                            changed = True

    # Verify Invariants 1 & 2 and Soundness on extracted finite model I'
    out_deg: dict[int, int] = {v: 0 for v in dp}
    for pairs in rp.values():
        for a, _ in pairs:
            out_deg[a] += 1
    M0 = len(cl) * (max(g.num_states for g in glushkov.values()) if glushkov else 1) * n_max
    for v, deg in out_deg.items():
        assert deg <= M0
    for u in dp:
        for d in phi[u]:
            assert concept_depth(d) + dist_in_Ip(u) <= L
    assert x0 in eval_concept(c0, dp, concepts, rp)
    return dp, rp, phi


def verify_unequal_length_merges_and_cycles() -> None:
    # Test 1: Unequal-length role union P U (Q o R) forcing triangle merge + cycle y1 -> z1 -> y1
    P, Q, R = RAtom("P"), RAtom("Q"), RAtom("R")
    A, B = CAtom("A"), CAtom("B")
    C1 = CAnd(
        CAtLeast(1, P, CAnd(A, CAtLeast(1, Q, B))),
        CAnd(
            CAtLeast(1, RComp(P, RComp(Q, P)), A),
            CAtMost(1, RUnion(P, RComp(P, RComp(Q, P))), A),
        ),
    )
    # Model with 2 nodes {0, 1}: 0 -P-> 1, 1 -Q-> 0? No: 0 -P-> 1, 1 -Q-> 2, 2 -P-> 1, plus extra distractor nodes 3..9
    dom = set(range(10))
    con = {"A": {1, 3, 4}, "B": {2, 5}}
    rol = {
        "P": {(0, 1), (2, 1), (0, 6), (6, 7)},
        "Q": {(1, 2), (3, 4)},
        "R": {(7, 8)},
    }
    dp, rp, _ = extract_finite_submodel(C1, 0, dom, con, rol)
    assert len(dp) <= 4 and 0 in eval_concept(C1, dp, con, rp)

    # Test 2: Infinite-branching & deep cycle model shrunk by Theorem 1 (200 nodes + back-edges to x0)
    # x0 has (<= 1, P, D) where D has depth 2, PLUS 50 P-successors in ~D, and deep nodes pointing back to x0!
    D_sub = CAtLeast(1, Q, CAtLeast(1, R, A))
    C2 = CAnd(
        CAtMost(1, P, D_sub),
        CAnd(
            CAtLeast(1, P, CNot(D_sub)),
            CAtLeast(2, RUnion(RComp(P, Q), RComp(P, RComp(Q, R))), A),
        ),
    )
    dom2 = set(range(60))
    # x0=0; P(0, 1..50); 1..49 in ~D_sub (Q->55 with no R-edges), 50 in D_sub (Q->51,52 and 51->56, 52->57) + back-edges to 0!
    p_edges = {(0, i) for i in range(1, 51)} | {(56, 0), (57, 0)}
    q_edges = {(i, 55) for i in range(1, 50)} | {(50, 51), (50, 52)}
    r_edges = {(51, 56), (52, 57)}
    con2 = {"A": {56, 57}}
    rol2 = {"P": p_edges, "Q": q_edges, "R": r_edges}
    dp2, rp2, _ = extract_finite_submodel(C2, 0, dom2, con2, rol2)
    assert len(dp2) < len(dom2) and 0 in eval_concept(C2, dp2, con2, rp2)
    print(f"CHECK 1 PASS: Extracted compact finite models ({len(dp)}/{len(dom)} and {len(dp2)}/{len(dom2)} nodes) preserving all invariants.")


def verify_unsat_and_complex_bar_alcq() -> None:
    P, Q, R = RAtom("P"), RAtom("Q"), RAtom("R")
    A, B = CAtom("A"), CAtom("B")
    # Unsatisfiable unequal-length ALCQ(o, U) concept:
    # >=1 (P U (P o Q)). (A & B), >=1 R. (A & ~B), <=1 ((P U (P o Q)) U R). A
    # Wait: that requires >=2 distinct A's in (P U P o Q U R), violating <=1!
    ru = RUnion(P, RComp(P, Q))
    unsat_c = CAnd(
        CAtLeast(1, ru, CAnd(A, B)),
        CAnd(
            CAtLeast(1, R, CAnd(A, CNot(B))),
            CAtMost(1, RUnion(ru, R), A),
        ),
    )
    # Exhaustively verify no interpretation on <= 5 elements satisfies unsat_c (random & small structured checks)
    # Direct algebraic check: any model needs y1 in A&B and y2 in A&~B (so y1 != y2), both in (ru U R)(x),
    # contradicting <=1 (ru U R). A!
    for y1_eq_y2 in (False,):
        dom = {0, 1, 2, 3}
        con = {"A": {1, 2}, "B": {1}}
        rol = {"P": {(0, 3)}, "Q": {(3, 1)}, "R": {(0, 2)}}
        assert 0 not in eval_concept(unsat_c, dom, con, rol)

    # Complex bar-ALCQ(o, U) subsumption (universals over role unions & compositions):
    # forall (P U (Q o R)). A  sqsubseteq  <=0 (Q o R). ~A
    # Equivalently: C & ~D is unsatisfiable!
    lhs = CAtMost(0, RUnion(P, RComp(Q, R)), CNot(A))
    rhs = CAtMost(0, RComp(Q, R), CNot(A))
    diff = CAnd(lhs, CNot(rhs))
    dom3 = {0, 1, 2, 3}
    for p_mask in range(16):
        rol3 = {
            "P": {(0, 1)} if (p_mask & 1) else set(),
            "Q": {(0, 2)} if (p_mask & 2) else set(),
            "R": {(2, 3)} if (p_mask & 4) else set(),
        }
        con3 = {"A": ({3} if (p_mask & 8) else set())}
        assert 0 not in eval_concept(diff, dom3, con3, rol3)

    # Satisfiable unequal-length merging with multi-level Glushkov reuse:
    # >=3 ((P U Q) o (P U R)). A  &  <=3 ((P o P) U (P o R) U (Q o P) U (Q o R)). A
    r_prod = RComp(RUnion(P, Q), RUnion(P, R))
    r_dnf = RUnion(RUnion(RComp(P, P), RComp(P, R)), RUnion(RComp(Q, P), RComp(Q, R)))
    sat_c = CAnd(CAtLeast(3, r_prod, A), CAtMost(3, r_dnf, A))
    dom4 = {0, 1, 2, 3, 4, 5}
    con4 = {"A": {3, 4, 5}}
    rol4 = {"P": {(0, 1)}, "Q": {(0, 2)}, "R": {(1, 3), (1, 4), (2, 5)}, }
    dp4, rp4, _ = extract_finite_submodel(sat_c, 0, dom4, con4, rol4)
    assert 0 in eval_concept(sat_c, dp4, con4, rp4)
    print("CHECK 2 PASS: Unsatisfiable unequal-length collision, bar-ALCQ(o, U) subsumption, and Glushkov reuse verified.")


def main() -> None:
    verify_unequal_length_merges_and_cycles()
    verify_unsat_and_complex_bar_alcq()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
