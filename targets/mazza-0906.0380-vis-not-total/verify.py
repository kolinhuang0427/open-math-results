#!/usr/bin/env python3
"""Zero-float exact verification for Mazza (2009) §5.4 Q2: ≈ is NOT included in ∼_t.

Checks:
  1. AST self-audit (no float/complex literals, no float/complex/Decimal/Fraction calls, no / division).
  2. Exact construction of phi (11 cells), §phi (13 cells), !§phi (19 cells, cut-free, delta-free),
     mu (31 cells, 1 cut, connected, loop-free, vicious-circle-free, 1 free port), and mu1 (27 cells).
  3. Exact verification of D[!§phi] ->*_beta §phi and R[§phi] ->*_beta phi.
  4. Exact 3-phase unfolding: mu ->^1 delta(eps, mu1) ->^27 (U[!§phi^(1)] . !§phi^(2))
     ->^12 mu ->^1 delta(eps, mu1), proving mu is non-total (mu !~_t E_1).
  5. Exhaustive verification of the 5-color, 9-tag outer-B port-type certificate (Lemma 2):
     safety ((m, w) not in COMPAT), initialization, macro unfolding, and all beta-rule closures.
  6. Structural sanity checks on mu1: 2000 seeded random interleavings (only ('z', 1), ('d', 1), ('d', 0)
     ever appear at the free port), 3000-state BFS of mu1, 400 seeded random colored contexts x 100 steps
     (zero black-zeta principal ports on white/free boundaries), and concrete visibility tests comparing
     C[mu] vs C[E_1] (Fig. 16 left & right).
  7. Secondary remark checks: o_loop (0 free ports, non-total) and o_vc (0 free ports, loop-free, 2 cells,
     non-total vicious circle).
"""

import ast
import random
import sys
from collections import deque
from pathlib import Path


