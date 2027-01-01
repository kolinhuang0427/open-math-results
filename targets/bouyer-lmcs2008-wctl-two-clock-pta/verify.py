import ast
import sys
import signal
from fractions import Fraction

signal.alarm(30)

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
TWO = Fraction(2, 1)
THREE = Fraction(3, 1)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("float_const", node.value))
        elif isinstance(node, ast.Div):
            bad.append(("ast_div", node.lineno))
    allowed = {"ast", "fractions", "signal", "sys"}
    if not imports.issubset(allowed):
        bad.append(("imports", sorted(imports)))
    if bad:
        raise AssertionError(f"AST audit failed: {bad}")
    return f"AST_SELF_AUDIT=PASS imports={sorted(imports)} bad=0 nodes={sum(1 for _ in ast.walk(tree))}"


# Guard representation: tuple of (clock_name, op, int_const)
# op in {"<=", "==", ">="}; empty tuple means True.
def eval_guard(guard, v):
    for clk, op, c in guard:
        val = v[clk]
        fc = Fraction(c, 1)
        if op == "<=" and not (val <= fc):
            return False
        if op == "==" and not (val == fc):
            return False
        if op == ">=" and not (val >= fc):
            return False
    return True


def delay_ok(inv, v, t):
    if t < ZERO:
        return False
    # Since all invariants are conjunctions of x|y <= c (convex intervals),
    # checking endpoints 0 and t suffices for all 0 <= t' <= t.
    v_end = {"x": v["x"] + t, "y": v["y"] + t}
    return eval_guard(inv, v) and eval_guard(inv, v_end)


def apply_reset(v, resets):
    nv = {"x": v["x"], "y": v["y"]}
    for r in resets:
        nv[r] = ZERO
    return nv


def forced_delay_for_eq(inv, guard, v, clk, c):
    # Unique t >= 0 such that v[clk] + t == c and invariant holds throughout [0, t].
    t = Fraction(c, 1) - v[clk]
    if t < ZERO:
        return None
    if not delay_ok(inv, v, t):
        return None
    vt = {"x": v["x"] + t, "y": v["y"] + t}
    if not eval_guard(guard, vt):
        return None
    return t


class PTA:
    def __init__(self, init_loc):
        self.init_loc = init_loc
        self.clocks = ("x", "y")
        self.locs = []
        self.invs = {}
        self.cost_loc = {}
        self.lab = {}
        self.edges = []  # (src, guard, resets, dst, cost_edge)
        self.adj = {}

    def add_loc(self, name, inv=(), cost=0, labels=()):
        if name in self.invs:
            raise AssertionError(f"Duplicate loc {name}")
        self.locs.append(name)
        self.invs[name] = tuple(inv)
        self.cost_loc[name] = cost
        self.lab[name] = set(labels)
        self.adj[name] = []

    def add_edge(self, src, guard, resets, dst, cost=0):
        e = (src, tuple(guard), tuple(resets), dst, cost)
        self.edges.append(e)
        self.adj[src].append(e)


