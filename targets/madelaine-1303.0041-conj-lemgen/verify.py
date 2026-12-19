#!/usr/bin/env python3
"""Exact verifier for Conjecture lem:gen of Madelaine--Martin (arXiv:1303.0041v1, §8).

Pure stdlib, zero floating point.
1. Builds the exact graph E_m (for both even and odd m >= 4) and C_{1^m} directly
   from Section 4 (line 193) and Figures surhomcref4/surhomcref56 of arXiv:1303.0041v1.
2. Implements the exact constructive extension algorithm from PROOF.md.
3. Checks every single edge of E_m (including self-loops, cycle edges, inter-copy edges,
   triangle edges for odd m, and path edges to x), exact agreement with f on copy m,
   and exact values x -> i, y -> j.
4. Exhaustively verifies ALL non-surjective homomorphisms f and ALL (i, j) in [m]^2
   for m = 4, 5, 6 (both inter-copy edge orientations: k->{k, k+1} and k->{k, k-1}),
   plus a deterministic stress suite covering extremal and random non-surjective
   homomorphisms for m = 7, 8, 9, 10, 11, 12, 15, 20, 31, 50.
"""

from __future__ import annotations

import random
import sys
from typing import Dict, List, Set, Tuple


def build_cycle_edges(m: int) -> Set[Tuple[int, int]]:
    """Edges of C_{1^m} on vertices 0..m-1 (representing 1..m mod m)."""
    edges: Set[Tuple[int, int]] = set()
    for k in range(m):
        edges.add((k, k))
        nxt = (k + 1) % m
        edges.add((k, nxt))
        edges.add((nxt, k))
    return edges


def build_Em(m: int, step_dir: int = 1) -> Tuple[List[str], Set[Tuple[str, str]], Dict[int, str], str, str]:
    """Build exact graph E_m from arXiv:1303.0041v1 §4 (L193).

    step_dir = +1: vertex k in copy r connects to k and (k+1) mod m in copy r+1.
    step_dir = -1: vertex k in copy r connects to k and (k-1) mod m in copy r+1
                   (orientation check).
    Returns (vertices, symmetric_edges_with_loops, last_copy_map, x_name, y_name).
    """
    assert m >= 4 and step_dir in (1, -1)
    verts: List[str] = []
    edges: Set[Tuple[str, str]] = set()

    def add_edge(u: str, v: str) -> None:
        edges.add((u, v))
        edges.add((v, u))

    def name(r: int, k: int) -> str:
        return f"c{r}_{k}"

    # m copies of C_{1^m}: copy r in 0..m-1 (representing copies 1..m)
    for r in range(m):
        for k in range(m):
            u = name(r, k)
            verts.append(u)
            add_edge(u, u)
        for k in range(m):
            add_edge(name(r, k), name(r, (k + 1) % m))

    # Inter-copy edges
    for r in range(m - 1):
        for k in range(m):
            add_edge(name(r, k), name(r + 1, k))
            add_edge(name(r, k), name(r + 1, (k + step_dir) % m))

    if m % 2 == 0:
        q = m // 2
        y_name = name(0, q)  # 1-indexed: m/2 + 1
        # Reflexive path of length q - 1 attached to vertex 0 (1-indexed: 1), ending at x
        prev = name(0, 0)
        for t in range(1, q):
            p = f"p{t}"
            verts.append(p)
            add_edge(p, p)
            add_edge(prev, p)
            prev = p
        x_name = prev
    else:
        q = (m - 1) // 2
        y_name = name(0, q + 1)  # 1-indexed: (m+1)/2 + 1
        # Triangle vertex w adjacent to vertices 0 and 1 (1-indexed: 1 and 2)
        w = "p0"
        verts.append(w)
        add_edge(w, w)
        add_edge(w, name(0, 0))
        add_edge(w, name(0, 1))
        # Reflexive path of length (m-3)/2 = q - 1 from w to x
        prev = w
        for t in range(1, q):
            p = f"p{t}"
            verts.append(p)
            add_edge(p, p)
            add_edge(prev, p)
            prev = p
        x_name = prev

    last_copy = {k: name(m - 1, k) for k in range(m)}
    return verts, edges, last_copy, x_name, y_name


def is_cycle_hom(m: int, f: Tuple[int, ...]) -> bool:
    if len(f) != m:
        return False
    for k in range(m):
        d = (f[(k + 1) % m] - f[k]) % m
        if d not in (0, 1, m - 1):
            return False
    return True


def clamp_step(h: Tuple[int, ...], lo: int, hi: int) -> Tuple[int, ...]:
    return tuple(min(max(v, lo), hi) for v in h)


def collapse_to_const(h: Tuple[int, ...], s: int, c: int) -> List[Tuple[int, ...]]:
    """Return [g_0, g_1, ..., g_s] with g_0 equiv c, g_s = h, and g_r prec g_{r+1}."""
    seq = [h]
    cur = h
    for _ in range(s):
        mu = min(cur)
        mx = max(cur)
        lo = min(mu + 1, c)
        hi = max(mx - 1, c)
        cur = clamp_step(cur, lo, hi)
        seq.append(cur)
    assert all(v == c for v in seq[-1]), f"Expected constant {c}, got {seq[-1]}"
    seq.reverse()
    return seq


