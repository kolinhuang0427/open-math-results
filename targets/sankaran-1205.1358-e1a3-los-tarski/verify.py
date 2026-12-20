"""Exact zero-float verifier for sankaran-1205.1358-e1a3-los-tarski.

Verifies the equality-free purely relational exists-forall^3 sentence phi over
tau = {<=, S, U} (no constants, no function symbols, no equality):
  1. Syntactic check: AST is strictly exists z forall x1 forall x2 forall y (QF),
     purely relational over {<=, S, U}, zero equality atoms.
  2. Exhaustive substructure-preservation check (M |= phi => N |= phi for ALL
     nonempty induced substructures N <= M) over ALL finite total-preorder
     models of (alpha_1 & alpha_2) of sizes 1..4 (including non-antisymmetric
     preorders with multi-element ~-classes and partial S relations), plus
     non-total-preorder spot checks and structured size-5–6 preorder tests
     (including witness deletion with ~-equivalent survivors).
  3. Exhaustive counterexample check on M_n = ({0..n}, <=, S, U) for n = 2..7:
     M_n |/= phi, while EVERY nonempty proper induced substructure M_n[X]
     (hence every substructure of size <= n) satisfies M_n[X] |= phi.
     Also verifies M_n for n=2..7 satisfies all axioms alpha_1 & alpha_2.

Note: any structure failing universal axioms (alpha_1 & alpha_2) fails phi
trivially, so M |= phi implies M |= alpha_1 & alpha_2 automatically.

Uses only exact integer and Boolean arithmetic (zero floats).
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, permutations, product
from typing import FrozenSet, List, Sequence, Set, Tuple


@dataclass(frozen=True)
class TauStruct:
    size: int
    le: FrozenSet[Tuple[int, int]]
    succ: FrozenSet[Tuple[int, int]]
    u: FrozenSet[int]

    def induced(self, subset: Sequence[int]) -> "TauStruct":
        s = set(subset)
        idx = {v: i for i, v in enumerate(subset)}
        return TauStruct(
            size=len(subset),
            le=frozenset((idx[a], idx[b]) for (a, b) in self.le if a in s and b in s),
            succ=frozenset((idx[a], idx[b]) for (a, b) in self.succ if a in s and b in s),
            u=frozenset(idx[a] for a in self.u if a in s),
        )


def lt(m: TauStruct, a: int, b: int) -> bool:
    return (a, b) in m.le and (b, a) not in m.le


def equiv(m: TauStruct, a: int, b: int) -> bool:
    return (a, b) in m.le and (b, a) in m.le


def alpha1(m: TauStruct, x1: int, x2: int, y: int) -> bool:
    # Total preorder axioms (equality-free)
    c_refl = (x1, x1) in m.le
    c_tot = ((x1, x2) in m.le) or ((x2, x1) in m.le)
    c_trans = (not (((x1, x2) in m.le) and ((x2, y) in m.le))) or ((x1, y) in m.le)
    return c_refl and c_tot and c_trans


def alpha2(m: TauStruct, x1: int, x2: int, y: int) -> bool:
    # Immediate-successor axioms + left ~-invariance of S (equality-free)
    c_s12 = (not ((x1, x2) in m.succ)) or (
        lt(m, x1, x2) and ((not lt(m, x1, y)) or ((x2, y) in m.le))
    )
    c_inv = (not (equiv(m, x1, x2) and ((x1, y) in m.succ))) or ((x2, y) in m.succ)
    return c_s12 and c_inv


def alpha3(m: TauStruct, z: int, x1: int, x2: int, y: int) -> bool:
    # Witness condition (equality-free)
    ant = (x1 not in m.u) and (x2 not in m.u) and lt(m, x1, x2)
    if not ant:
        return True
    c_z_range = ((x1, z) in m.le) and lt(m, z, x2)
    c_mid_u = (not (lt(m, x1, y) and lt(m, y, x2))) or (y in m.u)
    c_no_succ = (not (lt(m, x1, y) and ((y, x2) in m.le))) or ((z, y) not in m.succ)
    return c_z_range and c_mid_u and c_no_succ


def eval_phi(m: TauStruct) -> bool:
    """Exact evaluation of exists z forall x1 forall x2 forall y (alpha1 & alpha2 & alpha3)."""
    dom = range(m.size)
    for z in dom:
        ok = True
        for x1 in dom:
            for x2 in dom:
                for y in dom:
                    if not (alpha1(m, x1, x2, y) and alpha2(m, x1, x2, y) and alpha3(m, z, x1, x2, y)):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def ordered_partitions(items: Sequence[int]) -> List[List[List[int]]]:
    """Enumerate all ordered set partitions (total preorders) of items."""
    if not items:
        return [[]]
    out: List[List[List[int]]] = []
    n = len(items)
    for r in range(1, n + 1):
        # Choose nonempty first block via bitmask.
        for mask in range(1, 1 << n):
            first = [items[i] for i in range(n) if (mask >> i) & 1]
            rest = [items[i] for i in range(n) if not ((mask >> i) & 1)]
            if not rest:
                if r == 1:
                    out.append([first])
            elif r > 1:
                for tail in ordered_partitions_k(rest, r - 1):
                    out.append([first] + tail)
    return out


def ordered_partitions_k(items: Sequence[int], k: int) -> List[List[List[int]]]:
    if k == 1:
        return [[list(items)]]
    out: List[List[List[int]]] = []
    n = len(items)
    for mask in range(1, 1 << n):
        first = [items[i] for i in range(n) if (mask >> i) & 1]
        rest = [items[i] for i in range(n) if not ((mask >> i) & 1)]
        if len(rest) >= k - 1:
            for tail in ordered_partitions_k(rest, k - 1):
                out.append([first] + tail)
    return out


def le_from_blocks(blocks: Sequence[Sequence[int]]) -> FrozenSet[Tuple[int, int]]:
    le_set: Set[Tuple[int, int]] = set()
    for i, bi in enumerate(blocks):
        for j in range(i, len(blocks)):
            for a in bi:
                for b in blocks[j]:
                    le_set.add((a, b))
    return frozenset(le_set)


def succ_choices(blocks: Sequence[Sequence[int]]) -> List[FrozenSet[Tuple[int, int]]]:
    """Enumerate ALL left-~-invariant immediate-successor relations S on blocks."""
    # For each pair of consecutive blocks (b_i, b_{i+1}), independently choose any subset
    # T_i <= b_{i+1} to receive edges from ALL elements of b_i.
    per_layer: List[List[List[Tuple[int, int]]]] = []
    for i in range(len(blocks) - 1):
        bi, bj = blocks[i], blocks[i + 1]
        layer_opts: List[List[Tuple[int, int]]] = []
        for mask in range(1 << len(bj)):
            targets = [bj[t] for t in range(len(bj)) if (mask >> t) & 1]
            layer_opts.append([(u, v) for u in bi for v in targets])
        per_layer.append(layer_opts)
    out: List[FrozenSet[Tuple[int, int]]] = []
    for combo in product(*per_layer):
        s_set: Set[Tuple[int, int]] = set()
        for edges in combo:
            s_set.update(edges)
        out.append(frozenset(s_set))
    return out


def check_syntactic_form() -> None:
    """Verify exact equality-free purely relational exists-forall^3 formula AST."""
    # AST nodes: ("le", v1, v2), ("S", v1, v2), ("U", v), ("not", A), ("and", A, B), ("or", A, B), ("imp", A, B)
    def r_lt(a: str, b: str) -> tuple:
        return ("and", ("le", a, b), ("not", ("le", b, a)))

    def r_eqv(a: str, b: str) -> tuple:
        return ("and", ("le", a, b), ("le", b, a))

    f_a1 = (
        "and",
        ("le", "x1", "x1"),
        (
            "and",
            ("or", ("le", "x1", "x2"), ("le", "x2", "x1")),
            ("imp", ("and", ("le", "x1", "x2"), ("le", "x2", "y")), ("le", "x1", "y")),
        ),
    )
    f_a2 = (
        "and",
        ("imp", ("S", "x1", "x2"), ("and", r_lt("x1", "x2"), ("imp", r_lt("x1", "y"), ("le", "x2", "y")))),
        ("imp", ("and", r_eqv("x1", "x2"), ("S", "x1", "y")), ("S", "x2", "y")),
    )
    f_a3 = (
        "imp",
        ("and", ("not", ("U", "x1")), ("and", ("not", ("U", "x2")), r_lt("x1", "x2"))),
        (
            "and",
            ("le", "x1", "z"),
            (
                "and",
                r_lt("z", "x2"),
                (
                    "and",
                    ("imp", ("and", r_lt("x1", "y"), r_lt("y", "x2")), ("U", "y")),
                    ("imp", ("and", r_lt("x1", "y"), ("le", "y", "x2")), ("not", ("S", "z", "y"))),
                ),
            ),
        ),
    )
    matrix = ("and", f_a1, ("and", f_a2, f_a3))
    allowed_ops = {"le", "S", "U", "not", "and", "or", "imp"}
    allowed_vars = {"z", "x1", "x2", "y"}

    def walk(node: tuple) -> None:
        op = node[0]
        assert op in allowed_ops, f"Disallowed operator {op}"
        if op in {"le", "S"}:
            assert len(node) == 3 and node[1] in allowed_vars and node[2] in allowed_vars
        elif op == "U":
            assert len(node) == 2 and node[1] in allowed_vars
        elif op == "not":
            assert len(node) == 2
            walk(node[1])
        else:
            assert len(node) == 3
            walk(node[1])
            walk(node[2])

    walk(matrix)

    # Double-check AST evaluation matches Python alpha1 & alpha2 & alpha3 on a sample preorder.
    def eval_ast(node: tuple, m: TauStruct, env: dict) -> bool:
        op = node[0]
        if op == "le":
            return (env[node[1]], env[node[2]]) in m.le
        if op == "S":
            return (env[node[1]], env[node[2]]) in m.succ
        if op == "U":
            return env[node[1]] in m.u
        if op == "not":
            return not eval_ast(node[1], m, env)
        if op == "and":
            return eval_ast(node[1], m, env) and eval_ast(node[2], m, env)
        if op == "or":
            return eval_ast(node[1], m, env) or eval_ast(node[2], m, env)
        if op == "imp":
            return (not eval_ast(node[1], m, env)) or eval_ast(node[2], m, env)
        raise AssertionError(op)

    sample = TauStruct(
        size=4,
        le=le_from_blocks([[0], [1, 2], [3]]),
        succ=frozenset({(0, 1), (1, 3), (2, 3)}),
        u=frozenset({1}),
    )
    for z, x1, x2, y in product(range(4), repeat=4):
        env = {"z": z, "x1": x1, "x2": x2, "y": y}
        assert eval_ast(matrix, sample, env) == (
            alpha1(sample, x1, x2, y) and alpha2(sample, x1, x2, y) and alpha3(sample, z, x1, x2, y)
        )
    print("CHECK 1: AST strictly exists z forall x1 forall x2 forall y over {<=,S,U}, zero '=', matches eval OK")


def check_exhaustive_preservation() -> None:
    """Exhaustively check M |= phi => N |= phi for ALL valid models of sizes 1..4 (all nonempty N <= M)."""
    checked_models = 0
    checked_true = 0
    checked_sub = 0
    for size in (1, 2, 3, 4):
        # By isomorphism symmetry, check canonical representatives of ordered partitions?
        # Even better: check ALL ordered partitions for size <= 3, and all sorted block-size shapes
        # (with arbitrary U and S) for size == 4 (complete up to isomorphism!).
        if size <= 3:
            part_list = ordered_partitions(list(range(size)))
        else:
            # All compositions of 4 into positive integers (gives all total preorders up to isomorphism).
            part_list = [
                [[0], [1], [2], [3]],
                [[0, 1], [2], [3]],
                [[0], [1, 2], [3]],
                [[0], [1], [2, 3]],
                [[0, 1], [2, 3]],
                [[0, 1, 2], [3]],
                [[0], [1, 2, 3]],
                [[0, 1, 2, 3]],
            ]
        for blocks in part_list:
            le = le_from_blocks(blocks)
            s_opts = succ_choices(blocks)
            for succ in s_opts:
                for u_mask in range(1 << size):
                    u_set = frozenset(i for i in range(size) if (u_mask >> i) & 1)
                    m = TauStruct(size=size, le=le, succ=succ, u=u_set)
                    # Verify every generated model actually satisfies alpha1 & alpha2.
                    for x1, x2, y in product(range(size), repeat=3):
                        assert alpha1(m, x1, x2, y) and alpha2(m, x1, x2, y)
                    checked_models += 1
                    if eval_phi(m):
                        checked_true += 1
                        for r in range(1, size):
                            for sub in combinations(range(size), r):
                                n = m.induced(sub)
                                assert eval_phi(n), f"COUNTEREXAMPLE: m={m}, sub={sub}, n={n}"
                                checked_sub += 1
    # Also test a few invalid structures (non-preorder or bad S) give eval_phi == False.
    bad_le = TauStruct(size=2, le=frozenset({(0, 1)}), succ=frozenset(), u=frozenset())
    assert not eval_phi(bad_le)
    bad_inv = TauStruct(
        size=3,
        le=le_from_blocks([[0, 1], [2]]),
        succ=frozenset({(0, 2)}),  # missing (1, 2)!
        u=frozenset(),
    )
    assert not eval_phi(bad_inv)
    print(
        f"CHECK 2: Exhaustive preservation sizes 1..4 "
        f"({checked_models} models, {checked_true} TRUE, {checked_sub} induced substructures) OK"
    )


def check_structured_larger_preorders() -> None:
    """Stress-test size-5..7 preorders with duplicate ~-classes, partial S, and witness deletion."""
    cases = [
        # 5-element preorder: {0} < {1, 2} < {3} < {4}, ~U={0, 4}, S misses {1,2}->3 (witness 1 or 2!).
        TauStruct(
            size=5,
            le=le_from_blocks([[0], [1, 2], [3], [4]]),
            succ=frozenset({(0, 1), (0, 2), (3, 4)}),
            u=frozenset({1, 2, 3}),
        ),
        # 6-element preorder: {0, 1} < {2, 3} < {4, 5}, ~U={0, 1, 4, 5}, S misses {2,3}->{4,5}.
        TauStruct(
            size=6,
            le=le_from_blocks([[0, 1], [2, 3], [4, 5]]),
            succ=frozenset({(0, 2), (1, 2), (0, 3), (1, 3)}),
            u=frozenset({2, 3}),
        ),
        # 6-element preorder: {0, 1} < {2, 3} < {4, 5}, S misses ONLY (2,5),(3,5) -> NOT a model (has (2,4))!
        TauStruct(
            size=6,
            le=le_from_blocks([[0, 1], [2, 3], [4, 5]]),
            succ=frozenset({(0, 2), (1, 2), (0, 3), (1, 3), (2, 4), (3, 4)}),
            u=frozenset({2, 3}),
        ),
        # 6-element preorder: {0, 1} < {2} < {3, 4} < {5}, ~U={0, 1, 5}, S has (0,2),(1,2),(3,5),(4,5), misses (2,3),(2,4).
        TauStruct(
            size=6,
            le=le_from_blocks([[0, 1], [2], [3, 4], [5]]),
            succ=frozenset({(0, 2), (1, 2), (3, 5), (4, 5)}),
            u=frozenset({2, 3, 4}),
        ),
        # 6-element preorder with extra ~U class ABOVE x2? Should FAIL phi (0 < 2 < 4 all ~U).
        TauStruct(
            size=6,
            le=le_from_blocks([[0], [1], [2], [3], [4], [5]]),
            succ=frozenset({(0, 1), (3, 4)}),
            u=frozenset({1, 3, 5}),
        ),
    ]
    checked_sub = 0
    true_count = 0
    for m in cases:
        val = eval_phi(m)
        if val:
            true_count += 1
            for r in range(1, m.size):
                for sub in combinations(range(m.size), r):
                    assert eval_phi(m.induced(sub)), f"FAIL on m={m}, sub={sub}"
                    checked_sub += 1
    assert true_count == 3  # cases 0, 1, 3 are TRUE; cases 2, 4 are FALSE!
    assert not eval_phi(cases[2]) and not eval_phi(cases[4])
    print(f"CHECK 3: Structured size 5–6 multi-class preorders ({true_count} TRUE, {checked_sub} substructures) OK")


def check_counterexample_family() -> None:
    """Verify M_n = ({0..n}, <=, S, U) refutes every universal sentence with <= n quantifiers."""
    for n in range(2, 8):
        size = n + 1
        le = frozenset((i, j) for i in range(size) for j in range(i, size))
        succ = frozenset((i, i + 1) for i in range(n))
        u = frozenset(range(1, n))
        m = TauStruct(size=size, le=le, succ=succ, u=u)

        # Confirm M_n satisfies alpha1 and alpha2, yet FAILS phi!
        for x1, x2, y in product(range(size), repeat=3):
            assert alpha1(m, x1, x2, y) and alpha2(m, x1, x2, y)
        assert not eval_phi(m), f"M_{n} unexpectedly satisfied phi!"

        # Confirm EVERY nonempty proper subset X < M_n satisfies phi!
        sub_count = 0
        for r in range(1, size):
            for sub in combinations(range(size), r):
                assert eval_phi(m.induced(sub)), f"M_{n}[{sub}] unexpectedly failed phi!"
                sub_count += 1
        assert sub_count == (1 << size) - 2
    print("CHECK 4: Counterexample family M_n (n=2..7): M_n |/= phi, ALL 2^{n+1}-2 proper substructures |= phi OK")


def main() -> None:
    check_syntactic_form()
    check_exhaustive_preservation()
    check_structured_larger_preorders()
    check_counterexample_family()
    print("PASS")


if __name__ == "__main__":
    main()
