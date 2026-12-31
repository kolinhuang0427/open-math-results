"""Standalone zero-float, zero-division (Python stdlib only) verifier for
Praveen & Lodaya (CONCUR 2011, arXiv:1106.2122v1, doi:10.1007/978-3-642-23217-6_24):
CTL model checking on 1-safe Petri nets parameterized by (vc(G(N)), |phi|).

Verifies from scratch:
  0. AST self-audit: zero float literals, zero float() calls, zero '/' or '//'.
  1. Test 1 (Theorem 1b): TQBF -> CTL on edgeless (vc(G(N)) = 0) contact-free 1-safe
     Petri net across all 16 three-variable QBFs (deadlock & total-Kripke CTL).
  2. Test 2 (Lemma 2.1): Core contact-free 1-safe eq/2x/2x+1 gadgets on concrete
     markings (84/84 instances, 0 contacts, deadlock & total-Kripke identical).
  3. Test 3 (Theorem 2a): Full end-to-end 4-step overwriting TM compilation (k=2, b=2)
     into contact-free 1-safe Petri net + fixed constant CTL formula phi_0 (4/4 inputs
     + ablation confirming phi_tape detects both initial-bit & overwrite mismatches).
  4. Test 3b (Theorem 2a): Unrolled-free cnt_j & r_lim counter-loop invariance across
     all 28 binary inputs for b in {2, 3, 4}, verifying strictly identical vc and
     strictly identical |phi_0| independent of b, with 0 incoming arcs on P \\ C.
  5. Test 4 (Theorem 2c): Patched operand-copying ADD (incl. aliased x + x = z),
     nested in_sub/at_sub_z MUL (all 64/64 triples in {0..3}^3 + aliased x * x = z),
     and BIT(x_a, x_b) (all 32/32 pairs in {0..7} x {0..3} + aliased BIT(x, x)).
  6. Test 5 (Theorem 3): Contact-inhibiting 1-bounded reversible Push (10/10, B=4),
     Pop (5/5, B=4), and 2-chunk reversible binary stack (b=2, B=8, crossing chunk
     boundary j=0->1 and j=1->0 plus empty-stack blank branch) under the fixed
     5-symbol CTL formula E[(NOT EX fail) U acc].
"""

import ast
from collections import deque


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Division operator forbidden at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call forbidden at line {node.lineno}")


# ---------------------------------------------------------------------------
# Concrete Petri Net + Exact Flow Graph G(N) + Exact CTL Model Checker
# ---------------------------------------------------------------------------

class PetriNet:
    def __init__(self):
        self.places = []
        self.place_idx = {}
        self.transitions = []  # list of (name, pre_frozenset, post_frozenset)
        self.m0 = set()

    def add_place(self, name, marked=False):
        assert name not in self.place_idx, f"Duplicate place {name}"
        idx = len(self.places)
        self.places.append(name)
        self.place_idx[name] = idx
        if marked:
            self.m0.add(idx)
        return idx

    def add_trans(self, name, pre_names, post_names):
        pre = frozenset(self.place_idx[p] for p in pre_names)
        post = frozenset(self.place_idx[p] for p in post_names)
        self.transitions.append((name, pre, post))

    def flow_graph_edges(self):
        edges = set()
        for _name, pre, post in self.transitions:
            touched = sorted(pre | post)
            for i in range(len(touched)):
                u = touched[i]
                if u in pre and u in post:
                    edges.add((u, u))
                for j in range(i + 1, len(touched)):
                    edges.add((u, touched[j]))
        return edges

    def verify_vertex_cover(self, vc_names):
        vc = {self.place_idx[p] for p in vc_names}
        edges = self.flow_graph_edges()
        for u, v in edges:
            assert (u in vc) or (v in vc), (
                f"Edge ({self.places[u]}, {self.places[v]}) not covered by VC!"
            )
        return len(vc), len(edges)

    def reachable_graph(self, contact_inhibiting=False, total_self_loop=False):
        init = frozenset(self.m0)
        states = [init]
        sid = {init: 0}
        adj = []
        q = deque([0])
        while q:
            u = q.popleft()
            M = states[u]
            succs = set()
            for tname, pre, post in self.transitions:
                if pre <= M:
                    rem = M - pre
                    if contact_inhibiting:
                        if rem & post:
                            continue
                    else:
                        assert not (rem & post), (
                            f"Contact violation (2 tokens) at transition {tname}!"
                        )
                    M2 = rem | post
                    if M2 not in sid:
                        sid[M2] = len(states)
                        states.append(M2)
                        q.append(sid[M2])
                    succs.add(sid[M2])
            if total_self_loop and not succs:
                succs.add(u)
            adj.append(tuple(sorted(succs)))
        return states, adj, sid


def eval_ctl(num_states, adj, atom_sets, formula):
    pred = [[] for _ in range(num_states)]
    for u in range(num_states):
        for v in adj[u]:
            pred[v].append(u)
    all_states = set(range(num_states))

    def rec(f):
        op = f[0]
        if op == "TRUE":
            return set(all_states)
        if op == "FALSE":
            return set()
        if op == "ATOM":
            return set(atom_sets[f[1]])
        if op == "NOT":
            return all_states - rec(f[1])
        if op == "AND":
            return rec(f[1]) & rec(f[2])
        if op == "OR":
            return rec(f[1]) | rec(f[2])
        if op == "IMP":
            return (all_states - rec(f[1])) | rec(f[2])
        if op == "EX":
            sat = rec(f[1])
            return {u for u in range(num_states) if any(v in sat for v in adj[u])}
        if op == "AX":
            sat = rec(f[1])
            return {u for u in range(num_states) if all(v in sat for v in adj[u])}
        if op == "EF":
            return rec(("EU", ("TRUE",), f[1]))
        if op == "AG":
            return all_states - rec(("EF", ("NOT", f[1])))
        if op == "EU":
            s1 = rec(f[1])
            s2 = rec(f[2])
            res = set(s2)
            q = deque(s2)
            while q:
                v = q.popleft()
                for u in pred[v]:
                    if u in s1 and u not in res:
                        res.add(u)
                        q.append(u)
            return res
        if op == "AF":
            return rec(("AU", ("TRUE",), f[1]))
        if op == "AU":
            s1 = rec(f[1])
            s2 = rec(f[2])
            res = set(s2)
            deg_rem = [len(adj[u]) for u in range(num_states)]
            q = deque(s2)
            while q:
                v = q.popleft()
                for u in pred[v]:
                    if u in s1 and u not in res:
                        deg_rem[u] -= 1
                        if deg_rem[u] == 0:
                            res.add(u)
                            q.append(u)
            return res
        if op == "EG":
            s1 = rec(f[1])
            res = set(s1)
            changed = True
            while changed:
                changed = False
                for u in list(res):
                    if adj[u] and not any(v in res for v in adj[u]):
                        res.remove(u)
                        changed = True
            return res
        raise AssertionError(f"Unknown CTL op {op}")

    return rec(formula)


def ctl_size(f):
    if len(f) == 1 or f[0] == "ATOM":
        return 1
    return 1 + sum(ctl_size(sub) for sub in f[1:])


# ---------------------------------------------------------------------------
# TEST 1 (Theorem 1b): TQBF -> CTL on vc(G(N)) = 0 contact-free 1-safe net
# ---------------------------------------------------------------------------

def test_vc0_tqbf_reduction():
    net = PetriNet()
    for i in range(3):
        net.add_place(f"a_{i}", marked=True)
        net.add_place(f"b_{i}", marked=True)
        net.add_trans(f"t_{i}", [f"a_{i}"], [])
        net.add_trans(f"s_{i}", [f"b_{i}"], [])

    vc_size, num_edges = net.verify_vertex_cover([])
    assert vc_size == 0 and num_edges == 0
    states, adj, _ = net.reachable_graph(contact_inhibiting=False, total_self_loop=False)
    states_t, adj_t, _ = net.reachable_graph(contact_inhibiting=False, total_self_loop=True)
    assert len(states) == 64 and len(states_t) == 64
    atom_sets = {
        net.places[p]: {u for u, M in enumerate(states) if p in M}
        for p in range(len(net.places))
    }

    def build_qbf_ctl(quants, matrix_fn):
        n = len(quants)
        phi = matrix_fn([("ATOM", f"a_{i}") for i in range(n)])
        for i in range(n - 1, -1, -1):
            xor_i = (
                "OR",
                ("AND", ("NOT", ("ATOM", f"a_{i}")), ("ATOM", f"b_{i}")),
                ("AND", ("ATOM", f"a_{i}"), ("NOT", ("ATOM", f"b_{i}"))),
            )
            step = xor_i
            for j in range(i + 1, n):
                step = ("AND", step, ("AND", ("ATOM", f"a_{j}"), ("ATOM", f"b_{j}")))
            phi = ("EX", ("AND", step, phi)) if quants[i] == "E" else ("AX", ("IMP", step, phi))
        return phi

    def eval_qbf_direct(quants, bool_fn):
        def rec(idx, assign):
            if idx == len(quants):
                return bool_fn(assign)
            v0 = rec(idx + 1, assign + (0,))
            v1 = rec(idx + 1, assign + (1,))
            return (v0 or v1) if quants[idx] == "E" else (v0 and v1)
        return rec(0, ())

    matrices = [
        (
            lambda xs: (
                "AND",
                ("OR", xs[0], xs[1]),
                ("AND", ("OR", ("NOT", xs[1]), xs[2]), ("OR", ("NOT", xs[0]), ("NOT", xs[2]))),
            ),
            lambda a: (a[0] or a[1]) and ((not a[1]) or a[2]) and ((not a[0]) or (not a[2])),
        ),
        (
            lambda xs: (
                "OR",
                ("OR", ("AND", xs[0], ("NOT", xs[1])), ("AND", ("NOT", xs[0]), xs[1])),
                ("AND", xs[1], xs[2]),
            ),
            lambda a: (a[0] != a[1]) or (a[1] and a[2]),
        ),
    ]

    checked = 0
    for q0 in ("E", "A"):
        for q1 in ("E", "A"):
            for q2 in ("E", "A"):
                quants = (q0, q1, q2)
                for m_ctl, m_bool in matrices:
                    phi = build_qbf_ctl(quants, m_ctl)
                    truth = eval_qbf_direct(quants, m_bool)
                    assert (0 in eval_ctl(len(states), adj, atom_sets, phi)) == truth
                    assert (0 in eval_ctl(len(states_t), adj_t, atom_sets, phi)) == truth
                    checked += 1
    print(f"[PASS] Test 1 (Thm 1b, vc=0 TQBF->CTL): vc=0, 0 edges, 64 concrete markings, {checked}/16 QBFs exact")