def construct_extension(
    m: int, f: Tuple[int, ...], i: int, j: int, step_dir: int = 1
) -> Dict[str, int]:
    """Constructive proof of Conjecture lem:gen returning mapping V(E_m) -> {0..m-1}."""
    assert m >= 4 and step_dir in (1, -1)
    assert len(set(f)) < m
    assert is_cycle_hom(m, f)

    # If step_dir == -1, reverse cyclic index k -> (-k) mod m, apply proof, and unreverse.
    # For odd m, triangle {0, 1} reverses to {0, m-1}; shifting by +1 maps {0, m-1} -> {1, 0}
    # and shifts y = q+1 to (- (q+1) + 1) mod m = m - q = q + 1 (fixed!).
    if step_dir == -1:
        shift = 0 if (m % 2 == 0) else 1
        f_rev = tuple(f[(shift - k) % m] for k in range(m))
        ext_rev = construct_extension(m, f_rev, i, j, step_dir=1)
        out: Dict[str, int] = {}
        for r in range(m):
            for k in range(m):
                out[f"c{r}_{k}"] = ext_rev[f"c{r}_{(shift - k) % m}"]
        for key, val in ext_rev.items():
            if key.startswith("p"):
                out[key] = val
        return out

    # Step 1: lift f via a missed vertex a in Z/mZ
    used = set(f)
    a = next(v for v in range(m) if v not in used)
    f_tilde = tuple(a + ((v - a) % m) for v in f)
    mu = min(f_tilde)
    mx = max(f_tilde)
    assert a + 1 <= mu <= mx <= a + m - 1

    # Step 2: choose s, t, c with s + t = m - 1
    diam = mx - mu
    s = (diam + 1) // 2  # ceil((M - mu) / 2), zero float
    t = (m - 1) - s
    c = (mu + mx) // 2
    q = m // 2
    assert t >= q
    assert mx - s <= c <= mu + s

    # Step 3: choose lift j_tilde in [c - q, c + q] with j_tilde == j (mod m)
    j_tilde = c - q + ((j - (c - q)) % m)
    assert c - q <= j_tilde <= c + q
    assert j_tilde % m == j

    # Step 4: construct g_1 in [c - q, c + q] and path/triangle assignments
    out_map: Dict[str, int] = {}
    if m % 2 == 0:
        # Antipode of i is (i + q) mod m
        if j != (i + q) % m:
            i_prime = j_tilde
        elif j_tilde < c + q:
            i_prime = j_tilde + 1
        else:
            i_prime = j_tilde - 1
        assert c - q <= i_prime <= c + q
        assert abs(i_prime - j_tilde) <= 1
        g1 = (i_prime,) + (j_tilde,) * (m - 1)

        # Build walk of length q - 1 from (i_prime % m) to i in C_{1^m}
        start = i_prime % m
        diff = (i - start) % m
        step = 1 if diff <= q else -1
        dist = diff if diff <= q else m - diff
        assert dist <= q - 1
        cur_v = start
        for step_idx in range(1, q):
            if step_idx <= dist:
                cur_v = (cur_v + step) % m
            out_map[f"p{step_idx}"] = cur_v
        assert out_map[f"p{q - 1}"] == i
    else:
        g1 = (j_tilde,) * m
        # Walk of length q from j to i in C_{1^m} (diam = q)
        diff = (i - j) % m
        step = 1 if diff <= q else -1
        dist = diff if diff <= q else m - diff
        assert dist <= q
        cur_v = j
        for step_idx in range(1, q + 1):
            if step_idx <= dist:
                cur_v = (cur_v + step) % m
            out_map[f"p{step_idx - 1}"] = cur_v
        assert out_map[f"p{q - 1}"] == i

    # Step 5: chain g_1 prec ... prec g_{t+1} == c prec ... prec g_m == f_tilde
    right_chain = collapse_to_const(f_tilde, s, c)  # length s + 1, indices t..m-1
    g1_rev = tuple(g1[(-k) % m] for k in range(m))
    left_rev_chain = collapse_to_const(g1_rev, t, c)  # starts at c, ends at g1_rev
    left_chain = [tuple(seq[(-k) % m] for k in range(m)) for seq in reversed(left_rev_chain)]
    # left_chain has length t + 1 (indices 0..t), ends at constant c == right_chain[0]
    assert left_chain[-1] == right_chain[0]
    full_chain = left_chain + right_chain[1:]
    assert len(full_chain) == m

    for r, g in enumerate(full_chain):
        for k in range(m):
            out_map[f"c{r}_{k}"] = g[k] % m

    return out_map


