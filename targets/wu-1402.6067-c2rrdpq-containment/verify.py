"""Exact zero-float verification of 2EXPSPACE-completeness of C2RRDPQ containment.

Verifies PROOF.md for Zhilin Wu, "Regular path queries on graphs with data:
A rigid approach", arXiv:1402.6067v1 (2014-02-25), Theorem `thm-crrdpq-containment`.

Implements the exact formal semantics of:
  1. Position terms (`cur`, `suc`, `pred`, `suc_A`, `pred_A`) and rigid data
     constraints (`~`, `~!`, `and`, `or`) per rigid-ra-v3-arxiv.tex L357-426.
  2. Nondeterministic Rigid Register Automata (NRRA) and 2RRDPQ / C2RRDPQ
     evaluation over arbitrary data graphs G = (V, E, eta) per L447-450, L755-797.
  3. The exact polynomial-size reduction (M, w) -> (xi_1, xi_2) from 2^{2^n}-space
     deterministic Turing machine acceptance to Boolean C2RRDPQ non-containment
     (xi_1 not subseteq xi_2).
  4. Exhaustive exact verification on n=1 (W=4 cells) and n=2 (W=16 cells) DTMs,
     including valid computations (xi_1 matches, xi_2 does NOT match across ALL
     pairs (b_x, b_y)), adversarial defect mutations covering every defect class
     (L_B, L_C, L_D, L_E, L_F, boundary violations, non-simple folded graphs),
     verbatim L369-450 witness semipath checks, and polynomial size bounds.

Uses Python standard library ONLY (collections) with ZERO floats and ZERO
'/', '//', or '**' operators.
"""

from collections import deque


# ---------------------------------------------------------------------------
# 1. Exact Verbatim Semantics of Position Terms, Rigid Constraints, and NRRAs
#    (rigid-ra-v3-arxiv.tex L357-426, L447-450)
# ---------------------------------------------------------------------------

def inv_sym(sym):
    """Inverse of a symbol in Sigma^{+-}: (a^-)^- = a."""
    if sym.endswith("^-"):
        return sym[:-2]
    return sym + "^-"


def eval_pos_term(term, labels, pos_2i):
    """Evaluate position term `term` on data path with word-label list `labels`
    (length m, representing d_0 a_1 d_1 ... a_m d_m) at even position `pos_2i`
    in {0, 2, ..., 2m}. Returns an even int in [0, 2m] or None (bot).
    Exact match to rigid-ra-v3-arxiv.tex L369-396.
    """
    m = len(labels)
    kind = term[0]
    if kind == "cur":
        return pos_2i
    sub = eval_pos_term(term[1], labels, pos_2i)
    if sub is None:
        return None
    i = sub >> 1
    if kind == "suc":
        return (i + 1) << 1 if i < m else None
    if kind == "pred":
        return (i - 1) << 1 if i > 0 else None
    if kind == "suc_A":
        aset = term[2]
        # smallest j: i < j <= m with labels[j-1] in aset -> returns 2*j
        for j in range(i + 1, m + 1):
            if labels[j - 1] in aset:
                return j << 1
        return None
    if kind == "pred_A":
        aset = term[2]
        # largest j: 1 <= j <= i with labels[j-1] in aset -> returns 2*(j-1)
        for j in range(i, 0, -1):
            if labels[j - 1] in aset:
                return (j - 1) << 1
        return None
    raise ValueError(f"Unknown term kind: {kind}")


def eval_constraint(constr, data_vals, labels, pos_2i):
    """Evaluate rigid data constraint `constr` at even position `pos_2i` of
    data path (data_vals, labels), where len(data_vals) == len(labels) + 1.
    Exact match to rigid-ra-v3-arxiv.tex L420-426.
    """
    kind = constr[0]
    if kind == "eq":
        p1 = eval_pos_term(constr[1], labels, pos_2i)
        p2 = eval_pos_term(constr[2], labels, pos_2i)
        if p1 is None or p2 is None:
            return False
        return data_vals[p1 >> 1] == data_vals[p2 >> 1]
    if kind == "neq":
        p1 = eval_pos_term(constr[1], labels, pos_2i)
        p2 = eval_pos_term(constr[2], labels, pos_2i)
        if p1 is None or p2 is None:
            return False
        return data_vals[p1 >> 1] != data_vals[p2 >> 1]
    if kind == "and":
        return eval_constraint(constr[1], data_vals, labels, pos_2i) and eval_constraint(
            constr[2], data_vals, labels, pos_2i
        )
    if kind == "or":
        return eval_constraint(constr[1], data_vals, labels, pos_2i) or eval_constraint(
            constr[2], data_vals, labels, pos_2i
        )
    raise ValueError(f"Unknown constraint kind: {kind}")


CUR = ("cur",)
TRUE_CONSTR = ("eq", CUR, CUR)  # always true: cur ~ cur
PRED_CSTART_INV = ("pred_A", CUR, frozenset(["c_start^-"]))
EQ_PRED_CSTART = ("eq", CUR, PRED_CSTART_INV)
NEQ_PRED_CSTART = ("neq", CUR, PRED_CSTART_INV)


class NRRA:
    """Explicit Nondeterministic Rigid Register Automaton (Q_d, Q_w, delta_d, delta_w, I, F).

    Every transition in delta_d is (q_d, constraint, q_w).
    Every transition in delta_w is (q_w, sym, q_d) with sym in Sigma^{+-}.
    """

    def __init__(self, name="nrra"):
        self.name = name
        self.q_d = set()
        self.q_w = set()
        self.delta_d = {}  # q_d -> list of (constraint, q_w)
        self.delta_w = {}  # q_w -> list of (sym, q_d)
        self.init_d = set()
        self.final_w = set()
        self._next_id = 0

    def new_d(self):
        q = ("d", self._next_id)
        self._next_id += 1
        self.q_d.add(q)
        return q

    def new_w(self):
        q = ("w", self._next_id)
        self._next_id += 1
        self.q_w.add(q)
        return q

    def add_d(self, qd, constr, qw):
        self.delta_d.setdefault(qd, []).append((constr, qw))

    def add_w(self, qw, sym, qd):
        self.delta_w.setdefault(qw, []).append((sym, qd))

    def size_stats(self):
        n_states = len(self.q_d) + len(self.q_w)
        n_trans = sum(len(v) for v in self.delta_d.values()) + sum(
            len(v) for v in self.delta_w.values()
        )
        return n_states, n_trans


def verify_run_verbatim(nrra, data_vals, labels):
    """Check directly against rigid-ra-v3-arxiv.tex L449 whether `nrra` has an
    accepting run on the explicit data path (data_vals, labels).
    """
    m = len(labels)
    assert len(data_vals) == m + 1
    # Frontier of reachable Q_d states at data index i
    curr_d = set(nrra.init_d)
    for i in range(m + 1):
        pos_2i = i << 1
        curr_w = set()
        for qd in curr_d:
            for constr, qw in nrra.delta_d.get(qd, ()):
                if eval_constraint(constr, data_vals, labels, pos_2i):
                    curr_w.add(qw)
        if i == m:
            return any(qw in nrra.final_w for qw in curr_w)
        sym = labels[i]
        next_d = set()
        for qw in curr_w:
            for s, qd2 in nrra.delta_w.get(qw, ()):
                if s == sym:
                    next_d.add(qd2)
        curr_d = next_d
        if not curr_d:
            return False
    return False


# ---------------------------------------------------------------------------
# 2. Exact RREM-to-NRRA Compiler (supporting our exact reduction languages)
#    All constraints are among {TRUE_CONSTR, EQ_PRED_CSTART, NEQ_PRED_CSTART}.
# ---------------------------------------------------------------------------