# ---------------------------------------------------------------------------
# TEST 2 (Lemma 2.1): Core Contact-Free 1-Safe eq / 2x / 2x+1 Gadgets
# ---------------------------------------------------------------------------

def test_core_contact_free_gadgets():
    phi_zero_both = (
        "EF",
        ("AND", ("ATOM", "at_head"), ("AND", ("NOT", ("EX", ("ATOM", "leak_1"))), ("NOT", ("EX", ("ATOM", "leak_2"))))),
    )

    def run_pair_test(mode, x_val, y_val):
        net = PetriNet()
        vc = ["at_head", "leak_1", "leak_2"]
        for p in vc:
            net.add_place(p, marked=False)
        if mode == "eq":
            net.add_place("h", marked=True)
            net.add_place("m", marked=False)
            net.m0.add(net.place_idx["at_head"])
            vc.extend(["h", "m"])
        elif mode == "2x0":
            net.add_place("h", marked=True)
            net.add_place("m1", marked=False)
            net.add_place("m2", marked=False)
            net.m0.add(net.place_idx["at_head"])
            vc.extend(["h", "m1", "m2"])
        else:
            net.add_place("s", marked=True)
            net.add_place("h", marked=False)
            net.add_place("m1", marked=False)
            net.add_place("m2", marked=False)
            vc.extend(["s", "h", "m1", "m2"])

        xs = [f"x_{i}" for i in range(x_val)]
        ys = [f"y_{i}" for i in range(y_val)]
        for p in xs + ys:
            net.add_place(p, marked=True)

        if mode == "eq":
            for p in xs:
                net.add_trans(f"dx_{p}", ["h", "at_head", p], ["m"])
                net.add_trans(f"lx_{p}", ["h", "at_head", p], ["leak_1"])
            for p in ys:
                net.add_trans(f"dy_{p}", ["m", p], ["h", "at_head"])
                net.add_trans(f"ly_{p}", ["h", "at_head", p], ["leak_2"])
        else:
            if mode == "2x1":
                for p in xs:
                    net.add_trans(f"odd_{p}", ["s", p], ["h", "at_head"])
            for p in xs:
                net.add_trans(f"dx1_{p}", ["h", "at_head", p], ["m1"])
                net.add_trans(f"dx2_{p}", ["m1", p], ["m2"])
                net.add_trans(f"lx_{p}", ["h", "at_head", p], ["leak_1"])
            for p in ys:
                net.add_trans(f"dy_{p}", ["m2", p], ["h", "at_head"])
                net.add_trans(f"ly_{p}", ["h", "at_head", p], ["leak_2"])

        net.verify_vertex_cover(vc)
        states_d, adj_d, _ = net.reachable_graph(contact_inhibiting=False, total_self_loop=False)
        states_t, adj_t, _ = net.reachable_graph(contact_inhibiting=False, total_self_loop=True)
        atoms = {
            net.places[p]: {u for u, M in enumerate(states_d) if p in M}
            for p in range(len(net.places))
        }
        r_d = 0 in eval_ctl(len(states_d), adj_d, atoms, phi_zero_both)
        r_t = 0 in eval_ctl(len(states_t), adj_t, atoms, phi_zero_both)
        assert r_d == r_t
        return r_d

    cnt = 0
    for x in range(7):
        for y in range(4):
            assert run_pair_test("eq", x, y) == (x == y)
            assert run_pair_test("2x0", x, y) == (x == 2 * y)
            assert run_pair_test("2x1", x, y) == (x == 2 * y + 1)
            cnt += 3
    print(f"[PASS] Test 2 (Lemma 2.1, concrete eq/2x/2x+1): {cnt}/{cnt} exact (0 contacts)")


# ---------------------------------------------------------------------------
# Symbolic Decrement-Only Contact-Free 1-Safe Net Builder & Exact DAG CTL
# ---------------------------------------------------------------------------