def add_gadget(pta, prefix, op, src, dst, main_label):
    if op == "half":
        s1 = f"{prefix}_S1"
        lchk = f"{prefix}_Lchk"
        c2 = f"{prefix}_C2"
        done = f"{prefix}_done"
        s3 = f"{prefix}_S3"
        pta.add_loc(s1, inv=[("x", "<=", 2), ("y", "<=", 1)], cost=0, labels=main_label)
        pta.add_loc(lchk, inv=[("x", "<=", 2), ("y", "<=", 1)], cost=2, labels=main_label + ("chk_half",))
        pta.add_loc(c2, inv=[("x", "<=", 2)], cost=1, labels=("c2_half",))
        pta.add_loc(done, inv=[], cost=0, labels=("done_half",))
        pta.add_loc(s3, inv=[("y", "<=", 1)], cost=0, labels=main_label)
        pta.add_edge(src, [], [], s1)
        pta.add_edge(s1, [], [], lchk)
        pta.add_edge(lchk, [("y", "==", 1)], [], c2)
        pta.add_edge(c2, [("x", "==", 2)], [], done)
        pta.add_edge(done, [], [], done)
        pta.add_edge(lchk, [], ["x"], s3)
        pta.add_edge(s3, [("y", "==", 1)], ["y"], dst)
        return (s1, None, lchk, c2, done, s3, 1, "chk_half", "c2_half", "done_half")

    if op == "third":
        s1 = f"{prefix}_S1"
        lchk = f"{prefix}_Lchk"
        c2 = f"{prefix}_C2"
        done = f"{prefix}_done"
        s3 = f"{prefix}_S3"
        pta.add_loc(s1, inv=[("x", "<=", 2), ("y", "<=", 1)], cost=0, labels=main_label)
        pta.add_loc(lchk, inv=[("x", "<=", 2), ("y", "<=", 1)], cost=3, labels=main_label + ("chk_third",))
        pta.add_loc(c2, inv=[("x", "<=", 2)], cost=1, labels=("c2_third",))
        pta.add_loc(done, inv=[], cost=0, labels=("done_third",))
        pta.add_loc(s3, inv=[("y", "<=", 1)], cost=0, labels=main_label)
        pta.add_edge(src, [], [], s1)
        pta.add_edge(s1, [], [], lchk)
        pta.add_edge(lchk, [("y", "==", 1)], [], c2)
        pta.add_edge(c2, [("x", "==", 2)], [], done)
        pta.add_edge(done, [], [], done)
        pta.add_edge(lchk, [], ["x"], s3)
        pta.add_edge(s3, [("y", "==", 1)], ["y"], dst)
        return (s1, None, lchk, c2, done, s3, 1, "chk_third", "c2_third", "done_third")

    if op == "dbl":
        s1 = f"{prefix}_S1"
        s2 = f"{prefix}_S2"
        lchk = f"{prefix}_Lchk"
        c2 = f"{prefix}_C2"
        done = f"{prefix}_done"
        s3 = f"{prefix}_S3"
        chk_lbl = "chk_dbl" if main_label == ("main_loc",) else "chk_dbl_t"
        c2_lbl = "c2_dbl" if main_label == ("main_loc",) else "c2_dbl_t"
        done_lbl = "done_dbl" if main_label == ("main_loc",) else "done_dbl_t"
        pta.add_loc(s1, inv=[("x", "<=", 1)], cost=0, labels=main_label)
        pta.add_loc(s2, inv=[("y", "<=", 2)], cost=0, labels=main_label)
        pta.add_loc(lchk, inv=[("x", "<=", 2), ("y", "<=", 2)], cost=1, labels=main_label + (chk_lbl,))
        pta.add_loc(c2, inv=[("x", "<=", 2)], cost=2, labels=(c2_lbl,))
        pta.add_loc(done, inv=[], cost=0, labels=(done_lbl,))
        pta.add_loc(s3, inv=[("y", "<=", 2)], cost=0, labels=main_label)
        pta.add_edge(src, [], [], s1)
        pta.add_edge(s1, [("x", "==", 1)], ["x"], s2)
        pta.add_edge(s2, [], [], lchk)
        pta.add_edge(lchk, [("y", "==", 2)], [], c2)
        pta.add_edge(c2, [("x", "==", 2)], [], done)
        pta.add_edge(done, [], [], done)
        pta.add_edge(lchk, [("y", ">=", 1)], ["x"], s3)
        pta.add_edge(s3, [("y", "==", 2)], ["y"], dst)
        return (s1, s2, lchk, c2, done, s3, 2, chk_lbl, c2_lbl, done_lbl)

    if op == "tpl":
        s1 = f"{prefix}_S1"
        s2 = f"{prefix}_S2"
        lchk = f"{prefix}_Lchk"
        c2 = f"{prefix}_C2"
        done = f"{prefix}_done"
        s3 = f"{prefix}_S3"
        chk_lbl = "chk_tpl" if main_label == ("main_loc",) else "chk_tpl_t"
        c2_lbl = "c2_tpl" if main_label == ("main_loc",) else "c2_tpl_t"
        done_lbl = "done_tpl" if main_label == ("main_loc",) else "done_tpl_t"
        pta.add_loc(s1, inv=[("x", "<=", 1)], cost=0, labels=main_label)
        pta.add_loc(s2, inv=[("y", "<=", 3)], cost=0, labels=main_label)
        pta.add_loc(lchk, inv=[("x", "<=", 3), ("y", "<=", 3)], cost=1, labels=main_label + (chk_lbl,))
        pta.add_loc(c2, inv=[("x", "<=", 3)], cost=3, labels=(c2_lbl,))
        pta.add_loc(done, inv=[], cost=0, labels=(done_lbl,))
        pta.add_loc(s3, inv=[("y", "<=", 3)], cost=0, labels=main_label)
        pta.add_edge(src, [], [], s1)
        pta.add_edge(s1, [("x", "==", 1)], ["x"], s2)
        pta.add_edge(s2, [], [], lchk)
        pta.add_edge(lchk, [("y", "==", 3)], [], c2)
        pta.add_edge(c2, [("x", "==", 3)], [], done)
        pta.add_edge(done, [], [], done)
        pta.add_edge(lchk, [("y", ">=", 2)], ["x"], s3)
        pta.add_edge(s3, [("y", "==", 3)], ["y"], dst)
        return (s1, s2, lchk, c2, done, s3, 3, chk_lbl, c2_lbl, done_lbl)

    raise AssertionError(f"Unknown op {op}")


