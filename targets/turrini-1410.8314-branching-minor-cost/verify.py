"""Exact zero-float verifier for Turrini & Hermanns (LMCS 10(4:11)2014) counterexample.

Verifies:
1. All three CPAs A1, A2, A3 are finite acyclic DAGs, fully reachable from start,
   share H = {'tau'} and E = {'a', 'b'}, have strictly positive integer costs,
   and use only Dirac distributions.
2. W21 and W32 are equivalence relations and branching (hence weak) probabilistic
   bisimulations.
3. C21 and C32 satisfy Definition 6.6 (minor cost weak probabilistic bisimulation),
   with every defending weak combined transition also being branching, and every
   clause (1)(d) minimum checked over all extreme-point (pure) schedulers.
4. No weak (or branching) probabilistic bisimulation W and relation C subseteq W
   with (s3, r1) in C can satisfy Definition 6.6 from (A1, c1) to (A3, c3):
   every a-trace fragment from r1 to x1 has cost >= 11 > 4.
5. The exact claimed transition in Result A.11 (VoR p. 48) fails: unique tau-path
   from r1 to p1 has cost 12 > 3 = cost(s2 -> t2 -> b2).
"""

from collections import deque
from fractions import Fraction

HIDDEN = {"tau"}
EXTERNAL = {"a", "b"}
ACTIONS = HIDDEN | EXTERNAL


