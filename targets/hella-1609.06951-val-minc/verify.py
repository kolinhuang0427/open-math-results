"""Exact zero-float integer verification script for:
  Exact Complexity of Validity for Modal Inclusion Logic (VAL(MInc) and VAL(MInc_s))
  Target: hella-1609.06951-val-minc (arXiv:1609.06951v2, doi:10.1093/logcom/exz008)

All five verification suites use purely exact integer/bitmask/set arithmetic
with zero floating-point operations, zero division/modulo/power operators, and
zero dynamic evaluation.

Suites:
  Suite 1: Theorem 1 — Lax labeling algorithm cross-check vs literal lax semantics
           + Stage-Indexed Witness-Child Pruning invariant & size bound.
  Suite 2: Remark 4.1 & Lemma 4.2 — Explicit strict/lax validity separation Theta,
           Example 20 tree-unraveling failure, and Layered Canonical Reflection Lemma.
  Suite 3: Theorem 4.3, Lemma 4.4, Lemma 4.5 — Strict Small-Core & Absorption Theorem,
           deterministic bipartite-matching Core+Absorption verifier cross-checked
           against literal brute-force strict semantics, Sandwich Property, and
           team-/edge-minimal absorption-set isolation identities.
  Suite 4: Theorem 3 building blocks — Psi_miss^(1) 2^(2^N) forcing & T_alpha
           uniqueness (N=2, 16 cells), standalone x-only 4-bit PLInc_s binary
           increment psi_inc (256/256 pairs), and multi-world W1/W2 resistance (225/225).
  Suite 5: Theorem 3 end-to-end — Verbatim PROOF.md §5.3(E) combined (x1,y1)->(x2,y2)
           psi_H/psi_V/psi_eq (256/256 cell pairs), duplicate-s2 soundness, and full
           6-layer Kripke countermodel K_tau for a concrete 4x4 (n=1) tiling plus all
           9 defect mutations.
"""

from functools import lru_cache
from itertools import combinations, product


# ---------------------------------------------------------------------------
# Pure-integer deterministic PRNG (xorshift32; zero floats, zero %, zero //)
# ---------------------------------------------------------------------------

class IntRNG:
    def __init__(self, seed):
        self.state = seed & 0xFFFFFFFF
        if self.state == 0:
            self.state = 0x9E3779B9

    def next32(self):
        x = self.state
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= (x >> 17) & 0xFFFFFFFF
        x ^= (x << 5) & 0xFFFFFFFF
        self.state = x
        return x

    def bit(self):
        return self.next32() & 1

    def rand_below(self, bound):
        if bound <= 1:
            return 0
        # Find smallest power of 2 >= bound
        mask = 1
        while mask < bound:
            mask = (mask << 1) | 1
        while True:
            v = self.next32() & mask
            if v < bound:
                return v

    def choice(self, seq):
        return seq[self.rand_below(len(seq))]


# ---------------------------------------------------------------------------
# Formula AST constructors for MInc / MInc_s / PLInc_s
# ---------------------------------------------------------------------------

def P(name):
    return ("P", name)


def NP(name):
    return ("NP", name)


def INC(lhs, rhs):
    return ("INC", tuple(lhs), tuple(rhs))


def AND(*fs):
    res = fs[0]
    for f in fs[1:]:
        res = ("AND", res, f)
    return res


def OR(*fs):
    res = fs[0]
    for f in fs[1:]:
        res = ("OR", res, f)
    return res


def FLAT_OR(*lits):
    return ("FLAT_OR", tuple(lits))


def BOX(f):
    return ("BOX", f)


def DIA(f):
    return ("DIA", f)


def modal_depth(phi):
    op = phi[0]
    if op in ("P", "NP", "INC", "FLAT_OR"):
        return 0
    if op in ("AND", "OR"):
        a = modal_depth(phi[1])
        b = modal_depth(phi[2])
        return a if a >= b else b
    if op in ("BOX", "DIA"):
        return 1 + modal_depth(phi[1])
    raise ValueError(op)


def collect_subocc(phi):
    """Return list of (occ_id, formula, children_ids) in bottom-up order; root is last."""
    nodes = []

    def dfs(f):
        op = f[0]
        if op in ("P", "NP", "INC", "FLAT_OR"):
            oid = len(nodes)
            nodes.append((oid, f, ()))
            return oid
        if op in ("AND", "OR"):
            c1 = dfs(f[1])
            c2 = dfs(f[2])
            oid = len(nodes)
            nodes.append((oid, f, (c1, c2)))
            return oid
        if op in ("BOX", "DIA"):
            c1 = dfs(f[1])
            oid = len(nodes)
            nodes.append((oid, f, (c1,)))
            return oid
        raise ValueError(op)

    root = dfs(phi)
    return nodes, root


# ---------------------------------------------------------------------------
# Literal brute-force lax & strict MInc evaluators on Kripke models (W, R, V)
#   W = range(n_worlds), R = dict[int, frozenset[int]], V = dict[str, set[int]]
# ---------------------------------------------------------------------------

def image_R(R, team):
    out = set()
    for w in team:
        out.update(R[w])
    return frozenset(out)


def eval_inc_team(V, team, lhs, rhs):
    if not team:
        return True
    rhs_vals = {tuple(1 if w in V[q] else 0 for q in rhs) for w in team}
    for w in team:
        if tuple(1 if w in V[p] else 0 for p in lhs) not in rhs_vals:
            return False
    return True


def all_subsets(fset):
    lst = tuple(fset)
    n = len(lst)
    for mask in range(1 << n):
        yield frozenset(lst[i] for i in range(n) if (mask >> i) & 1)


def eval_lax_literal(W, R, V, team, phi):
    """Exact brute-force literal lax semantics evaluator."""
    team = frozenset(team)

    @lru_cache(maxsize=None)
    def ev(T, f):
        op = f[0]
        if op == "P":
            return T.issubset(V[f[1]])
        if op == "NP":
            return T.isdisjoint(V[f[1]])
        if op == "FLAT_OR":
            for w in T:
                ok = False
                for lit in f[1]:
                    if (lit[0] == "P" and w in V[lit[1]]) or (lit[0] == "NP" and w not in V[lit[1]]):
                        ok = True
                        break
                if not ok:
                    return False
            return True
        if op == "INC":
            return eval_inc_team(V, T, f[1], f[2])
        if op == "AND":
            return ev(T, f[1]) and ev(T, f[2])
        if op == "OR":
            # Lax: T = T1 U T2 (not necessarily disjoint)
            t_list = tuple(T)
            m = len(t_list)
            # Each w in T can be in T1 only (1), T2 only (2), or both (3) -> 3^m choices
            for choices in product((1, 2, 3), repeat=m):
                t1 = frozenset(t_list[i] for i in range(m) if choices[i] & 1)
                t2 = frozenset(t_list[i] for i in range(m) if choices[i] & 2)
                if ev(t1, f[1]) and ev(t2, f[2]):
                    return True
            return False
        if op == "BOX":
            return ev(image_R(R, T), f[1])
        if op == "DIA":
            # Lax: exists S <= R[T] such that forall w in T, R[w] & S != empty, and S |= f[1]
            if not T:
                return True
            for w in T:
                if not R[w]:
                    return False
            rt = image_R(R, T)
            for S in all_subsets(rt):
                if all(not R[w].isdisjoint(S) for w in T):
                    if ev(S, f[1]):
                        return True
            return False
        raise ValueError(op)

    return ev(team, phi)


def eval_strict_literal(W, R, V, team, phi):
    """Exact brute-force literal strict semantics evaluator."""
    team = frozenset(team)

    @lru_cache(maxsize=None)
    def ev(T, f):
        op = f[0]
        if op == "P":
            return T.issubset(V[f[1]])
        if op == "NP":
            return T.isdisjoint(V[f[1]])
        if op == "FLAT_OR":
            for w in T:
                ok = False
                for lit in f[1]:
                    if (lit[0] == "P" and w in V[lit[1]]) or (lit[0] == "NP" and w not in V[lit[1]]):
                        ok = True
                        break
                if not ok:
                    return False
            return True
        if op == "INC":
            return eval_inc_team(V, T, f[1], f[2])
        if op == "AND":
            return ev(T, f[1]) and ev(T, f[2])
        if op == "OR":
            # Strict: disjoint partition T = T1 U T2
            for T1 in all_subsets(T):
                T2 = T - T1
                if ev(T1, f[1]) and ev(T2, f[2]):
                    return True
            return False
        if op == "BOX":
            return ev(image_R(R, T), f[1])
        if op == "DIA":
            # Strict: choice function f: T -> W with f(w) in R[w], f(T) |= f[1]
            if not T:
                return True
            t_list = tuple(T)
            succs = [tuple(R[w]) for w in t_list]
            if any(len(s) == 0 for s in succs):
                return False
            seen = set()
            for img_tuple in product(*succs):
                S = frozenset(img_tuple)
                if S not in seen:
                    seen.add(S)
                    if ev(S, f[1]):
                        return True
            return False
        raise ValueError(op)

    return ev(team, phi)


# ---------------------------------------------------------------------------
# Lax polynomial-time labeling algorithm (Hella et al. Lemma 22) + Pruning
# ---------------------------------------------------------------------------

def maxsub_literal(V, subset, lit):
    op = lit[0]
    if op == "P":
        return frozenset(w for w in subset if w in V[lit[1]])
    if op == "NP":
        return frozenset(w for w in subset if w not in V[lit[1]])
    if op == "FLAT_OR":
        out = set()
        for w in subset:
            for sublit in lit[1]:
                if (sublit[0] == "P" and w in V[sublit[1]]) or (sublit[0] == "NP" and w not in V[sublit[1]]):
                    out.add(w)
                    break
        return frozenset(out)
    if op == "INC":
        lhs, rhs = lit[1], lit[2]
        cur = set(subset)
        while True:
            rhs_vals = {tuple(1 if w in V[q] else 0 for q in rhs) for w in cur}
            nxt = {w for w in cur if tuple(1 if w in V[p] else 0 for p in lhs) in rhs_vals}
            if len(nxt) == len(cur):
                return frozenset(cur)
            cur = nxt
    raise ValueError(op)