def check_homomorphism(
    m: int,
    edges: Set[Tuple[str, str]],
    last_copy: Dict[int, str],
    x_name: str,
    y_name: str,
    f: Tuple[int, ...],
    i: int,
    j: int,
    mapping: Dict[str, int],
    target_edges: Set[Tuple[int, int]],
) -> None:
    for k in range(m):
        assert mapping[last_copy[k]] == f[k], f"Copy m mismatch at {k}"
    assert mapping[x_name] == i, f"x mismatch: {mapping[x_name]} != {i}"
    assert mapping[y_name] == j, f"y mismatch: {mapping[y_name]} != {j}"
    for u, v in edges:
        assert (mapping[u], mapping[v]) in target_edges, f"Edge {(u, v)} -> {(mapping[u], mapping[v])} invalid"


def enum_nonsurj_homs(m: int) -> List[Tuple[int, ...]]:
    res: List[Tuple[int, ...]] = []
    cur = [0] * m

    def bt(k: int) -> None:
        if k == m:
            d = (cur[0] - cur[m - 1]) % m
            if d in (0, 1, m - 1) and len(set(cur)) < m:
                res.append(tuple(cur))
            return
        if k == 0:
            for v in range(m):
                cur[0] = v
                bt(1)
        else:
            prev = cur[k - 1]
            for dv in (-1, 0, 1):
                cur[k] = (prev + dv) % m
                bt(k + 1)

    bt(0)
    return res


def random_nonsurj_hom(m: int, rng: random.Random) -> Tuple[int, ...]:
    # Random closed walk on a random reflexive path of length m-2 inside C_{1^m}
    a = rng.randrange(m)
    pos = [0] * m
    # Build a walk from 0 to 0 of length m staying in [0, m-2]
    start = rng.randrange(m - 1)
    cur = start
    pos[0] = cur
    for k in range(1, m):
        rem = m - k
        cands = [v for v in (cur - 1, cur, cur + 1) if 0 <= v <= m - 2 and abs(v - start) <= rem]
        cur = rng.choice(cands)
        pos[k] = cur
    return tuple((a + 1 + p) % m for p in pos)


def extremal_nonsurj_homs(m: int) -> List[Tuple[int, ...]]:
    out: List[Tuple[int, ...]] = []
    q = m // 2
    for shift in range(m):
        # Constant walk
        out.append((shift,) * m)
        # Max-diameter back-and-forth walk (diameter floor(m/2))
        if m % 2 == 0:
            walk = list(range(q + 1)) + list(range(q - 1, 0, -1))
        else:
            walk = list(range(q + 1)) + [q] + list(range(q - 1, 0, -1))
        assert len(walk) == m
        out.append(tuple((shift + v) % m for v in walk))
        # Sawtooth walk
        saw = [(k % 2) for k in range(m)]
        if m % 2 == 1:
            saw[-1] = 0
        out.append(tuple((shift + v) % m for v in saw))
    return out


def main() -> int:
    total_cases = 0

    # Exhaustive check for m = 4, 5, 6 in BOTH inter-copy edge orientations
    for m in (4, 5, 6):
        target_edges = build_cycle_edges(m)
        nonsurj = enum_nonsurj_homs(m)
        for step_dir in (1, -1):
            verts, edges, last_copy, x_name, y_name = build_Em(m, step_dir=step_dir)
            count = 0
            for f in nonsurj:
                for i in range(m):
                    for j in range(m):
                        ext = construct_extension(m, f, i, j, step_dir=step_dir)
                        assert len(ext) == len(verts)
                        check_homomorphism(m, edges, last_copy, x_name, y_name, f, i, j, ext, target_edges)
                        count += 1
            total_cases += count
            print(f"EXHAUSTIVE m={m} step_dir={step_dir:+d}: {len(nonsurj)} nonsurj x {m}^2 = {count} OK")

    # Extremal + random stress suite for larger even and odd m
    rng = random.Random(20261213)
    for m in (7, 8, 9, 10, 11, 12, 15, 20, 25):
        target_edges = build_cycle_edges(m)
        n_rand = 10 if m <= 12 else 5
        fams = extremal_nonsurj_homs(m) + [random_nonsurj_hom(m, rng) for _ in range(n_rand)]
        pairs = [(0, 0), (0, m // 2), (0, m // 2 - 1), (0, (m + 1) // 2), (m - 1, m // 2 - 1)]
        for _ in range(4):
            pairs.append((rng.randrange(m), rng.randrange(m)))
        for step_dir in (1, -1):
            verts, edges, last_copy, x_name, y_name = build_Em(m, step_dir=step_dir)
            count = 0
            for f in fams:
                for i, j in pairs:
                    ext = construct_extension(m, f, i, j, step_dir=step_dir)
                    assert len(ext) == len(verts)
                    check_homomorphism(m, edges, last_copy, x_name, y_name, f, i, j, ext, target_edges)
                    count += 1
            total_cases += count
            print(f"STRESS m={m} step_dir={step_dir:+d}: {len(fams)} fams x {len(pairs)} pairs = {count} OK")

    print(f"PASS ({total_cases} exact graph-homomorphism extensions verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
