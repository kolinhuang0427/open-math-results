"""Zero-float exhaustive verification of Theorem 1 and Corollary 2 for
Schubert, Dekkers, Barendregt (CSL 2015, doi:10.4230/LIPIcs.CSL.2015.128).

Checks:
1. Single-assignment equivalence L(A') == L(A) under Church-style semantics
   (Definition 8, eq. (2)), under both the literal and disjoint readings of
   R0 = W0 = empty on data-labelled nodes <a, x>.
2. Corollary 2: intersection of two genuine single-assignment IMs A1, A2 over
   a branching signature (arity 0, 1, 2), verifying A1 x A2 is NOT
   single-assignment, A' = to_single_assignment(A1 x A2) IS single-assignment,
   and L(A') == L(A1) & L(A2) on every tree in the test suite.
3. 3-register (|R| = 3, |R'| = 7) multiple-assignment IM over branching trees
   exercising simultaneous multi-read and multi-write transitions.
4. Curry-style semantics (p. 134, eq. (4)) with the simplified W'_S = {W0}
   construction.
5. Explicit AST check ensuring zero floating-point literals or divisions.
"""

from __future__ import annotations

import ast
import itertools
from pathlib import Path
from typing import Dict, FrozenSet, List, Optional, Sequence, Tuple

RegMap = Tuple[Tuple[object, FrozenSet[int]], ...]
Rule = Tuple[str, object, FrozenSet[object], Tuple[object, ...], FrozenSet[object]]
Tree = Tuple[str, Optional[int], Tuple["Tree", ...]]


class IM:
    def __init__(
        self,
        arities: Dict[str, int],
        states: FrozenSet[object],
        init_state: object,
        registers: FrozenSet[object],
        rules: Sequence[Rule],
    ) -> None:
        self.arities = dict(arities)
        self.states = frozenset(states)
        self.init_state = init_state
        self.registers = frozenset(registers)
        self.rules = tuple(rules)
        assert init_state in self.states
        for sym, q, r0, qs, w0 in self.rules:
            assert sym in self.arities
            assert len(qs) == self.arities[sym]
            assert q in self.states and all(qn in self.states for qn in qs)
            assert r0 <= self.registers and w0 <= self.registers
        self.by_sym_state: Dict[Tuple[str, object], List[Rule]] = {}
        for rule in self.rules:
            self.by_sym_state.setdefault((rule[0], rule[1]), []).append(rule)

    def is_single_assignment(self) -> bool:
        return all(len(r0) <= 1 and len(w0) <= 1 for _, _, r0, _, w0 in self.rules)


def _update_regs(
    regmap: Dict[object, FrozenSet[int]],
    w0: FrozenSet[object],
    data: Optional[int],
    curry: bool,
) -> Dict[object, FrozenSet[int]]:
    if data is None:
        assert not w0
        return regmap
    if not curry:
        if not w0:
            return regmap
        return {
            r: (vals | {data} if r in w0 else vals)
            for r, vals in regmap.items()
        }
    return {
        r: (vals | {data} if r in w0 else vals - {data})
        for r, vals in regmap.items()
    }


def _freeze(regmap: Dict[object, FrozenSet[int]]) -> RegMap:
    return tuple(sorted((r, regmap[r]) for r in regmap))


def accepts(
    machine: IM,
    tree: Tree,
    *,
    disjoint_empty: bool = False,
    curry: bool = False,
) -> bool:
    init_regs = {r: frozenset() for r in machine.registers}
    memo: Dict[Tuple[Tree, object, RegMap], bool] = {}

    def go(node: Tree, q: object, regs: Dict[object, FrozenSet[int]]) -> bool:
        key = (node, q, _freeze(regs))
        if key in memo:
            return memo[key]
        sym, data, children = node
        assert len(children) == machine.arities[sym]
        for _, _, r0, qs, w0 in machine.by_sym_state.get((sym, q), ()):
            if data is None:
                if r0 or w0:
                    continue
            else:
                if disjoint_empty and (not r0 and not w0):
                    continue
                if any(data not in regs[r] for r in r0):
                    continue
            next_regs = _update_regs(regs, w0, data, curry=curry)
            if all(go(children[i], qs[i], next_regs) for i in range(len(children))):
                memo[key] = True
                return True
        memo[key] = False
        return False

    return go(tree, machine.init_state, init_regs)