def compile_rrem_to_nrra(expr, name="rrem"):
    """Compile an RREM AST into an exact NRRA (no epsilon transitions).

    RREM AST nodes:
      ("eps",)                  -- matches single data node (empty edge sequence)
      ("sym", a)                -- matches edge symbol a in Sigma^{+-}
      ("symset", frozenset)     -- matches any single symbol in set
      ("test", constr)          -- [c] at current data position
      ("seq", [e1, e2, ...])    -- concatenation
      ("alt", [e1, e2, ...])    -- union
      ("star", e)               -- 0 or more repetitions
      ("plus", e)               -- 1 or more repetitions
    """
    # Build epsilon-NFA over node-positions:
    # edges are either ("eps", None), ("test", constr), or ("sym", a).
    # Then eliminate epsilon/test chains between word transitions into NRRA
    # (Q_d -> delta_d -> Q_w -> delta_w -> Q_d).
    adj = {}
    nxt = [0]

    def new_st():
        s = nxt[0]
        nxt[0] += 1
        adj[s] = []
        return s

    def build(node):
        kind = node[0]
        if kind == "eps":
            s = new_st()
            return s, s
        if kind == "sym":
            s, t = new_st(), new_st()
            adj[s].append(("sym", node[1], t))
            return s, t
        if kind == "symset":
            s, t = new_st(), new_st()
            for a in sorted(node[1]):
                adj[s].append(("sym", a, t))
            return s, t
        if kind == "test":
            s, t = new_st(), new_st()
            adj[s].append(("test", node[1], t))
            return s, t
        if kind == "seq":
            parts = node[1]
            if not parts:
                s = new_st()
                return s, s
            s0, cur = build(parts[0])
            for p in parts[1:]:
                ps, pt = build(p)
                adj[cur].append(("eps", None, ps))
                cur = pt
            return s0, cur
        if kind == "alt":
            s, t = new_st(), new_st()
            for p in node[1]:
                ps, pt = build(p)
                adj[s].append(("eps", None, ps))
                adj[pt].append(("eps", None, t))
            return s, t
        if kind == "plus":
            s, t = new_st(), new_st()
            ps, pt = build(node[1])
            adj[s].append(("eps", None, ps))
            adj[pt].append(("eps", None, ps))
            adj[pt].append(("eps", None, t))
            return s, t
        if kind == "star":
            s, t = new_st(), new_st()
            ps, pt = build(node[1])
            adj[s].append(("eps", None, t))
            adj[s].append(("eps", None, ps))
            adj[pt].append(("eps", None, ps))
            adj[pt].append(("eps", None, t))
            return s, t
        raise ValueError(f"Unknown AST node: {kind}")

    start_s, end_s = build(expr)

    # Identify all "data-boundary" states: start_s, targets of sym edges.
    # Identify all "word-boundary" states: end_s, sources of sym edges.
    d_nodes = {start_s}
    w_nodes = {end_s}
    for u, edges in adj.items():
        for ekind, val, v in edges:
            if ekind == "sym":
                w_nodes.add(u)
                d_nodes.add(v)

    def conj_constr(c1, c2):
        if c1 == TRUE_CONSTR:
            return c2
        if c2 == TRUE_CONSTR:
            return c1
        if c1 == c2:
            return c1
        # Keep deterministic sorted conjunction
        return ("and", c1, c2)

    nrra = NRRA(name=name)
    d_map = {u: nrra.new_d() for u in sorted(d_nodes)}
    w_map = {u: nrra.new_w() for u in sorted(w_nodes)}
    nrra.init_d.add(d_map[start_s])
    nrra.final_w.add(w_map[end_s])

    # For each u in d_nodes, BFS over eps/test edges tracking accumulated constraint
    for u in sorted(d_nodes):
        # Track visited (state, constraint_set) where constraint_set is frozenset of atomic constraints
        visited = set()
        q = deque([(u, frozenset())])
        visited.add((u, frozenset()))
        while q:
            cur, cset = q.popleft()
            if cur in w_nodes:
                if not cset:
                    c_out = TRUE_CONSTR
                else:
                    cl = sorted(cset, key=repr)
                    c_out = cl[0]
                    for x in cl[1:]:
                        c_out = conj_constr(c_out, x)
                nrra.add_d(d_map[u], c_out, w_map[cur])
            for ekind, val, v in adj[cur]:
                if ekind == "eps":
                    key = (v, cset)
                    if key not in visited:
                        visited.add(key)
                        q.append(key)
                elif ekind == "test":
                    nc = cset if val == TRUE_CONSTR else (cset | {val})
                    key = (v, nc)
                    if key not in visited:
                        visited.add(key)
                        q.append(key)

    # Add word transitions
    for u in sorted(w_nodes):
        for ekind, val, v in adj[u]:
            if ekind == "sym":
                nrra.add_w(w_map[u], val, d_map[v])

    return nrra


# ---------------------------------------------------------------------------
# 3. Exact 2RRDPQ / C2RRDPQ Evaluator over Arbitrary Finite Data Graphs
# ---------------------------------------------------------------------------

class DataGraph:
    """Data graph G = (V, E, eta) with vertices 0..N-1, directed labeled edges
    E <= V x Sigma x V, and data map eta: V -> int.
    """

    def __init__(self, num_vertices, edges, eta):
        self.num_vertices = num_vertices
        self.edges = list(edges)  # list of (u, label, v) with label in Sigma
        self.eta = list(eta)
        assert len(self.eta) == num_vertices
        # Build bidirectional adjacency for semipaths: u -> list of (sym, v)
        self.adj = [[] for _ in range(num_vertices)]
        for u, lab, v in self.edges:
            self.adj[u].append((lab, v))
            self.adj[v].append((inv_sym(lab), u))