def build_pta(q0, q_halt, instrs):
    # instrs: dict q -> ('inc_a', q') | ('inc_b', q') | ('dec_a', q1, q0p) | ('dec_b', q1, q0p)
    pta = PTA("q_init")
    pta.add_loc("q_init", inv=[("x", "<=", 1)], cost=0, labels=("main_loc",))
    pta.add_loc("halt", inv=[], cost=0, labels=("halt",))
    pta.add_edge("halt", [], [], "halt")
    pta.add_loc("dead", inv=[], cost=0, labels=("dead",))
    pta.add_edge("dead", [], [], "dead")

    if q0 == q_halt:
        pta.add_edge("q_init", [("x", "==", 1)], ["y"], "halt")
        pta.add_edge("q_init", [], [], "dead")
        return pta, {}, None, None

    def loc_name(q):
        return "halt" if q == q_halt else f"L_{q}"

    for q in instrs:
        pta.add_loc(loc_name(q), inv=[("x", "<=", 1)], cost=1, labels=("main_loc",))
    pta.add_edge("q_init", [("x", "==", 1)], ["y"], loc_name(q0))

    # Shared zero-test sub-automata
    pta.add_loc("T3_start", inv=[("x", "<=", 1)], cost=1, labels=("test3_loc",))
    pta.add_loc("T3_ok", inv=[], cost=0, labels=("T3_ok",))
    pta.add_edge("T3_start", [("x", "==", 1)], [], "T3_ok")
    pta.add_edge("T3_ok", [], [], "T3_ok")
    t3_gadget = add_gadget(pta, "T3_tpl", "tpl", "T3_start", "T3_start", ("test3_loc",))

    pta.add_loc("T2_start", inv=[("x", "<=", 1)], cost=1, labels=("test2_loc",))
    pta.add_loc("T2_ok", inv=[], cost=0, labels=("T2_ok",))
    pta.add_edge("T2_start", [("x", "==", 1)], [], "T2_ok")
    pta.add_edge("T2_ok", [], [], "T2_ok")
    t2_gadget = add_gadget(pta, "T2_dbl", "dbl", "T2_start", "T2_start", ("test2_loc",))

    gadgets = {}
    for q, ins in instrs.items():
        kind = ins[0]
        if kind == "inc_a":
            gadgets[q] = ("half", add_gadget(pta, f"G_{q}", "half", loc_name(q), loc_name(ins[1]), ("main_loc",)))
        elif kind == "inc_b":
            gadgets[q] = ("third", add_gadget(pta, f"G_{q}", "third", loc_name(q), loc_name(ins[1]), ("main_loc",)))
        elif kind == "dec_a":
            lpos = f"L_{q}_pos_a"
            lzero = f"L_{q}_zero_a"
            pta.add_loc(lpos, inv=[("x", "<=", 1)], cost=1, labels=("main_loc", "pos_a"))
            pta.add_loc(lzero, inv=[("x", "<=", 1)], cost=1, labels=("main_loc", "zero_a"))
            pta.add_edge(loc_name(q), [], [], lpos)
            pta.add_edge(loc_name(q), [], [], lzero)
            pta.add_edge(lpos, [], [], "T3_start")
            pta.add_edge(lzero, [], [], "T3_start")
            pta.add_edge(lzero, [], [], loc_name(ins[2]))
            gadgets[q] = ("dbl", add_gadget(pta, f"G_{q}", "dbl", lpos, loc_name(ins[1]), ("main_loc",)))
        elif kind == "dec_b":
            lpos = f"L_{q}_pos_b"
            lzero = f"L_{q}_zero_b"
            pta.add_loc(lpos, inv=[("x", "<=", 1)], cost=1, labels=("main_loc", "pos_b"))
            pta.add_loc(lzero, inv=[("x", "<=", 1)], cost=1, labels=("main_loc", "zero_b"))
            pta.add_edge(loc_name(q), [], [], lpos)
            pta.add_edge(loc_name(q), [], [], lzero)
            pta.add_edge(lpos, [], [], "T2_start")
            pta.add_edge(lzero, [], [], "T2_start")
            pta.add_edge(lzero, [], [], loc_name(ins[2]))
            gadgets[q] = ("tpl", add_gadget(pta, f"G_{q}", "tpl", lpos, loc_name(ins[1]), ("main_loc",)))
        else:
            raise AssertionError(f"Unknown instr {ins}")

    # Make every non-sink location non-blocking via an unguarded 0-cost edge to dead
    sinks = {"halt", "dead", "T2_ok", "T3_ok"}
    for loc in pta.locs:
        if loc in sinks or loc.endswith("_done"):
            continue
        pta.add_edge(loc, [], [], "dead")

    return pta, gadgets, t3_gadget, t2_gadget