def product_im(a1: IM, a2: IM) -> IM:
    assert a1.arities == a2.arities
    states = frozenset((q1, q2) for q1 in a1.states for q2 in a2.states)
    r1_map = {r: (1, r) for r in a1.registers}
    r2_map = {r: (2, r) for r in a2.registers}
    regs = frozenset(r1_map.values()) | frozenset(r2_map.values())
    rules: List[Rule] = []
    for sym in a1.arities:
        n = a1.arities[sym]
        rs1 = [r for r in a1.rules if r[0] == sym]
        rs2 = [r for r in a2.rules if r[0] == sym]
        for _, q1, r01, qs1, w01 in rs1:
            for _, q2, r02, qs2, w02 in rs2:
                r0 = frozenset(r1_map[r] for r in r01) | frozenset(r2_map[r] for r in r02)
                w0 = frozenset(r1_map[r] for r in w01) | frozenset(r2_map[r] for r in w02)
                qs = tuple((qs1[i], qs2[i]) for i in range(n))
                rules.append((sym, (q1, q2), r0, qs, w0))
    return IM(a1.arities, states, (a1.init_state, a2.init_state), regs, rules)


def all_subsets(items: Sequence[object]) -> List[FrozenSet[object]]:
    out: List[FrozenSet[object]] = []
    for k in range(len(items) + 1):
        for comb in itertools.combinations(items, k):
            out.append(frozenset(comb))
    return out


def to_single_assignment(machine: IM, *, curry: bool = False) -> IM:
    if not machine.registers:
        assert machine.is_single_assignment()
        return machine
    reg_list = sorted(machine.registers, key=repr)
    subsets = all_subsets(reg_list)
    new_regs = frozenset(s for s in subsets if s)
    new_rules_set = set()
    for sym, q, r0, qs, w0 in machine.rules:
        if not r0 and not w0:
            new_rules_set.add((sym, q, frozenset(), qs, frozenset()))
            continue
        for s in subsets:
            if not (r0 <= s):
                continue
            r_new = frozenset() if not s else frozenset([s])
            if not w0:
                w_new: FrozenSet[object] = frozenset()
            elif curry:
                w_new = frozenset([w0])
            else:
                w_new = frozenset([s | w0])
            new_rules_set.add((sym, q, r_new, qs, w_new))
    res = IM(machine.arities, machine.states, machine.init_state, new_regs, sorted(new_rules_set, key=repr))
    assert res.is_single_assignment()
    return res


def gen_trees(
    arities: Dict[str, int],
    plain_syms: Sequence[str],
    data_syms: Sequence[str],
    data_vals: Sequence[int],
    max_nodes: int,
) -> List[Tree]:
    leaves_by_size: Dict[int, List[Tree]] = {1: []}
    for s in plain_syms:
        if arities[s] == 0:
            leaves_by_size[1].append((s, None, ()))
    for s in data_syms:
        if arities[s] == 0:
            for v in data_vals:
                leaves_by_size[1].append((s, v, ()))

    def labels_for(arity: int) -> List[Tuple[str, Optional[int]]]:
        out: List[Tuple[str, Optional[int]]] = []
        for s in plain_syms:
            if arities[s] == arity:
                out.append((s, None))
        for s in data_syms:
            if arities[s] == arity:
                for v in data_vals:
                    out.append((s, v))
        return out

    u_labels = labels_for(1)
    b_labels = labels_for(2)

    for size in range(2, max_nodes + 1):
        cur: List[Tree] = []
        for s, d in u_labels:
            for sub in leaves_by_size[size - 1]:
                cur.append((s, d, (sub,)))
        for s, d in b_labels:
            for left_sz in range(1, size - 1):
                right_sz = size - 1 - left_sz
                for lt in leaves_by_size[left_sz]:
                    for rt in leaves_by_size[right_sz]:
                        cur.append((s, d, (lt, rt)))
        leaves_by_size[size] = cur

    result: List[Tree] = []
    for sz in range(1, max_nodes + 1):
        result.extend(leaves_by_size[sz])
    return result


def check_ast_zero_float() -> None:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    divs = [n for n in ast.walk(tree) if isinstance(n, (ast.Div, ast.FloorDiv))]
    fcalls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    assert not floats and not divs and not fcalls, (floats, divs, fcalls)


