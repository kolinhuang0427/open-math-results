import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    banned = {
        "float",
        "complex",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "divmod",
        "__import__",
    }
    open_calls = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("bad import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            if type(node.op).__name__ not in ("Add", "Sub", "Mult"):
                raise AssertionError("bad binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.UnaryOp):
            if type(node.op).__name__ not in ("Not", "USub"):
                raise AssertionError("bad unop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("bad constant type")
        elif isinstance(node, ast.Name) and node.id in banned:
            raise AssertionError("banned name: " + node.id)
        elif isinstance(node, ast.Attribute) and node.attr in banned.union({"open"}):
            raise AssertionError("banned attr: " + node.attr)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls.append(node.lineno)
    if len(open_calls) != 1:
        raise AssertionError("expected 1 open call")
    return nodes


def eval_bu_vpta(tree, int0_rules, push2_rules, int2_rules, pop2_rules=None, pop2_bot=None):
    """Exact bottom-up VPTA evaluator returning set of (state, stack_tuple).

    Stack top is index 0 of stack_tuple; empty stack bot is ().
    """
    if pop2_rules is None:
        pop2_rules = {}
    if pop2_bot is None:
        pop2_bot = {}
    if isinstance(tree, tuple) and len(tree) == 1:
        sym = tree[0]
        res = set()
        for q in int0_rules.get(sym, ()):
            res.add((q, ()))
        return res
    sym, left, right = tree
    lset = eval_bu_vpta(left, int0_rules, push2_rules, int2_rules, pop2_rules, pop2_bot)
    rset = eval_bu_vpta(right, int0_rules, push2_rules, int2_rules, pop2_rules, pop2_bot)
    out = set()
    if sym in pop2_rules or sym in pop2_bot:
        # Empty-stack pop rules
        l_bot = {q1 for q1, s in lset if not s}
        r_bot = {q2 for q2, s in rset if not s}
        bmap = pop2_bot.get(sym, {})
        for q1 in l_bot:
            for q2 in r_bot:
                for q in bmap.get((q1, q2), ()):
                    out.add((q, ()))
        # Non-empty pop rules: f(q1(h1(y)), q2(h2(y))) -> q(y)
        l_by_tail = {}
        for q1, s in lset:
            if s:
                l_by_tail.setdefault(s[1:], set()).add((q1, s[0]))
        r_by_tail = {}
        for q2, s in rset:
            if s:
                r_by_tail.setdefault(s[1:], set()).add((q2, s[0]))
        pmap = pop2_rules.get(sym, {})
        for tail, lhs in l_by_tail.items():
            rhs = r_by_tail.get(tail)
            if not rhs:
                continue
            for q1, h1 in lhs:
                for q2, h2 in rhs:
                    for q in pmap.get((q1, h1, q2, h2), ()):
                        out.add((q, tail))
    l_by_s = {}
    for q1, s in lset:
        l_by_s.setdefault(s, set()).add(q1)
    r_by_s = {}
    for q2, s in rset:
        r_by_s.setdefault(s, set()).add(q2)
    for s, q1s in l_by_s.items():
        q2s = r_by_s.get(s)
        if not q2s:
            continue
        if sym in push2_rules:
            rmap = push2_rules[sym]
            for q1 in q1s:
                for q2 in q2s:
                    for q, h in rmap.get((q1, q2), ()):
                        out.add((q, (h,) + s))
        elif sym in int2_rules:
            rmap = int2_rules[sym]
            for q1 in q1s:
                for q2 in q2s:
                    for q in rmap.get((q1, q2), ()):
                        out.add((q, s))
    return out


def make_balanced(bits, node_sym="g"):
    if len(bits) == 1:
        return (bits[0],)
    mid = 0
    total = len(bits)
    while mid + mid < total:
        mid = mid + 1
    assert mid + mid == total
    return (node_sym, make_balanced(bits[:mid], node_sym), make_balanced(bits[mid:], node_sym))


def test_complement_lneq():
    """Verify the 4-state POP-free BU-VPTA for L_neq on all 256 pairs of height-2 trees."""
    int0 = {
        0: [("STAR",), ("BIT", 0)],
        1: [("STAR",), ("BIT", 1)],
    }
    gmap = {(("STAR",), ("STAR",)): [(("STAR",), "L"), (("STAR",), "R")]}
    for b in (0, 1):
        gmap[(("BIT", b), ("STAR",))] = [(("BIT", b), "L")]
        gmap[(("STAR",), ("BIT", b))] = [(("BIT", b), "R")]
    push2 = {"g": gmap}
    int2 = {
        "f": {
            (("BIT", 0), ("BIT", 1)): ["F"],
            (("BIT", 1), ("BIT", 0)): ["F"],
        }
    }
    words = []
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for d in (0, 1):
                    words.append((a, b, c, d))
    evals = {}
    for w in words:
        t = make_balanced(w, "g")
        evals[w] = eval_bu_vpta(t, int0, push2, int2)

    pairs = 0
    for u in words:
        for v in words:
            lu = {}
            for q, s in evals[u]:
                lu.setdefault(s, set()).add(q)
            lv = {}
            for q, s in evals[v]:
                lv.setdefault(s, set()).add(q)
            acc = False
            for s, q1s in lu.items():
                q2s = lv.get(s)
                if not q2s:
                    continue
                if (("BIT", 0) in q1s and ("BIT", 1) in q2s) or (("BIT", 1) in q1s and ("BIT", 0) in q2s):
                    acc = True
            if acc != (u != v):
                raise AssertionError("L_neq failed on " + str((u, v)))
            pairs = pairs + 1
    # Concrete pigeonhole witness: |Q|=4, |Gamma_1|=2, n=3 -> 2^(2^3)=256 > 4*4*2^3=128
    lhs = 1
    for _ in range(8):
        lhs = lhs * 2
    assert lhs == 256 and 256 > 4 * 4 * 8
    return pairs


def test_empty_stack_comb():
    """Verify the POP2 comb W(x, n) drains stack height n to empty stack bot."""
    # D_0 = a, D_k = g(D_{k-1}, D_{k-1}); W(x, 0) = x, W(x, k) = pop(W(x, k-1), D_k)
    # Wait: W(x, k-1) has stack height 1 when popped against D_1 (height 1) -> height 0!
    # More precisely, for height n: apply pop against D_n, D_{n-1}, ..., D_1:
    #   stack(x) = n, stack(D_n) = n -> pop -> n-1;
    #   then pop against D_{n-1} (height n-1) -> n-2; ...; pop against D_1 (height 1) -> 0 (bot)!
    int0 = {"a": ["Q", "D"]}
    push2 = {"g": {("Q", "Q"): [("Q", "L"), ("Q", "R")], ("D", "D"): [("D", "L"), ("D", "R")]}}
    pop2 = {
        "pop": {
            ("Q", "L", "D", "L"): ["Q"],
            ("Q", "R", "D", "R"): ["Q"],
            ("Q", "L", "D", "R"): ["Q"],
            ("Q", "R", "D", "L"): ["Q"],
        }
    }
    int2 = {}
    d_trees = [("a",)]
    for k in range(1, 4):
        d_trees.append(("g", d_trees[k - 1], d_trees[k - 1]))
    # Wrap x = D_3 (height 3, stack in {L, R}^3) with pop against D_3, D_2, D_1
    w = d_trees[3]
    for h in (3, 2, 1):
        w = ("pop", w, d_trees[h])
    res = eval_bu_vpta(w, int0, push2, int2, pop2, {})
    assert res == {("Q", ())}, "unexpected empty-stack comb result: " + str(res)
    # If x has wrong height (D_2, height 2) against pop-D_3..D_1, it cannot reach bot!
    w_bad = d_trees[2]
    for h in (3, 2, 1):
        w_bad = ("pop", w_bad, d_trees[h])
    assert eval_bu_vpta(w_bad, int0, push2, int2, pop2, {}) == set()
    return 3


def test_determinizability_kneq():
    """Verify the 4-state nondeterministic BU-VPTA for K_neq on length <= 3 words (85 pairs)."""
    def step_p(bit, left, right):
        q1, s1 = left
        q2, s2 = right
        if q1 != q2 or s1 != s2:
            return []
        q, s = q1, s1
        if q == "G":
            return [("G", "#" + s), ("M" + str(bit), "1" + s)]
        return [(q, "#" + s)]

    def build(u):
        if u == "":
            return {("G", "")}
        bit = int(u[0])
        sub = build(u[1:])
        res = set()
        for l in sub:
            for r in sub:
                for nxt in step_p(bit, l, r):
                    res.add(nxt)
        return res

    words = ["", "0", "1", "00", "01", "10", "11", "000", "001", "010", "011", "100", "101", "110", "111"]
    cache = {w: build(w) for w in words}
    pairs_ok = 0
    for u in words:
        for v in words:
            if len(u) != len(v):
                continue
            acc = False
            for q1, s1 in cache[u]:
                for q2, s2 in cache[v]:
                    if s1 == s2 and ((q1 == "M0" and q2 == "M1") or (q1 == "M1" and q2 == "M0")):
                        acc = True
            if acc != (u != v):
                raise AssertionError("K_neq mismatch on " + u + "," + v)
            pairs_ok = pairs_ok + 1
    return pairs_ok


def add_min_set(table, key, new_set):
    fs = frozenset(new_set)
    cur = table.setdefault(key, set())
    for old in list(cur):
        if old.issubset(fs):
            return False
        if fs.issubset(old):
            cur.remove(old)
    cur.add(fs)
    return True


def saturate_bu_vpta(states, gamma, int0, push0, int2, push2, pop2, pop2_bot):
    """Exact BEM97-style alternating stack automaton saturation for BU-VPTA.

    Supports PUSH0 (a -> q(c(bot))) via a fresh sentinel state __BOT__ in eps
    with no outgoing delta transitions, and general asymmetric POP2 rules.
    """
    bot_state = "__BOT__"
    eps = set(int0)
    eps.add(bot_state)
    delta = {}
    for q, c in push0:
        add_min_set(delta, (q, c), (bot_state,))
    for q1, q2, q, h in push2:
        add_min_set(delta, (q, h), (q1, q2))
    changed = True
    rounds = 0
    while changed:
        changed = False
        rounds = rounds + 1
        for q1, q2, q in int2:
            if q1 in eps and q2 in eps and q not in eps:
                eps.add(q)
                changed = True
            for h in gamma:
                for s1 in list(delta.get((q1, h), set())):
                    for s2 in list(delta.get((q2, h), set())):
                        if add_min_set(delta, (q, h), s1.union(s2)):
                            changed = True
        for q1, q2, q in pop2_bot:
            if q1 in eps and q2 in eps and q not in eps:
                eps.add(q)
                changed = True
        for q1, h1, q2, h2, q in pop2:
            for s1 in list(delta.get((q1, h1), set())):
                for s2 in list(delta.get((q2, h2), set())):
                    u = sorted(s1.union(s2))
                    all_eps = True
                    for p in u:
                        if p not in eps:
                            all_eps = False
                    if all_eps and q not in eps:
                        eps.add(q)
                        changed = True
                    for g in gamma:
                        choices = [[]]
                        ok = True
                        for p in u:
                            ts = list(delta.get((p, g), set()))
                            if not ts:
                                ok = False
                                break
                            nxt = []
                            for acc in choices:
                                for tset in ts:
                                    nxt.append(acc + list(tset))
                            choices = nxt
                        if ok:
                            for comb in choices:
                                if add_min_set(delta, (q, g), comb):
                                    changed = True
    return eps, delta, rounds


def subset_nonempty_dp(states, gamma, eps, delta):
    """Exact reachable-subset intersection DP: S in N iff cap_{p in S} M(A, p) != empty."""
    all_q = list(states) + ["__BOT__"]
    subsets = [frozenset()]
    for q in all_q:
        extra = []
        for s in subsets:
            extra.append(s.union((q,)))
        subsets = subsets + extra
    nonempty = {s for s in subsets if s.issubset(eps)}
    changed = True
    while changed:
        changed = False
        for s in subsets:
            if s in nonempty or not s:
                continue
            hit = False
            for h in gamma:
                choices = [frozenset()]
                ok = True
                for p in s:
                    ts = list(delta.get((p, h), set()))
                    if not ts:
                        ok = False
                        break
                    nxt = []
                    for acc in choices:
                        for tset in ts:
                            nxt.append(acc.union(tset))
                    choices = nxt
                if ok:
                    for u in choices:
                        if u in nonempty:
                            hit = True
                            break
                if hit:
                    break
            if hit:
                nonempty.add(s)
                changed = True
    return nonempty


def accepts_stack(eps, delta, q, w):
    if not w:
        return q in eps
    h = w[0]
    rest = w[1:]
    for s in delta.get((q, h), set()):
        ok = True
        for p in s:
            if not accepts_stack(eps, delta, p, rest):
                ok = False
                break
        if ok:
            return True
    return False


def test_apda_saturation():
    # 1. Finite push/int/pop chain (with asymmetric h1 != h2 POP2 test too!)
    eps, delta, r1 = saturate_bu_vpta(
        states=["q0", "q1", "q2", "q3", "q4", "qa", "qb", "qf", "qf_asym", "q_bad"],
        gamma=["0", "1"],
        int0=["q0"],
        push0=[],
        int2=[("q2", "q2", "q3"), ("q0", "q1", "q_bad")],
        push2=[
            ("q0", "q0", "q1", "0"),
            ("q1", "q1", "q2", "1"),
            ("q0", "q0", "qa", "0"),
            ("q0", "q0", "qb", "1"),
        ],
        pop2=[
            ("q3", "1", "q3", "1", "q4"),
            ("q4", "0", "q4", "0", "qf"),
            ("qa", "0", "qb", "1", "qf_asym"),
        ],
        pop2_bot=[],
    )
    assert accepts_stack(eps, delta, "qf", "")
    assert not accepts_stack(eps, delta, "qf", "0")
    assert accepts_stack(eps, delta, "qf_asym", "")
    assert not accepts_stack(eps, delta, "q_bad", "")
    assert accepts_stack(eps, delta, "q2", "10")
    assert not accepts_stack(eps, delta, "q2", "01")

    # 2. Intersection of 1 0* and (10)+ equals {10}
    eps2, delta2, r2 = saturate_bu_vpta(
        states=["qe", "qz", "qa", "qb", "qc", "qcap", "qfin"],
        gamma=["0", "1"],
        int0=["qe"],
        push0=[],
        int2=[("qa", "qc", "qcap")],
        push2=[
            ("qe", "qe", "qz", "0"),
            ("qz", "qz", "qz", "0"),
            ("qz", "qz", "qa", "1"),
            ("qe", "qe", "qb", "0"),
            ("qb", "qb", "qc", "1"),
            ("qc", "qc", "qb", "0"),
        ],
        pop2=[("qcap", "1", "qcap", "1", "qfin")],
        pop2_bot=[],
    )
    assert accepts_stack(eps2, delta2, "qcap", "10")
    assert not accepts_stack(eps2, delta2, "qcap", "1010")
    assert not accepts_stack(eps2, delta2, "qcap", "100")
    assert accepts_stack(eps2, delta2, "qfin", "0")
    assert not accepts_stack(eps2, delta2, "qfin", "")

    # 3. Cyclic intersection (00)* cap (000)* = (0^6)*
    eps3, delta3, r3 = saturate_bu_vpta(
        states=["e0", "e1", "t0", "t1", "t2", "cap"],
        gamma=["0"],
        int0=["e0", "t0"],
        push0=[],
        int2=[("e0", "t0", "cap")],
        push2=[
            ("e0", "e0", "e1", "0"),
            ("e1", "e1", "e0", "0"),
            ("t0", "t0", "t1", "0"),
            ("t1", "t1", "t2", "0"),
            ("t2", "t2", "t0", "0"),
        ],
        pop2=[],
        pop2_bot=[],
    )
    for k in range(13):
        want = k in (0, 6, 12)
        if accepts_stack(eps3, delta3, "cap", "0" * k) != want:
            raise AssertionError("cyclic mod6 fail at k=" + str(k))

    # 4. PUSH0 exactness (a -> p0(0(bot)), b -> p1(1(bot))) + disjoint-intersection DP check
    p0_states = ["p0", "p1", "p01", "p0_pop", "p0_top"]
    eps4, delta4, r4 = saturate_bu_vpta(
        states=p0_states,
        gamma=["0", "1"],
        int0=[],
        push0=[("p0", "0"), ("p1", "1")],
        int2=[("p0", "p1", "p01")],
        push2=[("p0", "p0", "p0_top", "1")],
        pop2=[("p0", "0", "p0", "0", "p0_pop")],
        pop2_bot=[],
    )
    assert accepts_stack(eps4, delta4, "p0", "0")
    assert not accepts_stack(eps4, delta4, "p0", "00")
    assert not accepts_stack(eps4, delta4, "p0", "01")
    assert accepts_stack(eps4, delta4, "p0_pop", "")
    assert not accepts_stack(eps4, delta4, "p0_pop", "0")
    assert accepts_stack(eps4, delta4, "p0_top", "10")
    assert not accepts_stack(eps4, delta4, "p0_top", "100")
    assert not accepts_stack(eps4, delta4, "p01", "0")
    ne4 = subset_nonempty_dp(p0_states, ["0", "1"], eps4, delta4)
    assert frozenset(("p0",)) in ne4
    assert frozenset(("p0_top",)) in ne4
    assert frozenset(("p01",)) not in ne4
    assert frozenset(("p0", "p1")) not in ne4
    return r1, r2, r3, r4


WALL = "#"
BLANK = "_"


def make_delta(mode):
    """Partial deterministic 3-cell window transition table (returns None if invalid)."""
    def delta(b, a, c):
        if a == WALL:
            return WALL
        if mode == "move_halt":
            if a == "q0" and c != WALL:
                return BLANK
            if b == "q0" and a == BLANK:
                return "q1"
            if a == "q1":
                return "qh"
            if a == "qh":
                return "qh"
            if a == BLANK and b != "q0":
                return BLANK
        elif mode == "loop":
            if a == "q0":
                return "q1"
            if a == "q1":
                return "q0"
            if a == "qh":
                return "qh"
            if a == BLANK:
                return BLANK
        return None
    return delta


def build_bu_vpta_am(mode, gamma_tab):
    """Build POP-free BU-VPTA A_M accepting B(Sigma) minus valid halting tableau f(t_u, t_v)."""
    delta_fn = make_delta(mode)
    sigma_leaves = []
    for a in gamma_tab:
        for b in gamma_tab:
            for c in gamma_tab:
                for d in gamma_tab:
                    sigma_leaves.append((a, b, c, d))

    int0 = {}
    gmap = {}
    mmap = {}
    fmap = {}

    def add_p(rmap, k, v):
        rmap.setdefault(k, []).append(v)

    def add_f(k, v):
        fmap.setdefault(k, []).append(v)

    # Checker 1: shape & m-uniformity & k_lower>=1 & k_upper>=1 & no f inside t_u, t_v
    # plus non-f-root acceptance (leaves, g, m) into ACC (ACC has no outgoing rules).
    for leaf in sigma_leaves:
        int0.setdefault(leaf, []).append("WF_L0")
        int0[leaf].append("ACC")
    wf_states = ["WF_L0", "WF_L1", "WF_M0", "WF_M1", "WF_BAD"]
    for q1 in wf_states:
        for q2 in wf_states:
            if q1 in ("WF_L0", "WF_L1") and q2 in ("WF_L0", "WF_L1"):
                add_p(gmap, (q1, q2), ("WF_L1", "L"))
            elif q1 in ("WF_M0", "WF_M1") and q2 in ("WF_M0", "WF_M1"):
                add_p(gmap, (q1, q2), ("WF_M1", "L"))
            else:
                add_p(gmap, (q1, q2), ("WF_BAD", "L"))
            add_p(gmap, (q1, q2), ("ACC", "L"))
            if q1 == "WF_L1" and q2 == "WF_L1":
                add_p(mmap, (q1, q2), ("WF_M0", "L"))
            else:
                add_p(mmap, (q1, q2), ("WF_BAD", "L"))
            add_p(mmap, (q1, q2), ("ACC", "L"))
            add_f((q1, q2), "WF_BAD")
            if not (q1 == "WF_M1" and q2 == "WF_M1"):
                add_f((q1, q2), "ACC")

    # Checker 2: S_u cap G_v != empty (6-state {HM_0, HM_P1, HM_1, SG_0, SG_P1, SG_1};
    # matching sibling stacks via 1-pushing wildcards HM_P1/SG_P1).
    # For height-H tree (stack top at index 0), HM_1 reaches (HM_1, #^{H-1-k} 1 #^k)
    # iff level k in S_u, and SG_1 reaches (SG_1, #^{H-1-k} 1 #^k) iff level k in G_v.
    for leaf in sigma_leaves:
        int0[leaf].append("HM_0")
        int0[leaf].append("SG_0")
    for p, p1, hit in (("HM_0", "HM_P1", "HM_1"), ("SG_0", "SG_P1", "SG_1")):
        for rmap in (gmap, mmap):
            add_p(rmap, (p, p), (p, "#"))
            add_p(rmap, (p, p), (p1, "1"))
            add_p(rmap, (p1, p1), (p1, "#"))
            add_p(rmap, (hit, p1), (hit, "#"))
            add_p(rmap, (p1, hit), (hit, "#"))
            add_p(rmap, (hit, hit), (hit, "#"))
    add_p(mmap, ("HM_0", "HM_0"), ("HM_1", "1"))
    add_p(gmap, ("SG_0", "SG_0"), ("SG_1", "1"))
    add_f(("HM_1", "SG_1"), "ACC")

    # Checker 3: Identity, Shift +1, Shift +W (W = 2^(k_lower + 1))
    for leaf in sigma_leaves:
        int0[leaf].append("STAR")
    add_p(gmap, ("STAR", "STAR"), ("STAR", "L"))
    add_p(gmap, ("STAR", "STAR"), ("STAR", "R"))
    add_p(mmap, ("STAR", "STAR"), ("STAR", "L"))
    add_p(mmap, ("STAR", "STAR"), ("STAR", "R"))

    for leaf in sigma_leaves:
        a, b, c, d = leaf
        int0[leaf].append(("UA", a))
        int0[leaf].append(("UAC", a, c))
        int0[leaf].append(("UD", d))
        int0[leaf].append(("VA", a))
        int0[leaf].append(("VS1", a, b, 1))
        int0[leaf].append(("VSW", a, "BELOW"))

    track_u = []
    for a in gamma_tab:
        track_u.append(("UA", a))
        track_u.append(("UD", a))
        track_u.append(("VA", a))
        for c in gamma_tab:
            track_u.append(("UAC", a, c))
    for st in track_u:
        add_p(gmap, (st, "STAR"), (st, "L"))
        add_p(gmap, ("STAR", st), (st, "R"))
        add_p(mmap, (st, "STAR"), (st, "L"))
        add_p(mmap, ("STAR", st), (st, "R"))

    for a in gamma_tab:
        for b in gamma_tab:
            st1 = ("VS1", a, b, 1)
            st0 = ("VS1", a, b, 0)
            for rmap in (gmap, mmap):
                add_p(rmap, (st1, "STAR"), (st1, "R"))
                add_p(rmap, ("STAR", st1), (st0, "L"))
                add_p(rmap, (st0, "STAR"), (st0, "L"))
                add_p(rmap, ("STAR", st0), (st0, "R"))

    for a in gamma_tab:
        sb = ("VSW", a, "BELOW")
        sa = ("VSW", a, "ATM")
        s1 = ("VSW", a, "B1")
        s0 = ("VSW", a, "B0")
        add_p(gmap, (sb, "STAR"), (sb, "L"))
        add_p(gmap, ("STAR", sb), (sb, "R"))
        add_p(mmap, (sb, "STAR"), (sa, "L"))
        add_p(mmap, ("STAR", sb), (sa, "R"))
        add_p(gmap, (sa, "STAR"), (s1, "R"))
        add_p(gmap, ("STAR", sa), (s0, "L"))
        add_p(gmap, (s1, "STAR"), (s1, "R"))
        add_p(gmap, ("STAR", s1), (s0, "L"))
        add_p(gmap, (s0, "STAR"), (s0, "L"))
        add_p(gmap, ("STAR", s0), (s0, "R"))

    for a1 in gamma_tab:
        for a2 in gamma_tab:
            if a1 != a2:
                add_f((("UA", a1), ("VA", a2)), "ACC")
                add_f((("UD", a1), ("VSW", a2, "B0")), "ACC")
            for c1 in gamma_tab:
                for b2 in gamma_tab:
                    if c1 != a2 or a1 != b2:
                        add_f((("UAC", a1, c1), ("VS1", a2, b2, 0)), "ACC")

    # Checker 4: Local transition table, walls, t=0 row, missing qh in t=T-1 row
    for leaf in sigma_leaves:
        a, b, c, d = leaf
        expected = delta_fn(b, a, c)
        if expected is None or d != expected:
            int0[leaf].append("LOC_BAD")
        int0[leaf].append("LOC_OK")
        if a != WALL:
            int0[leaf].append(("ROLE_LEAF", "BW_END"))
            int0[leaf].append(("ROLE_LEAF", "T0_END"))
        else:
            int0[leaf].append(("ROLE_LEAF", "BW_INT"))
        if a != "q0":
            int0[leaf].append(("ROLE_LEAF", "T0_X1"))
        if a != BLANK:
            int0[leaf].append(("ROLE_LEAF", "T0_X2P"))
        int0[leaf].append("OKL")
        int0[leaf].append("HAS_H" if a == "qh" else "NO_H")

    for q1 in ("LOC_BAD", "LOC_OK"):
        for q2 in ("LOC_BAD", "LOC_OK"):
            res = "LOC_BAD" if (q1 == "LOC_BAD" or q2 == "LOC_BAD") else "LOC_OK"
            add_p(gmap, (q1, q2), (res, "L"))
            add_p(mmap, (q1, q2), (res, "L"))
    add_f(("LOC_BAD", "WF_M1"), "ACC")

    add_p(gmap, ("OKL", "OKL"), ("OKL", "L"))
    add_p(mmap, ("OKL", "OKL"), ("OKL", "L"))

    def next_pos(prev, side):
        # 5-role machine {L, R1, RM, X1, M2} exact for all W = 2^(k_lower + 1) >= 4
        if prev == "L":
            return "L" if side == "L" else "M2"
        if prev == "R1":
            return "X1" if side == "L" else "RM"
        if prev == "RM":
            return "M2" if side == "L" else "RM"
        if prev == "X1":
            return "X1" if side == "L" else "M2"
        return "M2"

    for kind in ("BW_END", "BW_INT", "T0_END", "T0_X1", "T0_X2P"):
        rl = ("ROLE_LEAF", kind)
        add_p(gmap, (rl, "OKL"), ((kind, "L"), "L"))
        add_p(gmap, ("OKL", rl), ((kind, "R1"), "L"))
        for p in ("L", "R1", "RM", "X1", "M2"):
            st = (kind, p)
            nl = next_pos(p, "L")
            nr = next_pos(p, "R")
            add_p(gmap, (st, "OKL"), ((kind, nl), "L"))
            add_p(gmap, ("OKL", st), ((kind, nr), "L"))
            if kind == "BW_END":
                if nl in ("L", "RM"):
                    add_p(mmap, (st, "OKL"), ("ROW_BAD_BW", "L"))
                if nr in ("L", "RM"):
                    add_p(mmap, ("OKL", st), ("ROW_BAD_BW", "L"))
            elif kind == "BW_INT":
                if nl in ("X1", "M2"):
                    add_p(mmap, (st, "OKL"), ("ROW_BAD_BW", "L"))
                if nr in ("X1", "M2"):
                    add_p(mmap, ("OKL", st), ("ROW_BAD_BW", "L"))
            elif kind == "T0_END":
                if nl in ("L", "RM"):
                    add_p(mmap, (st, "OKL"), ("ROW_BAD_T0", "L"))
                if nr in ("L", "RM"):
                    add_p(mmap, ("OKL", st), ("ROW_BAD_T0", "L"))
            elif kind == "T0_X1":
                if nl == "X1":
                    add_p(mmap, (st, "OKL"), ("ROW_BAD_T0", "L"))
                if nr == "X1":
                    add_p(mmap, ("OKL", st), ("ROW_BAD_T0", "L"))
            elif kind == "T0_X2P":
                if nl == "M2":
                    add_p(mmap, (st, "OKL"), ("ROW_BAD_T0", "L"))
                if nr == "M2":
                    add_p(mmap, ("OKL", st), ("ROW_BAD_T0", "L"))

    add_p(gmap, ("ROW_BAD_BW", "OKL"), ("ROW_BAD_BW", "L"))
    add_p(gmap, ("OKL", "ROW_BAD_BW"), ("ROW_BAD_BW", "L"))
    add_p(gmap, ("ROW_BAD_T0", "OKL"), ("ROW_BAD_T0", "L"))
    add_f(("ROW_BAD_BW", "WF_M1"), "ACC")
    add_f(("ROW_BAD_T0", "WF_M1"), "ACC")

    for q1 in ("HAS_H", "NO_H"):
        for q2 in ("HAS_H", "NO_H"):
            res = "HAS_H" if (q1 == "HAS_H" or q2 == "HAS_H") else "NO_H"
            add_p(gmap, (q1, q2), (res, "L"))
            add_p(mmap, (q1, q2), (res, "L"))
    add_p(gmap, ("OKL", "NO_H"), ("LAST_NO_H", "L"))
    add_p(gmap, ("OKL", "LAST_NO_H"), ("LAST_NO_H", "L"))
    add_f(("LAST_NO_H", "WF_M1"), "ACC")

    return int0, gmap, mmap, fmap


def make_tableau_tree(rows):
    def build_g(items, is_leaf):
        if len(items) == 1:
            return (items[0],) if is_leaf else items[0]
        mid = 0
        while mid + mid < len(items):
            mid = mid + 1
        return ("g", build_g(items[:mid], is_leaf), build_g(items[mid:], is_leaf))

    def build_m_row(row):
        mid = 0
        while mid + mid < len(row):
            mid = mid + 1
        return ("m", build_g(row[:mid], True), build_g(row[mid:], True))

    return build_g([build_m_row(r) for r in rows], False)


def make_rows_from_grid(grid, mode):
    t_len = len(grid)
    w_len = len(grid[0])
    delta_fn = make_delta(mode)
    rows = []
    for t in range(t_len):
        r = []
        for x in range(w_len):
            a = grid[t][x]
            b = grid[t][x - 1] if x > 0 else WALL
            c = grid[t][x + 1] if x + 1 < w_len else WALL
            d = grid[t + 1][x] if t + 1 < t_len else (WALL if a == WALL else delta_fn(b, a, c))
            r.append((a, b, c, d))
        rows.append(r)
    return rows


def test_universality_reduction():
    gamma = [WALL, "q0", "q1", "qh", BLANK]
    int0, gmap, mmap, fmap = build_bu_vpta_am("move_halt", gamma)
    push2 = {"g": gmap, "m": mmap}
    int2 = {"f": fmap}

    grid = [
        [WALL, "q0", BLANK, WALL],
        [WALL, BLANK, "q1", WALL],
        [WALL, BLANK, "qh", WALL],
        [WALL, BLANK, "qh", WALL],
    ]
    rows = make_rows_from_grid(grid, "move_halt")
    tu = make_tableau_tree(rows)
    res_good = eval_bu_vpta(("f", tu, tu), int0, push2, int2)
    assert not any(q == "ACC" for q, _ in res_good)

    # All 62 constrained coordinates (only (0,0,b) and (3,3,c) are unconstrained outer padding)
    mut_ok = 0
    for t in range(4):
        for x in range(4):
            orig = rows[t][x]
            for coord in range(4):
                if (t, x, coord) in ((0, 0, 1), (3, 3, 2)):
                    continue
                alt = "q1" if orig[coord] != "q1" else BLANK
                new_leaf = list(orig)
                new_leaf[coord] = alt
                mut_rows = [list(r) for r in rows]
                mut_rows[t][x] = tuple(new_leaf)
                tm = make_tableau_tree(mut_rows)
                res_m = eval_bu_vpta(("f", tm, tm), int0, push2, int2)
                assert any(q == "ACC" for q, _ in res_m)
                if coord == 0:
                    res_id = eval_bu_vpta(("f", tm, tu), int0, push2, int2)
                    assert any(q == "ACC" for q, _ in res_id)
                mut_ok = mut_ok + 1

    # Bad start row t=0
    bad_t0 = [
        [WALL, "q1", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
    ]
    bt0 = make_tableau_tree(make_rows_from_grid(bad_t0, "move_halt"))
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", bt0, bt0), int0, push2, int2))

    # Missing halt in final row (T=2)
    ts = make_tableau_tree(make_rows_from_grid(grid[:2], "move_halt"))
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", ts, ts), int0, push2, int2))

    # Mismatched m-heights (height 3 and height 4)
    l0 = (WALL, WALL, WALL, WALL)
    g1 = ("g", (l0,), (l0,))
    g2 = ("g", g1, g1)
    m1_h2 = ("m", g1, g1)
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", ("g", m1_h2, m1_h2), ("m", g2, g2)), int0, push2, int2))
    tu_h4 = ("g", ("g", m1_h2, m1_h2), ("g", m1_h2, m1_h2))
    tv_h4 = ("g", ("m", g2, g2), ("m", g2, g2))
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", tu_h4, tv_h4), int0, push2, int2))

    # Malformed: nested f, no m, double m
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", ("f", tu, tu), ("f", tu, tu)), int0, push2, int2))
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", ("g", g2, g2), ("g", g2, g2)), int0, push2, int2))
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", ("m", m1_h2, m1_h2), ("m", m1_h2, m1_h2)), int0, push2, int2))

    # Looping TM tableau is accepted
    int0_l, gmap_l, mmap_l, fmap_l = build_bu_vpta_am("loop", gamma)
    lgrid = [
        [WALL, "q0", BLANK, WALL],
        [WALL, "q1", BLANK, WALL],
        [WALL, "q0", BLANK, WALL],
        [WALL, "q1", BLANK, WALL],
    ]
    tl = make_tableau_tree(make_rows_from_grid(lgrid, "loop"))
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", tl, tl), int0_l, {"g": gmap_l, "m": mmap_l}, {"f": fmap_l}))

    # Regression test 0 (B1): ACC has no outgoing rules, and ALL non-f-rooted balanced trees are accepted!
    for rmap in (gmap, mmap, fmap, gmap_l, mmap_l, fmap_l):
        for q1, q2 in rmap:
            assert q1 != "ACC" and q2 != "ACC"
    non_f_trees = [
        (l0,),
        ("g", (l0,), (l0,)),
        ("m", (l0,), (l0,)),
        ("g", ("f", (l0,), (l0,)), ("f", (l0,), (l0,))),
        ("m", ("f", (l0,), (l0,)), ("f", (l0,), (l0,))),
        ("g", tu, tu),
        ("m", tu, tu),
        ("g", ("f", tu, tu), ("f", tu, tu)),
    ]
    non_f_ok = 0
    for nft in non_f_trees:
        assert any(q == "ACC" for q, _ in eval_bu_vpta(nft, int0, push2, int2))
        assert any(q == "ACC" for q, _ in eval_bu_vpta(nft, int0_l, {"g": gmap_l, "m": mmap_l}, {"f": fmap_l}))
        non_f_ok = non_f_ok + 1
    # Also verify make_delta("move_halt") rejects stepping onto the right wall
    assert make_delta("move_halt")(BLANK, "q0", WALL) is None

    # Regression test 1 (Checker 4b): exact 5-role classification for W = 4, 8, 16
    def role_of(x, width):
        bits = []
        v = x
        half = width
        while half > 1:
            q_half = 0
            while q_half + q_half < half:
                q_half = q_half + 1
            half = q_half
            # extract LSB without %
            w = v
            while w >= 2:
                w = w - 2
            bits.append("L" if w == 0 else "R")
            q_v = 0
            while q_v + q_v + w < v:
                q_v = q_v + 1
            v = q_v
        st = "L" if bits[0] == "L" else "R1"
        for b in bits[1:]:
            if st == "L":
                st = "L" if b == "L" else "M2"
            elif st == "R1":
                st = "X1" if b == "L" else "RM"
            elif st == "RM":
                st = "M2" if b == "L" else "RM"
            elif st == "X1":
                st = "X1" if b == "L" else "M2"
            else:
                st = "M2"
        return st

    for width in (4, 8, 16):
        got = [role_of(x, width) for x in range(width)]
        want = ["L", "X1"] + ["M2"] * (width - 3) + ["RM"]
        assert got == want, "role mismatch for W=" + str(width) + ": " + str(got)

    # Regression test 2 (Checker 4b): valid W=8, T=2 halting tableau MUST be rejected
    w8_grid = [
        [WALL, "q0", BLANK, BLANK, BLANK, BLANK, BLANK, WALL],
        [WALL, BLANK, "q1", BLANK, BLANK, BLANK, BLANK, WALL],
        [WALL, BLANK, "qh", BLANK, BLANK, BLANK, BLANK, WALL],
        [WALL, BLANK, "qh", BLANK, BLANK, BLANK, BLANK, WALL],
    ]
    tu_w8 = make_tableau_tree(make_rows_from_grid(w8_grid, "move_halt"))
    assert not any(q == "ACC" for q, _ in eval_bu_vpta(("f", tu_w8, tu_w8), int0, push2, int2))

    # Regression test 3 (Checker 2): 32-leaf non-uniform m-height attacks MUST be accepted!
    # Loop TM with fake qh injected in rows 2..7; tv = g(H_L[k=2, W=8], H_R[k=1, W=4])
    u8_grid = [
        [WALL, "q0", BLANK, WALL],
        [WALL, "q1", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
        [WALL, "qh", BLANK, WALL],
    ]
    u8_rows = make_rows_from_grid(u8_grid, "loop")
    tu_32 = make_tableau_tree(u8_rows)
    # Build tv_32: left half (16 leaves) has m at height 2 (W=8, 2 rows), right half has m at height 1 (W=4, 4 rows)
    def build_g_leaf(items):
        if len(items) == 1:
            return (items[0],)
        mid = 0
        while mid + mid < len(items):
            mid = mid + 1
        return ("g", build_g_leaf(items[:mid]), build_g_leaf(items[mid:]))

    def build_m_flat(items):
        mid = 0
        while mid + mid < len(items):
            mid = mid + 1
        return ("m", build_g_leaf(items[:mid]), build_g_leaf(items[mid:]))

    flat_u8 = []
    for r in u8_rows:
        for leaf in r:
            flat_u8.append(leaf)
    hl_k2 = ("g", build_m_flat(flat_u8[0:8]), build_m_flat(flat_u8[8:16]))
    hr_k1 = ("g", ("g", build_m_flat(flat_u8[16:20]), build_m_flat(flat_u8[20:24])), ("g", build_m_flat(flat_u8[24:28]), build_m_flat(flat_u8[28:32])))
    tv_32 = ("g", hl_k2, hr_k1)
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", tu_32, tv_32), int0_l, {"g": gmap_l, "m": mmap_l}, {"f": fmap_l}))
    # Symmetric non-uniform t_u
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", tv_32, tu_32), int0_l, {"g": gmap_l, "m": mmap_l}, {"f": fmap_l}))
    # Matching non-uniform sets S_u = S_v = {1, 2}
    assert any(q == "ACC" for q, _ in eval_bu_vpta(("f", tv_32, tv_32), int0_l, {"g": gmap_l, "m": mmap_l}, {"f": fmap_l}))

    # Regression test 4 (ISOLATED Checker 1+2 — restricts strictly to WF_*, HM_*, SG_*, ACC
    # so Checkers 3 and 4 cannot mask a Checker 2 sibling-stack defect!)
    c12_states = {
        "WF_L0",
        "WF_L1",
        "WF_M0",
        "WF_M1",
        "WF_BAD",
        "HM_0",
        "HM_P1",
        "HM_1",
        "SG_0",
        "SG_P1",
        "SG_1",
        "ACC",
    }
    i0_12 = {k: [q for q in qs if q in c12_states] for k, qs in int0.items()}

    def filt_p(rmap):
        out = {}
        for (q1, q2), vals in rmap.items():
            if q1 in c12_states and q2 in c12_states:
                kept = [(q, h) for q, h in vals if q in c12_states]
                if kept:
                    out[(q1, q2)] = kept
        return out

    def filt_f(rmap):
        out = {}
        for (q1, q2), vals in rmap.items():
            if q1 in c12_states and q2 in c12_states:
                kept = [q for q in vals if q in c12_states]
                if kept:
                    out[(q1, q2)] = kept
        return out

    p2_12 = {"g": filt_p(gmap), "m": filt_p(mmap)}
    i2_12 = {"f": filt_f(fmap)}

    def mk_unif(h, k, sym_leaf):
        if h == 0:
            return (sym_leaf,)
        sub = mk_unif(h - 1, k, sym_leaf)
        node = "m" if h - 1 == k else "g"
        return (node, sub, sub)

    def mk_allg(h, sym_leaf):
        if h == 0:
            return (sym_leaf,)
        sub = mk_allg(h - 1, sym_leaf)
        return ("g", sub, sub)

    lf = (WALL, WALL, WALL, WALL)
    u1_4 = mk_unif(4, 1, lf)
    u2_4 = mk_unif(4, 2, lf)
    allg_4 = mk_allg(4, lf)
    m0_4 = mk_unif(4, 0, lf)
    mroot_4 = mk_unif(4, 3, lf)
    twom_4 = ("m", mk_unif(3, 1, lf), mk_unif(3, 1, lf))
    nu12_4 = ("g", mk_unif(3, 1, lf), mk_unif(3, 2, lf))

    u1_5 = mk_unif(5, 1, lf)
    u2_5 = mk_unif(5, 2, lf)
    u3_5 = mk_unif(5, 3, lf)
    nu12_5 = ("g", mk_unif(4, 1, lf), mk_unif(4, 2, lf))
    nu12_5_alt = ("g", mk_unif(4, 2, lf), mk_unif(4, 1, lf))
    nestf_4 = ("f", mk_unif(4, 1, lf), mk_unif(4, 1, lf))

    c12_cases = [
        # Uniform valid (must be REJECTED -> False)
        (u1_4, u1_4, False),
        (u2_4, u2_4, False),
        (u1_5, u1_5, False),
        (u2_5, u2_5, False),
        (u3_5, u3_5, False),
        # Non-uniform t_v (must be ACCEPTED -> True)
        (u1_4, nu12_4, True),
        (u2_4, nu12_4, True),
        (u1_5, nu12_5, True),
        (u2_5, nu12_5, True),
        (u1_5, nu12_5_alt, True),
        # Non-uniform t_u (must be ACCEPTED -> True)
        (nu12_4, u1_4, True),
        (nu12_5, u1_5, True),
        (nu12_5, u2_5, True),
        # Matching non-uniform S_u = S_v = {1, 2} (must be ACCEPTED -> True)
        (nu12_4, nu12_4, True),
        (nu12_5, nu12_5, True),
        # 0-m, 2-m on a path, k_lower=0, k_upper=0, nested f
        (allg_4, u1_4, True),
        (u1_4, allg_4, True),
        (allg_4, allg_4, True),
        (twom_4, u1_4, True),
        (u1_4, twom_4, True),
        (m0_4, m0_4, True),
        (mroot_4, mroot_4, True),
        (nestf_4, u1_4, True),
        # k_u != k_v
        (u1_4, u2_4, True),
        (u2_4, u1_4, True),
        (u1_5, u2_5, True),
        (u2_5, u3_5, True),
    ]
    c12_ok = 0
    for tu_c, tv_c, want in c12_cases:
        got = any(q == "ACC" for q, _ in eval_bu_vpta(("f", tu_c, tv_c), i0_12, p2_12, i2_12))
        assert got == want, "isolated C1+C2 mismatch: got=" + str(got) + " want=" + str(want) + " case=" + str(c12_ok)
        c12_ok = c12_ok + 1
    # Non-f-rooted balanced trees accepted in isolated Checker 1+2 too
    for nft in ((lf,), ("g", (lf,), (lf,)), ("m", (lf,), (lf,)), ("g", ("f", (lf,), (lf,)), ("f", (lf,), (lf,)))):
        assert any(q == "ACC" for q, _ in eval_bu_vpta(nft, i0_12, p2_12, i2_12))
        c12_ok = c12_ok + 1
    return mut_ok, c12_ok, non_f_ok


if __name__ == "__main__":
    nodes = ast_self_audit(sys.argv[0])
    lneq = test_complement_lneq()
    comb_h = test_empty_stack_comb()
    kneq = test_determinizability_kneq()
    r1, r2, r3, r4 = test_apda_saturation()
    muts, c12_ok, non_f_ok = test_universality_reduction()
    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " | LNEQ_PAIRS="
        + str(lneq)
        + " COMB_H="
        + str(comb_h)
        + " KNEQ_PAIRS="
        + str(kneq)
        + " | SAT_ROUNDS="
        + str(r1)
        + ","
        + str(r2)
        + ","
        + str(r3)
        + ","
        + str(r4)
        + " | AM_GOOD=REJECTED AM_W8_OK=1 AM_MUTS_CAUGHT="
        + str(muts)
        + " EXTRA_BAD_OK=11 NON_F_ROOT_OK="
        + str(non_f_ok)
        + " C12_ISO_OK="
        + str(c12_ok)
        + " | ALL_CHECKS_PASSED"
    )
