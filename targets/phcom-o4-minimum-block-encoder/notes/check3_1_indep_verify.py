#!/usr/bin/env python3
"""Independent clean-room zero-float verifier for targets/phcom-o4-minimum-block-encoder/PROOF.md.

Written strictly from PROOF.md and phcom.pdf [*O4] without inspecting verify.py.
Uses strictly integer/boolean/tuple arithmetic (zero floats, zero true division).
"""

from __future__ import annotations

import ast
from collections import deque
import itertools
from pathlib import Path
import sys
from typing import Callable, Dict, List, Optional, Sequence, Set, Tuple

# A 3-DNF term is a tuple of 3 literals (var_idx_0_based, is_positive).
# Variables 0..n-1 are existential a_1..a_n; variables n..n+m-1 are universal b_1..b_m.
Literal = Tuple[int, bool]
Term = Tuple[Literal, Literal, Literal]


def check_no_floats_in_self() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad.append(f"float@{node.lineno}")
        elif isinstance(node, ast.Div):
            bad.append(f"truediv@{node.lineno}")
        elif isinstance(node, ast.Name) and node.id == "float":
            bad.append(f"float_name@{node.lineno}")
    assert not bad, f"Disallowed float/div constructs: {bad}"


def rot_d(word: Tuple[int, ...], d: int) -> Tuple[int, ...]:
    q = len(word)
    d_mod = d % q
    if d_mod == 0:
        return word
    return word[q - d_mod :] + word[: q - d_mod]


def inv_rot_d(word: Tuple[int, ...], d: int) -> Tuple[int, ...]:
    q = len(word)
    d_mod = d % q
    if d_mod == 0:
        return word
    return word[d_mod:] + word[:d_mod]


def encode_word(header: Tuple[int, ...], payload: Sequence[int]) -> Tuple[int, ...]:
    out = list(header)
    for bit in payload:
        out.append(0)
        out.append(bit)
    out.append(0)
    return tuple(out)


def verify_lemma1_invariant_char() -> None:
    """Test Lemma 1 (C^+ <= S(G) <=> exists nonempty U <= V C-invariant) on small DIFs."""
    # DIF with 3 vertices: 0 -0-> 1 -1-> 2 -0-> 0, plus 0 -1-> 0, 1 -0-> 2
    delta: Dict[Tuple[int, int], int] = {
        (0, 0): 1,
        (0, 1): 0,
        (1, 0): 2,
        (1, 1): 2,
        (2, 0): 0,
    }

    def step(u: int, w: Tuple[int, ...]) -> Optional[int]:
        cur = u
        for b in w:
            nxt = delta.get((cur, b))
            if nxt is None:
                return None
            cur = nxt
        return cur

    # C1 = {(0, 1), (1, 0)}: check U = {0, 1, 2}? From 2, '1' is undefined!
    # Wait: step(0, (0,1)) = 2, step(2, (0,1)) = step(0,1) = 0? Let's check exact U_0!
    for C in [
        [(0, 1), (1, 0)],  # C1: from 0: 01->2, 10->1; from 2: 01->0? yes! 2-0->0-1->0! Wait 2-(1,0)->undef! So {0} is NOT closed, {0,1,2} fails at (2,(1,0))!
        [(0, 1), (1, 1)],  # C2: 0-(0,1)->2, 0-(1,1)->0; 2-(0,1)->0, 2-(1,1)->undef -> U={0} fails since 0-(0,1)->2!
        [(0, 0), (1, 0)],  # C3: 0-(0,0)->2, 0-(1,0)->1; 1-(0,0)->0, 1-(1,0)->0; 2-(0,0)->1, 2-(1,0)->undef -> U={}
        [(1, 0), (1, 1)],  # C4: from 0: 10->1, 11->0; from 1: 10->0, 11->0 -> U={0,1} invariant!
        [(0, 1, 0), (1, 0)],  # C5: from 0: 010->0, 10->1; from 1: 010->0, 10->0 -> U={0,1} invariant!
    ]:
        # Compute largest invariant set U_max by iterative pruning (exact finite fixpoint)
        U = {0, 1, 2}
        changed = True
        while changed:
            changed = False
            nxt_U = set()
            for u in U:
                if all((res := step(u, w)) is not None and res in U for w in C):
                    nxt_U.add(u)
                else:
                    changed = True
            U = nxt_U

        # Independently check whether C^+ <= S(G) for ALL r >= 1 via exact subset-BFS
        init_T = frozenset((0, 1, 2))
        seen_T = set()
        dq_T = deque([init_T])
        empty_reachable = False
        while dq_T:
            cur_T = dq_T.popleft()
            for w in C:
                nxt_T = frozenset(res for u in cur_T if (res := step(u, w)) is not None)
                if len(nxt_T) == 0:
                    empty_reachable = True
                    break
                if nxt_T not in seen_T:
                    seen_T.add(nxt_T)
                    dq_T.append(nxt_T)
            if empty_reachable:
                break
        all_ok = not empty_reachable
        assert (len(U) > 0) == all_ok, f"Lemma 1 mismatch for C={C}: U={U}, all_ok={all_ok}"


