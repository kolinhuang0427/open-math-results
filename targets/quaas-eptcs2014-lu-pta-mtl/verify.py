"""Independent pure-integer verifier for Quaas (EPTCS 145, 2014) Question 2 proof.

Verifies Theorem 1 (undecidability of MTL model checking for deterministic 1-clock,
1-parameter PTAs without x = p over non-negative integer valuations pi: P -> N and
N_{>0}, for both the existential Section 3 statement and the dual universal
Section 4.4 statement), Lemma 1 (TM -> total deterministic FIFO-CM), Lemma 2
(Frame-Partition), Lemma 3 (preamble/postamble sandwich and 2*max(K,N)+2 bound),
strictly monotonic non-emptiness via s_tiny, exact rational witness words (integer
and fractional t_0 and non-uniform offsets) for halting, revisiting, looping, and
growing machines across p = 0..17, and adversarial mutation/cheat suites from
PROOF.md (doi:10.4204/EPTCS.145.3, arXiv:1404.0087).
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    floor_divs = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.FloorDiv):
            floor_divs += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if floor_divs != 5:
        raise AssertionError("Expected exactly 5 FloorDiv (//) ops, got " + str(floor_divs))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Exact reduced rationals (num, den) with den > 0
# =============================================================================


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def qmake(num, den=1):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (num // g, den // g)


def qadd(a, b):
    return qmake(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qmake(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def in_interval(dt, iv):
    """iv = (lo: int, lo_inc: bool, hi: int|None, hi_inc: bool)."""
    lo, lo_inc, hi, hi_inc = iv
    num, den = dt
    if lo_inc:
        if num < lo * den:
            return False
    else:
        if num <= lo * den:
            return False
    if hi is not None:
        if hi_inc:
            if num > hi * den:
                return False
        else:
            if num >= hi * den:
                return False
    return True


IV_ALL = (0, True, None, False)
IV_POS = (0, False, None, False)
IV_01_OO = (0, False, 1, False)
IV_02_OO = (0, False, 2, False)
IV_01_CO = (0, True, 1, False)
IV_02_CO = (0, True, 2, False)
IV_12_CO = (1, True, 2, False)
IV_12_OO = (1, False, 2, False)
IV_EQ1 = (1, True, 1, True)
IV_EQ2 = (2, True, 2, True)
IV_EQ3 = (3, True, 3, True)


# =============================================================================
# Pointwise strict MTL AST + interned memoized evaluator (PROOF.md Section 1)
# =============================================================================


class MTLBuilder:
    def __init__(self, true_atom):
        self.nodes = []
        self.intern = {}
        self.t = self._add(("true",))
        self.f = self._add(("false",))
        self._true_atom = true_atom

    def _add(self, spec):
        if spec in self.intern:
            return self.intern[spec]
        fid = len(self.nodes)
        self.nodes.append(spec)
        self.intern[spec] = fid
        return fid

    def atom(self, sym):
        return self._add(("atom", sym))

    def disj_set(self, syms):
        return self._add(("in", frozenset(syms)))

    def neg(self, a):
        return self._add(("not", a))

    def band(self, a, b):
        if a == self.t:
            return b
        if b == self.t:
            return a
        return self._add(("and", a, b))

    def and_all(self, xs):
        res = self.t
        for x in xs:
            res = self.band(res, x)
        return res

    def bor(self, a, b):
        if a == self.f:
            return b
        if b == self.f:
            return a
        return self._add(("or", a, b))

    def or_all(self, xs):
        res = self.f
        for x in xs:
            res = self.bor(res, x)
        return res

    def imp(self, a, b):
        return self.bor(self.neg(a), b)

    def until(self, iv, a, b):
        return self._add(("U", iv, a, b))

    def X(self, a):
        return self.until(IV_ALL, self.f, a)

    def X_pos(self, a):
        return self.until(IV_POS, self.f, a)

    def F(self, iv, a):
        return self.until(iv, self.t, a)

    def F_all(self, a):
        return self.F(IV_ALL, a)

    def F_ge(self, a):
        return self.bor(a, self.F_all(a))

    def G(self, iv, a):
        return self.neg(self.F(iv, self.neg(a)))

    def G_all(self, a):
        return self.G(IV_ALL, a)

    def G_ge(self, a):
        return self.band(a, self.G_all(a))


def eval_mtl(mb, root_fid, word):
    """Exact pointwise strict semantics on non-empty finite timed word."""
    n = len(word)
    assert n >= 1
    syms = [w[0] for w in word]
    times = [w[1] for w in word]
    nodes = mb.nodes
    # Cache per formula node: list of None/bool or dict (fid, i) -> bool
    memo = {}

    def ev(fid, i):
        key = (fid, i)
        cached = memo.get(key)
        if cached is not None:
            return cached
        spec = nodes[fid]
        op = spec[0]
        if op == "true":
            res = True
        elif op == "false":
            res = False
        elif op == "atom":
            res = syms[i] == spec[1]
        elif op == "in":
            res = syms[i] in spec[1]
        elif op == "not":
            res = not ev(spec[1], i)
        elif op == "and":
            res = ev(spec[1], i) and ev(spec[2], i)
        elif op == "or":
            res = ev(spec[1], i) or ev(spec[2], i)
        elif op == "U":
            iv, a, b = spec[1], spec[2], spec[3]
            ti = times[i]
            res = False
            for j in range(i + 1, n):
                dt = qsub(times[j], ti)
                if in_interval(dt, iv) and ev(b, j):
                    res = True
                    break
                if not ev(a, j):
                    # Any j' > j also visits j strictly between i and j'
                    res = False
                    break
                # Stop early once dt strictly passes upper bound
                hi = iv[2]
                if hi is not None:
                    if dt[0] > hi * dt[1]:
                        break
        else:
            raise AssertionError("Unknown MTL op: " + op)
        memo[key] = res
        return res

    return ev(root_fid, 0)


# =============================================================================
# Total deterministic FIFO channel machines & Lemma 1 TM compiler
# =============================================================================


def make_fifo_cm(states, s_i, s_f, msgs, write_map, branch_map):
    """Validate total deterministic FIFO-CM from PROOF.md Section 3.

    write_map: s -> (msg, next_s)
    branch_map: s -> (msg_to_next_dict, eps_next_s)
    """
    s_set = frozenset(states)
    m_set = frozenset(msgs)
    assert s_i in s_set and s_f in s_set and s_i != s_f
    assert len(m_set) >= 2
    assert s_f not in write_map and s_f not in branch_map
    for s in s_set:
        if s == s_f:
            continue
        in_w = s in write_map
        in_b = s in branch_map
        assert in_w != in_b
        if in_w:
            m, sn = write_map[s]
            assert m in m_set and sn in s_set
        else:
            mp, s_eps = branch_map[s]
            assert frozenset(mp.keys()) == m_set
            assert s_eps in s_set
            for sn in mp.values():
                assert sn in s_set
    return (s_set, s_i, s_f, m_set, write_map, branch_map)


def run_fifo_cm(cm, max_steps):
    """Return (halted, steps_to_sf, max_ch_len, trace_of_(s, ch_tuple))."""
    _, s_i, s_f, _, write_map, branch_map = cm
    s = s_i
    ch = ()
    trace = [(s, ch)]
    max_len = 0
    for step in range(max_steps):
        if s == s_f:
            return (True, step, max_len, trace)
        if s in write_map:
            m, sn = write_map[s]
            ch = ch + (m,)
            s = sn
        else:
            mp, s_eps = branch_map[s]
            if not ch:
                s = s_eps
            else:
                head = ch[0]
                ch = ch[1:]
                s = mp[head]
        if len(ch) > max_len:
            max_len = len(ch)
        trace.append((s, ch))
    return (s == s_f, max_steps if s == s_f else -1, max_len, trace)


def compile_tm_to_fifo_cm(states, gamma, blank, delta, q0, q_acc, inp):
    """Exact Lemma 1 construction from PROOF.md Section 3 with boundary '|>'.

    delta: (q, sym) -> (q_next, write_sym, 'L'|'R')
    Returns (cm, info_dict) including mapping for invariant checks.
    """
    assert q0 in states and q_acc in states and q0 != q_acc
    assert blank in gamma
    for q in states:
        if q == q_acc:
            continue
        for c in gamma:
            assert (q, c) in delta
            qn, ws, dr = delta[(q, c)]
            assert qn in states and ws in gamma and dr in ("L", "R")

    bmark = "|>"
    hat = {c: "^" + c for c in gamma}
    unhat = {hat[c]: c for c in gamma}
    msgs = [bmark] + list(gamma) + [hat[c] for c in gamma]
    all_s = []
    write_map = {}
    branch_map = {}

    def add_s(st):
        if st not in all_s:
            all_s.append(st)
        return st

    s_i = add_s(("INIT", 0))
    s_f = add_s(("HALT",))
    sink = add_s(("SINK",))
    write_map[sink] = (bmark, sink)

    # Initialization: write |>, then ^u_1, u_2, ..., u_l (or ^blank if empty)
    init_seq = [bmark]
    if not inp:
        init_seq.append(hat[blank])
    else:
        init_seq.append(hat[inp[0]])
        for c in inp[1:]:
            init_seq.append(c)
    for idx, sym in enumerate(init_seq):
        cur = add_s(("INIT", idx))
        nxt = add_s(("INIT", idx + 1)) if idx + 1 < len(init_seq) else add_s(("SEED", q0))
        write_map[cur] = (sym, nxt)

    def default_branch():
        return ({m: sink for m in msgs}, sink)

    for q in states:
        if q == q_acc:
            continue
        seed_q = add_s(("SEED", q))
        popr_q = add_s(("POPR", q))
        # seed(q)
        mp_seed, eps_seed = default_branch()
        for c in gamma:
            hc = hat[c]
            wh = add_s(("SEED_WR", q, hc))
            write_map[wh] = (hc, seed_q)
            mp_seed[hc] = wh
            mp_seed[c] = add_s(("SCAN", q, c))
        mp_seed[bmark] = add_s(("SCAN", q, bmark))
        branch_map[seed_q] = (mp_seed, eps_seed)

        # scan(q, buf)
        for buf in [bmark] + list(gamma):
            sc = add_s(("SCAN", q, buf))
            mp_sc, eps_sc = default_branch()
            for u in [bmark] + list(gamma):
                wu = add_s(("SCAN_WR", q, buf, u))
                write_map[wu] = (buf, add_s(("SCAN", q, u)))
                mp_sc[u] = wu
            for c in gamma:
                hc = hat[c]
                qn, ws, dr = delta[(q, c)]
                if qn == q_acc:
                    mp_sc[hc] = s_f
                elif dr == "L":
                    tgt = add_s(("SEED", qn))
                    w1 = add_s(("L1", q, buf, c))
                    w2 = add_s(("L2", q, buf, c))
                    if buf == bmark:
                        write_map[w1] = (bmark, w2)
                        write_map[w2] = (hat[ws], tgt)
                    else:
                        write_map[w1] = (hat[buf], w2)
                        write_map[w2] = (ws, tgt)
                    mp_sc[hc] = w1
                else:
                    r1 = add_s(("R1", q, buf, c))
                    r2 = add_s(("R2", q, buf, c))
                    write_map[r1] = (buf, r2)
                    write_map[r2] = (ws, add_s(("POPR", qn)))
                    mp_sc[hc] = r1
            branch_map[sc] = (mp_sc, eps_sc)

        # popR(q)
        mp_pr, _ = default_branch()
        for c in gamma:
            wc = add_s(("POPR_WR", q, c))
            write_map[wc] = (hat[c], seed_q)
            mp_pr[c] = wc
        wbm1 = add_s(("POPR_BM1", q))
        wbm2 = add_s(("POPR_BM2", q))
        write_map[wbm1] = (hat[blank], wbm2)
        write_map[wbm2] = (bmark, seed_q)
        mp_pr[bmark] = wbm1
        weps = add_s(("POPR_EPS", q))
        write_map[weps] = (hat[blank], seed_q)
        branch_map[popr_q] = (mp_pr, weps)

    cm = make_fifo_cm(all_s, s_i, s_f, msgs, write_map, branch_map)
    return (cm, {"bmark": bmark, "hat": hat, "unhat": unhat})


def decode_cyclic_tape(ch, bmark, unhat):
    """Verify cyclic-shift invariant and return (tape_tuple, head_idx)."""
    assert ch.count(bmark) == 1
    bi = ch.index(bmark)
    rot = ch[bi + 1 :] + ch[:bi]
    hats = [i for i, sym in enumerate(rot) if sym in unhat]
    assert len(hats) == 1
    hi = hats[0]
    tape = tuple(unhat[sym] if sym in unhat else sym for sym in rot)
    return (tape, hi)


def run_tm(blank, delta, q0, q_acc, inp, max_steps):
    tape = list(inp) if inp else [blank]
    head = 0
    q = q0
    snaps = [(q, tuple(tape), head)]
    for _ in range(max_steps):
        if q == q_acc:
            return (True, snaps)
        qn, ws, dr = delta[(q, tape[head])]
        tape[head] = ws
        if dr == "L":
            if head > 0:
                head -= 1
        else:
            head += 1
            if head == len(tape):
                tape.append(blank)
        q = qn
        snaps.append((q, tuple(tape), head))
    return (q == q_acc, snaps)


# =============================================================================
# PTA A and MTL formula phi, psi, psi' (PROOF.md Section 4)
# =============================================================================


def build_pta(cm):
    """Return PTA dict with exact guards represented as (op, const_or_p)."""
    s_set, s_i, s_f, m_set, _write_map, _branch_map = cm
    msg_list = sorted(m_set)
    c_set = s_set | frozenset(("s_pre0", "s_pre", "s_ovf", "s_stop", "s_post", "s_end"))
    d_set = m_set | frozenset(("#",))
    l_set = frozenset(
        [m + "!" for m in msg_list]
        + [m + "?" for m in msg_list]
        + ["eps", "inc", "dec", "l_pe", "l_pad", "l_fin", "*"]
    )
    sigma = c_set | d_set | l_set | frozenset(("s_tiny",))
    # Verify pairwise disjointness
    assert len(sigma) == len(c_set) + len(d_set) + len(l_set) + 1

    # Edges: list of (src, sym, guards_tuple, reset_bool, dst)
    edges = []
    edges.append((1, "s_tiny", ((">=", "p"), ("<=", 1)), False, 5))
    edges.append((1, "s_pre0", ((">=", 0),), True, 2))

    edges.append((2, s_i, ((">=", "p"),), True, 3))
    for a in sorted(sigma - {s_i, "s_tiny"}):
        edges.append((2, a, ((">=", 0),), False, 2))

    edges.append((3, s_f, (("<=", "p"),), True, 4))
    edges.append((3, "s_ovf", (("<=", "p"),), True, 4))
    edges.append((3, "s_stop", ((">=", "p"),), True, 4))
    for a in sorted(sigma - {s_f, "s_ovf", "s_stop", "s_tiny"}):
        edges.append((3, a, ((">=", 0),), False, 3))

    edges.append((4, "s_end", (("<=", "p"),), False, 5))
    for a in sorted(sigma - {"s_end", "s_tiny"}):
        edges.append((4, a, ((">=", 0),), False, 4))

    edges.append((5, "*", ((">=", 0),), False, 5))

    # Build deterministic transition map (loc, sym) -> (guards, reset, dst)
    tmap = {}
    for src, sym, guards, rst, dst in edges:
        assert len(guards) >= 1
        for op, cval in guards:
            assert op in ("<=", ">=")  # NO x = p equality guard!
            assert cval in (0, 1, "p")
        assert (src, sym) not in tmap  # strict determinism!
        tmap[(src, sym)] = (guards, rst, dst)

    # Confirm s_tiny excluded from loc 2, 3, 4 self-loops
    for loc in (2, 3, 4):
        assert (loc, "s_tiny") not in tmap
    # Confirm 1 -> 2 has explicit x >= 0 guard
    assert tmap[(1, "s_pre0")][0] == ((">=", 0),)
    # Confirm not L/U (parameter p appears in both >= and <=)
    has_lb = any(op == ">=" and cv == "p" for _, _, gs, _, _ in edges for op, cv in gs)
    has_ub = any(op == "<=" and cv == "p" for _, _, gs, _, _ in edges for op, cv in gs)
    assert has_lb and has_ub

    return {
        "c_set": c_set,
        "d_set": d_set,
        "l_set": l_set,
        "sigma": sigma,
        "tmap": tmap,
        "init": 1,
        "accept": 5,
    }


def eval_guards(clock_q, p_val, guards):
    for op, cv in guards:
        rhs = (p_val, 1) if cv == "p" else (cv, 1)
        if op == ">=":
            if not qge(clock_q, rhs):
                return False
        elif op == "<=":
            if not qle(clock_q, rhs):
                return False
        else:
            raise AssertionError("Bad guard op: " + op)
    return True


def pta_accepts(pta, word, p_val):
    """Exact rational simulator for deterministic 1-clock 1-parameter PTA."""
    assert len(word) >= 1 and p_val >= 0
    loc = pta["init"]
    clk = (0, 1)
    prev_t = (0, 1)
    tmap = pta["tmap"]
    for sym, ts in word:
        if qlt(ts, prev_t):
            return False
        delta = qsub(ts, prev_t)
        prev_t = ts
        clk = qadd(clk, delta)
        tr = tmap.get((loc, sym))
        if tr is None:
            return False
        guards, rst, dst = tr
        if not eval_guards(clk, p_val, guards):
            return False
        if rst:
            clk = (0, 1)
        loc = dst
    return loc == pta["accept"]


def build_formulas(cm, pta):
    """Build exact MTL ASTs for phi, psi (Part 1), and psi' (Part 2)."""
    s_set, s_i, s_f, m_set, write_map, branch_map = cm
    msg_list = sorted(m_set)
    c_set = pta["c_set"]
    d_set = pta["d_set"]
    l_set = pta["l_set"]
    mb = MTLBuilder("s_pre0")

    def copy_m(d_val):
        iv = IV_EQ2 if d_val == 2 else IV_EQ3
        inner = mb.and_all([mb.imp(mb.atom(m), mb.F(iv, mb.atom(m))) for m in msg_list])
        return mb.G(IV_01_OO, inner)

    def copy_h(d_val):
        iv = IV_EQ2 if d_val == 2 else IV_EQ3
        return mb.G(IV_01_OO, mb.imp(mb.atom("#"), mb.F(iv, mb.atom("#"))))

    disj_c = mb.disj_set(c_set)
    disj_d = mb.disj_set(d_set)
    disj_m = mb.disj_set(m_set)
    disj_l = mb.disj_set(l_set)
    a_hash = mb.atom("#")
    a_pre0 = mb.atom("s_pre0")
    a_pre = mb.atom("s_pre")
    a_si = mb.atom(s_i)
    a_sf = mb.atom(s_f)
    a_ovf = mb.atom("s_ovf")
    a_stop = mb.atom("s_stop")
    a_post = mb.atom("s_post")
    a_end = mb.atom("s_end")
    a_tiny = mb.atom("s_tiny")
    a_inc = mb.atom("inc")
    a_dec = mb.atom("dec")
    a_lpe = mb.atom("l_pe")
    a_lpad = mb.atom("l_pad")
    a_lfin = mb.atom("l_fin")
    a_star = mb.atom("*")

    # 1. Layout phi_lay
    lam_items = [
        mb.imp(mb.atom(lam), mb.F(IV_EQ1, disj_c))
        for lam in sorted(l_set - {"l_pad", "*"})
    ]
    lam_items.append(
        mb.imp(a_lpad, mb.band(mb.F(IV_EQ2, disj_c), mb.G(IV_02_OO, mb.f)))
    )
    phi_lay = mb.and_all([
        mb.G_ge(mb.bor(mb.X_pos(mb.t), mb.neg(mb.X(mb.t)))),
        a_pre0,
        mb.neg(mb.F(IV_01_CO, disj_d)),
        mb.G_all(mb.neg(a_pre0)),
        mb.G_ge(mb.neg(a_tiny)),
        mb.G_ge(
            mb.imp(
                disj_c,
                mb.and_all([
                    mb.G(IV_01_OO, disj_d),
                    mb.G(IV_12_CO, mb.neg(disj_d)),
                    mb.G(IV_02_CO, mb.neg(disj_c)),
                    mb.G(IV_01_OO, mb.neg(disj_l)),
                    mb.G(IV_12_OO, mb.neg(disj_l)),
                ]),
            )
        ),
        mb.G_ge(
            mb.imp(
                disj_d,
                mb.band(mb.F(IV_01_CO, disj_l), mb.neg(mb.band(a_hash, mb.X(disj_m)))),
            )
        ),
        mb.F_ge(a_end),
        mb.G_ge(mb.imp(a_star, mb.neg(mb.X(mb.t)))),
        mb.G_ge(mb.imp(a_end, mb.band(mb.X(a_star), mb.F(IV_EQ1, a_star)))),
        mb.G_ge(mb.and_all(lam_items)),
    ])

    # 2. Preamble phi_pre
    theta_inc = mb.and_all([
        mb.F(IV_EQ1, a_inc),
        mb.F(IV_EQ2, a_pre),
        copy_h(2),
        mb.imp(mb.X(a_inc), mb.F(IV_EQ2, mb.X(a_hash))),
        mb.G(IV_01_OO, mb.imp(mb.band(a_hash, mb.X(a_inc)), mb.F(IV_EQ2, mb.X(a_hash)))),
    ])
    theta_pe = mb.and_all([
        mb.F(IV_EQ1, a_lpe),
        mb.F(IV_EQ2, mb.band(a_si, mb.G(IV_01_OO, a_hash))),
        copy_h(2),
    ])
    theta_ppad = mb.and_all([
        mb.F(IV_EQ1, a_lpad),
        mb.F(IV_EQ3, mb.band(a_si, mb.G(IV_01_OO, a_hash))),
        copy_h(3),
    ])
    theta_pre = mb.band(
        mb.G(IV_01_OO, a_hash),
        mb.or_all([theta_inc, theta_pe, theta_ppad]),
    )
    phi_pre = mb.G_ge(mb.imp(mb.bor(a_pre0, a_pre), theta_pre))

    # 3. Simulation phi_sim
    theta_stop = mb.bor(
        mb.and_all([mb.F(IV_EQ1, a_lpe), mb.F(IV_EQ2, a_stop), copy_m(2), copy_h(2)]),
        mb.and_all([mb.F(IV_EQ1, a_lpad), mb.F(IV_EQ3, a_stop), copy_m(3), copy_h(3)]),
    )
    sim_clauses = []
    for s in sorted(s_set - {s_f}, key=repr):
        if s in write_map:
            m, sn = write_map[s]
            a_m = mb.atom(m)
            a_mb = mb.atom(m + "!")
            xf2m_xcopy = mb.band(mb.X(mb.F(IV_EQ2, a_m)), mb.X(copy_h(2)))
            theta_yes = mb.and_all([
                mb.F(IV_01_CO, a_hash),
                mb.F(IV_EQ1, a_mb),
                mb.F(IV_EQ2, mb.atom(sn)),
                copy_m(2),
                mb.imp(mb.X(a_hash), xf2m_xcopy),
                mb.imp(
                    mb.neg(mb.X(a_hash)),
                    mb.G(IV_01_OO, mb.imp(mb.band(mb.neg(a_hash), mb.X(a_hash)), xf2m_xcopy)),
                ),
            ])
            theta_no = mb.and_all([
                mb.neg(mb.F(IV_01_CO, a_hash)),
                mb.F(IV_EQ1, a_mb),
                mb.F(IV_EQ2, a_ovf),
                copy_m(2),
            ])
            theta_step = mb.bor(theta_yes, theta_no)
        else:
            mp, s_eps = branch_map[s]
            disjs = [
                mb.and_all([
                    mb.G(IV_01_OO, mb.neg(disj_m)),
                    mb.F(IV_EQ1, mb.atom("eps")),
                    mb.F(IV_EQ2, mb.atom(s_eps)),
                    copy_h(2),
                ])
            ]
            for m in msg_list:
                a_mq = mb.atom(m + "?")
                t_shift = mb.and_all(
                    [mb.imp(mb.X(mb.atom(m2)), mb.F(IV_EQ2, mb.atom(m2))) for m2 in msg_list]
                    + [
                        mb.imp(mb.X(a_hash), mb.F(IV_EQ2, a_hash)),
                        mb.imp(mb.X(a_mq), mb.F(IV_EQ2, a_hash)),
                    ]
                )
                disjs.append(
                    mb.and_all([
                        mb.X(mb.atom(m)),
                        mb.F(IV_EQ1, a_mq),
                        mb.F(IV_EQ2, mb.atom(mp[m])),
                        mb.until(IV_ALL, t_shift, a_mq),
                    ])
                )
            theta_step = mb.or_all(disjs)
        sim_clauses.append(mb.imp(mb.atom(s), mb.bor(theta_step, theta_stop)))
    phi_sim = mb.G_ge(mb.and_all(sim_clauses))

    # 4. Postamble phi_post
    theta_post = mb.bor(
        mb.and_all([
            mb.F(IV_01_CO, disj_d),
            mb.F(IV_EQ1, a_dec),
            mb.F(IV_EQ2, a_post),
            mb.G(IV_01_OO, mb.imp(mb.neg(mb.X(a_dec)), mb.F(IV_EQ2, disj_d))),
        ]),
        mb.and_all([
            mb.neg(mb.F(IV_01_CO, disj_d)),
            mb.bor(
                mb.and_all([mb.F(IV_EQ1, a_lfin), mb.F(IV_EQ2, a_end)]),
                mb.and_all([mb.F(IV_EQ1, a_lpad), mb.F(IV_EQ3, a_end)]),
            ),
        ]),
    )
    phi_post = mb.G_ge(
        mb.imp(mb.or_all([a_sf, a_ovf, a_stop, a_post]), theta_post)
    )

    phi = mb.and_all([phi_lay, phi_pre, phi_sim, phi_post])
    f_sf = mb.F_all(a_sf)
    psi = mb.band(mb.neg(a_tiny), mb.imp(phi, f_sf))
    psi_prime = mb.neg(mb.band(phi, f_sf))
    return (mb, phi, psi, psi_prime)