def plemma_trace(W, R, V, team, phi, min_stages=0):
    """Run Lemma 22 labeling algorithm; return (nodes, root, trace) where trace[i][oid] = f_i(oid)."""
    nodes, root = collect_subocc(phi)
    W_all = frozenset(W)
    T = frozenset(team)
    f0 = [W_all for _ in nodes]
    trace = [f0]
    i = 0
    while True:
        # Odd stage i+1 (bottom-up)
        i += 1
        prev = trace[-1]
        cur = [None] * len(nodes)
        for oid, f, ch in nodes:
            op = f[0]
            if op in ("P", "NP", "INC", "FLAT_OR"):
                cur[oid] = maxsub_literal(V, prev[oid], f)
            elif op == "AND":
                cur[oid] = prev[oid] & cur[ch[0]] & cur[ch[1]]
            elif op == "OR":
                cur[oid] = cur[ch[0]] | cur[ch[1]]
            elif op == "DIA":
                cset = cur[ch[0]]
                cur[oid] = frozenset(w for w in prev[oid] if not R[w].isdisjoint(cset))
            elif op == "BOX":
                cset = cur[ch[0]]
                cur[oid] = frozenset(w for w in prev[oid] if R[w].issubset(cset))
            else:
                raise ValueError(op)
        trace.append(cur)

        # Even stage i+1 (top-down)
        i += 1
        prev = trace[-1]
        cur2 = [None] * len(nodes)
        cur2[root] = prev[root] & T
        for oid in range(len(nodes) - 1, -1, -1):
            _, f, ch = nodes[oid]
            op = f[0]
            if op == "AND":
                cur2[ch[0]] = cur2[oid]
                cur2[ch[1]] = cur2[oid]
            elif op == "OR":
                cur2[ch[0]] = prev[ch[0]] & cur2[oid]
                cur2[ch[1]] = prev[ch[1]] & cur2[oid]
            elif op in ("DIA", "BOX"):
                img = image_R(R, cur2[oid])
                cur2[ch[0]] = prev[ch[0]] & img
        trace.append(cur2)

        if i >= min_stages and trace[-1] == trace[-2] and trace[-2] == trace[-3]:
            break
    return nodes, root, trace


def prune_lax_countermodel(W, R, V, w0, phi):
    """Lemma 3.2: Stage-Indexed Witness-Child Pruning on a finite tree countermodel."""
    nodes, root, trace = plemma_trace(W, R, V, {w0}, phi)
    f_inf = trace[-1]
    assert w0 not in f_inf[root], "Input is not a lax countermodel"

    box_occs = [(oid, ch[0]) for oid, f, ch in nodes if f[0] == "BOX"]
    d = modal_depth(phi)

    # Precompute witness child v*(w, Box theta) when die(w, Box theta) is odd
    witness = {}
    for w in W:
        for box_oid, child_oid in box_occs:
            if w not in f_inf[box_oid]:
                # Find earliest stage i >= 1 where w not in trace[i][box_oid]
                die = None
                for st in range(1, len(trace)):
                    if w not in trace[st][box_oid]:
                        die = st
                        break
                assert die is not None
                if die & 1:
                    # Odd elimination stage: exists v in R[w] \ trace[die][child_oid]
                    bad_children = sorted(v for v in R[w] if v not in trace[die][child_oid])
                    assert bad_children, "Missing odd-stage Box witness child"
                    witness[(w, box_oid)] = bad_children[0]

    # Top-down BFS keeping at most m_Box witness children per kept node
    W_keep = {w0}
    frontier = [w0]
    for _ in range(d):
        nxt = []
        for w in frontier:
            for box_oid, _ in box_occs:
                if (w, box_oid) in witness:
                    v = witness[(w, box_oid)]
                    if v not in W_keep:
                        W_keep.add(v)
                        nxt.append(v)
        frontier = nxt

    Wp = frozenset(W_keep)
    Rp = {w: frozenset(v for v in R[w] if v in Wp) for w in Wp}
    Vp = {p: set(w for w in s if w in Wp) for p, s in V.items()}
    return Wp, Rp, Vp, nodes, root, trace, len(box_occs)


# ---------------------------------------------------------------------------
# Suite 1: Lax Lemma 22 cross-check + Lemma 3.2 Stage-Indexed Pruning
# ---------------------------------------------------------------------------

def make_random_tree(rng, depth, max_branch, props):
    W = [0]
    R = {0: set()}
    layers = [[0]]
    for _ in range(depth):
        nxt = []
        for u in layers[-1]:
            deg = rng.rand_below(max_branch + 1)
            for _ in range(deg):
                v = len(W)
                W.append(v)
                R[v] = set()
                R[u].add(v)
                nxt.append(v)
        layers.append(nxt)
    R_frozen = {w: frozenset(s) for w, s in R.items()}
    V = {p: {w for w in W if rng.bit()} for p in props}
    return W, R_frozen, V


def suite_1_lax_pruning():
    rng = IntRNG(0x16090695)
    props = ("p", "q", "r")

    # 1A: Cross-check Lemma 22 labeling algorithm vs literal brute-force lax evaluator
    formulas_1a = [
        BOX(OR(AND(P("p"), INC(("p",), ("r",))), AND(P("q"), INC(("q",), ("r",))))),
        OR(DIA(INC(("p", "q"), ("q", "r"))), BOX(AND(P("p"), DIA(INC(("q",), ("p",)))))),
        AND(BOX(OR(INC(("p",), ("q",)), NP("r"))), DIA(BOX(INC(("p", "r"), ("q", "p"))))),
        BOX(OR(BOX(INC(("p",), ("q",))), DIA(AND(P("q"), INC(("r",), ("p",)))))),
    ]
    checked_1a = 0
    for trial in range(40):
        # Small models (<= 6 worlds) so literal brute-force lax evaluator is fast
        n_w = 3 + rng.rand_below(4)
        W = list(range(n_w))
        R = {w: frozenset(v for v in W if rng.rand_below(3) == 0) for w in W}
        V = {p: {w for w in W if rng.bit()} for p in props}
        T = frozenset(w for w in W if rng.bit())
        phi = formulas_1a[trial & 3]
        lit_res = eval_lax_literal(W, R, V, T, phi)
        _, root, tr = plemma_trace(W, R, V, T, phi)
        alg_res = (tr[-1][root] == T)
        assert lit_res == alg_res, f"Lax mismatch at trial {trial}: {lit_res} vs {alg_res}"
        checked_1a += 1

    # 1B: Test Stage-Indexed Witness-Child Pruning on 60 high-branching tree countermodels
    #     Verify BOTH size bound |W'| <= sum_{t=0}^d m_Box^t AND stage-by-stage invariant
    #     f'_i(psi) <= f_i(psi) & W' for EVERY stage i and EVERY occurrence psi!
    formulas_1b = [
        # m_Box = 2, d = 2
        BOX(OR(AND(P("p"), BOX(INC(("p", "q"), ("q", "r")))), AND(NP("p"), INC(("q",), ("r",))))),
        # m_Box = 3, d = 2
        OR(BOX(AND(INC(("p",), ("q",)), BOX(P("r")))), BOX(AND(P("p"), NP("q")))),
        # m_Box = 2, d = 3 (with nested DIA + BOX + INC)
        BOX(AND(DIA(INC(("p",), ("q",))), BOX(OR(P("r"), DIA(INC(("p", "q"), ("r", "p"))))))),
    ]
    pruned_count = 0
    max_orig = 0
    max_pruned = 0
    for f_idx, phi in enumerate(formulas_1b):
        d = modal_depth(phi)
        found = 0
        attempts = 0
        while found < 20 and attempts < 800:
            attempts += 1
            W, R, V = make_random_tree(rng, d, 5 if d == 2 else 3, props)
            _, root, tr_check = plemma_trace(W, R, V, {0}, phi)
            if 0 in tr_check[-1][root]:
                continue
            Wp, Rp, Vp, nodes, root, tr_orig, m_box = prune_lax_countermodel(W, R, V, 0, phi)
            # Compute exact size bound sum_{t=0}^d m_Box^t using integer multiplication
            bound = 0
            pow_m = 1
            for _ in range(d + 1):
                bound += pow_m
                pow_m *= m_box
            assert len(Wp) <= bound, f"Size bound violated: {len(Wp)} > {bound}"

            # Run Lemma 22 on pruned model to at least len(tr_orig) stages & extend orig if needed
            _, _, tr_p = plemma_trace(Wp, Rp, Vp, {0}, phi, min_stages=len(tr_orig))
            # Check stage-by-stage invariant f'_i(psi) <= f_i(psi) & W'
            for st in range(len(tr_p)):
                orig_st = tr_orig[st] if st < len(tr_orig) else tr_orig[-1]
                p_st = tr_p[st]
                for oid in range(len(nodes)):
                    assert p_st[oid].issubset(orig_st[oid] & Wp), (
                        f"Invariant failed at formula {f_idx}, stage {st}, oid {oid}"
                    )
            assert 0 not in tr_p[-1][root], "Pruned model failed to remain a countermodel!"
            if len(Wp) <= 7:
                assert not eval_lax_literal(Wp, Rp, Vp, {0}, phi), "Literal lax check disagreed!"
            if len(W) > max_orig:
                max_orig = len(W)
            if len(Wp) > max_pruned:
                max_pruned = len(Wp)
            found += 1
            pruned_count += 1
        assert found == 20, f"Only found {found} countermodels for formula {f_idx}"

    print(
        f"Suite 1 PASS: lax cross-check={checked_1a}/40, "
        f"pruned countermodels={pruned_count}/60 (max |W|={max_orig} -> max |W'|={max_pruned}), "
        f"stage invariant 100% verified."
    )


# ---------------------------------------------------------------------------
# Suite 2: Remark 4.1 (Theta separation), Example 20, & Lemma 4.2 Reflection
# ---------------------------------------------------------------------------

def canonical_tp_k(W, R, V, props, d):
    """Compute layered (Phi, d)-canonical DAG C(Phi, d) induced by K and maps tp_0..tp_d."""
    # tp[k][w] = canonical node at layer L_{d-k}
    tp = [{} for _ in range(d + 1)]
    for w in W:
        sig = frozenset(p for p in props if w in V[p])
        tp[0][w] = (d, sig)
    for k in range(1, d + 1):
        layer = d - k
        for w in W:
            sig = frozenset(p for p in props if w in V[p])
            succ_types = frozenset(tp[k - 1][v] for v in R[w])
            tp[k][w] = (layer, sig, succ_types)

    # Collect all canonical nodes reachable from layer 0
    nodes_set = set()
    for k in range(d + 1):
        nodes_set.update(tp[k].values())
    node_list = sorted(nodes_set, key=lambda x: (x[0], str(x)))
    idx_of = {nd: i for i, nd in enumerate(node_list)}
    W_c = list(range(len(node_list)))
    R_c = {}
    V_c = {p: set() for p in props}
    for i, nd in enumerate(node_list):
        sig = nd[1]
        for p in sig:
            V_c[p].add(i)
        if len(nd) == 3:
            R_c[i] = frozenset(idx_of[ch] for ch in nd[2])
        else:
            R_c[i] = frozenset()
    tp_idx = [{w: idx_of[tp[k][w]] for w in W} for k in range(d + 1)]
    return W_c, R_c, V_c, tp_idx


