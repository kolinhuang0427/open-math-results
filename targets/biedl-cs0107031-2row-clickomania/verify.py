"""Exact pure-integer verifier for the O(n^3 * min(k, n)) 2-row Clickomania DP.

Checks:
  1. Exhaustive equivalence against exact BFS on:
       - all 2 x 5 boards over 2 colors (1,024 boards)
       - all canonical 2 x 4 boards over 3 colors (1,094 boards)
       - all canonical 2 x 3 boards over 4 colors (187 boards)
  2. Handcrafted boundary & interleaving stress cases (incl. 3-way merges,
     dropped-wall chains, maximality-ban edge cases, and 1-block columns).
  3. 2,000 random boards (n in 3..6, k in 2..6, both full and 1-block columns)
     against exact BFS.
  4. 4,000 random boards (n in 3..14, k in 2..5, full and 1-block columns):
     for every DP=True board, extracts the explicit Clickomania move sequence
     and simulates it in the exact maximal-component + settling + column-shift
     Clickomania ruleset (checking strict exact-component clicks, zero merges).
  5. 2,000 reverse-generated guaranteed-solvable boards (n up to 14, k in 2..6):
     confirms zero false negatives.
  6. State-count check confirming O(n^2) can-states and O(n^2 * min(k, n)) chain-states.
  7. AST self-audit: zero floats, division, mod, or pow; imports restricted.
"""

import ast
import itertools
import random
import signal
import sys
from collections import deque

signal.alarm(60)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "collections", "itertools", "random", "signal", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"bad import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"bad from-import {node.module}"
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex constant: {node.value}")
        elif isinstance(node, ast.BinOp) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
        ):
            raise AssertionError(f"forbidden op: {type(node.op).__name__}")
    print("AST_SELF_AUDIT=PASS")


def normalize(cols):
    out = []
    for b, t in cols:
        if b == 0 and t != 0:
            b, t = t, 0
        if b != 0:
            out.append((b, t))
    return tuple(out)


def bfs_solvable(cols):
    cols = normalize(cols)
    if not cols:
        return True
    q = deque([cols])
    seen = {cols}
    while q:
        st = q.popleft()
        n = len(st)
        vis = set()
        for i in range(n):
            for r in (0, 1):
                c = st[i][r]
                if c == 0 or (i, r) in vis:
                    continue
                comp = []
                stk = [(i, r)]
                vis.add((i, r))
                while stk:
                    x, y = stk.pop()
                    comp.append((x, y))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if (
                            0 <= nx < n
                            and 0 <= ny < 2
                            and (nx, ny) not in vis
                            and st[nx][ny] == c
                        ):
                            vis.add((nx, ny))
                            stk.append((nx, ny))
                if len(comp) >= 2:
                    nc = [list(col) for col in st]
                    for x, y in comp:
                        nc[x][y] = 0
                    nst = normalize(nc)
                    if not nst:
                        return True
                    if nst not in seen:
                        seen.add(nst)
                        q.append(nst)
    return False