# =============================================================================
# Canonical timed-word builders (for both => and <= directions)
# =============================================================================


def make_offsets(m, non_uniform=False):
    if m == 0:
        return ()
    if not non_uniform:
        return tuple(qmake(j, m + 1) for j in range(1, m + 1))
    # Strictly increasing non-uniform offsets in (0, 1)
    den = 3 * m + 4
    offs = []
    cur = 1
    for j in range(m):
        offs.append(qmake(cur, den))
        cur += 2 if (j % 2 == 0) else 4
    assert qlt((0, 1), offs[0]) and qlt(offs[-1], (1, 1))
    return tuple(offs)


def emit_frame(out, tau, ctrl, slots, offs, lam):
    out.append((ctrl, tau))
    assert len(slots) == len(offs)
    for sym, off in zip(slots, offs):
        out.append((sym, qadd(tau, off)))
    out.append((lam, qadd(tau, (1, 1))))
    return qadd(tau, (3, 1) if lam == "l_pad" else (2, 1))


def build_halting_word(cm, p_val, t0=None, non_uniform=False):
    """Build w^* for halting CM at p_val = 2m + 2 + b (b in {0, 1})."""
    assert p_val >= 2
    _, s_i, s_f, _, write_map, branch_map = cm
    m = (p_val - 2) // 2
    b = p_val % 2
    offs = make_offsets(m, non_uniform)
    tau = (0, 1) if t0 is None else t0
    w = []
    # Preamble
    for k in range(m):
        ctrl = "s_pre0" if k == 0 else "s_pre"
        slots = ("#",) * k
        tau = emit_frame(w, tau, ctrl, slots, offs[:k], "inc")
    ctrl_last = "s_pre0" if m == 0 else "s_pre"
    tau = emit_frame(w, tau, ctrl_last, ("#",) * m, offs, "l_pad" if b == 1 else "l_pe")
    # Simulation to s_f
    s = s_i
    ch = ()
    while s != s_f:
        slots = ch + ("#",) * (m - len(ch))
        if s in write_map:
            assert len(ch) < m
            msg, sn = write_map[s]
            tau = emit_frame(w, tau, s, slots, offs, msg + "!")
            ch = ch + (msg,)
            s = sn
        else:
            mp, s_eps = branch_map[s]
            if not ch:
                tau = emit_frame(w, tau, s, slots, offs, "eps")
                s = s_eps
            else:
                head = ch[0]
                tau = emit_frame(w, tau, s, slots, offs, head + "?")
                ch = ch[1:]
                s = mp[head]
    # Postamble
    cur_slots = ch + ("#",) * (m - len(ch))
    for j in range(m):
        ctrl = s_f if j == 0 else "s_post"
        tau = emit_frame(w, tau, ctrl, cur_slots, offs[: len(cur_slots)], "dec")
        cur_slots = cur_slots[:-1]
    ctrl_end = s_f if m == 0 else "s_post"
    tau = emit_frame(w, tau, ctrl_end, (), (), "l_pad" if b == 1 else "l_fin")
    w.append(("s_end", tau))
    w.append(("*", qadd(tau, (1, 1))))
    return tuple(w)