def suite_2_separation_and_reflection():
    # 2A: Remark 4.1 — Explicit depth-1 formula Theta in VAL(MInc) \ VAL(MInc_s)
    gamma = OR(AND(P("p"), INC(("p",), ("r",))), AND(P("q"), INC(("q",), ("r",))))
    allowed_leaf = OR(
        AND(P("p"), NP("q"), NP("r")),
        AND(P("p"), P("q"), P("r")),
        AND(NP("p"), P("q"), NP("r")),
    )
    sigma = AND(DIA(AND(P("p"), P("q"), P("r"))), BOX(allowed_leaf))
    # sigma_bot = NNF of ~sigma
    bad_leaf = AND(
        OR(NP("p"), P("q"), P("r")),
        OR(NP("p"), NP("q"), NP("r")),
        OR(P("p"), NP("q"), P("r")),
    )
    sigma_bot = OR(BOX(OR(NP("p"), NP("q"), NP("r"))), DIA(bad_leaf))
    theta = OR(sigma_bot, AND(sigma, BOX(gamma)))

    # 4-world strict countermodel K0: w0 -> {s1=(1,0,0), s2=(1,1,1), s3=(0,1,0)}
    W0 = [0, 1, 2, 3]
    R0 = {0: frozenset({1, 2, 3}), 1: frozenset(), 2: frozenset(), 3: frozenset()}
    V0 = {"p": {1, 2}, "q": {2, 3}, "r": {2}}
    assert eval_lax_literal(W0, R0, V0, {0}, theta), "Theta should hold lax on K0"
    assert not eval_strict_literal(W0, R0, V0, {0}, theta), "Theta must fail strict on K0"

    # Exhaustively verify Theta holds under LAX semantics for ALL 2^8 = 256 possible
    # successor-valuation subsets R[w0] <= {0,1}^3 (sufficient by union closure + md=1)
    for mask in range(1 << 8):
        W_t = [0]
        succs = set()
        V_t = {"p": set(), "q": set(), "r": set()}
        for pat in range(8):
            if (mask >> pat) & 1:
                wid = len(W_t)
                W_t.append(wid)
                succs.add(wid)
                if pat & 1:
                    V_t["p"].add(wid)
                if (pat >> 1) & 1:
                    V_t["q"].add(wid)
                if (pat >> 2) & 1:
                    V_t["r"].add(wid)
        R_t = {w: (frozenset(succs) if w == 0 else frozenset()) for w in W_t}
        assert eval_lax_literal(W_t, R_t, V_t, {0}, theta), f"Theta failed lax at mask={mask}"

    # 2B: Example 20 — strict tree unraveling FAILS to preserve countermodel
    # Model K_ex: w1 -> {s1, s2}, w2 -> {s2}, w3 -> {s2, s3}
    W_ex = [0, 1, 2, 3, 4, 5]  # 0=w1, 1=w2, 2=w3, 3=s1, 4=s2, 5=s3
    R_ex = {
        0: frozenset({3, 4}),
        1: frozenset({4}),
        2: frozenset({4, 5}),
        3: frozenset(),
        4: frozenset(),
        5: frozenset(),
    }
    V_ex = {"p": {3, 4}, "q": {4, 5}, "r": {4}}
    box_gamma = BOX(gamma)
    for wi in (0, 1, 2):
        assert eval_strict_literal(W_ex, R_ex, V_ex, {wi}, box_gamma)
    assert not eval_strict_literal(W_ex, R_ex, V_ex, {0, 1, 2}, box_gamma)
    # Tree unraveling duplicates s2 into 4a (under w1), 4b (under w2), 4c (under w3)
    W_unr = [0, 1, 2, 3, 4, 5, 6, 7]  # 4=s2a, 5=s2b, 6=s2c, 7=s3
    R_unr = {
        0: frozenset({3, 4}),
        1: frozenset({5}),
        2: frozenset({6, 7}),
        3: frozenset(), 4: frozenset(), 5: frozenset(), 6: frozenset(), 7: frozenset(),
    }
    V_unr = {"p": {3, 4, 5, 6}, "q": {4, 5, 6, 7}, "r": {4, 5, 6}}
    assert eval_strict_literal(W_unr, R_unr, V_unr, {0, 1, 2}, box_gamma), "Unraveling should satisfy Box gamma!"

    # 2C: Lemma 4.2 — Layered Canonical Reflection Lemma across 60 random cyclic/DAG models
    rng = IntRNG(0x20190410)
    props = ("p", "q", "r")
    refl_formulas = [
        BOX(gamma),
        OR(DIA(INC(("p",), ("q",))), BOX(OR(P("r"), INC(("p", "q"), ("q", "r"))))),
        BOX(OR(DIA(INC(("p",), ("r",))), AND(P("q"), INC(("q",), ("p",))))),
        DIA(OR(AND(P("p"), INC(("p",), ("q",))), AND(NP("p"), INC(("q",), ("r",))))),
    ]
    checked_refl = 0
    for trial in range(60):
        n_w = 3 + rng.rand_below(4)  # 3..6 worlds, arbitrary cycles allowed!
        W = list(range(n_w))
        R = {w: frozenset(v for v in W if rng.rand_below(3) == 0) for w in W}
        V = {p: {w for w in W if rng.bit()} for p in props}
        T = frozenset(w for w in W if rng.bit())
        phi = refl_formulas[trial & 3]
        d = modal_depth(phi)
        W_c, R_c, V_c, tp_idx = canonical_tp_k(W, R, V, props, d)
        T_c = frozenset(tp_idx[d][w] for w in T)
        sat_c = eval_strict_literal(W_c, R_c, V_c, T_c, phi)
        sat_k = eval_strict_literal(W, R, V, T, phi)
        # Reflection: sat_c => sat_k (equivalently: not sat_k => not sat_c)
        assert (not sat_c) or sat_k, f"Reflection Lemma violated at trial {trial}!"
        checked_refl += 1

    print(
        f"Suite 2 PASS: Theta lax-valid 256/256 & strict-invalid verified; "
        f"Example 20 unraveling failure confirmed; Reflection Lemma {checked_refl}/60 verified."
    )


# ---------------------------------------------------------------------------
# Suite 3: Theorem 4.3, Lemma 4.4, Lemma 4.5 — Core+Absorption Verifier
# ---------------------------------------------------------------------------

def has_injective_preimage_matching(R, C_child, C_parent):
    """Deterministic polynomial-time Kuhn bipartite matching:
    exists injective g: C_child -> C_parent with (g(v), v) in R?"""
    if len(C_child) > len(C_parent):
        return False
    child_list = tuple(C_child)
    parent_list = tuple(C_parent)
    adj = {v: [w for w in parent_list if v in R[w]] for v in child_list}
    match_parent = {}

    def dfs(v, visited):
        for w in adj[v]:
            if w in visited:
                continue
            visited.add(w)
            if w not in match_parent or dfs(match_parent[w], visited):
                match_parent[w] = v
                return True
        return False

    for v in child_list:
        if not dfs(v, set()):
            return False
    return True


def compute_abs_sets(W, R, V, nodes, Q_map):
    """Compute A[oid] = Abs_K(Q_vec; oid) bottom-up in poly(|W|+|phi|) time."""
    W_all = frozenset(W)
    A = [None] * len(nodes)
    for oid, f, ch in nodes:
        op = f[0]
        if op == "P":
            A[oid] = frozenset(V[f[1]])
        elif op == "NP":
            A[oid] = W_all - frozenset(V[f[1]])
        elif op == "INC":
            lhs = f[1]
            Qi = Q_map[oid]
            A[oid] = frozenset(
                w for w in W if tuple(1 if w in V[p] else 0 for p in lhs) in Qi
            )
        elif op == "AND":
            A[oid] = A[ch[0]] & A[ch[1]]
        elif op == "OR":
            A[oid] = A[ch[0]] | A[ch[1]]
        elif op == "BOX":
            cA = A[ch[0]]
            A[oid] = frozenset(w for w in W if R[w].issubset(cA))
        elif op == "DIA":
            cA = A[ch[0]]
            A[oid] = frozenset(w for w in W if not R[w].isdisjoint(cA))
        else:
            raise ValueError(op)
    return A


def core_budget(nodes):
    K = [0] * len(nodes)
    for oid, f, ch in nodes:
        op = f[0]
        if op in ("P", "NP"):
            K[oid] = 0
        elif op == "INC":
            K[oid] = 1 << len(f[1])
        elif op in ("AND", "OR"):
            K[oid] = K[ch[0]] + K[ch[1]]
        elif op in ("BOX", "DIA"):
            K[oid] = K[ch[0]]
        else:
            raise ValueError(op)
    return K