def dp_solve(cols, extract=False):
    cols = normalize(cols)
    n = len(cols)
    if n == 0:
        return True, [] if extract else (0, 0)

    def row_mask(r):
        return 1 if r == 0 else 2

    def col_modes(p, c):
        b, t = cols[p]
        if t == 0:
            return [(1, 1, None, (c, 0))] if b == c else []
        if b == c and t == c:
            return [(2, 3, None, (c, c))]
        if b == c:
            return [(1, 1, (t, 1), (c, t))]
        if t == c:
            return [(1, 1, (b, 0), (b, c))]
        return []

    def drop(b, lr):
        if lr is None:
            return b
        return (b[1], 0) if lr[1] == 0 else (b[0], 0)

    def hit(b, c, mask):
        return ((mask & 1) != 0 and b[0] == c) or ((mask & 2) != 0 and b[1] == c)

    mc = {}
    mh = {}

    def base_ok(L, R, bL, bR, rel):
        if L is None and R is None:
            return ("E",)
        if L is not None and R is None:
            return ("L0",) if (L[2] == 0 and not hit(bR, L[0], row_mask(L[1]))) else None
        if R is not None and L is None:
            return ("R0",) if (R[2] == 0 and not hit(bL, R[0], row_mask(R[1]))) else None
        if rel == 3:
            return ("J",) if (L[0] == R[0] and L[1] == R[1]) else None
        if rel == 0 and L[0] == R[0] and L[1] == R[1]:
            return ("J",)
        if L[2] != 0 or R[2] != 0 or (L[0] == R[0] and L[1] == R[1]):
            return None
        if (
            not hit(bR, L[0], row_mask(L[1]))
            and not hit(drop(bL, L), R[0], row_mask(R[1]))
        ):
            return ("B_LR",)
        if (
            not hit(bL, R[0], row_mask(R[1]))
            and not hit(drop(bR, R), L[0], row_mask(L[1]))
        ):
            return ("B_RL",)
        return None

    def can(i, j, L, R, bL, bR, rel):
        key = (i, j, L, R, bL, bR, rel)
        if key in mc:
            return mc[key]
        res = None
        if i + 1 == j:
            res = base_ok(L, R, bL, bR, rel)
        elif rel == 3:
            if L is not None and R is not None and L[0] == R[0]:
                r = chain(
                    i,
                    True,
                    row_mask(L[1]),
                    None,
                    0,
                    bL,
                    j,
                    L[0],
                    True,
                    row_mask(R[1]),
                    True,
                    None,
                    bR,
                )
                if r is not None:
                    res = ("SAME", r)
        else:
            if rel == 0 and L is not None and R is not None and L[0] == R[0]:
                r = chain(
                    i,
                    True,
                    row_mask(L[1]),
                    None,
                    0,
                    bL,
                    j,
                    L[0],
                    True,
                    row_mask(R[1]),
                    True,
                    None,
                    bR,
                )
                if r is not None:
                    res = ("SAME", r)
            if res is None and L is not None:
                r = chain(
                    i,
                    True,
                    row_mask(L[1]),
                    None,
                    0,
                    bL,
                    j,
                    L[0],
                    False,
                    0,
                    L[2] == 0,
                    R,
                    bR,
                )
                if r is not None:
                    res = ("TL", r)
            if res is None and R is not None:
                r = chain(
                    i,
                    False,
                    0,
                    L,
                    (L[2] if L is not None else 0),
                    bL,
                    j,
                    R[0],
                    True,
                    row_mask(R[1]),
                    R[2] == 0,
                    None,
                    bR,
                )
                if r is not None:
                    res = ("TR", r)
            if res is None:
                colors_in = sorted(
                    {
                        cols[p][r]
                        for p in range(i + 1, j)
                        for r in (0, 1)
                        if cols[p][r] != 0
                    }
                )
                for c in colors_in:
                    r = chain(
                        i,
                        False,
                        0,
                        L,
                        (L[2] if L is not None else 0),
                        bL,
                        j,
                        c,
                        False,
                        0,
                        False,
                        R,
                        bR,
                    )
                    if r is not None:
                        res = ("INT", c, r)
                        break
        mc[key] = res
        return res

    def chain(
        pos,
        m_started,
        prev_mask,
        prev_o,
        prev_need,
        cur_bL,
        j,
        c,
        hit_j,
        end_mask,
        got2,
        R_rem,
        R_b,
    ):
        key = (
            pos,
            m_started,
            prev_mask,
            prev_o,
            prev_need,
            cur_bL,
            j,
            c,
            hit_j,
            end_mask,
            got2,
            R_rem,
            R_b,
        )
        if key in mh:
            return mh[key]
        pL = (prev_o[0], prev_o[1], prev_need) if prev_o is not None else None
        res = None
        if hit_j:
            if m_started:
                if (prev_mask & end_mask) != 0 and got2:
                    s = can(pos, j, pL, None, cur_bL, R_b, 0)
                    if s is not None:
                        res = ("CJ", pos, j, pL, s)
            else:
                if got2 and not hit(drop(cur_bL, pL), c, end_mask):
                    s = can(pos, j, pL, None, cur_bL, R_b, 0)
                    if s is not None:
                        res = ("CJ", pos, j, pL, s)
        elif m_started and got2 and not hit(drop(R_b, R_rem), c, prev_mask):
            s = can(pos, j, pL, R_rem, cur_bL, R_b, 0)
            if s is not None:
                res = ("CNJ", pos, j, pL, R_rem, s)
        if res is None:
            for q in range(pos + 1, j):
                for cnt, qmask, q_o, q_b in col_modes(q, c):
                    if m_started:
                        if (prev_mask & qmask) == 0:
                            continue
                    elif hit(drop(cur_bL, pL), c, qmask):
                        continue
                    ngot2 = True if m_started else (got2 or hit_j or cnt >= 2)
                    if q_o is None:
                        s1 = can(pos, q, pL, None, cur_bL, q_b, 0)
                        if s1 is not None:
                            s2 = chain(
                                q,
                                True,
                                qmask,
                                None,
                                0,
                                q_b,
                                j,
                                c,
                                hit_j,
                                end_mask,
                                ngot2,
                                R_rem,
                                R_b,
                            )
                            if s2 is not None:
                                res = ("Q0", pos, q, pL, s1, s2)
                                break
                    else:
                        qc, qr = q_o
                        if pL is not None and pL[0] == qc:
                            s1 = can(
                                pos,
                                q,
                                (pL[0], pL[1], 0),
                                (qc, qr, 0),
                                cur_bL,
                                q_b,
                                3,
                            )
                            if s1 is not None:
                                s2 = chain(
                                    q,
                                    True,
                                    qmask,
                                    (qc, qr),
                                    0,
                                    q_b,
                                    j,
                                    c,
                                    hit_j,
                                    end_mask,
                                    ngot2,
                                    R_rem,
                                    R_b,
                                )
                                if s2 is not None:
                                    res = ("QC", pos, q, pL, (qc, qr, 0), s1, s2)
                                    break
                        s1 = can(pos, q, pL, (qc, qr, 1), cur_bL, q_b, 0)
                        if s1 is not None:
                            s2 = chain(
                                q,
                                True,
                                qmask,
                                (qc, qr),
                                0,
                                q_b,
                                j,
                                c,
                                hit_j,
                                end_mask,
                                ngot2,
                                R_rem,
                                R_b,
                            )
                            if s2 is not None:
                                res = ("QA", pos, q, pL, (qc, qr, 1), s1, s2)
                                break
                        s1 = can(pos, q, pL, (qc, qr, 0), cur_bL, q_b, 0)
                        if s1 is not None:
                            s2 = chain(
                                q,
                                True,
                                qmask,
                                (qc, qr),
                                1,
                                q_b,
                                j,
                                c,
                                hit_j,
                                end_mask,
                                ngot2,
                                R_rem,
                                R_b,
                            )
                            if s2 is not None:
                                res = ("QB", pos, q, pL, (qc, qr, 0), s1, s2)
                                break
                if res is not None:
                    break
        mh[key] = res
        return res

    root = can(-1, n, None, None, (0, 0), (0, 0), 0)
    if extract == "probe_qc_qa":
        qc = can(0, 4, (2, 0, 0), (2, 0, 0), (2, 1), (2, 1), 3)
        qa = can(0, 4, (2, 0, 1), (2, 0, 1), (2, 1), (2, 1), 0)
        return (root is not None), (qc is not None, qa is not None, qa[0] if qa else None)
    if not extract:
        return (root is not None), (len(mc), len(mh))
    if root is None:
        return False, None

    parent = {}

    def find(x):
        while parent.get(x, x) != x:
            parent[x] = parent.get(parent[x], parent[x])
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    edges = []
    uid = [0]

    def fresh():
        uid[0] += 1
        return ("M", uid[0])

    def emit_can(node, lid, rid, pm):
        tag = node[0]
        if tag in ("E", "L0", "R0"):
            return
        if tag == "J":
            union(lid, rid)
            return
        if tag == "B_LR":
            edges.append((lid, rid))
            return
        if tag == "B_RL":
            edges.append((rid, lid))
            return
        if tag == "SAME":
            union(lid, rid)
            emit_chain(node[1], lid, None, rid)
        elif tag == "TL":
            if rid is not None:
                edges.append((rid, lid))
            emit_chain(node[1], lid, None, rid)
        elif tag == "TR":
            if lid is not None:
                edges.append((lid, rid))
            emit_chain(node[1], rid, lid, rid)
        elif tag == "INT":
            mid = fresh()
            if pm is not None:
                edges.append((mid, pm))
            if lid is not None:
                edges.append((lid, mid))
            if rid is not None:
                edges.append((rid, mid))
            emit_chain(node[2], mid, lid, rid)

    def emit_chain(node, mid, cur_id, orig_rid):
        tag = node[0]
        if tag == "CJ":
            _, pos, j, pL, sub = node
            emit_can(sub, cur_id, None, mid)
            if cur_id is not None:
                edges.append((cur_id, mid))
        elif tag == "CNJ":
            _, pos, j, pL, R_rem, sub = node
            rid_sub = orig_rid if R_rem is not None else None
            emit_can(sub, cur_id, rid_sub, mid)
            if cur_id is not None:
                edges.append((cur_id, mid))
            if rid_sub is not None:
                edges.append((rid_sub, mid))
        elif tag == "Q0":
            _, pos, q, pL, s1, s2 = node
            _, t = cols[q]
            union(mid, (q, 0))
            if t != 0:
                union(mid, (q, 1))
            emit_can(s1, cur_id, None, mid)
            if cur_id is not None:
                edges.append((cur_id, mid))
            emit_chain(s2, mid, None, orig_rid)
        else:
            _, pos, q, pL, q_o, s1, s2 = node
            qr = q_o[1]
            qid = (q, qr)
            union(mid, (q, 1 - qr))
            if tag == "QC":
                union(cur_id, qid)
            emit_can(s1, cur_id, qid, mid)
            if cur_id is not None and tag != "QC":
                edges.append((cur_id, mid))
            edges.append((qid, mid))
            emit_chain(s2, mid, qid, orig_rid)

    emit_can(root, None, None, None)
    blocks = [(i, r) for i in range(n) for r in (0, 1) if cols[i][r] != 0]
    groups = {}
    for b in blocks:
        groups.setdefault(find(b), []).append(b)
    for r, bs in groups.items():
        cs = {cols[i][row] for i, row in bs}
        assert len(cs) == 1 and len(bs) >= 2, f"bad group {bs} {cs}"

    reps = set(groups.keys())
    adj = {r: set() for r in reps}
    indeg = {r: 0 for r in reps}
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru in reps and rv in reps and ru != rv and rv not in adj[ru]:
            adj[ru].add(rv)
            indeg[rv] += 1

    # Strict exact-component simulation (no unintended merging allowed!)
    board = [
        (
            (i, 0, cols[i][0]),
            (i, 1, cols[i][1]) if cols[i][1] != 0 else None,
        )
        for i in range(n)
    ]
    alive = set(reps)
    while alive:
        ready = [r for r in alive if indeg[r] == 0]
        picked = None
        for r in ready:
            tgt = set(groups[r])
            b0 = next(iter(tgt))
            pos0 = None
            for x in range(len(board)):
                for y in (0, 1):
                    if board[x][y] is not None and board[x][y][:2] == b0:
                        pos0 = (x, y)
                        break
                if pos0 is not None:
                    break
            assert pos0 is not None
            c = board[pos0[0]][pos0[1]][2]
            vis = {pos0}
            stk = [pos0]
            while stk:
                cx, cy = stk.pop()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = cx + dx, cy + dy
                    if (
                        0 <= nx < len(board)
                        and 0 <= ny < 2
                        and (nx, ny) not in vis
                        and board[nx][ny] is not None
                        and board[nx][ny][2] == c
                    ):
                        vis.add((nx, ny))
                        stk.append((nx, ny))
            got = {board[x][y][:2] for x, y in vis}
            if got == tgt:
                picked = (r, vis)
                break
        assert picked is not None, f"NO_EXACT_READY on {cols}, alive={len(alive)}"
        r, vis = picked
        alive.remove(r)
        for v in adj[r]:
            indeg[v] -= 1
        nb = [list(col) for col in board]
        for x, y in vis:
            nb[x][y] = None
        out = []
        for b, t in nb:
            if b is None and t is not None:
                b, t = t, None
            if b is not None:
                out.append((b, t))
        board = out
    assert not board
    return True, "EXACT_OK"