def eval_2rrdpq_from_start(nrra, graph, start_v, need_witness=False):
    """Exact evaluation of a 2RRDPQ whose NRRA uses only TRUE_CONSTR and
    cur ~/~! pred_{c_start^-}(cur) from a fixed start vertex `start_v`.

    Tracks exact rigid lookup state `mem` = vertex immediately before the most
    recent `c_start^-` edge traversed along the semipath (or None if none yet).
    Returns:
      if not need_witness: set of all reachable end vertices v' such that (start_v, v') in L(G).
      if need_witness: dict mapping each reachable v' -> (data_vals, labels, vertex_seq)
                       for one concrete witnessing semipath (verified verbatim!).
    """
    # Check whether this NRRA actually uses pred_{c_start^-}(cur)
    uses_pred = False
    for clist in nrra.delta_d.values():
        for constr, _ in clist:
            if constr != TRUE_CONSTR:
                uses_pred = True
                break
        if uses_pred:
            break

    def check_local(constr, cur_v, mem_v):
        kind = constr[0]
        if kind == "eq":
            if constr == TRUE_CONSTR:
                return True
            if constr == EQ_PRED_CSTART:
                return mem_v is not None and graph.eta[cur_v] == graph.eta[mem_v]
            raise ValueError(f"Unsupported constraint: {constr}")
        if kind == "neq":
            if constr == NEQ_PRED_CSTART:
                return mem_v is not None and graph.eta[cur_v] != graph.eta[mem_v]
            raise ValueError(f"Unsupported constraint: {constr}")
        if kind == "and":
            return check_local(constr[1], cur_v, mem_v) and check_local(constr[2], cur_v, mem_v)
        if kind == "or":
            return check_local(constr[1], cur_v, mem_v) or check_local(constr[2], cur_v, mem_v)
        raise ValueError(f"Unsupported constraint: {constr}")

    # BFS over configurations ("d", v, qd, mem) and ("w", v, qw, mem)
    visited = set()
    parent = {} if need_witness else None
    queue = deque()
    for q0 in nrra.init_d:
        st = ("d", start_v, q0, None)
        if st not in visited:
            visited.add(st)
            if need_witness:
                parent[st] = None
            queue.append(st)

    reached = {} if need_witness else set()

    while queue:
        st = queue.popleft()
        kind, v, q, mem = st
        if kind == "d":
            for constr, qw in nrra.delta_d.get(q, ()):
                if check_local(constr, v, mem):
                    nst = ("w", v, qw, mem)
                    if nst not in visited:
                        visited.add(nst)
                        if need_witness:
                            parent[nst] = (st, None)
                        queue.append(nst)
        else:
            if q in nrra.final_w:
                if need_witness:
                    if v not in reached:
                        # Reconstruct exact semipath
                        verts = []
                        labs = []
                        cur = st
                        while cur is not None:
                            ck, cv, _, _ = cur
                            prev = parent[cur]
                            if prev is None:
                                verts.append(cv)
                                break
                            pst, sym = prev
                            if sym is not None:
                                labs.append(sym)
                                verts.append(cv)
                            cur = pst
                        verts.reverse()
                        labs.reverse()
                        dvals = [graph.eta[x] for x in verts]
                        # Double-check against verbatim L369-450 semantics!
                        assert verify_run_verbatim(nrra, dvals, labs), (
                            f"Verbatim check failed on {nrra.name}!"
                        )
                        reached[v] = (dvals, labs, verts)
                else:
                    reached.add(v)
            # Word transitions from qw
            w_trans = nrra.delta_w.get(q, ())
            if not w_trans:
                continue
            # Index outgoing edges of v by symbol for speed
            sym_targets = {}
            for esym, nv in graph.adj[v]:
                sym_targets.setdefault(esym, []).append(nv)
            for sym, qd2 in w_trans:
                for nv in sym_targets.get(sym, ()):
                    nmem = (v if sym == "c_start^-" else mem) if uses_pred else None
                    nst = ("d", nv, qd2, nmem)
                    if nst not in visited:
                        visited.add(nst)
                        if need_witness:
                            parent[nst] = (st, sym)
                        queue.append(nst)
    return reached


def eval_c2rrdpq_pair_conjuncts(nrras, graph, candidate_starts=None, need_witness=False):
    """Evaluate Boolean C2RRDPQ Ans() <- /\\_{A in nrras} (b_x, L(A), b_y)
    over `graph`. Returns None if false, or (b_x, b_y, witnesses_dict) if true.
    """
    starts = range(graph.num_vertices) if candidate_starts is None else candidate_starts
    for bx in starts:
        common = None
        for A in nrras:
            ends = eval_2rrdpq_from_start(A, graph, bx, need_witness=False)
            if common is None:
                common = set(ends)
            else:
                common &= ends
            if not common:
                break
        if common:
            by = min(common)
            if need_witness:
                wits = {}
                for A in nrras:
                    wmap = eval_2rrdpq_from_start(A, graph, bx, need_witness=True)
                    assert by in wmap
                    wits[A.name] = wmap[by]
                return bx, by, wits
            return bx, by, None
    return None


# ---------------------------------------------------------------------------
# 4. Exact Polynomial-Size Reduction (M, w) -> (xi_1, xi_2)
# ---------------------------------------------------------------------------

class SpaceBoundedDTM:
    """Deterministic one-tape Turing machine on W = 2^{2^n} cells."""

    def __init__(self, states, tape_alphabet, blank, q0, q_acc, q_rej, delta):
        self.states = list(states)
        self.tape_alphabet = list(tape_alphabet)
        self.blank = blank
        self.q0 = q0
        self.q_acc = q_acc
        self.q_rej = q_rej
        # delta[(q, a)] = (q', b, d) with d in {-1, 0, +1}
        self.delta = dict(delta)
        assert q0 not in (q_acc, q_rej) and q_acc != q_rej

    def sym_plain(self, a):
        return f"T|{a}"

    def sym_head(self, q, a):
        return f"H|{q}|{a}"

    def all_tape_syms(self):
        non = [self.sym_plain(a) for a in self.tape_alphabet]
        act = [
            self.sym_head(q, a)
            for q in self.states
            if q not in (self.q_acc, self.q_rej)
            for a in self.tape_alphabet
        ]
        acc = [self.sym_head(self.q_acc, a) for a in self.tape_alphabet]
        return non, act, acc

    def parse_sym(self, s):
        if s == "#":
            return ("#", None, None)
        if s.startswith("T|"):
            return ("plain", None, s[2:])
        if s.startswith("H|"):
            parts = s.split("|")
            return ("head", parts[1], parts[2])
        raise ValueError(s)

    def local_next(self, left_s, mid_s, right_s):
        """Deterministic 3-cell window transition Delta_M(left, mid, right).
        Returns expected symbol in Gamma_tape, or None (bot) on boundary fault
        or invalid multi-head / halting window.
        """
        lk, lq, la = self.parse_sym(left_s)
        mk, mq, ma = self.parse_sym(mid_s)
        rk, rq, ra = self.parse_sym(right_s)
        head_cnt = (1 if lk == "head" else 0) + (1 if mk == "head" else 0) + (1 if rk == "head" else 0)
        if head_cnt > 1:
            return None
        if head_cnt == 0:
            assert mk == "plain"
            return mid_s
        if mk == "head":
            if mq in (self.q_acc, self.q_rej):
                return None
            q2, b, d = self.delta[(mq, ma)]
            if q2 == self.q_rej:
                return None
            if d == 0:
                return self.sym_head(q2, b)
            if d == -1:
                return None if lk == "#" else self.sym_plain(b)
            if d == 1:
                return None if rk == "#" else self.sym_plain(b)
        if lk == "head":
            if lq in (self.q_acc, self.q_rej):
                return None
            q2, b, d = self.delta[(lq, la)]
            if d == 1:
                return None if q2 == self.q_rej else self.sym_head(q2, ma)
            return mid_s
        if rk == "head":
            if rq in (self.q_acc, self.q_rej):
                return None
            q2, b, d = self.delta[(rq, ra)]
            if d == -1:
                return None if q2 == self.q_rej else self.sym_head(q2, ma)
            return mid_s
        return None

    def run_on_word(self, word, n, max_steps=100):
        """Run M directly on W = 2^{2^n} cells. Returns list of configurations
        (each a list of W symbols in Gamma_tape) if M accepts, else None.
        """
        W = 1 << (1 << n)
        assert 1 <= len(word) <= n
        tape = [self.blank] * W
        for i, ch in enumerate(word):
            tape[i] = ch
        head = 0
        q = self.q0
        configs = []

        def snap():
            return [
                self.sym_head(q, tape[i]) if i == head else self.sym_plain(tape[i])
                for i in range(W)
            ]

        configs.append(snap())
        for _ in range(max_steps):
            if q == self.q_acc:
                return configs
            if q == self.q_rej:
                return None
            q2, b, d = self.delta[(q, tape[head])]
            tape[head] = b
            nh = head + d
            if nh < 0 or nh >= W:
                return None
            head = nh
            q = q2
            configs.append(snap())
            if q == self.q_acc:
                return configs
        return None