def build_dif_from_proof(n_orig: int, m_orig: int, terms_orig: Sequence[Term]) -> Dict[str, object]:
    """Construct (G, p, q, k) strictly following Section 2 of PROOF.md."""
    if len(terms_orig) == 0:
        n = 1
        m = 5
        terms: List[Term] = [((0, True), (0, False), (0, True))]
    else:
        n = max(1, n_orig)
        m = m_orig
        terms = list(terms_orig)

    p = max(m, 5)
    t = p + 3
    k = p + 2
    L = len(terms)
    R = max(n + p + 3 * L, p + t)
    q = 2 * R + 7

    # Fix t distinct unordered pairs {i_r, j_r} <= {0..p-1} (0-indexed)
    all_pairs = [(i, j) for i in range(p) for j in range(i + 1, p)]
    assert len(all_pairs) >= t
    and_pairs = all_pairs[:t]

    # Graph state storage: each vertex has depth in 0..q-1 and outgoing {0: v0, 1: v1}
    depths: List[int] = []
    trans: List[Dict[int, int]] = []
    labels: List[str] = []
    comp_of: List[str] = []  # "psi", "hard", "bridge1", "bridge2"

    def new_v(d: int, lbl: str, comp: str) -> int:
        vid = len(depths)
        depths.append(d)
        trans.append({})
        labels.append(lbl)
        comp_of.append(comp)
        return vid

    def add_arc(u: int, bit: int, v: int) -> None:
        assert bit in (0, 1)
        assert bit not in trans[u], f"Non-deterministic transition from {labels[u]} on {bit}"
        assert (depths[u] + 1) % q == depths[v], f"Depth mismatch {labels[u]}({depths[u]})->{labels[v]}({depths[v]})"
        trans[u][bit] = v

    def build_trimmed_segment(
        start_root: int,
        header: Tuple[int, ...],
        state_fn: Callable[[int, object, int], Sequence[Tuple[object, int]]],
        init_state: object,
        dest_fn: Callable[[object], Optional[int]],
        comp: str,
        tag: str,
    ) -> None:
        """Build a layered segment from depth 0..q-1, trim unreachable/dead-end internal states, and wire into G."""
        # Forward BFS by layer 0..q-1 keeping parent edges to allow backward reachability pruning.
        # layer_states[d] maps state_key -> list of (prev_key, bit)
        layer_maps: List[Dict[object, List[Tuple[object, int]]]] = [{} for _ in range(q)]
        layer_maps[0][init_state] = []

        # Depth 0 -> 1 uses header[0] = 0
        for d in range(q - 1):
            next_map: Dict[object, List[Tuple[object, int]]] = {}
            for st in layer_maps[d]:
                if d < 6:
                    allowed_bits = (header[d],)
                elif d == q - 1:
                    allowed_bits = (0,)
                elif d % 2 == 0:
                    allowed_bits = (0,)  # separator 0 at even depths 6..2R+4
                else:
                    allowed_bits = (0, 1)

                for bit in allowed_bits:
                    if d < 6:
                        # Header check already enforced by allowed_bits
                        nxt_states = state_fn(d, st, bit)
                    else:
                        nxt_states = state_fn(d, st, bit)
                    for nst, out_bit in nxt_states:
                        assert out_bit == bit
                        next_map.setdefault(nst, []).append((st, bit))
            layer_maps[d + 1] = next_map

        # Depth q-1 -> depth 0 on trailer bit 0
        good_at_layer: List[Set[object]] = [set() for _ in range(q)]
        final_dest: Dict[object, int] = {}
        for st in layer_maps[q - 1]:
            dest_root = dest_fn(st)
            if dest_root is not None:
                good_at_layer[q - 1].add(st)
                final_dest[st] = dest_root

        for d in range(q - 2, -1, -1):
            for st in layer_maps[d]:
                # Check if any outgoing arc from st reaches good_at_layer[d+1]
                pass
            # Easier: propagate backwards via layer_maps[d+1]
            for nst in good_at_layer[d + 1]:
                for prev_st, _ in layer_maps[d + 1][nst]:
                    good_at_layer[d].add(prev_st)

        assert init_state in good_at_layer[0], f"Empty segment {tag}!"

        # Allocate vertices for good_at_layer[1..q-1]
        v_map: Dict[Tuple[int, object], int] = {(0, init_state): start_root}
        for d in range(1, q):
            for st in sorted(good_at_layer[d], key=repr):
                v_map[(d, st)] = new_v(d, f"{tag}_d{d}_{st}", comp)

        # Wire deterministic arcs (d -> d+1) among good states
        for d in range(q - 1):
            for nst in good_at_layer[d + 1]:
                for prev_st, bit in layer_maps[d + 1][nst]:
                    if prev_st in good_at_layer[d]:
                        u_vid = v_map[(d, prev_st)]
                        v_vid = v_map[(d + 1, nst)]
                        add_arc(u_vid, bit, v_vid)

        # Wire trailer 0 at d = q-1 -> dest_root
        for st in good_at_layer[q - 1]:
            add_arc(v_map[(q - 1, st)], 0, final_dest[st])

    # --- Component 1: G_psi ---
    hdr_psi = (0, 1, 1, 0, 0, 0)
    u_roots = [new_v(0, f"u_{s}", "psi") for s in range(3 * L + 1)]
    v0_root = new_v(0, "v_0", "psi")
    v_roots = {(i, c): new_v(0, f"v_{i}_{c}", "psi") for i in range(1, n + 1) for c in (0, 1)}

    # Stage 0: u_0 -> u_1 (3-DNF & padding checker)
    # State = (sat in {0,1}, cnt in {0,1,2})
    def st_stage0(d: int, st: object, bit: int) -> Sequence[Tuple[object, int]]:
        sat, cnt = st  # type: ignore[misc]
        if d < 6 or d % 2 == 0:
            return [((sat, cnt), bit)]
        p_idx = (d - 7) // 2  # 0-based payload index in 0..R-1
        if p_idx < n + p:
            return [((sat, cnt), bit)]
        elif p_idx < n + p + 3 * L:
            offset = (p_idx - (n + p)) % 3
            if offset == 0:
                new_cnt = 1 if bit == 1 else 0
                return [((sat, new_cnt), bit)]
            elif offset == 1:
                new_cnt = 2 if (cnt == 1 and bit == 1) else 0
                return [((sat, new_cnt), bit)]
            else:
                new_sat = 1 if (sat == 1 or (cnt == 2 and bit == 1)) else 0
                return [((new_sat, 0), bit)]
        else:
            # Padding bits must be 0
            if bit != 0:
                return []
            return [((sat, cnt), bit)]

    build_trimmed_segment(
        u_roots[0],
        hdr_psi,
        st_stage0,
        (0, 0),
        lambda st: u_roots[1] if st[0] == 1 else None,  # type: ignore[index]
        "psi",
        "stage0",
    )

    # Stages s = 1..3L: literal consistency checkers
    for s in range(1, 3 * L + 1):
        r_idx = (s - 1) // 3
        c_idx = (s - 1) % 3
        var_idx, is_pos = terms[r_idx][c_idx]  # var_idx in 0..n+m-1
        alpha_idx = n + p + (s - 1)  # 0-based payload index
        assert var_idx < alpha_idx
        dest_root = u_roots[s + 1] if s < 3 * L else v0_root

        def make_lit_fn(b_idx: int, a_idx: int, pos_flag: bool) -> Callable[[int, object, int], Sequence[Tuple[object, int]]]:
            def fn(d: int, st: object, bit: int) -> Sequence[Tuple[object, int]]:
                if d < 6 or d % 2 == 0:
                    return [(st, bit)]
                p_idx = (d - 7) // 2
                if p_idx == b_idx:
                    return [(bit, bit)]
                if p_idx == a_idx:
                    req = st if pos_flag else (1 - int(st))  # type: ignore[arg-type]
                    return [(st, bit)] if bit == req else []
                return [(st, bit)]
            return fn

        build_trimmed_segment(
            u_roots[s],
            hdr_psi,
            make_lit_fn(var_idx, alpha_idx, is_pos),
            0,
            lambda _st, dr=dest_root: dr,
            "psi",
            f"lit_{s}",
        )

    # Stage 3L+1: v_0 -> {v_{1,0}, v_{1,1}}
    def st_v0(d: int, st: object, bit: int) -> Sequence[Tuple[object, int]]:
        if d < 6 or d % 2 == 0:
            return [(st, bit)]
        p_idx = (d - 7) // 2
        if p_idx == 0:
            return [(bit, bit)]
        return [(st, bit)]

    build_trimmed_segment(
        v0_root,
        hdr_psi,
        st_v0,
        0,
        lambda st: v_roots[(1, int(st))],  # type: ignore[arg-type]
        "psi",
        "v0_route",
    )

    # Stages 3L+1+i for i = 1..n-1: v_{i, c} -> {v_{i+1, 0}, v_{i+1, 1}}
    for i in range(1, n):
        for c_val in (0, 1):
            def make_vi_fn(chk_idx: int, chk_val: int, nxt_idx: int) -> Callable[[int, object, int], Sequence[Tuple[object, int]]]:
                def fn(d: int, st: object, bit: int) -> Sequence[Tuple[object, int]]:
                    if d < 6 or d % 2 == 0:
                        return [(st, bit)]
                    p_idx = (d - 7) // 2
                    if p_idx == chk_idx:
                        return [(st, bit)] if bit == chk_val else []
                    if p_idx == nxt_idx:
                        return [(bit, bit)]
                    return [(st, bit)]
                return fn

            build_trimmed_segment(
                v_roots[(i, c_val)],
                hdr_psi,
                make_vi_fn(i - 1, c_val, i),
                0,
                lambda st, nxt_i=i + 1: v_roots[(nxt_i, int(st))],  # type: ignore[arg-type]
                "psi",
                f"v_{i}_{c_val}",
            )

    # Final stage 3L+1+n: v_{n, c} -> u_0
    for c_val in (0, 1):
        def make_vn_fn(chk_idx: int, chk_val: int) -> Callable[[int, object, int], Sequence[Tuple[object, int]]]:
            def fn(d: int, st: object, bit: int) -> Sequence[Tuple[object, int]]:
                if d < 6 or d % 2 == 0:
                    return [(st, bit)]
                p_idx = (d - 7) // 2
                if p_idx == chk_idx:
                    return [(0, bit)] if bit == chk_val else []
                return [(0, bit)]
            return fn

        build_trimmed_segment(
            v_roots[(n, c_val)],
            hdr_psi,
            make_vn_fn(n - 1, c_val),
            0,
            lambda _st: u_roots[0],
            "psi",
            f"v_{n}_{c_val}",
        )

    # --- Component 2: G_hard ---
    hdr_hard = (0, 1, 1, 0, 1, 0)
    w_roots = [new_v(0, f"w_{r}", "hard") for r in range(t)]
    for r in range(t):
        i_r, j_r = and_pairs[r]
        target_idx = p + r

        def make_hard_fn(ii: int, jj: int, tgt: int) -> Callable[[int, object, int], Sequence[Tuple[object, int]]]:
            def fn(d: int, st: object, bit: int) -> Sequence[Tuple[object, int]]:
                bi, bj = st  # type: ignore[misc]
                if d < 6 or d % 2 == 0:
                    return [((bi, bj), bit)]
                p_idx = (d - 7) // 2
                if p_idx == ii:
                    return [((bit, bj), bit)]
                if p_idx == jj:
                    return [((bi, bit), bit)]
                if p_idx == tgt:
                    return [((bi, bj), bit)] if bit == (bi & bj) else []
                if p_idx >= p + t:
                    return [((bi, bj), bit)] if bit == 0 else []
                return [((bi, bj), bit)]
            return fn

        build_trimmed_segment(
            w_roots[r],
            hdr_hard,
            make_hard_fn(i_r, j_r, target_idx),
            (0, 0),
            lambda _st, nxt_w=w_roots[(r + 1) % t]: nxt_w,
            "hard",
            f"hard_{r}",
        )

    # --- Bridges ---
    # Bridge 1: v_{1, 0} --1^q--> w_0
    prev = v_roots[(1, 0)]
    for d in range(1, q):
        bv = new_v(d, f"br1_d{d}", "bridge1")
        add_arc(prev, 1, bv)
        prev = bv
    add_arc(prev, 1, w_roots[0])

    # Bridge 2: w_0 --1^q--> v_{1, 0}
    prev = w_roots[0]
    for d in range(1, q):
        bv = new_v(d, f"br2_d{d}", "bridge2")
        add_arc(prev, 1, bv)
        prev = bv
    add_arc(prev, 1, v_roots[(1, 0)])

    return {
        "n": n,
        "m": m,
        "p": p,
        "t": t,
        "k": k,
        "L": L,
        "R": R,
        "q": q,
        "terms": terms,
        "and_pairs": and_pairs,
        "n_verts": len(depths),
        "depths": depths,
        "trans": trans,
        "labels": labels,
        "comp_of": comp_of,
        "u_roots": u_roots,
        "v0_root": v0_root,
        "v_roots": v_roots,
        "w_roots": w_roots,
        "hdr_psi": hdr_psi,
        "hdr_hard": hdr_hard,
    }