def audit_pta_syntactic(pta):
    assert pta.clocks == ("x", "y") and len(pta.clocks) == 2
    for loc in pta.locs:
        assert pta.cost_loc[loc] in (0, 1, 2, 3), (loc, pta.cost_loc[loc])
        for clk, op, c in pta.invs[loc]:
            assert clk in ("x", "y") and op in ("<=", "==", ">=") and c in (1, 2, 3)
        # Non-blocking check: either empty-inv self-loop sink, or unguarded edge to empty-inv sink dead
        has_self_sink = (
            pta.invs[loc] == ()
            and any(e[1] == () and e[2] == () and e[3] == loc and e[4] == 0 for e in pta.adj[loc])
        )
        has_dead_escape = any(
            e[1] == () and e[2] == () and e[3] == "dead" and e[4] == 0 for e in pta.adj[loc]
        )
        assert has_self_sink or has_dead_escape, f"Location {loc} may block"
        if has_self_sink:
            assert pta.cost_loc[loc] == 0
    for src, guard, resets, dst, ec in pta.edges:
        assert ec == 0
        for clk, op, c in guard:
            assert clk in ("x", "y") and op in ("<=", "==", ">=") and c in (1, 2, 3)
        for r in resets:
            assert r in ("x", "y")
    # Per-copy gadget disjointness: each _Lchk -> {_C2, _S3, dead}, each _C2 -> {_done, dead}, each _done -> {_done}
    for loc in pta.locs:
        if loc.endswith("_Lchk"):
            pref = loc[:-5]
            dsts = {e[3] for e in pta.adj[loc]}
            assert dsts == {f"{pref}_C2", f"{pref}_S3", "dead"}, (loc, dsts)
        elif loc.endswith("_C2"):
            pref = loc[:-3]
            dsts = {e[3] for e in pta.adj[loc]}
            assert dsts == {f"{pref}_done", "dead"}, (loc, dsts)
        elif loc.endswith("_done"):
            dsts = {e[3] for e in pta.adj[loc]}
            assert dsts == {loc}, (loc, dsts)


def eval_chi_on_pta(pta, lchk, v_start, target_cost, chk_lbl, c2_lbl, done_lbl):
    # Exact DFS over mixed moves obeying:
    #   pi=0: (lchk, v_start)
    #   0 < pi' < pi: label contains chk_lbl or c2_lbl
    #   pi: label contains done_lbl, total cost == target_cost
    # Returns True iff such a witness exists (and target done_loc has infinite non-Zeno self-loop).
    results = []
    def dfs(loc, v, cost_so_far, pi):
        if pi > 0 and done_lbl in pta.lab[loc]:
            if cost_so_far == target_cost:
                # Verify infinite non-Zeno continuation at done_loc (delay=1 self-loop)
                assert delay_ok(pta.invs[loc], v, ONE)
                assert any(e[1] == () and e[2] == () and e[3] == loc for e in pta.adj[loc])
                results.append((pi, cost_so_far))
            return
        if pi > 0 and not (chk_lbl in pta.lab[loc] or c2_lbl in pta.lab[loc]):
            return
        if pi >= 4:
            return
        for _, guard, resets, dst, ec in pta.adj[loc]:
            if not (chk_lbl in pta.lab[dst] or c2_lbl in pta.lab[dst] or done_lbl in pta.lab[dst]):
                continue
            # All outgoing edges inside chi have exact equality guards on x or y (except done self-loop).
            eq_guards = [(clk, c) for clk, op, c in guard if op == "=="]
            if not eq_guards:
                continue
            clk, c = eq_guards[0]
            t = forced_delay_for_eq(pta.invs[loc], guard, v, clk, c)
            if t is None:
                continue
            vt = {"x": v["x"] + t, "y": v["y"] + t}
            vn = apply_reset(vt, resets)
            if not eval_guard(pta.invs[dst], vn):
                continue
            nc = cost_so_far + t * pta.cost_loc[loc] + ec
            dfs(dst, vn, nc, pi + 1)
    dfs(lchk, v_start, ZERO, 0)
    return len(results) > 0, results