def eval_strict_core_verifier(W, R, V, team, phi):
    """Lemma 4.5 deterministic Core+Absorption verifier (returns (bool, cert_or_None)).
    Uses bottom-up DP over valid cores C_oid <= A_oid of size <= K(oid) for each Q_vec."""
    T = frozenset(team)
    nodes, root = collect_subocc(phi)
    K = core_budget(nodes)
    inc_oids = [oid for oid, f, _ in nodes if f[0] == "INC"]

    # Enumerate RHS profiles Q_i <= {0,1}^{k_i} that can actually arise in W
    Q_choices = []
    for oid in inc_oids:
        rhs = nodes[oid][1][2]
        realized = sorted({tuple(1 if w in V[q] else 0 for q in rhs) for w in W})
        q_list = []
        for mask in range(1 << len(realized)):
            q_list.append(frozenset(realized[i] for i in range(len(realized)) if (mask >> i) & 1))
        Q_choices.append(q_list)

    for q_tuple in product(*Q_choices):
        Q_map = {inc_oids[i]: q_tuple[i] for i in range(len(inc_oids))}
        A = compute_abs_sets(W, R, V, nodes, Q_map)
        if not T.issubset(A[root]):
            continue

        # Compute valid small cores C_oid <= A[oid] (|C_oid| <= K[oid]) bottom-up
        # (Exact decision procedure implementing conditions (1)-(7) of Lemma 4.5!)
        valid_cores = [set() for _ in nodes]
        possible = True
        for oid, f, ch in nodes:
            op = f[0]
            A_list = sorted(A[oid])
            k_cap = K[oid]
            if op in ("P", "NP"):
                valid_cores[oid] = {frozenset()}
            elif op == "INC":
                Qi = Q_map[oid]
                rhs = f[2]
                # Every subset C <= A[oid] of size <= k_cap covering Qi
                # (Minimal sufficient: pick 1 world per b in Qi, then allow supersets <= k_cap)
                by_val = {}
                for w in A_list:
                    val = tuple(1 if w in V[q] else 0 for q in rhs)
                    if val in Qi:
                        by_val.setdefault(val, []).append(w)
                if len(by_val) < len(Qi):
                    possible = False
                    break
                if not Qi:
                    valid_cores[oid] = {frozenset()}
                else:
                    vals_ord = sorted(Qi)
                    for picks in product(*(by_val[b] for b in vals_ord)):
                        valid_cores[oid].add(frozenset(picks))
            elif op == "AND":
                cset = set()
                for c1 in valid_cores[ch[0]]:
                    if not c1.issubset(A[oid]):
                        continue
                    for c2 in valid_cores[ch[1]]:
                        if not c2.issubset(A[oid]):
                            continue
                        u = c1 | c2
                        if len(u) <= k_cap:
                            cset.add(u)
                valid_cores[oid] = cset
            elif op == "OR":
                cset = set()
                for c1 in valid_cores[ch[0]]:
                    for c2 in valid_cores[ch[1]]:
                        if c1.isdisjoint(c2):
                            u = c1 | c2
                            if len(u) <= k_cap:
                                cset.add(u)
                valid_cores[oid] = cset
            elif op == "BOX":
                cset = set()
                # For each valid C_child, pick parents in A[oid] covering C_child
                for c_ch in valid_cores[ch[0]]:
                    c_ch_list = sorted(c_ch)
                    if not c_ch_list:
                        cset.add(frozenset())
                        continue
                    parents_of = [[w for w in A_list if v in R[w]] for v in c_ch_list]
                    if any(not ps for ps in parents_of):
                        continue
                    for picks in product(*parents_of):
                        u = frozenset(picks)
                        if len(u) <= k_cap:
                            cset.add(u)
                valid_cores[oid] = cset
            elif op == "DIA":
                cset = set()
                # Check all subsets C <= A[oid] of size == |C_child| (<= k_cap) with bipartite matching!
                child_cores = valid_cores[ch[0]]
                by_size = {}
                for c_ch in child_cores:
                    by_size.setdefault(len(c_ch), []).append(c_ch)
                for sz, ch_list in by_size.items():
                    if sz > k_cap or sz > len(A_list):
                        continue
                    for cand in combinations(A_list, sz):
                        cand_fs = frozenset(cand)
                        for c_ch in ch_list:
                            if has_injective_preimage_matching(R, c_ch, cand_fs):
                                cset.add(cand_fs)
                                break
                valid_cores[oid] = cset
            if not valid_cores[oid]:
                possible = False
                break

        if not possible:
            continue
        for c_root in valid_cores[root]:
            if c_root.issubset(T):
                return True, (Q_map, c_root, A[root])
    return False, None


def suite_3_core_absorption_and_minimality():
    rng = IntRNG(0xCAFEBABE)
    props = ("p", "q", "r")
    formulas = [
        OR(AND(P("p"), INC(("p",), ("r",))), AND(P("q"), INC(("q",), ("r",)))),
        BOX(OR(AND(P("p"), INC(("p",), ("r",))), AND(P("q"), INC(("q",), ("r",))))),
        DIA(OR(AND(P("p"), INC(("p",), ("q",))), AND(NP("p"), INC(("q",), ("r",))))),
        OR(DIA(INC(("p",), ("q",))), BOX(INC(("q",), ("r",)))),
        AND(DIA(INC(("p",), ("q",))), BOX(OR(P("r"), INC(("p",), ("r",))))),
    ]

    # 3A: Cross-check Core+Absorption verifier vs literal brute-force strict semantics
    #     on 120 random (K, T, phi) instances (incl. empty teams & dead ends!)
    #     AND verify Sandwich Property for every satisfied instance!
    checked = 0
    sandwich_checks = 0
    for trial in range(120):
        n_w = 2 + rng.rand_below(4)  # 2..5 worlds
        W = list(range(n_w))
        R = {w: frozenset(v for v in W if rng.rand_below(3) == 0) for w in W}
        V = {p: {w for w in W if rng.bit()} for p in props}
        if trial < 5:
            T = frozenset()  # explicit empty-team trials
        else:
            T = frozenset(w for w in W if rng.bit())
        phi = formulas[rng.rand_below(len(formulas))]
        lit_sat = eval_strict_literal(W, R, V, T, phi)
        core_sat, cert = eval_strict_core_verifier(W, R, V, T, phi)
        assert lit_sat == core_sat, (
            f"Core verifier mismatch at trial {trial}: lit={lit_sat}, core={core_sat}, W={W}, R={R}, V={V}, T={T}, phi={phi}"
        )
        if core_sat:
            _, C_root, A_root = cert
            assert C_root.issubset(T) and T.issubset(A_root)
            # Exhaustively verify Sandwich Property for ALL S' with C_root <= S' <= A_root!
            extra = A_root - C_root
            for sub in all_subsets(extra):
                Sp = C_root | sub
                assert eval_strict_literal(W, R, V, Sp, phi), (
                    f"Sandwich property FAILED at trial {trial}: C={C_root}, S'={Sp}, A={A_root}"
                )
                sandwich_checks += 1
        checked += 1

    # 3B: Verify Team-Minimality & Edge-Minimality Absorption Isolation (Lemma 4.4)
    #     on Example 20 (team-minimal) and K0 (edge-minimal)
    gamma = OR(AND(P("p"), INC(("p",), ("r",))), AND(P("q"), INC(("q",), ("r",))))
    box_gamma = BOX(gamma)

    # Team-minimal layered DAG: Example 20 (T = {0, 1, 2}, L0={0,1,2}, L1={3,4,5})
    W_ex = [0, 1, 2, 3, 4, 5]
    R_ex = {
        0: frozenset({3, 4}), 1: frozenset({4}), 2: frozenset({4, 5}),
        3: frozenset(), 4: frozenset(), 5: frozenset(),
    }
    V_ex = {"p": {3, 4}, "q": {4, 5}, "r": {4}}
    T_ex = frozenset({0, 1, 2})
    # Note: remove world 1 (since {0, 2} ALREADY falsifies Box gamma!) to get TRUE team-minimal T_min = {0, 2}!
    T_min = frozenset({0, 2})
    assert not eval_strict_literal(W_ex, R_ex, V_ex, T_min, box_gamma)
    seen_abs = set()
    for w in T_min:
        ok, cert = eval_strict_core_verifier(W_ex, R_ex, V_ex, T_min - {w}, box_gamma)
        assert ok
        _, _, A_root = cert
        assert (A_root & T_min) == (T_min - {w}), f"Team isolation failed for {w}: {A_root & T_min}"
        seen_abs.add(A_root & T_min)
    assert len(seen_abs) == len(T_min)

    # Edge-minimal layered DAG: K0 (w0=0 -> {s1=1, s2=2, s3=3}) for Theta (Remark 4.1)!
    # All 3 edges (0,1), (0,2), (0,3) are genuinely minimal and exercise BOTH Q-variation
    # and active-box-set J^(e) variation in Lemma 4.4!
    allowed_leaf = OR(
        AND(P("p"), NP("q"), NP("r")),
        AND(P("p"), P("q"), P("r")),
        AND(NP("p"), P("q"), NP("r")),
    )
    bad_leaf = AND(
        OR(NP("p"), P("q"), P("r")),
        OR(NP("p"), NP("q"), NP("r")),
        OR(P("p"), NP("q"), P("r")),
    )
    box_not_all1 = BOX(OR(NP("p"), NP("q"), NP("r")))
    sigma_bot = OR(box_not_all1, DIA(bad_leaf))
    box_allowed = BOX(allowed_leaf)
    sigma = AND(DIA(AND(P("p"), P("q"), P("r"))), box_allowed)
    theta_right = AND(sigma, box_gamma)
    theta = OR(sigma_bot, theta_right)

    W0 = [0, 1, 2, 3]
    R0 = {0: frozenset({1, 2, 3}), 1: frozenset(), 2: frozenset(), 3: frozenset()}
    V0 = {"p": {1, 2}, "q": {2, 3}, "r": {2}}
    assert not eval_strict_literal(W0, R0, V0, {0}, theta)
    nodes_th, _ = collect_subocc(theta)
    box_oids = [(oid, ch[0], f) for oid, f, ch in nodes_th if f[0] == "BOX"]
    seen_edge_keys = set()
    for v in sorted(R0[0]):
        Re = dict(R0)
        Re[0] = R0[0] - {v}
        ok, cert = eval_strict_core_verifier(W0, Re, V0, {0}, theta)
        assert ok, f"Edge (0,{v}) was not minimal for Theta!"
        Q_map, _, _ = cert
        # Determine exact active depth-0 box occurrences J^(e) at world 0:
        if eval_strict_literal(W0, Re, V0, {0}, sigma_bot):
            J_boxes = [oid for oid, _, f in box_oids if f == box_not_all1]
        else:
            assert eval_strict_literal(W0, Re, V0, {0}, theta_right)
            J_boxes = [oid for oid, _, f in box_oids if f in (box_allowed, box_gamma)]
        assert J_boxes, f"Expected active box for edge (0,{v})"
        A_e = compute_abs_sets(W0, R0, V0, nodes_th, Q_map)
        I_uv = frozenset(R0[0])
        for b_oid in J_boxes:
            ch_oid = nodes_th[b_oid][2][0]
            I_uv = I_uv & A_e[ch_oid]
        assert I_uv == (R0[0] - {v}), f"Edge isolation failed for (0,{v}): got {I_uv}"
        key = (frozenset(J_boxes), tuple(sorted((k, val) for k, val in Q_map.items())))
        seen_edge_keys.add(key)
    assert len(seen_edge_keys) == len(R0[0])

    print(
        f"Suite 3 PASS: Core+Absorption vs literal strict={checked}/120 exact, "
        f"Sandwich checks={sandwich_checks}, team- & edge-minimal absorption isolation verified."
    )


# ---------------------------------------------------------------------------
# Fast exact PLInc_s evaluator (with mathematically exact flat upper-mask pruning)
# Cross-checked against unpruned eval_strict_literal on small teams!
# ---------------------------------------------------------------------------