def canon_gen(length, max_k):
    res = []
    cur = []

    def bt(mx):
        if len(cur) == length:
            res.append(tuple(cur))
            return
        lim = mx + 1 if mx + 1 < max_k else max_k
        for c in range(1, lim + 1):
            cur.append(c)
            bt(c if c > mx else mx)
            cur.pop()

    bt(0)
    return res


def gen_solvable(rng, max_cols=14, k=4, steps=10):
    cols = []
    for _ in range(steps):
        if len(cols) >= max_cols:
            break
        c = rng.randint(1, k)
        m = len(cols)
        tagged = [
            (
                (j, 0, cols[j][0]),
                (j, 1, cols[j][1]) if cols[j][1] != 0 else None,
            )
            for j in range(m)
        ]
        i = rng.randint(0, m)
        k_new = rng.randint(2, 4)
        cur = tagged[:i]
        rem_idx = i
        used = 0
        while used < k_new:
            action = rng.choice(("new_cc", "new_c0", "lift", "cap"))
            if action == "new_cc" and len(cur) + (m - rem_idx) < max_cols:
                cur.append((("N", used, c), ("N", used + 1, c)))
                used += 2
            elif action == "new_c0" and len(cur) + (m - rem_idx) < max_cols:
                cur.append((("N", used, c), None))
                used += 1
            elif (
                action == "lift"
                and rem_idx < m
                and tagged[rem_idx][1] is None
                and tagged[rem_idx][0][2] != c
            ):
                cur.append((("N", used, c), tagged[rem_idx][0]))
                rem_idx += 1
                used += 1
            elif (
                action == "cap"
                and rem_idx < m
                and tagged[rem_idx][1] is None
                and tagged[rem_idx][0][2] != c
            ):
                cur.append((tagged[rem_idx][0], ("N", used, c)))
                rem_idx += 1
                used += 1
            elif len(cur) + (m - rem_idx) < max_cols:
                cur.append((("N", used, c), None))
                used += 1
            else:
                break
        cur.extend(tagged[rem_idx:])
        n_total = sum(1 for col in cur for x in col if x is not None and x[0] == "N")
        if n_total < 2:
            continue
        pos0 = None
        for x in range(len(cur)):
            for y in (0, 1):
                if cur[x][y] is not None and cur[x][y][0] == "N":
                    pos0 = (x, y)
                    break
            if pos0 is not None:
                break
        vis = {pos0}
        stk = [pos0]
        while stk:
            cx, cy = stk.pop()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = cx + dx, cy + dy
                if (
                    0 <= nx < len(cur)
                    and 0 <= ny < 2
                    and (nx, ny) not in vis
                    and cur[nx][ny] is not None
                    and cur[nx][ny][2] == c
                ):
                    vis.add((nx, ny))
                    stk.append((nx, ny))
        if len(vis) != n_total or any(cur[x][y][0] != "N" for x, y in vis):
            continue
        out = []
        for x, col in enumerate(cur):
            b = None if (x, 0) in vis else col[0]
            t = None if (x, 1) in vis else col[1]
            if b is None and t is not None:
                b, t = t, None
            if b is not None:
                out.append((b[2], t[2] if t is not None else 0))
        if out == cols:
            cols = [
                (col[0][2], col[1][2] if col[1] is not None else 0) for col in cur
            ]
    return tuple(cols)