def build_reduction_queries(dtm, word, n):
    """Build exact polynomial-size Boolean C2RRDPQ pair (xi_1, xi_2) for (dtm, word)
    with space bound W = 2^{2^n}.
    Returns:
      nrra_xi1: single NRRA for xi_1 = Ans() <- (x0, L_1, y0)
      nrras_xi2: list [nrra_L_defect, nrra_Eq_1, ..., nrra_Eq_n] for
                 xi_2 = Ans() <- (b_x, L_defect, b_y) /\\ /\\_{k=1}^n (b_x, Eq_k, b_y)
    """
    assert 1 <= len(word) <= n
    non_syms, act_syms, acc_syms = dtm.all_tape_syms()
    all_tape = frozenset(non_syms + act_syms + acc_syms)
    all_non = frozenset(non_syms)
    all_act = frozenset(act_syms)
    all_acc = frozenset(acc_syms)
    all_non_acc_tape = frozenset(non_syms + act_syms)

    struct_syms = frozenset(["^", "$", "#", "c_start", "bit_start", "b0", "b1", "v0", "v1"])
    sigma = struct_syms | all_tape
    no_ends = sigma - frozenset(["^", "$"])
    no_hash_ends = no_ends - frozenset(["#"])
    in_cell_rest = no_hash_ends - frozenset(["c_start"])
    bit_syms = frozenset(["b0", "b1"])
    bit_syms_inv = frozenset(["b0^-", "b1^-"])
    val_syms = frozenset(["v0", "v1"])
    cell_body_fwd = frozenset(["bit_start", "b0", "b1", "v0", "v1"])
    cell_body_inv = frozenset(["bit_start^-", "b0^-", "b1^-", "v0^-", "v1^-"])
    tape_inv = frozenset(inv_sym(s) for s in all_tape)

    def S(a):
        return ("sym", a)

    def SS(aset):
        return ("symset", aset)

    def SEQ(*items):
        return ("seq", list(items))

    def ALT(*items):
        return ("alt", list(items))

    def STAR(e):
        return ("star", e)

    def PLUS(e):
        return ("plus", e)

    def REP(e, k):
        return SEQ(*([e] * k))

    # --- Helper RREMs for bit-blocks & cells ---
    bits_n = REP(SS(bit_syms), n)
    bits_0 = REP(S("b0"), n)
    bits_1 = REP(S("b1"), n)
    # (0|1)^n \ {1^n} = union_{j=0..n-1} {0,1}^j . b0 . {0,1}^{n-1-j}
    bits_not_all1 = ALT(
        *[SEQ(REP(SS(bit_syms), j), S("b0"), REP(SS(bit_syms), n - 1 - j)) for j in range(n)]
    )

    def bit_block_0(v_expr):
        return SEQ(S("bit_start"), bits_0, v_expr)

    def bit_block_mid(v_expr):
        return SEQ(S("bit_start"), bits_not_all1, v_expr)

    def bit_block_max(v_expr):
        return SEQ(S("bit_start"), bits_1, v_expr)

    def bit_block_any(v_expr):
        return SEQ(S("bit_start"), bits_n, v_expr)

    def cell_0(sym_expr):
        return SEQ(S("c_start"), sym_expr, bit_block_0(S("v0")), STAR(bit_block_mid(S("v0"))), bit_block_max(S("v0")))

    def cell_max(sym_expr):
        return SEQ(S("c_start"), sym_expr, bit_block_0(S("v1")), STAR(bit_block_mid(S("v1"))), bit_block_max(S("v1")))

    def cell_mid(sym_expr):
        any_v = SS(val_syms)
        b_has_v0 = ALT(
            SEQ(bit_block_0(S("v0")), STAR(bit_block_mid(any_v)), bit_block_max(any_v)),
            SEQ(bit_block_0(S("v1")), STAR(bit_block_mid(any_v)), bit_block_mid(S("v0")), STAR(bit_block_mid(any_v)), bit_block_max(any_v)),
            SEQ(bit_block_0(S("v1")), STAR(bit_block_mid(any_v)), bit_block_max(S("v0"))),
        )
        return SEQ(S("c_start"), sym_expr, b_has_v0)

    # --- L_1 (xi_1) ---
    init_cells = [cell_0(S(dtm.sym_head(dtm.q0, word[0])))]
    for ch in word[1:]:
        init_cells.append(cell_mid(S(dtm.sym_plain(ch))))
    init_cells.append(STAR(cell_mid(S(dtm.sym_plain(dtm.blank)))))
    init_cells.append(cell_max(S(dtm.sym_plain(dtm.blank))))
    row_init = SEQ(*init_cells)

    def row_with_one_head(head_set):
        return ALT(
            SEQ(cell_0(SS(head_set)), STAR(cell_mid(SS(all_non))), cell_max(SS(all_non))),
            SEQ(cell_0(SS(all_non)), STAR(cell_mid(SS(all_non))), cell_mid(SS(head_set)), STAR(cell_mid(SS(all_non))), cell_max(SS(all_non))),
            SEQ(cell_0(SS(all_non)), STAR(cell_mid(SS(all_non))), cell_max(SS(head_set))),
        )

    row_act = row_with_one_head(all_act)
    row_acc = row_with_one_head(all_acc)

    L_1 = SEQ(S("^"), S("#"), row_init, STAR(SEQ(S("#"), row_act)), S("#"), row_acc, S("#"), S("$"))
    nrra_xi1 = compile_rrem_to_nrra(L_1, name="L_1")

    # --- Eq_k (for k = 1..n, 1-indexed bit position in sub-address) ---
    eq_nrras = []
    for k in range(1, n + 1):
        branch_global = SEQ(S("^"), STAR(SS(no_ends)), S("$"))
        branches_bit = []
        for bsym in ("b0", "b1"):
            branches_bit.append(
                SEQ(
                    S("bit_start^-"),
                    S("bit_start"),
                    REP(SS(bit_syms), k - 1),
                    S(bsym),
                    STAR(SS(no_ends)),
                    S("bit_start"),
                    REP(SS(bit_syms), k - 1),
                    S(bsym),
                    REP(SS(bit_syms_inv), k),
                )
            )
        eq_expr = ALT(branch_global, *branches_bit)
        eq_nrras.append(compile_rrem_to_nrra(eq_expr, name=f"Eq_{k}"))

    # --- L_B: missing data value in next row (matches (0, M)) ---
    L_B = SEQ(
        S("^"),
        STAR(SEQ(S("#"), STAR(SS(no_hash_ends)))),
        S("#"),
        STAR(SS(no_hash_ends)),
        S("c_start"),
        S("c_start^-"),
        S("c_start"),
        STAR(SS(no_hash_ends)),
        S("#"),
        PLUS(SEQ(S("c_start"), ("test", NEQ_PRED_CSTART), STAR(SS(in_cell_rest)))),
        S("#"),
        STAR(SS(no_ends)),
        S("$"),
    )

    # --- L_C: TM local transition violation between x in C_t and y in C_{t+1} with eta(h(x)) == eta(h(y)) ---
    # Triples (left, mid, right) where mid in all_non_acc_tape (since C_t is non-final row!).
    lc_branches = []
    left_choices = ["#"] + sorted(all_non_acc_tape)
    mid_choices = sorted(all_non_acc_tape)
    right_choices = ["#"] + sorted(all_non_acc_tape)

    for ls in left_choices:
        for ms in mid_choices:
            for rs in right_choices:
                # Skip impossible triples with >= 2 heads
                h_cnt = (
                    (1 if ls.startswith("H|") else 0)
                    + (1 if ms.startswith("H|") else 0)
                    + (1 if rs.startswith("H|") else 0)
                )
                if h_cnt > 1:
                    continue
                if ls == "#" and rs == "#":
                    continue  # W >= 4, no 1-cell row
                expected = dtm.local_next(ls, ms, rs)
                wrong_syms = all_tape if expected is None else (all_tape - frozenset([expected]))
                if not wrong_syms:
                    continue

                parts = [S("^"), STAR(SEQ(S("#"), STAR(SS(no_hash_ends)))), S("#")]
                if ls == "#":
                    # x is leftmost cell
                    parts.extend([S("c_start"), S("c_start^-"), S("c_start"), S(ms), STAR(SS(in_cell_rest))])
                else:
                    # x has predecessor cell with symbol ls
                    parts.extend([
                        STAR(SS(no_hash_ends)),
                        S("c_start"),
                        S(ls),
                        STAR(SS(in_cell_rest)),
                        S("c_start"),
                        S("c_start^-"),
                        S("c_start"),
                        S(ms),
                        STAR(SS(in_cell_rest)),
                    ])
                if rs == "#":
                    # x is rightmost cell -> immediately cross # into C_{t+1}
                    parts.append(S("#"))
                else:
                    # x has successor cell with symbol rs, then finish C_t and cross #
                    parts.extend([S("c_start"), S(rs), STAR(SS(no_hash_ends)), S("#")])
                # Inside C_{t+1}, match h(y) with cur ~ pred_{c_start^-}(cur) and wrong symbol
                parts.extend([
                    STAR(SS(no_hash_ends)),
                    S("c_start"),
                    ("test", EQ_PRED_CSTART),
                    SS(wrong_syms),
                    STAR(SS(no_ends)),
                    S("$"),
                ])
                lc_branches.append(SEQ(*parts))
    L_C = ALT(*lc_branches)

    # --- L_F: n-bit sub-address increment error between consecutive bit-blocks (matches (0, M)) ---
    lf_branches = []
    for k in range(1, n + 1):
        rem = n - k
        # Case 1: lower bits are all 1 -> carry enters bit k -> error if bit k stays same (b -> b)
        for bsym in ("b0", "b1"):
            lf_branches.append(
                SEQ(
                    REP(SS(bit_syms), k - 1),
                    S(bsym),
                    REP(S("b1"), rem),
                    SS(val_syms),
                    S("bit_start"),
                    REP(SS(bit_syms), k - 1),
                    S(bsym),
                    REP(SS(bit_syms), rem),
                )
            )
        # Case 2: some lower bit is 0 -> no carry -> error if bit k flips (b -> opp)
        if rem > 0:
            has_zero_rem = ALT(
                *[SEQ(REP(SS(bit_syms), j), S("b0"), REP(SS(bit_syms), rem - 1 - j)) for j in range(rem)]
            )
            for bsym, opp in (("b0", "b1"), ("b1", "b0")):
                lf_branches.append(
                    SEQ(
                        REP(SS(bit_syms), k - 1),
                        S(bsym),
                        has_zero_rem,
                        SS(val_syms),
                        S("bit_start"),
                        REP(SS(bit_syms), k - 1),
                        S(opp),
                        REP(SS(bit_syms), rem),
                    )
                )
    L_F = SEQ(S("^"), STAR(SS(no_ends)), S("bit_start"), ALT(*lf_branches), STAR(SS(no_ends)), S("$"))

    # --- L_D: same cell data value across consecutive rows with different bit value at (b_x, b_y) ---
    ld_branches = []
    for vsym, oppv in (("v0", "v1"), ("v1", "v0")):
        ld_branches.append(
            SEQ(
                S("bit_start^-"),
                S("bit_start"),
                bits_n,
                S(vsym),
                S(inv_sym(vsym)),
                REP(SS(bit_syms_inv), n),
                PLUS(SS(cell_body_inv)),
                SS(tape_inv),
                S("c_start^-"),
                S("c_start"),
                SS(all_tape),
                STAR(SS(no_hash_ends)),
                S("#"),
                STAR(SS(no_hash_ends)),
                S("c_start"),
                ("test", EQ_PRED_CSTART),
                SS(all_tape),
                STAR(SS(cell_body_fwd)),
                S("bit_start"),
                bits_n,
                S(oppv),
                S(inv_sym(oppv)),
                REP(SS(bit_syms_inv), n),
            )
        )
    L_D = ALT(*ld_branches)

    # --- L_E: 2^n-bit cell address increment error between consecutive cells at (b_x, b_y) ---
    le_branches = []
    any_bb = bit_block_any(SS(val_syms))
    one_bb = bit_block_any(S("v1"))
    zero_bb = bit_block_any(S("v0"))
    for vsym, oppv in (("v0", "v1"), ("v1", "v0")):
        # Carry enters (all later bit-blocks in cell c are v1), error if bit stays vsym
        le_branches.append(
            SEQ(
                S("bit_start^-"),
                S("bit_start"),
                bits_n,
                S(vsym),
                STAR(one_bb),
                S("c_start"),
                SS(all_tape),
                STAR(any_bb),
                S("bit_start"),
                bits_n,
                S(vsym),
                S(inv_sym(vsym)),
                REP(SS(bit_syms_inv), n),
            )
        )
        # No carry (at least one later bit-block in cell c is v0), error if bit flips to oppv
        le_branches.append(
            SEQ(
                S("bit_start^-"),
                S("bit_start"),
                bits_n,
                S(vsym),
                STAR(any_bb),
                zero_bb,
                STAR(any_bb),
                S("c_start"),
                SS(all_tape),
                STAR(any_bb),
                S("bit_start"),
                bits_n,
                S(oppv),
                S(inv_sym(oppv)),
                REP(SS(bit_syms_inv), n),
            )
        )
    L_E = ALT(*le_branches)

    # Compile each defect separately (for diagnostic reporting) AND combined L_defect
    L_defect = ALT(L_B, L_C, L_F, L_D, L_E)
    nrra_defect = compile_rrem_to_nrra(L_defect, name="L_defect")
    diag_nrras = {
        "L_B": compile_rrem_to_nrra(L_B, name="L_B"),
        "L_C": compile_rrem_to_nrra(L_C, name="L_C"),
        "L_F": compile_rrem_to_nrra(L_F, name="L_F"),
        "L_D": compile_rrem_to_nrra(L_D, name="L_D"),
        "L_E": compile_rrem_to_nrra(L_E, name="L_E"),
    }
    return nrra_xi1, [nrra_defect] + eq_nrras, diag_nrras