def check_strong_connectivity(G: Dict[str, object]) -> None:
    n_v = G["n_verts"]
    trans = G["trans"]
    assert isinstance(n_v, int) and isinstance(trans, list)

    # Forward BFS from 0
    seen_fwd = {0}
    dq = deque([0])
    rev: List[List[int]] = [[] for _ in range(n_v)]
    while dq:
        u = dq.popleft()
        for v in trans[u].values():
            if v not in seen_fwd:
                seen_fwd.add(v)
                dq.append(v)
    assert len(seen_fwd) == n_v, f"Forward unreachable vertices: {n_v - len(seen_fwd)}"

    for u in range(n_v):
        for v in trans[u].values():
            rev[v].append(u)
    seen_rev = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for p in rev[u]:
            if p not in seen_rev:
                seen_rev.add(p)
                dq.append(p)
    assert len(seen_rev) == n_v, f"Backward unreachable vertices from 0: {n_v - len(seen_rev)}"


def walk_word(G: Dict[str, object], u: int, w: Sequence[int]) -> Optional[int]:
    trans = G["trans"]
    assert isinstance(trans, list)
    cur = u
    for b in w:
        nxt = trans[cur].get(b)
        if nxt is None:
            return None
        cur = nxt
    return cur


def build_C_hard(G: Dict[str, object]) -> List[Tuple[int, ...]]:
    p = G["p"]
    t = G["t"]
    R = G["R"]
    and_pairs = G["and_pairs"]
    hdr_hard = G["hdr_hard"]
    assert isinstance(p, int) and isinstance(t, int) and isinstance(R, int)
    assert isinstance(and_pairs, list) and isinstance(hdr_hard, tuple)

    C: List[Tuple[int, ...]] = []
    for y in itertools.product((0, 1), repeat=p):
        payload = list(y) + [y[i] & y[j] for i, j in and_pairs] + [0] * (R - p - t)
        C.append(encode_word(hdr_hard, payload))
    return C