def main() -> None:
    check_ast_zero_float()

    # Test 1: Intersection of two genuine single-assignment IMs over a branching signature.
    # A1: accepts trees where every <e, x> has an <a, x> ancestor (and ignores b, f, plain c).
    # A2: accepts trees where every <e, x> has a  <b, x> ancestor (and ignores a, f, plain c).
    ar1 = {"a": 1, "b": 1, "f": 2, "e": 0, "c": 0}
    fs = frozenset
    a1 = IM(
        ar1,
        fs(["q"]),
        "q",
        fs(["r"]),
        [
            ("a", "q", fs(), ("q",), fs(["r"])),
            ("a", "q", fs(), ("q",), fs()),
            ("b", "q", fs(), ("q",), fs()),
            ("f", "q", fs(), ("q", "q"), fs()),
            ("e", "q", fs(["r"]), (), fs()),
            ("c", "q", fs(), (), fs()),
        ],
    )
    a2 = IM(
        ar1,
        fs(["p"]),
        "p",
        fs(["s"]),
        [
            ("b", "p", fs(), ("p",), fs(["s"])),
            ("b", "p", fs(), ("p",), fs()),
            ("a", "p", fs(), ("p",), fs()),
            ("f", "p", fs(), ("p", "p"), fs()),
            ("e", "p", fs(["s"]), (), fs()),
            ("c", "p", fs(), (), fs()),
        ],
    )
    assert a1.is_single_assignment() and a2.is_single_assignment()
    prod = product_im(a1, a2)
    assert not prod.is_single_assignment()
    sa_inter = to_single_assignment(prod)
    assert sa_inter.is_single_assignment() and len(sa_inter.registers) == 3

    # Also test plain-labelled 'a' and 'b' and 'f' alongside data-labelled nodes!
    trees1 = gen_trees(ar1, ["c", "f"], ["a", "b", "e"], [0, 1], 4)
    # Add targeted deeper binary trees where {a, b} occur in either order and with repeated/shared values.
    targeted1: List[Tree] = [
        ("a", 0, (("b", 1, (("b", 0, (("f", None, (("e", 0, ()), ("e", 1, ()))),)),)),)),
        ("a", 0, (("b", 1, (("a", 1, (("b", 0, (("f", None, (("e", 0, ()), ("e", 1, ()))),)),)),)),)),
        ("a", 0, (("b", 1, (("a", 1, (("f", None, (("e", 0, ()), ("e", 1, ()))),)),)),)),
        ("a", 0, (("a", 1, (("b", 0, (("f", None, (("e", 0, ()), ("c", None, ()))),)),)),)),
        ("f", None, (("a", 0, (("b", 0, (("e", 0, ()),)),)), ("b", 0, (("a", 0, (("e", 0, ()),)),)))),
        ("f", None, (("a", 0, (("b", 0, (("e", 0, ()),)),)), ("b", 0, (("a", 1, (("e", 0, ()),)),)))),
        ("a", 0, (("b", 0, (("a", 1, (("b", 1, (("f", None, (("e", 0, ()), ("e", 1, ()))),)),)),)),)),
        ("a", 0, (("b", 0, (("a", 1, (("b", 2, (("f", None, (("e", 0, ()), ("e", 1, ()))),)),)),)),)),
    ]
    all_t1 = trees1 + targeted1

    acc_inter_lit = 0
    acc_inter_dis = 0
    for t in all_t1:
        r1 = accepts(a1, t, disjoint_empty=False)
        r2 = accepts(a2, t, disjoint_empty=False)
        rp = accepts(prod, t, disjoint_empty=False)
        rs = accepts(sa_inter, t, disjoint_empty=False)
        assert rp == (r1 and r2) == rs, ("lit mismatch", t, r1, r2, rp, rs)
        if rs:
            acc_inter_lit += 1

        d1 = accepts(a1, t, disjoint_empty=True)
        d2 = accepts(a2, t, disjoint_empty=True)
        dp = accepts(prod, t, disjoint_empty=True)
        ds = accepts(sa_inter, t, disjoint_empty=True)
        # Under the disjoint reading of R0=W0=empty, Theorem 15(2) itself can combine
        # (R0=W0=empty) from A2 with (W0!=empty) from A1 on <a, x>, whereas Theorem 1
        # (L(prod) == L(sa_inter)) still holds identically on every tree.
        assert dp == ds, ("dis mismatch", t, d1, d2, dp, ds)
        if ds:
            acc_inter_dis += 1

    # Also test Corollary 2 under disjoint_empty=True with the restricted product rule set
    # (pairing empty (R0, W0) only with empty, and nonempty only with nonempty — zero extra registers).
    rules_dis: List[Rule] = []
    for sym in a1.arities:
        n = a1.arities[sym]
        for _, q1, r01, qs1, w01 in [r for r in a1.rules if r[0] == sym]:
            for _, q2, r02, qs2, w02 in [r for r in a2.rules if r[0] == sym]:
                if bool(r01 or w01) != bool(r02 or w02):
                    continue
                r0 = frozenset((1, r) for r in r01) | frozenset((2, r) for r in r02)
                w0 = frozenset((1, r) for r in w01) | frozenset((2, r) for r in w02)
                qs = tuple((qs1[i], qs2[i]) for i in range(n))
                rules_dis.append((sym, (q1, q2), r0, qs, w0))
    prod_dis = IM(prod.arities, prod.states, prod.init_state, prod.registers, rules_dis)
    sa_dis = to_single_assignment(prod_dis)
    assert sa_dis.is_single_assignment() and len(sa_dis.registers) == 3
    for t in all_t1:
        d1 = accepts(a1, t, disjoint_empty=True)
        d2 = accepts(a2, t, disjoint_empty=True)
        dp = accepts(prod_dis, t, disjoint_empty=True)
        ds = accepts(sa_dis, t, disjoint_empty=True)
        assert dp == (d1 and d2) == ds, ("dis restricted mismatch", t, d1, d2, dp, ds)

    # And test a1d/a2d (where every data-symbol rule has W0!=empty) under disjoint_empty=True:
    a1d = IM(
        ar1, fs(["q"]), "q", fs(["r", "d1"]),
        [
            ("a", "q", fs(), ("q",), fs(["r"])),
            ("a", "q", fs(), ("q",), fs(["d1"])),
            ("b", "q", fs(), ("q",), fs(["d1"])),
            ("f", "q", fs(), ("q", "q"), fs()),
            ("e", "q", fs(["r"]), (), fs()),
            ("c", "q", fs(), (), fs()),
        ],
    )
    a2d = IM(
        ar1, fs(["p"]), "p", fs(["s", "d2"]),
        [
            ("b", "p", fs(), ("p",), fs(["s"])),
            ("b", "p", fs(), ("p",), fs(["d2"])),
            ("a", "p", fs(), ("p",), fs(["d2"])),
            ("f", "p", fs(), ("p", "p"), fs()),
            ("e", "p", fs(["s"]), (), fs()),
            ("c", "p", fs(), (), fs()),
        ],
    )
    prod_d = product_im(a1d, a2d)
    sa_d = to_single_assignment(prod_d)
    assert a1d.is_single_assignment() and a2d.is_single_assignment() and not prod_d.is_single_assignment()
    assert sa_d.is_single_assignment() and len(sa_d.registers) == 15
    for t in all_t1:
        d1 = accepts(a1d, t, disjoint_empty=True)
        d2 = accepts(a2d, t, disjoint_empty=True)
        dp = accepts(prod_d, t, disjoint_empty=True)
        ds = accepts(sa_d, t, disjoint_empty=True)
        assert dp == (d1 and d2) == ds, ("dis dummy mismatch", t, d1, d2, dp, ds)

    assert acc_inter_lit > 0 and acc_inter_dis > 0

    # Test 2: Genuine 3-register multiple-assignment IM with multi-reads and multi-writes
    # (including R0=0,W0={r1,r2}, R0={r1},W0={r2,r3}, R0={r1,r2,r3},W0=0, R0=W0=0 on plain/data).
    ar2 = {"u": 1, "g": 2, "t": 0}
    m3 = IM(
        ar2,
        fs(["q0", "q1"]),
        "q0",
        fs(["r1", "r2", "r3"]),
        [
            ("u", "q0", fs(), ("q0",), fs(["r1", "r2"])),
            ("u", "q0", fs(["r1"]), ("q1",), fs(["r2", "r3"])),
            ("u", "q0", fs(), ("q0",), fs()),
            ("u", "q1", fs(["r1", "r3"]), ("q1",), fs(["r2"])),
            ("g", "q0", fs(), ("q0", "q1"), fs(["r3"])),
            ("g", "q1", fs(["r2", "r3"]), ("q1", "q1"), fs()),
            ("g", "q1", fs(), ("q1", "q1"), fs()),
            ("t", "q0", fs(), (), fs()),
            ("t", "q1", fs(["r1", "r2", "r3"]), (), fs()),
            ("t", "q1", fs(["r1", "r2"]), (), fs()),
        ],
    )
    assert not m3.is_single_assignment()
    sa3 = to_single_assignment(m3, curry=False)
    assert sa3.is_single_assignment() and len(sa3.registers) == 7
    sa3_curry = to_single_assignment(m3, curry=True)
    assert sa3_curry.is_single_assignment() and len(sa3_curry.registers) == 7

    trees2 = gen_trees(ar2, ["u", "g", "t"], ["u", "g", "t"], [0, 1], 3)
    targeted2: List[Tree] = [
        ("u", 0, (("u", 0, (("t", 0, ()),)),)),
        ("u", 0, (("u", 1, (("u", 0, (("t", 0, ()),)),)),)),
        ("u", 0, (("g", 1, (("u", 1, (("t", 1, ()),)), ("t", 0, ()))),)),
        ("u", 0, (("g", 0, (("u", 0, (("t", 0, ()),)), ("t", 0, ()))),)),
        ("u", 0, (("u", 1, (("g", 0, (("u", 1, (("t", 1, ()),)), ("t", 0, ()))),)),)),
        ("u", 0, (("u", 0, (("u", 1, (("t", 0, ()),)),)),)),
        ("u", 0, (("u", 0, (("u", 1, (("t", 1, ()),)),)),)),
        ("u", 0, (("u", 1, (("u", 0, (("u", 1, (("t", 0, ()),)),)),)),)),
        ("u", 0, (("u", None, (("u", 0, (("t", 0, ()),)),)),)),
        ("g", None, (("u", 0, (("u", 0, (("t", 0, ()),)),)), ("u", 0, (("t", 0, ()),)))),
    ]
    all_t2 = trees2 + targeted2

    acc_m3_lit = 0
    acc_m3_dis = 0
    acc_m3_curry = 0
    rej_m3_curry = 0
    for t in all_t2:
        a_lit = accepts(m3, t, disjoint_empty=False, curry=False)
        b_lit = accepts(sa3, t, disjoint_empty=False, curry=False)
        assert a_lit == b_lit, ("m3 lit mismatch", t, a_lit, b_lit)
        if a_lit:
            acc_m3_lit += 1

        a_dis = accepts(m3, t, disjoint_empty=True, curry=False)
        b_dis = accepts(sa3, t, disjoint_empty=True, curry=False)
        assert a_dis == b_dis, ("m3 dis mismatch", t, a_dis, b_dis)
        if a_dis:
            acc_m3_dis += 1

        a_cur = accepts(m3, t, disjoint_empty=False, curry=True)
        b_cur = accepts(sa3_curry, t, disjoint_empty=False, curry=True)
        assert a_cur == b_cur, ("m3 curry mismatch", t, a_cur, b_cur)
        if a_cur:
            acc_m3_curry += 1
        else:
            rej_m3_curry += 1

    assert acc_m3_lit > 0 and acc_m3_dis > 0 and acc_m3_curry > 0 and rej_m3_curry > 0

    # Test 3: Empty register set R = empty edge case.
    m0 = IM({"t": 0, "u": 1}, fs(["q"]), "q", fs(), [("u", "q", fs(), ("q",), fs()), ("t", "q", fs(), (), fs())])
    sa0 = to_single_assignment(m0)
    assert sa0 is m0 and len(sa0.registers) == 0
    assert accepts(sa0, ("u", None, (("t", None, ()),)))

    print(
        f"PASS inter(trees={len(all_t1)},rules={len(sa_inter.rules)},regs={len(sa_inter.registers)},"
        f"acc_lit={acc_inter_lit},acc_dis={acc_inter_dis}) "
        f"m3(trees={len(all_t2)},rules={len(sa3.rules)},regs={len(sa3.registers)},"
        f"acc_lit={acc_m3_lit},acc_dis={acc_m3_dis},curry_acc={acc_m3_curry},curry_rej={rej_m3_curry}) "
        f"m0=ok ast=clean"
    )


if __name__ == "__main__":
    main()
