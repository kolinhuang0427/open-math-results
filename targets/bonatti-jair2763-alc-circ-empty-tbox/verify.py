"""Pure-integer self-contained verification for the empty-TBox ALC circumscription
NP^NExp-hardness reduction (Bonatti, Lutz, & Wolter, JAIR 35, 2009, p. 744).

Strict zero-float policy: only +, -, * arithmetic; no /, //, %, **, shifts,
bitwise ops, divmod, pow, round, eval, exec, compile, or dynamic imports.
Verified at runtime by ast_self_audit().
"""

import ast
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
    )
    banned_unary = (ast.Invert,)
    banned_calls = {"divmod", "pow", "round", "eval", "exec", "compile", "__import__", "float", "complex"}
    banned_imports = {"math", "fractions", "decimal", "numpy", "scipy", "sympy"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError("Banned BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unary):
            raise AssertionError("Banned UnaryOp: " + type(node.op).__name__)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            raise AssertionError("Banned call: " + node.func.id)
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            if isinstance(node, ast.ImportFrom) and node.module:
                names.append(node.module)
            for nm in names:
                if nm.split(".")[0] in banned_imports:
                    raise AssertionError("Banned import: " + nm)
    return nodes


# ---------- Pure-integer binary encoding (LSB first, no // or %) ----------

def to_bits_lsb(val, width):
    """Convert non-negative int val < 2^width to LSB-first tuple of 0/1 ints."""
    powers = [1]
    for _ in range(width - 1):
        powers.append(powers[-1] + powers[-1])
    rem = val
    bits = [0] * width
    for i in range(width - 1, -1, -1):
        if rem >= powers[i]:
            bits[i] = 1
            rem = rem - powers[i]
    assert rem == 0, "Value out of range for width"
    return tuple(bits)


def from_bits_lsb(bits):
    total = 0
    pw = 1
    for b in bits:
        if b:
            total = total + pw
        pw = pw + pw
    return total


def pow2(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


# ---------- ALC syntax AST and exact semantics ----------

def Top():
    return ("top",)

def Bot():
    return ("bot",)

def Atom(name):
    return ("atom", name)

def Neg(c):
    return ("neg", c)

def And(*cs):
    if not cs:
        return Top()
    if len(cs) == 1:
        return cs[0]
    return ("and", tuple(cs))

def Or(*cs):
    if not cs:
        return Bot()
    if len(cs) == 1:
        return cs[0]
    return ("or", tuple(cs))

def Imp(a, b):
    return Or(Neg(a), b)

def Ex(role, c):
    return ("ex", role, c)

def All(role, c):
    return ("all", role, c)

def ExPow(role, k, c):
    res = c
    for _ in range(k):
        res = Ex(role, res)
    return res

def AllPow(role, k, c):
    res = c
    for _ in range(k):
        res = All(role, res)
    return res


def eval_concept(c, domain, concepts, roles):
    """Return frozenset of domain elements satisfying ALC concept c."""
    tag = c[0]
    if tag == "top":
        return frozenset(domain)
    if tag == "bot":
        return frozenset()
    if tag == "atom":
        ext = concepts.get(c[1], frozenset())
        return frozenset(ext).intersection(domain)
    if tag == "neg":
        sub = eval_concept(c[1], domain, concepts, roles)
        return frozenset(domain).difference(sub)
    if tag == "and":
        res = frozenset(domain)
        for sub_c in c[1]:
            if not res:
                return res
            res = res.intersection(eval_concept(sub_c, domain, concepts, roles))
        return res
    if tag == "or":
        res = set()
        dom_set = frozenset(domain)
        for sub_c in c[1]:
            if res == dom_set:
                return dom_set
            res.update(eval_concept(sub_c, domain, concepts, roles))
        return frozenset(res)
    if tag == "ex":
        role, sub_c = c[1], c[2]
        sub = eval_concept(sub_c, domain, concepts, roles)
        rel = roles.get(role, frozenset())
        return frozenset(x for (x, y) in rel if x in domain and y in sub)
    if tag == "all":
        role, sub_c = c[1], c[2]
        sub = eval_concept(sub_c, domain, concepts, roles)
        rel = roles.get(role, frozenset())
        bad = frozenset(x for (x, y) in rel if x in domain and y not in sub)
        return frozenset(domain).difference(bad)
    raise ValueError("Unknown concept tag: " + str(tag))


def ast_size(c):
    tag = c[0]
    if tag in ("top", "bot"):
        return 1
    if tag == "atom":
        return 1
    if tag == "neg":
        return 1 + ast_size(c[1])
    if tag in ("and", "or"):
        total = 0
        for sub_c in c[1]:
            total = total + ast_size(sub_c)
        return total + len(c[1]) - 1
    if tag in ("ex", "all"):
        return 1 + ast_size(c[2])
    raise ValueError("Unknown tag")


# ---------- Counter abbreviations (exact mirror of PROOF.md Sec 3) ----------

def c_eq_const(prefix, width, val):
    bits = to_bits_lsb(val, width)
    items = []
    for i in range(width):
        nm = prefix + str(i)
        items.append(Atom(nm) if bits[i] == 1 else Neg(Atom(nm)))
    return And(*items)

def c_gt0(prefix, width):
    return Or(*[Atom(prefix + str(i)) for i in range(width)])

def c_lt_max(prefix, width):
    return Or(*[Neg(Atom(prefix + str(i))) for i in range(width)])

def c_ge_pow2(prefix, width, p):
    assert width >= p + 1
    return Or(*[Atom(prefix + str(i)) for i in range(p, width)])

def c_eq_role(prefix, width, role):
    items = []
    for i in range(width):
        u = Atom(prefix + str(i))
        items.append(And(Imp(u, All(role, u)), Imp(Neg(u), All(role, Neg(u)))))
    return And(*items)

def c_inc_role(prefix, width, role):
    items = []
    for i in range(width):
        u = Atom(prefix + str(i))
        all_prev_1 = And(*[Atom(prefix + str(j)) for j in range(i)])
        some_prev_0 = Or(*[Neg(Atom(prefix + str(j))) for j in range(i)])
        flip = And(Imp(u, All(role, Neg(u))), Imp(Neg(u), All(role, u)))
        keep = And(Imp(u, All(role, u)), Imp(Neg(u), All(role, Neg(u))))
        items.append(And(Imp(all_prev_1, flip), Imp(some_prev_0, keep)))
    return And(*items)

def c_dec_role(prefix, width, role):
    items = []
    for i in range(width):
        u = Atom(prefix + str(i))
        all_prev_0 = And(*[Neg(Atom(prefix + str(j))) for j in range(i)])
        some_prev_1 = Or(*[Atom(prefix + str(j)) for j in range(i)])
        flip = And(Imp(u, All(role, Neg(u))), Imp(Neg(u), All(role, u)))
        keep = And(Imp(u, All(role, u)), Imp(Neg(u), All(role, Neg(u))))
        items.append(And(Imp(all_prev_0, flip), Imp(some_prev_1, keep)))
    return And(*items)


# ---------- Check 1: Carry/borrow counter formulas ----------

def check_counters():
    for q in (1, 2, 3, 4):
        nvals = pow2(q)
        dom = tuple(range(nvals))
        concepts = {}
        for i in range(q):
            concepts["U" + str(i)] = frozenset(v for v in dom if to_bits_lsb(v, q)[i] == 1)
        inc_edges = frozenset((v, v + 1) for v in range(nvals - 1))
        dec_edges = frozenset((v, v - 1) for v in range(1, nvals))
        eq_edges = frozenset((v, v) for v in dom)
        roles = {"inc": inc_edges, "dec": dec_edges, "eq": eq_edges}

        f_inc = c_inc_role("U", q, "inc")
        f_dec = c_dec_role("U", q, "dec")
        f_eq = c_eq_role("U", q, "eq")
        assert eval_concept(f_inc, dom, concepts, roles) == frozenset(dom)
        assert eval_concept(f_dec, dom, concepts, roles) == frozenset(dom)
        assert eval_concept(f_eq, dom, concepts, roles) == frozenset(dom)

        # Every wrong single edge must fail inc/dec/eq
        for v in range(nvals - 1):
            for bad in dom:
                if bad != v + 1:
                    r_bad = {"inc": frozenset([(v, bad)])}
                    assert v not in eval_concept(f_inc, dom, concepts, r_bad)
        for v in range(1, nvals):
            for bad in dom:
                if bad != v - 1:
                    r_bad = {"dec": frozenset([(v, bad)])}
                    assert v not in eval_concept(f_dec, dom, concepts, r_bad)
        for v in dom:
            for bad in dom:
                if bad != v:
                    r_bad = {"eq": frozenset([(v, bad)])}
                    assert v not in eval_concept(f_eq, dom, concepts, r_bad)
        # Check >= 2^p for all 0 <= p < q
        for p in range(q):
            got = eval_concept(c_ge_pow2("U", q, p), dom, concepts, {})
            exp = frozenset(v for v in dom if v >= pow2(p))
            assert got == exp
    return "COUNTERS_OK q=[1,2,3,4]"


# ---------- Full reduction builder (PROOF.md Sec 3) ----------

ALPHABET = ("|", "0", "1", "#", "_")  # | = left endmarker, _ = blank
DIRS = ("L", "R", "S")


def build_psi_k(k, q, p, w_word, states, trans, q0):
    """Build Psi_k (exact mirror of PROOF.md Sec 3, block 4)."""
    n = len(w_word)
    pref_s = "S" + str(k) + "_"
    pref_q = "Q" + str(k) + "_"
    pref_a = "A" + str(k) + "_"
    nh = Atom("NH" + str(k))
    has_head = Or(*[Atom(pref_q + s) for s in states])
    all_a_names = [(s, a, d) for s in states for a in ALPHABET for d in DIRS]
    conjs = []

    # Initial tape (T = 0)
    t0 = c_eq_const("T", q, 0)
    conjs.append(Imp(t0, And(*[Neg(Atom(pref_a + s + "_" + a + "_" + d)) for (s, a, d) in all_a_names])))
    u_word = ("|",) + tuple(w_word) + ("#",)
    for c in range(len(u_word)):
        conjs.append(Imp(And(t0, c_eq_const("S", q, c)), Atom(pref_s + u_word[c])))
    for j in range(p):
        cell = c_eq_const("S", q, n + 2 + j)
        tj = Atom("T" + str(j))
        conjs.append(Imp(And(t0, cell), And(
            Imp(All("toTop", tj), Atom(pref_s + "1")),
            Imp(All("toTop", Neg(tj)), Atom(pref_s + "0")),
        )))
    not_input = And(*[Neg(c_eq_const("S", q, c)) for c in range(n + p + 2)])
    conjs.append(Imp(And(t0, not_input), Atom(pref_s + "_")))
    conjs.append(Imp(And(t0, c_eq_const("S", q, 1)), Atom(pref_q + q0)))
    conjs.append(Imp(And(t0, c_eq_const("S", q, 0)), Neg(has_head)))

    # Uniqueness
    conjs.append(Or(*[Atom(pref_s + a) for a in ALPHABET]))
    for i in range(len(ALPHABET)):
        for j in range(i + 1, len(ALPHABET)):
            conjs.append(Neg(And(Atom(pref_s + ALPHABET[i]), Atom(pref_s + ALPHABET[j]))))
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            conjs.append(Neg(And(Atom(pref_q + states[i]), Atom(pref_q + states[j]))))
    for i in range(len(all_a_names)):
        s1, a1, d1 = all_a_names[i]
        nm1 = pref_a + s1 + "_" + a1 + "_" + d1
        for j in range(i + 1, len(all_a_names)):
            s2, a2, d2 = all_a_names[j]
            nm2 = pref_a + s2 + "_" + a2 + "_" + d2
            conjs.append(Neg(And(Atom(nm1), Atom(nm2))))

    # At most one head per row
    s_lt_max = c_lt_max("S", q)
    conjs.append(Imp(has_head, Imp(s_lt_max, All("north", nh))))
    conjs.append(Imp(nh, And(Neg(has_head), Imp(s_lt_max, All("north", nh)))))

    # Transitions (T < 2^q - 1)
    t_lt_max = c_lt_max("T", q)
    for s in states:
        for a in ALPHABET:
            rhs = [All("east", Atom(pref_a + sp + "_" + ap + "_" + d))
                   for (ss, aa, sp, ap, d) in trans if ss == s and aa == a]
            conjs.append(Imp(And(t_lt_max, Atom(pref_s + a), Atom(pref_q + s)), Or(*rhs)))
    conjs.append(Imp(And(t_lt_max, Neg(has_head)), And(
        And(*[Imp(Atom(pref_s + a), All("east", Atom(pref_s + a))) for a in ALPHABET]),
        And(*[All("east", Neg(Atom(pref_a + s + "_" + a + "_" + d))) for (s, a, d) in all_a_names]),
    )))
    s_eq0 = c_eq_const("S", q, 0)
    s_eq_max = c_eq_const("S", q, pow2(q) - 1)
    for (sp, ap, d) in all_a_names:
        am = Atom(pref_a + sp + "_" + ap + "_" + d)
        if d == "S":
            conjs.append(Imp(am, And(Atom(pref_s + ap), Atom(pref_q + sp))))
        elif d == "R":
            conjs.append(Imp(am, And(Atom(pref_s + ap), Imp(s_lt_max, All("north", Atom(pref_q + sp))))))
            conjs.append(Imp(s_eq_max, Neg(am)))
        elif d == "L":
            conjs.append(Imp(am, Atom(pref_s + ap)))
            conjs.append(Imp(s_eq0, Neg(am)))
            conjs.append(Imp(And(s_lt_max, Ex("north", am)), Atom(pref_q + sp)))

    return And(*conjs)


def build_dw(q, p, w_word, m1, m2):
    """Build D_w and C_w = Rej and not P."""
    b_names = ["T" + str(i) for i in range(q)] + ["S" + str(i) for i in range(q)]
    depth = q + q

    # Phi_tree
    tree_conjs = [Atom("Lev0")]
    for d in range(depth):
        other_levs = [Neg(Atom("Lev" + str(dp))) for dp in range(depth) if dp != d]
        bd = Atom(b_names[d])
        body = And(Atom("Lev" + str(d)), Neg(Atom("Leaf")), And(*other_levs), Ex("r", bd), Ex("r", Neg(bd)))
        tree_conjs.append(AllPow("r", d, body))
    for d in range(depth):
        bd = Atom(b_names[d])
        keep = And(Imp(bd, All("r", bd)), Imp(Neg(bd), All("r", Neg(bd))))
        for j in range(d + 1, depth):
            tree_conjs.append(AllPow("r", j, keep))
    tree_conjs.append(AllPow("r", depth, And(Atom("Leaf"), *[Neg(Atom("Lev" + str(d))) for d in range(depth)])))
    phi_tree = And(*tree_conjs)

    # Phi_Y
    s0 = c_eq_const("S", q, 0)
    s_gt0 = c_gt0("S", q)
    t0 = c_eq_const("T", q, 0)
    t_gt0 = c_gt0("T", q)
    t_lt_max = c_lt_max("T", q)
    t_ge_2p = c_ge_pow2("T", q, p)
    top_y = And(s0, Atom("Y"), t_lt_max, All("next_T", Atom("Ybar")))
    psi_y = And(
        Imp(s0, And(Or(Atom("Y"), Atom("Ybar")), Neg(And(Atom("Y"), Atom("Ybar"))))),
        Imp(s_gt0, And(Neg(Atom("Y")), Neg(Atom("Ybar")))),
        Imp(And(s0, t0), Atom("Y")),
        Imp(And(s0, t_ge_2p), Atom("Ybar")),
        Imp(And(s0, t_gt0), And(
            Ex("pred_T", Atom("Leaf")),
            All("pred_T", And(Atom("Leaf"), s0)),
            c_dec_role("T", q, "pred_T"),
            Imp(Atom("Y"), All("pred_T", Atom("Y"))),
        )),
        Imp(And(s0, t_lt_max), And(
            Ex("next_T", Atom("Leaf")),
            All("next_T", And(Atom("Leaf"), s0)),
            c_inc_role("T", q, "next_T"),
        )),
        Ex("toTop", And(Atom("Leaf"), top_y)),
        All("toTop", And(Atom("Leaf"), top_y)),
    )
    phi_y = AllPow("r", depth, psi_y)

    # Phi_grid
    s_lt_max = c_lt_max("S", q)
    phi_grid = AllPow("r", depth, And(
        Imp(t_lt_max, And(
            Ex("east", Atom("Leaf")),
            All("east", Atom("Leaf")),
            c_inc_role("T", q, "east"),
            c_eq_role("S", q, "east"),
        )),
        Imp(s_lt_max, And(
            Ex("north", Atom("Leaf")),
            All("north", Atom("Leaf")),
            c_eq_role("T", q, "north"),
            c_inc_role("S", q, "north"),
        )),
    ))

    psi_1 = build_psi_k(1, q, p, w_word, m1["states"], m1["trans"], m1["q0"])
    psi_2 = build_psi_k(2, q, p, w_word, m2["states"], m2["trans"], m2["q0"])
    phi_1 = And(AllPow("r", depth, psi_1), ExPow("r", depth, Atom("Q1_" + m1["qacc"])))
    phi_2 = And(AllPow("r", depth, psi_2), Imp(ExPow("r", depth, Atom("Q2_" + m2["qrej"])), Atom("Rej")))

    dw = And(phi_tree, phi_y, phi_grid, phi_2, Or(Atom("P"), phi_1))
    cw = And(Atom("Rej"), Neg(Atom("P")))
    return dw, cw


# ---------- Tiny clocked 1-tape NTMs on 4x4 grid (q=2, p=1, n=0) ----------

def make_tiny_ntm(acc_on_0, rej_on_0, acc_on_1, rej_on_1, q0, qacc, qrej):
    """Total NTM on tape | # y _ (length 4): reads y at cell 2, enters qacc/qrej."""
    qread = q0 + "_rd"
    states = (q0, qread, qacc, qrej)
    trans = []
    # Start at cell 1 ('#'): move R to cell 2
    for a in ALPHABET:
        if a == "|":
            trans.append((q0, a, q0, a, "R"))
        elif a == "#":
            trans.append((q0, a, qread, a, "R"))
        else:
            trans.append((q0, a, qrej, a, "S"))
    # At cell 2: read y
    for a in ALPHABET:
        if a == "|":
            trans.append((qread, a, qread, a, "R"))
        elif a == "0":
            if acc_on_0:
                trans.append((qread, a, qacc, a, "S"))
            if rej_on_0:
                trans.append((qread, a, qrej, a, "S"))
        elif a == "1":
            if acc_on_1:
                trans.append((qread, a, qacc, a, "S"))
            if rej_on_1:
                trans.append((qread, a, qrej, a, "S"))
        else:
            trans.append((qread, a, qrej, a, "S"))
    # Halting stay loops
    for a in ALPHABET:
        trans.append((qacc, a, qacc, a, "S"))
        trans.append((qrej, a, qrej, a, "S"))
    return {"states": states, "trans": tuple(trans), "q0": q0, "qacc": qacc, "qrej": qrej}


def simulate_runs(ntm, tape_len, steps, init_tape):
    """Return list of all valid run histories (tape, head, state, marker) of length steps."""
    # init_tape: tuple of length tape_len
    start = (tuple(init_tape), 1, ntm["q0"], None)
    runs = [[start]]
    for _ in range(steps - 1):
        nxt = []
        for run in runs:
            tape, head, st, _ = run[-1]
            sym = tape[head]
            for (s, a, sp, ap, d) in ntm["trans"]:
                if s == st and a == sym:
                    nt = list(tape)
                    nt[head] = ap
                    if d == "S":
                        nh = head
                    elif d == "R":
                        nh = head + 1
                    else:
                        nh = head - 1
                    assert 0 < nh < tape_len - 1
                    nxt.append(run + [(tuple(nt), nh, sp, (head, sp, ap, d))])
        runs = nxt
    return runs


def populate_tm_concepts(concepts, k, run, grid_map, q):
    """Populate S_k, Q_k, A_k, NH_k on grid_map[(t,s)] from a run history."""
    pref_s = "S" + str(k) + "_"
    pref_q = "Q" + str(k) + "_"
    pref_a = "A" + str(k) + "_"
    nh_nm = "NH" + str(k)
    # clear existing k keys
    for key in list(concepts.keys()):
        if key.startswith(pref_s) or key.startswith(pref_q) or key.startswith(pref_a) or key == nh_nm:
            concepts[key] = set()
    side = pow2(q)
    for t in range(side):
        tape, head, st, marker = run[t]
        for s in range(side):
            u = grid_map[(t, s)]
            concepts.setdefault(pref_s + tape[s], set()).add(u)
            if s == head:
                concepts.setdefault(pref_q + st, set()).add(u)
            elif s > head:
                concepts.setdefault(nh_nm, set()).add(u)
            if marker is not None and s == marker[0]:
                _, sp, ap, d = marker
                concepts.setdefault(pref_a + sp + "_" + ap + "_" + d, set()).add(u)


def build_intended_model(q, p, y_val, m1, m2, run1, run2):
    """Construct intended model I for given y_val in {0, ..., 2^p - 1}."""
    side = pow2(q)
    depth = q + q
    # Nodes: ("v", d, gamma_tuple) for 0 <= d < depth; ("u", t, s) for leaves
    domain = []
    concepts = {"Leaf": set(), "Y": set(), "Ybar": set(), "Rej": set(), "P": set()}
    for d in range(depth):
        concepts["Lev" + str(d)] = set()
    for i in range(q):
        concepts["T" + str(i)] = set()
        concepts["S" + str(i)] = set()
    b_names = ["T" + str(i) for i in range(q)] + ["S" + str(i) for i in range(q)]

    nodes_by_level = {}
    for d in range(depth):
        nodes_by_level[d] = {}
        for idx in range(pow2(d)):
            g = to_bits_lsb(idx, d) if d > 0 else ()
            node = ("v", d, g)
            domain.append(node)
            nodes_by_level[d][g] = node
            concepts["Lev" + str(d)].add(node)
            for i in range(d):
                if g[i] == 1:
                    concepts[b_names[i]].add(node)

    grid_map = {}
    for t in range(side):
        tb = to_bits_lsb(t, q)
        for s in range(side):
            sb = to_bits_lsb(s, q)
            node = ("u", t, s)
            domain.append(node)
            grid_map[(t, s)] = node
            concepts["Leaf"].add(node)
            for i in range(q):
                if tb[i] == 1:
                    concepts["T" + str(i)].add(node)
                if sb[i] == 1:
                    concepts["S" + str(i)].add(node)

    K = y_val + 1
    for t in range(side):
        if t < K:
            concepts["Y"].add(grid_map[(t, 0)])
        else:
            concepts["Ybar"].add(grid_map[(t, 0)])

    r_edges = set()
    for d in range(depth - 1):
        for g, node in nodes_by_level[d].items():
            r_edges.add((node, nodes_by_level[d + 1][g + (0,)]))
            r_edges.add((node, nodes_by_level[d + 1][g + (1,)]))
    for g, node in nodes_by_level[depth - 1].items():
        for last_bit in (0, 1):
            full = g + (last_bit,)
            t = from_bits_lsb(full[:q])
            s = from_bits_lsb(full[q:])
            r_edges.add((node, grid_map[(t, s)]))

    roles = {
        "r": r_edges,
        "pred_T": {(grid_map[(t, 0)], grid_map[(t - 1, 0)]) for t in range(1, side)},
        "next_T": {(grid_map[(t, 0)], grid_map[(t + 1, 0)]) for t in range(side - 1)},
        "toTop": {(u, grid_map[(K - 1, 0)]) for u in grid_map.values()},
        "east": {(grid_map[(t, s)], grid_map[(t + 1, s)]) for t in range(side - 1) for s in range(side)},
        "north": {(grid_map[(t, s)], grid_map[(t, s + 1)]) for t in range(side) for s in range(side - 1)},
    }
    populate_tm_concepts(concepts, 1, run1, grid_map, q)
    populate_tm_concepts(concepts, 2, run2, grid_map, q)
    a0 = ("v", 0, ())
    if run2[-1][2] == m2["qrej"]:
        concepts["Rej"].add(a0)
    return domain, a0, concepts, roles, grid_map


def is_less_cp(c_j, c_i, m_names):
    """Check c_j <_{CP} c_i on minimized concept names m_names."""
    strict = False
    for nm in m_names:
        sj = frozenset(c_j.get(nm, ()))
        si = frozenset(c_i.get(nm, ()))
        if not sj.issubset(si):
            return False
        if sj != si:
            strict = True
    return strict


def freeze_concepts(concepts):
    return {k: frozenset(v) for k, v in concepts.items()}


def freeze_roles(roles):
    return {k: frozenset(v) for k, v in roles.items()}


def copy_concepts(concepts):
    return {k: set(v) for k, v in concepts.items()}


def copy_roles(roles):
    return {k: set(v) for k, v in roles.items()}


def check_step1_killing_model(domain, a0, c_i, r_i, q, p, m1, m2, dw, m_names):
    """Execute the exact Direction 1 Step 1 construction of J <_{CP} I."""
    side = pow2(q)
    depth = q + q
    # Tree extract V_0, ..., V_{2q-1}, L_0
    reach = {0: {a0}}
    for d in range(depth):
        nxt = set()
        for x in reach[d]:
            for (u, v) in r_i["r"]:
                if u == x:
                    nxt.add(v)
        reach[d + 1] = nxt
    b_names = ["T" + str(i) for i in range(q)] + ["S" + str(i) for i in range(q)]
    v_levels = {0: {(): a0}}
    for d in range(1, depth):
        v_levels[d] = {}
        for idx in range(pow2(d)):
            g = to_bits_lsb(idx, d)
            found = None
            for x in reach[d]:
                if all((x in c_i.get(b_names[i], ())) == (g[i] == 1) for i in range(d)):
                    found = x
                    break
            assert found is not None
            v_levels[d][g] = found
    l0 = {}
    for t in range(side):
        tb = to_bits_lsb(t, q)
        for s in range(side):
            sb = to_bits_lsb(s, q)
            full = tb + sb
            found = None
            for x in reach[depth]:
                if all((x in c_i.get(b_names[i], ())) == (full[i] == 1) for i in range(depth)):
                    found = x
                    break
            assert found is not None
            l0[(t, s)] = found
    l0_set = set(l0.values())
    row0 = {l0[(t, 0)] for t in range(side)}

    # Build J exactly per PROOF.md
    c_j = {}
    c_j["Leaf"] = set(l0_set)
    c_j["Y"] = set(c_i["Y"]).intersection(row0)
    c_j["Ybar"] = set(c_i["Ybar"]).intersection(row0)
    c_j["P"] = {a0}
    kp = len(c_j["Y"])
    assert 1 <= kp <= pow2(p)
    y_list = sorted(c_j["Y"], key=lambda x: str(x))
    yb_list = sorted(c_j["Ybar"], key=lambda x: str(x))
    grid_j = dict(l0)
    for idx, node in enumerate(y_list):
        grid_j[(idx, 0)] = node
    for idx, node in enumerate(yb_list):
        grid_j[(kp + idx, 0)] = node
    for d in range(depth):
        c_j["Lev" + str(d)] = set(v_levels[d].values())
    for nm in b_names:
        c_j[nm] = set()
    for d in range(1, depth):
        for g, node in v_levels[d].items():
            for i in range(d):
                if g[i] == 1:
                    c_j[b_names[i]].add(node)
    for t in range(side):
        tb = to_bits_lsb(t, q)
        for s in range(side):
            sb = to_bits_lsb(s, q)
            node = grid_j[(t, s)]
            for i in range(q):
                if tb[i] == 1:
                    c_j["T" + str(i)].add(node)
                if sb[i] == 1:
                    c_j["S" + str(i)].add(node)
    r_j = {
        "r": set(),
        "pred_T": {(grid_j[(t, 0)], grid_j[(t - 1, 0)]) for t in range(1, side)},
        "next_T": {(grid_j[(t, 0)], grid_j[(t + 1, 0)]) for t in range(side - 1)},
        "toTop": {(u, grid_j[(kp - 1, 0)]) for u in grid_j.values()},
        "east": {(grid_j[(t, s)], grid_j[(t + 1, s)]) for t in range(side - 1) for s in range(side)},
        "north": {(grid_j[(t, s)], grid_j[(t, s + 1)]) for t in range(side) for s in range(side - 1)},
    }
    for d in range(depth - 1):
        for g, node in v_levels[d].items():
            r_j["r"].add((node, v_levels[d + 1][g + (0,)]))
            r_j["r"].add((node, v_levels[d + 1][g + (1,)]))
    for g, node in v_levels[depth - 1].items():
        for last_bit in (0, 1):
            full = g + (last_bit,)
            t = from_bits_lsb(full[:q])
            s = from_bits_lsb(full[q:])
            r_j["r"].add((node, grid_j[(t, s)]))

    yp_bits = to_bits_lsb(kp - 1, p)
    init_t = ("|", "#") + tuple(str(b) for b in yp_bits) + ("_",) * (side - p - 2)
    runs2 = simulate_runs(m2, side, side, init_t)
    acc_runs2 = [rn for rn in runs2 if rn[-1][2] == m2["qacc"]]
    if acc_runs2:
        populate_tm_concepts(c_j, 2, acc_runs2[0], grid_j, q)
        c_j["Rej"] = set()
    else:
        populate_tm_concepts(c_j, 2, runs2[0], grid_j, q)
        c_j["Rej"] = {a0}

    assert a0 in eval_concept(dw, domain, freeze_concepts(c_j), freeze_roles(r_j))
    assert is_less_cp(c_j, c_i, m_names)
    return kp


def check_full_alc_semantics():
    q, p = 2, 1
    side = pow2(q)
    m_names = ("Leaf", "Y", "Ybar", "Rej")
    # Case A (YES): M1 accepts y=1 only; M2 accepts y=0 only -> y=1 witnesses w in L!
    m1 = make_tiny_ntm(acc_on_0=False, rej_on_0=True, acc_on_1=True, rej_on_1=False, q0="q0", qacc="qacc", qrej="qrej")
    m2 = make_tiny_ntm(acc_on_0=True, rej_on_0=False, acc_on_1=False, rej_on_1=True, q0="p0", qacc="pacc", qrej="prej")
    dw, cw = build_dw(q, p, (), m1, m2)

    runs1_1 = simulate_runs(m1, side, side, ("|", "#", "1", "_"))
    runs2_1 = simulate_runs(m2, side, side, ("|", "#", "1", "_"))
    assert len(runs1_1) == 1 and runs1_1[0][-1][2] == "qacc"
    assert len(runs2_1) == 1 and runs2_1[0][-1][2] == "prej"

    dom, a0, c_i, r_i, gmap = build_intended_model(q, p, 1, m1, m2, runs1_1[0], runs2_1[0])
    assert a0 in eval_concept(dw, dom, freeze_concepts(c_i), freeze_roles(r_i))
    assert a0 in eval_concept(cw, dom, freeze_concepts(c_i), freeze_roles(r_i))

    # Direction 2 adversarial check: verify setting P={a0} and breaking Rej CANNOT satisfy dw
    # without breaking Leaf/Y/Ybar/grid/TM rules!
    c_cheat_p = copy_concepts(c_i)
    c_cheat_p["P"] = {a0}
    c_cheat_p["Rej"] = set()
    # Even with P={a0}, keeping TM2 honest fails Phi_2
    assert a0 not in eval_concept(dw, dom, freeze_concepts(c_cheat_p), freeze_roles(r_i))
    # Try moving east/pred_T to a fake outside node: add junk node outside Leaf
    dom_ext = dom + ["junk"]
    r_cheat = copy_roles(r_i)
    r_cheat["east"].add((gmap[(0, 0)], "junk"))
    assert a0 not in eval_concept(dw, dom_ext, freeze_concepts(c_cheat_p), freeze_roles(r_cheat))
    r_cheat2 = copy_roles(r_i)
    r_cheat2["pred_T"].add((gmap[(1, 0)], "junk"))
    assert a0 not in eval_concept(dw, dom_ext, freeze_concepts(c_cheat_p), freeze_roles(r_cheat2))
    # Try deleting any single leaf from Leaf
    for u in gmap.values():
        c_del = copy_concepts(c_i)
        c_del["Leaf"].remove(u)
        assert a0 not in eval_concept(dw, dom, freeze_concepts(c_del), freeze_roles(r_i))
    # Try deleting any element from Y or Ybar
    for nm in ("Y", "Ybar"):
        for u in list(c_i[nm]):
            c_del = copy_concepts(c_i)
            c_del[nm].remove(u)
            assert a0 not in eval_concept(dw, dom, freeze_concepts(c_del), freeze_roles(r_i))
    # Try permuting Y/Ybar on row 0 (keeping |Y|=K=2, |Ybar|=2) to swap Y(1,0) and Ybar(2,0)
    # Wait: T>=2^p=2 forbids (2,0) in Y! Try dropping (0,0) -> forbidden!
    # Try q=3, p=2 (K=2) non-downward-closed Y^J = {(0,0), (2,0)} in direction 2 -> fails pred_T!
    c_bad_y = copy_concepts(c_i)
    c_bad_y["Y"] = {gmap[(0, 0)], gmap[(2, 0)]}
    c_bad_y["Ybar"] = {gmap[(1, 0)], gmap[(3, 0)]}
    assert a0 not in eval_concept(dw, dom, freeze_concepts(c_bad_y), freeze_roles(r_i))

    # Direction 1 cheat kill 1: junk node in Leaf + non-downward-closed Y cheated via junk pred_T!
    dom_jk = dom + ["jk_leaf"]
    c_jk = copy_concepts(c_i)
    c_jk["Leaf"].add("jk_leaf")
    c_jk["Y"].add("jk_leaf")
    c_jk["Ybar"].add("jk_leaf")
    c_jk["Rej"].add("jk_leaf")
    kp = check_step1_killing_model(dom_jk, a0, c_jk, r_i, q, p, m1, m2, dw, m_names)
    assert kp == 2

    # Direction 1 cheat kill 2: bogus marker A2_pacc_0_S placed at non-head cell (1, 0)
    # (verifies our fix to BLW Fig. 6 blocks bogus markers!)
    c_bogus = copy_concepts(c_i)
    c_bogus["A2_pacc_0_S"] = {gmap[(1, 0)]}
    assert a0 not in eval_concept(dw, dom, freeze_concepts(c_bogus), freeze_roles(r_i))
    # Also try replacing the accepting/rejecting run with a fake head jump using bogus A2_pacc_0_R at (1,0)
    c_jump = copy_concepts(c_i)
    c_jump["A2_pacc_0_R"] = {gmap[(1, 0)]}
    c_jump["Q2_pacc"] = {gmap[(1, 1)], gmap[(2, 1)], gmap[(3, 1)]}
    c_jump["Q2_p0_rd"] = set()
    c_jump["Q2_prej"] = set()
    c_jump["NH2"] = {gmap[(t, s)] for t in (1, 2, 3) for s in (2, 3)}.union({gmap[(0, 2)], gmap[(0, 3)]})
    c_jump["Rej"] = set()
    assert a0 not in eval_concept(dw, dom, freeze_concepts(c_jump), freeze_roles(r_i))

    # Direction 1 cheat kill 3: Case B (M2 accepts y=1 too) -> J with Rej=empty kills I!
    m2_acc = make_tiny_ntm(acc_on_0=True, rej_on_0=False, acc_on_1=True, rej_on_1=True, q0="p0", qacc="pacc", qrej="prej")
    dw_b, cw_b = build_dw(q, p, (), m1, m2_acc)
    runs2_b = simulate_runs(m2_acc, side, side, ("|", "#", "1", "_"))
    rej_b = [rn for rn in runs2_b if rn[-1][2] == "prej"][0]
    acc_b = [rn for rn in runs2_b if rn[-1][2] == "pacc"][0]
    dom_b, a0_b, c_ib, r_ib, gmap_b = build_intended_model(q, p, 1, m1, m2_acc, runs1_1[0], rej_b)
    assert a0_b in eval_concept(dw_b, dom_b, freeze_concepts(c_ib), freeze_roles(r_ib))
    assert a0_b in eval_concept(cw_b, dom_b, freeze_concepts(c_ib), freeze_roles(r_ib))
    # Killing model J keeps Leaf, Y, Ybar, P, M1, swaps M2 to acc_b, sets Rej=empty
    c_jb = copy_concepts(c_ib)
    populate_tm_concepts(c_jb, 2, acc_b, gmap_b, q)
    c_jb["Rej"] = set()
    assert a0_b in eval_concept(dw_b, dom_b, freeze_concepts(c_jb), freeze_roles(r_ib))
    assert is_less_cp(c_jb, c_ib, m_names)

    # Direction 1 non-downward-closed Y kill test on q=3, p=2 (K=2, Y on {(0,0), (2,0)})
    q3, p2 = 3, 2
    side3 = pow2(q3)
    m1_3 = make_tiny_ntm(acc_on_0=True, rej_on_0=False, acc_on_1=True, rej_on_1=False, q0="q0", qacc="qacc", qrej="qrej")
    m2_3 = make_tiny_ntm(acc_on_0=False, rej_on_0=True, acc_on_1=False, rej_on_1=True, q0="p0", qacc="pacc", qrej="prej")
    dw3, _ = build_dw(q3, p2, (), m1_3, m2_3)
    # Build model with junk node in Leaf and non-downward-closed Y={(0,0),(2,0)} cheated via junk pred_T
    r1_3 = simulate_runs(m1_3, side3, side3, ("|", "#", "1", "0", "_", "_", "_", "_"))[0]
    r2_3 = simulate_runs(m2_3, side3, side3, ("|", "#", "1", "0", "_", "_", "_", "_"))[0]
    dom3, a0_3, c3, r3, g3 = build_intended_model(q3, p2, 1, m1_3, m2_3, r1_3, r2_3)
    # Swap (1,0) and (2,0) in Y/Ybar (so Y={(0,0),(2,0)}, NOT downward closed!)
    c3["Y"] = {g3[(0, 0)], g3[(2, 0)]}
    c3["Ybar"] = {g3[(t, 0)] for t in range(side3) if t not in (0, 2)}
    dom3.append("jk_pred")
    c3["Leaf"].add("jk_pred")
    c3["Y"].add("jk_pred")
    # Check our Step 1 killing construction still builds J <_{CP} I satisfying dw3!
    # (Skip checking I |= dw3 because jk_pred is just there to test Step 1 permutation + tree rewiring!)
    kp3 = check_step1_killing_model(dom3, a0_3, c3, r3, q3, p2, m1_3, m2_3, dw3, m_names)
    assert kp3 == 2

    # Check polynomial formula sizes (growth as q increases)
    sizes = []
    for qq in (3, 4, 5):
        dw_s, cw_s = build_dw(qq, qq - 1, ("0",), m1, m2)
        sizes.append((qq, ast_size(dw_s), ast_size(cw_s)))

    return (
        "ALC_SEMANTICS_OK dom=" + str(len(dom))
        + " dw_size=" + str(ast_size(dw))
        + " cw_size=" + str(ast_size(cw))
        + " kp3=" + str(kp3)
        + " sizes=" + str(sizes)
    )


# ---------- Check 3: Normal-form equivalence for adaptive 2-query NP^NExp ----------

def check_adaptive_normal_form():
    """Verify Lemma 1 equivalence over ALL 2^4 = 16 Boolean oracles O: {0,1}^2 -> {0,1}."""
    # Toy adaptive NTM M on input w in {0,1}:
    #   nondet bit c in {0,1};
    #   query 0: x0 = (w, c); answer b0 = O(x0);
    #   query 1: x1 = (c, b0); answer b1 = O(x1)  (adaptive! depends on b0);
    #   accept iff (b0 != b1) or (c == 1 and w == 1 and b1 == 1).
    for o_mask in range(16):
        o_bits = to_bits_lsb(o_mask, 4)
        oracle = lambda x, ob=o_bits: ob[x[0] + x[0] + x[1]]
        for w in (0, 1):
            # Direct NP^O evaluation
            direct = False
            for c in (0, 1):
                b0 = oracle((w, c))
                b1 = oracle((c, b0))
                if (b0 != b1) or (c == 1 and w == 1 and b1 == 1):
                    direct = True
            # Lemma 1 normal form: exists y=(c, b0, b1) in {0,1}^3 such that M1(w,y) and not M2(w,y)
            nf = False
            for y in range(8):
                yb = to_bits_lsb(y, 3)
                c, b0, b1 = yb[0], yb[1], yb[2]
                m_accepts = (b0 != b1) or (c == 1 and w == 1 and b1 == 1)
                queries = [((w, c), b0), ((c, b0), b1)]
                m1_acc = m_accepts and all(oracle(x) == 1 for (x, b) in queries if b == 1)
                m2_acc = (not m_accepts) or any(oracle(x) == 1 for (x, b) in queries if b == 0)
                if m1_acc and (not m2_acc):
                    nf = True
            assert direct == nf
    return "NORMAL_FORM_OK oracles=16 inputs=2"


def main():
    nodes = ast_self_audit()
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    print(check_counters())
    print(check_full_alc_semantics())
    print(check_adaptive_normal_form())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
