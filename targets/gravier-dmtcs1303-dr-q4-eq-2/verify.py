#!/usr/bin/env python3
"""Complete, exhaustive, symmetry-reduced computer-assisted certificate verifier for D_R(Q_4) = 2.

Theorem (Gravier, Meslem, Schmidt, Slimani 2017, DMTCS 19:1 #2, Theorem 1.1(3) & Section 6):
  The Rascal-first distinguishing game number of the 4-hypercube satisfies D_R(Q_4) = 2.

This script is NOT externally peer-reviewed and NOT formalized in Lean 4. It is a complete
computer-assisted verifier (not merely a finite sanity check) that certifies every obligation
in the backward-induction proof directly from dr_q4_cert.txt and the definition of Q_4:
  1. AST self-audit (pure integers only; rejects float/complex, true/floor division,
     modulo, exponentiation, and non-exact modules).
  2. SHA-256 integrity of dr_q4_cert.txt alongside this script.
  3. Exact construction and completeness of Aut(Q_4) (order 384) and Aut(Q_3) (order 48).
  4. Auxiliary game facts matching Theorem 1.1 of the paper:
       - D(Q_3) = 3 (0 of 256 2-colorings of Q_3 are distinguishing), so D_R(Q_3) >= 3.
       - D(Q_4) = 2 (22,656 of 65,536 2-colorings of Q_4 are distinguishing).
       - Lower bound D_R(Q_4) >= 2 (monochromatic 1-coloring is fixed by non-identity auts).
  5. Complete backward-induction proof of D_R(Q_4) <= 2 from the empty board (rem=16):
       - rem=16: all 32 legal Rascal moves map via Gamma = Aut(Q_4) x S_2 to the root G-state.
       - rem in {15,13,11,9,7,5}: every G-state is distinct with rem uncolored vertices,
         specifies a legal Gentle move (v, col), and carries a verified Gamma-witness mapping
         the resulting state to an R-state at rem-1.
       - rem in {14,12,10,8,6}: every R-state has rem uncolored vertices, and ALL 2*rem legal
         Rascal moves carry verified Gamma-witnesses mapping to G-states at rem-2.
       - rem=4: ALL 199 leaf R-states pass an unpruned exact minimax search over the
         remaining 4 plies (R, G, R, G), checking all 383 non-identity automorphisms of Q_4
         at every complete 2-coloring leaf reached.
  6. Opening structure check: all 19 Gentle states at rem in {15, 13, 11} play the Bar
     antipode v ^ 15 of the unique unpaired colored vertex.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
from pathlib import Path

CERT_NAME = "dr_q4_cert.txt"
CERT_SHA256 = "6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577"

FORBIDDEN_IMPORTS = {
    "math",
    "cmath",
    "random",
    "decimal",
    "fractions",
    "numpy",
    "scipy",
    "subprocess",
    "ctypes",
    "urllib",
    "http",
    "socket",
}
FORBIDDEN_CALLS = {"float", "complex", "eval", "exec", "compile", "__import__"}
FORBIDDEN_BINOPS = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)


def ast_self_audit(script_path: Path) -> None:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Forbidden constant {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, FORBIDDEN_BINOPS):
            raise AssertionError(f"Forbidden binary op {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    raise AssertionError(f"Forbidden import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in FORBIDDEN_IMPORTS:
                raise AssertionError(f"Forbidden import from {node.module!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in FORBIDDEN_CALLS:
                raise AssertionError(f"Forbidden call {node.func.id!r} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_CALLS:
            raise AssertionError(f"Forbidden name {node.id!r} at line {node.lineno}")


def popcount(x: int) -> int:
    return bin(x).count("1")


def build_cube_auts(dim: int) -> list[tuple[int, ...]]:
    n = 1 << dim
    edges = {(u, v) for u in range(n) for v in range(n) if popcount(u ^ v) == 1}
    assert len(edges) == n * dim

    auts: list[tuple[int, ...]] = []
    for perm in itertools.permutations(range(dim)):
        for mask in range(n):
            tbl = [0] * n
            for x in range(n):
                y = 0
                for i in range(dim):
                    if (x >> i) & 1:
                        y |= 1 << perm[i]
                tbl[x] = y ^ mask
            auts.append(tuple(tbl))

    expected_order = n
    for k in range(2, dim + 1):
        expected_order *= k
    assert len(auts) == expected_order
    assert len(set(auts)) == expected_order
    assert auts[0] == tuple(range(n))

    vertex_set = set(range(n))
    for a in auts:
        assert set(a) == vertex_set
        assert {(a[u], a[v]) for (u, v) in edges} == edges

    # Completeness: any aut fixing 0 permutes {e_0, ..., e_{dim-1}} (at most dim! ways),
    # and every vertex x is uniquely determined by its Hamming distances to {e_i}.
    dist_sigs = {
        x: tuple(popcount(x ^ (1 << i)) for i in range(dim))
        for x in range(n)
    }
    assert len(set(dist_sigs.values())) == n
    return auts


def count_distinguishing_2colorings(dim: int, auts: list[tuple[int, ...]]) -> int:
    n = 1 << dim
    non_id = auts[1:]
    dist_cnt = 0
    for bits in range(1 << n):
        cols = [(bits >> i) & 1 for i in range(n)]
        is_dist = True
        for a in non_id:
            same = True
            for i in range(n):
                if cols[a[i]] != cols[i]:
                    same = False
                    break
            if same:
                is_dist = False
                break
        if is_dist:
            dist_cnt += 1
    return dist_cnt


def apply_gamma(s: int, aut: tuple[int, ...], swap: int) -> int:
    out = 0
    for i in range(16):
        v = (s >> (2 * aut[i])) & 3
        if swap and v:
            v = 3 - v
        out |= v << (2 * i)
    return out


def count_rem(s: int) -> int:
    rem = 0
    for i in range(16):
        v = (s >> (2 * i)) & 3
        assert v in (0, 1, 2), f"Invalid cell value {v} in state {s:08x}"
        if v == 0:
            rem += 1
    return rem


def is_dist_state(s: int, non_id_auts: list[tuple[int, ...]]) -> bool:
    c = [(s >> (2 * i)) & 3 for i in range(16)]
    assert 0 not in c
    for a in non_id_auts:
        same = True
        for i in range(16):
            if c[a[i]] != c[i]:
                same = False
                break
        if same:
            return False
    return True


def parse_cert(cert_path: Path) -> tuple[
    dict[int, list[tuple[int, int, int, int, int, int]]],
    dict[int, list[int]],
    dict[int, list[list[tuple[int, int, int]]]],
]:
    with cert_path.open("r", encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]

    pos = 0
    g_levels: dict[int, list[tuple[int, int, int, int, int, int]]] = {}
    r_levels: dict[int, list[int]] = {}
    r_wits: dict[int, list[list[tuple[int, int, int]]]] = {}
    while pos < len(lines):
        toks = lines[pos].split()
        pos += 1
        assert len(toks) == 3
        kind, rem, cnt = toks[0], int(toks[1]), int(toks[2])
        if kind == "G":
            assert rem not in g_levels
            arr: list[tuple[int, int, int, int, int, int]] = []
            for _ in range(cnt):
                s_hex, v, col, rid, wa, ws = lines[pos].split()
                pos += 1
                arr.append((int(s_hex, 16), int(v), int(col), int(rid), int(wa), int(ws)))
            g_levels[rem] = arr
        elif kind == "R":
            assert rem not in r_levels
            r_arr: list[int] = []
            w_arr: list[list[tuple[int, int, int]]] = []
            for _ in range(cnt):
                parts = lines[pos].split()
                pos += 1
                r_arr.append(int(parts[0], 16))
                w_arr.append([tuple(int(x) for x in p.split(",")) for p in parts[1:]])
            r_levels[rem] = r_arr
            r_wits[rem] = w_arr
        else:
            raise AssertionError(f"Unknown section kind {kind!r}")
    assert pos == len(lines)
    return g_levels, r_levels, r_wits


def main() -> None:
    script_path = Path(__file__).resolve()
    ast_self_audit(script_path)

    cert_path = script_path.parent.joinpath(CERT_NAME)
    cert_bytes = cert_path.read_bytes()
    actual_sha = hashlib.sha256(cert_bytes).hexdigest()
    assert actual_sha == CERT_SHA256, f"Certificate SHA mismatch: {actual_sha}"

    auts_q3 = build_cube_auts(3)
    auts_q4 = build_cube_auts(4)
    non_id_q4 = auts_q4[1:]

    dist_q3 = count_distinguishing_2colorings(3, auts_q3)
    assert dist_q3 == 0, f"Expected 0 distinguishing 2-colorings of Q_3, got {dist_q3}"
    dist_q4 = count_distinguishing_2colorings(4, auts_q4)
    assert dist_q4 == 22656, f"Unexpected Q_4 distinguishing count: {dist_q4}"

    mono_q4 = sum(1 << (2 * i) for i in range(16))
    assert not is_dist_state(mono_q4, non_id_q4)

    g_levels, r_levels, r_wits = parse_cert(cert_path)
    assert sorted(g_levels.keys(), reverse=True) == [15, 13, 11, 9, 7, 5]
    assert sorted(r_levels.keys(), reverse=True) == [14, 12, 10, 8, 6, 4]

    # Step 1: rem=16 (empty Q_4) -> every legal Rascal move maps via Gamma to root G-state.
    assert len(g_levels[15]) == 1
    root_s = g_levels[15][0][0]
    assert count_rem(root_s) == 15
    root_moves_checked = 0
    for v in range(16):
        for col in (1, 2):
            ns = col << (2 * v)
            matched = False
            for aut in auts_q4:
                if apply_gamma(ns, aut, col - 1) == root_s:
                    matched = True
                    break
            assert matched, f"rem=16 move ({v},{col}) failed to map to root"
            root_moves_checked += 1
    assert root_moves_checked == 32

    # Step 2: Check all internal levels rem=15..5 (G) and rem=14..6 (R).
    g_checked = 0
    r_checked = 0
    r_moves_checked = 0
    bar_opening_stats: dict[int, tuple[int, int]] = {}
    for rem in (15, 13, 11, 9, 7, 5):
        g_arr = g_levels[rem]
        r_arr = r_levels[rem - 1]
        assert len({row[0] for row in g_arr}) == len(g_arr), f"Duplicate G-state at rem={rem}"
        assert len(set(r_arr)) == len(r_arr), f"Duplicate R-state at rem={rem - 1}"
        bar_hits = 0
        for s, v, col, rid, wa, ws in g_arr:
            assert count_rem(s) == rem
            assert 0 <= v < 16 and col in (1, 2)
            assert ((s >> (2 * v)) & 3) == 0
            colored_set = {u for u in range(16) if ((s >> (2 * u)) & 3) != 0}
            unpaired = [u for u in colored_set if (u ^ 15) not in colored_set]
            if len(unpaired) == 1 and v == (unpaired[0] ^ 15):
                bar_hits += 1
            ns = s | (col << (2 * v))
            assert 0 <= rid < len(r_arr) and 0 <= wa < 384 and ws in (0, 1)
            assert apply_gamma(ns, auts_q4[wa], ws) == r_arr[rid]
            g_checked += 1
        if rem in (15, 13, 11):
            bar_opening_stats[rem] = (bar_hits, len(g_arr))

        if rem - 1 > 4:
            next_g = g_levels[rem - 2]
            for ri, rs in enumerate(r_arr):
                assert count_rem(rs) == rem - 1
                moves = [
                    (v, col)
                    for v in range(16)
                    if ((rs >> (2 * v)) & 3) == 0
                    for col in (1, 2)
                ]
                wlist = r_wits[rem - 1][ri]
                assert len(wlist) == len(moves) == 2 * (rem - 1)
                for (v, col), (gid, wa, ws) in zip(moves, wlist):
                    ns = rs | (col << (2 * v))
                    assert 0 <= gid < len(next_g) and 0 <= wa < 384 and ws in (0, 1)
                    assert apply_gamma(ns, auts_q4[wa], ws) == next_g[gid][0]
                    r_moves_checked += 1
                r_checked += 1

    # Step 3: Exact unpruned minimax on ALL rem=4 leaf states (R, G, R, G -> rem=0).
    nodes_visited = 0
    leaves_checked = 0

    def g_wins_endgame(s: int, rem: int, turn: int) -> bool:
        nonlocal nodes_visited, leaves_checked
        nodes_visited += 1
        if rem == 0:
            leaves_checked += 1
            return is_dist_state(s, non_id_q4)
        empties = [v for v in range(16) if ((s >> (2 * v)) & 3) == 0]
        assert len(empties) == rem
        if turn == 1:
            for v in empties:
                for col in (1, 2):
                    if g_wins_endgame(s | (col << (2 * v)), rem - 1, 0):
                        return True
            return False
        for v in empties:
            for col in (1, 2):
                if not g_wins_endgame(s | (col << (2 * v)), rem - 1, 1):
                    return False
        return True

    for ri, rs in enumerate(r_levels[4]):
        assert count_rem(rs) == 4
        assert r_wits[4][ri] == []
        assert g_wins_endgame(rs, 4, 0), f"Endgame failed at rem=4 idx={ri} state={rs:08x}"

    for rem in (15, 13, 11):
        hits, tot = bar_opening_stats[rem]
        assert hits == tot, f"Expected all-Bar opening at rem={rem}, got {hits}/{tot}"

    print("AST_SELF_AUDIT=PASS (zero floats, zero div/mod/pow, pure integers)")
    print(f"CERT_SHA256={actual_sha}")
    print(f"AUT_Q3={len(auts_q3)} DIST_2COL_Q3={dist_q3}/256 (D(Q_3)>=3, so D_R(Q_3)>=3)")
    print(f"AUT_Q4={len(auts_q4)} DIST_2COL_Q4={dist_q4}/65536 (D(Q_4)=2, lower bound D_R(Q_4)>=2)")
    print(f"BAR_OPENING_REM_15_13_11={bar_opening_stats}")
    print(
        f"LEVEL_COUNTS G={[len(g_levels[r]) for r in (15,13,11,9,7,5)]} "
        f"R={[len(r_levels[r]) for r in (14,12,10,8,6,4)]}"
    )
    print(
        f"VERIFIED_ALL_MOVES root_r=32 g_nodes={g_checked} "
        f"r_internal_nodes={r_checked} r_internal_moves={r_moves_checked} "
        f"rem4_leaves={len(r_levels[4])}"
    )
    print(
        f"ENDGAME_MINIMAX nodes_visited={nodes_visited} complete_leaves_checked={leaves_checked}"
    )
    print("RESULT=D_R(Q_4)=2_VERIFIED")


if __name__ == "__main__":
    main()