def make_plinc_s_eval(m, prop_masks):
    full = (1 << m) - 1

    @lru_cache(maxsize=None)
    def upper_mask(phi):
        op = phi[0]
        if op == "P":
            return prop_masks[phi[1]]
        if op == "NP":
            return full ^ prop_masks[phi[1]]
        if op == "FLAT_OR":
            sat = 0
            for lit in phi[1]:
                sat |= upper_mask(lit)
            return sat
        if op == "AND":
            return upper_mask(phi[1]) & upper_mask(phi[2])
        if op == "OR":
            return upper_mask(phi[1]) | upper_mask(phi[2])
        if op == "INC":
            return full
        raise ValueError(op)

    @lru_cache(maxsize=None)
    def ev(mask, phi):
        if (mask & ~upper_mask(phi)) != 0:
            return False
        op = phi[0]
        if op in ("P", "NP", "FLAT_OR"):
            return True
        if op == "AND":
            return ev(mask, phi[1]) and ev(mask, phi[2])
        if op == "OR":
            ma = upper_mask(phi[1])
            mb = upper_mask(phi[2])
            must_a = mask & ~mb
            free = (mask & ma) & ~must_a
            fsub = free
            while True:
                sub = must_a | fsub
                if ev(sub, phi[1]) and ev(mask ^ sub, phi[2]):
                    return True
                if fsub == 0:
                    break
                fsub = (fsub - 1) & free
            return False
        if op == "INC":
            lhs, rhs = phi[1], phi[2]
            if mask == 0:
                return True
            rhs_vals = set()
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                rhs_vals.add(tuple(1 if (prop_masks[q] & lsb) else 0 for q in rhs))
                tmp ^= lsb
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                if tuple(1 if (prop_masks[p] & lsb) else 0 for p in lhs) not in rhs_vals:
                    return False
                tmp ^= lsb
            return True
        raise ValueError(op)

    return ev


# ---------------------------------------------------------------------------
# Suite 4: Theorem 3 Building Blocks — Psi_miss^(1) & PLInc_s Binary Increment
# ---------------------------------------------------------------------------

def eval_psi_miss_exact(N, alpha_addrs, beta_sets):
    """Exact semantics of:
      Dia_s^N((beta -> ~in) & (p_top p <= alpha p)) OR_s Dia_s^N((beta -> in) & (p_top p <= alpha p))
    Each alpha world a_i has address in 0..(2^N-1); each beta world b_j has clean/dirty
    leaf bitmasks (A_mask, B_mask) where bit p of A_mask is 1 iff b_j has a (p, in=1) leaf
    and bit p of B_mask is 1 iff b_j has a (p, in=0) leaf.
    """
    num_a = len(alpha_addrs)
    for split in range(1 << num_a):
        left_p = 0
        right_p = 0
        for i in range(num_a):
            bit = 1 << alpha_addrs[i]
            if (split >> i) & 1:
                left_p |= bit
            else:
                right_p |= bit
        # Each beta world must either go Left (needs B_mask & left_p != 0)
        # or Right (needs A_mask & right_p != 0)
        all_ok = True
        for a_mask, b_mask in beta_sets:
            can_left = (b_mask & left_p) != 0
            can_right = (a_mask & right_p) != 0
            if not (can_left or can_right):
                all_ok = False
                break
        if all_ok:
            return True
    return False


def build_standalone_psi_inc(n):
    p_vars = tuple(f"p{j}" for j in range(n))
    q_vars = tuple(f"q{j}" for j in range(n))
    r_vars = tuple(f"r{j}" for j in range(n))

    match_alpha = INC(("p_top",) + p_vars, ("alpha",) + p_vars)
    eq0 = AND(FLAT_OR(P("alpha"), NP("in_bit")), match_alpha)
    eq1 = AND(FLAT_OR(P("alpha"), P("in_bit")), match_alpha)
    psi_E = AND(
        NP("is_zero"),
        INC(("p_top",) + r_vars, ("alpha",) + p_vars),
        OR(eq0, eq1),
    )
    p_side = AND(
        FLAT_OR(P("alpha"), P("beta2"), P("in_bit")),
        FLAT_OR(P("alpha"), P("beta1"), NP("in_bit")),
        NP("is_max"),
        match_alpha,
    )
    s_side = AND(
        FLAT_OR(P("alpha"), P("beta2"), NP("in_bit")),
        FLAT_OR(P("alpha"), P("beta1"), P("in_bit")),
        match_alpha,
    )
    psi_PS = AND(
        INC(("p_top", "p_bot"), ("beta1", "in_bit")),
        INC(("p_top", "p_top"), ("beta2", "in_bit")),
        INC(("p_top",) + q_vars, ("alpha",) + p_vars),
        OR(p_side, s_side),
    )
    conj1 = OR(psi_PS, psi_E)
    non_s = AND(NP("aux"), OR(p_side, eq0, eq1))
    match_alpha_no_aux = INC(("not_aux",) + p_vars, ("alpha",) + p_vars)
    s_core = AND(
        FLAT_OR(P("aux"), P("alpha"), P("beta2"), NP("in_bit")),
        FLAT_OR(P("aux"), P("alpha"), P("beta1"), P("in_bit")),
        match_alpha_no_aux,
        *(
            OR(
                AND(FLAT_OR(P("aux"), P(f"p{j}")), INC(("p_top",), ("aux",))),
                AND(FLAT_OR(P("aux"), NP(f"p{j}")), INC(("p_top",), ("aux",))),
            )
            for j in range(n)
        ),
    )
    conj2 = OR(non_s, s_core)
    return AND(OR(P("aux"), conj1), conj2)


def build_standalone_x_team(n, x1_list, x2_list):
    n_pos = 1 << n
    p_vars = [f"p{j}" for j in range(n)]
    q_vars = [f"q{j}" for j in range(n)]
    r_vars = [f"r{j}" for j in range(n)]
    pm = {
        k: 0
        for k in [
            "alpha", "beta1", "beta2", "in_bit", "aux", "not_aux",
            "p_top", "p_bot", "is_zero", "is_max",
        ]
        + p_vars + q_vars + r_vars
    }
    w = 0

    def set_addr(wid, addr, prefix):
        for j in range(n):
            if (addr >> j) & 1:
                pm[f"{prefix}{j}"] |= 1 << wid

    for idx in range(n_pos):
        pm["alpha"] |= 1 << w
        pm["not_aux"] |= 1 << w
        pm["p_top"] |= 1 << w
        if idx == 0:
            pm["is_zero"] |= 1 << w
        if idx == n_pos - 1:
            pm["is_max"] |= 1 << w
        set_addr(w, idx, "p")
        set_addr(w, idx, "q")
        set_addr(w, idx + 1 if idx < n_pos - 1 else idx, "r")
        w += 1

    for x1 in x1_list:
        for idx in range(n_pos):
            b1 = (x1 >> idx) & 1
            pm["beta1"] |= 1 << w
            pm["not_aux"] |= 1 << w
            pm["p_top"] |= 1 << w
            if b1:
                pm["in_bit"] |= 1 << w
            if idx == 0:
                pm["is_zero"] |= 1 << w
            if idx == n_pos - 1:
                pm["is_max"] |= 1 << w
            set_addr(w, idx, "p")
            set_addr(w, idx + 1 if (b1 and idx < n_pos - 1) else idx, "q")
            set_addr(w, idx + 1 if idx < n_pos - 1 else idx, "r")
            w += 1

    for x2 in x2_list:
        for idx in range(n_pos):
            b2 = (x2 >> idx) & 1
            pm["beta2"] |= 1 << w
            pm["not_aux"] |= 1 << w
            pm["p_top"] |= 1 << w
            if b2:
                pm["in_bit"] |= 1 << w
            if idx == 0:
                pm["is_zero"] |= 1 << w
            if idx == n_pos - 1:
                pm["is_max"] |= 1 << w
            set_addr(w, idx, "p")
            set_addr(w, idx, "q")
            set_addr(w, idx + 1 if idx < n_pos - 1 else idx, "r")
            w += 1

    pm["aux"] |= 1 << w
    pm["p_top"] |= 1 << w
    w += 1
    return w, pm


def suite_4_forcing_and_increment():
    # 4A: Psi_miss^(1) for N = 2 (2^(2^2) = 16 subsets)
    N = 2
    full_bits = (1 << (1 << N)) - 1  # 0b1111 = 15
    alpha_unique = [0, 1, 2, 3]
    clean_16 = [(s, full_bits ^ s) for s in range(16)]

    # Full 16 clean subsets FALSIFIES Psi_miss^(1)
    assert not eval_psi_miss_exact(N, alpha_unique, clean_16), "Full 16 must falsify Psi_miss"
    # Omitting ANY 1 of the 16 subsets SATISFIES Psi_miss^(1)
    for omit in range(16):
        sub15 = [clean_16[i] for i in range(16) if i != omit]
        assert eval_psi_miss_exact(N, alpha_unique, sub15), f"Omitting {omit} must satisfy Psi_miss"
    # Duplicating ANY 1 alpha world automatically SATISFIES Psi_miss^(1) even with all 16 subsets!
    for dup in range(4):
        assert eval_psi_miss_exact(N, alpha_unique + [dup], clean_16), f"Duplicate alpha {dup} must satisfy Psi_miss"
    # Adding a dirty "junk" beta world with conflicting leaves at p=0 STILL cannot hide a missing subset!
    dirty_world = (full_bits, full_bits)  # has BOTH in=0 and in=1 at all 4 addresses
    for omit in range(16):
        sub15_dirty = [clean_16[i] for i in range(16) if i != omit] + [dirty_world]
        assert eval_psi_miss_exact(N, alpha_unique, sub15_dirty), f"Dirty world hid missing subset {omit}!"

    # 4B: Cross-check fast bitmask PLInc_s evaluator vs unpruned literal strict evaluator on n=1
    psi_inc1 = build_standalone_psi_inc(1)
    for x1 in range(4):
        for x2 in range(4):
            m, pm = build_standalone_x_team(1, [x1], [x2])
            fast_res = make_plinc_s_eval(m, pm)((1 << m) - 1, psi_inc1)
            W = list(range(m))
            R = {w: frozenset() for w in W}
            V = {k: {w for w in W if (mask >> w) & 1} for k, mask in pm.items()}
            lit_res = eval_strict_literal(W, R, V, W, psi_inc1)
            assert fast_res == lit_res, f"Fast vs literal PLInc_s mismatch at ({x1},{x2})"
            assert fast_res == (x2 == x1 + 1)

    # 4C: Exhaustive 256/256 test for 4-bit binary increment (n = 2)
    psi_inc2 = build_standalone_psi_inc(2)
    accepted = []
    for x1 in range(16):
        for x2 in range(16):
            m, pm = build_standalone_x_team(2, [x1], [x2])
            if make_plinc_s_eval(m, pm)((1 << m) - 1, psi_inc2):
                accepted.append((x1, x2))
    assert accepted == [(x, x + 1) for x in range(15)], f"4-bit inc mismatch: {accepted}"

    # Check empty W1 and empty W2 both rejected!
    m_e1, pm_e1 = build_standalone_x_team(2, [], [5])
    assert not make_plinc_s_eval(m_e1, pm_e1)((1 << m_e1) - 1, psi_inc2)
    m_e2, pm_e2 = build_standalone_x_team(2, [5], [])
    assert not make_plinc_s_eval(m_e2, pm_e2)((1 << m_e2) - 1, psi_inc2)

    # 4D: Exhaustive multi-world W1/W2 resistance across ALL 15x15 = 225 non-empty subset pairs (n=1)
    for m1 in range(1, 16):
        x1s = [i for i in range(4) if (m1 >> i) & 1]
        for m2 in range(1, 16):
            x2s = [i for i in range(4) if (m2 >> i) & 1]
            m, pm = build_standalone_x_team(1, x1s, x2s)
            got = make_plinc_s_eval(m, pm)((1 << m) - 1, psi_inc1)
            want = (len(x1s) == 1 and len(x2s) == 1 and x2s[0] == x1s[0] + 1)
            assert got == want, f"Multi-world resistance failed at {x1s} vs {x2s}"

    print(
        "Suite 4 PASS: Psi_miss^(1) (16/16 omissions, 4/4 dup-alpha, 16/16 dirty-world resistance); "
        "PLInc_s 4-bit increment 256/256 exact; multi-world resistance 225/225 exact."
    )


