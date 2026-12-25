"""Zero-float exact verifier for marshall-1503.06687-asym-osd-poly.

Verifies:
1. Lemma 1 (weight decrease, confluence across reduction orders, h_+ invariance,
   strict tree-size inequalities, and top-symbol rigidity).
2. Lemma 2 (exactness of P(t) and F(t) under R-normalization and under arbitrary
   R-normalized substitutions, including DAG inputs without expanding t↓_R).
3. Persistent AVL-SLP store: balance invariant |h(L) - h(R)| <= 1, exact height
   bound F_{h+2} <= ||A||, exact concatenation and suffix extraction.
4. Full Section 5.2 algorithm (with F_free constants & binary symbol f, equal-length
   mismatches, Step-2 merge processed-clear, top-down Step 4a D-sweep, Step 4b/4c
   composition/splitting, and Step 5 is_plus readout) cross-checked against:
   - exact Tidén-Arnborg reference solver on 3,000 random systems (incl. +/*-biased
     and f/const systems) + crafted edge-case suite (incl. explicit asymmetric
     unitarity / mgu checks), and
   - Marshall-Meadows-Narendran exponential family sigma'(n) for n = 1..25
     (uncompressed label lengths up to 2^27 - 1 = 134,217,727, AVL-SLP verified
     with zero decompression).
"""

import ast
import random
import sys


# --- Term helpers: ("var", name), ("const", name), ("f", a, b), ("+", a, b), ("*", a, b) ---

def weight(t):
    tag = t[0]
    if tag in ("var", "const"):
        return 2
    if tag == "f":
        return 2 + weight(t[1]) + weight(t[2])
    if tag == "+":
        return weight(t[1]) + weight(t[2]) + 1
    return weight(t[1]) * weight(t[2])


def h_plus(t):
    tag = t[0]
    if tag in ("var", "const", "f"):
        return 0
    if tag == "+":
        return 1 + max(h_plus(t[1]), h_plus(t[2]))
    return h_plus(t[2])


def tree_size(t):
    if t[0] in ("var", "const"):
        return 1
    return 1 + tree_size(t[1]) + tree_size(t[2])


def vars_of(t):
    if t[0] == "var":
        return frozenset([t[1]])
    if t[0] == "const":
        return frozenset()
    return vars_of(t[1]) | vars_of(t[2])


def is_irred(t):
    tag = t[0]
    if tag in ("var", "const"):
        return True
    if tag in ("+", "f"):
        return is_irred(t[1]) and is_irred(t[2])
    return t[2][0] != "+" and is_irred(t[1]) and is_irred(t[2])


def step_lo(t):
    """Leftmost-outermost R-step; returns (new_t, True) or (t, False)."""
    tag = t[0]
    if tag in ("var", "const"):
        return t, False
    if tag == "*" and t[2][0] == "+":
        x, y, z = t[1], t[2][1], t[2][2]
        return ("+", ("*", x, y), ("*", x, z)), True
    nl, ch = step_lo(t[1])
    if ch:
        return (tag, nl, t[2]), True
    nr, ch = step_lo(t[2])
    if ch:
        return (tag, t[1], nr), True
    return t, False


def step_ri(t):
    """Rightmost-innermost R-step; returns (new_t, True) or (t, False)."""
    tag = t[0]
    if tag in ("var", "const"):
        return t, False
    nr, ch = step_ri(t[2])
    if ch:
        return (tag, t[1], nr), True
    nl, ch = step_ri(t[1])
    if ch:
        return (tag, nl, t[2]), True
    if tag == "*" and t[2][0] == "+":
        x, y, z = t[1], t[2][1], t[2][2]
        return ("+", ("*", x, y), ("*", x, z)), True
    return t, False


def norm_term(t):
    tag = t[0]
    if tag in ("var", "const"):
        return t
    if tag in ("+", "f"):
        return (tag, norm_term(t[1]), norm_term(t[2]))
    a = norm_term(t[1])
    b = norm_term(t[2])
    if b[0] == "+":
        return ("+", norm_term(("*", a, b[1])), norm_term(("*", a, b[2])))
    return ("*", a, b)


def apply_sub(t, fn):
    tag = t[0]
    if tag == "var":
        return fn(t[1])
    if tag == "const":
        return t
    return (tag, apply_sub(t[1], fn), apply_sub(t[2], fn))


def plus_leaves(t):
    if t[0] == "var":
        return frozenset([t[1]])
    if t[0] == "+":
        return plus_leaves(t[1]) | plus_leaves(t[2])
    return frozenset()


def forbidden_vars(t):
    tag = t[0]
    if tag in ("var", "const"):
        return frozenset()
    if tag in ("+", "f"):
        return forbidden_vars(t[1]) | forbidden_vars(t[2])
    return forbidden_vars(t[1]) | forbidden_vars(t[2]) | plus_leaves(t[2])


def forbidden_vars_dag(nodes, root_ids):
    """Linear-time top-down DAG computation of F(S) without normalizing t_i.
    Restricts strictly to nodes reachable from RHS root_ids (ignoring LHS-only nodes).
    nodes: dict id -> ("var", name) | ("const", name) | ("f", l, r) | ("+", l, r) | ("*", l, r)
    """
    rhs_reach = set()
    stk = [rid for rid in root_ids]
    while stk:
        u = stk.pop()
        if u in rhs_reach:
            continue
        rhs_reach.add(u)
        spec = nodes[u]
        if spec[0] in ("f", "+", "*"):
            stk.append(spec[1])
            stk.append(spec[2])
    marked = set()
    stack = []
    for nid in rhs_reach:
        spec = nodes[nid]
        if spec[0] == "*":
            r = spec[2]
            if r not in marked:
                marked.add(r)
                stack.append(r)
    forb = set()
    while stack:
        u = stack.pop()
        spec = nodes[u]
        if spec[0] == "var":
            forb.add(spec[1])
        elif spec[0] == "+":
            for ch in (spec[1], spec[2]):
                if ch not in marked:
                    marked.add(ch)
                    stack.append(ch)
    return frozenset(forb)