def run_gadget_on_pta(pta, src, v_start, gadget, delay_choice, lchk_delay=ZERO, src_delay=ZERO):
    # Executes src -> ... -> dst literally on pta's edges/invs/costs.
    s1, s2, lchk, c2, done, s3, c_op, chk_lbl, c2_lbl, done_lbl = gadget
    cost = ZERO
    # 1. src -> s1
    if not delay_ok(pta.invs[src], v_start, src_delay):
        return None, "src_inv"
    v = {"x": v_start["x"] + src_delay, "y": v_start["y"] + src_delay}
    cost += src_delay * pta.cost_loc[src]
    e_src = [e for e in pta.adj[src] if e[3] == s1][0]
    if not eval_guard(e_src[1], v):
        return None, "src_guard"
    v = apply_reset(v, e_src[2])
    cost += e_src[4]
    if not eval_guard(pta.invs[s1], v):
        return None, "s1_entry"

    # 2. s1 -> (s2 ->) lchk
    if s2 is None:
        if not delay_ok(pta.invs[s1], v, delay_choice):
            return None, "s1_delay"
        v = {"x": v["x"] + delay_choice, "y": v["y"] + delay_choice}
        cost += delay_choice * pta.cost_loc[s1]
        e_s1 = [e for e in pta.adj[s1] if e[3] == lchk][0]
        if not eval_guard(e_s1[1], v):
            return None, "s1_guard"
        v = apply_reset(v, e_s1[2])
        cost += e_s1[4]
    else:
        e_s1 = [e for e in pta.adj[s1] if e[3] == s2][0]
        clk, c = [(ck, cc) for ck, op, cc in e_s1[1] if op == "=="][0]
        t = forced_delay_for_eq(pta.invs[s1], e_s1[1], v, clk, c)
        if t is None:
            return None, "s1_eq_fail"
        v = {"x": v["x"] + t, "y": v["y"] + t}
        cost += t * pta.cost_loc[s1]
        v = apply_reset(v, e_s1[2])
        cost += e_s1[4]
        if not eval_guard(pta.invs[s2], v):
            return None, "s2_entry"
        if not delay_ok(pta.invs[s2], v, delay_choice):
            return None, "s2_delay"
        v = {"x": v["x"] + delay_choice, "y": v["y"] + delay_choice}
        cost += delay_choice * pta.cost_loc[s2]
        e_s2 = [e for e in pta.adj[s2] if e[3] == lchk][0]
        if not eval_guard(e_s2[1], v):
            return None, "s2_guard"
        v = apply_reset(v, e_s2[2])
        cost += e_s2[4]

    if not eval_guard(pta.invs[lchk], v):
        return None, "lchk_entry"
    # 3. Evaluate chi_op at (lchk, v)
    ok_chi, _ = eval_chi_on_pta(pta, lchk, v, c_op, chk_lbl, c2_lbl, done_lbl)
    if not ok_chi:
        return None, "chi_false"

    # 4. lchk -> s3 with lchk_delay
    if not delay_ok(pta.invs[lchk], v, lchk_delay):
        return None, "lchk_delay"
    v = {"x": v["x"] + lchk_delay, "y": v["y"] + lchk_delay}
    cost += lchk_delay * pta.cost_loc[lchk]
    e_lchk = [e for e in pta.adj[lchk] if e[3] == s3][0]
    if not eval_guard(e_lchk[1], v):
        return None, "lchk_guard"
    v = apply_reset(v, e_lchk[2])
    cost += e_lchk[4]
    if not eval_guard(pta.invs[s3], v):
        return None, "s3_entry"

    # 5. s3 -> dst
    e_s3 = [e for e in pta.adj[s3] if e[3] != "dead"][0]
    clk, c = [(ck, cc) for ck, op, cc in e_s3[1] if op == "=="][0]
    t = forced_delay_for_eq(pta.invs[s3], e_s3[1], v, clk, c)
    if t is None:
        return None, "s3_eq_fail"
    v = {"x": v["x"] + t, "y": v["y"] + t}
    cost += t * pta.cost_loc[s3]
    v = apply_reset(v, e_s3[2])
    cost += e_s3[4]
    if not eval_guard(pta.invs[e_s3[3]], v):
        return None, "dst_entry"
    if cost != ZERO:
        return None, f"cost_nonzero={cost}"
    return (e_s3[3], v, cost), "OK"


def eval_psi_zero_on_pta(pta, entry_loc, v_start, which, max_iters=20):
    # Evaluates psi_{a=0} (which=='a', T3_start, tpl) or psi_{b=0} (which=='b', T2_start, dbl)
    # directly on pta from (entry_loc, v_start).
    if which == "a":
        t_start, t_ok, test_lbl = "T3_start", "T3_ok", "test3_loc"
        g_prefix = "T3_tpl"
        c_op, chk_lbl, c2_lbl, done_lbl = 3, "chk_tpl_t", "c2_tpl_t", "done_tpl_t"
        s1, s2, lchk, c2, done, s3 = (
            f"{g_prefix}_S1", f"{g_prefix}_S2", f"{g_prefix}_Lchk",
            f"{g_prefix}_C2", f"{g_prefix}_done", f"{g_prefix}_S3",
        )
    else:
        t_start, t_ok, test_lbl = "T2_start", "T2_ok", "test2_loc"
        g_prefix = "T2_dbl"
        c_op, chk_lbl, c2_lbl, done_lbl = 2, "chk_dbl_t", "c2_dbl_t", "done_dbl_t"
        s1, s2, lchk, c2, done, s3 = (
            f"{g_prefix}_S1", f"{g_prefix}_S2", f"{g_prefix}_Lchk",
            f"{g_prefix}_C2", f"{g_prefix}_done", f"{g_prefix}_S3",
        )
    gadget = (s1, s2, lchk, c2, done, s3, c_op, chk_lbl, c2_lbl, done_lbl)
    assert any(e[3] == t_start and e[1] == () and e[2] == () and e[4] == 0 for e in pta.adj[entry_loc])
    # entry_loc has cost >= 1 -> d_0 = 0 forced
    assert pta.cost_loc[entry_loc] >= 1
    assert eval_guard(pta.invs[t_start], v_start)
    cur = {"x": v_start["x"], "y": v_start["y"]}
    for it in range(max_iters):
        assert test_lbl in pta.lab[t_start]
        # Can exit to t_ok iff x == 1 (since cost_loc[t_start] == 1 forces delay 0)
        e_ok = [e for e in pta.adj[t_start] if e[3] == t_ok][0]
        if eval_guard(e_ok[1], cur):
            assert delay_ok(pta.invs[t_ok], cur, ONE)
            assert any(e[1] == () and e[2] == () and e[3] == t_ok for e in pta.adj[t_ok])
            return True, it
        # Otherwise must take the unique gadget iteration with pinned s
        # (verify uniqueness directly against +/-1e-6 delay perturbations and +1e-6 lchk delay)
        x = cur["x"]
        d_pin = (TWO - TWO * x) if which == "a" else (ONE - x)
        eps_u = Fraction(1, 1000000)
        assert run_gadget_on_pta(pta, t_start, cur, gadget, d_pin - eps_u)[0] is None
        assert run_gadget_on_pta(pta, t_start, cur, gadget, d_pin + eps_u)[0] is None
        assert run_gadget_on_pta(pta, t_start, cur, gadget, d_pin, lchk_delay=eps_u)[0] is None
        res, why = run_gadget_on_pta(pta, t_start, cur, gadget, d_pin)
        if res is None:
            return False, why
        dst, nxt, _ = res
        assert dst == t_start and nxt["y"] == ZERO
        cur = nxt
    return False, "max_iters"