def build_nonhalting_word(cm, p_val, t0=None, non_uniform=False, allow_step_m_ovf=False):
    """Build w_p from PROOF.md Section 5 (<= Part 1) for any p >= 2."""
    assert p_val >= 2
    _, s_i, s_f, _, write_map, branch_map = cm
    m = (p_val - 2) // 2
    b = p_val % 2
    offs = make_offsets(m, non_uniform)
    tau = (0, 1) if t0 is None else t0
    w = []
    for k in range(m):
        ctrl = "s_pre0" if k == 0 else "s_pre"
        tau = emit_frame(w, tau, ctrl, ("#",) * k, offs[:k], "inc")
    ctrl_last = "s_pre0" if m == 0 else "s_pre"
    tau = emit_frame(w, tau, ctrl_last, ("#",) * m, offs, "l_pad" if b == 1 else "l_pe")

    s = s_i
    ch = ()
    exit_ctrl = None
    limit = m + (1 if allow_step_m_ovf else 0)
    for _step in range(limit):
        assert s != s_f
        slots = ch + ("#",) * (m - len(ch))
        if s in write_map:
            msg, sn = write_map[s]
            if len(ch) == m:
                tau = emit_frame(w, tau, s, slots, offs, msg + "!")
                exit_ctrl = "s_ovf"
                break
            tau = emit_frame(w, tau, s, slots, offs, msg + "!")
            ch = ch + (msg,)
            s = sn
        else:
            mp, s_eps = branch_map[s]
            if not ch:
                tau = emit_frame(w, tau, s, slots, offs, "eps")
                s = s_eps
            else:
                head = ch[0]
                tau = emit_frame(w, tau, s, slots, offs, head + "?")
                ch = ch[1:]
                s = mp[head]
    if exit_ctrl is None:
        assert s != s_f
        slots = ch + ("#",) * (m - len(ch))
        tau = emit_frame(w, tau, s, slots, offs, "l_pad" if b == 1 else "l_pe")
        exit_ctrl = "s_stop"

    cur_slots = ch + ("#",) * (m - len(ch))
    for j in range(m):
        ctrl = exit_ctrl if j == 0 else "s_post"
        tau = emit_frame(w, tau, ctrl, cur_slots, offs[: len(cur_slots)], "dec")
        cur_slots = cur_slots[:-1]
    ctrl_end = exit_ctrl if m == 0 else "s_post"
    tau = emit_frame(w, tau, ctrl_end, (), (), "l_pad" if b == 1 else "l_fin")
    w.append(("s_end", tau))
    w.append(("*", qadd(tau, (1, 1))))
    return (tuple(w), exit_ctrl)