def ast_audit_self() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    banned_names = {"fl" + "oat", "com" + "plex", "Dec" + "imal", "Frac" + "tion"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("fl" + "oat", "com" + "plex"):
                raise AssertionError(f"Banned literal {tname} at line {node.lineno}")
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Banned Div at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned Name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(f"Banned Attribute {node.attr} at line {node.lineno}")
    print("AST_CLEAN")


class Net:
    """Exact interaction net (Mazza 2009 Def. 1.1) with symbols 'd', 'z', 'e'."""

    def __init__(self) -> None:
        self.next_c = 0
        self.next_p = 1
        self.cells: dict[int, tuple[str, tuple[int, ...]]] = {}
        self.port_cell: dict[int, tuple[int, int]] = {}
        self.wire: dict[int, int] = {}
        self.free: list[int] = []

    def fresh_port(self) -> int:
        p = self.next_p
        self.next_p += 1
        return p

    def add_cell(self, sym: str) -> tuple[int, ...]:
        cid = self.next_c
        self.next_c += 1
        arity = 0 if sym == "e" else 2
        ports = tuple(self.fresh_port() for _ in range(arity + 1))
        self.cells[cid] = (sym, ports)
        for idx, p in enumerate(ports):
            self.port_cell[p] = (cid, idx)
        return ports

    def connect(self, p: int, q: int) -> None:
        assert p not in self.wire and q not in self.wire
        self.wire[p] = q
        self.wire[q] = p

    def add_loop(self) -> int:
        p = self.fresh_port()
        self.wire[p] = p
        return p

    def add_free(self, port: int) -> int:
        fp = self.fresh_port()
        self.connect(port, fp)
        self.free.append(fp)
        return fp

    def copy(self) -> "Net":
        n = Net()
        n.next_c = self.next_c
        n.next_p = self.next_p
        n.cells = dict(self.cells)
        n.port_cell = dict(self.port_cell)
        n.wire = dict(self.wire)
        n.free = list(self.free)
        return n

    def add_copy_of(self, other: "Net") -> list[int]:
        pmap: dict[int, int] = {}
        for _, (sym, ports) in other.cells.items():
            ncid = self.next_c
            self.next_c += 1
            nports = tuple(self.fresh_port() for _ in ports)
            self.cells[ncid] = (sym, nports)
            for idx, (op, np) in enumerate(zip(ports, nports)):
                pmap[op] = np
                self.port_cell[np] = (ncid, idx)
        for p in other.wire:
            if p not in pmap:
                pmap[p] = self.fresh_port()
        seen: set[int] = set()
        for p, q in other.wire.items():
            if p in seen:
                continue
            if p == q:
                self.wire[pmap[p]] = pmap[p]
                seen.add(p)
            else:
                self.connect(pmap[p], pmap[q])
                seen.add(p)
                seen.add(q)
        return [pmap[p] for p in other.free]

    def _del_cell(self, cid: int) -> tuple[str, tuple[int, ...]]:
        sym, ports = self.cells.pop(cid)
        for p in ports:
            del self.port_cell[p]
        return sym, ports

    def active_pairs(self) -> list[tuple[int, int]]:
        res: list[tuple[int, int]] = []
        seen: set[int] = set()
        for p, q in self.wire.items():
            if p == q or p in seen:
                continue
            if p in self.port_cell and q in self.port_cell:
                c1, i1 = self.port_cell[p]
                c2, i2 = self.port_cell[q]
                if i1 == 0 and i2 == 0:
                    res.append((c1, c2))
                    seen.add(p)
                    seen.add(q)
        return res

    def step(self, c1: int, c2: int) -> None:
        s1, p1 = self.cells[c1]
        s2, p2 = self.cells[c2]
        assert self.wire[p1[0]] == p2[0]
        del self.wire[p1[0]]
        del self.wire[p2[0]]
        self._del_cell(c1)
        self._del_cell(c2)
        if s1 == s2:
            if s1 == "e":
                return
            for a, b in ((p1[1], p2[1]), (p1[2], p2[2])):
                oa = self.wire.pop(a)
                if oa == b:
                    del self.wire[b]
                    self.add_loop()
                else:
                    ob = self.wire.pop(b)
                    del self.wire[oa]
                    del self.wire[ob]
                    self.connect(oa, ob)
        elif s1 == "e" or s2 == "e":
            if s2 == "e":
                p1, p2 = p2, p1
            done: set[int] = set()
            for a in (p2[1], p2[2]):
                if a in done:
                    continue
                oa = self.wire.pop(a)
                if oa in (p2[1], p2[2]):
                    done.add(oa)
                    del self.wire[oa]
                    (ep1,) = self.add_cell("e")
                    (ep2,) = self.add_cell("e")
                    self.connect(ep1, ep2)
                else:
                    del self.wire[oa]
                    (ep,) = self.add_cell("e")
                    self.connect(ep, oa)
        else:
            s2a = self.add_cell(s2)
            s2b = self.add_cell(s2)
            s1a = self.add_cell(s1)
            s1b = self.add_cell(s1)
            self.connect(s2a[1], s1a[1])
            self.connect(s2a[2], s1b[1])
            self.connect(s2b[1], s1a[2])
            self.connect(s2b[2], s1b[2])
            rmap = {p1[1]: s2a[0], p1[2]: s2b[0], p2[1]: s1a[0], p2[2]: s1b[0]}
            old_edges: list[tuple[int, int]] = []
            seen: set[int] = set()
            for op in list(rmap):
                if op in seen:
                    continue
                other = self.wire.pop(op)
                del self.wire[other]
                seen.add(op)
                if other in rmap:
                    seen.add(other)
                    old_edges.append((rmap[op], rmap[other]))
                else:
                    old_edges.append((rmap[op], other))
            for u, v in old_edges:
                self.connect(u, v)

    def validate(self) -> None:
        for _, (_, ports) in self.cells.items():
            for p in ports:
                assert p in self.wire
        for p, q in self.wire.items():
            assert self.wire.get(q) == p
        for p in self.free:
            assert p in self.wire and p not in self.port_cell
        for p, q in self.wire.items():
            if p not in self.port_cell and p != q:
                assert p in self.free

    def has_loop(self) -> bool:
        return any(p == q for p, q in self.wire.items())

    def has_vicious_circle(self) -> bool:
        if self.has_loop():
            return True
        adj: dict[int, int] = {}
        for cid, (_, ports) in self.cells.items():
            q = self.wire[ports[0]]
            if q in self.port_cell:
                c2, i2 = self.port_cell[q]
                if i2 > 0:
                    adj[cid] = c2
        for cid in adj:
            seen: set[int] = set()
            cur = cid
            while cur in adj:
                if cur in seen:
                    return True
                seen.add(cur)
                cur = adj[cur]
        return False

    def is_connected(self) -> bool:
        if self.has_loop() and (self.cells or self.free or len(self.wire) > 1):
            return False
        nodes = set(self.cells.keys()) | set(self.free)
        if not nodes:
            return len(self.wire) <= 1
        g: dict[int | tuple[str, int], set[int | tuple[str, int]]] = {}
        for c in self.cells:
            g[("C", c)] = set()
        for f in self.free:
            g[("F", f)] = set()
        for p, q in self.wire.items():
            u = ("C", self.port_cell[p][0]) if p in self.port_cell else ("F", p)
            v = ("C", self.port_cell[q][0]) if q in self.port_cell else ("F", q)
            if u in g and v in g:
                g[u].add(v)
                g[v].add(u)
        start = next(iter(g))
        vis = {start}
        dq = deque([start])
        while dq:
            u = dq.popleft()
            for v in g[u]:
                if v not in vis:
                    vis.add(v)
                    dq.append(v)
        return len(vis) == len(g)

    def canonical_key(self) -> tuple[tuple[object, ...], ...]:
        visited_c: dict[int, int] = {}
        out: list[tuple[object, ...]] = []
        free_idx = {fp: i for i, fp in enumerate(self.free)}

        def visit_port(p: int) -> None:
            if p in free_idx:
                out.append(("F", free_idx[p]))
                return
            cid, idx = self.port_cell[p]
            if cid not in visited_c:
                label = len(visited_c)
                visited_c[cid] = label
                sym, ports = self.cells[cid]
                out.append(("C", label, sym, idx))
                for j, pj in enumerate(ports):
                    if j != idx:
                        out.append(("E", label, j))
                        visit_port(self.wire[pj])
            else:
                out.append(("R", visited_c[cid], idx))

        for i, fp in enumerate(self.free):
            out.append(("START", i))
            visit_port(self.wire[fp])
        assert len(visited_c) == len(self.cells), f"unreachable cells: {len(self.cells) - len(visited_c)}"
        return tuple(out)

    def is_immediately_visible(self, i: int) -> bool:
        """Exact Mazza 2009 Def. 5.1 / Fig. 16 immediate visibility for free port index i (0-based)."""
        fp = self.free[i]
        nb = self.wire[fp]
        if nb not in self.port_cell:
            # Connected directly to another free port (tau = bullet).
            return nb != fp and nb in self.free
        cid, idx = self.port_cell[nb]
        # Case Left: connected to principal port of a cell.
        if idx == 0:
            return True
        # Case Right: i is a leaf of a tree tau rooted at some free port j != i.
        # Walk strictly from aux port -> principal port -> neighbor until hitting a free port!
        cur_c = cid
        seen: set[int] = set()
        while True:
            if cur_c in seen:
                return False
            seen.add(cur_c)
            p0 = self.cells[cur_c][1][0]
            nxt = self.wire[p0]
            if nxt not in self.port_cell:
                return nxt in self.free and nxt != fp
            nc, ni = self.port_cell[nxt]
            if ni == 0:
                return False
            cur_c = nc


class ColoredNet(Net):
    """Interaction net tracking cell origin colors 'W' (context C) and 'B' (mu)."""

    def __init__(self) -> None:
        super().__init__()
        self.color: dict[int, str] = {}

    def add_cell_c(self, sym: str, col: str) -> tuple[int, ...]:
        ports = self.add_cell(sym)
        self.color[self.port_cell[ports[0]][0]] = col
        return ports

    def step_c(self, c1: int, c2: int) -> None:
        s1, p1 = self.cells[c1]
        col1 = self.color.pop(c1)
        s2, p2 = self.cells[c2]
        col2 = self.color.pop(c2)
        del self.wire[p1[0]]
        del self.wire[p2[0]]
        self._del_cell(c1)
        self._del_cell(c2)
        if s1 == s2:
            if s1 == "e":
                return
            for a, b in ((p1[1], p2[1]), (p1[2], p2[2])):
                oa = self.wire.pop(a)
                if oa == b:
                    del self.wire[b]
                    self.add_loop()
                else:
                    ob = self.wire.pop(b)
                    del self.wire[oa]
                    del self.wire[ob]
                    self.connect(oa, ob)
        elif s1 == "e" or s2 == "e":
            if s2 == "e":
                p1, p2 = p2, p1
                col1, col2 = col2, col1
            new_col = "B" if (col1 == "B" or col2 == "B") else "W"
            done: set[int] = set()
            for a in (p2[1], p2[2]):
                if a in done:
                    continue
                oa = self.wire.pop(a)
                if oa in (p2[1], p2[2]):
                    done.add(oa)
                    del self.wire[oa]
                    (ep1,) = self.add_cell_c("e", new_col)
                    (ep2,) = self.add_cell_c("e", new_col)
                    self.connect(ep1, ep2)
                else:
                    del self.wire[oa]
                    (ep,) = self.add_cell_c("e", new_col)
                    self.connect(ep, oa)
        else:
            new_col = "B" if (col1 == "B" or col2 == "B") else "W"
            s2a = self.add_cell_c(s2, new_col)
            s2b = self.add_cell_c(s2, new_col)
            s1a = self.add_cell_c(s1, new_col)
            s1b = self.add_cell_c(s1, new_col)
            self.connect(s2a[1], s1a[1])
            self.connect(s2a[2], s1b[1])
            self.connect(s2b[1], s1a[2])
            self.connect(s2b[2], s1b[2])
            rmap = {p1[1]: s2a[0], p1[2]: s2b[0], p2[1]: s1a[0], p2[2]: s1b[0]}
            old_edges: list[tuple[int, int]] = []
            seen: set[int] = set()
            for op in list(rmap):
                if op in seen:
                    continue
                other = self.wire.pop(op)
                del self.wire[other]
                seen.add(op)
                if other in rmap:
                    seen.add(other)
                    old_edges.append((rmap[op], rmap[other]))
                else:
                    old_edges.append((rmap[op], other))
            for u, v in old_edges:
                self.connect(u, v)

    def has_bad_black_z_boundary(self) -> bool:
        for p, q in self.wire.items():
            if p in self.port_cell:
                c, i = self.port_cell[p]
                if self.color[c] == "B" and i == 0 and self.cells[c][0] == "z":
                    if q not in self.port_cell or self.color[self.port_cell[q][0]] == "W":
                        return True
        return False


def add_tree(net: Net, sym: str, k: int) -> tuple[int, list[int]]:
    if k == 0:
        (p0,) = net.add_cell("e")
        return p0, []
    if k == 1:
        a = net.fresh_port()
        return a, [a]
    if k == 2:
        p0, p1, p2 = net.add_cell(sym)
        return p0, [p1, p2]
    p0, p1, p2 = net.add_cell(sym)
    r, leaves = add_tree(net, sym, k - 1)
    net.connect(p2, r)
    return p0, [p1] + leaves


def add_U(net: Net, top_port: int, bot_port: int) -> None:
    z4r, z4l = add_tree(net, "z", 4)
    net.connect(top_port, z4r)
    d0, d1, d2 = net.add_cell("d")
    net.connect(z4l[1], d0)
    net.connect(z4l[2], d1)
    net.connect(z4l[3], d2)
    zr0, zr1, zr2 = net.add_cell("z")
    net.connect(z4l[0], zr0)
    net.connect(zr1, bot_port)
    zt0, zt1, zt2 = net.add_cell("z")
    net.connect(zr2, zt0)
    net.connect(zt1, zt2)


def cutfree_code(net: Net) -> Net:
    assert len(net.free) == 1
    out = net.copy()
    cuts = out.active_pairs()
    assert not out.has_vicious_circle()
    cut_roots: list[int] = []
    for c1, c2 in cuts:
        p = out.cells[c1][1][0]
        q = out.cells[c2][1][0]
        del out.wire[p]
        del out.wire[q]
        z0, z1, z2 = out.add_cell("z")
        out.connect(z1, p)
        out.connect(z2, q)
        cut_roots.append(z0)
    dr, dleaves = add_tree(out, "d", len(cuts))
    for r, l in zip(cut_roots, dleaves):
        out.connect(r, l)
    zb0, zb1, zb2 = out.add_cell("z")
    old_fp = out.free[0]
    old_nb = out.wire.pop(old_fp)
    del out.wire[old_nb]
    out.connect(zb1, old_nb)
    out.connect(zb2, dr)
    out.free = []
    out.add_free(zb0)
    out.validate()
    assert not out.active_pairs() and not out.has_vicious_circle()
    return out


def lafont_code(net: Net) -> Net:
    assert len(net.free) == 1
    out = net.copy()
    dcells = [cid for cid, (sym, _) in out.cells.items() if sym == "d"]
    n = len(dcells)
    p0s: list[int] = []
    p1s: list[int] = []
    p2s: list[int] = []
    for cid in dcells:
        _, (p0, p1, p2) = out._del_cell(cid)
        p0s.append(p0)
        p1s.append(p1)
        p2s.append(p2)
    dports = set(p0s) | set(p1s) | set(p2s)
    repl: dict[int, int] = {}

    def get_nb(p: int) -> int:
        op = out.wire.pop(p)
        if op in dports:
            px = out.fresh_port()
            py = out.fresh_port()
            out.connect(px, py)
            repl[op] = py
            return px
        del out.wire[op]
        return op

    pn: list[list[int]] = [[], [], []]
    for arr, out_arr in ((p0s, pn[0]), (p1s, pn[1]), (p2s, pn[2])):
        for p in arr:
            out_arr.append(repl.pop(p) if p in repl else get_nb(p))
    r0, l0 = add_tree(out, "z", n)
    r1, l1 = add_tree(out, "z", n)
    r2, l2 = add_tree(out, "z", n)
    for a, b in zip(pn[0], l0):
        out.connect(a, b)
    for a, b in zip(pn[1], l1):
        out.connect(a, b)
    for a, b in zip(pn[2], l2):
        out.connect(a, b)
    z4r, z4l = add_tree(out, "z", 4)
    old_fp = out.free[0]
    old_nb = out.wire.pop(old_fp)
    del out.wire[old_nb]
    out.connect(z4l[0], old_nb)
    out.connect(z4l[1], r0)
    out.connect(z4l[2], r1)
    out.connect(z4l[3], r2)
    out.free = []
    out.add_free(z4r)
    out.validate()
    assert all(sym != "d" for sym, _ in out.cells.values())
    assert not out.active_pairs() and not out.has_vicious_circle()
    return out


def build_mu() -> tuple[Net, Net, Net, Net, Net]:
    phi = Net()
    dnu0, dnu1, dnu2 = phi.add_cell("d")
    (enu0,) = phi.add_cell("e")
    phi.connect(dnu1, enu0)
    dd0, dd1, dd2 = phi.add_cell("d")
    zt0, zt1, zt2 = phi.add_cell("z")
    phi.connect(zt1, dnu2)
    phi.connect(zt2, dd2)
    add_U(phi, dd1, zt0)
    zb0, zb1, zb2 = phi.add_cell("z")
    phi.connect(zb1, dnu0)
    phi.connect(zb2, dd0)
    phi.add_free(zb0)
    phi.validate()

    sp = cutfree_code(phi)
    lp = lafont_code(sp)

    mu = phi.copy()
    [code_fp] = mu.add_copy_of(lp)
    code_nb = mu.wire.pop(code_fp)
    del mu.wire[code_nb]
    old_fp = mu.free[0]
    old_nb = mu.wire.pop(old_fp)
    del mu.wire[old_nb]
    zm0, zm1, zm2 = mu.add_cell("z")
    mu.connect(zm0, old_nb)
    mu.connect(zm2, code_nb)
    mu.free = []
    mu.add_free(zm1)
    mu.validate()

    # Extract mu1 from mu ->^1 delta(eps, mu1)
    cur = mu.copy()
    aps = cur.active_pairs()
    assert len(aps) == 1
    cur.step(*aps[0])
    d0 = cur.port_cell[cur.wire[cur.free[0]]][0]
    assert cur.cells[d0][0] == "d" and cur.port_cell[cur.wire[cur.free[0]]][1] == 0
    dp0, dp1, dp2 = cur.cells[d0][1]
    e1 = cur.port_cell[cur.wire[dp1]][0]
    assert cur.cells[e1][0] == "e"
    tail_nb = cur.wire.pop(dp2)
    del cur.wire[tail_nb]
    del cur.wire[dp1]
    del cur.wire[cur.cells[e1][1][0]]
    del cur.wire[dp0]
    del cur.wire[cur.free[0]]
    cur._del_cell(d0)
    cur._del_cell(e1)
    cur.free = []
    cur.add_free(tail_nb)
    cur.validate()
    mu1 = cur
    return phi, sp, lp, mu, mu1


def verify_decoders_and_unfolding(phi: Net, sp: Net, lp: Net, mu: Net, mu1: Net) -> None:
    assert len(phi.cells) == 11 and phi.is_connected() and not phi.has_vicious_circle() and not phi.active_pairs()
    assert len(sp.cells) == 13 and sp.is_connected() and not sp.has_vicious_circle() and not sp.active_pairs()
    assert len(lp.cells) == 19 and lp.is_connected() and not lp.has_vicious_circle() and not lp.active_pairs()
    assert len(mu.cells) == 31 and mu.is_connected() and not mu.has_vicious_circle() and len(mu.active_pairs()) == 1
    assert len(mu1.cells) == 27 and mu1.is_connected() and not mu1.has_vicious_circle() and len(mu1.active_pairs()) == 1

    # D[!§phi] ->* §phi
    dtest = lp.copy()
    z4r, z4l = add_tree(dtest, "z", 4)
    fp_nb = dtest.wire.pop(dtest.free[0])
    del dtest.wire[fp_nb]
    dtest.free = []
    dtest.connect(fp_nb, z4r)
    d0, d1, d2 = dtest.add_cell("d")
    dtest.connect(z4l[1], d0)
    dtest.connect(z4l[2], d1)
    dtest.connect(z4l[3], d2)
    dtest.add_free(z4l[0])
    dtest.validate()
    for _ in range(200):
        aps = dtest.active_pairs()
        if not aps:
            break
        dtest.step(*aps[0])
    assert dtest.canonical_key() == sp.canonical_key()

    # R[§phi] ->* phi
    rtest = sp.copy()
    zr0, zr1, zr2 = rtest.add_cell("z")
    fp_nb = rtest.wire.pop(rtest.free[0])
    del rtest.wire[fp_nb]
    rtest.free = []
    rtest.connect(fp_nb, zr0)
    rtest.add_free(zr1)
    zt0, zt1, zt2 = rtest.add_cell("z")
    rtest.connect(zr2, zt0)
    rtest.connect(zt1, zt2)
    rtest.validate()
    for _ in range(200):
        aps = rtest.active_pairs()
        if not aps:
            break
        rtest.step(*aps[0])
    assert rtest.canonical_key() == phi.canonical_key()

    # Exact 3-phase unfolding: mu1 ->^27 (U[!§phi^(1)] . !§phi^(2)) ->^12 mu ->^1 delta(eps, mu1)
    p = mu1.copy()
    fp_initial = p.port_cell[p.wire[p.free[0]]]
    p1_steps = 0
    while True:
        aps = [ap for ap in p.active_pairs() if not (ap[0] in (4, 5, 6, 7, 8, 9, 3) or ap[1] in (4, 5, 6, 7, 8, 9, 3))]
        if not aps:
            break
        assert p.port_cell[p.wire[p.free[0]]] == fp_initial
        p.step(*aps[0])
        p1_steps += 1
    assert p1_steps == 27 and len(p.active_pairs()) == 1 and len(p.cells) == 45

    p2_steps = 0
    while True:
        aps = [ap for ap in p.active_pairs() if 3 not in ap]
        if not aps:
            break
        assert p.port_cell[p.wire[p.free[0]]] == fp_initial
        p.step(*aps[0])
        p2_steps += 1
    assert p2_steps == 12 and p.canonical_key() == mu.canonical_key()

    p.step(*p.active_pairs()[0])
    tgt = Net()
    td0, td1, td2 = tgt.add_cell("d")
    (te0,) = tgt.add_cell("e")
    tgt.connect(td1, te0)
    [mfp] = tgt.add_copy_of(mu1)
    mnb = tgt.wire.pop(mfp)
    del tgt.wire[mnb]
    tgt.connect(td2, mnb)
    tgt.add_free(td0)
    tgt.validate()
    assert p.canonical_key() == tgt.canonical_key()

    # Also verify mu ->^40 delta(eps, mu) directly (1 step + 27 + 12 = 40) with canonical isomorphism
    m = mu.copy()
    m.step(*m.active_pairs()[0])
    assert len(m.cells) == 29
    # Unfold remaining 39 steps strictly inside the tail mu_1 using the exact 27+12 phase order
    d0 = m.port_cell[m.wire[m.free[0]]][0]
    e1 = m.port_cell[m.wire[m.cells[d0][1][1]]][0]
    rem = 0
    skip1 = {d0, e1, 3, 4, 5, 6, 7, 8, 9}
    while True:
        aps = [ap for ap in m.active_pairs() if ap[0] not in skip1 and ap[1] not in skip1]
        if not aps:
            break
        m.step(*aps[0])
        rem += 1
    assert rem == 27
    skip2 = {d0, e1, 3}
    while True:
        aps = [ap for ap in m.active_pairs() if ap[0] not in skip2 and ap[1] not in skip2]
        if not aps:
            break
        m.step(*aps[0])
        rem += 1
    assert rem == 39
    tgt_full = Net()
    fd0, fd1, fd2 = tgt_full.add_cell("d")
    (fe0,) = tgt_full.add_cell("e")
    tgt_full.connect(fd1, fe0)
    [mf_fp] = tgt_full.add_copy_of(mu)
    mf_nb = tgt_full.wire.pop(mf_fp)
    del tgt_full.wire[mf_nb]
    tgt_full.connect(fd2, mf_nb)
    tgt_full.add_free(fd0)
    tgt_full.validate()
    assert m.canonical_key() == tgt_full.canonical_key()
    print(f"UNFOLDING_OK phi=11 §phi=13 !§phi=19 mu=31 mu1=27 p1={p1_steps} p2={p2_steps} total={1 + rem}")


def verify_outer_certificate() -> None:
    tags = {
        "W_d": ("d", ("w", "w", "w")),
        "W_z": ("z", ("w", "w", "w")),
        "W_e": ("e", ("w",)),
        "F": ("f", ("w",)),
        "Od": ("d", ("o", "s", "s")),
        "Oe": ("e", ("o",)),
        "M": ("M", ("o",)),
        "Ein": ("e", ("m",)),
        "Zin": ("z", ("m", "r", "r")),
    }
    colors = {"w", "o", "s", "m", "r"}
    compat: set[tuple[str, str]] = set()
    for a, b in [
        ("w", "w"), ("w", "o"), ("w", "r"),
        ("o", "o"), ("o", "s"), ("o", "m"), ("o", "r"),
        ("s", "r"), ("m", "r"), ("r", "r"),
    ]:
        compat.add((a, b))
        compat.add((b, a))

    def nb(c: str) -> set[str]:
        return {x for x in colors if (c, x) in compat}

    # Safety: no black z has p0 compatible with w; no (m, m) active pair.
    # Also verify IN/OUT DAG partition: IN={s,m}, OUT={o,r}, {s,m} x {s,m,w} disjoint from COMPAT.
    assert ("m", "w") not in compat and ("m", "m") not in compat
    for a in ("s", "m"):
        for b in ("s", "m", "w"):
            assert (a, b) not in compat, f"DAG partition violation: ({a}, {b})"
    for t, (sym, ps) in tags.items():
        if sym == "z" and t != "W_z":
            assert (ps[0], "w") not in compat
    # Init and macro rule M(o) -> Od(Oe, M).
    assert ("o", "w") in compat and ("s", "o") in compat

    # Exact explicit witnesses from Lemma 2 of COUNTEREXAMPLE.md (incl. white-white rules).
    erase_witness = {
        ("W_e", "W_d"): "W_e",
        ("W_e", "W_z"): "W_e",
        ("W_e", "Od"): "Ein",
        ("Oe", "Od"): "Oe",
        ("Oe", "W_d"): "Oe",
        ("Oe", "W_z"): "Oe",
        ("Oe", "Zin"): "Oe",
        ("Ein", "Od"): "Ein",
    }
    comm_witness = {
        ("W_d", "W_z"): ("W_d", "W_d", "W_z", "W_z"),
        ("Od", "W_z"): ("Od", "Od", "Zin", "Zin"),
        ("Od", "Zin"): ("Od", "Od", "Zin", "Zin"),
    }

    checked = 0
    selfwire_checked = 0
    for t1, (s1, p1) in tags.items():
        for t2, (s2, p2) in tags.items():
            if t1 > t2 or s1 == "f" or s2 == "f" or (p1[0], p2[0]) not in compat:
                continue
            if s1 == "M" or s2 == "M":
                continue
            checked += 1
            if s1 == s2:
                if s1 == "e":
                    continue
                # Normal distinct aux wires
                for idx in (1, 2):
                    for u in nb(p1[idx]):
                        for v in nb(p2[idx]):
                            assert (u, v) in compat, f"ANNIH {t1}+{t2} idx={idx}: {u}-{v}"
                # Self-wired aux patterns: p1[1]-p1[2] and/or p2[1]-p2[2]
                if (p1[1], p1[2]) in compat:
                    selfwire_checked += 1
                    for u in nb(p2[1]):
                        for v in nb(p2[2]):
                            assert (u, v) in compat, f"ANNIH_SW1 {t1}+{t2}: {u}-{v}"
                if (p2[1], p2[2]) in compat:
                    selfwire_checked += 1
                    for u in nb(p1[1]):
                        for v in nb(p1[2]):
                            assert (u, v) in compat, f"ANNIH_SW2 {t1}+{t2}: {u}-{v}"
                # Cross-wiring p1[1]-p2[2] and/or p1[2]-p2[1]
                if (p1[1], p2[2]) in compat:
                    selfwire_checked += 1
                    for u in nb(p2[1]):
                        for v in nb(p1[2]):
                            assert (u, v) in compat, f"ANNIH_SWX1 {t1}+{t2}: {u}-{v}"
                if (p1[2], p2[1]) in compat:
                    selfwire_checked += 1
                    for u in nb(p1[1]):
                        for v in nb(p2[2]):
                            assert (u, v) in compat, f"ANNIH_SWX2 {t1}+{t2}: {u}-{v}"
            elif s1 == "e" or s2 == "e":
                te, tb = (t1, t2) if s1 == "e" else (t2, t1)
                ne = erase_witness[(te, tb)]
                pb = tags[tb][1]
                for idx in (1, 2):
                    for u in nb(pb[idx]):
                        assert (tags[ne][1][0], u) in compat, f"ERASE {te}+{tb}->{ne}: {u}"
                if (pb[1], pb[2]) in compat:
                    selfwire_checked += 1
                    assert (tags[ne][1][0], tags[ne][1][0]) in compat
            else:
                td, tz = (t1, t2) if s1 == "d" else (t2, t1)
                d1, d2, z1, z2 = comm_witness[(td, tz)]
                pd, pz = tags[td][1], tags[tz][1]
                assert all((tags[d1][1][0], u) in compat for u in nb(pz[1]))
                assert all((tags[d2][1][0], u) in compat for u in nb(pz[2]))
                assert all((tags[z1][1][0], u) in compat for u in nb(pd[1]))
                assert all((tags[z2][1][0], u) in compat for u in nb(pd[2]))
                assert (tags[d1][1][1], tags[z1][1][1]) in compat
                assert (tags[d1][1][2], tags[z2][1][1]) in compat
                assert (tags[d2][1][1], tags[z1][1][2]) in compat
                assert (tags[d2][1][2], tags[z2][1][2]) in compat
                if (pd[1], pd[2]) in compat:
                    selfwire_checked += 1
                    assert (tags[z1][1][0], tags[z2][1][0]) in compat
                if (pz[1], pz[2]) in compat:
                    selfwire_checked += 1
                    assert (tags[d1][1][0], tags[d2][1][0]) in compat
                if (pd[1], pz[1]) in compat:
                    selfwire_checked += 1
                    assert (tags[z1][1][0], tags[d1][1][0]) in compat
                if (pd[1], pz[2]) in compat:
                    selfwire_checked += 1
                    assert (tags[z1][1][0], tags[d2][1][0]) in compat
                if (pd[2], pz[1]) in compat:
                    selfwire_checked += 1
                    assert (tags[z2][1][0], tags[d1][1][0]) in compat
                if (pd[2], pz[2]) in compat:
                    selfwire_checked += 1
                    assert (tags[z2][1][0], tags[d2][1][0]) in compat
    assert checked == 19 and selfwire_checked == 26, f"checked={checked} selfwire={selfwire_checked}"
    print(f"OUTER_CERT_OK rules_checked={checked} selfwire_cases={selfwire_checked} colors={len(colors)} tags={len(tags)}")


def verify_mu1_and_contexts(mu: Net, mu1: Net) -> None:
    rng = random.Random(20261223)

    # 1. 2000 seeded random interleavings of mu1 until principal port hits free port.
    seen_fp: set[tuple[str, int]] = set()
    for _ in range(2000):
        net = mu1.copy()
        for _ in range(100):
            c, idx = net.port_cell[net.wire[net.free[0]]]
            sym = net.cells[c][0]
            seen_fp.add((sym, idx))
            if idx == 0:
                assert sym == "d", f"Unexpected principal port {sym} at free port"
                break
            aps = net.active_pairs()
            assert aps
            net.step(*rng.choice(aps))
        else:
            raise AssertionError("mu1 did not expose d.p0 within 100 steps")
    assert seen_fp == {("d", 0), ("d", 1), ("z", 1)}

    # 2. 3000-state BFS of mu1 (stopping when idx == 0).
    seen_keys: set[object] = {mu1.canonical_key()}
    dq = deque([mu1])
    bfs_fp: set[tuple[str, int]] = set()
    while dq and len(seen_keys) < 3000:
        net = dq.popleft()
        c, idx = net.port_cell[net.wire[net.free[0]]]
        sym = net.cells[c][0]
        bfs_fp.add((sym, idx))
        if idx == 0:
            assert sym == "d"
            continue
        for a, b in net.active_pairs():
            nxt = net.copy()
            nxt.step(a, b)
            try:
                k: object = nxt.canonical_key()
            except AssertionError:
                k = ("DISCONN", len(nxt.cells), tuple(sorted(nxt.active_pairs())))
            if k not in seen_keys:
                seen_keys.add(k)
                dq.append(nxt)
    assert bfs_fp <= {("d", 0), ("d", 1), ("z", 1)}

    # 3. 400 seeded random colored contexts x 100 random beta steps:
    #    zero black-zeta principal ports on W/F boundaries.
    for _ in range(400):
        cn = ColoredNet()
        nc = rng.randint(1, 6)
        pool: list[int] = []
        for _ in range(nc):
            sym = rng.choice(["d", "z", "z", "d", "e"])
            pool.extend(cn.add_cell_c(sym, "W"))
        pmap: dict[int, int] = {}
        for _, (sym, ports) in mu.cells.items():
            ncid = cn.next_c
            cn.next_c += 1
            nports = tuple(cn.fresh_port() for _ in ports)
            cn.cells[ncid] = (sym, nports)
            cn.color[ncid] = "B"
            for idx, (op, np) in enumerate(zip(ports, nports)):
                pmap[op] = np
                cn.port_cell[np] = (ncid, idx)
        for p in mu.wire:
            if p not in pmap:
                pmap[p] = cn.fresh_port()
        seen_p: set[int] = set()
        for p, q in mu.wire.items():
            if p in seen_p:
                continue
            cn.connect(pmap[p], pmap[q])
            seen_p.add(p)
            seen_p.add(q)
        m_fp = pmap[mu.free[0]]
        m_nb = cn.wire.pop(m_fp)
        del cn.wire[m_nb]
        rng.shuffle(pool)
        cn.connect(m_nb, pool.pop())
        nf = rng.randint(1, min(3, len(pool))) if pool else 0
        while len(pool) - nf >= 2:
            cn.connect(pool.pop(), pool.pop())
        for p in pool:
            cn.add_free(p)
        cn.validate()
        for _ in range(100):
            assert not cn.has_bad_black_z_boundary()
            aps = cn.active_pairs()
            if not aps:
                break
            cn.step_c(*rng.choice(aps))

    # 4. Concrete visibility checks comparing C[mu] vs C[E_1] (incl. Fig. 16 left & right):
    #    (a) C = id_1 (port 0 visible in both)
    #    (b) C = zeta(aux1=free0, aux2=free1), principal plugged to input (both ports visible in both)
    #    (c) C = delta(aux1=free0, aux2=free1), principal plugged to input (both ports visible in both)
    #    (d) C = zeta(aux1=d2.p0, aux2=d2.p1, d2.p2=free0), principal plugged to input (free0 visible in both)
    #    (e) C = delta(p0=free0, p1=input, p2=free1) (Fig. 16 right: free1 visible via tree rooted at free0)
    def run_vis(build_ctx: str) -> tuple[bool, ...]:
        outs: list[tuple[bool, ...]] = []
        for use_mu in (False, True):
            net = Net()
            if use_mu:
                [in_fp] = net.add_copy_of(mu)
                in_port = net.wire.pop(in_fp)
                del net.wire[in_port]
            else:
                (in_port,) = net.add_cell("e")
            if build_ctx == "id":
                net.add_free(in_port)
            elif build_ctx == "z_fork":
                z0, z1, z2 = net.add_cell("z")
                net.connect(z0, in_port)
                net.add_free(z1)
                net.add_free(z2)
            elif build_ctx == "d_fork":
                d0, d1, d2 = net.add_cell("d")
                net.connect(d0, in_port)
                net.add_free(d1)
                net.add_free(d2)
            elif build_ctx == "z_nested":
                z0, z1, z2 = net.add_cell("z")
                d0, d1, d2 = net.add_cell("d")
                net.connect(z0, in_port)
                net.connect(z1, d0)
                net.connect(z2, d1)
                net.add_free(d2)
            elif build_ctx == "fig16_right":
                d0, d1, d2 = net.add_cell("d")
                net.connect(d1, in_port)
                net.add_free(d0)
                net.add_free(d2)
            net.validate()
            vis = [False] * len(net.free)
            for _ in range(80):
                for i in range(len(net.free)):
                    if net.is_immediately_visible(i):
                        vis[i] = True
                aps = net.active_pairs()
                if not aps or all(vis):
                    break
                net.step(*aps[0])
            outs.append(tuple(vis))
        assert outs[0] == outs[1] and all(outs[0]), f"vis mismatch on {build_ctx}: {outs}"
        return outs[0]

    for ctx in ("id", "z_fork", "d_fork", "z_nested", "fig16_right"):
        run_vis(ctx)

    # 5. Box-isolation sanity check (Lemma 3): on C[mu^{[k+1]}], <= k random steps
    #    never contract the innermost spine cell d_1 and keep d_1.p_2 wired to mu_in.
    for _ in range(150):
        k = rng.randint(1, 6)
        net = Net()
        nc = rng.randint(1, 5)
        pool = []
        for _ in range(nc):
            pool.extend(net.add_cell(rng.choice(["d", "z", "z", "d", "e"])))
        before_mu = set(net.cells.keys())
        [in_fp] = net.add_copy_of(mu)
        inner_cells = set(net.cells.keys()) - before_mu
        cur_port = net.wire.pop(in_fp)
        del net.wire[cur_port]
        d1_cid = -1
        for j in range(k + 1):
            dp0, dp1, dp2 = net.add_cell("d")
            (ep0,) = net.add_cell("e")
            net.connect(dp1, ep0)
            net.connect(dp2, cur_port)
            if j == 0:
                d1_cid = net.port_cell[dp0][0]
            cur_port = dp0
        rng.shuffle(pool)
        net.connect(cur_port, pool.pop())
        nf = rng.randint(1, min(3, len(pool))) if pool else 0
        while len(pool) - nf >= 2:
            net.connect(pool.pop(), pool.pop())
        for p in pool:
            net.add_free(p)
        net.validate()
        for _ in range(k):
            assert d1_cid in net.cells
            assert net.port_cell[net.wire[net.cells[d1_cid][1][2]]][0] in inner_cells
            aps = net.active_pairs()
            if not aps:
                break
            c1, c2 = rng.choice(aps)
            assert c1 != d1_cid and c2 != d1_cid
            in1, in2 = c1 in inner_cells, c2 in inner_cells
            assert in1 == in2, "Active pair crossed d_1.p_2 cut wire!"
            before_step = set(net.cells.keys())
            net.step(c1, c2)
            created = set(net.cells.keys()) - before_step
            if in1:
                inner_cells.discard(c1)
                inner_cells.discard(c2)
                inner_cells |= created
        assert d1_cid in net.cells
        assert net.port_cell[net.wire[net.cells[d1_cid][1][2]]][0] in inner_cells

    print(f"MU1_AND_CONTEXTS_OK fuzz=2000 bfs={len(seen_keys)} colored=400 vis_tests=5 box_iso=150")


def verify_secondary_remark() -> None:
    o_loop = Net()
    o_loop.add_loop()
    o_loop.validate()
    assert len(o_loop.free) == 0 and o_loop.has_loop() and o_loop.has_vicious_circle() and not o_loop.active_pairs()

    o_vc = Net()
    c1 = o_vc.add_cell("d")
    c2 = o_vc.add_cell("d")
    o_vc.connect(c1[0], c2[1])
    o_vc.connect(c2[0], c1[1])
    o_vc.connect(c1[2], c2[2])
    o_vc.validate()
    assert len(o_vc.free) == 0 and not o_vc.has_loop() and o_vc.has_vicious_circle() and not o_vc.active_pairs()
    print("SECONDARY_REMARK_OK o_loop_vc=True o_vc_loop_free=True o_vc_vc=True")


def main() -> int:
    ast_audit_self()
    phi, sp, lp, mu, mu1 = build_mu()
    verify_decoders_and_unfolding(phi, sp, lp, mu, mu1)
    verify_outer_certificate()
    verify_mu1_and_contexts(mu, mu1)
    verify_secondary_remark()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