def simulate_minsky_on_pta(q0, q_halt, instrs, max_steps=100):
    pta, gadgets, t3_g, t2_g = build_pta(q0, q_halt, instrs)
    audit_pta_syntactic(pta)
    # q_init -> L_{q0}
    t_init = forced_delay_for_eq(pta.invs["q_init"], [("x", "==", 1)], {"x": ZERO, "y": ZERO}, "x", 1)
    assert t_init == ONE
    v = {"x": ONE, "y": ZERO}
    cur_q = q0
    if cur_q == q_halt:
        assert delay_ok(pta.invs["halt"], v, ONE)
        return True, 0, v, pta

    cur_loc = f"L_{cur_q}"
    assert eval_guard(pta.invs[cur_loc], v)
    steps = 0
    seen_states = set()
    while cur_q != q_halt and steps < max_steps:
        key = (cur_q, v["x"], v["y"])
        if key in seen_states:
            return False, steps, v, pta
        seen_states.add(key)
        steps += 1
        ins = instrs[cur_q]
        kind = ins[0]
        x = v["x"]
        if kind == "inc_a":
            res, why = run_gadget_on_pta(pta, cur_loc, v, gadgets[cur_q][1], ONE - x * Fraction(1, 2))
            assert res is not None, why
            dst, v, _ = res
            cur_q = ins[1]
            assert dst == ("halt" if cur_q == q_halt else f"L_{cur_q}")
        elif kind == "inc_b":
            res, why = run_gadget_on_pta(pta, cur_loc, v, gadgets[cur_q][1], ONE - x * Fraction(1, 3))
            assert res is not None, why
            dst, v, _ = res
            cur_q = ins[1]
            assert dst == ("halt" if cur_q == q_halt else f"L_{cur_q}")
        elif kind == "dec_a":
            lpos = f"L_{cur_q}_pos_a"
            lzero = f"L_{cur_q}_zero_a"
            psi_p, _ = eval_psi_zero_on_pta(pta, lpos, v, "a")
            psi_z, _ = eval_psi_zero_on_pta(pta, lzero, v, "a")
            assert psi_p == psi_z
            if psi_z:
                # Only zero_a allowed (pos_a requires not psi_{a=0})
                cur_q = ins[2]
                dst = "halt" if cur_q == q_halt else f"L_{cur_q}"
                assert any(e[3] == dst and e[1] == () and e[2] == () for e in pta.adj[lzero])
            else:
                res, why = run_gadget_on_pta(pta, lpos, v, gadgets[cur_q][1], ONE - x)
                assert res is not None, why
                dst, v, _ = res
                cur_q = ins[1]
                assert dst == ("halt" if cur_q == q_halt else f"L_{cur_q}")
        elif kind == "dec_b":
            lpos = f"L_{cur_q}_pos_b"
            lzero = f"L_{cur_q}_zero_b"
            psi_p, _ = eval_psi_zero_on_pta(pta, lpos, v, "b")
            psi_z, _ = eval_psi_zero_on_pta(pta, lzero, v, "b")
            assert psi_p == psi_z
            if psi_z:
                cur_q = ins[2]
                dst = "halt" if cur_q == q_halt else f"L_{cur_q}"
                assert any(e[3] == dst and e[1] == () and e[2] == () for e in pta.adj[lzero])
            else:
                res, why = run_gadget_on_pta(pta, lpos, v, gadgets[cur_q][1], TWO - TWO * x)
                assert res is not None, why
                dst, v, _ = res
                cur_q = ins[1]
                assert dst == ("halt" if cur_q == q_halt else f"L_{cur_q}")
        cur_loc = "halt" if cur_q == q_halt else f"L_{cur_q}"
    if cur_q == q_halt:
        assert delay_ok(pta.invs["halt"], v, ONE)
        assert any(e[1] == () and e[2] == () and e[3] == "halt" for e in pta.adj["halt"])
        return True, steps, v, pta
    return False, steps, v, pta