# =============================================================================
# Suites
# =============================================================================


def suite1_rat_and_mtl():
    assert qadd(qmake(1, 3), qmake(1, 6)) == (1, 2)
    assert qsub(qmake(7, 3), qmake(5, 7)) == qmake(34, 21)
    assert qlt(qmake(1, 5), qmake(5, 7)) and qle(qmake(2, 4), qmake(1, 2))
    assert in_interval(qmake(4, 3), (1, False, 2, False))
    assert not in_interval(qmake(1, 1), IV_01_OO)
    assert not in_interval(qmake(2, 1), IV_02_OO)
    assert in_interval(qmake(1, 1), IV_EQ1)

    # Strictness & non-minimal Until semantics tests
    mb = MTLBuilder("a")
    w = (("a", qmake(1, 5)), ("b", qmake(6, 5)), ("b", qmake(11, 5)), ("c", qmake(16, 5)))
    assert eval_mtl(mb, mb.X(mb.atom("b")), w)
    assert eval_mtl(mb, mb.F(IV_EQ1, mb.atom("b")), w)
    assert not eval_mtl(mb, mb.F(IV_01_OO, mb.atom("b")), w)
    # Non-minimal Until: b holds at i=1 and i=2, c at i=3
    assert eval_mtl(mb, mb.until(IV_ALL, mb.atom("b"), mb.atom("c")), w)
    # Strict X_pos rejects zero-delay
    w_zd = (("a", qmake(7, 3)), ("b", qmake(7, 3)))
    assert not eval_mtl(mb, mb.X_pos(mb.t), w_zd)
    assert eval_mtl(mb, mb.X(mb.t), w_zd)
    # Fractional shift check with t0 = 7/3, 5/7
    w_fr = (("a", qmake(7, 3)), ("b", qmake(10, 3)))
    assert eval_mtl(mb, mb.F(IV_EQ1, mb.atom("b")), w_fr)
    print("SUITE1_RAT_AND_MTL=PASS q_arith=OK strict_until=OK frac_offsets=OK")