# --- Persistent AVL-SLP Store (zero-float, exact heights & lengths) ---

def fib_min_leaves(h):
    """Minimum leaves of an AVL tree of height h: F_{h+2} (F_2=1, F_3=2)."""
    a, b = 1, 2
    for _ in range(h):
        a, b = b, a + b
    return a


class AVLSLPStore:
    def __init__(self):
        self.prods = {}   # id -> ("t", label) | ("c", l, r)
        self.lens = {}    # id -> int >= 1
        self.heights = {} # id -> int >= 0
        self.vsets = {}   # id -> frozenset of labels
        self.term_cache = {}
        self.cat_cache = {}
        self.nxt = 1

    def term(self, a):
        if a in self.term_cache:
            return self.term_cache[a]
        i = self.nxt
        self.nxt += 1
        self.prods[i] = ("t", a)
        self.lens[i] = 1
        self.heights[i] = 0
        self.vsets[i] = frozenset([a])
        self.term_cache[a] = i
        return i

    def _raw_cat(self, a, b):
        key = (a, b)
        if key in self.cat_cache:
            return self.cat_cache[key]
        ha, hb = self.heights[a], self.heights[b]
        assert -1 <= ha - hb <= 1
        i = self.nxt
        self.nxt += 1
        self.prods[i] = ("c", a, b)
        self.lens[i] = self.lens[a] + self.lens[b]
        self.heights[i] = 1 + (ha if ha >= hb else hb)
        self.vsets[i] = self.vsets[a] | self.vsets[b]
        assert self.lens[i] >= fib_min_leaves(self.heights[i])
        self.cat_cache[key] = i
        return i

    def cat(self, a, b):
        """AVL-balanced persistent concatenation."""
        ha, hb = self.heights[a], self.heights[b]
        if -1 <= ha - hb <= 1:
            return self._raw_cat(a, b)
        if ha > hb + 1:
            _, al, ar = self.prods[a]
            if self.heights[al] >= self.heights[ar]:
                return self._raw_cat(al, self.cat(ar, b))
            _, arl, arr = self.prods[ar]
            return self._raw_cat(self.cat(al, arl), self.cat(arr, b))
        _, bl, br = self.prods[b]
        if self.heights[br] >= self.heights[bl]:
            return self._raw_cat(self.cat(a, bl), br)
        _, bll, blr = self.prods[bl]
        return self._raw_cat(self.cat(a, bll), self.cat(blr, br))

    def suffix(self, i, k):
        """AVL-balanced persistent suffix dropping first k symbols (0 < k < lens[i])."""
        assert 0 < k < self.lens[i]
        _, l, r = self.prods[i]
        ll = self.lens[l]
        if k == ll:
            return r
        if k < ll:
            return self.cat(self.suffix(l, k), r)
        return self.suffix(r, k - ll)

    def expand(self, i):
        """ONLY used for small-instance verification tests, never on exponential sigma'(n)."""
        p = self.prods[i]
        if p[0] == "t":
            return (p[1],)
        return self.expand(p[1]) + self.expand(p[2])


# --- Cycle checker shared by TA and Algorithm ---

def has_cycle_ld_lp(nodes, free_map, plus_map, lat_map, vset_fn, find_fn):
    # LD dependency graph (free, plus, lat, relation edges)
    g = {}
    for u in nodes:
        nb = []
        if u in free_map:
            nb.extend(free_map[u][1])
        if u in plus_map:
            nb.extend(plus_map[u])
        for pi, y in lat_map.get(u, ()):
            nb.append(y)
            for z in vset_fn(pi):
                nb.append(find_fn(z))
        g[u] = nb
    col = {}
    for s in nodes:
        if col.get(s, 0):
            continue
        st = [(s, 0)]
        while st:
            u, idx = st[-1]
            if idx == 0:
                col[u] = 1
            nb = g.get(u, ())
            if idx < len(nb):
                st[-1] = (u, idx + 1)
                v = nb[idx]
                c = col.get(v, 0)
                if c == 1:
                    return True
                if c == 0:
                    st.append((v, 0))
            else:
                col[u] = 2
                st.pop()
    # LP graph: ~_r equivalence classes via lat edges, directed edges via plus edges
    luf = {}

    def lf(x):
        while luf.get(x, x) != x:
            luf[x] = luf.get(luf[x], luf[x])
            x = luf[x]
        return x

    for u in nodes:
        for _, y in lat_map.get(u, ()):
            ru, ry = lf(u), lf(y)
            if ru != ry:
                luf[ru] = ry
    lpg = {}
    lpn = {lf(u) for u in nodes}
    for u in nodes:
        if u in plus_map:
            a, b = plus_map[u]
            lpg.setdefault(lf(u), []).extend([lf(a), lf(b)])
        if u in free_map:
            for y in free_map[u][1]:
                lpg.setdefault(lf(u), []).append(lf(y))
    col = {}
    for s in lpn:
        if col.get(s, 0):
            continue
        st = [(s, 0)]
        while st:
            u, idx = st[-1]
            if idx == 0:
                col[u] = 1
            nb = lpg.get(u, ())
            if idx < len(nb):
                st[-1] = (u, idx + 1)
                v = nb[idx]
                c = col.get(v, 0)
                if c == 1:
                    return True
                if c == 0:
                    st.append((v, 0))
            else:
                col[u] = 2
                st.pop()
    return False