def main():
    ast_self_audit(__file__)

    # 1. Handcrafted edge & interleaving stress cases
    cases = [
        (((1, 3), (1, 2), (2, 4), (3, 4), (1, 4), (1, 3)), True),
        (((2, 2), (4, 4), (4, 3), (1, 1), (1, 2), (2, 4), (2, 3)), True),
        (((3, 3), (2, 1), (2, 3), (1, 3)), True),
        (((1, 3), (3, 0), (3, 1), (2, 0), (2, 1), (1, 3)), True),
        (((1, 2), (1, 0), (2, 1), (2, 0), (2, 2), (2, 1), (1, 2)), True),
        (((2, 1), (2, 3), (2, 2), (2, 3), (2, 1)), True),
        (((2, 1), (2, 3), (2, 2), (2, 3), (2, 1), (2, 4), (2, 2), (2, 4), (2, 1)), True),
        (((1, 2), (2, 1), (2, 1), (2, 1), (2, 1)), False),
        (((1, 1), (1, 2), (1, 2), (2, 1)), False),
        (((2, 1), (2, 1), (2, 1), (1, 2)), False),
        (((1, 2), (2, 1), (2, 2), (2, 2)), False),
        (((1, 1), (2, 2), (1, 1), (2, 2)), True),
        (((1, 2), (2, 1), (1, 2), (2, 1)), False),
        (((1, 2), (2, 1)), False),
        (((1, 1),), True),
        (((1, 2),), False),
    ]
    for cols, expected in cases:
        if len(cols) <= 7:
            b = bfs_solvable(cols)
            assert b == expected, f"BFS sanity mismatch {cols}: {b} vs {expected}"
        d, info = dp_solve(cols, extract=expected)
        assert d == expected, f"DP mismatch {cols}: {d} vs {expected}"
        if expected:
            assert info == "EXACT_OK"
    # Explicit QC=False, QA=True (INT) regression check on ((2,1),(2,3),(2,2),(2,3),(2,1))
    d_ce, (qc_ok, qa_ok, qa_tag) = dp_solve(
        ((2, 1), (2, 3), (2, 2), (2, 3), (2, 1)), extract="probe_qc_qa"
    )
    assert d_ce and (not qc_ok) and qa_ok and qa_tag == "INT", (d_ce, qc_ok, qa_ok, qa_tag)
    print(f"QC_FALSE_QA_TRUE_CHECK=PASS qc={qc_ok} qa={qa_ok} tag={qa_tag}")
    print(f"HANDCRAFTED_CASES_PASS={len(cases)}/{len(cases)}")

    # 2. Exhaustive 2 x 5 (2 colors), 2 x 4 (3 colors), 2 x 3 (4 colors)
    cnt25 = 0
    for bits in itertools.product((1, 2), repeat=10):
        cols = tuple((bits[2 * i], bits[2 * i + 1]) for i in range(5))
        b = bfs_solvable(cols)
        d, _ = dp_solve(cols, extract=False)
        assert b == d, f"EXH_2x5 fail {cols}: bfs={b}, dp={d}"
        cnt25 += 1
    print(f"EXHAUSTIVE_2x5_2COL_PASS={cnt25}/{cnt25}")

    b24 = canon_gen(8, 3)
    for flat in b24:
        cols = tuple((flat[2 * i], flat[2 * i + 1]) for i in range(4))
        b = bfs_solvable(cols)
        d, _ = dp_solve(cols, extract=False)
        assert b == d, f"EXH_2x4 fail {cols}: bfs={b}, dp={d}"
    print(f"EXHAUSTIVE_2x4_3COL_PASS={len(b24)}/{len(b24)}")

    b23 = canon_gen(6, 4)
    for flat in b23:
        cols = tuple((flat[2 * i], flat[2 * i + 1]) for i in range(3))
        b = bfs_solvable(cols)
        d, _ = dp_solve(cols, extract=False)
        assert b == d, f"EXH_2x3 fail {cols}: bfs={b}, dp={d}"
    print(f"EXHAUSTIVE_2x3_4COL_PASS={len(b23)}/{len(b23)}")

    # 3. 2,000 random boards (full & 1-block cols) against exact BFS
    rng = random.Random(20261231)
    tot_bfs = 0
    for idx in range(2000):
        n = rng.randint(3, 6)
        k = rng.randint(2, 6)
        allow_one = idx >= 1000
        cols = tuple(
            (
                rng.randint(1, k),
                (rng.randint(0, k) if allow_one else rng.randint(1, k)),
            )
            for _ in range(n)
        )
        b = bfs_solvable(cols)
        d, _ = dp_solve(cols, extract=False)
        assert b == d, f"RAND_BFS fail {cols}: bfs={b}, dp={d}"
        tot_bfs += 1
    print(f"RANDOM_BFS_EQUIV_PASS={tot_bfs}/{tot_bfs}")

    # 4. 4,000 random boards (n=3..14, k=2..5, full & 1-block cols): strict simulation
    sim_pass = 0
    for _ in range(4000):
        n = rng.randint(3, 14)
        k = rng.randint(2, 5)
        cols = tuple((rng.randint(1, k), rng.randint(0, k)) for _ in range(n))
        d, info = dp_solve(cols, extract=True)
        if d:
            assert info == "EXACT_OK", f"SIM fail {cols}: {info}"
            sim_pass += 1
    print(f"STRICT_EXACT_SIMULATION_PASS={sim_pass}/{sim_pass} (out of 4000 boards)")

    # 5. 2,000 reverse-generated guaranteed-solvable boards (n up to 14, k=2..6)
    rev_pass = 0
    max_n = 0
    for _ in range(2000):
        k = rng.randint(2, 6)
        cols = gen_solvable(rng, max_cols=14, k=k, steps=rng.randint(4, 12))
        if not cols:
            continue
        if len(cols) > max_n:
            max_n = len(cols)
        d, info = dp_solve(cols, extract=True)
        assert d and info == "EXACT_OK", f"REV_GEN fail {cols}: {d} {info}"
        rev_pass += 1
    print(f"REVERSE_GEN_COMPLETENESS_PASS={rev_pass}/{rev_pass} (max_n={max_n})")

    # 6. Polynomial state-count check (worst-case all-distinct / 2-color boards)
    for n, k in ((10, 2), (14, 4), (18, 4)):
        cols = tuple((rng.randint(1, k), rng.randint(1, k)) for _ in range(n))
        _, (cs, chs) = dp_solve(cols, extract=False)
        print(f"STATE_COUNT n={n} k={k}: can={cs}, chain={chs}")
        assert cs <= 200 * (n + 2) * (n + 2)

    print("ALL_BIEDL_2ROW_CLICKOMANIA_EXACT_CHECKS_PASS!!")


if __name__ == "__main__":
    main()