# ---------------------------------------------------------------------------
# Suite 5: End-to-End 2EXP-TILING Reduction on a Concrete 4x4 (n=1) Grid
# ---------------------------------------------------------------------------

def build_psi_HV(n, axis):
    p_all = ("p0",) + tuple(f"p{j}" for j in range(1, n + 1))
    q_idx = tuple(f"q{j}" for j in range(1, n + 1))
    r_idx = tuple(f"r{j}" for j in range(1, n + 1))

    match_alpha = INC(("p_top",) + p_all, ("alpha",) + p_all)
    eq0 = AND(FLAT_OR(P("alpha"), NP("in_bit")), match_alpha)
    eq1 = AND(FLAT_OR(P("alpha"), P("in_bit")), match_alpha)
    p_side = AND(
        FLAT_OR(P("alpha"), P("beta2"), P("in_bit")),
        FLAT_OR(P("alpha"), P("beta1"), NP("in_bit")),
        NP("is_max"),
        match_alpha,
    )
    s_side = AND(
        FLAT_OR(P("alpha"), P("beta2"), NP("in_bit")),
        FLAT_OR(P("alpha"), P("beta1"), P("in_bit")),
        match_alpha,
    )

    if axis == "H":
        inc_half, eq_half, inc_p0_const, aux_prop = NP("p0"), P("p0"), "p_bot", "aux_x"
    else:
        inc_half, eq_half, inc_p0_const, aux_prop = P("p0"), NP("p0"), "p_top", "aux_y"

    psi_eq_half = OR(inc_half, AND(eq_half, OR(eq0, eq1)))
    psi_PS = AND(
        INC(("p_top", "p_bot"), ("beta1", "in_bit")),
        INC(("p_top", inc_p0_const) + q_idx, ("alpha",) + p_all),
        OR(p_side, s_side),
    )
    psi_E = AND(
        NP("is_zero"),
        INC(("p_top", inc_p0_const) + r_idx, ("alpha",) + p_all),
        OR(eq0, eq1),
    )
    psi_inc1 = OR(eq_half, AND(inc_half, OR(psi_PS, psi_E)))

    s_core = AND(
        FLAT_OR(P(aux_prop), inc_half),
        FLAT_OR(P(aux_prop), P("alpha"), P("beta2"), NP("in_bit")),
        FLAT_OR(P(aux_prop), P("alpha"), P("beta1"), P("in_bit")),
        match_alpha,
        *(
            OR(
                AND(FLAT_OR(P(aux_prop), P(f"p{j}")), INC(("p_top",), (aux_prop,))),
                AND(FLAT_OR(P(aux_prop), NP(f"p{j}")), INC(("p_top",), (aux_prop,))),
            )
            for j in range(1, n + 1)
        ),
    )
    psi_inc2 = OR(
        AND(eq_half, NP(aux_prop)),
        AND(inc_half, OR(p_side, eq0, eq1)),
        s_core,
    )
    return AND(psi_eq_half, psi_inc1, psi_inc2)


def build_psi_eq_all(n):
    p_all = ("p0",) + tuple(f"p{j}" for j in range(1, n + 1))
    match_alpha = INC(("p_top",) + p_all, ("alpha",) + p_all)
    eq0 = AND(FLAT_OR(P("alpha"), NP("in_bit")), match_alpha)
    eq1 = AND(FLAT_OR(P("alpha"), P("in_bit")), match_alpha)
    return OR(eq0, eq1)


def build_kripke_tiling_model(n, colors, grid_b1, grid_b2, omit_b1=None, extra_alpha_leaf=False):
    """Build the ACTUAL full 6-layer (depths 0..2N+1) Kripke model K_tau for n=1 (4x4 grid).
    grid_b1, grid_b2: dicts mapping (x, y) -> color in colors.
    Returns (W, R, V, r, U_alpha, U_beta1, U_beta2, leaves_of_depth_N1)."""
    N = n + 1
    n_idx = 1 << n
    props = (
        ["alpha", "beta1", "beta2", "beta", "in_bit", "p_top", "p_bot",
         "is_zero", "is_max", "aux_x", "aux_y"]
        + ["p0"] + [f"p{j}" for j in range(1, n + 1)]
        + [f"q{j}" for j in range(1, n + 1)]
        + [f"r{j}" for j in range(1, n + 1)]
        + [f"col_{c}" for c in colors]
    )
    W = []
    R = {}
    V = {p: set() for p in props}

    def new_world():
        wid = len(W)
        W.append(wid)
        R[wid] = set()
        return wid

    def add_edge(u, v):
        R[u].add(v)

    def mark_role(wid, role):
        V[role].add(wid)
        V["p_top"].add(wid)
        if role in ("beta1", "beta2"):
            V["beta"].add(wid)

    def set_leaf_props(wid, role, p0_bit, idx, in_val):
        mark_role(wid, role)
        if p0_bit:
            V["p0"].add(wid)
        if in_val:
            V["in_bit"].add(wid)
        if idx == 0:
            V["is_zero"].add(wid)
        if idx == n_idx - 1:
            V["is_max"].add(wid)
        if role == "alpha" and p0_bit == 1 and idx == 0:
            V["aux_x"].add(wid)
        if role == "alpha" and p0_bit == 0 and idx == 0:
            V["aux_y"].add(wid)
        for j in range(n):
            if (idx >> j) & 1:
                V[f"p{j+1}"].add(wid)
        q_val = idx + 1 if (role == "beta1" and in_val == 1 and idx < n_idx - 1) else idx
        r_val = idx + 1 if (idx < n_idx - 1) else idx
        for j in range(n):
            if (q_val >> j) & 1:
                V[f"q{j+1}"].add(wid)
            if (r_val >> j) & 1:
                V[f"r{j+1}"].add(wid)

    # Depth 0: root r
    r = new_world()
    V["p_top"].add(r)

    # Depth 1..N+1: alpha binary tree on p0..pn
    a_root = new_world()
    mark_role(a_root, "alpha")
    add_edge(r, a_root)
    U_alpha = {}

    def build_alpha_tree(u, depth, bits):
        if depth == N:
            p0_bit = bits[0]
            idx = 0
            for j in range(n):
                if bits[j + 1]:
                    idx |= 1 << j
            U_alpha[(p0_bit, idx)] = u
            # N-step chain from depth N+1 to depth 2N+1 preserving address
            cur = u
            for step in range(N):
                nxt = new_world()
                mark_role(nxt, "alpha")
                for b_i, b_val in enumerate(bits):
                    if b_val:
                        V[f"p{b_i}"].add(nxt)
                add_edge(cur, nxt)
                if step == N - 1:
                    set_leaf_props(nxt, "alpha", p0_bit, idx, 0)
                    if extra_alpha_leaf:
                        dup = new_world()
                        set_leaf_props(dup, "alpha", p0_bit, idx, 0)
                        add_edge(cur, dup)
                cur = nxt
            return
        for bit in (0, 1):
            ch = new_world()
            mark_role(ch, "alpha")
            new_bits = bits + (bit,)
            for b_i, b_val in enumerate(new_bits):
                if b_val:
                    V[f"p{b_i}"].add(ch)
            add_edge(u, ch)
            build_alpha_tree(ch, depth + 1, new_bits)

    build_alpha_tree(a_root, 0, ())

    # Helper to build N-level binary leaf tree below a beta world at depth N+1
    def build_beta_leaves(w_beta, role, x, y):
        def rec(u, depth, bits):
            if depth == N:
                p0_bit = bits[0]
                idx = 0
                for j in range(n):
                    if bits[j + 1]:
                        idx |= 1 << j
                in_val = ((y >> idx) & 1) if p0_bit else ((x >> idx) & 1)
                set_leaf_props(u, role, p0_bit, idx, in_val)
                return
            for bit in (0, 1):
                ch = new_world()
                mark_role(ch, role)
                new_bits = bits + (bit,)
                for b_i, b_val in enumerate(new_bits):
                    if b_val:
                        V[f"p{b_i}"].add(ch)
                add_edge(u, ch)
                rec(ch, depth + 1, new_bits)
        rec(w_beta, 0, ())

    # Depth 1..N+1: beta1 and beta2 branches
    U_beta1 = {}
    U_beta2 = {}
    for role, grid, store, omit in (
        ("beta1", grid_b1, U_beta1, omit_b1),
        ("beta2", grid_b2, U_beta2, None),
    ):
        hub = r
        for _ in range(N):
            nxt = new_world()
            mark_role(nxt, role)
            add_edge(hub, nxt)
            hub = nxt
        for (x, y), col in sorted(grid.items()):
            if omit is not None and (x, y) == omit:
                continue
            wb = new_world()
            mark_role(wb, role)
            V[f"col_{col}"].add(wb)
            add_edge(hub, wb)
            store[(x, y)] = wb
            build_beta_leaves(wb, role, x, y)

    R_frozen = {w: frozenset(s) for w, s in R.items()}

    # Precompute depth-N descendants of every world in U = R^{N+1}[r]
    def desc_N(u):
        cur = {u}
        for _ in range(N):
            nxt = set()
            for z in cur:
                nxt.update(R_frozen[z])
            cur = nxt
        return frozenset(cur)

    U_all = set(U_alpha.values()) | set(U_beta1.values()) | set(U_beta2.values())
    leaves_of = {u: desc_N(u) for u in U_all}
    return W, R_frozen, V, r, U_alpha, U_beta1, U_beta2, leaves_of