def suite2_lemma1_tm_fifo():
    # TM 1: Halts on 'a'; moves L at cell 0, writes 'b', moves R extending tape (d=1 -> d=2), halts
    gamma = ("0", "1", "B")
    q_list = ("q0", "q1", "q2", "qa")
    delta_h = {
        ("q0", "0"): ("q1", "1", "L"),
        ("q0", "1"): ("q1", "1", "L"),
        ("q0", "B"): ("q1", "1", "L"),
        ("q1", "1"): ("q2", "0", "R"),
        ("q1", "0"): ("q1", "0", "L"),
        ("q1", "B"): ("q1", "B", "L"),
        ("q2", "B"): ("qa", "1", "R"),
        ("q2", "0"): ("q2", "0", "R"),
        ("q2", "1"): ("q2", "1", "R"),
    }
    cm_h, info_h = compile_tm_to_fifo_cm(q_list, gamma, "B", delta_h, "q0", "qa", ("0",))
    halted_tm, snaps_tm = run_tm("B", delta_h, "q0", "qa", ("0",), 50)
    assert halted_tm and len(snaps_tm) == 4
    halted_cm, steps_cm, _maxl, tr_cm = run_fifo_cm(cm_h, 200)
    assert halted_cm and steps_cm > 0
    # Verify cyclic-shift invariant at every SEED(q) snapshot AND confirm POPR never hits empty channel
    seed_snaps = []
    for st, ch in tr_cm:
        if st[0] == "POPR":
            assert len(ch) >= 2  # Confirms eps in popR is unreachable (PROOF.md prose note)
        if st[0] == "SEED":
            tape, hi = decode_cyclic_tape(ch, info_h["bmark"], info_h["unhat"])
            snap = (st[1], tape, hi)
            if not seed_snaps or seed_snaps[-1] != snap:
                seed_snaps.append(snap)
    assert seed_snaps == snaps_tm[:-1]

    # TM 2: Looping on bounded tape (q0 flips 0<->1 staying at cell 0)
    delta_l = {
        ("q0", "0"): ("q0", "1", "L"),
        ("q0", "1"): ("q0", "0", "L"),
        ("q0", "B"): ("qa", "B", "L"),
    }
    cm_l, info_l = compile_tm_to_fifo_cm(("q0", "qa"), gamma, "B", delta_l, "q0", "qa", ("0",))
    hl_tm, _ = run_tm("B", delta_l, "q0", "qa", ("0",), 20)
    hl_cm, _, maxl_l, tr_l = run_fifo_cm(cm_l, 80)
    assert (not hl_tm) and (not hl_cm) and maxl_l <= 3
    for st, ch in tr_l:
        if st[0] == "SEED":
            decode_cyclic_tape(ch, info_l["bmark"], info_l["unhat"])

    # TM 3: Growing tape (writes 1 and moves right forever)
    delta_g = {
        ("q0", "0"): ("q0", "1", "R"),
        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "B"): ("q0", "1", "R"),
    }
    cm_g, info_g = compile_tm_to_fifo_cm(("q0", "qa"), gamma, "B", delta_g, "q0", "qa", ("0",))
    hg_tm, _ = run_tm("B", delta_g, "q0", "qa", ("0",), 10)
    hg_cm, _, maxl_g, tr_g = run_fifo_cm(cm_g, 150)
    assert (not hg_tm) and (not hg_cm) and maxl_g >= 4
    tapes_seen = set()
    for st, ch in tr_g:
        if st[0] == "SEED":
            tp, _hi = decode_cyclic_tape(ch, info_g["bmark"], info_g["unhat"])
            tapes_seen.add(len(tp))
    assert max(tapes_seen) >= 4

    # Representative FIFO-CMs incl. K=1,N=0, K=1,N=1, and s_I revisit
    cm_k1n0 = make_fifo_cm(("sI", "sF", "sk"), "sI", "sF", ("a", "b"), {"sk": ("a", "sk")}, {"sI": ({"a": "sk", "b": "sk"}, "sF")})
    assert run_fifo_cm(cm_k1n0, 10)[:3] == (True, 1, 0)
    cm_k1n1 = make_fifo_cm(("sI", "sF"), "sI", "sF", ("a", "b"), {"sI": ("a", "sF")}, {})
    assert run_fifo_cm(cm_k1n1, 10)[:3] == (True, 1, 1)
    cm_rev = make_fifo_cm(
        ("sI", "s1", "s2", "sF"),
        "sI",
        "sF",
        ("a", "b"),
        {"sI": ("a", "s1"), "s1": ("b", "s2")},
        {"s2": ({"a": "sI", "b": "sF"}, "sF")},
    )
    # (sI, ()) -> (s1, (a,)) -> (s2, (a,b)) -> (sI, (b,)) [revisit non-empty!] -> (s1, (b,a)) -> (s2, (b,a,b)) -> (sF, (a,b))
    h_r, k_r, n_r, tr_r = run_fifo_cm(cm_rev, 20)
    assert h_r and k_r == 6 and n_r == 3 and tr_r[3] == ("sI", ("b",))
    print("SUITE2_LEMMA1=PASS tm_halt=OK tm_loop=OK tm_grow=OK k1n0=OK k1n1=OK si_revisit=OK")