def main():
    print(ast_self_audit(__file__))

    # 1. Test ALL 4 gadgets & both zero-tests on the ACTUAL constructed PTA across (a,b) in {0..5}^2
    unit_instrs = {
        "h": ("inc_a", "H"),
        "t": ("inc_b", "H"),
        "da": ("dec_a", "H", "H"),
        "db": ("dec_b", "H", "H"),
    }
    pta, g, _, _ = build_pta("h", "H", unit_instrs)
    audit_pta_syntactic(pta)
    half_g, third_g, dbl_g, tpl_g = g["h"][1], g["t"][1], g["da"][1], g["db"][1]

    grid_ok = 0
    neg_ok = 0
    for a in range(6):
        for b in range(6):
            x = Fraction(1, (2 ** a) * (3 ** b))
            v = {"x": x, "y": ZERO}
            # inc_a (half)
            d_half = ONE - x * Fraction(1, 2)
            res, why = run_gadget_on_pta(pta, "L_h", v, half_g, d_half)
            assert res is not None and res[0] == "halt" and res[1] == {"x": x * Fraction(1, 2), "y": ZERO}, (a, b, why)
            # inc_b (third)
            d_third = ONE - x * Fraction(1, 3)
            res, why = run_gadget_on_pta(pta, "L_t", v, third_g, d_third)
            assert res is not None and res[0] == "halt" and res[1] == {"x": x * Fraction(1, 3), "y": ZERO}, (a, b, why)
            # perturbations & urgency violations
            for eps in (Fraction(-1, 1000), Fraction(1, 1000), Fraction(-1, 1000000), Fraction(1, 1000000)):
                r1, _ = run_gadget_on_pta(pta, "L_h", v, half_g, d_half + eps)
                r2, _ = run_gadget_on_pta(pta, "L_t", v, third_g, d_third + eps)
                assert r1 is None and r2 is None
                neg_ok += 2
            for ud in (Fraction(1, 100), Fraction(1, 1000000)):
                r1, _ = run_gadget_on_pta(pta, "L_h", v, half_g, d_half, lchk_delay=ud)
                r2, _ = run_gadget_on_pta(pta, "L_h", v, half_g, d_half, src_delay=ud)
                assert r1 is None and r2 is None
                neg_ok += 2
            # zero-tests (evaluated directly on PTA from L_da_zero_a / L_db_zero_b)
            za, _ = eval_psi_zero_on_pta(pta, "L_da_zero_a", v, "a")
            zb, _ = eval_psi_zero_on_pta(pta, "L_db_zero_b", v, "b")
            assert za == (a == 0), (a, b, za)
            assert zb == (b == 0), (a, b, zb)
            # dbl & tpl
            d_dbl = ONE - x
            r_dbl, w_dbl = run_gadget_on_pta(pta, "L_da_pos_a", v, dbl_g, d_dbl)
            if x <= Fraction(1, 2):
                assert r_dbl is not None and r_dbl[1] == {"x": x * TWO, "y": ZERO}, (a, b, w_dbl)
            else:
                assert r_dbl is None and w_dbl == "lchk_guard", (a, b, w_dbl)
                neg_ok += 1
            for eps in (Fraction(-1, 1000), Fraction(1, 1000)):
                assert run_gadget_on_pta(pta, "L_da_pos_a", v, dbl_g, d_dbl + eps)[0] is None
                neg_ok += 1
            assert run_gadget_on_pta(pta, "L_da_pos_a", v, dbl_g, d_dbl, lchk_delay=Fraction(1, 1000))[0] is None
            neg_ok += 1

            d_tpl = TWO - TWO * x
            r_tpl, w_tpl = run_gadget_on_pta(pta, "L_db_pos_b", v, tpl_g, d_tpl)
            if x <= Fraction(1, 3):
                assert r_tpl is not None and r_tpl[1] == {"x": x * THREE, "y": ZERO}, (a, b, w_tpl)
            else:
                assert r_tpl is None and w_tpl == "lchk_guard", (a, b, w_tpl)
                neg_ok += 1
            for eps in (Fraction(-1, 1000), Fraction(1, 1000)):
                assert run_gadget_on_pta(pta, "L_db_pos_b", v, tpl_g, d_tpl + eps)[0] is None
                neg_ok += 1
            assert run_gadget_on_pta(pta, "L_db_pos_b", v, tpl_g, d_tpl, lchk_delay=Fraction(1, 1000))[0] is None
            neg_ok += 1
            grid_ok += 1

    # 2. Check no bogus bypass edge exists from L_chk to halt or from S1/S2/S3 to C2/done/T*_ok
    bad_labels = {"halt", "dead", "T2_ok", "T3_ok", "done_half", "done_third", "done_dbl", "done_tpl", "done_dbl_t", "done_tpl_t"}
    for loc in pta.locs:
        if "chk_half" in pta.lab[loc] or "chk_third" in pta.lab[loc] or "chk_dbl" in pta.lab[loc] or "chk_tpl" in pta.lab[loc]:
            dsts = {e[3] for e in pta.adj[loc]}
            assert "halt" not in dsts and "T2_ok" not in dsts and "T3_ok" not in dsts
        if loc.endswith("_S1") or loc.endswith("_S2") or loc.endswith("_S3"):
            for e in pta.adj[loc]:
                assert not (pta.lab[e[3]] & {"c2_half", "c2_third", "c2_dbl", "c2_tpl", "c2_dbl_t", "c2_tpl_t"})
                assert not (pta.lab[e[3]] & bad_labels - {"dead", "halt"})

    # 3. End-to-end 2-counter Minsky machines on built PTAs!
    # M0: trivial q0 == q_halt
    h0, s0, v0, _ = simulate_minsky_on_pta("H", "H", {})
    assert h0 and s0 == 0 and v0 == {"x": ONE, "y": ZERO}

    # M1: inc_a x3, inc_b x2, while a>0: (dec_a, inc_b x2) -> halt at (0, 8), x = 1/6561
    m1 = {
        "a1": ("inc_a", "a2"),
        "a2": ("inc_a", "a3"),
        "a3": ("inc_a", "b1"),
        "b1": ("inc_b", "b2"),
        "b2": ("inc_b", "loop"),
        "loop": ("dec_a", "bb1", "H"),
        "bb1": ("inc_b", "bb2"),
        "bb2": ("inc_b", "loop"),
    }
    h1, s1, v1, _ = simulate_minsky_on_pta("a1", "H", m1)
    assert h1 and s1 == 15 and v1 == {"x": Fraction(1, 3 ** 8), "y": ZERO}

    # M2: zero_a -> zero_b -> inc_a x2, inc_b x3, transfer b->a, dec_a to 0, zero_b -> halt at (0, 0), x = 1
    m2 = {
        "z0": ("dec_a", "bad", "z1"),
        "z1": ("dec_b", "bad", "a1"),
        "bad": ("inc_a", "bad"),
        "a1": ("inc_a", "a2"),
        "a2": ("inc_a", "b1"),
        "b1": ("inc_b", "b2"),
        "b2": ("inc_b", "b3"),
        "b3": ("inc_b", "tb"),
        "tb": ("dec_b", "ta", "da"),
        "ta": ("inc_a", "tb"),
        "da": ("dec_a", "da", "zb"),
        "zb": ("dec_b", "bad", "H"),
    }
    h2, s2, v2, _ = simulate_minsky_on_pta("z0", "H", m2)
    assert h2 and v2 == {"x": ONE, "y": ZERO}

    # M3: non-halting (a stays 1, b grows: 0, 1, 2, ...; zero_a always False)
    m3 = {
        "s": ("inc_a", "loop"),
        "loop": ("dec_a", "mb", "H"),
        "mb": ("inc_b", "ma"),
        "ma": ("inc_a", "loop"),
    }
    h3, s3, v3, _ = simulate_minsky_on_pta("s", "H", m3, max_steps=31)
    assert (not h3) and s3 == 31 and v3 == {"x": Fraction(1, 2 * (3 ** 10)), "y": ZERO}

    # M4: non-halting (b stays 2, a grows: 0, 1, 2, ...; zero_b always False)
    m4 = {
        "s1": ("inc_b", "s2"),
        "s2": ("inc_b", "loop"),
        "loop": ("dec_b", "ma", "H"),
        "ma": ("inc_a", "mb"),
        "mb": ("inc_b", "loop"),
    }
    h4, s4, v4, _ = simulate_minsky_on_pta("s1", "H", m4, max_steps=20)
    assert (not h4) and s4 == 20 and v4 == {"x": Fraction(1, (2 ** 6) * (3 ** 2)), "y": ZERO}

    print(
        f"BOUYER_WCTL_2CLOCK_OK grid={grid_ok}/36 neg_controls={neg_ok} "
        f"M0=(halt={h0},s={s0},x={v0['x']}) "
        f"M1=(halt={h1},s={s1},x={v1['x']}) "
        f"M2=(halt={h2},s={s2},x={v2['x']}) "
        f"M3=(halt={h3},s={s3},x={v3['x']}) "
        f"M4=(halt={h4},s={s4},x={v4['x']})"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