def check_phi_struc_on_model(n, colors, W, R, V, r):
    """Exact classical ML verification of every clause of Phi_struc on root r."""
    N = n + 1
    n_idx = 1 << n

    def layer(d):
        cur = {r}
        for _ in range(d):
            nxt = set()
            for u in cur:
                nxt.update(R[u])
            cur = nxt
        return cur

    # Depth 0: Dia alpha
    L1 = layer(1)
    assert any(w in V["alpha"] for w in L1)
    # Depths 1..2N+1: p_top, ~p_bot, oneOf(alpha, beta1, beta2), beta <-> (beta1 | beta2)
    for d in range(1, 2 * N + 2):
        Ld = layer(d)
        assert Ld, f"Empty layer {d}"
        for w in Ld:
            assert w in V["p_top"] and w not in V["p_bot"]
            roles = [1 if w in V[x] else 0 for x in ("alpha", "beta1", "beta2")]
            assert sum(roles) == 1
            assert (w in V["beta"]) == ((roles[1] | roles[2]) == 1)

    # Depths 1+k (0 <= k < N)
    for k in range(N):
        for w in layer(1 + k):
            if w in V["alpha"]:
                assert any((v in V["alpha"] and v in V[f"p{k}"]) for v in R[w])
                assert any((v in V["alpha"] and v not in V[f"p{k}"]) for v in R[w])
                for v in R[w]:
                    assert v in V["alpha"]
                    for j in range(k):
                        assert (v in V[f"p{j}"]) == (w in V[f"p{j}"])
            elif w in V["beta1"]:
                assert all(v in V["beta1"] for v in R[w])
            else:
                assert all(v in V["beta2"] for v in R[w])

    # Depth N+1: colors on beta
    for w in layer(N + 1):
        if w in V["beta"]:
            cs = [1 if w in V[f"col_{c}"] else 0 for c in colors]
            assert sum(cs) == 1

    # Depths N+1+k (0 <= k < N)
    for k in range(N):
        for w in layer(N + 1 + k):
            if w in V["alpha"]:
                assert len(R[w]) >= 1
                for v in R[w]:
                    assert v in V["alpha"]
                    for j in range(N):
                        assert (v in V[f"p{j}"]) == (w in V[f"p{j}"])
            else:
                role = "beta1" if w in V["beta1"] else "beta2"
                assert any((v in V[role] and v in V[f"p{k}"]) for v in R[w])
                assert any((v in V[role] and v not in V[f"p{k}"]) for v in R[w])
                for v in R[w]:
                    assert v in V[role]
                    for j in range(k):
                        assert (v in V[f"p{j}"]) == (w in V[f"p{j}"])

    # Depth 2N+1: leaf arithmetic invariants
    for w in layer(2 * N + 1):
        idx = 0
        for j in range(n):
            if w in V[f"p{j+1}"]:
                idx |= 1 << j
        p0_bit = 1 if w in V["p0"] else 0
        assert (w in V["is_zero"]) == (idx == 0)
        assert (w in V["is_max"]) == (idx == n_idx - 1)
        assert (w in V["aux_x"]) == (w in V["alpha"] and p0_bit == 1 and idx == 0)
        assert (w in V["aux_y"]) == (w in V["alpha"] and p0_bit == 0 and idx == 0)
        q_want = idx + 1 if (w in V["beta1"] and w in V["in_bit"] and idx < n_idx - 1) else idx
        r_want = idx + 1 if (idx < n_idx - 1) else idx
        for j in range(n):
            assert (w in V[f"q{j+1}"]) == (((q_want >> j) & 1) == 1)
            assert (w in V[f"r{j+1}"]) == (((r_want >> j) & 1) == 1)
    return True


def eval_leaf_plinc_s(V, leaf_set, phi):
    leaves = sorted(leaf_set)
    m = len(leaves)
    pm = {}
    for prop, wset in V.items():
        mask = 0
        for i, w in enumerate(leaves):
            if w in wset:
                mask |= 1 << i
        pm[prop] = mask
    return make_plinc_s_eval(m, pm)((1 << m) - 1, phi)


def check_bnd_defect_on_beta1(V, leaves_of, wb, w0_col, c_blank, c_fin):
    """Exact classical ML evaluation of theta_bad_bnd on beta1 world wb (for n=1)."""
    lfs = leaves_of[wb]
    is_y0 = all((v not in V["p0"]) or (v not in V["in_bit"]) for v in lfs)
    is_x0 = all((v in V["p0"]) or (v not in V["in_bit"]) for v in lfs)
    not_x0 = any((v not in V["p0"]) and (v in V["in_bit"]) for v in lfs)
    is_fin = all(v in V["in_bit"] for v in lfs)
    assert is_x0 != not_x0
    if is_y0 and is_x0 and wb not in V[f"col_{w0_col}"]:
        return True
    if is_y0 and not_x0 and wb not in V[f"col_{c_blank}"]:
        return True
    if is_fin and wb not in V[f"col_{c_fin}"]:
        return True
    return False


def check_any_tiling_defect(n, colors, H, V_rel, w0_col, c_blank, c_fin,
                            V, U_alpha, U_beta1, U_beta2, leaves_of, psi_H, psi_V, psi_eq):
    """Evaluate ALL 6 families of defect formulas of Phi_T on U = T_alpha U T_beta1 U T_beta2!
    Returns list of triggered defect labels (empty iff K_tau falsifies Phi_T)."""
    N = n + 1
    triggered = []

    # 1 & 2: Psi_miss^(1) and Psi_miss^(2)
    alpha_addrs = []
    for (p0_bit, idx), a_w in sorted(U_alpha.items()):
        addr = p0_bit | (idx << 1)
        alpha_addrs.append(addr)

    for tag, U_b in (("miss_1", U_beta1), ("miss_2", U_beta2)):
        b_masks = []
        for wb in U_b.values():
            a_m = 0
            b_m = 0
            for lf in leaves_of[wb]:
                p0_b = 1 if lf in V["p0"] else 0
                idx = 1 if lf in V["p1"] else 0
                bit = 1 << (p0_b | (idx << 1))
                if lf in V["in_bit"]:
                    a_m |= bit
                else:
                    b_m |= bit
            b_masks.append((a_m, b_m))
        if eval_psi_miss_exact(N, alpha_addrs, b_masks):
            triggered.append(tag)

    # 3: Psi_bnd
    for wb in U_beta1.values():
        if check_bnd_defect_on_beta1(V, leaves_of, wb, w0_col, c_blank, c_fin):
            triggered.append("bnd")
            break

    # 4, 5, 6: Psi_dup^(c1, c2), Psi_H^(c1, c2), Psi_V^(c1, c2)
    # Note: By Suite 4 multi-world resistance, in K_tau any satisfying U_R = T_alpha U W1 U W2
    # must have single cell in W1 and single cell in W2; we check ALL 16x16 pairs (w1, w2)!
    alpha_leaves = set()
    for a_w in U_alpha.values():
        alpha_leaves.update(leaves_of[a_w])

    def col_of(wb):
        for c in colors:
            if wb in V[f"col_{c}"]:
                return c
        raise ValueError("No color")

    dup_hit = False
    h_hit = False
    v_hit = False
    for c1_xy, w1 in sorted(U_beta1.items()):
        col1 = col_of(w1)
        for c2_xy, w2 in sorted(U_beta2.items()):
            col2 = col_of(w2)
            Z = alpha_leaves | leaves_of[w1] | leaves_of[w2]
            if (not dup_hit) and (col1 != col2):
                if eval_leaf_plinc_s(V, Z, psi_eq):
                    triggered.append(f"dup({col1},{col2})@{c1_xy}")
                    dup_hit = True
            if (not h_hit) and ((col1, col2) not in H):
                if eval_leaf_plinc_s(V, Z, psi_H):
                    triggered.append(f"H({col1},{col2})@{c1_xy}->{c2_xy}")
                    h_hit = True
            if (not v_hit) and ((col1, col2) not in V_rel):
                if eval_leaf_plinc_s(V, Z, psi_V):
                    triggered.append(f"V({col1},{col2})@{c1_xy}->{c2_xy}")
                    v_hit = True
    return triggered