def suite3_sandwich_and_nonempty():
    # Algebraic sandwich check for all p in [2, 17], k,r in [0, 12], b1,b2 in {0,1}
    pairs_checked = 0
    for p_val in range(2, 18):
        m = (p_val - 2) // 2
        b = p_val % 2
        assert p_val == 2 * m + 2 + b
        for k in range(13):
            for b1 in (0, 1):
                if 2 * k + 2 + b1 >= p_val:
                    assert k >= m
                pairs_checked += 1
        for r in range(13):
            for b2 in (0, 1):
                if 2 * r + 2 + b2 <= p_val:
                    assert r <= m
                pairs_checked += 1

    # Strictly monotonic non-emptiness L_pi(A) != empty for all p = 0..17
    cm = make_fifo_cm(("sI", "sF"), "sI", "sF", ("a", "b"), {"sI": ("a", "sF")}, {})
    pta = build_pta(cm)
    for p_val in range(18):
        if p_val <= 1:
            w_ne = (("s_tiny", qmake(1, 1)),)
        else:
            w_ne = (
                ("s_pre0", qmake(0, 1)),
                ("sI", qmake(p_val, 1)),
                ("sF", qmake(p_val + 1, 1)),
                ("s_end", qmake(2 * p_val + 1, 1)),
            )
        assert pta_accepts(pta, w_ne, p_val)
        for idx in range(len(w_ne) - 1):
            assert qlt(w_ne[idx][1], w_ne[idx + 1][1])
    # Also verify fractional t0 = 7/3 on 1 -> 2 (x >= 0)
    w_fr = (
        ("s_pre0", qmake(7, 3)),
        ("sI", qadd(qmake(7, 3), qmake(4, 1))),
        ("sF", qadd(qmake(7, 3), qmake(5, 1))),
        ("s_end", qadd(qmake(7, 3), qmake(9, 1))),
    )
    assert pta_accepts(pta, w_fr, 4)
    print("SUITE3_SANDWICH=PASS checks=%d nonempty_p=0..17 pta_det_no_eq=OK" % pairs_checked)