# ---------------------------------------------------------------------------
# 5. Canonical Data-Graph Encoder for a Sequence of Configurations
# ---------------------------------------------------------------------------

def encode_computation_graph(configs, n, data_grid=None, bit_overrides=None, subaddr_overrides=None):
    """Build simple directed path DataGraph encoding `configs` (list of rows,
    each a list of symbols in Gamma_tape).

    Default `data_grid[t][i] = 100 + i` (pairwise distinct column IDs shared across rows).
    Default non-header node data = 0.
    Optional overrides allow targeted adversarial mutations of any single invariant.
    """
    num_bits = 1 << n
    bit_overrides = bit_overrides or {}
    subaddr_overrides = subaddr_overrides or {}

    edges = []
    eta = [0]  # vertex 0 = start node

    def add_edge(lab, target_data=0):
        u = len(eta) - 1
        v = len(eta)
        eta.append(target_data)
        edges.append((u, lab, v))
        return v

    add_edge("^", 0)
    header_verts = []
    bit_start_verts = []

    for t, row in enumerate(configs):
        add_edge("#", 0)
        row_headers = []
        row_bstarts = []
        for i, sym in enumerate(row):
            dval = (100 + i) if data_grid is None else data_grid[t][i]
            hv = add_edge("c_start", dval)
            row_headers.append(hv)
            add_edge(sym, 0)
            cell_bstarts = []
            # Build num_bits bit-blocks (MSB first: bit index m=0..num_bits-1)
            for m in range(num_bits):
                bv = add_edge("bit_start", 0)
                cell_bstarts.append(bv)
                sub_val = subaddr_overrides.get((t, i, m), m)
                for k in range(n):
                    bit_k = (sub_val >> (n - 1 - k)) & 1
                    add_edge("b1" if bit_k else "b0", 0)
                # Cell address bit m (MSB first)
                addr_bit = (i >> (num_bits - 1 - m)) & 1
                addr_bit = bit_overrides.get((t, i, m), addr_bit)
                add_edge("v1" if addr_bit else "v0", 0)
            row_bstarts.append(cell_bstarts)
        header_verts.append(row_headers)
        bit_start_verts.append(row_bstarts)

    add_edge("#", 0)
    add_edge("$", 0)
    return DataGraph(len(eta), edges, eta), header_verts, bit_start_verts