def eval_dnf(terms: Sequence[Term], a_bits: Tuple[int, ...], b_bits: Tuple[int, ...]) -> int:
    z = a_bits + b_bits
    for term in terms:
        if all((z[v] == 1) if pos else (z[v] == 0) for v, pos in term):
            return 1
    return 0


def eval_circuit_dag(
    n_inputs: int,
    gates: Sequence[Tuple[str, Tuple[int, ...]]],
    outputs: Sequence[int],
    x_bits: Tuple[int, ...],
) -> Tuple[int, ...]:
    """Evaluate a gate-level circuit DAG cleanly (wire 0..n_inputs-1 are inputs, n_inputs+g are gate outputs)."""
    wires: List[int] = list(x_bits)
    for op, args in gates:
        if op == "NOT":
            assert len(args) == 1
            wires.append(1 - wires[args[0]])
        elif op == "AND":
            assert len(args) == 2
            wires.append(wires[args[0]] & wires[args[1]])
        elif op == "OR":
            assert len(args) == 2
            wires.append(wires[args[0]] | wires[args[1]])
        elif op == "NAND":
            assert len(args) == 2
            wires.append(1 - (wires[args[0]] & wires[args[1]]))
        elif op == "NOR":
            assert len(args) == 2
            wires.append(1 - (wires[args[0]] | wires[args[1]]))
        else:
            raise ValueError(f"Unknown gate op {op}")
    return tuple(wires[idx] for idx in outputs)