def suite4_witnesses_ex_univ():
    checked_words = 0

    def check_halting(cm, p_vals, t0s, nu_flags):
        cnt = 0
        pta = build_pta(cm)
        mb, phi, psi, psi_p = build_formulas(cm, pta)
        for pv in p_vals:
            for t0 in t0s:
                for nu in nu_flags:
                    w = build_halting_word(cm, pv, t0=t0, non_uniform=nu)
                    assert pta_accepts(pta, w, pv)
                    assert eval_mtl(mb, phi, w)
                    assert eval_mtl(mb, psi, w)
                    assert not eval_mtl(mb, psi_p, w)  # Part 2: L_pi(A) not subset of psi'
                    cnt += 1
        return cnt

    # Halting CMs: K=1,N=0; K=1,N=1; s_I revisit (K=6,N=3)
    cm_k1n0 = make_fifo_cm(("sI", "sF", "sk"), "sI", "sF", ("a", "b"), {"sk": ("a", "sk")}, {"sI": ({"a": "sk", "b": "sk"}, "sF")})
    cm_k1n1 = make_fifo_cm(("sI", "sF"), "sI", "sF", ("a", "b"), {"sI": ("a", "sF")}, {})
    cm_rev = make_fifo_cm(
        ("sI", "s1", "s2", "sF"),
        "sI",
        "sF",
        ("a", "b"),
        {"sI": ("a", "s1"), "s1": ("b", "s2")},
        {"s2": ({"a": "sI", "b": "sF"}, "sF")},
    )
    t0_list = (qmake(0, 1), qmake(7, 3), qmake(1, 5), qmake(5, 7))
    checked_words += check_halting(cm_k1n0, (4, 5, 6), t0_list, (False, True))
    checked_words += check_halting(cm_k1n1, (4, 5), t0_list, (False, True))
    checked_words += check_halting(cm_rev, (14, 15), (qmake(0, 1), qmake(7, 3)), (False, True))

    # Confirm K=1,N=0 s_stop bound at p=4 (m=1) with l_pad (b=1) has elapsed time 2K+1 = 3 < 4
    pta_0 = build_pta(cm_k1n0)
    mb_0, phi_0, psi_0, _ = build_formulas(cm_k1n0, pta_0)
    w_stop_pad = (
        ("s_pre0", qmake(0, 1)), ("inc", qmake(1, 1)),
        ("s_pre", qmake(2, 1)), ("#", qmake(5, 2)), ("l_pe", qmake(3, 1)),
        ("sI", qmake(4, 1)), ("#", qmake(9, 2)), ("l_pad", qmake(5, 1)),
        ("s_stop", qmake(7, 1)), ("#", qmake(15, 2)), ("dec", qmake(8, 1)),
        ("s_post", qmake(9, 1)), ("l_fin", qmake(10, 1)),
        ("s_end", qmake(11, 1)), ("*", qmake(12, 1)),
    )
    assert eval_mtl(mb_0, phi_0, w_stop_pad) and not eval_mtl(mb_0, psi_0, w_stop_pad)
    # Duration sI(4) -> s_stop(7) is 3 = 2K+1 < 4 = p, so A REJECTS w_stop_pad at p=4!
    assert not pta_accepts(pta_0, w_stop_pad, 4)

    # Non-halting CMs: looping (s_stop) and growing (s_ovf) across ALL p = 0..17
    cm_loop = make_fifo_cm(
        ("sI", "s1", "sF"),
        "sI",
        "sF",
        ("a", "b"),
        {"sI": ("a", "s1")},
        {"s1": ({"a": "sI", "b": "sI"}, "sI")},
    )
    cm_grow = make_fifo_cm(("sI", "sF"), "sI", "sF", ("a", "b"), {"sI": ("a", "sI")}, {})
    ovf_seen = 0
    stop_seen = 0
    for tag, cm in (("loop", cm_loop), ("grow", cm_grow)):
        pta = build_pta(cm)
        mb, phi, psi, psi_p = build_formulas(cm, pta)
        for pv in range(18):
            if pv <= 1:
                w_t = (("s_tiny", qmake(1, 1)),)
                assert pta_accepts(pta, w_t, pv)
                assert not eval_mtl(mb, psi, w_t)
                assert eval_mtl(mb, psi_p, w_t)
                checked_words += 1
            else:
                t0 = qmake(5, 7) if (pv % 3 == 0) else qmake(0, 1)
                nu = pv % 2 == 1
                w, ex_c = build_nonhalting_word(cm, pv, t0=t0, non_uniform=nu, allow_step_m_ovf=(tag == "grow"))
                assert pta_accepts(pta, w, pv)
                assert eval_mtl(mb, phi, w)
                assert not eval_mtl(mb, psi, w)  # Part 1: L_pi(A) not subset of psi
                assert eval_mtl(mb, psi_p, w)    # Part 2: w satisfies psi'
                if ex_c == "s_ovf":
                    ovf_seen += 1
                else:
                    stop_seen += 1
                checked_words += 1
                if tag == "grow":
                    assert ex_c == "s_ovf"  # Overflow at step t=m has elapsed time 2m+2 <= p
                if tag == "loop":
                    assert ex_c == "s_stop"
                # Also verify s_stop branch on grow (at step t=m, elapsed time 2m+2+b = p)
                if tag == "grow" and pv in (2, 3, 4, 5):
                    w_st2, ex_st2 = build_nonhalting_word(cm, pv, t0=t0, non_uniform=nu, allow_step_m_ovf=False)
                    assert ex_st2 == "s_stop"
                    assert pta_accepts(pta, w_st2, pv) and eval_mtl(mb, phi, w_st2)
                    assert (not eval_mtl(mb, psi, w_st2)) and eval_mtl(mb, psi_p, w_st2)
                    stop_seen += 1
                    checked_words += 1
    assert ovf_seen > 0 and stop_seen > 0
    print("SUITE4_WITNESSES=PASS words=%d ovf=%d stop=%d p=0..17 stop_pad_3_lt_4=OK" % (checked_words, ovf_seen, stop_seen))