# --- Section 5.2 Algorithm ---

def solve_asym_osd(eqs, forbidden, use_unary_len_oracle=False):
    """Exact Section 5.2 algorithm.
    When use_unary_len_oracle=True (asserted single-label SLP store, e.g. sigma'(n)),
    equality/prefix comparisons use only slp.lens[pi] (zero decompression).
    Otherwise (multi-label small test instances), slp.expand is used purely as the
    drop-in exact oracle for the polynomial-time Plandowski/Lifshits/Gascon SLP queries.
    """
    fi = [0]

    def fresh():
        fi[0] += 1
        return f"_F{fi[0]}"

    std_init = []
    uf = {}
    lvars = set()

    def find(x):
        while uf.get(x, x) != x:
            uf[x] = uf.get(uf[x], uf[x])
            x = uf[x]
        return x

    def fl(t):
        tag = t[0]
        if tag == "var":
            return t[1]
        v = fresh()
        if tag == "const":
            std_init.append((v, ("free", t[1], ())))
        elif tag == "f":
            a, b = fl(t[1]), fl(t[2])
            std_init.append((v, ("free", "f", (a, b))))
        elif tag == "+":
            a, b = fl(t[1]), fl(t[2])
            std_init.append((v, ("+", a, b)))
        else:
            z, y = fl(t[1]), fl(t[2])
            lvars.add(z)
            std_init.append((v, ("*", z, y)))
        return v

    def u_init(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return
        if rx in lvars and ry not in lvars:
            uf[ry] = rx
        elif ry in lvars and rx not in lvars:
            uf[rx] = ry
        elif rx.startswith("_F") and not ry.startswith("_F"):
            uf[rx] = ry
        else:
            uf[ry] = rx

    for l, r in eqs:
        u_init(fl(l), fl(r))

    stats = {"restarts": 0, "phases": 0, "max_nodes": 0, "max_edges": 0, "max_len": 0, "max_h": 0, "slp_rules": 0}
    init_m = None
    init_l = len({find(z) for z in lvars})

    for _restart in range(init_l + 2):
        slp = AVLSLPStore()
        cur_labels = {find(z) for z in lvars}
        if use_unary_len_oracle:
            assert len(cur_labels) <= 1

        def slp_eq(p1, p2):
            if slp.lens[p1] != slp.lens[p2]:
                return False
            if p1 == p2 or use_unary_len_oracle:
                return True
            return slp.expand(p1) == slp.expand(p2)

        def slp_mismatch(p1, p2):
            if p1 == p2 or use_unary_len_oracle:
                return None
            for a, b in zip(slp.expand(p1), slp.expand(p2)):
                if a != b:
                    return (a, b)
            return None

        free_map = {}
        plus_map = {}
        lat_map = {}
        nodes = set()
        eq_q = []

        def add_n(u):
            nodes.add(u)
            lat_map.setdefault(u, set())

        def load_free(rx, sym, args):
            if rx in free_map:
                fsym, fargs = free_map[rx]
                if fsym != sym or len(fargs) != len(args):
                    raise ValueError("clash")
                for a, b in zip(fargs, args):
                    eq_q.append((a, b))
            else:
                free_map[rx] = (sym, args)

        for x, rhs in std_init:
            rx = find(x)
            add_n(rx)
            if rhs[0] == "free":
                sym = rhs[1]
                args = tuple(find(a) for a in rhs[2])
                for a in args:
                    add_n(a)
                try:
                    load_free(rx, sym, args)
                except ValueError:
                    return False, "clash", stats, None
            elif rhs[0] == "+":
                a, b = find(rhs[1]), find(rhs[2])
                add_n(a)
                add_n(b)
                if rx in plus_map:
                    eq_q.append((a, plus_map[rx][0]))
                    eq_q.append((b, plus_map[rx][1]))
                else:
                    plus_map[rx] = (a, b)
            else:
                z, y = find(rhs[1]), find(rhs[2])
                add_n(z)
                add_n(y)
                lat_map[rx].add((slp.term(z), y))

        def get_classes():
            luf = {}

            def lf(x):
                while luf.get(x, x) != x:
                    luf[x] = luf.get(luf[x], luf[x])
                    x = luf[x]
                return x

            for u in nodes:
                for _, y in lat_map.get(u, ()):
                    ru, ry = lf(u), lf(y)
                    if ru != ry:
                        luf[ru] = ry
            cls = {}
            for u in nodes:
                cls.setdefault(lf(u), set()).add(u)
            return lf, cls

        def merge(u, v):
            ru, rv = find(u), find(v)
            if ru == rv:
                return False, False
            both = (ru in cur_labels and rv in cur_labels)
            if rv in cur_labels and ru not in cur_labels:
                ru, rv = rv, ru
            elif ru not in cur_labels and rv not in cur_labels and ru.startswith("_F") and not rv.startswith("_F"):
                ru, rv = rv, ru
            uf[rv] = ru
            if both:
                return True, True
            add_n(ru)
            add_n(rv)
            if rv in free_map:
                fsym, fargs = free_map.pop(rv)
                load_free(ru, fsym, fargs)
            if rv in plus_map:
                pa, pb = plus_map.pop(rv)
                if ru in plus_map:
                    eq_q.append((pa, plus_map[ru][0]))
                    eq_q.append((pb, plus_map[ru][1]))
                else:
                    plus_map[ru] = (pa, pb)
            if rv in lat_map:
                lat_map[ru] |= lat_map.pop(rv)
            for k in list(free_map):
                sym, args = free_map[k]
                if rv in args:
                    free_map[k] = (sym, tuple(ru if a == rv else a for a in args))
            for k in list(plus_map):
                a, b = plus_map[k]
                if a == rv or b == rv:
                    plus_map[k] = (ru if a == rv else a, ru if b == rv else b)
            for k in list(lat_map):
                if lat_map[k]:
                    lat_map[k] = {(p, ru if y == rv else y) for p, y in lat_map[k]}
            nodes.discard(rv)
            return False, True

        def check_clash_cycles():
            for u in nodes:
                if u in free_map and (u in plus_map or lat_map[u]):
                    return "clash"
            if has_cycle_ld_lp(nodes, free_map, plus_map, lat_map, lambda p: slp.vsets[p], find):
                return "cycle"
            return None

        try:
            restarting = False
            processed_nodes = set()
            _, init_cls = get_classes()
            prev_m = len(init_cls)
            if init_m is None:
                init_m = prev_m
            while True:
                # Step 2
                while True:
                    while eq_q:
                        rs, _ = merge(*eq_q.pop())
                        if rs:
                            restarting = True
                            stats["restarts"] += 1
                            break
                    if restarting:
                        break
                    did = False
                    # dedup equal (pi, y)
                    for u in list(nodes):
                        kept = []
                        for p, y in list(lat_map[u]):
                            if any(y == ky and slp_eq(p, kp) for kp, ky in kept):
                                lat_map[u].remove((p, y))
                            else:
                                kept.append((p, y))
                    # Rule (iii)
                    for u in list(nodes):
                        lst = list(lat_map[u])
                        for i in range(len(lst)):
                            for j in range(i + 1, len(lst)):
                                p1, y1 = lst[i]
                                p2, y2 = lst[j]
                                if y1 != y2 and slp_eq(p1, p2):
                                    eq_q.append((y1, y2))
                                    did = True
                                    break
                            if did:
                                break
                        if did:
                            break
                    if did:
                        continue
                    # Rule (ii)
                    all_e = [(u, p, y) for u in nodes for p, y in lat_map[u]]
                    for i in range(len(all_e)):
                        u1, p1, y1 = all_e[i]
                        for j in range(i + 1, len(all_e)):
                            u2, p2, y2 = all_e[j]
                            if u1 != u2 and y1 == y2 and slp_eq(p1, p2):
                                eq_q.append((u1, u2))
                                did = True
                                break
                        if did:
                            break
                    if did:
                        continue
                    break
                if restarting:
                    break
                err = check_clash_cycles()
                if err:
                    return False, err, stats, None
                lf, cls = get_classes()
                if len(cls) < prev_m:
                    processed_nodes.clear()
                    prev_m = len(cls)
                    stats["phases"] += 1
                processed_cls = {c for c, ms in cls.items() if any(u in processed_nodes for u in ms)}
                stats["max_nodes"] = max(stats["max_nodes"], len(nodes))
                stats["max_edges"] = max(stats["max_edges"], sum(len(v) for v in lat_map.values()))
                # Step 4: choose maximal unprocessed class in LP+
                parents = {c: set() for c in cls}
                for u in nodes:
                    cu = lf(u)
                    if u in plus_map:
                        for ch in plus_map[u]:
                            parents[lf(ch)].add(cu)
                    if u in free_map:
                        for ch in free_map[u][1]:
                            parents[lf(ch)].add(cu)
                cand = None
                for c in cls:
                    if c not in processed_cls and all(p in processed_cls for p in parents[c]):
                        cand = c
                        break
                if cand is None:
                    # Assert solved-form invariants: out-deg <= 1 and all + pushed
                    for u in nodes:
                        assert len(lat_map[u]) <= 1
                    break
                mems = cls[cand]
                # Step 4a: top-down D-sweep on mems
                done_d = set()
                need_step2 = False
                while len(done_d) < len(mems):
                    rem = mems - done_d
                    has_inc = {y for u in rem for _, y in lat_map[u] if y in rem}
                    u = next(iter(rem - has_inc))
                    lst = sorted(lat_map[u], key=lambda t: slp.lens[t[0]])
                    if len(lst) >= 2:
                        kept_edges = [lst[0]]
                        for p2, y2 in lst[1:]:
                            p1, y1 = kept_edges[-1]
                            mm = slp_mismatch(p1, p2)
                            if mm is not None:
                                eq_q.append(mm)
                                need_step2 = True
                                break
                            if slp.lens[p1] == slp.lens[p2]:
                                if y1 == y2:
                                    lat_map[u].remove((p2, y2))
                                    continue
                                eq_q.append((y1, y2))
                                lat_map[u].remove((p2, y2))
                                need_step2 = True
                                break
                            kept_edges.append((p2, y2))
                        if need_step2:
                            break
                        if len(kept_edges) >= 2:
                            p1, y1 = kept_edges[0]
                            lat_map[u] = {(p1, y1)}
                            for pj, yj in kept_edges[1:]:
                                lat_map[y1].add((slp.suffix(pj, slp.lens[p1]), yj))
                            if check_clash_cycles() is not None:
                                return False, "cycle", stats, None
                    done_d.add(u)
                if need_step2:
                    continue
                # Step 4b: unique sink & compose
                out_e = {u: next(iter(lat_map[u])) for u in mems if lat_map[u]}
                sinks = mems - set(out_e.keys())
                assert len(sinks) == 1
                sk = next(iter(sinks))
                hat = {}

                def get_hat(u):
                    if u in hat:
                        return hat[u]
                    p, y = out_e[u]
                    hat[u] = p if y == sk else slp.cat(p, get_hat(y))
                    return hat[u]

                for u in mems:
                    if u != sk:
                        p_u = get_hat(u)
                        stats["max_len"] = max(stats["max_len"], slp.lens[p_u])
                        stats["max_h"] = max(stats["max_h"], slp.heights[p_u])
                # Step 4c: Rules (viii) and (vii)
                u_plus = [u for u in mems if u != sk and u in plus_map]
                if u_plus:
                    if sk in free_map:
                        return False, "clash", stats, None
                    if sk not in plus_map:
                        w1, w2 = fresh(), fresh()
                        add_n(w1)
                        add_n(w2)
                        plus_map[sk] = (w1, w2)
                    w1, w2 = plus_map[sk]
                    for u in u_plus:
                        a, b = plus_map[u]
                        lat_map[a].add((hat[u], w1))
                        lat_map[b].add((hat[u], w2))
                processed_nodes |= mems
        except ValueError:
            return False, "clash", stats, None

        if not restarting:
            stats["slp_rules"] = len(slp.prods)
            # Step 5: exact is_plus readout
            pm = {}

            def is_plus(u):
                u = find(u)
                if u in pm:
                    return pm[u]
                if u in plus_map:
                    pm[u] = True
                else:
                    pm[u] = any(is_plus(y) for _, y in lat_map.get(u, ()))
                return pm[u]

            if any(is_plus(v) for v in forbidden):
                return False, "asym_fail", stats, (find, free_map, plus_map, lat_map, slp)
            return True, "ok", stats, (find, free_map, plus_map, lat_map, slp)
    raise AssertionError("Exceeded restart bound")


# --- Reference brute-force Tidén-Arnborg solver (small instances) ---

def ta_reference(eqs, forbidden):
    fi = [0]

    def fresh():
        fi[0] += 1
        return f"_T{fi[0]}"

    std = []
    uf = {}

    def f(x):
        while uf.get(x, x) != x:
            uf[x] = uf.get(uf[x], uf[x])
            x = uf[x]
        return x

    def un(x, y):
        rx, ry = f(x), f(y)
        if rx == ry:
            return
        if rx.startswith("_T") and not ry.startswith("_T"):
            uf[rx] = ry
        else:
            uf[ry] = rx

    def fl(t):
        if t[0] == "var":
            return t[1]
        v = fresh()
        if t[0] == "const":
            std.append((v, ("free", t[1], ())))
        elif t[0] == "f":
            std.append((v, ("free", "f", (fl(t[1]), fl(t[2])))))
        else:
            std.append((v, (t[0], fl(t[1]), fl(t[2]))))
        return v

    for l, r in eqs:
        un(fl(norm_term(l)), fl(norm_term(r)))

    def cyc(s):
        fm, pm, lm, nd = {}, {}, {}, set()
        for x, rhs in s:
            nd.add(x)
            if rhs[0] == "free":
                fm[x] = (rhs[1], rhs[2])
                nd.update(rhs[2])
            elif rhs[0] == "+":
                pm[x] = (rhs[1], rhs[2])
                nd.update((rhs[1], rhs[2]))
            else:
                lm.setdefault(x, set()).add((rhs[1], rhs[2]))
                nd.update((rhs[1], rhs[2]))
        return has_cycle_ld_lp(nd, fm, pm, lm, lambda z: (z,), lambda z: z)

    for _ in range(4000):
        by, ns, ch = {}, [], False
        for x, rhs in std:
            rx = f(x)
            if rhs[0] == "free":
                nr = ("free", rhs[1], tuple(f(a) for a in rhs[2]))
            else:
                nr = (rhs[0], f(rhs[1]), f(rhs[2]))
            if rx != x or nr != rhs:
                ch = True
            if (rx, nr) not in ns:
                ns.append((rx, nr))
        for x, nr in ns:
            by.setdefault(x, []).append(nr)
        std = ns
        prog = False
        for x, rhss in by.items():
            frs = [r for r in rhss if r[0] == "free"]
            ps = [r for r in rhss if r[0] == "+"]
            ms = [r for r in rhss if r[0] == "*"]
            if frs and (ps or ms):
                return False, "clash"
            if len({(r[1], len(r[2])) for r in frs}) > 1:
                return False, "clash"
            if len(frs) >= 2:
                for a, b in zip(frs[0][2], frs[1][2]):
                    un(a, b)
                std.remove((x, frs[1]))
                prog = True
                break
            if len(ps) >= 2:
                un(ps[0][1], ps[1][1])
                un(ps[0][2], ps[1][2])
                std.remove((x, ps[1]))
                prog = True
                break
            if len(ms) >= 2:
                un(ms[0][1], ms[1][1])
                un(ms[0][2], ms[1][2])
                std.remove((x, ms[1]))
                prog = True
                break
            if ps and ms:
                w1, w2 = fresh(), fresh()
                std.remove((x, ps[0]))
                std.append((ms[0][2], ("+", w1, w2)))
                std.append((ps[0][1], ("*", ms[0][1], w1)))
                std.append((ps[0][2], ("*", ms[0][1], w2)))
                prog = True
                break
        if prog or ch:
            if cyc(std):
                return False, "cycle"
            continue
        break
    else:
        return None, "timeout"
    if cyc(std):
        return False, "cycle"
    em = {x: r for x, r in std}
    memo = {}

    def ip(v):
        v = f(v)
        if v in memo:
            return memo[v]
        if v not in em or em[v][0] == "free":
            memo[v] = False
        elif em[v][0] == "+":
            memo[v] = True
        else:
            memo[v] = ip(em[v][2])
        return memo[v]

    if any(ip(v) for v in forbidden):
        return False, "asym_fail"
    return True, "ok"


def eval_mgu_small(model, var_name):
    find, free_map, plus_map, lat_map, slp = model
    memo = {}

    def go(u):
        u = find(u)
        if u in memo:
            return memo[u]
        if u in free_map:
            sym, args = free_map[u]
            res = ("const", sym) if not args else ("f", go(args[0]), go(args[1]))
        elif u in plus_map:
            a, b = plus_map[u]
            res = ("+", go(a), go(b))
        elif lat_map.get(u):
            p, y = next(iter(lat_map[u]))
            res = go(y)
            for z in reversed(slp.expand(p)):
                res = norm_term(("*", go(z), res))
        else:
            res = ("var", u)
        memo[u] = res
        return res

    return go(var_name)


def build_sigma_prime(n, extra_asym=None):
    """Definition sigma_2 (OSD_V3.tex L2741-2750)."""
    def X(k):
        return "X" if k == 0 else "X_" + "1" * k

    def X2(k):
        return "X_" + "1" * k + "2"

    def Y(k):
        return "Y" if k == 0 else "Y_" + "2" * k

    def Y1(k):
        return "Y_" + "2" * k + "1"

    eqs = [(("*", ("var", "T"), ("var", "Y")), ("var", "X"))]
    for i in range(n + 1):
        eqs.append((("+", ("var", X(i + 1)), ("var", X2(i))), ("var", X(i))))
        eqs.append((("+", ("var", Y1(i)), ("var", Y(i + 1))), ("var", Y(i))))
        eqs.append((("*", ("var", "T"), ("var", X2(i))), ("var", Y1(i))))
    if extra_asym is not None:
        eqs.append(extra_asym)
    return eqs


# --- Self-check AST: zero floats, zero divisions ---

def check_ast_clean(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned = {"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned:
            bad.append(("num_const", node.lineno))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append((type(node).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned:
            bad.append(("banned_name", node.id, node.lineno))
    assert not bad, f"AST violations: {bad}"


def main():
    check_ast_clean(__file__)
    rng = random.Random(20261224)
    vnames = ["x", "y", "z", "u", "v", "w"]

    def rand_term(d, p_f=1):
        if d == 0 or rng.randrange(10) < 3:
            if rng.randrange(10) < 2:
                return ("const", rng.choice(["a", "b"]))
            return ("var", rng.choice(vnames))
        choices = ["+", "*"] + (["f"] if p_f else [])
        return (rng.choice(choices), rand_term(d - 1, p_f), rand_term(d - 1, p_f))

    # Suite 1: Lemma 1 & Lemma 2 verification (500 random terms + DAG test)
    for _ in range(500):
        t = rand_term(3, p_f=1)
        # Leftmost-outermost & rightmost-innermost must terminate with strictly decreasing weight,
        # equal h_+, and identical normal form!
        cur = t
        while True:
            nxt, ch = step_lo(cur)
            if not ch:
                break
            assert weight(nxt) < weight(cur)
            assert h_plus(nxt) == h_plus(cur)
            cur = nxt
        nf_lo = cur
        cur = t
        while True:
            nxt, ch = step_ri(cur)
            if not ch:
                break
            assert weight(nxt) < weight(cur)
            assert h_plus(nxt) == h_plus(cur)
            cur = nxt
        nf_ri = cur
        nf = norm_term(t)
        assert nf_lo == nf_ri == nf and is_irred(nf)
        assert vars_of(nf) == vars_of(t)
        assert plus_leaves(nf) == plus_leaves(t)
        assert forbidden_vars(nf) == forbidden_vars(t)
        # Check random R-normalized substitution
        sub = {vn: norm_term(rand_term(2, p_f=1)) for vn in vnames}
        res_irred = is_irred(apply_sub(nf, lambda vn: sub[vn]))
        expected_irred = all(sub[vn][0] != "+" for vn in forbidden_vars(t))
        assert res_irred == expected_irred
        # Check Lemma 1(4) strict size inequalities
        s1, s2 = sub["x"], sub["y"]
        assert tree_size(norm_term(("+", s1, s2))) > max(tree_size(s1), tree_size(s2))
        assert tree_size(norm_term(("*", s1, s2))) > max(tree_size(s1), tree_size(s2))
        assert tree_size(norm_term(("f", s1, s2))) > max(tree_size(s1), tree_size(s2))
        # Check Lemma 1(2) forward top-symbol rigidity
        if nf[0] == "+":
            assert norm_term(apply_sub(t, lambda vn: sub[vn]))[0] == "+"
    # Exponential DAG test for Lemma 2(3): u_0 = x + y, u_k = u_{k-1} + u_{k-1}, root = a * u_30
    dag = {0: ("var", "x"), 1: ("var", "y"), 2: ("const", "a")}
    prev = 3
    dag[prev] = ("+", 0, 1)
    for k in range(30):
        nxt = prev + 1
        dag[nxt] = ("+", prev, prev)
        prev = nxt
    root = prev + 1
    dag[root] = ("*", 2, prev)
    assert forbidden_vars_dag(dag, [root]) == frozenset(["x", "y"])
    # Shared LHS/RHS DAG regression: LHS-only *-node must NOT pollute F(S)
    dag_shared = {0: ("var", "x"), 1: ("var", "y"), 2: ("const", "a"), 3: ("*", 2, 0)}
    assert forbidden_vars_dag(dag_shared, [1]) == frozenset()
    print("LEMMA1_2_OK terms=500 dag_depth=30")

    # Suite 2: AVL-SLP balance, concat, and suffix test
    slp = AVLSLPStore()
    sy = [slp.term(c) for c in ("A", "B", "C")]
    cur = sy[0]
    for i in range(1, 30):
        cur = slp.cat(cur, sy[i % 3])
    flat = slp.expand(cur)
    for k in range(1, len(flat)):
        sf = slp.suffix(cur, k)
        assert slp.expand(sf) == flat[k:]
        assert slp.heights[sf] <= 2 * slp.lens[sf].bit_length() + 1
    # Big non-expanded AVL-SLP concat/suffix check (length 2^25)
    big = sy[0]
    for _ in range(25):
        big = slp.cat(big, big)
    assert slp.lens[big] == (1 << 25)
    sf_big = slp.suffix(big, (1 << 24) + 12345)
    assert slp.lens[sf_big] == (1 << 25) - ((1 << 24) + 12345)
    assert slp.heights[sf_big] <= 2 * slp.lens[sf_big].bit_length() + 1
    print(f"AVL_SLP_OK big_len={slp.lens[big]} big_h={slp.heights[big]} sf_h={slp.heights[sf_big]}")

    # Suite 3: Crafted edge cases (incl. explicit asymmetric unifier check)
    crafted = [
        # (eqs, expected_ok, note)
        ([(("var", "U"), ("*", ("var", "V"), ("var", "W"))),
          (("var", "U"), ("+", ("var", "X"), ("var", "Y")))], False, "rule_e_direct"),
        ([(("var", "U"), ("*", ("var", "V"), ("var", "W"))),
          (("var", "W"), ("*", ("var", "P"), ("var", "Q"))),
          (("var", "U"), ("+", ("var", "X"), ("var", "Y")))], False, "indirect_lateral_plus"),
        ([(("var", "U"), ("*", ("var", "X"), ("var", "Y"))),
          (("var", "X"), ("+", ("var", "A"), ("var", "B")))], True, "left_factor_plus_allowed"),
        ([(("var", "U"), ("*", ("*", ("var", "A"), ("var", "B")), ("var", "C"))),
          (("var", "B"), ("+", ("var", "P"), ("var", "Q")))], False, "nested_left_right_child"),
        ([(("var", "K"), ("*", ("var", "A"), ("var", "Z"))),
          (("*" , ("var", "Z"), ("var", "Y")), ("var", "X")),
          (("+", ("var", "P"), ("var", "Q")), ("var", "X"))], True, "label_var_stays_free"),
        ([(("var", "K"), ("*", ("var", "A"), ("var", "Z"))),
          (("var", "X"), ("*", ("var", "Z"), ("var", "Y"))),
          (("var", "X"), ("+", ("var", "P"), ("var", "Q")))], False, "label_ok_but_Y_in_F"),
        ([(("var", "U"), ("*", ("var", "Z1"), ("var", "Y1"))),
          (("var", "U"), ("*", ("var", "Z2"), ("var", "Y2"))),
          (("var", "Y1"), ("+", ("var", "A"), ("var", "B")))], False, "eq_len_merge_triggers_plus"),
        ([(("var", "U"), ("*", ("var", "Z1"), ("*", ("var", "Z2"), ("var", "Y")))),
          (("var", "U"), ("*", ("var", "Z2"), ("*", ("var", "Z1"), ("var", "Y")))),
          (("var", "Z1"), ("+", ("var", "A"), ("var", "B")))], True, "label_var_restart_plus_left"),
        ([(("f", ("var", "X"), ("var", "Y")), ("f", ("const", "a"), ("var", "Z"))),
          (("var", "U"), ("*", ("var", "A"), ("var", "Y"))),
          (("var", "Z"), ("+", ("var", "P"), ("var", "Q")))], False, "free_sym_propagates_plus"),
        ([(("f", ("var", "X"), ("var", "Y")), ("f", ("const", "a"), ("var", "Z"))),
          (("var", "U"), ("*", ("var", "A"), ("var", "Y"))),
          (("var", "Z"), ("const", "b"))], True, "free_sym_const_ok"),
        ([(("var", "X"), ("+", ("var", "X1"), ("var", "X2"))),
          (("var", "X"), ("*", ("var", "V"), ("var", "X2")))], False, "lp_cycle"),
        ([(("var", "U"), ("*", ("var", "V"), ("var", "W"))),
          (("var", "V"), ("*", ("var", "W"), ("var", "U")))], False, "ld_relation_cycle"),
        # Rule (e) via label mismatch forcing Z1=Z2 where Z2=a+b
        ([(("var", "U"), ("*", ("var", "Z1"), ("var", "Y"))),
          (("var", "U"), ("*", ("var", "Z2"), ("var", "Y"))),
          (("var", "Z1"), ("+", ("var", "A"), ("var", "B"))),
          (("var", "K"), ("*", ("var", "P"), ("var", "Z2")))], False, "restart_label_plus_in_F"),
        # Same equation pair with Z1, Z2 only on LHS of =^↓ -> SAT (left factor + allowed!)
        ([(("*" , ("var", "Z1"), ("var", "Y")), ("var", "U")),
          (("*" , ("var", "Z2"), ("var", "Y")), ("var", "U")),
          (("+", ("var", "A"), ("var", "B")), ("var", "Z1"))], True, "restart_label_plus_lhs_ok"),
        # AUDIT.md CE1_sym: free-edge downward propagation across classes (symmetrically UNSAT)
        ([(("*", ("var", "Z1"), ("var", "s1")), ("var", "p1")),
          (("*", ("var", "Z2"), ("var", "s1")), ("var", "p2")),
          (("const", "a"), ("var", "Z1")),
          (("const", "b"), ("var", "Z2")),
          (("*", ("var", "Z3"), ("var", "m0")), ("var", "x0")),
          (("*", ("var", "Z3"), ("var", "s0")), ("var", "m0")),
          (("+", ("var", "u1"), ("var", "d0")), ("var", "x0")),
          (("+", ("var", "v2"), ("var", "d1")), ("var", "s0")),
          (("*", ("var", "Z3"), ("var", "v1")), ("var", "u1")),
          (("*", ("var", "Z3"), ("var", "v3")), ("var", "v1")),
          (("f", ("var", "p1"), ("var", "p1")), ("var", "v2")),
          (("f", ("var", "p2"), ("var", "p2")), ("var", "v3"))], False, "ce1_sym_free_lp_plus"),
        # AUDIT.md CE2_asym: free-edge downward propagation (sym SAT, asym UNSAT via Z2 in F(S))
        ([(("*", ("var", "Z1"), ("var", "s1")), ("var", "p1")),
          (("*", ("var", "Z2"), ("var", "s1")), ("var", "p2")),
          (("+", ("var", "A"), ("var", "B")), ("var", "Z1")),
          (("var", "K"), ("*", ("var", "Q"), ("var", "Z2"))),
          (("*", ("var", "Z3"), ("var", "m0")), ("var", "x0")),
          (("*", ("var", "Z3"), ("var", "s0")), ("var", "m0")),
          (("+", ("var", "u1"), ("var", "d0")), ("var", "x0")),
          (("+", ("var", "v2"), ("var", "d1")), ("var", "s0")),
          (("*", ("var", "Z3"), ("var", "v1")), ("var", "u1")),
          (("*", ("var", "Z3"), ("var", "v3")), ("var", "v1")),
          (("f", ("var", "p1"), ("var", "p1")), ("var", "v2")),
          (("f", ("var", "p2"), ("var", "p2")), ("var", "v3"))], False, "ce2_asym_free_lp_plus"),
    ]
    for eqs, exp_ok, note in crafted:
        forb = frozenset().union(*(forbidden_vars(r) for _, r in eqs))
        ok, why, _, model = solve_asym_osd(eqs, forb)
        ta_ok, ta_why = ta_reference(eqs, forb)
        assert ok == exp_ok == ta_ok, f"crafted {note}: got {(ok, why)}, ta={(ta_ok, ta_why)}"
        if ok:
            for l, r in eqs:
                assert norm_term(apply_sub(l, lambda v: eval_mgu_small(model, v))) == \
                       norm_term(apply_sub(r, lambda v: eval_mgu_small(model, v)))
                assert is_irred(apply_sub(norm_term(r), lambda v: eval_mgu_small(model, v)))
    print(f"CRAFTED_OK cases={len(crafted)}")

    # Suite 4: 3,000 random systems cross-checked against brute-force TA + explicit mgu verification
    counts = {"ok": 0, "asym_fail": 0, "clash": 0, "cycle": 0, "skipped_to": 0}
    for i in range(3000):
        use_f = 1 if i < 1500 else 0  # half with f, half pure {+, *, consts}
        neq = rng.randint(1, 4)
        eqs = [(rand_term(3 if i < 1000 else 2, p_f=use_f), rand_term(3 if i < 1000 else 2, p_f=use_f))
               for _ in range(neq)]
        forb = frozenset().union(*(forbidden_vars(r) for _, r in eqs))
        ta_ok, ta_why = ta_reference(eqs, forb)
        if ta_ok is None:
            counts["skipped_to"] += 1
            continue
        ok, why, _, model = solve_asym_osd(eqs, forb)
        assert ok == ta_ok, f"mismatch {i}: alg={(ok, why)} ta={(ta_ok, ta_why)} eqs={eqs}"
        counts[why] += 1
        if ok:
            for l, r in eqs:
                assert norm_term(apply_sub(l, lambda v: eval_mgu_small(model, v))) == \
                       norm_term(apply_sub(r, lambda v: eval_mgu_small(model, v))), f"unifier fail {i}"
                assert is_irred(apply_sub(norm_term(r), lambda v: eval_mgu_small(model, v))), f"irred fail {i}"
        elif why == "asym_fail":
            # Verify symmetric mgu genuinely fails irreducibility on at least one RHS
            ok_sym, _, _, m_sym = solve_asym_osd(eqs, frozenset())
            assert ok_sym
            assert any(not is_irred(apply_sub(norm_term(r), lambda v: eval_mgu_small(m_sym, v)))
                       for _, r in eqs)
    print(f"RANDOM_3000_OK counts={counts}")

    # Suite 5: Exponential family sigma'(n) for n = 1..25 (ZERO decompression!)
    for n in (1, 2, 3, 5, 10, 15, 20, 25):
        eqs_ok = build_sigma_prime(n)
        forb_ok = frozenset().union(*(forbidden_vars(r) for _, r in eqs_ok))
        assert forb_ok == frozenset()
        ok1, why1, st1, _ = solve_asym_osd(eqs_ok, forb_ok, use_unary_len_oracle=True)
        assert ok1 and why1 == "ok"
        assert st1["max_len"] == (1 << (n + 2)) - 1
        eqs_no = build_sigma_prime(n, (("var", "K"), ("*", ("var", "T"), ("var", "Y"))))
        forb_no = frozenset().union(*(forbidden_vars(r) for _, r in eqs_no))
        assert forb_no == frozenset(["Y"])
        ok2, why2, st2, _ = solve_asym_osd(eqs_no, forb_no, use_unary_len_oracle=True)
        assert (not ok2) and why2 == "asym_fail"
        assert st2["max_len"] == (1 << (n + 2)) - 1
        assert st2["max_nodes"] <= 4 * n + 12
        assert st2["max_h"] <= 2 * st2["max_len"].bit_length() + 1
        if n in (1, 5, 10, 25):
            print(f"SIGMA_PRIME n={n:2d} max_len={st2['max_len']} max_nodes={st2['max_nodes']} max_h={st2['max_h']} slp_rules={st2['slp_rules']}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