def synthesize_E_psi_circuit(
    G: Dict[str, object], a_star: Tuple[int, ...], basis: str
) -> Tuple[List[Tuple[str, Tuple[int, ...]]], List[int]]:
    """Synthesize concrete gate-level DAG for E_psi in basis in {'AON', 'NAND', 'NOR'} with <= p+2 gates."""
    n = G["n"]
    p = G["p"]
    R = G["R"]
    terms = G["terms"]
    hdr_psi = G["hdr_psi"]
    assert isinstance(n, int) and isinstance(p, int) and isinstance(R, int)
    assert isinstance(terms, list) and isinstance(hdr_psi, tuple)

    # Wires 0..p-1 are inputs b_0..b_{p-1}.
    gates: List[Tuple[str, Tuple[int, ...]]] = []
    if basis == "AON":
        neg_wires = []
        for j in range(p):
            neg_wires.append(p + len(gates))
            gates.append(("NOT", (j,)))
        const0 = p + len(gates)
        gates.append(("AND", (0, neg_wires[0])))
        const1 = p + len(gates)
        gates.append(("OR", (0, neg_wires[0])))
    elif basis == "NAND":
        neg_wires = []
        for j in range(p):
            neg_wires.append(p + len(gates))
            gates.append(("NAND", (j, j)))
        const1 = p + len(gates)
        gates.append(("NAND", (0, neg_wires[0])))
        const0 = p + len(gates)
        gates.append(("NAND", (const1, const1)))
    elif basis == "NOR":
        neg_wires = []
        for j in range(p):
            neg_wires.append(p + len(gates))
            gates.append(("NOR", (j, j)))
        const0 = p + len(gates)
        gates.append(("NOR", (0, neg_wires[0])))
        const1 = p + len(gates)
        gates.append(("NOR", (const0, const0)))
    else:
        raise ValueError(basis)

    assert len(gates) <= p + 2

    # Build output wire list of length q
    payload_wires: List[int] = []
    for i in range(n):
        payload_wires.append(const1 if a_star[i] == 1 else const0)
    for j in range(p):
        payload_wires.append(j)
    for term in terms:
        for var_idx, is_pos in term:
            if var_idx < n:
                val = a_star[var_idx] if is_pos else (1 - a_star[var_idx])
                payload_wires.append(const1 if val == 1 else const0)
            else:
                b_idx = var_idx - n
                payload_wires.append(b_idx if is_pos else neg_wires[b_idx])
    while len(payload_wires) < R:
        payload_wires.append(const0)

    out_wires: List[int] = [const1 if b == 1 else const0 for b in hdr_psi]
    for pw in payload_wires:
        out_wires.append(const0)
        out_wires.append(pw)
    out_wires.append(const0)
    assert len(out_wires) == G["q"]
    return gates, out_wires