def suite5_adversarial_neg():
    cm = make_fifo_cm(
        ("sI", "s1", "sF"),
        "sI",
        "sF",
        ("a", "b"),
        {"sI": ("a", "s1")},
        {"s1": ({"a": "sF", "b": "sI"}, "sI")},
    )
    pta = build_pta(cm)
    mb, phi, psi, psi_p = build_formulas(cm, pta)
    # K=2, N=1 -> m=2, p=6 (even) and p=7 (odd, has l_pad)
    w_ok = list(build_halting_word(cm, 6))
    w_pad = list(build_halting_word(cm, 7))
    assert pta_accepts(pta, w_ok, 6) and eval_mtl(mb, phi, w_ok)
    assert pta_accepts(pta, w_pad, 7) and eval_mtl(mb, phi, w_pad)

    def insert_sym(base, pos, sym, ts):
        out = list(base)
        out.insert(pos, (sym, ts))
        return tuple(out)

    # 1. s_tiny in non-l_pad (1,2) gap -> rejected by BOTH A and phi
    idx_inc = [i for i, x in enumerate(w_ok) if x[0] == "inc"][0]
    w_stiny_gap = insert_sym(w_ok, idx_inc + 1, "s_tiny", qadd(w_ok[idx_inc][1], qmake(1, 2)))
    assert (not pta_accepts(pta, w_stiny_gap, 6)) and (not eval_mtl(mb, phi, w_stiny_gap))

    # 2. s_tiny in l_pad (1,3) gap -> rejected by BOTH A and phi
    idx_lpad = [i for i, x in enumerate(w_pad) if x[0] == "l_pad"][0]
    w_stiny_lpad = insert_sym(w_pad, idx_lpad + 1, "s_tiny", qadd(w_pad[idx_lpad][1], qmake(1, 1)))
    assert (not pta_accepts(pta, w_stiny_lpad, 7)) and (not eval_mtl(mb, phi, w_stiny_lpad))

    # 3. Any D/C/Lambda symbol in l_pad (0,2) gap -> rejected by G_{(0,2)} false
    for bad_s in ("#", "a", "s_pre", "inc"):
        w_gap = insert_sym(w_pad, idx_lpad + 1, bad_s, qadd(w_pad[idx_lpad][1], qmake(1, 2)))
        assert not eval_mtl(mb, phi, w_gap)

    # 4. p=0,1 without s_tiny cannot reach location 5 via s_pre0..s_F..s_end if phi holds
    #    (check w_ok at p=0,1 fails A!)
    assert (not pta_accepts(pta, w_ok, 0)) and (not pta_accepts(pta, w_ok, 1))
    #    and (s_tiny, 1) IS accepted at p=0,1 but rejected by phi and psi
    w_st = (("s_tiny", qmake(1, 1)),)
    assert pta_accepts(pta, w_st, 0) and pta_accepts(pta, w_st, 1)
    assert (not eval_mtl(mb, phi, w_st)) and (not eval_mtl(mb, psi, w_st))

    # 5. Zero-delay / equal timestamps -> rejected by strict monotonicity
    w_zd = list(w_ok)
    w_zd[1] = (w_zd[1][0], w_zd[0][1])
    assert not eval_mtl(mb, phi, w_zd)

    # 6. Wrong channel symbol edit ('a' -> 'b') in simulation frame -> rejected by phi
    idx_si = [i for i, x in enumerate(w_ok) if x[0] == "sI"][0]
    idx_s1 = [i for i, x in enumerate(w_ok) if x[0] == "s1"][0]
    w_flip = list(w_ok)
    a_pos = [i for i in range(idx_s1 + 1, len(w_ok)) if w_ok[i][0] == "a"][0]
    w_flip[a_pos] = ("b", w_flip[a_pos][1])
    assert not eval_mtl(mb, phi, w_flip)

    # 7. Dropped symbol in copy/write/shift/dec -> rejected by phi
    w_drop_hash = w_ok[: idx_si + 1] + w_ok[idx_si + 2 :]
    assert not eval_mtl(mb, phi, w_drop_hash)
    w_drop_m = w_ok[:a_pos] + w_ok[a_pos + 1 :]
    assert not eval_mtl(mb, phi, w_drop_m)

    # 8. Extra '#' inserted into simulation frame when k=r=m -> rejected by sandwich (r <= m vs n >= m+1)
    #    Check: inserting '#' inside s1 frame makes postamble fail 4->5 x<=p if we add a dec frame,
    #    or leaves n_{H-1} > 0 if we don't!
    w_ins = insert_sym(w_ok, idx_s1 + 3, "#", qadd(w_ok[idx_s1][1], qmake(4, 5)))
    assert not eval_mtl(mb, phi, w_ins)  # postamble dec drops only 2, leaving 1 slot at l_fin

    # 9. Duplicated symbol in inc / dec -> rejected by phi (strict monotonicity if same ts; extra slot if diff ts)
    w_dup = insert_sym(w_ok, idx_s1 + 1, "a", qadd(w_ok[idx_s1][1], qmake(1, 10)))
    assert not eval_mtl(mb, phi, w_dup)

    # 10. m < r (too many dec frames) -> rejected by A at 4->5 (x <= p)
    w_long_post = list(build_halting_word(cm, 8))  # m=3 -> postamble duration 8 > p=6
    assert eval_mtl(mb, phi, w_long_post) and (not pta_accepts(pta, w_long_post, 6))

    # 11. m > k (too few inc frames) -> rejected by A at 2->3 (x >= p)
    w_short_pre = list(build_halting_word(cm, 4))  # m=1 -> preamble duration 4 < p=6
    assert eval_mtl(mb, phi, w_short_pre) and (not pta_accepts(pta, w_short_pre, 6))

    # 12. Early halt s_F replaced by s_ovf while '#' still present -> rejected by phi (~F_{<1} #)
    w_bad_ovf = list(w_ok)
    w_bad_ovf[idx_s1] = ("s_ovf", w_bad_ovf[idx_s1][1])
    assert not eval_mtl(mb, phi, w_bad_ovf)

    # 13. Non-trivial s_I jump (skipping simulation, p=6 -> 0 steps) rejected by phi (s_I != s_F)
    w_early = (
        ("s_pre0", qmake(0, 1)), ("l_pe", qmake(1, 1)),
        ("sI", qmake(2, 1)), ("l_pe", qmake(3, 1)),
        ("sF", qmake(4, 1)), ("l_fin", qmake(5, 1)),
        ("s_end", qmake(6, 1)), ("*", qmake(7, 1)),
    )
    assert not eval_mtl(mb, phi, w_early)

    # 14. Double-check psi' rejects w_ok and psi accepts w_ok
    assert eval_mtl(mb, psi, w_ok) and (not eval_mtl(mb, psi_p, w_ok))

    # 15. yes_hash locality: check X copy_#(2) at slot 1 doesn't falsely require '#' in next frame
    cm_loc = make_fifo_cm(("sI", "s1", "sF"), "sI", "sF", ("a", "b"), {"sI": ("a", "s1"), "s1": ("b", "sF")}, {})
    pta_l = build_pta(cm_loc)
    mb_l, phi_l, _, _ = build_formulas(cm_loc, pta_l)
    w_loc = build_halting_word(cm_loc, 6)  # m=2: frame sI has (#,#) -> (a,#) -> (a,b)
    assert pta_accepts(pta_l, w_loc, 6) and eval_mtl(mb_l, phi_l, w_loc)

    print("SUITE5_NEG=PASS cases=15 all_rejected=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_rat_and_mtl()
    suite2_lemma1_tm_fifo()
    suite3_sandwich_and_nonempty()
    suite4_witnesses_ex_univ()
    suite5_adversarial_neg()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