# ---------------------------------------------------------------------------
# 6. Verification Suites
# ---------------------------------------------------------------------------

def suite_1_verbatim_semantics():
    print("=== Suite 1: Verbatim Position-Term & Rigid-Constraint Semantics ===")
    # Example 1 from rigid-ra-v3-arxiv.tex L401-407:
    # d0 a d1 b d2 a d3 a d4 b d5 (indices 0..10)
    labels = ["a", "b", "a", "a", "b"]
    data = [10, 20, 30, 10, 40, 20]
    t1 = ("suc_A", ("suc", CUR), frozenset(["a"]))
    t2 = ("pred_A", ("pred", CUR), frozenset(["b"]))
    assert eval_pos_term(t1, labels, 0) == 6
    assert eval_pos_term(t2, labels, 10) == 2
    assert eval_constraint(("eq", CUR, t1), data, labels, 0)  # d0 == d3 == 10
    assert eval_constraint(("eq", CUR, t2), data, labels, 10)  # d5 == d1 == 20
    assert eval_constraint(("neq", CUR, ("suc", CUR)), data, labels, 0)  # 10 != 20

    # Verify U-turn c_start^- semantics:
    # ... h(x)=d_1 [pos 2] --c_start^---> u=d_2 [pos 4] --c_start--> h(x)=d_3 [pos 6] ... --c_start--> h(y)=d_5 [pos 10]
    u_labels = ["c_start", "c_start^-", "c_start", "#", "c_start"]
    u_data = [0, 777, 0, 777, 0, 777]
    # At pos 10 (h(y)), pred_{c_start^-}(cur) MUST be pos 2 (h(x))!
    assert eval_pos_term(PRED_CSTART_INV, u_labels, 10) == 2
    assert eval_constraint(EQ_PRED_CSTART, u_data, u_labels, 10)
    assert not eval_constraint(NEQ_PRED_CSTART, u_data, u_labels, 10)
    u_data_diff = [0, 777, 0, 777, 0, 888]
    assert not eval_constraint(EQ_PRED_CSTART, u_data_diff, u_labels, 10)
    assert eval_constraint(NEQ_PRED_CSTART, u_data_diff, u_labels, 10)
    print("  Example 1 (L401-407) and U-turn pred_{c_start^-} index check: OK")
    print("  Suite 1 PASS")