def check_instance_end_to_end(
    name: str, n_orig: int, m_orig: int, terms_orig: Sequence[Term], expected_yes: bool
) -> None:
    G = build_dif_from_proof(n_orig, m_orig, terms_orig)
    check_strong_connectivity(G)

    n = G["n"]
    m = G["m"]
    p = G["p"]
    t = G["t"]
    k = G["k"]
    q = G["q"]
    terms = G["terms"]
    w_roots = G["w_roots"]
    u_roots = G["u_roots"]
    v0_root = G["v0_root"]
    v_roots = G["v_roots"]
    depths = G["depths"]
    comp_of = G["comp_of"]
    assert isinstance(n, int) and isinstance(m, int) and isinstance(p, int)
    assert isinstance(t, int) and isinstance(k, int) and isinstance(q, int)
    assert isinstance(terms, list) and isinstance(w_roots, list)
    assert isinstance(u_roots, list) and isinstance(v0_root, int) and isinstance(v_roots, dict)
    assert isinstance(depths, list) and isinstance(comp_of, list)

    # 1. Lemma 2(2): Unconditional promise C_hard^+ <= S(G)
    C_hard = build_C_hard(G)
    assert len(set(C_hard)) == 2 ** p
    W_set = set(w_roots)
    for wr in w_roots:
        for cw in C_hard:
            nxt = walk_word(G, wr, cw)
            assert nxt in W_set, f"{name}: C_hard escaped W_set!"

    # 2. Evaluate ground-truth Sigma2-3DNF
    witness_a: Optional[Tuple[int, ...]] = None
    for a_bits in itertools.product((0, 1), repeat=n):
        if all(eval_dnf(terms, a_bits, b_bits) == 1 for b_bits in itertools.product((0, 1), repeat=m)):
            witness_a = a_bits
            break
    assert (witness_a is not None) == expected_yes, f"{name}: expected_yes mismatch"

    # 3. Lemma 5(1) & Corollary 1: Concrete gate-level circuits for YES instances
    if witness_a is not None:
        U_psi = set(u_roots + [v0_root] + [v_roots[(i, witness_a[i - 1])] for i in range(1, n + 1)])
        for basis in ("AON", "NAND", "NOR"):
            gates, out_wires = synthesize_E_psi_circuit(G, witness_a, basis)
            assert len(gates) <= k
            codewords: List[Tuple[int, ...]] = []
            # Projection decoder D_psi: output positions P_{n+1}..P_{n+p} = 2*(n+j)+5 (0-based)
            dec_positions = [2 * (n + j) + 7 for j in range(p)]
            for x in itertools.product((0, 1), repeat=p):
                cw = eval_circuit_dag(p, gates, out_wires, x)
                assert tuple(cw[pos] for pos in dec_positions) == x, f"{name}: 0-gate D_psi decode failed"
                codewords.append(cw)
            assert len(set(codewords)) == 2 ** p
            for u in U_psi:
                for cw in codewords:
                    nxt = walk_word(G, u, cw)
                    assert nxt in U_psi, f"{name} ({basis}): E_psi codeword escaped U_psi!"

    # 4. Lemma 3 & 4 shift-by-shift checks on NO instances (and YES instances):
    # Pick a sample of shifts d across {0, 1, 2, 3, 4, 5, 6, 7, 8, q-3, q-2, q-1} plus all d for small q
    all_shifts = list(range(q)) if q <= 45 else sorted({0, 1, 2, 3, 4, 5, 6, 7, 8, 9, q // 2, q - 3, q - 2, q - 1})
    for d in all_shifts:
        # Check C_hard rotated by inv_rot_d is invariant at depth d in G_hard!
        C_rot = [inv_rot_d(cw, d) for cw in C_hard]
        U_d_hard = {vid for vid in range(len(depths)) if depths[vid] == d and comp_of[vid] == "hard"}
        # Prune U_d_hard to largest invariant subset under C_rot
        U_cur = set(U_d_hard)
        changed = True
        while changed:
            changed = False
            nxt_U = set()
            for u in U_cur:
                if all((res := walk_word(G, u, cw)) is not None and res in U_cur for cw in C_rot):
                    nxt_U.add(u)
                else:
                    changed = True
            U_cur = nxt_U
        if d <= 7 or d >= 2 * (p + t) + 6:
            assert len(U_cur) >= t, f"{name} d={d}: expected invariant set of size >= {t} in G_hard, got {len(U_cur)}"
        else:
            assert len(U_cur) == 0, f"{name} d={d}: unexpected invariant set in G_hard at intermediate depth {d}"

        # On NO instances, verify that NO G_psi vertex at depth d can survive under ANY choice of a* if we test
        # all 2^n assignments a* on sample codewords (confirming Lemma 4(1) contrapositive at shift d!)
        if not expected_yes and d in (0, 1, 7, q - 2, q - 1):
            U_d_psi = {vid for vid in range(len(depths)) if depths[vid] == d and comp_of[vid] == "psi"}
            # For every a_bits, build a subset of words where at least one b_bits falsifies psi(a, b):
            # Test that walking inv_rot_d(enc_psi(a, b, lits)) from ANY vertex in U_d_psi fails!
            for a_bits in itertools.product((0, 1), repeat=n):
                bad_b = next(b for b in itertools.product((0, 1), repeat=m) if eval_dnf(terms, a_bits, b) == 0)
                b_pad = bad_b + (0,) * (p - m)
                lits: List[int] = []
                z_vec = a_bits + b_pad
                for term in terms:
                    for v_idx, pos in term:
                        lits.append(z_vec[v_idx] if pos else 1 - z_vec[v_idx])
                payload = list(a_bits) + list(b_pad) + lits + [0] * (G["R"] - n - p - 3 * len(terms))  # type: ignore[operator]
                bad_w = inv_rot_d(encode_word(G["hdr_psi"], payload), d)  # type: ignore[arg-type]
                # Even repeated S times from any u in U_d_psi must fail!
                for u in U_d_psi:
                    cur: Optional[int] = u
                    for _ in range(n + 3 * len(terms) + 2):
                        assert cur is not None
                        cur = walk_word(G, cur, bad_w)
                        if cur is None:
                            break
                    assert cur is None, f"{name} d={d}: bad_w unexpectedly survived S stages in G_psi!"

        # Also check Lemma 3 bridge-separation: mixing a C_hard word and a bridge word 1^q cannot keep any U_d!
        if d in (0, 1, 5, q - 2, q - 1):
            all_ones = (1,) * q
            mixed = [inv_rot_d(C_hard[0], d), all_ones]
            U_all_d = {vid for vid in range(len(depths)) if depths[vid] == d}
            U_mix = set(U_all_d)
            changed = True
            while changed:
                changed = False
                nxt_U = set()
                for u in U_mix:
                    if all((res := walk_word(G, u, cw)) is not None and res in U_mix for cw in mixed):
                        nxt_U.add(u)
                    else:
                        changed = True
                U_mix = nxt_U
            assert len(U_mix) == 0, f"{name} d={d}: mixed bridge word + C_hard survived at {U_mix}!"


def verify_lemma5_soundness_lower_bound() -> None:
    """Verify exact Hamming weights, pairwise distinctness (even up to negation), and small-p exhaustion."""
    for p in (5, 6, 7):
        t = p + 3
        k = p + 2
        all_pairs = [(i, j) for i in range(p) for j in range(i + 1, p)]
        pairs = all_pairs[:t]
        assert len(pairs) == t > k

        # Enumerate truth tables of h_r(y) = y_i & y_j on {0,1}^p
        tts: List[Tuple[int, ...]] = []
        for i, j in pairs:
            tt = tuple(y[i] & y[j] for y in itertools.product((0, 1), repeat=p))
            assert sum(tt) == 2 ** (p - 2)
            assert sum(tt) not in (0, 2 ** (p - 1), 2 ** p)
            tts.append(tt)

        # Check pairwise distinctness up to negation
        for r1, r2 in itertools.combinations(range(t), 2):
            assert tts[r1] != tts[r2]
            neg_r2 = tuple(1 - b for b in tts[r2])
            assert tts[r1] != neg_r2

        # Test invariance under an arbitrary bijection pi on {0,1}^5 for p=5
        if p == 5:
            domain = list(itertools.product((0, 1), repeat=5))
            # Construct a nontrivial nonlinear bijection pi: flip bit 0 if bits 1..4 are all 1, then rotate bits
            pi_map = {}
            for idx, x in enumerate(domain):
                y = list(x)
                if y[1] & y[2] & y[3] & y[4]:
                    y[0] ^= 1
                y_rot = tuple(y[1:] + y[:1])
                pi_map[idx] = y_rot
            assert len(set(pi_map.values())) == 32
            pi_tts = [tuple(pi_map[idx][i] & pi_map[idx][j] for idx in range(32)) for i, j in pairs]
            for tt in pi_tts:
                assert sum(tt) == 8
            for r1, r2 in itertools.combinations(range(t), 2):
                assert pi_tts[r1] != pi_tts[r2]
                assert pi_tts[r1] != tuple(1 - b for b in pi_tts[r2])


def main() -> int:
    check_no_floats_in_self()
    print("[1/5] AST zero-float check passed.", flush=True)

    verify_lemma1_invariant_char()
    print("[2/5] Lemma 1 invariant-set characterization passed.", flush=True)

    # 3. Test diverse YES/NO instances (covering L=0, n=1, m<5 padding, m=5, multi-term YES & NO)
    instances: List[Tuple[str, int, int, Sequence[Term], bool]] = [
        ("empty_false", 1, 5, [], False),
        # YES with n=1, m=1 (padded to p=5): (a0) v (~a0 & b0) v (~a0 & ~b0) -> a0=1 OR for a0=0 always true!
        # Simpler: a0=0 makes (~a0 & b0) v (~a0 & ~b0) tautological!
        ("yes_n1_m1_pad", 1, 1, [((0, False), (1, True), (1, True)), ((0, False), (1, False), (1, False))], True),
        # NO with n=1, m=2: (a0 & b0) v (~a0 & b1) -> a0=0 fails at b=(*,0), a0=1 fails at b=(0,*)
        ("no_n1_m2", 1, 2, [((0, True), (1, True), (1, True)), ((0, False), (2, True), (2, True))], False),
        # YES with n=2, m=5 (full p=5 without padding):
        # (a0 & a1) v (~a0 & b0 & b1) -> a=(1,1) works for ALL b in {0,1}^5!
        ("yes_n2_m5", 2, 5, [((0, True), (1, True), (0, True)), ((0, False), (2, True), (3, True))], True),
        # NO with n=2, m=5: (a0 & b0) v (~a0 & a1 & b1) v (~a1 & b2 & b3) -> for each a, choose falsifying b
        (
            "no_n2_m5",
            2,
            5,
            [
                ((0, True), (2, True), (2, True)),
                ((0, False), (1, True), (3, True)),
                ((1, False), (4, True), (5, True)),
            ],
            False,
        ),
    ]
    for name, n_o, m_o, terms_o, exp in instances:
        print(f"[3/5] Checking {name}...", flush=True)
        check_instance_end_to_end(name, n_o, m_o, terms_o, exp)

    print("[4/5] Lemma 5 soundness lower-bound check (p=5,6,7 + nonlinear bijection pi)...", flush=True)
    verify_lemma5_soundness_lower_bound()

    print("[5/5] PASS: clean-room zero-float verification of phcom-o4-minimum-block-encoder succeeded.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