class CPA:
    def __init__(self, name, states, start, transitions):
        self.name = name
        self.states = tuple(states)
        self.state_set = set(states)
        self.start = start
        # transitions: list of (src, act, dst, cost_int) for Dirac (src, act, delta_dst)
        self.transitions = tuple(transitions)
        self.out = {s: [] for s in self.states}
        for src, act, dst, cost in self.transitions:
            assert src in self.state_set and dst in self.state_set
            assert act in ACTIONS
            assert isinstance(cost, int) and cost >= 1
            self.out[src].append((act, dst, cost))

    def check_well_formed_dag_reachable(self):
        # Reachability from start
        seen = {self.start}
        q = deque([self.start])
        while q:
            u = q.popleft()
            for _, v, _ in self.out[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        assert seen == self.state_set, f"{self.name}: unreachable {self.state_set - seen}"

        # Acyclicity via Kahn's topological sort
        indeg = {s: 0 for s in self.states}
        for _, _, dst, _ in self.transitions:
            indeg[dst] += 1
        q = deque([s for s in self.states if indeg[s] == 0])
        order = []
        while q:
            u = q.popleft()
            order.append(u)
            for _, v, _ in self.out[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        assert len(order) == len(self.states), f"{self.name}: cycle detected"
        return order


def partition_to_class_map(classes):
    cls = {}
    for idx, grp in enumerate(classes):
        for s in grp:
            assert s not in cls, f"duplicate state {s} in partition"
            cls[s] = idx
    return cls


def border_states(cpa, cls_map):
    b = set()
    for s in cpa.states:
        sc = cls_map[s]
        for act, dst, _ in cpa.out[s]:
            if act in EXTERNAL or cls_map[dst] != sc:
                b.add(s)
                break
    return b


def all_paths_with_trace(cpa, start, target_trace, branching_cls=None):
    """Return all (end_state, cost, states_list, acts_list) from start with given visible trace."""
    # target_trace is () for tau, or ('a',), ('b',)
    res = []

    def dfs(u, t_idx, cost, path_s, path_a):
        if t_idx == len(target_trace):
            res.append((u, cost, tuple(path_s), tuple(path_a)))
        for act, v, c in cpa.out[u]:
            if act in HIDDEN:
                if branching_cls is not None:
                    # Before visible action: stay inside starting class
                    # After visible action: no trailing tau allowed in strict branching
                    if t_idx == 0 and branching_cls[v] == branching_cls[start]:
                        dfs(v, t_idx, cost + c, path_s + [v], path_a + [act])
                else:
                    dfs(v, t_idx, cost + c, path_s + [v], path_a + [act])
            elif t_idx < len(target_trace) and act == target_trace[t_idx]:
                if branching_cls is not None and branching_cls[u] != branching_cls[start]:
                    continue
                dfs(v, t_idx + 1, cost + c, path_s + [v], path_a + [act])

    dfs(start, 0, 0, [start], [])
    return res


def check_branching_bisim(cpa1, cpa2, classes):
    cls = partition_to_class_map(classes)
    all_states = set(cpa1.states) | set(cpa2.states)
    assert set(cls.keys()) == all_states
    assert not (set(cpa1.states) & set(cpa2.states))

    owner = {}
    for s in cpa1.states:
        owner[s] = cpa1
    for s in cpa2.states:
        owner[s] = cpa2

    checks = 0
    for grp in classes:
        for s in grp:
            cs = owner[s]
            for act, dst, _ in cs.out[s]:
                dst_cls = cls[dst]
                for t in grp:
                    ct = owner[t]
                    if act in HIDDEN and dst_cls == cls[t]:
                        # Stuttering inside [t]_W (0 steps) matches!
                        checks += 1
                        continue
                    tr = () if act in HIDDEN else (act,)
                    # Strict branching: tau* inside [t]_W then single alpha-step to target class
                    matched = False
                    if act in HIDDEN:
                        # Single tau after tau* inside [t]_W
                        tau_reach = {p[0] for p in all_paths_with_trace(ct, t, (), branching_cls=cls)}
                        for u in tau_reach:
                            for a2, v2, _ in ct.out[u]:
                                if a2 in HIDDEN and cls[v2] == dst_cls:
                                    matched = True
                    else:
                        for end, _, _, _ in all_paths_with_trace(ct, t, tr, branching_cls=cls):
                            if cls[end] == dst_cls:
                                matched = True
                                break
                    assert matched, f"branching bisim fail: {s} -{act}-> {dst} vs {t}"
                    checks += 1
    return checks


def pure_tau_border_outcomes(cpa, start, bstates):
    """On a finite DAG, enumerate all pure (deterministic) schedulers reaching bstates via tau*.

    Returns list of (target_state, total_cost) if at least one pure scheduler hits bstates
    with probability 1; raises/returns None if any branch gets stuck outside bstates.
    By linearity of expected cost on a DAG, the min over all randomized schedulers equals
    the min over these pure paths (or is infeasible if no pure path reaches bstates).
    """
    memo = {}

    def solve(u):
        if u in memo:
            return memo[u]
        outcomes = []
        if u in bstates:
            outcomes.append((u, 0))
        for act, v, c in cpa.out[u]:
            if act in HIDDEN:
                for end, sub_c in solve(v):
                    outcomes.append((end, c + sub_c))
        memo[u] = outcomes
        return outcomes

    return solve(start)


def check_minor_cost(cpa1, cpa2, classes, rel_c, label):
    """Verify (cpa1, c1) <=_p (cpa2, c2) per Def. 6.6 with branching W and branching defenders."""
    cls = partition_to_class_map(classes)
    bisim_checks = check_branching_bisim(cpa1, cpa2, classes)

    # Check C properties
    assert (cpa2.start, cpa1.start) in rel_c
    s2_covered = set()
    for u2, u1 in rel_c:
        assert u2 in cpa2.state_set and u1 in cpa1.state_set
        assert cls[u2] == cls[u1], f"{label}: ({u2},{u1}) not in W"
        s2_covered.add(u2)
    assert s2_covered == cpa2.state_set, f"{label}: C not left-total on S2"

    b1 = border_states(cpa1, cls)
    b2 = border_states(cpa2, cls)

    # Note: for Dirac transitions, any pure tau-path to b2 has prob 1; randomized schedulers
    # are convex combinations of pure tau-paths to b2, so min cost over Disc(b2) is attained
    # at the minimum-cost pure path(s). We also verify uniqueness where claimed.
    step_checks = []
    for u2, u1 in sorted(rel_c):
        for act, v2, c2 in cpa2.out[u2]:
            outs2 = pure_tau_border_outcomes(cpa2, v2, b2)
            tr = () if act in HIDDEN else (act,)
            if outs2:
                min_tail = min(tc for _, tc in outs2)
                best2 = [(end, tc) for end, tc in outs2 if tc == min_tail]
                total_c2 = c2 + min_tail
                # Check if some best2 endpoint is matched by a branching defender transition
                matched = False
                for rho2_end, _ in best2:
                    for p1_end, p1_cost, p1_s, p1_a in all_paths_with_trace(
                        cpa1, u1, tr, branching_cls=cls
                    ):
                        if p1_end in b1 and (rho2_end, p1_end) in rel_c and p1_cost <= total_c2:
                            matched = True
                            step_checks.append(
                                (u2, act, v2, c2, "C1", rho2_end, min_tail, total_c2, u1, p1_end, p1_cost)
                            )
                            break
                    if matched:
                        break
                assert matched, f"{label}: C1 fail at ({u2},{u1}) -{act}-> {v2}, best2={best2}"
            else:
                matched = False
                for p1_end, p1_cost, p1_s, p1_a in all_paths_with_trace(
                    cpa1, u1, tr, branching_cls=cls
                ):
                    if (v2, p1_end) in rel_c and p1_cost <= c2:
                        matched = True
                        step_checks.append(
                            (u2, act, v2, c2, "C2", v2, 0, c2, u1, p1_end, p1_cost)
                        )
                        break
                assert matched, f"{label}: C2 fail at ({u2},{u1}) -{act}-> {v2}"

    return bisim_checks, sorted(b1), sorted(b2), step_checks


def main():
    a1 = CPA(
        "A1",
        ["r1", "s1", "m1", "p1", "x1", "y1"],
        "r1",
        [
            ("r1", "tau", "s1", 1),
            ("r1", "tau", "m1", 10),
            ("m1", "tau", "s1", 1),
            ("m1", "tau", "p1", 2),
            ("s1", "a", "x1", 10),
            ("p1", "a", "x1", 1),
            ("x1", "b", "y1", 1),
        ],
    )
    a2 = CPA(
        "A2",
        ["s2", "t2", "q2", "b2", "x2", "y2"],
        "s2",
        [
            ("s2", "tau", "t2", 1),
            ("t2", "tau", "q2", 1),
            ("t2", "tau", "b2", 2),
            ("q2", "a", "x2", 10),
            ("b2", "a", "x2", 1),
            ("x2", "b", "y2", 1),
        ],
    )
    a3 = CPA(
        "A3",
        ["s3", "x3", "y3"],
        "s3",
        [
            ("s3", "a", "x3", 4),
            ("x3", "b", "y3", 1),
        ],
    )

    for a in (a1, a2, a3):
        a.check_well_formed_dag_reachable()

    # Check A1 <=_p A2
    w21 = [
        {"r1", "s1", "m1", "p1", "s2", "t2", "q2", "b2"},
        {"x1", "x2"},
        {"y1", "y2"},
    ]
    c21 = {
        ("s2", "r1"),
        ("t2", "m1"),
        ("q2", "s1"),
        ("b2", "p1"),
        ("x2", "x1"),
        ("y2", "y1"),
    }
    bc21, b1_21, b2_21, sc21 = check_minor_cost(a1, a2, w21, c21, "A1<=A2")
    assert b1_21 == ["p1", "s1", "x1"]
    assert b2_21 == ["b2", "q2", "x2"]

    # Check uniqueness of min-cost border outcome for s2 -tau-> t2
    t2_outs = pure_tau_border_outcomes(a2, "t2", set(b2_21))
    assert t2_outs == [("q2", 1), ("b2", 2)], f"unexpected t2_outs={t2_outs}"

    # Check A2 <=_p A3
    w32 = [
        {"s2", "t2", "q2", "b2", "s3"},
        {"x2", "x3"},
        {"y2", "y3"},
    ]
    c32 = {
        ("s3", "s2"),
        ("x3", "x2"),
        ("y3", "y2"),
    }
    bc32, b2_32, b3_32, sc32 = check_minor_cost(a2, a3, w32, c32, "A2<=A3")
    assert b2_32 == ["b2", "q2", "x2"]
    assert b3_32 == ["s3", "x3"]

    # Verify W21 and W32 induce identical border sets on S2
    assert b2_21 == b2_32

    # Check A1 !<=_p A3 directly over ALL weak bisimulations:
    # 1. Only x1 in A1 enables a weak 'b' transition.
    weak_b_s1 = [s for s in a1.states if all_paths_with_trace(a1, s, ("b",))]
    assert weak_b_s1 == ["x1"], f"unexpected weak_b_s1={weak_b_s1}"
    # 2. x3 enables 'b', does not enable weak 'a', and enables no 'tau'.
    assert all_paths_with_trace(a3, "x3", ("b",))
    assert not all_paths_with_trace(a3, "x3", ("a",))
    assert [t for t in a3.out["x3"] if t[0] in HIDDEN] == []
    # 3. Every weak 'a' fragment from r1 to x1 in A1 has cost >= 11 > 4 = cost(s3 -a-> x3).
    a1_a_to_x1 = all_paths_with_trace(a1, "r1", ("a",))
    a1_x1_costs = sorted(c for end, c, _, _ in a1_a_to_x1 if end == "x1")
    assert a1_x1_costs == [11, 13, 21]
    assert all(end == "x1" for end, _, _, _ in a1_a_to_x1)
    assert min(a1_x1_costs) > 4
    # Exact convex-combination sanity check (no floats): for any rational weights summing to 1,
    # cost is >= 11 > 4.
    for w1, w2, w3 in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (3, 1, 2)]:
        tot = w1 + w2 + w3
        val = Fraction(w1 * 11 + w2 * 13 + w3 * 21, tot)
        assert val >= 11 and val > 4

    # Verify exact failure of Result A.11 (VoR p. 48) line:
    # In A2, s2 -> t2 -> b2 has cost 3; unique C21-partner of b2 in A1 is p1;
    # unique tau-fragment from r1 to p1 has cost 12 > 3.
    b2_partners = [u1 for u2, u1 in c21 if u2 == "b2"]
    assert b2_partners == ["p1"]
    r1_tau_to_p1 = [(end, c) for end, c, _, _ in all_paths_with_trace(a1, "r1", ()) if end == "p1"]
    assert r1_tau_to_p1 == [("p1", 12)]
    s2_tau_to_b2 = [(end, c) for end, c, _, _ in all_paths_with_trace(a2, "s2", ()) if end == "b2"]
    assert s2_tau_to_b2 == [("b2", 3)]
    assert r1_tau_to_p1[0][1] > s2_tau_to_b2[0][1]

    print(
        f"PASS A1<=A2(bisim={bc21},steps={len(sc21)},b1={b1_21},b2={b2_21}) "
        f"A2<=A3(bisim={bc32},steps={len(sc32)},b3={b3_32}) "
        f"t2_outs={t2_outs} A1_a_costs={a1_x1_costs} A3_a_cost=4 "
        f"A11_gap=(r1->p1:{r1_tau_to_p1[0][1]}>s2->b2:{s2_tau_to_b2[0][1]})"
    )


if __name__ == "__main__":
    main()