def suite_5_end_to_end_tiling():
    n = 1  # 4x4 grid (M = 2^(2^1) = 4), N = 2
    psi_H = build_psi_HV(n, "H")
    psi_V = build_psi_HV(n, "V")
    psi_eq = build_psi_eq_all(n)

    # Concrete 4x4 tiling instance T with 4 colors C = {0, 1, 2, 3}:
    #   Row 0 (y=0): [0, 1, 1, 1]   (w_0 = 0, c_blank = 1)
    #   Row 1 (y=1): [2, 3, 2, 3]
    #   Row 2 (y=2): [3, 2, 3, 2]
    #   Row 3 (y=3): [2, 3, 2, 3]   (c_fin = 3 at (3, 3))
    # Notice:
    #   - (2, 2) NOT in H and (2, 2) NOT in V! (Tests SAME-TILE horizontal & vertical defects!)
    #   - (3, 3) NOT in H and (3, 3) NOT in V!
    colors = (0, 1, 2, 3)
    w0_col = 0
    c_blank = 1
    c_fin = 3
    valid_grid = {
        (0, 0): 0, (1, 0): 1, (2, 0): 1, (3, 0): 1,
        (0, 1): 2, (1, 1): 3, (2, 1): 2, (3, 1): 3,
        (0, 2): 3, (1, 2): 2, (2, 2): 3, (3, 2): 2,
        (0, 3): 2, (1, 3): 3, (2, 3): 2, (3, 3): 3,
    }
    H = {(0, 1), (1, 1), (2, 3), (3, 2)}  # Note: (2,2), (3,3), (0,2), (1,0), etc. FORBIDDEN!
    V_rel = {(0, 2), (1, 3), (1, 2), (2, 3), (3, 2)}  # Note: (2,2), (3,3), (0,0), etc. FORBIDDEN!

    # 5A: Build full 6-layer Kripke model K_tau & verify Phi_struc + ALL 256 pairs of psi_H/psi_V/psi_eq
    W, R, V, r, U_alpha, U_beta1, U_beta2, leaves_of = build_kripke_tiling_model(
        n, colors, valid_grid, valid_grid
    )
    assert check_phi_struc_on_model(n, colors, W, R, V, r), "K_tau failed Phi_struc!"

    alpha_leaves = set()
    for a_w in U_alpha.values():
        alpha_leaves.update(leaves_of[a_w])
    h_pairs, v_pairs, eq_pairs = [], [], []
    for c1, w1 in sorted(U_beta1.items()):
        for c2, w2 in sorted(U_beta2.items()):
            Z = alpha_leaves | leaves_of[w1] | leaves_of[w2]
            if eval_leaf_plinc_s(V, Z, psi_H):
                h_pairs.append((c1, c2))
            if eval_leaf_plinc_s(V, Z, psi_V):
                v_pairs.append((c1, c2))
            if eval_leaf_plinc_s(V, Z, psi_eq):
                eq_pairs.append((c1, c2))
    exp_H = [((x, y), (x + 1, y)) for x in range(3) for y in range(4)]
    exp_V = [((x, y), (x, y + 1)) for x in range(4) for y in range(3)]
    exp_eq = [(c, c) for c in sorted(valid_grid)]
    assert sorted(h_pairs) == sorted(exp_H), f"psi_H mismatch: {len(h_pairs)}"
    assert sorted(v_pairs) == sorted(exp_V), f"psi_V mismatch: {len(v_pairs)}"
    assert sorted(eq_pairs) == sorted(exp_eq), f"psi_eq mismatch: {len(eq_pairs)}"

    # Soundness check under duplicate s2(p) leaves (including duplicate aux_x, aux_y)
    _, _, V_dup, _, Ua_d, Ub1_d, Ub2_d, lf_d = build_kripke_tiling_model(
        n, colors, valid_grid, valid_grid, extra_alpha_leaf=True
    )
    al_d = set()
    for aw in Ua_d.values():
        al_d.update(lf_d[aw])
    for c1, c2 in exp_H:
        assert eval_leaf_plinc_s(V_dup, al_d | lf_d[Ub1_d[c1]] | lf_d[Ub2_d[c2]], psi_H)
    for c1, c2 in exp_V:
        assert eval_leaf_plinc_s(V_dup, al_d | lf_d[Ub1_d[c1]] | lf_d[Ub2_d[c2]], psi_V)

    # Valid tiling countermodel K_tau MUST trigger ZERO defects (falsifies Phi_T!)
    defects_valid = check_any_tiling_defect(
        n, colors, H, V_rel, w0_col, c_blank, c_fin,
        V, U_alpha, U_beta1, U_beta2, leaves_of, psi_H, psi_V, psi_eq,
    )
    assert defects_valid == [], f"Valid tiling falsely triggered defects: {defects_valid}"

    # 5B: Inject ALL 9 distinct defects and verify EACH triggers Phi_T!
    mutations = []
    # (1) Horizontal non-identical defect: set (1, 1) to color 0 -> (2, 0) not in H
    g1 = dict(valid_grid); g1[(1, 1)] = 0
    mutations.append(("H-diff", g1, g1, None, "H("))
    # (2) Horizontal SAME-TILE defect: set (1, 1) to color 2 -> (2, 2) not in H!
    g2 = dict(valid_grid); g2[(1, 1)] = 2
    mutations.append(("H-same-tile", g2, g2, None, "H(2,2)"))
    # (3) Vertical non-identical defect: set (2, 2) to color 0 -> (2, 0) not in V_rel
    g3 = dict(valid_grid); g3[(2, 2)] = 0
    mutations.append(("V-diff", g3, g3, None, "V("))
    # (4) Vertical SAME-TILE defect: set (2, 2) to color 2 -> (2, 2) not in V_rel!
    g4 = dict(valid_grid); g4[(2, 2)] = 2
    mutations.append(("V-same-tile", g4, g4, None, "V(2,2)"))
    # (5) Color mismatch between beta1 and beta2 at cell (2, 1)
    g5 = dict(valid_grid); g5[(2, 1)] = 3
    mutations.append(("dup-color", valid_grid, g5, None, "dup("))
    # (6) Missing cell (1, 3) in beta1
    mutations.append(("missing-cell", valid_grid, valid_grid, (1, 3), "miss_1"))
    # (7) Initial row-0 defect at (0, 0) and at (2, 0)
    g7a = dict(valid_grid); g7a[(0, 0)] = 1
    mutations.append(("bnd-row0-x0", g7a, g7a, None, "bnd"))
    g7b = dict(valid_grid); g7b[(2, 0)] = 0
    mutations.append(("bnd-row0-blank", g7b, g7b, None, "bnd"))
    # (8) Final-cell defect at (3, 3)
    g8 = dict(valid_grid); g8[(3, 3)] = 2
    mutations.append(("bnd-final", g8, g8, None, "bnd"))

    for label, gb1, gb2, omit, expected_prefix in mutations:
        _, _, Vm, _, Uam, Ub1m, Ub2m, lfm = build_kripke_tiling_model(
            n, colors, gb1, gb2, omit_b1=omit
        )
        trigs = check_any_tiling_defect(
            n, colors, H, V_rel, w0_col, c_blank, c_fin,
            Vm, Uam, Ub1m, Ub2m, lfm, psi_H, psi_V, psi_eq,
        )
        assert any(t.startswith(expected_prefix) for t in trigs), (
            f"Mutation {label} failed to trigger {expected_prefix}; got {trigs}"
        )

    # 5C: Shared-intermediate-node DAG test for Uniform Backward-Reachability Choice Lemma
    #     under literal strict Dia_s^2 (N=2), plus verbatim §5.3(D) has1(k)/is_x(k)/not_x(k)
    #     verification for n = 1, 2, 3!
    # Build a small shared-node DAG (2 alpha worlds at depth 0 with addresses p0=0,1;
    # 2 beta1 worlds w1, w2 SHARING the exact same intermediate depth-1 node z_shared
    # which branches to leaves (0, in=0) and (1, in=1); both w1 and w2 reach target G_M
    # through z_shared -> must satisfy strict Dia_s^2 via single-valued f1, f2!).
    # Worlds:
    #   depth 0 (team U): 0=a0 (addr 00), 1=a1 (addr 01), 2=b1a, 3=b1b
    #   depth 1: 4=a0_mid, 5=a1_mid, 6=z_shared (SHARED child of BOTH b1a and b1b!), 7=z_other
    #   depth 2 (leaves): 8=s2(00), 9=s2(01), 10=leaf(00, in=0), 11=leaf(01, in=1)
    W_dag = list(range(12))
    R_dag = {
        0: frozenset({4}), 1: frozenset({5}),
        2: frozenset({6, 7}), 3: frozenset({6}),
        4: frozenset({8}), 5: frozenset({9}),
        6: frozenset({10, 11}), 7: frozenset({11}),
        8: frozenset(), 9: frozenset(), 10: frozenset(), 11: frozenset(),
    }
    V_dag = {
        "alpha": {0, 1, 4, 5, 8, 9},
        "beta1": {2, 3, 6, 7, 10, 11},
        "p_top": set(W_dag),
        "p0": set(),
        "p1": {1, 5, 9, 11},
        "in_bit": {11},
    }
    # Target S = {00}: a0 in U_M, a1 in U_R; BOTH b1a (2) and b1b (3) share z_shared (6)
    # and can reach leaf 10 = (00, in=0) in G_M via the SINGLE-VALUED f1(2)=f1(3)=6, f2(6)=10!
    psi_miss_dag = OR(
        DIA(DIA(AND(FLAT_OR(NP("beta1"), NP("in_bit")), INC(("p_top", "p0", "p1"), ("alpha", "p0", "p1"))))),
        DIA(DIA(AND(FLAT_OR(NP("beta1"), P("in_bit")), INC(("p_top", "p0", "p1"), ("alpha", "p0", "p1"))))),
    )
    assert eval_strict_literal(W_dag, R_dag, V_dag, {0, 1, 2, 3}, psi_miss_dag), (
        "Shared-intermediate-node DAG failed literal strict Dia_s^2!"
    )
    # Also verify exact backward-reachability layer construction produces valid single-valued f1, f2
    G_N = {10}
    G_1 = {u for u in V_dag["beta1"] if not R_dag[u].isdisjoint(G_N)}
    G_0 = {u for u in {2, 3} if not R_dag[u].isdisjoint(G_1)}
    assert G_1 == {6} and G_0 == {2, 3}

    # Verbatim §5.3(D) has1(k) / is_x(k) / not_x(k) check for n = 1, 2, 3
    has1_checks = 0
    for n_b in (1, 2, 3):
        n_bits = 1 << n_b
        test_xs = (
            list(range(1 << n_bits)) if n_b <= 2
            else [0, 1, 2, 3, 4, 5, 7, 8, 16, 128, 254, 255]
        )
        for k in range(n_b):
            ones_k = {i for i in range(n_b) if (k >> i) & 1}
            for x in test_xs:
                # Evaluate is_x(k) and not_x(k) across all i in 0..2^n_b-1 directly from §5.3(D)
                is_xk = True
                not_xk = False
                for i in range(n_bits):
                    has1_at_i = (i in ones_k)
                    in_at_i = ((x >> i) & 1) == 1
                    leaf_match = (has1_at_i and in_at_i) or ((not has1_at_i) and (not in_at_i))
                    if not leaf_match:
                        is_xk = False
                        not_xk = True
                assert is_xk == (x == k), f"is_x({k}) failed for n={n_b}, x={x}"
                assert not_xk == (x != k), f"not_x({k}) failed for n={n_b}, x={x}"
                has1_checks += 1

    print(
        f"Suite 5 PASS: 6-layer K_tau (|W|={len(W)}) satisfies Phi_struc & falsifies Phi_T; "
        f"psi_H=12/12, psi_V=12/12, psi_eq=16/16 across 256 cell pairs; "
        f"dup-s2 soundness, all {len(mutations)}/{len(mutations)} defect mutations, "
        f"shared-DAG Dia_s^2, & has1(k) n=1..3 ({has1_checks} checks) verified."
    )


def main():
    suite_1_lax_pruning()
    suite_2_separation_and_reflection()
    suite_3_core_absorption_and_minimality()
    suite_4_forcing_and_increment()
    suite_5_end_to_end_tiling()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
