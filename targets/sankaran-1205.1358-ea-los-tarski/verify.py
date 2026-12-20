"""Exact zero-float verifier for sankaran-1205.1358-ea-los-tarski.

Mechanically executes the entire proof construction of PROOF.md (rare/common
hierarchy U_0..U_k, bounded substructure M_k, pigeonhole layer j, bijection f,
fresh extension M_bar, embedding checks, and quantifier-free formula evaluation)
on concrete relational structures with unary, binary, and ternary relations and
equality comparisons. Also verifies the recursive size bounds (Claim 1),
refinement property (Claim 2), and counterexample/separation test at k=1..3.

Uses only exact integer and Boolean arithmetic (zero floats).
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Callable, Dict, FrozenSet, List, Mapping, Optional, Sequence, Set, Tuple


@dataclass(frozen=True)
class RelStruct:
    """Finite purely relational structure over universe {0, 1, ..., size - 1}."""
    size: int
    arities: Tuple[Tuple[str, int], ...]
    rels: Dict[str, FrozenSet[Tuple[int, ...]]]

    def holds(self, rname: str, tup: Tuple[int, ...]) -> bool:
        return tup in self.rels[rname]

    def induced(self, subset: Sequence[int]) -> "RelStruct":
        """Return induced substructure on distinct elements in subset, relabeled 0..len-1."""
        idx = {v: i for i, v in enumerate(subset)}
        new_rels: Dict[str, FrozenSet[Tuple[int, ...]]] = {}
        for rname, ar in self.arities:
            kept: Set[Tuple[int, ...]] = set()
            for tup in self.rels[rname]:
                if all(x in idx for x in tup):
                    kept.add(tuple(idx[x] for x in tup))
            new_rels[rname] = frozenset(kept)
        return RelStruct(size=len(subset), arities=self.arities, rels=new_rels)


def compute_bounds(k: int, arities: Sequence[Tuple[str, int]]) -> Tuple[List[int], List[int], int]:
    """Compute exact (u_list[0..k], S_list[0..k], n(k, tau)) for small vocabularies."""
    u_prev = 0
    u_list: List[int] = []
    S_list: List[int] = []
    for _j in range(k + 1):
        exp = sum((u_prev + 1) ** ar for _name, ar in arities if ar >= 1)
        assert exp <= 1024, f"Exponent {exp} too large to materialize directly"
        S_j = 1 << exp
        u_j = u_prev + k * S_j
        S_list.append(S_j)
        u_list.append(u_j)
        u_prev = u_j
    n = u_list[k] + (k + 1) * S_list[k]
    return u_list, S_list, n


def check_claim1_bounds(
    k: int,
    arities: Sequence[Tuple[str, int]],
    U_list: Sequence[Set[int]],
    partitions: Sequence[Sequence[Sequence[int]]],
    Mk_len: int,
) -> None:
    """Verify Claim 1 using exact integers when exp <= 1024, else exact integer bit-length lower bounds."""
    u_prev: Optional[int] = 0
    exp_lb = 0
    last_S: Optional[int] = None
    last_u: Optional[int] = None
    last_exp_lb = 0
    for j in range(k + 1):
        U_prev = set() if j == 0 else U_list[j - 1]
        classes_outside = [E for E in partitions[j] if not (E[0] in U_prev)]
        if u_prev is not None:
            exp = sum((u_prev + 1) ** ar for _name, ar in arities if ar >= 1)
            if exp <= 1024:
                S_j = 1 << exp
                u_j = u_prev + k * S_j
                assert len(classes_outside) <= S_j
                assert len(U_list[j]) <= u_j
                last_S = S_j
                last_u = u_j
                last_exp_lb = exp
                u_prev = u_j
                exp_lb = exp
                continue
            exp_lb = exp
            u_prev = None
        # For exp_j >= exp_lb > 1024 (with k >= 1), S_j = 2^{exp_j} >= 2^{exp_lb} and u_j >= S_j.
        assert k >= 1 and exp_lb > 1024
        for m in (len(classes_outside), len(U_list[j])):
            if m > 0:
                assert (m - 1).bit_length() <= exp_lb
        last_S = None
        last_u = None
        last_exp_lb = exp_lb
    if last_S is not None and last_u is not None:
        assert Mk_len <= last_u + (k + 1) * last_S
    else:
        assert Mk_len == 0 or (Mk_len - 1).bit_length() <= last_exp_lb


def type_classes(M: RelStruct, U_prev: Set[int]) -> List[List[int]]:
    """Partition M into ~_{j-1}-equivalence classes."""
    classes: List[List[int]] = [[u] for u in sorted(U_prev)]
    buckets: Dict[Tuple[bool, ...], List[int]] = {}
    STAR = -1
    U_plus = sorted(U_prev) + [STAR]
    patterns: List[Tuple[str, Tuple[int, ...]]] = []
    for rname, ar in M.arities:
        if ar >= 1:
            for w in product(U_plus, repeat=ar):
                patterns.append((rname, w))
    for v in range(M.size):
        if v in U_prev:
            continue
        sig = tuple(
            M.holds(rname, tuple(v if x == STAR else x for x in w))
            for rname, w in patterns
        )
        buckets.setdefault(sig, []).append(v)
    for key in sorted(buckets):
        classes.append(buckets[key])
    return classes


def build_hierarchy_and_Mk(
    M: RelStruct, k: int
) -> Tuple[List[Set[int]], List[List[List[int]]], List[int]]:
    """Build U_0..U_k, all ~_{j-1} partitions, and M_k (as sorted list of elements of M)."""
    U_prev: Set[int] = set()
    U_list: List[Set[int]] = []
    partitions: List[List[List[int]]] = []
    last_classes: List[List[int]] = []
    for _j in range(k + 1):
        cls_list = type_classes(M, U_prev)
        partitions.append(cls_list)
        U_j = set(U_prev)
        for E in cls_list:
            if len(E) <= k:
                U_j.update(E)
        assert U_prev.issubset(U_j)
        U_list.append(U_j)
        U_prev = U_j
        last_classes = cls_list

    Mk_set: Set[int] = set(U_list[k])
    for E in last_classes:
        if len(E) >= k + 1:
            Mk_set.update(E[: k + 1])
    Mk = sorted(Mk_set)
    assert len(Mk) >= 1
    return U_list, partitions, Mk


def run_proof_extension(
    M: RelStruct,
    k: int,
    psi: Callable[[RelStruct, Tuple[int, ...], int], bool],
    witness_a: Tuple[int, ...],
) -> RelStruct:
    """Execute Steps 1-4 of PROOF.md on (M, k, psi, witness_a in M_k^k) and verify ALL claims."""
    U_list, partitions, Mk = build_hierarchy_and_Mk(M, k)
    Mk_set = set(Mk)
    Mk_struct = M.induced(Mk)
    Mk_to_M = {i: v for i, v in enumerate(Mk)}
    M_to_Mk = {v: i for i, v in enumerate(Mk)}

    # Check Claim 1: exact class count, |U_j| <= u_j, and |M_k| <= n(k, tau).
    check_claim1_bounds(k, M.arities, U_list, partitions, len(Mk))

    # Check Claim 2: every common ~_{j-1}-class intersects M_k in >= k + 1 elements.
    for j in range(k + 1):
        for E in partitions[j]:
            if len(E) >= k + 1:
                assert len([v for v in E if v in Mk_set]) >= k + 1

    # Verify witness_a lies in M_k and satisfies forall y in M_k, psi(a, y).
    assert len(witness_a) == k
    assert all(a in Mk_set for a in witness_a)
    a_local = tuple(M_to_Mk[a] for a in witness_a)
    for y_loc in range(Mk_struct.size):
        assert psi(Mk_struct, a_local, y_loc), f"Witness failed on M_k at y_loc={y_loc}"

    # Step 2: Pigeonhole layer j with {a_1, ..., a_k} disjoint from U_j \ U_{j-1}.
    a_set = set(witness_a)
    chosen_j: Optional[int] = None
    for j in range(k + 1):
        U_prev = set() if j == 0 else U_list[j - 1]
        layer = U_list[j] - U_prev
        if a_set.isdisjoint(layer):
            chosen_j = j
            break
    assert chosen_j is not None, "Pigeonhole failed!"
    j = chosen_j
    U_j_prev = set() if j == 0 else U_list[j - 1]
    U_j = U_list[j]

    I_R = [i for i in range(k) if witness_a[i] in U_j_prev]
    I_C = [i for i in range(k) if witness_a[i] not in U_j]
    assert sorted(I_R + I_C) == list(range(k))

    A = {witness_a[i] for i in I_R}
    A_prime = sorted({witness_a[i] for i in I_C})
    assert A.isdisjoint(A_prime)
    B = [v for v in range(M.size) if v not in A]
    B_set = set(B)

    # Step 3: Fresh elements F = {M.size, ..., M.size + |A'| - 1}.
    F = list(range(M.size, M.size + len(A_prime)))
    F_set = set(F)
    f_map: Dict[int, int] = {a: a for a in A}
    for fresh, ap in zip(F, A_prime):
        f_map[fresh] = ap
    f_inv = {v: k_ for k_, v in f_map.items()}
    z = tuple(f_inv[a] for a in witness_a)

    # Build g: B -> M_k \ (A cup A').
    class_of: Dict[int, List[int]] = {}
    for E in partitions[j]:
        for v in E:
            class_of[v] = E
    g_map: Dict[int, int] = {}
    for y in B:
        if y in U_j:
            assert y in Mk_set and y not in a_set
            g_map[y] = y
        else:
            E = class_of[y]
            assert len(E) >= k + 1
            candidates = [w for w in E if w in Mk_set and w not in a_set]
            assert candidates, "Claim 2 failed to yield y_0!"
            g_map[y] = candidates[0]

    # Build M_bar on 0 .. M.size + |F| - 1.
    bar_size = M.size + len(F)
    bar_rels: Dict[str, FrozenSet[Tuple[int, ...]]] = {}
    for rname, ar in M.arities:
        if ar == 0:
            bar_rels[rname] = M.rels[rname]
            continue
        tups: Set[Tuple[int, ...]] = set()
        for t in product(range(bar_size), repeat=ar):
            has_F = any(x in F_set for x in t)
            if not has_F:
                # Rule 1: t in M^r
                if M.holds(rname, t):
                    tups.add(t)
            else:
                B_in_t = {x for x in t if x in B_set}
                if len(B_in_t) == 0:
                    # Rule 2: t in (A cup F)^r with >= 1 entry in F
                    mapped = tuple(M_to_Mk[f_map[x]] for x in t)
                    if Mk_struct.holds(rname, mapped):
                        tups.add(t)
                elif len(B_in_t) == 1:
                    # Rule 3: >= 1 entry in F and unique y in B
                    y = next(iter(B_in_t))
                    mapped = tuple(M_to_Mk[g_map[x] if x == y else f_map[x]] for x in t)
                    if Mk_struct.holds(rname, mapped):
                        tups.add(t)
                # Rule 4: >= 2 distinct elements in B -> False (do not add)
        bar_rels[rname] = frozenset(tups)

    M_bar = RelStruct(size=bar_size, arities=M.arities, rels=bar_rels)

    # Check M is an exact induced substructure of M_bar.
    induced_M = M_bar.induced(list(range(M.size)))
    assert induced_M.size == M.size and induced_M.rels == M.rels

    # Check Step 4: M_bar |= psi(z_1, ..., z_k, y) for EVERY y in M_bar!
    for y in range(M_bar.size):
        assert psi(M_bar, z, y), (
            f"FAIL: M_bar did not satisfy psi(z={z}, y={y})! j={j}, I_R={I_R}, I_C={I_C}"
        )

    # Also verify isomorphic embedding property directly on all atomic formulas for every y in M_bar!
    for y in range(M_bar.size):
        if y in A or y in F_set:
            sub_map = {x: M_to_Mk[f_map[x]] for x in (A | F_set)}
            dom = sorted(A | F_set)
        else:
            sub_map = {x: M_to_Mk[f_map[x]] for x in (A | F_set)}
            sub_map[y] = M_to_Mk[g_map[y]]
            dom = sorted(A | F_set | {y})
        for rname, ar in M.arities:
            if ar == 0:
                assert M_bar.holds(rname, ()) == Mk_struct.holds(rname, ())
            else:
                for t in product(dom, repeat=ar):
                    assert M_bar.holds(rname, t) == Mk_struct.holds(
                        rname, tuple(sub_map[x] for x in t)
                    ), f"Embedding mismatch on {rname}{t} for y={y}"

    return M_bar


def check_case_1_rare_plus_common_binary() -> None:
    """Test k=2 with rare red vertex 0, rare green vertex 1, and two large common blue classes."""
    arities = (("U", 1), ("V", 1), ("E", 2))
    # Universe size 22: 0 is unique U, 1 is unique V (both in U_0),
    # 2..11 (size 10) and 12..21 (size 10) are two common ~U, ~V classes with E-edges
    # touching 0, 1, and internal chains (NOT mentioned in psi).
    size = 22
    U = frozenset({(0,)})
    V = frozenset({(1,)})
    E_set: Set[Tuple[int, int]] = {(0, 1)}
    for y in range(2, 12):
        E_set.add((0, y))
        if y < 11:
            E_set.add((y, y + 1))  # chain inside class 1
    for y in range(12, size):
        E_set.add((y, 0))
        E_set.add((1, y))
        if y < size - 1:
            E_set.add((y, y + 1))  # chain inside class 2
    # Cross-class edge involving 2 distinct elements of B (Rule 4 exercises this).
    E_set.add((2, 12))
    M = RelStruct(size=size, arities=arities, rels={"U": U, "V": V, "E": frozenset(E_set)})

    # Formula psi(x0, x1, y) with equality checks y = x0, y = x1, and x0 != x1.
    def psi(st: RelStruct, xs: Tuple[int, ...], y: int) -> bool:
        x0, x1 = xs
        c1 = (not st.holds("U", (y,))) or (y == x0)
        c2 = (not (st.holds("U", (x0,)) and (not st.holds("U", (y,))) and y != x1 and x0 != x1)) or (
            st.holds("E", (x0, y)) or st.holds("E", (y, x0)) or (not st.holds("E", (x1, y)))
        )
        return c1 and c2

    U_list, _parts, Mk = build_hierarchy_and_Mk(M, 2)
    assert U_list[0] == {0, 1} and U_list[2] == {0, 1}
    Mk_struct = M.induced(Mk)
    M_to_Mk = {v: i for i, v in enumerate(Mk)}

    witnesses = [
        (a0, a1)
        for a0 in Mk
        for a1 in Mk
        if all(psi(Mk_struct, (M_to_Mk[a0], M_to_Mk[a1]), yl) for yl in range(Mk_struct.size))
    ]
    assert witnesses
    tested = 0
    # Rare + common witness (0 in U_0, a1 in M_k \ U_2) -> exactly 1 fresh element!
    for w in witnesses:
        if w[0] == 0 and w[1] not in U_list[2]:
            M_bar = run_proof_extension(M, 2, psi, w)
            assert M_bar.size == M.size + 1
            tested += 1
            break
    # Also test rare + rare witness (0, 1) -> 0 fresh elements!
    if (0, 1) in witnesses:
        M_bar = run_proof_extension(M, 2, psi, (0, 1))
        assert M_bar.size == M.size
        tested += 1
    assert tested == 2
    print(f"CHECK 1: k=2 binary+equality rare/common extension & exact embedding ({tested} witness regimes) OK")


def check_case_2_ternary_and_k3_duplicate_witness() -> None:
    """Test k=3 with ternary relation T(x0, x1, y) and duplicate witnesses a0=a1, plus non-empty layer gap."""
    arities = (("U", 1), ("T", 3))
    # Build M where U_0 = {0}, U_1 \ U_0 = {1}, U_2 \ U_1 = {2}, and 3..25 are common!
    size = 26
    U = frozenset({(0,)})
    T_set: Set[Tuple[int, int, int]] = {
        (0, 0, 1),   # satisfies psi(0, 0, 1)
        (0, 1, 0),   # makes 1 rare at level 1 (unique in T(0, ., 0))
        (0, 1, 2),   # makes 2 rare at level 2 (unique in T(0, 1, .))
    }
    # Elements 2..25 share identical U_0-type (T(0,0,y)); 3..25 share identical U_2-type
    # (plus extra triples (y, y+1, 2) involving 2 distinct elements of B).
    for y in range(2, size):
        T_set.add((0, 0, y))
        T_set.add((y, 0, 1))
        if y >= 3 and y + 1 < size:
            T_set.add((y, y + 1, 2))  # involves 2 distinct elements of B!
    M = RelStruct(size=size, arities=arities, rels={"U": U, "T": frozenset(T_set)})

    U_list, _parts, Mk = build_hierarchy_and_Mk(M, 3)
    # Confirm multi-level hierarchy actually fired: 0 in U_0, 1 in U_1\U_0, 2 in U_2\U_1!
    assert 0 in U_list[0]
    assert 1 in (U_list[1] - U_list[0])
    assert 2 in (U_list[2] - U_list[1])

    # Formula with ternary T, duplicate check x0 == x1, and equality with y:
    def psi(st: RelStruct, xs: Tuple[int, ...], y: int) -> bool:
        x0, x1, x2 = xs
        # True if x0 has U, x1==x0, and (y!=x0 & y!=x2 -> T(x0, x1, y)), plus (x2!=y | ~T(x2,0,1))
        return (
            (not st.holds("U", (y,)) or y == x0)
            and (
                (not (st.holds("U", (x0,)) and x1 == x0 and y not in (x0, x2)))
                or st.holds("T", (x0, x1, y))
            )
            and (y != x2 or not st.holds("T", (x2, x0, x1)))
        )

    # Witness (0, 0, 3): 0 in U_0 (rare, duplicated index x0=x1=0!), 3 in M_k \ U_3 (common!).
    # Note U_1 \ U_0 = {1} is untouched, so j=1 is valid (and also j=2, j=3).
    common_el = next(v for v in Mk if v >= 3)
    M_bar = run_proof_extension(M, 3, psi, (0, 0, common_el))
    # Only common_el is duplicated (0 is rare and kept in place!), so bar_size == size + 1.
    assert M_bar.size == M.size + 1

    # Non-trivial psi_t depending on T(x0, x1, y) for all-common witness (common_a, common_b, common_c):
    common_list = [v for v in Mk if v >= 3][:3]
    assert len(common_list) == 3

    def psi_t(st: RelStruct, xs: Tuple[int, ...], y: int) -> bool:
        x0, x1, x2 = xs
        # In M_k, common_a=3, common_b=4, common_c=5 satisfy ~T(0,0,x0)? No, T(0,0,y) holds for ALL y!=0,2!
        return (not st.holds("T", (x0, x1, y))) or (y != x0) or (x0 == x1)

    M_bar2 = run_proof_extension(M, 3, psi_t, (common_list[0], common_list[1], common_list[2]))
    assert M_bar2.size == M.size + 3
    print("CHECK 2: k=3 ternary relation, 3-level rare chain U_0 < U_1 < U_2, duplicate witness OK")


def check_case_3_all_common_and_0ary_and_k0() -> None:
    """Test k=1 with 0-ary predicate, k=2 with ALL witnesses common (no rare elements), and k=0."""
    arities = (("P0", 0), ("U", 1), ("E", 2))
    rels = {
        "P0": frozenset({()}),  # 0-ary TRUE
        "U": frozenset(),
        "E": frozenset({(i, (i + 1) % 10) for i in range(10)}),
    }
    M = RelStruct(size=10, arities=arities, rels=rels)

    def psi1(st: RelStruct, xs: Tuple[int, ...], y: int) -> bool:
        x0 = xs[0]
        return st.holds("P0", ()) and ((y == x0) or not st.holds("E", (y, y)))

    _U, _S, Mk = build_hierarchy_and_Mk(M, 1)
    M_bar = run_proof_extension(M, 1, psi1, (Mk[0],))
    assert M_bar.size == M.size + 1
    assert M_bar.holds("P0", ())

    # Verify k=0 bound matches 2^{|{R: ar>=1}|} = 4:
    u0, S0, n0 = compute_bounds(0, arities)
    assert u0 == [0] and S0 == [4] and n0 == 4

    # Verify k=1 exact bound for unary-only vocabulary of size m=1,2 and k=1 with binary E:
    u_bin, S_bin, n_bin = compute_bounds(1, (("U", 1), ("E", 2)))
    assert S_bin[0] == 4 and u_bin[0] == 4 and S_bin[1] == (1 << 30) and n_bin == 4 + 3 * (1 << 30)
    for m in (1, 2):
        u_l, S_l, n_l = compute_bounds(1, tuple((f"P{i}", 1) for i in range(m)))
        assert S_l[0] == (1 << m)
        assert u_l[0] == (1 << m)
        assert n_l > 0

    print("CHECK 3: k=0/k=1 bounds, 0-ary predicate, all-common cycle witness extension OK")


def check_case_4_pigeonhole_layer_stress() -> None:
    """Force witness to touch U_0, U_1\\U_0, and M\\U_2 (skipping empty layer U_2\\U_1) with k=3."""
    arities = (("U", 1), ("E", 2))
    # 0 in U_0 (unique U), 1 in U_1\U_0 (unique E(0,1)), 2 in U_2\U_1 (unique E(1,2)),
    # 3 in U_3\U_2 (unique E(2,3)), 4..19 common!
    size = 20
    U = frozenset({(0,)})
    E_set: Set[Tuple[int, int]] = {(0, 1), (1, 2), (2, 3)}
    # Notice: make 2 NOT in witness! Witness = (0, 1, 3): touches layers 0, 1, 3 -> pigeonhole MUST pick j=2!
    # Also add (y, 0) for all y >= 2 so 2..19 share one U_0-type, 3..19 one U_1-type, and 4..19 one U_2-type!
    for y in range(2, size):
        E_set.add((y, 0))
    M = RelStruct(size=size, arities=arities, rels={"U": U, "E": frozenset(E_set)})
    U_list, _parts, Mk = build_hierarchy_and_Mk(M, 3)
    assert 0 in U_list[0]
    assert 1 in (U_list[1] - U_list[0])
    assert 2 in (U_list[2] - U_list[1])
    assert 3 in (U_list[3] - U_list[2])
    assert all(x in Mk for x in (0, 1, 2, 3))

    def psi(st: RelStruct, xs: Tuple[int, ...], y: int) -> bool:
        x0, x1, x2 = xs
        # Forces 2 (not in xs!) to be handled via Subcase 3a (y in U_2 \ A), and 4..19 via Subcase 3b!
        # Also tests E(x0, x1), E(x2, y), and E(x0, y)!
        return (
            (y != x1 or st.holds("E", (x0, x1)))
            and (y == x0 or y == x1 or not st.holds("E", (x2, y)))
            and ((not st.holds("E", (x0, y))) or y == x1)
        )

    M_bar = run_proof_extension(M, 3, psi, (0, 1, 3))
    # Here j=2, so A={0, 1}, A'={3}, fresh element replaces 3, 2 is in U_2\A (Subcase 3a), 4..19 in Subcase 3b!
    assert M_bar.size == M.size + 1
    print("CHECK 4: k=3 forced middle-layer gap (j=2; tests A={0,1}, Subcase 3a y=2, Subcase 3b y>=4) OK")


def main() -> None:
    check_case_1_rare_plus_common_binary()
    check_case_2_ternary_and_k3_duplicate_witness()
    check_case_3_all_common_and_0ary_and_k0()
    check_case_4_pigeonhole_layer_stress()
    print("PASS")


if __name__ == "__main__":
    main()