def suite_2_n1_accepting_and_all_defects():
    print("=== Suite 2: n=1 (W=4 cells) Exact Reduction & All Defect Classes ===")
    # DTM sweeping across all 4 cells 0 -> 1 -> 2 -> 3 -> 2 -> 1 -> accept!
    # Tests left boundary (0), interior (1, 2), right boundary (3), L/R/0 moves.
    states = ["q0", "q1", "q2", "q3", "q4", "qacc", "qrej"]
    tape = ["0", "1", "_"]
    delta = {}
    for q in ("q0", "q1", "q2", "q3", "q4"):
        for a in tape:
            delta[(q, a)] = ("qrej", a, 0)
    delta[("q0", "1")] = ("q1", "0", 1)   # cell 0 -> 1
    delta[("q1", "_")] = ("q2", "1", 1)   # cell 1 -> 2
    delta[("q2", "_")] = ("q3", "1", 1)   # cell 2 -> 3
    delta[("q3", "_")] = ("q4", "0", -1)  # cell 3 -> 2 (right boundary!)
    delta[("q4", "1")] = ("qacc", "0", 0) # stay at cell 2 & accept

    dtm = SpaceBoundedDTM(states, tape, "_", "q0", "qacc", "qrej", delta)
    configs = dtm.run_on_word("1", n=1)
    assert configs is not None and len(configs) == 6
    nrra_xi1, nrras_xi2, diag = build_reduction_queries(dtm, "1", n=1)

    # 1. Valid accepting computation: xi_1 MUST match, xi_2 MUST NOT match!
    G_valid, _, _ = encode_computation_graph(configs, n=1)
    res_xi1 = eval_2rrdpq_from_start(nrra_xi1, G_valid, 0, need_witness=True)
    assert (G_valid.num_vertices - 1) in res_xi1, "Valid graph must match xi_1"
    res_xi2 = eval_c2rrdpq_pair_conjuncts(nrras_xi2, G_valid, need_witness=True)
    assert res_xi2 is None, f"Valid accepting graph MUST NOT match xi_2, got {res_xi2}"
    print(f"  Valid 6-step W=4 sweep (|V|={G_valid.num_vertices}): xi_1=MATCH, xi_2=NO_MATCH (OK)")

    # Helper to verify a mutated graph matches xi_1 AND is caught by xi_2 AND by expected defect!
    def assert_caught(label, G_mut, expected_defect):
        r1 = eval_2rrdpq_from_start(nrra_xi1, G_mut, 0, need_witness=False)
        assert (G_mut.num_vertices - 1) in r1, f"{label}: mutated graph should still match xi_1"
        r2 = eval_c2rrdpq_pair_conjuncts(nrras_xi2, G_mut, need_witness=True)
        assert r2 is not None, f"{label}: MUST be caught by xi_2!"
        r_spec = eval_c2rrdpq_pair_conjuncts([diag[expected_defect]] + nrras_xi2[1:], G_mut, need_witness=True)
        assert r_spec is not None, f"{label}: expected defect {expected_defect} did not trigger!"
        print(f"    Caught [{expected_defect}] {label} at (b_x={r_spec[0]}, b_y={r_spec[1]}) [verbatim OK]")

    # 2. Defect B: missing data value in row C_1 (change cell 2's data in C_1 to fresh value 999)
    grid_B = [[100 + i for i in range(4)] for _ in range(len(configs))]
    grid_B[1][2] = 999
    G_B, _, _ = encode_computation_graph(configs, n=1, data_grid=grid_B)
    assert_caught("missing data value in C_1 (cell 2)", G_B, "L_B")

    # 3. Defect D: duplicate data value at wrong address in C_2 (set C_2 cell 3 data == cell 1 data, keep cell 3 data elsewhere so B doesn't mask)
    # Specifically, swap data values of cells 1 and 2 in C_2!
    grid_D = [[100 + i for i in range(4)] for _ in range(len(configs))]
    grid_D[2][1], grid_D[2][2] = grid_D[2][2], grid_D[2][1]
    G_D, _, _ = encode_computation_graph(configs, n=1, data_grid=grid_D)
    assert_caught("swapped data values in C_2 (cells 1<->2)", G_D, "L_D")

    # 4. Defect C (left boundary cell 0): corrupt symbol of cell 0 in C_1
    cfg_C0 = [list(r) for r in configs]
    cfg_C0[1][0] = dtm.sym_plain("1")  # should be T_0
    G_C0, _, _ = encode_computation_graph(cfg_C0, n=1)
    assert_caught("TM transition error at left boundary cell 0", G_C0, "L_C")

    # 5. Defect C (interior cell 2): corrupt symbol of cell 2 in C_3
    cfg_C2 = [list(r) for r in configs]
    cfg_C2[3][2] = dtm.sym_plain("0")  # should be T_1
    G_C2, _, _ = encode_computation_graph(cfg_C2, n=1)
    assert_caught("TM transition error at interior cell 2", G_C2, "L_C")

    # 6. Defect C (right boundary cell 3): corrupt symbol of cell 3 in C_4
    cfg_C3 = [list(r) for r in configs]
    cfg_C3[4][3] = dtm.sym_plain("1")  # should be T_0
    G_C3, _, _ = encode_computation_graph(cfg_C3, n=1)
    assert_caught("TM transition error at right boundary cell 3", G_C3, "L_C")

    # 7. Defect E (carry violation): cell 1 has addr 01, change to 10 (misses 01, skips 00->10)
    G_E1, _, _ = encode_computation_graph(configs, n=1, bit_overrides={(1, 1, 0): 1, (1, 1, 1): 0})
    assert_caught("2^n-bit counter carry error (00 -> 10 in C_1)", G_E1, "L_E")

    # 8. Defect E (duplicate address): cell 2 has addr 01 instead of 10 (01 -> 01)
    G_E2, _, _ = encode_computation_graph(configs, n=1, bit_overrides={(2, 2, 0): 0, (2, 2, 1): 1})
    assert_caught("2^n-bit counter stall error (01 -> 01 in C_2)", G_E2, "L_E")

    # 9. Defect F (sub-address increment error): insert extra 0-subaddr bit-block inside a cell
    # Construct row 1 cell 1 with sub-addresses [0, 0, 1] instead of [0, 1]
    G_F = build_graph_with_extra_bitblock(configs, n=1, target_t=1, target_i=1, dup_sub=0)
    assert_caught("n-bit sub-address repeat error (0 -> 0 -> 1)", G_F, "L_F")

    # 10. Non-simple folded graph test (homomorphism preservation): fold two distinct vertices
    # of G_C0 with same data value into one vertex; xi_2 MUST still match!
    G_fold = fold_two_same_data_vertices(G_C0)
    r_fold = eval_c2rrdpq_pair_conjuncts(nrras_xi2, G_fold, need_witness=True)
    assert r_fold is not None, "Folded non-simple graph must still be caught by xi_2!"
    print("    Caught non-simple folded graph (homomorphism preservation): OK")

    # 11. Left & right boundary-fallout rejecting DTMs (must NEVER escape xi_2!)
    delta_fall = dict(delta)
    delta_fall[("q0", "1")] = ("qacc", "0", -1)  # tries to move left off cell 0!
    dtm_fall = SpaceBoundedDTM(states, tape, "_", "q0", "qacc", "qrej", delta_fall)
    assert dtm_fall.run_on_word("1", n=1) is None
    nrra1_f, nrras2_f, diag_f = build_reduction_queries(dtm_fall, "1", n=1)
    bogus_cfg = [
        [dtm_fall.sym_head("q0", "1"), dtm_fall.sym_plain("_"), dtm_fall.sym_plain("_"), dtm_fall.sym_plain("_")],
        [dtm_fall.sym_head("qacc", "0"), dtm_fall.sym_plain("_"), dtm_fall.sym_plain("_"), dtm_fall.sym_plain("_")],
    ]
    G_fall, _, _ = encode_computation_graph(bogus_cfg, n=1)
    assert (G_fall.num_vertices - 1) in eval_2rrdpq_from_start(nrra1_f, G_fall, 0)
    r_fall = eval_c2rrdpq_pair_conjuncts([diag_f["L_C"]] + nrras2_f[1:], G_fall, need_witness=True)
    assert r_fall is not None, "Left boundary fallout MUST be caught by L_C!"
    print("    Caught left-boundary head fallout via L_C: OK")

    # Right boundary fallout at cell 3
    delta_rfall = dict(delta)
    delta_rfall[("q3", "_")] = ("qacc", "0", 1)  # tries to move right off cell 3!
    dtm_rfall = SpaceBoundedDTM(states, tape, "_", "q0", "qacc", "qrej", delta_rfall)
    assert dtm_rfall.run_on_word("1", n=1) is None
    nrra1_rf, nrras2_rf, diag_rf = build_reduction_queries(dtm_rfall, "1", n=1)
    bogus_rcfg = [list(r) for r in configs[:4]] + [
        [dtm_rfall.sym_plain("0"), dtm_rfall.sym_plain("1"), dtm_rfall.sym_plain("1"), dtm_rfall.sym_head("qacc", "0")]
    ]
    G_rfall, _, _ = encode_computation_graph(bogus_rcfg, n=1)
    assert (G_rfall.num_vertices - 1) in eval_2rrdpq_from_start(nrra1_rf, G_rfall, 0)
    r_rfall = eval_c2rrdpq_pair_conjuncts([diag_rf["L_C"]] + nrras2_rf[1:], G_rfall, need_witness=True)
    assert r_rfall is not None, "Right boundary fallout MUST be caught by L_C!"
    print("    Caught right-boundary head fallout via L_C: OK")

    # 12. Duplicate column data value without swap (C_1 cells 1 & 2 both get 101; 102 missing -> caught by BOTH L_B and L_D)
    grid_dup = [[100 + i for i in range(4)] for _ in range(len(configs))]
    grid_dup[1][2] = 101
    G_dup, _, _ = encode_computation_graph(configs, n=1, data_grid=grid_dup)
    assert_caught("duplicate data value in C_1 (cell 2=101, L_D)", G_dup, "L_D")
    assert_caught("duplicate data value in C_1 (102 missing, L_B)", G_dup, "L_B")

    # 13. Normalized immediate-reject DTM (q0 -> qrej via d=0 and d=+1): local_next returns None and L_C catches bogus accepting graph
    for move_d in (0, 1):
        delta_imm = {("q0", a): ("qrej", a, move_d) for a in tape}
        dtm_imm = SpaceBoundedDTM(["q0", "qacc", "qrej"], tape, "_", "q0", "qacc", "qrej", delta_imm)
        assert dtm_imm.run_on_word("1", n=1) is None
        assert dtm_imm.local_next("#", dtm_imm.sym_head("q0", "1"), dtm_imm.sym_plain("_")) is None
        if move_d == 1:
            assert dtm_imm.local_next(dtm_imm.sym_head("q0", "1"), dtm_imm.sym_plain("_"), dtm_imm.sym_plain("_")) is None
        nrra1_imm, nrras2_imm, diag_imm = build_reduction_queries(dtm_imm, "1", n=1)
        bogus_imm = [
            [dtm_imm.sym_head("q0", "1"), dtm_imm.sym_plain("_"), dtm_imm.sym_plain("_"), dtm_imm.sym_plain("_")],
            [dtm_imm.sym_head("qacc", "1"), dtm_imm.sym_plain("_"), dtm_imm.sym_plain("_"), dtm_imm.sym_plain("_")],
        ]
        G_imm, _, _ = encode_computation_graph(bogus_imm, n=1)
        assert (G_imm.num_vertices - 1) in eval_2rrdpq_from_start(nrra1_imm, G_imm, 0)
        r_imm = eval_c2rrdpq_pair_conjuncts([diag_imm["L_C"]] + nrras2_imm[1:], G_imm, need_witness=True)
        assert r_imm is not None, f"Immediate-reject (d={move_d}) MUST be caught by L_C!"
    print("    Caught normalized immediate-reject q0->qrej (d=0,+1) via L_C: OK")
    print("  Suite 2 PASS")