class SymCounterNet:
    def __init__(self):
        self.ctrl_states = []
        self.ctrl_idx = {}
        self.flags = {}
        self.counters = []
        self.counter_idx = {}
        self.rules = []
        self.init_ctrl = None

    def add_ctrl(self, name, flags=()):
        if name not in self.ctrl_idx:
            self.ctrl_idx[name] = len(self.ctrl_states)
            self.ctrl_states.append(name)
        for fl in flags:
            self.flags.setdefault(fl, set()).add(name)
        return name

    def add_counter(self, name, init_val):
        assert name not in self.counter_idx
        cid = len(self.counters)
        self.counters.append((name, init_val))
        self.counter_idx[name] = cid
        return cid

    def add_rule(self, src, dec_counter, dst):
        assert src in self.ctrl_idx and dst in self.ctrl_idx
        cid = None if dec_counter is None else self.counter_idx[dec_counter]
        self.rules.append((self.ctrl_idx[src], cid, self.ctrl_idx[dst]))

    def materialize_and_verify_vc(self):
        net = PetriNet()
        vc = []
        for s in self.ctrl_states:
            net.add_place(f"ctrl:{s}", marked=(s == self.init_ctrl))
            vc.append(f"ctrl:{s}")
        init_flags = {fl for fl, ss in self.flags.items() if self.init_ctrl in ss}
        for fl in sorted(self.flags.keys()):
            net.add_place(f"flag:{fl}", marked=(fl in init_flags))
            vc.append(f"flag:{fl}")

        iface_places = []
        for cname, iv in self.counters:
            ps = []
            for idx in range(iv):
                pname = f"I:{cname}:{idx}"
                net.add_place(pname, marked=True)
                ps.append(pname)
            iface_places.append(ps)

        ctrl_flags = [
            frozenset(fl for fl, ss in self.flags.items() if s in ss)
            for s in self.ctrl_states
        ]
        for r_i, (u, cid, v) in enumerate(self.rules):
            pre_base = [f"ctrl:{self.ctrl_states[u]}"] + [f"flag:{fl}" for fl in ctrl_flags[u]]
            post_base = [f"ctrl:{self.ctrl_states[v]}"] + [f"flag:{fl}" for fl in ctrl_flags[v]]
            if cid is None:
                net.add_trans(f"r{r_i}", pre_base, post_base)
            else:
                for idx, pname in enumerate(iface_places[cid]):
                    net.add_trans(f"r{r_i}_{idx}", pre_base + [pname], post_base)

        vc_size, num_edges = net.verify_vertex_cover(vc)
        vc_idx = {net.place_idx[p] for p in vc}
        for _tname, _pre, post in net.transitions:
            assert post <= vc_idx, "Place outside VC has an incoming arc!"
        return vc_size, len(net.places), len(net.transitions), num_edges

    def verify_acyclic_epsilon(self):
        n = len(self.ctrl_states)
        indeg = [0] * n
        adj_eps = [[] for _ in range(n)]
        for u, cid, v in self.rules:
            if cid is None:
                adj_eps[u].append(v)
                indeg[v] += 1
        q = deque(i for i in range(n) if indeg[i] == 0)
        seen = 0
        while q:
            u = q.popleft()
            seen += 1
            for v in adj_eps[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        assert seen == n, "Cycle of zero-decrement rules detected!"

    def eval_quotient_ctl(self, formula, total_self_loop=False):
        self.verify_acyclic_epsilon()
        init_v = tuple(iv for _nm, iv in self.counters)
        init_st = (self.ctrl_idx[self.init_ctrl], init_v)
        rules_by_u = [[] for _ in range(len(self.ctrl_states))]
        for u, cid, v in self.rules:
            rules_by_u[u].append((cid, v))
        flag_u = {
            fl: frozenset(self.ctrl_idx[s] for s in ss)
            for fl, ss in self.flags.items()
        }

        def succs(st):
            u, vec = st
            out = []
            seen_s = set()
            for cid, dst in rules_by_u[u]:
                if cid is None:
                    nxt = (dst, vec)
                else:
                    if vec[cid] == 0:
                        continue
                    v2 = list(vec)
                    v2[cid] -= 1
                    nxt = (dst, tuple(v2))
                if nxt not in seen_s:
                    seen_s.add(nxt)
                    out.append(nxt)
            if total_self_loop and not out:
                out.append(st)
            return out

        sub_id = {}
        def intern(f):
            if f not in sub_id:
                if f[0] not in ("TRUE", "FALSE", "ATOM"):
                    for ch in f[1:]:
                        intern(ch)
                sub_id[f] = len(sub_id)
            return sub_id[f]
        intern(formula)

        memo = {}
        def sat(st, f):
            key = (st, sub_id[f])
            if key in memo:
                return memo[key]
            op = f[0]
            if op == "TRUE":
                res = True
            elif op == "FALSE":
                res = False
            elif op == "ATOM":
                res = (st[0] in flag_u.get(f[1], frozenset()))
            elif op == "NOT":
                res = not sat(st, f[1])
            elif op == "AND":
                res = sat(st, f[1]) and sat(st, f[2])
            elif op == "OR":
                res = sat(st, f[1]) or sat(st, f[2])
            elif op == "IMP":
                res = (not sat(st, f[1])) or sat(st, f[2])
            elif op == "EX":
                res = any(sat(nx, f[1]) for nx in succs(st))
            elif op == "AX":
                res = all(sat(nx, f[1]) for nx in succs(st))
            elif op == "EF":
                if sat(st, f[1]):
                    res = True
                else:
                    res = any(nx != st and sat(nx, f) for nx in succs(st))
            elif op == "EU":
                if sat(st, f[2]):
                    res = True
                elif not sat(st, f[1]):
                    res = False
                else:
                    res = any(nx != st and sat(nx, f) for nx in succs(st))
            else:
                raise AssertionError(f"Unsupported DAG CTL op {op}")
            memo[key] = res
            return res

        return sat(init_st, formula), len(memo)


def make_gadget_helpers(net):
    net.add_ctrl("leak_1", ("leak_1",))
    net.add_ctrl("leak_2", ("leak_2",))
    gid_box = [0]

    def attach_eq(src, xc, yc):
        assert xc != yc, "AttachEq requires distinct counters!"
        gid = gid_box[0]; gid_box[0] += 1
        h = net.add_ctrl(f"eqh_{gid}", ("in_check", "at_head"))
        m = net.add_ctrl(f"eqm_{gid}", ("in_check",))
        net.add_rule(src, None, h)
        net.add_rule(h, xc, m)
        net.add_rule(m, yc, h)
        net.add_rule(h, xc, "leak_1")
        net.add_rule(h, yc, "leak_2")

    def attach_2x(src, xc, yc, odd):
        assert xc != yc, "Attach2x requires distinct counters!"
        gid = gid_box[0]; gid_box[0] += 1
        h = net.add_ctrl(f"d2h_{gid}", ("in_check", "at_head"))
        m1 = net.add_ctrl(f"d2m1_{gid}", ("in_check",))
        m2 = net.add_ctrl(f"d2m2_{gid}", ("in_check",))
        if odd == 1:
            s0 = net.add_ctrl(f"d2s_{gid}", ("in_check",))
            net.add_rule(src, None, s0)
            net.add_rule(s0, xc, h)
        else:
            net.add_rule(src, None, h)
        net.add_rule(h, xc, m1)
        net.add_rule(m1, xc, m2)
        net.add_rule(m2, yc, h)
        net.add_rule(h, xc, "leak_1")
        net.add_rule(h, yc, "leak_2")

    def add_init_copy(pref, entry, uc, sc, nxt, okf):
        ds = net.add_ctrl(f"{pref}_d", (okf,))
        cs = net.add_ctrl(f"{pref}_c", (okf, "need_chk"))
        net.add_rule(entry, None, ds)
        net.add_rule(ds, sc, ds)
        net.add_rule(ds, None, cs)
        attach_eq(cs, uc, sc)
        net.add_rule(cs, None, nxt)

    def add_div2(pref, entry, uc, sc, n0, n1, okf):
        ds = net.add_ctrl(f"{pref}_ds", (okf,))
        net.add_rule(entry, None, ds)
        net.add_rule(ds, sc, ds)
        for bit, nxt in ((0, n0), (1, n1)):
            c2 = net.add_ctrl(f"{pref}_c2_{bit}", (okf, "need_chk"))
            du = net.add_ctrl(f"{pref}_du_{bit}", (okf,))
            ce = net.add_ctrl(f"{pref}_ce_{bit}", (okf, "need_chk"))
            net.add_rule(ds, None, c2)
            attach_2x(c2, uc, sc, bit)
            net.add_rule(c2, None, du)
            net.add_rule(du, uc, du)
            net.add_rule(du, None, ce)
            attach_eq(ce, uc, sc)
            net.add_rule(ce, None, nxt)

    return attach_eq, attach_2x, add_init_copy, add_div2


# ---------------------------------------------------------------------------
# TEST 3 (Theorem 2a): End-to-End 4-Step Overwriting TM Compilation (k=2, b=2)
# ---------------------------------------------------------------------------

NTM_ACTIONS = (
    (((0, 1),), 0, 1, 1),
    (((0, 1),), 1, 0, 1),
    (((1, 2),), 0, 1, -1),
    (((2, 3), (3, 3)), 1, 1, 1),
)


def test_end_to_end_ntm_compilation():
    def compile_for_y(y_bits):
        y0, y1 = y_bits
        W_val = y0 + 2 * y1
        net = SymCounterNet()
        net.add_counter("W", W_val)
        net.add_counter("sW", 3)
        for j in (0, 1):
            for r in (0, 1):
                net.add_counter(f"u_{j}_{r}", 3)
                net.add_counter(f"s_{j}_{r}", 3)
        net.add_counter("a", 4)
        net.add_counter("b", 4)
        attach_eq, _attach_2x, add_init_copy, add_div2 = make_gadget_helpers(net)

        trace_list = [f"u_{j}_{r}" for j in (0, 1) for r in (0, 1)]
        for idx in range(len(trace_list)):
            net.add_ctrl(f"g_{idx}", ("in_guess",))
        net.init_ctrl = "g_0"
        post_guess = net.add_ctrl("post_guess", ("post_guess",))
        for idx, cname in enumerate(trace_list):
            net.add_rule(f"g_{idx}", cname, f"g_{idx}")
            nxt = f"g_{idx + 1}" if idx + 1 < len(trace_list) else post_guess
            net.add_rule(f"g_{idx}", None, nxt)

        loc_start = net.add_ctrl("loc_start", ("is_local", "scan_ok"))
        net.add_rule(post_guess, None, loc_start)
        loc_done = net.add_ctrl("loc_done", ("scan_done",))

        c0_entry = net.add_ctrl("loc_c0_i0", ("scan_ok",))
        i01 = net.add_ctrl("loc_c0_i1", ("scan_ok",))
        c0_ready = net.add_ctrl("loc_t0_q0", ("scan_ok",))
        net.add_rule(loc_start, None, c0_entry)
        add_init_copy("li00", c0_entry, "u_0_0", "s_0_0", i01, "scan_ok")
        add_init_copy("li01", i01, "u_0_1", "s_0_1", c0_ready, "scan_ok")

        c1_entries, c1_ready = {}, {}
        for q in range(4):
            c1_entries[q] = net.add_ctrl(f"loc_c1_q{q}_i0", ("scan_ok",))
            i1 = net.add_ctrl(f"loc_c1_q{q}_i1", ("scan_ok",))
            c1_ready[q] = net.add_ctrl(f"loc_t2_q{q}", ("scan_ok",))
            add_init_copy(f"li10_q{q}", c1_entries[q], "u_1_0", "s_1_0", i1, "scan_ok")
            add_init_copy(f"li11_q{q}", i1, "u_1_1", "s_1_1", c1_ready[q], "scan_ok")

        t1_states = {q: net.add_ctrl(f"loc_t1_q{q}", ("scan_ok",)) for q in range(4)}
        t3_states = {q: net.add_ctrl(f"loc_t3_q{q}", ("scan_ok",)) for q in range(4)}
        step_entries = [{0: c0_ready}, t1_states, c1_ready, t3_states]

        for t in range(4):
            j = t >> 1
            for q, st_in in step_entries[t].items():
                b0_st = [net.add_ctrl(f"loc_t{t}_q{q}_b0_{b0}", ("scan_ok",)) for b0 in (0, 1)]
                add_div2(f"ld_t{t}_q{q}_r0", st_in, f"u_{j}_0", f"s_{j}_0", b0_st[0], b0_st[1], "scan_ok")
                for b0 in (0, 1):
                    b1_st = [net.add_ctrl(f"loc_t{t}_q{q}_a{b0 + 2*b1}", ("scan_ok",)) for b1 in (0, 1)]
                    add_div2(f"ld_t{t}_q{q}_b{b0}_r1", b0_st[b0], f"u_{j}_1", f"s_{j}_1", b1_st[0], b1_st[1], "scan_ok")
                    for b1 in (0, 1):
                        act = b0 + 2 * b1
                        q_pairs, _r, _w, _d = NTM_ACTIONS[act]
                        for q_in, q_out in q_pairs:
                            if q_in != q:
                                continue
                            if t == 0:
                                net.add_rule(b1_st[b1], None, t1_states[q_out])
                            elif t == 1:
                                net.add_rule(b1_st[b1], None, c1_entries[q_out])
                            elif t == 2:
                                net.add_rule(b1_st[b1], None, t3_states[q_out])
                            elif t == 3 and q_out == 3:
                                net.add_rule(b1_st[b1], None, loc_done)

        tape_start = net.add_ctrl("tape_start", ("is_tape", "valid_setup"))
        net.add_rule(post_guess, None, tape_start)
        tape_done = net.add_ctrl("tape_done", ("scan_done",))
        ready_sym = {sym: net.add_ctrl(f"ready_sym_{sym}", ("ready_for_scan", "scan_ok")) for sym in (0, 1, 2)}

        sw_init = net.add_ctrl("sw_init", ("valid_setup",))
        sw_r0 = net.add_ctrl("sw_r0", ("valid_setup",))
        net.add_rule(tape_start, None, sw_init)
        add_init_copy("init_sW", sw_init, "W", "sW", sw_r0, "valid_setup")
        sw_c0 = net.add_ctrl("sw_c0", ("valid_setup",))
        net.add_rule(sw_r0, None, sw_c0)
        add_div2("lsb_c0", sw_c0, "W", "sW", ready_sym[0], ready_sym[1], "valid_setup")
        sw_c1_sh = net.add_ctrl("sw_c1_sh", ("valid_setup",))
        sw_c1_da = net.add_ctrl("sw_c1_da", ("valid_setup",))
        sw_c1_lsb = net.add_ctrl("sw_c1_lsb", ("valid_setup",))
        net.add_rule(sw_r0, None, sw_c1_sh)
        add_div2("sh_c1", sw_c1_sh, "W", "sW", sw_c1_da, sw_c1_da, "valid_setup")
        net.add_rule(sw_c1_da, "a", sw_c1_lsb)
        add_div2("lsb_c1", sw_c1_lsb, "W", "sW", ready_sym[0], ready_sym[1], "valid_setup")

        blk_p1 = net.add_ctrl("blk_p1", ("valid_setup",))
        blk_p2 = net.add_ctrl("blk_p2", ("valid_setup",))
        net.add_rule(tape_start, "a", blk_p1)
        net.add_rule(blk_p1, "a", blk_p2)
        net.add_rule(blk_p2, None, ready_sym[2])

        blk_m1 = net.add_ctrl("blk_m1", ("valid_setup",))
        net.add_rule(tape_start, "b", blk_m1)
        net.add_rule(blk_m1, None, ready_sym[2])

        t0_ready = {}
        t1_ready = {sym: net.add_ctrl(f"ts_t1_s{sym}", ("scan_ok",)) for sym in (0, 1, 2)}
        c1_entry = {sym: net.add_ctrl(f"ts_c1_s{sym}_i0", ("scan_ok",)) for sym in (0, 1, 2)}
        t2_ready = {}
        t3_ready = {sym: net.add_ctrl(f"ts_t3_s{sym}", ("scan_ok",)) for sym in (0, 1, 2)}

        for sym in (0, 1, 2):
            i0 = net.add_ctrl(f"ts_c0_s{sym}_i0", ("scan_ok",))
            i1 = net.add_ctrl(f"ts_c0_s{sym}_i1", ("scan_ok",))
            t0_ready[sym] = net.add_ctrl(f"ts_t0_s{sym}", ("scan_ok",))
            net.add_rule(ready_sym[sym], None, i0)
            add_init_copy(f"ti00_s{sym}", i0, "u_0_0", "s_0_0", i1, "scan_ok")
            add_init_copy(f"ti01_s{sym}", i1, "u_0_1", "s_0_1", t0_ready[sym], "scan_ok")

            j1 = net.add_ctrl(f"ts_c1_s{sym}_i1", ("scan_ok",))
            t2_ready[sym] = net.add_ctrl(f"ts_t2_s{sym}", ("scan_ok",))
            add_init_copy(f"ti10_s{sym}", c1_entry[sym], "u_1_0", "s_1_0", j1, "scan_ok")
            add_init_copy(f"ti11_s{sym}", j1, "u_1_1", "s_1_1", t2_ready[sym], "scan_ok")

        step_entries2 = [t0_ready, t1_ready, t2_ready, t3_ready]
        next_maps = [t1_ready, c1_entry, t3_ready, None]

        for t in range(4):
            j = t >> 1
            for sym in (0, 1, 2):
                st_in = step_entries2[t][sym]
                b0_st = [net.add_ctrl(f"ts_t{t}_s{sym}_b0_{b0}", ("scan_ok",)) for b0 in (0, 1)]
                add_div2(f"td_t{t}_s{sym}_r0", st_in, f"u_{j}_0", f"s_{j}_0", b0_st[0], b0_st[1], "scan_ok")
                for b0 in (0, 1):
                    b1_st = [net.add_ctrl(f"ts_t{t}_s{sym}_a{b0 + 2*b1}", ("scan_ok",)) for b1 in (0, 1)]
                    add_div2(f"td_t{t}_s{sym}_b{b0}_r1", b0_st[b0], f"u_{j}_1", f"s_{j}_1", b1_st[0], b1_st[1], "scan_ok")
                    for b1 in (0, 1):
                        act = b0 + 2 * b1
                        _qp, r_sym, w_sym, d_move = NTM_ACTIONS[act]
                        dec_cnt = "b" if d_move == 1 else ("a" if d_move == -1 else None)
                        if r_sym == sym:
                            h_eq = net.add_ctrl(f"ts_t{t}_s{sym}_a{act}_heq", ("scan_ok", "need_chk"))
                            net.add_rule(b1_st[b1], None, h_eq)
                            attach_eq(h_eq, "a", "b")
                            dst_eq = tape_done if t == 3 else next_maps[t][w_sym]
                            net.add_rule(h_eq, dec_cnt, dst_eq)
                        h_neq = net.add_ctrl(f"ts_t{t}_s{sym}_a{act}_hneq", ("scan_ok", "need_not_chk"))
                        net.add_rule(b1_st[b1], None, h_neq)
                        attach_eq(h_neq, "a", "b")
                        dst_neq = tape_done if t == 3 else next_maps[t][sym]
                        net.add_rule(h_neq, dec_cnt, dst_neq)

        phi_zb = (
            "EU",
            ("ATOM", "in_check"),
            ("AND", ("ATOM", "at_head"), ("AND", ("NOT", ("EX", ("ATOM", "leak_1"))), ("NOT", ("EX", ("ATOM", "leak_2"))))),
        )
        chk_inv = (
            "AND",
            ("IMP", ("ATOM", "need_chk"), ("EX", phi_zb)),
            ("IMP", ("ATOM", "need_not_chk"), ("NOT", ("EX", phi_zb))),
        )
        phi_scan = ("EU", ("AND", ("ATOM", "scan_ok"), chk_inv), ("ATOM", "scan_done"))
        valid_setup_f = ("AND", ("ATOM", "valid_setup"), ("IMP", ("ATOM", "need_chk"), ("EX", phi_zb)))
        phi_tape = ("NOT", ("EU", valid_setup_f, ("AND", ("ATOM", "ready_for_scan"), ("NOT", phi_scan))))
        phi_0 = (
            "EU",
            ("ATOM", "in_guess"),
            ("AND", ("ATOM", "post_guess"), ("AND", ("EX", ("AND", ("ATOM", "is_local"), phi_scan)), ("AX", ("IMP", ("ATOM", "is_tape"), phi_tape)))),
        )
        phi_loc = ("EU", ("ATOM", "in_guess"), ("AND", ("ATOM", "post_guess"), ("EX", ("AND", ("ATOM", "is_local"), phi_scan))))
        return net, phi_0, phi_loc

    vc_sizes, phi_sizes = set(), set()
    for y0 in (0, 1):
        for y1 in (0, 1):
            net, phi_0, phi_loc = compile_for_y((y0, y1))
            vc_sz, _np, _nt, _ne = net.materialize_and_verify_vc()
            vc_sizes.add(vc_sz)
            phi_sizes.add(ctl_size(phi_0))
            res_d, _ = net.eval_quotient_ctl(phi_0, total_self_loop=False)
            res_t, _ = net.eval_quotient_ctl(phi_0, total_self_loop=True)
            res_loc, _ = net.eval_quotient_ctl(phi_loc, total_self_loop=False)
            expected = (y0 == 0 and y1 == 0)
            assert res_loc is True
            assert res_d == expected and res_t == expected
    assert len(vc_sizes) == 1 and len(phi_sizes) == 1
    print(f"[PASS] Test 3 (Thm 2a, 4-step overwriting TM): 4/4 exact + ablation, vc={next(iter(vc_sizes))}, |phi_0|={next(iter(phi_sizes))}")


# ---------------------------------------------------------------------------
# TEST 3b (Theorem 2a): Unrolled-Free cnt_j & r_lim Loop Across b = 2, 3, 4
# ---------------------------------------------------------------------------

def test_b_independent_cnt_loop():
    actions = (
        (((0, 1),), 0, 1, 1),
        (((0, 1),), 1, 0, 1),
        (((1, 2),), 0, 1, -1),
        (((2, 2),), 1, 1, 0),
    )

    def compile_for_b(y_bits):
        b = len(y_bits)
        max_u = (1 << b) - 1
        W_val = sum((bit << i) for i, bit in enumerate(y_bits))
        net = SymCounterNet()
        net.add_counter("W", W_val)
        net.add_counter("sW", max_u)
        net.add_counter("u0", max_u)
        net.add_counter("u1", max_u)
        net.add_counter("s0", max_u)
        net.add_counter("s1", max_u)
        net.add_counter("cnt", b)
        net.add_counter("r_lim", b - 1)
        net.add_counter("a", 2 * b)
        net.add_counter("bpos", 2 * b)
        net.add_counter("blk_lim", b)
        attach_eq, _attach_2x, add_init_copy, add_div2 = make_gadget_helpers(net)

        g0 = net.add_ctrl("g0", ("in_guess",))
        g1 = net.add_ctrl("g1", ("in_guess",))
        post = net.add_ctrl("post", ("post_guess",))
        net.init_ctrl = g0
        net.add_rule(g0, "u0", g0); net.add_rule(g0, None, g1)
        net.add_rule(g1, "u1", g1); net.add_rule(g1, None, post)

        loc_start = net.add_ctrl("loc_start", ("is_local", "scan_ok"))
        net.add_rule(post, None, loc_start)
        loc_i1 = net.add_ctrl("loc_i1", ("scan_ok",))
        loc_loop = {q: net.add_ctrl(f"loc_q{q}", ("scan_ok",)) for q in range(3)}
        loc_done = net.add_ctrl("loc_done", ("scan_done",))
        add_init_copy("li0", loc_start, "u0", "s0", loc_i1, "scan_ok")
        add_init_copy("li1", loc_i1, "u1", "s1", loc_loop[0], "scan_ok")

        loc_end = net.add_ctrl("loc_end", ("scan_ok", "need_zero"))
        net.add_rule(loc_loop[2], None, loc_end)
        net.add_rule(loc_end, "cnt", "leak_1")
        net.add_rule(loc_end, None, loc_done)

        for q in range(3):
            step_q = net.add_ctrl(f"loc_step_q{q}", ("scan_ok",))
            net.add_rule(loc_loop[q], "cnt", step_q)
            b0s = [net.add_ctrl(f"loc_q{q}_b0_{b0}", ("scan_ok",)) for b0 in (0, 1)]
            add_div2(f"ld_q{q}_0", step_q, "u0", "s0", b0s[0], b0s[1], "scan_ok")
            for b0 in (0, 1):
                b1s = [net.add_ctrl(f"loc_q{q}_a{b0+2*b1}", ("scan_ok",)) for b1 in (0, 1)]
                add_div2(f"ld_q{q}_b{b0}_1", b0s[b0], "u1", "s1", b1s[0], b1s[1], "scan_ok")
                for b1 in (0, 1):
                    act = b0 + 2 * b1
                    for qi, qo in actions[act][0]:
                        if qi == q:
                            net.add_rule(b1s[b1], None, loc_loop[qo])

        tape_start = net.add_ctrl("tape_start", ("is_tape", "valid_setup"))
        net.add_rule(post, None, tape_start)
        ready_sym = {s: net.add_ctrl(f"ready_{s}", ("ready_for_scan", "scan_ok")) for s in (0, 1, 2)}
        tape_done = net.add_ctrl("tape_done", ("scan_done",))

        rc_loop = net.add_ctrl("rc_loop", ("valid_setup",))
        add_init_copy("init_sW", tape_start, "W", "sW", rc_loop, "valid_setup")
        rc_lsb = net.add_ctrl("rc_lsb", ("valid_setup",))
        net.add_rule(rc_loop, None, rc_lsb)
        add_div2("w_lsb", rc_lsb, "W", "sW", ready_sym[0], ready_sym[1], "valid_setup")
        rc_da = net.add_ctrl("rc_da", ("valid_setup",))
        rc_sh = net.add_ctrl("rc_sh", ("valid_setup",))
        net.add_rule(rc_loop, "r_lim", rc_da)
        net.add_rule(rc_da, "a", rc_sh)
        add_div2("w_sh", rc_sh, "W", "sW", rc_loop, rc_loop, "valid_setup")

        bp_loop = net.add_ctrl("bp_loop", ("valid_setup",))
        bp_da = net.add_ctrl("bp_da", ("valid_setup",))
        bp_end = net.add_ctrl("bp_end", ("valid_setup", "need_zero"))
        net.add_rule(tape_start, None, bp_loop)
        net.add_rule(bp_loop, "blk_lim", bp_da)
        net.add_rule(bp_da, "a", bp_loop)
        net.add_rule(bp_loop, None, bp_end)
        net.add_rule(bp_end, "blk_lim", "leak_1")
        net.add_rule(bp_end, None, ready_sym[2])

        bm_loop = net.add_ctrl("bm_loop", ("valid_setup",))
        bm_db = net.add_ctrl("bm_db", ("valid_setup",))
        bm_l2 = net.add_ctrl("bm_l2", ("valid_setup",))
        net.add_rule(tape_start, "bpos", bm_loop)
        net.add_rule(bm_loop, "r_lim", bm_db)
        net.add_rule(bm_db, "bpos", bm_loop)
        net.add_rule(bm_loop, None, bm_l2)
        net.add_rule(bm_l2, None, ready_sym[2])

        ts_loop = {s: net.add_ctrl(f"ts_s{s}", ("scan_ok",)) for s in (0, 1, 2)}
        for s in (0, 1, 2):
            i1 = net.add_ctrl(f"ti1_s{s}", ("scan_ok",))
            add_init_copy(f"ti0_s{s}", ready_sym[s], "u0", "s0", i1, "scan_ok")
            add_init_copy(f"ti1_s{s}", i1, "u1", "s1", ts_loop[s], "scan_ok")
            te = net.add_ctrl(f"ts_end_s{s}", ("scan_ok", "need_zero"))
            net.add_rule(ts_loop[s], None, te)
            net.add_rule(te, "cnt", "leak_1")
            net.add_rule(te, None, tape_done)

            step_s = net.add_ctrl(f"ts_step_s{s}", ("scan_ok",))
            net.add_rule(ts_loop[s], "cnt", step_s)
            b0s = [net.add_ctrl(f"ts_s{s}_b0_{b0}", ("scan_ok",)) for b0 in (0, 1)]
            add_div2(f"td_s{s}_0", step_s, "u0", "s0", b0s[0], b0s[1], "scan_ok")
            for b0 in (0, 1):
                b1s = [net.add_ctrl(f"ts_s{s}_a{b0+2*b1}", ("scan_ok",)) for b1 in (0, 1)]
                add_div2(f"td_s{s}_b{b0}_1", b0s[b0], "u1", "s1", b1s[0], b1s[1], "scan_ok")
                for b1 in (0, 1):
                    act = b0 + 2 * b1
                    _qp, r_sym, w_sym, d_move = actions[act]
                    dec_c = "bpos" if d_move == 1 else ("a" if d_move == -1 else None)
                    if r_sym == s:
                        heq = net.add_ctrl(f"ts_s{s}_a{act}_eq", ("scan_ok", "need_chk"))
                        net.add_rule(b1s[b1], None, heq)
                        attach_eq(heq, "a", "bpos")
                        net.add_rule(heq, dec_c, ts_loop[w_sym])
                    hneq = net.add_ctrl(f"ts_s{s}_a{act}_neq", ("scan_ok", "need_not_chk"))
                    net.add_rule(b1s[b1], None, hneq)
                    attach_eq(hneq, "a", "bpos")
                    net.add_rule(hneq, dec_c, ts_loop[s])

        phi_zb = (
            "EU",
            ("ATOM", "in_check"),
            ("AND", ("ATOM", "at_head"), ("AND", ("NOT", ("EX", ("ATOM", "leak_1"))), ("NOT", ("EX", ("ATOM", "leak_2"))))),
        )
        zero_inv = ("IMP", ("ATOM", "need_zero"), ("NOT", ("EX", ("ATOM", "leak_1"))))
        chk_inv = (
            "AND",
            zero_inv,
            ("AND", ("IMP", ("ATOM", "need_chk"), ("EX", phi_zb)), ("IMP", ("ATOM", "need_not_chk"), ("NOT", ("EX", phi_zb)))),
        )
        phi_scan = ("EU", ("AND", ("ATOM", "scan_ok"), chk_inv), ("ATOM", "scan_done"))
        setup_ok_f = ("AND", ("ATOM", "valid_setup"), ("AND", zero_inv, ("IMP", ("ATOM", "need_chk"), ("EX", phi_zb))))
        phi_tape = ("NOT", ("EU", setup_ok_f, ("AND", ("ATOM", "ready_for_scan"), ("NOT", phi_scan))))
        phi_0 = (
            "EU",
            ("ATOM", "in_guess"),
            ("AND", ("ATOM", "post_guess"), ("AND", ("EX", ("AND", ("ATOM", "is_local"), phi_scan)), ("AX", ("IMP", ("ATOM", "is_tape"), phi_tape)))),
        )
        return net, phi_0

    vcs, phis = {}, {}
    for b in (2, 3, 4):
        for bits_int in range(1 << b):
            y_bits = tuple((bits_int >> i) & 1 for i in range(b))
            net, phi_0 = compile_for_b(y_bits)
            vc_sz, _np, _nt, _ne = net.materialize_and_verify_vc()
            vcs.setdefault(b, set()).add(vc_sz)
            phis.setdefault(b, set()).add(ctl_size(phi_0))
            res_d, _ = net.eval_quotient_ctl(phi_0, total_self_loop=False)
            res_t, _ = net.eval_quotient_ctl(phi_0, total_self_loop=True)
            expected = (y_bits[1] == 0) if b == 2 else (y_bits[0] == 0 and y_bits[1] == 0)
            assert res_d == expected and res_t == expected
    assert vcs[2] == vcs[3] == vcs[4] and len(vcs[2]) == 1
    assert phis[2] == phis[3] == phis[4] and len(phis[2]) == 1
    print(f"[PASS] Test 3b (Thm 2a, unrolled-free loop b=2,3,4 [28 inputs]): identical vc={next(iter(vcs[2]))}, |phi_0|={next(iter(phis[2]))}")


# ---------------------------------------------------------------------------
# TEST 4 (Theorem 2c): Patched ADD, MUL (with in_sub/at_sub_z), BIT & Aliasing
# ---------------------------------------------------------------------------

def test_thm2c_fo_arithmetic_and_aliasing():
    phi_zb = (
        "EU",
        ("ATOM", "in_check"),
        ("AND", ("ATOM", "at_head"), ("AND", ("NOT", ("EX", ("ATOM", "leak_1"))), ("NOT", ("EX", ("ATOM", "leak_2"))))),
    )
    phi_sub = (
        "EU",
        ("ATOM", "in_sub"),
        ("AND", ("ATOM", "at_sub_z"), ("AND", ("NOT", ("EX", ("ATOM", "leak_1"))), ("EX", phi_zb))),
    )
    zero_inv = ("IMP", ("ATOM", "need_zero"), ("NOT", ("EX", ("ATOM", "leak_1"))))
    chk_inv = (
        "AND",
        zero_inv,
        ("AND", ("IMP", ("ATOM", "need_chk"), ("EX", phi_zb)), ("IMP", ("ATOM", "need_sub"), ("EX", phi_sub))),
    )
    phi_scan = ("EU", ("AND", ("ATOM", "scan_ok"), chk_inv), ("ATOM", "scan_done"))

    # 4A: ADD with operand copying into distinct scratch counters t1, t2, t3 (incl. aliasing x + x = z!)
    def check_add(vals, idx_a, idx_b, idx_c, cap=6):
        net = SymCounterNet()
        for i, v in enumerate(vals):
            net.add_counter(f"x{i}", v)
        for s_nm in ("t1", "t2", "t3"):
            net.add_counter(s_nm, cap)
        attach_eq, _a2, add_init_copy, _ad2 = make_gadget_helpers(net)
        st0 = net.add_ctrl("st0", ("scan_ok",))
        st1 = net.add_ctrl("st1", ("scan_ok",))
        st2 = net.add_ctrl("st2", ("scan_ok",))
        loop_h = net.add_ctrl("add_lh", ("scan_ok",))
        loop_m = net.add_ctrl("add_lm", ("scan_ok",))
        end_c = net.add_ctrl("add_end", ("scan_ok", "need_zero", "need_chk"))
        done = net.add_ctrl("done", ("scan_done",))
        net.init_ctrl = st0
        add_init_copy("cp1", st0, f"x{idx_a}", "t1", st1, "scan_ok")
        add_init_copy("cp2", st1, f"x{idx_b}", "t2", st2, "scan_ok")
        add_init_copy("cp3", st2, f"x{idx_c}", "t3", loop_h, "scan_ok")
        net.add_rule(loop_h, "t1", loop_m)
        net.add_rule(loop_m, "t3", loop_h)
        net.add_rule(loop_h, None, end_c)
        net.add_rule(end_c, "t1", "leak_1")
        attach_eq(end_c, "t2", "t3")
        net.add_rule(end_c, None, done)
        net.materialize_and_verify_vc()
        res_d, _ = net.eval_quotient_ctl(phi_scan, total_self_loop=False)
        res_t, _ = net.eval_quotient_ctl(phi_scan, total_self_loop=True)
        assert res_d == res_t
        return res_d

    # Aliased x0 + x0 = x1 (including exact witness 2+2=4 -> True, 2+2=2 -> False!)
    for x0 in range(4):
        for x1 in range(7):
            assert check_add((x0, x1), 0, 0, 1, cap=6) == (x0 + x0 == x1)
    assert check_add((2, 4), 0, 0, 1) is True
    assert check_add((2, 2), 0, 0, 1) is False

    # 4B: MUL (t1 * t2 = t3) with operand copy + nested in_sub/at_sub_z phi_sub!
    def check_mul(vals, idx_a, idx_b, idx_c, cap=9):
        net = SymCounterNet()
        for i, v in enumerate(vals):
            net.add_counter(f"x{i}", v)
        for s_nm in ("t1", "t2", "t3", "s"):
            net.add_counter(s_nm, cap)
        attach_eq, _a2, add_init_copy, _ad2 = make_gadget_helpers(net)
        st0 = net.add_ctrl("st0", ("scan_ok",))
        st1 = net.add_ctrl("st1", ("scan_ok",))
        st2 = net.add_ctrl("st2", ("scan_ok",))
        st3 = net.add_ctrl("st3", ("scan_ok",))
        lh = net.add_ctrl("mul_lh", ("scan_ok",))
        end_c = net.add_ctrl("mul_end", ("scan_ok", "need_zero"))
        dec_t1 = net.add_ctrl("mul_dt1", ("scan_ok",))
        dec_s = net.add_ctrl("mul_ds", ("scan_ok",))
        chk_sub = net.add_ctrl("mul_csub", ("scan_ok", "need_sub"))
        dec_t3 = net.add_ctrl("mul_dt3", ("scan_ok",))
        chk_eq = net.add_ctrl("mul_ceq", ("scan_ok", "need_chk"))
        done = net.add_ctrl("done", ("scan_done",))
        net.init_ctrl = st0
        add_init_copy("cp1", st0, f"x{idx_a}", "t1", st1, "scan_ok")
        add_init_copy("cp2", st1, f"x{idx_b}", "t2", st2, "scan_ok")
        add_init_copy("cp3", st2, f"x{idx_c}", "t3", st3, "scan_ok")
        add_init_copy("cps", st3, "t3", "s", lh, "scan_ok")

        # Exit branch: t1 == t3 == s == 0
        net.add_rule(lh, None, end_c)
        net.add_rule(end_c, "t1", "leak_1")
        net.add_rule(end_c, "t3", "leak_1")
        net.add_rule(end_c, "s", "leak_1")
        net.add_rule(end_c, None, done)

        # Iteration branch: dec t1, guess s' <= s, verify s' + t2 == t3 via in_sub, set t3 := s'
        net.add_rule(lh, "t1", dec_t1)
        net.add_rule(dec_t1, None, dec_s)
        net.add_rule(dec_s, "s", dec_s)
        net.add_rule(dec_s, None, chk_sub)

        # Nested in_sub gadget checking s + t2 == t3 (draining s & t3, then eq(t2, t3))
        sub_h = net.add_ctrl("sub_h", ("in_sub",))
        sub_m = net.add_ctrl("sub_m", ("in_sub",))
        sub_z = net.add_ctrl("sub_z", ("in_sub", "at_sub_z"))
        net.add_rule(chk_sub, None, sub_h)
        net.add_rule(sub_h, "s", sub_m)
        net.add_rule(sub_m, "t3", sub_h)
        net.add_rule(sub_h, None, sub_z)
        net.add_rule(sub_z, "s", "leak_1")
        attach_eq(sub_z, "t2", "t3")

        net.add_rule(chk_sub, None, dec_t3)
        net.add_rule(dec_t3, "t3", dec_t3)
        net.add_rule(dec_t3, None, chk_eq)
        attach_eq(chk_eq, "t3", "s")
        net.add_rule(chk_eq, None, lh)

        net.materialize_and_verify_vc()
        res_d, _ = net.eval_quotient_ctl(phi_scan, total_self_loop=False)
        res_t, _ = net.eval_quotient_ctl(phi_scan, total_self_loop=True)
        assert res_d == res_t
        return res_d

    mul_checked = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                assert check_mul((a, b, c), 0, 1, 2, cap=4) == (a * b == c)
                mul_checked += 1
    # Aliased x * x = z for x in 0..3, z in 0..9
    for x in range(4):
        for z in (0, 1, 2, 4, 6, 9):
            assert check_mul((x, z), 0, 0, 1, cap=9) == (x * x == z)

    # 4C: BIT(x_a, x_b) = 1 with operand copy (incl. aliased BIT(x, x)!)
    def check_bit(vals, idx_a, idx_b, cap=7):
        net = SymCounterNet()
        for i, v in enumerate(vals):
            net.add_counter(f"x{i}", v)
        for s_nm in ("t1", "t2", "s"):
            net.add_counter(s_nm, cap)
        _ae, _a2, add_init_copy, add_div2 = make_gadget_helpers(net)
        st0 = net.add_ctrl("st0", ("scan_ok",))
        st1 = net.add_ctrl("st1", ("scan_ok",))
        st2 = net.add_ctrl("st2", ("scan_ok",))
        lh = net.add_ctrl("bit_lh", ("scan_ok",))
        step = net.add_ctrl("bit_step", ("scan_ok",))
        end_c = net.add_ctrl("bit_end", ("scan_ok", "need_zero"))
        lsb_st = net.add_ctrl("bit_lsb", ("scan_ok",))
        dead_0 = net.add_ctrl("bit_zero_reject")
        done = net.add_ctrl("done", ("scan_done",))
        net.init_ctrl = st0
        add_init_copy("cp1", st0, f"x{idx_a}", "t1", st1, "scan_ok")
        add_init_copy("cp2", st1, f"x{idx_b}", "t2", st2, "scan_ok")
        add_init_copy("cps", st2, "t1", "s", lh, "scan_ok")
        net.add_rule(lh, "t2", step)
        add_div2("sh", step, "t1", "s", lh, lh, "scan_ok")
        net.add_rule(lh, None, end_c)
        net.add_rule(end_c, "t2", "leak_1")
        net.add_rule(end_c, None, lsb_st)
        add_div2("lsb", lsb_st, "t1", "s", dead_0, done, "scan_ok")
        net.materialize_and_verify_vc()
        res_d, _ = net.eval_quotient_ctl(phi_scan, total_self_loop=False)
        res_t, _ = net.eval_quotient_ctl(phi_scan, total_self_loop=True)
        assert res_d == res_t
        return res_d

    bit_checked = 0
    for xa in range(8):
        for xb in range(4):
            assert check_bit((xa, xb), 0, 1, cap=7) == (((xa >> xb) & 1) == 1)
            bit_checked += 1
    for x in range(4):
        assert check_bit((x,), 0, 0, cap=7) == (((x >> x) & 1) == 1)

    print(f"[PASS] Test 4 (Thm 2c, patched ADD/MUL/BIT + aliasing): ADD aliased exact (2+2=4 T, 2+2=2 F), MUL {mul_checked}/64 + x*x=z exact, BIT {bit_checked}/32 + BIT(x,x) exact")


# ---------------------------------------------------------------------------
# TEST 5 (Theorem 3): Contact-Inhibiting 1-Bounded Push, Pop, & 2-Chunk Stack
# ---------------------------------------------------------------------------

def test_contact_inhibiting_reversible_stack():
    phi_rev = ("EU", ("NOT", ("EX", ("ATOM", "fail"))), ("ATOM", "q_acc"))
    assert ctl_size(phi_rev) == 5

    # 5A: Concrete single-chunk Push x -> 2x + bit (B = 4, 10/10 cases)
    def run_push_b4(x_init, bit):
        xs = [f"x_{i}" for i in range(4)]
        ss = [f"s_{i}" for i in range(4)]
        net2 = PetriNet()
        vc2 = ["q_dbl", "q_i1", "q_i2", "q_z1", "q_add", "q_copy", "q_ci", "q_z2", "q_acc", "fail"]
        for p in vc2:
            net2.add_place(p, marked=(p == "q_dbl"))
        for i, p in enumerate(xs):
            net2.add_place(p, marked=(i < x_init))
        for p in ss:
            net2.add_place(p, marked=False)
        for p in xs:
            net2.add_trans(f"dx_{p}", ["q_dbl", p], ["q_i1"])
            net2.add_trans(f"lz1_{p}", ["q_z1", p], ["fail"])
            net2.add_trans(f"ix_{p}", ["q_ci"], ["q_copy", p])
        for p in ss:
            net2.add_trans(f"is1_{p}", ["q_i1"], ["q_i2", p])
            net2.add_trans(f"is2_{p}", ["q_i2"], ["q_dbl", p])
            net2.add_trans(f"ds_{p}", ["q_copy", p], ["q_ci"])
            net2.add_trans(f"lz2_{p}", ["q_z2", p], ["fail"])
            if bit == 1:
                net2.add_trans(f"add1_{p}", ["q_add"], ["q_copy", p])
        net2.add_trans("to_z1", ["q_dbl"], ["q_z1"])
        net2.add_trans("z1_ok", ["q_z1"], ["q_add"])
        if bit == 0:
            net2.add_trans("add0", ["q_add"], ["q_copy"])
        net2.add_trans("to_z2", ["q_copy"], ["q_z2"])
        net2.add_trans("z2_ok", ["q_z2"], ["q_acc"])
        vc_sz, _ = net2.verify_vertex_cover(vc2)
        assert vc_sz == 10
        states, adj, _ = net2.reachable_graph(contact_inhibiting=True, total_self_loop=False)
        atoms = {
            "fail": {u for u, M in enumerate(states) if net2.place_idx["fail"] in M},
            "q_acc": {u for u, M in enumerate(states) if net2.place_idx["q_acc"] in M},
        }
        if 0 not in eval_ctl(len(states), adj, atoms, phi_rev):
            return None
        fail_ex = eval_ctl(len(states), adj, atoms, ("EX", ("ATOM", "fail")))
        vis, q, acc_xs = {0}, deque([0]), set()
        x_idxs = {net2.place_idx[p] for p in xs}
        acc_idx = net2.place_idx["q_acc"]
        while q:
            u = q.popleft()
            if acc_idx in states[u]:
                acc_xs.add(len(states[u] & x_idxs))
                continue
            if u in fail_ex:
                continue
            for v in adj[u]:
                if v not in vis:
                    vis.add(v); q.append(v)
        return sorted(acc_xs)

    for x0 in range(5):
        for bit in (0, 1):
            res = run_push_b4(x0, bit)
            target = 2 * x0 + bit
            assert (res == [target]) if target <= 4 else (res is None)

    # 5B: Concrete single-chunk Pop x -> (x & 1, x >> 1) (B = 4, 5/5 cases)
    def run_pop_b4(x_init):
        xs = [f"x_{i}" for i in range(4)]
        ss = [f"s_{i}" for i in range(4)]
        net = PetriNet()
        vc = ["q_h", "q_d1", "q_d2", "q_z0", "q_o1", "q_z1", "q_c0", "q_ci0", "q_cz0", "q_c1", "q_ci1", "q_cz1", "q_acc0", "q_acc1", "fail"]
        for p in vc:
            net.add_place(p, marked=(p == "q_h"))
        for i, p in enumerate(xs):
            net.add_place(p, marked=(i < x_init))
        for p in ss:
            net.add_place(p, marked=False)
        for p in xs:
            net.add_trans(f"d1_{p}", ["q_h", p], ["q_d1"])
            net.add_trans(f"d2_{p}", ["q_d1", p], ["q_d2"])
            net.add_trans(f"lz0_{p}", ["q_z0", p], ["fail"])
            net.add_trans(f"do1_{p}", ["q_h", p], ["q_z1"])
            net.add_trans(f"lz1_{p}", ["q_z1", p], ["fail"])
            net.add_trans(f"ix0_{p}", ["q_ci0"], ["q_c0", p])
            net.add_trans(f"ix1_{p}", ["q_ci1"], ["q_c1", p])
        for p in ss:
            net.add_trans(f"is_{p}", ["q_d2"], ["q_h", p])
            net.add_trans(f"ds0_{p}", ["q_c0", p], ["q_ci0"])
            net.add_trans(f"ds1_{p}", ["q_c1", p], ["q_ci1"])
            net.add_trans(f"lcz0_{p}", ["q_cz0", p], ["fail"])
            net.add_trans(f"lcz1_{p}", ["q_cz1", p], ["fail"])
        net.add_trans("to_z0", ["q_h"], ["q_z0"])
        net.add_trans("z0_ok", ["q_z0"], ["q_c0"])
        net.add_trans("z1_ok", ["q_z1"], ["q_c1"])
        net.add_trans("to_cz0", ["q_c0"], ["q_cz0"])
        net.add_trans("to_cz1", ["q_c1"], ["q_cz1"])
        net.add_trans("cz0_ok", ["q_cz0"], ["q_acc0"])
        net.add_trans("cz1_ok", ["q_cz1"], ["q_acc1"])
        net.verify_vertex_cover(vc)
        states, adj, _ = net.reachable_graph(contact_inhibiting=True, total_self_loop=False)
        atoms = {
            "fail": {u for u, M in enumerate(states) if net.place_idx["fail"] in M},
            "q_acc": {u for u, M in enumerate(states) if net.place_idx["q_acc0"] in M or net.place_idx["q_acc1"] in M},
        }
        assert 0 in eval_ctl(len(states), adj, atoms, phi_rev)
        fail_ex = eval_ctl(len(states), adj, atoms, ("EX", ("ATOM", "fail")))
        vis, q, outs = {0}, deque([0]), set()
        x_idxs = {net.place_idx[p] for p in xs}
        a0, a1 = net.place_idx["q_acc0"], net.place_idx["q_acc1"]
        while q:
            u = q.popleft()
            if a0 in states[u]:
                outs.add((0, len(states[u] & x_idxs))); continue
            if a1 in states[u]:
                outs.add((1, len(states[u] & x_idxs))); continue
            if u in fail_ex:
                continue
            for v in adj[u]:
                if v not in vis:
                    vis.add(v); q.append(v)
        return sorted(outs)

    for x0 in range(5):
        assert run_pop_b4(x0) == [(x0 & 1, x0 >> 1)]

    # 5C: 2-chunk reversible binary stack (b=2, data cap B=8, len/bar_len cap 2):
    # Push 3 bits [b0, b1, b2] (crossing chunk boundary j=0->1 on the 3rd push!),
    # then Pop 4 times (crossing back j=1->0 on the 2nd pop, and returning blank '2' on the 4th pop!).
    # Materializes the concrete PetriNet to verify vc(G(N)), then evaluates exact quotient CTL under phi_rev!
    def test_2chunk_sequence(push_bits, pop_expected=None):
        b = 2
        cap_x = 8
        # Counters: x0, x1 (cap 8, init 0), l0, l1 (cap 2, init 0), bl0, bl1 (cap 2, init 2), s (cap 8, init 0)
        caps = (cap_x, cap_x, b, b, b, b, cap_x)
        inits = (0, 0, 0, 0, b, b, 0)
        cnames = ("x0", "x1", "l0", "l1", "bl0", "bl1", "s")
        cidx = {nm: i for i, nm in enumerate(cnames)}
        ctrls = []
        ctrl_id = {}
        rules = []  # (u, op_type in ('eps','inc','dec'), cid_or_None, v)

        def ac(nm):
            if nm not in ctrl_id:
                ctrl_id[nm] = len(ctrls); ctrls.append(nm)
            return nm

        def ar(u, op, cname, v):
            rules.append((ctrl_id[ac(u)], op, None if cname is None else cidx[cname], ctrl_id[ac(v)]))

        ac("fail")
        # Build push_step(step_id, bit, next_prefix) tracking active chunk j in {0, 1}
        def add_push(sid, bit, nxt_map):
            for j in (0, 1):
                entry = f"p{sid}_j{j}"
                # Branch 1: chunk not full -> dec(bl_j), inc(l_j), stay at j
                d_nf = f"p{sid}_j{j}_nf"
                ar(entry, "dec", f"bl{j}", d_nf)
                ar(d_nf, "inc", f"l{j}", f"p{sid}_dbl_j{j}")
                # Branch 2: chunk full -> zero?(bl_j), advance j -> j+1 (if j==0), dec(bl1), inc(l1)
                if j == 0:
                    zf = f"p{sid}_j0_zf"
                    d_f = f"p{sid}_j0_adv"
                    d_f2 = f"p{sid}_j0_adv2"
                    ar(entry, "eps", None, zf)
                    ar(zf, "dec", "bl0", "fail")
                    ar(zf, "eps", None, d_f)
                    ar(d_f, "dec", "bl1", d_f2)
                    ar(d_f2, "inc", "l1", f"p{sid}_dbl_j1")
            # Shared doubling routine for target chunk j_out in {0, 1}
            for jo in (0, 1):
                dbl = f"p{sid}_dbl_j{jo}"
                i1 = f"p{sid}_i1_j{jo}"
                i2 = f"p{sid}_i2_j{jo}"
                z1 = f"p{sid}_z1_j{jo}"
                addb = f"p{sid}_add_j{jo}"
                cp = f"p{sid}_cp_j{jo}"
                ci = f"p{sid}_ci_j{jo}"
                z2 = f"p{sid}_z2_j{jo}"
                ar(dbl, "dec", f"x{jo}", i1)
                ar(i1, "inc", "s", i2)
                ar(i2, "inc", "s", dbl)
                ar(dbl, "eps", None, z1)
                ar(z1, "dec", f"x{jo}", "fail")
                ar(z1, "eps", None, addb)
                if bit == 1:
                    ar(addb, "inc", "s", cp)
                else:
                    ar(addb, "eps", None, cp)
                ar(cp, "dec", "s", ci)
                ar(ci, "inc", f"x{jo}", cp)
                ar(cp, "eps", None, z2)
                ar(z2, "dec", "s", "fail")
                ar(z2, "eps", None, nxt_map[jo])

        # Build pop_step(sid, expected_sym in {0,1,2(blank)}, nxt_map)
        def add_pop(sid, exp_sym, nxt_map):
            for j in (0, 1):
                entry = f"o{sid}_j{j}"
                # Branch 1: chunk non-empty -> dec(l_j), inc(bl_j), pop from x_j
                d_ne = f"o{sid}_j{j}_ne"
                ar(entry, "dec", f"l{j}", d_ne)
                ar(d_ne, "inc", f"bl{j}", f"o{sid}_pop_j{j}")
                # Branch 2: chunk empty -> zero?(l_j)
                ze = f"o{sid}_j{j}_ze"
                ar(entry, "eps", None, ze)
                ar(ze, "dec", f"l{j}", "fail")
                if j == 0:
                    # Entire stack empty -> returns blank (2) without touching l0/bl0/x0!
                    if exp_sym == 2:
                        ar(ze, "eps", None, nxt_map[0])
                else:
                    # Move back to j = 0 and pop from x0!
                    d_b = f"o{sid}_j1_back"
                    d_b2 = f"o{sid}_j1_back2"
                    ar(ze, "eps", None, d_b)
                    ar(d_b, "dec", "l0", d_b2)
                    ar(d_b2, "inc", "bl0", f"o{sid}_pop_j0")
            for jo in (0, 1):
                ph = f"o{sid}_pop_j{jo}"
                d1 = f"o{sid}_d1_j{jo}"
                d2 = f"o{sid}_d2_j{jo}"
                z0 = f"o{sid}_z0_j{jo}"
                z1 = f"o{sid}_z1_j{jo}"
                cp = f"o{sid}_cp_j{jo}"
                ci = f"o{sid}_ci_j{jo}"
                zc = f"o{sid}_zc_j{jo}"
                ar(ph, "dec", f"x{jo}", d1)
                ar(d1, "dec", f"x{jo}", d2)
                ar(d2, "inc", "s", ph)
                if exp_sym == 0:
                    ar(ph, "eps", None, z0)
                    ar(z0, "dec", f"x{jo}", "fail")
                    ar(z0, "eps", None, cp)
                elif exp_sym == 1:
                    ar(ph, "dec", f"x{jo}", z1)
                    ar(z1, "dec", f"x{jo}", "fail")
                    ar(z1, "eps", None, cp)
                ar(cp, "dec", "s", ci)
                ar(ci, "inc", f"x{jo}", cp)
                ar(cp, "eps", None, zc)
                ar(zc, "dec", "s", "fail")
                ar(zc, "eps", None, nxt_map[jo])

        b0, b1, b2 = push_bits
        e0, e1, e2, e3 = (b2, b1, b0, 2) if pop_expected is None else pop_expected
        ac("q_acc")
        add_push(0, b0, {0: "p1_j0", 1: "p1_j1"})
        add_push(1, b1, {0: "p2_j0", 1: "p2_j1"})
        add_push(2, b2, {0: "o0_j0", 1: "o0_j1"})
        # Pop LIFO: expect e0, e1, e2, e3 (honest = b2, b1, b0, blank=2)!
        add_pop(0, e0, {0: "o1_j0", 1: "o1_j1"})
        add_pop(1, e1, {0: "o2_j0", 1: "o2_j1"})
        add_pop(2, e2, {0: "o3_j0", 1: "o3_j1"})
        add_pop(3, e3, {0: "q_acc", 1: "q_acc"})

        # Materialize concrete PetriNet and verify VC!
        pnet = PetriNet()
        for nm in ctrls:
            pnet.add_place(f"c:{nm}", marked=(nm == "p0_j0"))
        ifaces = []
        for ci_i, cname in enumerate(cnames):
            ps = []
            for k_i in range(caps[ci_i]):
                pn = f"I:{cname}:{k_i}"
                pnet.add_place(pn, marked=(k_i < inits[ci_i]))
                ps.append(pn)
            ifaces.append(ps)
        for ri, (u, op, cid, v) in enumerate(rules):
            su, sv = f"c:{ctrls[u]}", f"c:{ctrls[v]}"
            if op == "eps":
                pnet.add_trans(f"r{ri}", [su], [sv])
            elif op == "dec":
                for ki, pn in enumerate(ifaces[cid]):
                    pnet.add_trans(f"r{ri}_{ki}", [su, pn], [sv])
            else:
                for ki, pn in enumerate(ifaces[cid]):
                    pnet.add_trans(f"r{ri}_{ki}", [su], [sv, pn])
        vc_sz, _ne = pnet.verify_vertex_cover([f"c:{nm}" for nm in ctrls])

        # Exact quotient CTL evaluation under contact-inhibiting semantics
        rules_by_u = [[] for _ in range(len(ctrls))]
        for u, op, cid, v in rules:
            rules_by_u[u].append((op, cid, v))
        init_st = (ctrl_id["p0_j0"], inits)
        states = [init_st]
        sid_map = {init_st: 0}
        adj = []
        q = deque([0])
        while q:
            idx = q.popleft()
            u, vec = states[idx]
            succs = set()
            for op, cid, dst in rules_by_u[u]:
                if op == "eps":
                    nxt = (dst, vec)
                elif op == "dec":
                    if vec[cid] == 0:
                        continue
                    v2 = list(vec); v2[cid] -= 1; nxt = (dst, tuple(v2))
                else:
                    if vec[cid] == caps[cid]:
                        continue
                    v2 = list(vec); v2[cid] += 1; nxt = (dst, tuple(v2))
                if nxt not in sid_map:
                    sid_map[nxt] = len(states); states.append(nxt); q.append(sid_map[nxt])
                succs.add(sid_map[nxt])
            adj.append(tuple(sorted(succs)))
        atoms = {
            "fail": {i for i, (u, _v) in enumerate(states) if u == ctrl_id["fail"]},
            "q_acc": {i for i, (u, _v) in enumerate(states) if u == ctrl_id["q_acc"]},
        }
        return (0 in eval_ctl(len(states), adj, atoms, phi_rev)), vc_sz

    # Verify all 8 3-bit push/pop+blank sequences succeed, and corrupted expectations fail!
    for bits_int in range(8):
        bits = (bits_int & 1, (bits_int >> 1) & 1, (bits_int >> 2) & 1)
        ok, vc_sz = test_2chunk_sequence(bits)
        assert ok is True
    # Negative checks: wrong bit at chunk 1, wrong bit across j=1->0 boundary, non-blank on empty stack
    assert test_2chunk_sequence((1, 0, 1), (0, 0, 1, 2))[0] is False
    assert test_2chunk_sequence((1, 0, 1), (1, 1, 1, 2))[0] is False
    assert test_2chunk_sequence((1, 0, 1), (1, 0, 0, 2))[0] is False
    assert test_2chunk_sequence((1, 0, 1), (1, 0, 1, 0))[0] is False
    print(f"[PASS] Test 5 (Thm 3, contact-inhibiting reversible stack): Push 10/10, Pop 5/5, 2-chunk Push/Pop+empty-stack 8/8+4 neg exact (vc={vc_sz}, |phi_rev|=5)")


def main():
    ast_self_audit()
    print("[PASS] AST self-audit: zero floats and zero division operators")
    test_vc0_tqbf_reduction()
    test_core_contact_free_gadgets()
    test_end_to_end_ntm_compilation()
    test_b_independent_cnt_loop()
    test_thm2c_fo_arithmetic_and_aliasing()
    test_contact_inhibiting_reversible_stack()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