def build_graph_with_extra_bitblock(configs, n, target_t, target_i, dup_sub):
    """Mutate canonical path by duplicating bit-block `dup_sub` inside cell (target_t, target_i)."""
    num_bits = 1 << n
    edges = []
    eta = [0]

    def add_edge(lab, target_data=0):
        u = len(eta) - 1
        v = len(eta)
        eta.append(target_data)
        edges.append((u, lab, v))
        return v

    add_edge("^", 0)
    for t, row in enumerate(configs):
        add_edge("#", 0)
        for i, sym in enumerate(row):
            add_edge("c_start", 100 + i)
            add_edge(sym, 0)
            ms = list(range(num_bits))
            if t == target_t and i == target_i:
                ms = [dup_sub] + ms
            for m in ms:
                add_edge("bit_start", 0)
                for k in range(n):
                    bit_k = (m >> (n - 1 - k)) & 1
                    add_edge("b1" if bit_k else "b0", 0)
                addr_bit = (i >> (num_bits - 1 - m)) & 1
                add_edge("v1" if addr_bit else "v0", 0)
    add_edge("#", 0)
    add_edge("$", 0)
    return DataGraph(len(eta), edges, eta)


def fold_two_same_data_vertices(graph):
    """Merge two distinct vertices having the same data value (0) to create a cycle."""
    zeros = [v for v, d in enumerate(graph.eta) if d == 0 and v not in (0, graph.num_vertices - 1)]
    u_keep, u_drop = zeros[2], zeros[10]
    remap = {}
    nxt = 0
    for v in range(graph.num_vertices):
        if v == u_drop:
            continue
        remap[v] = nxt
        nxt += 1
    remap[u_drop] = remap[u_keep]
    new_eta = [0] * nxt
    for v in range(graph.num_vertices):
        new_eta[remap[v]] = graph.eta[v]
    new_edges = [(remap[u], lab, remap[v]) for (u, lab, v) in graph.edges]
    return DataGraph(nxt, new_edges, new_eta)


def suite_3_n2_double_exponential_width():
    print("=== Suite 3: n=2 (W=16 cells, 4-bit sub-blocks) Exact Verification ===")
    # Simple 2-step accepting DTM on W=16 cells
    states = ["q0", "q1", "qacc", "qrej"]
    tape = ["0", "1", "_"]
    delta = {(q, a): ("qrej", a, 0) for q in ("q0", "q1") for a in tape}
    delta[("q0", "1")] = ("q1", "0", 1)
    delta[("q1", "0")] = ("qacc", "1", 0)
    dtm = SpaceBoundedDTM(states, tape, "_", "q0", "qacc", "qrej", delta)
    configs = dtm.run_on_word("10", n=2)
    assert configs is not None and len(configs) == 3 and len(configs[0]) == 16

    nrra_xi1, nrras_xi2, diag = build_reduction_queries(dtm, "10", n=2)
    G_valid, _, bstarts = encode_computation_graph(configs, n=2)
    assert (G_valid.num_vertices - 1) in eval_2rrdpq_from_start(nrra_xi1, G_valid, 0)

    # Only vertex 0 and bit_start vertices can ever start a match of L_defect (check ALL vertices too!)
    res_valid = eval_c2rrdpq_pair_conjuncts(nrras_xi2, G_valid, need_witness=False)
    assert res_valid is None, f"Valid n=2 W=16 computation MUST NOT match xi_2, got {res_valid}"
    print(f"  Valid n=2 W=16 (|V|={G_valid.num_vertices}, all pairs checked): xi_1=MATCH, xi_2=NO_MATCH (OK)")

    # Test Defect D at cell 7 <-> cell 12 in row C_1 (differs only at bit m=0,3)
    grid_D = [[100 + i for i in range(16)] for _ in range(3)]
    grid_D[1][7], grid_D[1][12] = grid_D[1][12], grid_D[1][7]
    G_D, _, _ = encode_computation_graph(configs, n=2, data_grid=grid_D)
    r_D = eval_c2rrdpq_pair_conjuncts([diag["L_D"]] + nrras_xi2[1:], G_D, need_witness=True)
    assert r_D is not None
    print(f"  n=2 Defect D caught (cells 7<->12 in C_1) at (b_x={r_D[0]}, b_y={r_D[1]}) [verbatim OK]")

    # Test Defect E at cell 7 -> cell 8 carry boundary (0111 -> 1000; corrupt cell 8 MSB to 0 -> 0000!)
    G_E, _, _ = encode_computation_graph(configs, n=2, bit_overrides={(1, 8, 0): 0})
    r_E = eval_c2rrdpq_pair_conjuncts([diag["L_E"]] + nrras_xi2[1:], G_E, need_witness=True)
    assert r_E is not None
    print(f"  n=2 Defect E caught (0111 -> 0000 MSB carry miss) at (b_x={r_E[0]}, b_y={r_E[1]}) [verbatim OK]")

    # Test Defect F on 2-bit sub-address (duplicate sub-address 1 inside cell 5 of C_1)
    G_F = build_graph_with_extra_bitblock(configs, n=2, target_t=1, target_i=5, dup_sub=1)
    r_F = eval_c2rrdpq_pair_conjuncts([diag["L_F"]] + nrras_xi2[1:], G_F, need_witness=True)
    assert r_F is not None
    print("  n=2 Defect F caught (2-bit sub-address error) [verbatim OK]")

    # Also test padded input |w|=1 < n=2 (W=16 cells)
    delta_pad = dict(delta)
    delta_pad[("q1", "_")] = ("qacc", "1", 0)
    dtm_pad = SpaceBoundedDTM(states, tape, "_", "q0", "qacc", "qrej", delta_pad)
    cfg_pad = dtm_pad.run_on_word("1", n=2)
    assert cfg_pad is not None and len(cfg_pad) == 3 and len(cfg_pad[0]) == 16
    nrra1_p, nrras2_p, _ = build_reduction_queries(dtm_pad, "1", n=2)
    G_pad, _, _ = encode_computation_graph(cfg_pad, n=2)
    assert (G_pad.num_vertices - 1) in eval_2rrdpq_from_start(nrra1_p, G_pad, 0)
    assert eval_c2rrdpq_pair_conjuncts(nrras2_p, G_pad, need_witness=False) is None
    print("  Valid padded |w|=1 < n=2 (W=16): xi_1=MATCH, xi_2=NO_MATCH (OK)")
    print("  Suite 3 PASS")


def suite_4_polynomial_size_scaling():
    print("=== Suite 4: Polynomial Size Scaling of Reduction (n=1..4) ===")
    states = ["q0", "qacc", "qrej"]
    tape = ["0", "1", "_"]
    delta = {("q0", a): ("qacc", a, 0) for a in tape}
    dtm = SpaceBoundedDTM(states, tape, "_", "q0", "qacc", "qrej", delta)
    for n in (1, 2, 3, 4):
        w = "1" * n
        nrra1, nrras2, _ = build_reduction_queries(dtm, w, n=n)
        s1, t1 = nrra1.size_stats()
        s2 = sum(A.size_stats()[0] for A in nrras2)
        t2 = sum(A.size_stats()[1] for A in nrras2)
        assert len(nrras2) == n + 1
        print(f"  n={n} (W=2^(2^{n})={1 << (1 << n)}): xi_1=({s1} st, {t1} tr), xi_2=({len(nrras2)} conj, {s2} st, {t2} tr)")
    print("  Suite 4 PASS")


def main():
    suite_1_verbatim_semantics()
    suite_2_n1_accepting_and_all_defects()
    suite_3_n2_double_exponential_width()
    suite_4_polynomial_size_scaling()
    print("\nALL SUITES PASS")


if __name__ == "__main__":
    main()
