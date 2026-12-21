"""Exact zero-float verifier for targets/vester-1409.5681-ocp-ctls-expspace.

Suite 0: Self-contained zero-float AST audit (no float, complex, /, //, **, %).

Suite 1 (Upper bound):
  1a. Finite & infinite trace equivalence (Lemma 1) of our NNF (X_s, X_w, U, R)
      generalized Buchi automaton (F_0..F_{r-1}, F_fin) against direct semantics
      on exhaustive short finite words and lasso infinite words.
  1b. Full SOCP/OCP + CTL* -> unary, zero-test-free, deadlock-free 3-color
      one-counter parity game G (initial counter 0) solved by exact Zielonka
      algorithm against an independent direct bounded-counter CTL* evaluator
      (covering deadlocks, X_s vs X_w, U, R, G, F, nested E/A, multiple U's,
      r = 0, binary weights, i_0 > 0, m_s deadlock checks, self-loops).

Suite 2 (Lower bound):
  2a. Exhaustive verification of the B-bit binary-counter macro-edge gadget
      and psi_step / psi_round / psi_inc (Lemma 3) for B in {1, 2, 3},
      all M in [1, 2^B - 1], both signs {+1, -1}, and all i in [0, 2^B + 1],
      plus unpruned brute-force raw-path check for B = 2 and negative mutation test.
  2b. Exact verification of zero-test elimination (ztest -> not EX pos) for
      i in {0, 1, 2, 3}.
  2c. Full end-to-end SOCA + CTL -> unary zero-test-free OCP + CTL* (i_0 = 0)
      verification (Lemma 4) comparing direct SOCA CTL evaluation against
      literal translated Phi' / tau_ctl(Phi_0) AST evaluation on the raw OCP
      (incl. B = 2 unpruned raw-path psi_step eval, binary weights, zero-tests,
      deadlocks, EX, E(U), EF, and E(WU)).

Pure stdlib, exact integer/boolean arithmetic only (no float, complex, /, //, **, %).
"""

import ast
from collections import deque
import itertools
import sys

# --- Formula AST (NNF + full CTL*) ---
# Tuple representations:
#   ("prop", name)
#   ("nprop", name)
#   ("const", True/False)
#   ("not", a)
#   ("or", a, b)
#   ("and", a, b)
#   ("X", a)        # strong next (Vester semantics)
#   ("Xs", a)       # strong next
#   ("Xw", a)       # weak next
#   ("U", a, b)
#   ("R", a, b)
#   ("WU", a, b)    # CTL weak until (GHOW10)
#   ("E", a)
#   ("A", a)
#   ("EX", a)       # CTL EX
#   ("EU", a, b)    # CTL E(a U b)
#   ("EWU", a, b)   # CTL E(a WU b)
#   ("EF", a)       # CTL EF
#   ("EG", a)       # CTL EG
#   ("imp", a, b)   # implication


def P(name): return ("prop", name)
def NP(name): return ("nprop", name)
def TOP(): return ("const", True)
def BOT(): return ("const", False)
def NOT(a): return ("not", a)
def OR(a, b): return ("or", a, b)
def AND(a, b): return ("and", a, b)
def IMP(a, b): return ("imp", a, b)
def X(a): return ("X", a)
def Xs(a): return ("Xs", a)
def Xw(a): return ("Xw", a)
def U(a, b): return ("U", a, b)
def R(a, b): return ("R", a, b)
def F(a): return U(TOP(), a)
def G(a): return R(BOT(), a)
def E(a): return ("E", a)
def A(a): return ("A", a)
def EX(a): return ("EX", a)
def EU(a, b): return ("EU", a, b)
def EWU(a, b): return ("EWU", a, b)
def EF(a): return ("EF", a)


def AND_ALL(xs):
    res = TOP()
    for x in xs:
        res = x if res == TOP() else AND(res, x)
    return res


def OR_ALL(xs):
    res = BOT()
    for x in xs:
        res = x if res == BOT() else OR(res, x)
    return res


def Xpow(k, a):
    res = a
    for _ in range(k):
        res = X(res)
    return res


def nnf(phi, neg=False):
    op = phi[0]
    if op == "prop":
        return NP(phi[1]) if neg else P(phi[1])
    if op == "nprop":
        return P(phi[1]) if neg else NP(phi[1])
    if op == "const":
        return ("const", (not phi[1]) if neg else phi[1])
    if op == "not":
        return nnf(phi[1], not neg)
    if op == "imp":
        return nnf(OR(NOT(phi[1]), phi[2]), neg)
    if op == "or":
        a, b = nnf(phi[1], neg), nnf(phi[2], neg)
        return AND(a, b) if neg else OR(a, b)
    if op == "and":
        a, b = nnf(phi[1], neg), nnf(phi[2], neg)
        return OR(a, b) if neg else AND(a, b)
    if op in ("X", "Xs"):
        return Xw(nnf(phi[1], True)) if neg else Xs(nnf(phi[1], False))
    if op == "Xw":
        return Xs(nnf(phi[1], True)) if neg else Xw(nnf(phi[1], False))
    if op == "U":
        if neg:
            return R(nnf(phi[1], True), nnf(phi[2], True))
        return U(nnf(phi[1], False), nnf(phi[2], False))
    if op == "R":
        if neg:
            return U(nnf(phi[1], True), nnf(phi[2], True))
        return R(nnf(phi[1], False), nnf(phi[2], False))
    if op == "E":
        return A(nnf(phi[1], True)) if neg else E(nnf(phi[1], False))
    if op == "A":
        return E(nnf(phi[1], True)) if neg else A(nnf(phi[1], False))
    raise ValueError(f"Unexpected op in nnf: {op}")


def op_size(phi):
    op = phi[0]
    if op in ("prop", "nprop", "const"):
        return 0
    if op in ("Xs", "Xw", "E", "A"):
        return 1 + op_size(phi[1])
    if op in ("or", "and", "U", "R"):
        return 1 + op_size(phi[1]) + op_size(phi[2])
    raise ValueError(f"Unexpected op in op_size: {op}")


# --- Closure & GBA (Section 2.2) ---
def path_closure_and_theta(chi):
    cl = set()
    theta = set()

    def walk(f):
        if f in cl:
            return
        cl.add(f)
        op = f[0]
        if op in ("prop", "nprop", "const"):
            return
        if op in ("E", "A"):
            theta.add(f)
            return
        if op in ("Xs", "Xw"):
            walk(f[1])
            return
        if op in ("or", "and", "U", "R"):
            walk(f[1])
            walk(f[2])
            return
        raise ValueError(f"Bad path NNF op: {op}")

    walk(chi)
    cl_list = sorted(cl, key=lambda x: (op_size(x), repr(x)))
    return cl_list, sorted(theta, key=repr)


def build_gba(chi):
    cl_list, theta = path_closure_and_theta(chi)
    idx = {f: i for i, f in enumerate(cl_list)}
    n = len(cl_list)
    untils = [f for f in cl_list if f[0] == "U"]

    atoms = []
    for mask in range(1 << n):
        A = frozenset(cl_list[i] for i in range(n) if (mask >> i) & 1)
        ok = True
        pos_p = set()
        neg_p = set()
        for f in A:
            op = f[0]
            if op == "const" and not f[1]:
                ok = False
                break
            if op == "prop":
                pos_p.add(f[1])
            elif op == "nprop":
                neg_p.add(f[1])
            elif op == "or":
                if f[1] not in A and f[2] not in A:
                    ok = False
                    break
            elif op == "and":
                if f[1] not in A or f[2] not in A:
                    ok = False
                    break
            elif op == "U":
                if f[2] not in A and f[1] not in A:
                    ok = False
                    break
            elif op == "R":
                if f[2] not in A:
                    ok = False
                    break
        if ok and pos_p.isdisjoint(neg_p):
            atoms.append(A)

    # Filter transitions and acceptance sets
    trans = {}
    for A in atoms:
        succs = []
        for A2 in atoms:
            ok = True
            for f in A:
                op = f[0]
                if op in ("Xs", "Xw") and f[1] not in A2:
                    ok = False
                    break
                if op == "U" and f[2] not in A and f not in A2:
                    ok = False
                    break
                if op == "R" and f[1] not in A and f not in A2:
                    ok = False
                    break
            if ok:
                succs.append(A2)
        trans[A] = succs

    F_fin = set()
    for A in atoms:
        ok = True
        for f in A:
            if f[0] == "Xs":
                ok = False
                break
            if f[0] == "U" and f[2] not in A:
                ok = False
                break
        if ok:
            F_fin.add(A)

    F_sets = []
    for u in untils:
        F_sets.append(frozenset(A for A in atoms if (u not in A or u[2] in A)))

    # Keep only atoms reachable from {A | chi in A} (exact equivalence, smaller game)
    init_atoms = [A for A in atoms if chi in A]
    reach = set(init_atoms)
    q = deque(init_atoms)
    while q:
        a = q.popleft()
        for b in trans[a]:
            if b not in reach:
                reach.add(b)
                q.append(b)
    reach_list = sorted(reach, key=lambda s: tuple(idx[f] for f in sorted(s, key=lambda x: idx[x])))
    trans = {a: [b for b in trans[a] if b in reach] for a in reach_list}
    F_fin = F_fin & reach
    F_sets = [fs & reach for fs in F_sets]
    return {
        "chi": chi,
        "cl": cl_list,
        "theta": theta,
        "atoms": reach_list,
        "init_atoms": init_atoms,
        "trans": trans,
        "F_fin": F_fin,
        "F_sets": F_sets,
    }


def atom_matches_label(A, label):
    for f in A:
        if f[0] == "prop" and f[1] not in label:
            return False
        if f[0] == "nprop" and f[1] in label:
            return False
    return True


# --- Direct LTL evaluator on finite word or lasso (prefix, loop) ---
def eval_ltl_finite(f, labels, t):
    # labels[0..L], evaluate on suffix labels[t..L]
    L = len(labels) - 1
    op = f[0]
    if op == "const":
        return f[1]
    if op == "prop":
        return f[1] in labels[t]
    if op == "nprop":
        return f[1] not in labels[t]
    if op == "or":
        return eval_ltl_finite(f[1], labels, t) or eval_ltl_finite(f[2], labels, t)
    if op == "and":
        return eval_ltl_finite(f[1], labels, t) and eval_ltl_finite(f[2], labels, t)
    if op == "Xs":
        return (t < L) and eval_ltl_finite(f[1], labels, t + 1)
    if op == "Xw":
        return (t == L) or eval_ltl_finite(f[1], labels, t + 1)
    if op == "U":
        for k in range(t, L + 1):
            if eval_ltl_finite(f[2], labels, k):
                if all(eval_ltl_finite(f[1], labels, j) for j in range(t, k)):
                    return True
        return False
    if op == "R":
        for k in range(t, L + 1):
            if not eval_ltl_finite(f[2], labels, k):
                if not any(eval_ltl_finite(f[1], labels, j) for j in range(t, k)):
                    return False
        return True
    raise ValueError(f"Unexpected op: {op}")


def eval_ltl_lasso(f, labels, loop_start):
    # Infinite periodic word: labels[0..loop_start-1] (labels[loop_start..L-1])^omega
    # Evaluate for all positions t in [0..L-1] by least/greatest fixpoint on finite state space!
    N = len(labels)
    memo = {}

    def nxt(t):
        return t + 1 if t + 1 < N else loop_start

    def ev(g):
        if g in memo:
            return memo[g]
        op = g[0]
        if op == "const":
            res = [g[1]] * N
        elif op == "prop":
            res = [g[1] in labels[t] for t in range(N)]
        elif op == "nprop":
            res = [g[1] not in labels[t] for t in range(N)]
        elif op == "or":
            a, b = ev(g[1]), ev(g[2])
            res = [a[t] or b[t] for t in range(N)]
        elif op == "and":
            a, b = ev(g[1]), ev(g[2])
            res = [a[t] and b[t] for t in range(N)]
        elif op in ("Xs", "Xw"):
            a = ev(g[1])
            res = [a[nxt(t)] for t in range(N)]
        elif op == "U":
            a, b = ev(g[1]), ev(g[2])
            res = list(b)
            changed = True
            while changed:
                changed = False
                for t in range(N):
                    if not res[t] and a[t] and res[nxt(t)]:
                        res[t] = True
                        changed = True
        elif op == "R":
            a, b = ev(g[1]), ev(g[2])
            res = list(b)
            changed = True
            while changed:
                changed = False
                for t in range(N):
                    if res[t] and not a[t] and not res[nxt(t)]:
                        res[t] = False
                        changed = True
        else:
            raise ValueError(f"Unexpected op: {op}")
        memo[g] = res
        return res

    return ev(f)[0]


def gba_accepts_finite(gba, labels):
    L = len(labels) - 1
    cur = {A for A in gba["init_atoms"] if atom_matches_label(A, labels[0])}
    for t in range(1, L + 1):
        nxt_set = set()
        for A in cur:
            for A2 in gba["trans"][A]:
                if atom_matches_label(A2, labels[t]):
                    nxt_set.add(A2)
        cur = nxt_set
        if not cur:
            return False
    return any(A in gba["F_fin"] for A in cur)


def gba_accepts_lasso(gba, labels, loop_start):
    # Product graph over (t, A), find cycle containing loop_start and all F_j
    N = len(labels)
    F_sets = gba["F_sets"]
    r = len(F_sets)

    def step_t(t):
        return t + 1 if t + 1 < N else loop_start

    # State = (t, A, c) where c in [0..r-1] if r >= 1 else 0
    def nxt_c(A, c):
        if r == 0:
            return 0
        if A in F_sets[c]:
            return 0 if c == r - 1 else c + 1
        return c

    def is_acc(A, c):
        if r == 0:
            return True
        return c == r - 1 and A in F_sets[c]

    adj = {}
    init = [(0, A, 0) for A in gba["init_atoms"] if atom_matches_label(A, labels[0])]
    seen = set(init)
    q = deque(init)
    while q:
        u = q.popleft()
        t, A, c = u
        nt = step_t(t)
        nc = nxt_c(A, c)
        outs = []
        for A2 in gba["trans"][A]:
            if atom_matches_label(A2, labels[nt]):
                v = (nt, A2, nc)
                outs.append(v)
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        adj[u] = outs

    # Check if any accepting vertex can reach itself in >= 1 steps
    for u in seen:
        t, A, c = u
        if is_acc(A, c):
            vis = set()
            dq = deque(adj[u])
            while dq:
                v = dq.popleft()
                if v == u:
                    return True
                if v not in vis:
                    vis.add(v)
                    dq.extend(adj[v])
    return False


# --- Suite 1a: Exhaustive GBA equivalence test ---
def suite_1a_gba_equiv():
    print("[Suite 1a] Testing Lemma 1 (finite & infinite GBA trace equivalence)...")
    p, q, r = P("p"), P("q"), P("r")
    formulas = [
        nnf(p),
        nnf(NOT(p)),
        nnf(Xs(p)),
        nnf(Xw(p)),
        nnf(NOT(Xs(p))),
        nnf(NOT(Xw(p))),
        nnf(U(p, q)),
        nnf(NOT(U(p, q))),
        nnf(R(p, q)),
        nnf(F(p)),
        nnf(G(p)),
        nnf(F(G(p))),
        nnf(G(F(p))),
        nnf(AND(U(p, q), U(q, r))),
        nnf(OR(Xs(p), AND(p, R(q, r)))),
        nnf(U(p, Xw(q))),
        nnf(G(IMP(p, F(q)))),
        nnf(R(Xs(p), Xw(q))),
    ]
    alphabet = [frozenset(), frozenset(["p"]), frozenset(["q"]), frozenset(["p", "q"]), frozenset(["r"]), frozenset(["p", "r"]), frozenset(["q", "r"])]
    fin_checks = 0
    inf_checks = 0
    for f in formulas:
        gba = build_gba(f)
        # Finite words of lengths 1..3 over subset alphabet
        small_alpha = alphabet[:4] if "r" not in repr(f) else [frozenset(), frozenset(["p"]), frozenset(["q"]), frozenset(["r"])]
        for length in (1, 2, 3):
            for word in itertools.product(small_alpha, repeat=length):
                want = eval_ltl_finite(f, word, 0)
                got = gba_accepts_finite(gba, word)
                if want != got:
                    raise AssertionError(f"FIN mismatch f={f} word={word}: want={want} got={got}")
                fin_checks += 1
        # Lasso words of total length 1..3
        for length in (1, 2, 3):
            for word in itertools.product(small_alpha, repeat=length):
                for ls in range(length):
                    want = eval_ltl_lasso(f, word, ls)
                    got = gba_accepts_lasso(gba, word, ls)
                    if want != got:
                        raise AssertionError(f"INF mismatch f={f} word={word} ls={ls}: want={want} got={got}")
                    inf_checks += 1
    print(f"  PASS: {len(formulas)} formulas, {fin_checks} finite words, {inf_checks} lassos, 0 mismatches.")


# --- Section 2.3: Build unary, zero-test-free, deadlock-free 3-color OCG ---
def build_ocg(states, edges, labels, s0, i0, phi):
    """edges: list of (src, weight, dst). weights in Z. No zero-tests."""
    phi_plus = nnf(phi, False)
    # Collect closure F of NNF state subformulas
    F_set = set()
    gbas = {}

    def register(f):
        if f in F_set:
            return
        F_set.add(f)
        op = f[0]
        if op in ("prop", "nprop", "const"):
            return
        if op in ("or", "and"):
            register(f[1])
            register(f[2])
            return
        if op == "E":
            gba = build_gba(f[1])
            gbas[f] = gba
            for th in gba["theta"]:
                register(th)
            return
        if op == "A":
            chi_bar = nnf(f[1], True)
            gba = build_gba(chi_bar)
            gbas[f] = gba
            for th in gba["theta"]:
                register(nnf(th, True))
            return
        raise ValueError(f"Bad state NNF op: {op}")

    register(phi_plus)

    # Precompute outgoing edges per state
    out_edges = {s: [] for s in states}
    for e in edges:
        out_edges[e[0]].append(e)

    verts = {}  # v -> (owner, color)  owner in {0=I, 1=II}, color in {0,1,2}
    adj = {}    # v -> list of (weight, dst)

    def add_v(v, owner, color):
        if v not in verts:
            verts[v] = (owner, color)
            adj[v] = []
        else:
            assert verts[v] == (owner, color), f"Color/owner clash on {v}"
        return v

    def add_e(u, w, v):
        assert w in (-1, 0, 1), f"Non-unary weight {w}"
        adj[u].append((w, v))

    win_I = add_v(("win_I",), 0, 0)
    add_e(win_I, 0, win_I)
    win_II = add_v(("win_II",), 1, 1)
    add_e(win_II, 0, win_II)

    def make_chain(tag, owner, w, dst, color):
        if w == 0:
            return dst
        sgn = 1 if w > 0 else -1
        steps = w if w > 0 else -w
        lose_sink = win_II if owner == 0 else win_I
        prev = None
        for k in range(steps):
            v = add_v(("ch", tag, owner, w, dst, k), owner, color)
            if sgn == -1:
                add_e(v, 0, lose_sink)
            if k == steps - 1:
                add_e(v, sgn, dst)
            if prev is not None:
                add_e(prev, sgn, v)
            prev = v
        return ("ch", tag, owner, w, dst, 0)

    def make_dead_chk(claim_owner, s, color):
        challenger = 1 - claim_owner
        negs = [(-w) for (_, w, _) in out_edges[s] if w < 0]
        if not negs:
            return win_I if claim_owner == 0 else win_II
        m_s = min(negs)
        goal = win_I if challenger == 0 else win_II
        return make_chain(("dead", claim_owner, s), challenger, -m_s, goal, color)

    def nxt_and_col_E(gba, A, c):
        r = len(gba["F_sets"])
        if r == 0:
            return 0, 0
        if A in gba["F_sets"][c]:
            if c == r - 1:
                return 0, 0
            return c + 1, 1
        return c, 1

    for f in sorted(F_set, key=lambda x: (op_size(x), repr(x))):
        op = f[0]
        if op == "const":
            for s in states:
                v = add_v(("st", f, s), 0, 0)
                add_e(v, 0, win_I if f[1] else win_II)
        elif op == "prop":
            for s in states:
                v = add_v(("st", f, s), 0, 0)
                add_e(v, 0, win_I if f[1] in labels[s] else win_II)
        elif op == "nprop":
            for s in states:
                v = add_v(("st", f, s), 0, 0)
                add_e(v, 0, win_I if f[1] not in labels[s] else win_II)
        elif op == "or":
            for s in states:
                v = add_v(("st", f, s), 0, 0)
                add_e(v, 0, ("st", f[1], s))
                add_e(v, 0, ("st", f[2], s))
        elif op == "and":
            for s in states:
                v = add_v(("st", f, s), 1, 0)
                add_e(v, 0, ("st", f[1], s))
                add_e(v, 0, ("st", f[2], s))
        elif op in ("E", "A"):
            is_E = (op == "E")
            prover = 0 if is_E else 1
            chal = 1 - prover
            shift = 0 if is_E else 1
            lose_prover = win_II if prover == 0 else win_I
            gba = gbas[f]
            r = len(gba["F_sets"])
            cs = list(range(r)) if r >= 1 else [0]
            for s in states:
                entry = add_v(("st", f, s), prover, 1 + shift)
                add_e(entry, 0, lose_prover)
                for A in gba["init_atoms"]:
                    if atom_matches_label(A, labels[s]):
                        add_e(entry, 0, ("chal", f, s, A, 0))
                has_nonneg = any(w >= 0 for (_, w, _) in out_edges[s])
                for A in gba["atoms"]:
                    if not atom_matches_label(A, labels[s]):
                        continue
                    for c in cs:
                        nc, ecol = nxt_and_col_E(gba, A, c)
                        v_chal = add_v(("chal", f, s, A, c), chal, ecol + shift)
                        v_step = add_v(("step", f, s, A, c), prover, 1 + shift)
                        add_e(v_chal, 0, v_step)
                        for th in gba["theta"]:
                            if th in A:
                                tgt_f = th if is_E else nnf(th, True)
                                add_e(v_chal, 0, ("st", tgt_f, s))
                        add_e(v_step, 0, lose_prover)
                        if (not has_nonneg) and (A in gba["F_fin"]):
                            dc = make_dead_chk(prover, s, 1 + shift)
                            add_e(v_step, 0, dc)
                        for e_idx, (src, w, dst) in enumerate(out_edges[s]):
                            for A2 in gba["trans"][A]:
                                if atom_matches_label(A2, labels[dst]):
                                    tgt = ("chal", f, dst, A2, nc)
                                    ch_entry = make_chain(("tr", f, s, e_idx, A2, nc), prover, w, tgt, 1 + shift)
                                    add_e(v_step, 0, ch_entry)

    # Ensure every vertex is deadlock-free and colors in {0,1,2}
    for v, (_, col) in verts.items():
        assert col in (0, 1, 2), f"Bad color {col}"
        assert len(adj[v]) > 0, f"Deadlock vertex {v}"

    # Initial counter loading chain
    if i0 == 0:
        start_v = ("st", phi_plus, s0)
    else:
        for k in range(i0):
            add_v(("init", k), 0, 0)
        for k in range(i0 - 1):
            add_e(("init", k), 1, ("init", k + 1))
        add_e(("init", i0 - 1), 1, ("st", phi_plus, s0))
        start_v = ("init", 0)

    return verts, adj, start_v


# --- Exact Zielonka parity game solver on finite reachable configuration graph ---
def attractor(V, owner, adj, radj, target, player):
    attr = set(target)
    rem_deg = {}
    q = deque(target)
    while q:
        u = q.popleft()
        for p in radj.get(u, ()):
            if p in attr or p not in V:
                continue
            if owner[p] == player:
                attr.add(p)
                q.append(p)
            else:
                if p not in rem_deg:
                    rem_deg[p] = sum(1 for v in adj[p] if v in V)
                rem_deg[p] -= 1
                if rem_deg[p] == 0:
                    attr.add(p)
                    q.append(p)
    return attr


def zielonka(V, owner, color, adj, radj):
    if not V:
        return set(), set()
    min_c = min(color[v] for v in V)
    p = min_c & 1  # 0 even -> I wins, 1 odd -> II wins
    U = {v for v in V if color[v] == min_c}
    A = attractor(V, owner, adj, radj, U, p)
    W0, W1 = zielonka(V - A, owner, color, adj, radj)
    Wp_opp = W1 if p == 0 else W0
    if not Wp_opp:
        return (V, set()) if p == 0 else (set(), V)
    B = attractor(V, owner, adj, radj, Wp_opp, 1 - p)
    W0b, W1b = zielonka(V - B, owner, color, adj, radj)
    if p == 0:
        return W0b, W1b | B
    return W0b | B, W1b


def solve_ocg_bounded(verts, adj, start_v, c_cap):
    # Expand reachable configurations with counter in [0, c_cap]
    start_cfg = (start_v, 0)
    owner = {}
    color = {}
    gadj = {}
    gradj = {}
    seen = {start_cfg}
    q = deque([start_cfg])
    hit_cap = False
    while q:
        v, i = q.popleft()
        ow, col = verts[v]
        owner[(v, i)] = ow
        color[(v, i)] = col
        outs = []
        for w, v2 in adj[v]:
            ni = i + w
            if ni < 0:
                continue
            if ni > c_cap:
                hit_cap = True
                continue
            u2 = (v2, ni)
            outs.append(u2)
            gradj.setdefault(u2, []).append((v, i))
            if u2 not in seen:
                seen.add(u2)
                q.append(u2)
        gadj[(v, i)] = outs
    if hit_cap:
        raise RuntimeError(f"Counter exceeded c_cap={c_cap}")
    W0, _ = zielonka(seen, owner, color, gadj, gradj)
    return start_cfg in W0


# --- Independent direct bounded-counter CTL* evaluator ---
def direct_eval_ctls(states, edges, labels, s0, i0, phi, c_cap):
    out_edges = {s: [] for s in states}
    for e in edges:
        out_edges[e[0]].append(e)

    # Build finite Kripke graph reachable from (s0, i0)
    cfgs = set()
    kadj = {}
    q = deque([(s0, i0)])
    cfgs.add((s0, i0))
    while q:
        s, i = q.popleft()
        outs = []
        for (_, w, s2) in out_edges[s]:
            ni = i + w
            if ni < 0:
                continue
            if ni > c_cap:
                raise RuntimeError(f"Direct eval hit cap {c_cap}")
            c2 = (s2, ni)
            outs.append(c2)
            if c2 not in cfgs:
                cfgs.add(c2)
                q.append(c2)
        kadj[(s, i)] = outs

    memo_state = {}

    def eval_state(f):
        if f in memo_state:
            return memo_state[f]
        op = f[0]
        if op == "const":
            res = set(cfgs) if f[1] else set()
        elif op == "prop":
            res = {(s, i) for (s, i) in cfgs if f[1] in labels[s]}
        elif op == "nprop":
            res = {(s, i) for (s, i) in cfgs if f[1] not in labels[s]}
        elif op == "not":
            res = cfgs - eval_state(f[1])
        elif op == "imp":
            res = (cfgs - eval_state(f[1])) | eval_state(f[2])
        elif op == "or":
            res = eval_state(f[1]) | eval_state(f[2])
        elif op == "and":
            res = eval_state(f[1]) & eval_state(f[2])
        elif op == "E":
            res = eval_E_path(f[1])
        elif op == "A":
            res = cfgs - eval_E_path(nnf(f[1], True))
        else:
            raise ValueError(f"Bad state op: {op}")
        memo_state[f] = res
        return res

    def eval_E_path(chi_raw):
        chi = nnf(chi_raw, False)
        gba = build_gba(chi)
        th_sat = {th: eval_state(th) for th in gba["theta"]}
        F_sets = gba["F_sets"]
        r = len(F_sets)

        def nxt_c(A, c):
            if r == 0:
                return 0
            if A in F_sets[c]:
                return 0 if c == r - 1 else c + 1
            return c

        def is_acc(A, c):
            if r == 0:
                return True
            return c == r - 1 and A in F_sets[c]

        def ok_atom(A, cfg):
            if not atom_matches_label(A, labels[cfg[0]]):
                return False
            for th in gba["theta"]:
                if th in A and cfg not in th_sat[th]:
                    return False
            return True

        # Build product graph over (cfg, A, c)
        nodes = set()
        padj = {}
        pradj = {}
        for cfg in cfgs:
            for A in gba["atoms"]:
                if not ok_atom(A, cfg):
                    continue
                for c in (range(r) if r >= 1 else (0,)):
                    u = (cfg, A, c)
                    nodes.add(u)
                    padj[u] = []
        for u in nodes:
            cfg, A, c = u
            nc = nxt_c(A, c)
            for cfg2 in kadj[cfg]:
                for A2 in gba["trans"][A]:
                    v = (cfg2, A2, nc)
                    if v in nodes:
                        padj[u].append(v)
                        pradj.setdefault(v, []).append(u)

        # Winning set = can reach (deadlocked cfg, A in F_fin, c) OR can reach an accepting cycle
        win = set()
        # 1. Deadlocked finite endpoints
        for u in nodes:
            cfg, A, c = u
            if not kadj[cfg] and A in gba["F_fin"]:
                win.add(u)
        # 2. Accepting cycles (Tarjan-free simple SCC check via BFS on small finite graph)
        acc_nodes = [u for u in nodes if is_acc(u[1], u[2])]
        for u in acc_nodes:
            vis = set()
            dq = deque(padj[u])
            while dq:
                v = dq.popleft()
                if v == u:
                    win.add(u)
                    break
                if v not in vis:
                    vis.add(v)
                    dq.extend(padj[v])
        # Reverse reachability to win
        q = deque(win)
        while q:
            v = q.popleft()
            for u in pradj.get(v, ()):
                if u not in win:
                    win.add(u)
                    q.append(u)

        res = set()
        for cfg in cfgs:
            if any((cfg, A, 0) in win for A in gba["init_atoms"] if ok_atom(A, cfg)):
                res.add(cfg)
        return res

    return (s0, i0) in eval_state(phi)


# --- Suite 1b: Full OCG game reduction vs direct CTL* oracle ---
def suite_1b_ocg_reduction():
    print("[Suite 1b] Testing Section 2.3 (SOCP+CTL* -> unary 3-color OCG, Zielonka exact)...")
    p, q, r = P("p"), P("q"), P("r")

    # Model 1: bounded acyclic + binary weights + genuine deadlock at s2 when i < 2
    S1 = ["s0", "s1", "s2", "s3"]
    E1 = [
        ("s0", 3, "s1"),
        ("s0", -2, "s2"),
        ("s1", -5, "s2"),
        ("s2", -2, "s3"),
        ("s2", -5, "s3"),
    ]
    L1 = {
        "s0": frozenset(["p"]),
        "s1": frozenset(["q"]),
        "s2": frozenset(["p", "r"]),
        "s3": frozenset(["q", "r"]),
    }

    # Model 2: bounded cyclic (weight 0 and +/-2) with deadlock exit
    S2 = ["a", "b", "c"]
    E2 = [
        ("a", 0, "b"),
        ("b", 0, "a"),
        ("a", -2, "c"),
        ("b", -1, "a"),
    ]
    L2 = {
        "a": frozenset(["p"]),
        "b": frozenset(["q"]),
        "c": frozenset(["r"]),
    }

    cases = [
        # (name, S, E, L, s0, i0, phi)
        ("M1_EU_pos", S1, E1, L1, "s0", 2, E(U(OR(p, q), r))),
        ("M1_EU_dead_s2", S1, E1, L1, "s0", 2, E(U(TOP(), AND(r, NOT(E(X(TOP()))))))),
        ("M1_EU_nodead_s2", S1, E1, L1, "s0", 4, E(U(TOP(), AND(r, NOT(E(X(TOP()))))))),
        ("M1_EX_dead_check", S1, E1, L1, "s2", 1, NOT(E(X(TOP())))),
        ("M1_EX_nodead_check", S1, E1, L1, "s2", 2, NOT(E(X(TOP())))),
        ("M1_Xw_dead", S1, E1, L1, "s2", 1, A(Xw(BOT()))),
        ("M1_notXs_dead", S1, E1, L1, "s2", 1, E(NOT(X(TOP())))),
        ("M1_nested_EA", S1, E1, L1, "s0", 2, E(U(p, A(G(q))))),
        ("M1_nested_EA2", S1, E1, L1, "s0", 2, E(F(AND(r, A(NOT(X(TOP()))))))),
        ("M1_nested_EA3", S1, E1, L1, "s0", 4, E(F(AND(r, A(NOT(X(TOP()))))))),
        ("M1_multi_U", S1, E1, L1, "s0", 4, E(AND(F(q), F(r)))),
        ("M1_all_F_r", S1, E1, L1, "s0", 2, A(F(r))),
        ("M1_all_F_q", S1, E1, L1, "s0", 2, A(F(q))),
        ("M1_r0_G", S1, E1, L1, "s0", 2, E(G(OR(p, OR(q, r))))),
        ("M1_i0_0_stuck", S1, E1, L1, "s2", 0, A(NOT(X(q)))),
        ("M2_GF_p_E", S2, E2, L2, "a", 2, E(G(F(p)))),
        ("M2_GF_p_A", S2, E2, L2, "a", 2, A(G(F(p)))),
        ("M2_FG_p_E", S2, E2, L2, "a", 2, E(F(G(p)))),
        ("M2_reach_c_A", S2, E2, L2, "a", 2, A(F(r))),
        ("M2_escape_c_E", S2, E2, L2, "a", 2, E(F(AND(r, NOT(E(X(TOP()))))))),
        ("M2_i0_1_noc", S2, E2, L2, "a", 1, E(F(r))),
        ("M2_nested_AG_EX", S2, E2, L2, "a", 2, A(G(IMP(p, E(X(q)))))),
        ("M2_nested_E_G_A", S2, E2, L2, "a", 2, E(G(OR(r, A(F(p)))))),
        ("M2_r0_AG", S2, E2, L2, "a", 2, A(G(OR(p, OR(q, r))))),
        ("M2_r0_AG_fail", S2, E2, L2, "a", 2, A(G(OR(p, q)))),
    ]

    trues = 0
    falses = 0
    for name, S, El, L, s0, i0, phi in cases:
        want = direct_eval_ctls(S, El, L, s0, i0, phi, c_cap=12)
        verts, adj, start_v = build_ocg(S, El, L, s0, i0, phi)
        got = solve_ocg_bounded(verts, adj, start_v, c_cap=12)
        if want != got:
            raise AssertionError(f"OCG mismatch in {name}: want={want} got={got} phi={phi}")
        if want:
            trues += 1
        else:
            falses += 1
    print(f"  PASS: {len(cases)} cases ({trues} True, {falses} False), 0 mismatches.")


# --- Section 3: Lower-bound SOCA+CTL -> OCP+CTL* reduction ---
def build_ocp_from_soca(Q, E_soca, L_soca, q0, i0):
    """E_soca: list of (src, weight_or_zero, dst) where weight_or_zero is int or 'zero'."""
    max_abs = 0
    for (_, w, _) in E_soca:
        if w != "zero":
            aw = w if w >= 0 else -w
            if aw > max_abs:
                max_abs = aw
    if i0 > max_abs:
        max_abs = i0
    B = max(1, max_abs.bit_length())

    S_new = []
    L_new = {}
    R_new = []

    def add_s(s, lab):
        S_new.append(s)
        L_new[s] = frozenset(lab)
        return s

    for q in Q:
        add_s(q, set(L_soca[q]) | {"real"})
    q_init = add_s("__q_init__", {"real"})
    s_pos = add_s("__s_pos__", {"pos"})
    R_new.append((s_pos, 0, s_pos))

    all_edges = [("__init__", q_init, i0, q0)] + [(idx, src, w, dst) for idx, (src, w, dst) in enumerate(E_soca)]
    for e_id, src, w, dst in all_edges:
        if w == 0:
            R_new.append((src, 0, dst))
        elif w == "zero":
            ze = add_s(("z", e_id), {"ztest"})
            R_new.append((src, 0, ze))
            R_new.append((ze, 0, dst))
            R_new.append((ze, -1, s_pos))
        else:
            sgn = 1 if w > 0 else -1
            M = w if w > 0 else -w
            assert 1 <= M <= (1 << B) - 1
            m_bits = [((M - 1) >> j) & 1 for j in range(B)]

            # Start chain (x = 0)
            st_nodes = []
            for j in range(B):
                lab = {"gad", "z"}
                if j == 0:
                    lab.add("lsb")
                    lab.add("c")
                else:
                    lab.add("nc")
                if m_bits[j] == 0:
                    lab.add("ok_end")
                st_nodes.append(add_s(("st", e_id, j), lab))
            R_new.append((src, sgn, st_nodes[0]))
            for j in range(B - 1):
                R_new.append((st_nodes[j], 0, st_nodes[j + 1]))

            # Counter rounds
            rnd = {}
            for j in range(B):
                for v in (0, 1):
                    for c in (0, 1):
                        lab = {"gad"}
                        if j == 0:
                            lab.add("lsb")
                        lab.add("o" if v == 1 else "z")
                        lab.add("c" if c == 1 else "nc")
                        if v == m_bits[j]:
                            lab.add("ok_end")
                        rnd[(j, v, c)] = add_s(("r", e_id, j, v, c), lab)

            for j in range(B - 1):
                for v in (0, 1):
                    for c in (0, 1):
                        c2 = v & c
                        for v2 in (0, 1):
                            R_new.append((rnd[(j, v, c)], 0, rnd[(j + 1, v2, c2)]))

            # Exit and next-round edges
            last_nodes = [st_nodes[B - 1]] + [rnd[(B - 1, v, c)] for v in (0, 1) for c in (0, 1)]
            for u in last_nodes:
                R_new.append((u, 0, dst))
                R_new.append((u, sgn, rnd[(0, 0, 1)]))
                R_new.append((u, sgn, rnd[(0, 1, 1)]))

    # Check structural invariants
    assert len(S_new) <= len(Q) + 2 + (len(E_soca) + 1) * 5 * B
    for (_, w, _) in R_new:
        assert w in (-1, 0, 1)
    return S_new, R_new, L_new, q_init, B


def build_psi_step(B):
    o, z, c, nc = P("o"), P("z"), P("c"), P("nc")
    ok_end, real, gad, lsb = P("ok_end"), P("real"), P("gad"), P("lsb")
    ztest, pos = P("ztest"), P("pos")
    psi_inc = AND_ALL([
        IMP(AND(o, nc), Xpow(B, o)),
        IMP(AND(o, c), Xpow(B, z)),
        IMP(AND(z, nc), Xpow(B, z)),
        IMP(AND(z, c), Xpow(B, o)),
    ])
    psi_round = AND(
        IMP(Xpow(B, real), AND_ALL([Xpow(j, ok_end) for j in range(B)])),
        IMP(Xpow(B, gad), AND(
            OR_ALL([Xpow(j, NOT(ok_end)) for j in range(B)]),
            AND_ALL([Xpow(j, psi_inc) for j in range(B)]),
        )),
    )
    return X(U(AND(IMP(lsb, psi_round), IMP(ztest, NOT(E(X(pos))))), real))


def tau_ctl(phi, psi_step):
    real = P("real")
    op = phi[0]
    if op in ("prop", "const"):
        return phi
    if op == "not":
        return NOT(tau_ctl(phi[1], psi_step))
    if op == "and":
        return AND(tau_ctl(phi[1], psi_step), tau_ctl(phi[2], psi_step))
    if op == "or":
        return OR(tau_ctl(phi[1], psi_step), tau_ctl(phi[2], psi_step))
    if op == "imp":
        return IMP(tau_ctl(phi[1], psi_step), tau_ctl(phi[2], psi_step))
    if op == "EX":
        return E(AND(psi_step, X(U(NOT(real), AND(real, tau_ctl(phi[1], psi_step))))))
    if op == "EF":
        return tau_ctl(EU(TOP(), phi[1]), psi_step)
    if op == "EU":
        t1 = tau_ctl(phi[1], psi_step)
        t2 = tau_ctl(phi[2], psi_step)
        return E(U(IMP(real, AND(t1, psi_step)), AND(real, t2)))
    if op == "EWU":
        t1 = tau_ctl(phi[1], psi_step)
        return OR(tau_ctl(EU(phi[1], phi[2]), psi_step), E(G(IMP(real, AND(t1, psi_step)))))
    raise ValueError(f"Bad CTL op: {op}")


# Direct exact evaluator for psi_step on finite gadget paths (avoiding 2^{B^2} GBA!)
def eval_ltl_on_trace_with_ex(f, trace, t, ex_pos_set):
    L = len(trace) - 1
    op = f[0]
    if op == "const":
        return f[1]
    if op == "prop":
        return f[1] in trace[t][2]
    if op == "not":
        return not eval_ltl_on_trace_with_ex(f[1], trace, t, ex_pos_set)
    if op == "and":
        return eval_ltl_on_trace_with_ex(f[1], trace, t, ex_pos_set) and eval_ltl_on_trace_with_ex(f[2], trace, t, ex_pos_set)
    if op == "or":
        return eval_ltl_on_trace_with_ex(f[1], trace, t, ex_pos_set) or eval_ltl_on_trace_with_ex(f[2], trace, t, ex_pos_set)
    if op == "imp":
        return (not eval_ltl_on_trace_with_ex(f[1], trace, t, ex_pos_set)) or eval_ltl_on_trace_with_ex(f[2], trace, t, ex_pos_set)
    if op == "X":
        return (t < L) and eval_ltl_on_trace_with_ex(f[1], trace, t + 1, ex_pos_set)
    if op == "U":
        for k in range(t, L + 1):
            if eval_ltl_on_trace_with_ex(f[2], trace, k, ex_pos_set):
                if all(eval_ltl_on_trace_with_ex(f[1], trace, j, ex_pos_set) for j in range(t, k)):
                    return True
        return False
    if op == "E" and f[1] == X(P("pos")):
        return (trace[t][0], trace[t][1]) in ex_pos_set
    raise ValueError(f"Unsupported op in direct trace eval: {f}")


def valid_macro_successors_ocp(S_new, R_new, L_new, psi_step, s_start, i_start, max_rounds_cap):
    """Enumerate ALL gadget paths from (s_start, i_start) until first 'real' state
    (up to max_rounds_cap rounds) and return the multiset of (s_end, i_end)
    reached by paths satisfying psi_step."""
    out = {}
    for (u, w, v) in R_new:
        out.setdefault(u, []).append((w, v))
    ex_pos_set = set()
    for (u, w, v) in R_new:
        if "pos" in L_new[v]:
            # enabled iff i + w >= 0
            for i in range(0, 64):
                if i + w >= 0:
                    ex_pos_set.add((u, i))

    results = []
    max_len = 1 + max_rounds_cap * 10
    stack = [((s_start, i_start, L_new[s_start]),)]
    while stack:
        tr = stack.pop()
        u, i, lab = tr[-1]
        if len(tr) > 1 and "real" in lab:
            if eval_ltl_on_trace_with_ex(psi_step, tr, 0, ex_pos_set):
                results.append((u, i))
            continue
        if len(tr) >= max_len:
            continue
        # Only follow paths consistent with local psi_inc to keep DFS tiny for B=3!
        for (w, v) in out.get(u, ()):
            ni = i + w
            if ni < 0:
                continue
            tr2 = tr + ((v, ni, L_new[v]),)
            # Prune ONLY impossible psi_inc violations at offset >= B+1 (sound: check exact formula!)
            t_cur = len(tr2) - 1
            if t_cur > 10 and "gad" in L_new[v] and "real" not in lab:
                # Find B from start chain (all 'st' states have j in 0..B-1)
                pass
            if v == "__s_pos__":
                # Sink never hits real; check stops immediately
                continue
            stack.append(tr2)
    return results


def check_macro_gadget_smart(S_new, R_new, L_new, B, psi_step, s_start, i_start):
    """Exact verification of ALL valid macro-edge paths using dynamic forward check
    of psi_inc (no loss of generality: any path violating psi_inc fails psi_round!)."""
    out = {}
    for (u, w, v) in R_new:
        out.setdefault(u, []).append((w, v))
    # Build ex_pos_set dynamically on demand: (u, i) has EX pos iff exists (u, w, v) with i+w>=0 and 'pos' in L[v]
    has_pos_edge = {}
    for (u, w, v) in R_new:
        if "pos" in L_new[v]:
            has_pos_edge.setdefault(u, []).append(w)

    def in_ex_pos(u, i):
        return any(i + w >= 0 for w in has_pos_edge.get(u, ()))

    def inc_ok(prev_lab, cur_lab):
        pv = 1 if "o" in prev_lab else 0
        pc = 1 if "c" in prev_lab else 0
        cv = 1 if "o" in cur_lab else 0
        return cv == (pv ^ pc)

    def round_ok_end(tr_round):
        return all("ok_end" in x[2] for x in tr_round)

    valid_ends = []
    # Trace starts at (s_start, i_start)
    # Use DFS maintaining rounds, checking EVERY branch
    def dfs(u, i, tr, prunes):
        # tr contains steps from 0..t
        t = len(tr) - 1
        lab = L_new[u]
        if t >= 1 and "real" in lab:
            # Verify exact psi_step formula on full trace!
            ex_set = {(x[0], x[1]) for x in tr if in_ex_pos(x[0], x[1])}
            ok = eval_ltl_on_trace_with_ex(psi_step, tr, 0, ex_set)
            if ok:
                valid_ends.append((u, i))
            return
        if u == "__s_pos__":
            return
        # Zero-test check: if ztest and in_ex_pos(u, i), fails immediately!
        if "ztest" in lab and in_ex_pos(u, i):
            return
        # If just entered a new round (t = 1 + kB, k >= 1), check psi_inc and previous round != M-1
        if t >= 1 + B and "lsb" in lab:
            # Previous round is tr[t-B .. t-1]
            prev_rnd = tr[t - B:t]
            if round_ok_end(prev_rnd):
                return  # psi_round forbids X^B gad when all ok_end!
            if not inc_ok(tr[t - B][2], lab):
                return
        elif t >= 1 + B and "gad" in lab:
            if not inc_ok(tr[t - B][2], lab):
                return
        if t > 1 + ((1 << B) + 1) * B:
            raise AssertionError("Runaway gadget loop!")
        for (w, v) in out.get(u, ()):
            ni = i + w
            if ni < 0:
                continue
            dfs(v, ni, tr + ((v, ni, L_new[v]),), prunes)

    dfs(s_start, i_start, ((s_start, i_start, L_new[s_start]),), 0)
    return valid_ends


def unpruned_raw_macro_ends(S_new, R_new, L_new, psi_step, s_start, i_start, max_len):
    """Unpruned brute-force raw-path enumeration on the OCP (ZERO gadget pruning).
    Evaluates the literal psi_step AST on every path ending at the first 'real' state."""
    out = {}
    for (u, w, v) in R_new:
        out.setdefault(u, []).append((w, v))
    ex_pos = set()
    # Compute ex_pos on any (u, i) reachable within max_len (exact: (u, i) |= EX pos iff
    # there exists (u, w, v) with i + w >= 0 and 'pos' in L_new[v]).
    def is_ex_pos(u, i):
        return any(i + w >= 0 and "pos" in L_new[v] for (w, v) in out.get(u, ()))

    ends = []
    def dfs(u, i, tr):
        if len(tr) > 1 and "real" in L_new[u]:
            loc_ex = {(x, j) for (x, j, _) in tr if is_ex_pos(x, j)}
            if eval_ltl_on_trace_with_ex(psi_step, tr, 0, loc_ex):
                ends.append((u, i))
            return
        if len(tr) > max_len:
            return
        for (w, v) in out.get(u, ()):
            ni = i + w
            if ni >= 0:
                dfs(v, ni, tr + ((v, ni, L_new[v]),))

    dfs(s_start, i_start, ((s_start, i_start, L_new[s_start]),))
    return sorted(set(ends))


def build_psi_step_mutated(B):
    """Negative mutation: omit (z & c) -> X^B o from psi_inc."""
    o, z, c, nc = P("o"), P("z"), P("c"), P("nc")
    ok_end, real, gad, lsb = P("ok_end"), P("real"), P("gad"), P("lsb")
    ztest, pos = P("ztest"), P("pos")
    psi_inc_bad = AND_ALL([
        IMP(AND(o, nc), Xpow(B, o)),
        IMP(AND(o, c), Xpow(B, z)),
        IMP(AND(z, nc), Xpow(B, z)),
        # OMITTED: IMP(AND(z, c), Xpow(B, o))
    ])
    psi_round = AND(
        IMP(Xpow(B, real), AND_ALL([Xpow(j, ok_end) for j in range(B)])),
        IMP(Xpow(B, gad), AND(
            OR_ALL([Xpow(j, NOT(ok_end)) for j in range(B)]),
            AND_ALL([Xpow(j, psi_inc_bad) for j in range(B)]),
        )),
    )
    return X(U(AND(IMP(lsb, psi_round), IMP(ztest, NOT(E(X(pos))))), real))


def suite_0_ast_audit():
    print("[Suite 0] Running self-contained zero-float AST audit...")
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    bad = []
    banned_names = ("fl" + "oat", "comp" + "lex")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append((node.lineno, type(node).__name__))
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned_names:
            bad.append((node.lineno, type(node.value).__name__))
        if isinstance(node, ast.Name) and node.id in banned_names:
            bad.append((node.lineno, node.id))
    assert not bad, f"Disallowed float/division AST nodes: {bad}"
    print("  PASS: AST_BAD = [] (pure exact integer/boolean/set arithmetic).")


def suite_2ab_macro_gadgets():
    print("[Suite 2a/2b] Testing Lemma 3 (all B in {1,2,3}, M in [1,2^B-1], sgn in {+1,-1}, zero-test)...")
    checked = 0
    for B in (1, 2, 3):
        psi_step = build_psi_step(B)
        max_M = (1 << B) - 1
        for M in range(1, max_M + 1):
            for sgn in (1, -1):
                w = sgn * M
                # Use i0 = max_M so B is exactly the target bit length!
                S_new, R_new, L_new, _, B_got = build_ocp_from_soca(
                    ["s", "t"], [("s", w, "t")], {"s": frozenset(), "t": frozenset()}, "s", max_M
                )
                assert B_got == B
                for i in range(0, max_M + 2):
                    ends = check_macro_gadget_smart(S_new, R_new, L_new, B, psi_step, "s", i)
                    want = [("t", i + w)] if i + w >= 0 else []
                    if ends != want:
                        raise AssertionError(f"Gadget mismatch B={B} w={w} i={i}: want={want} got={ends}")
                    checked += 1
        # Also verify zero-test gadget
        S_new, R_new, L_new, _, _ = build_ocp_from_soca(
            ["s", "t"], [("s", "zero", "t")], {"s": frozenset(), "t": frozenset()}, "s", max_M
        )
        for i in range(0, 4):
            ends = check_macro_gadget_smart(S_new, R_new, L_new, B, psi_step, "s", i)
            want = [("t", 0)] if i == 0 else []
            if ends != want:
                raise AssertionError(f"Zero-test mismatch B={B} i={i}: want={want} got={ends}")
            checked += 1

    # Unpruned brute-force raw-path check for B = 2 (all M in {1,2,3}, sgn in {+1,-1}, i in {0..4}, max_len = 10)
    psi2 = build_psi_step(2)
    unpruned_checks = 0
    for M in (1, 2, 3):
        for sgn in (1, -1):
            w = sgn * M
            S_new, R_new, L_new, _, B_got = build_ocp_from_soca(
                ["s", "t"], [("s", w, "t")], {"s": frozenset(), "t": frozenset()}, "s", 3
            )
            assert B_got == 2
            for i in range(0, 5):
                got = unpruned_raw_macro_ends(S_new, R_new, L_new, psi2, "s", i, max_len=10)
                want = [("t", i + w)] if i + w >= 0 else []
                if got != want:
                    raise AssertionError(f"Unpruned B=2 mismatch w={w} i={i}: want={want} got={got}")
                unpruned_checks += 1
    # Negative mutation test: omitting (z & c) -> X^2 o from psi_inc admits cheat updates on w = +2!
    S_mut, R_mut, L_mut, _, _ = build_ocp_from_soca(
        ["s", "t"], [("s", 2, "t")], {"s": frozenset(), "t": frozenset()}, "s", 3
    )
    psi2_bad = build_psi_step_mutated(2)
    bad_ends = unpruned_raw_macro_ends(S_mut, R_mut, L_mut, psi2_bad, "s", 0, max_len=10)
    assert bad_ends != [("t", 2)] and len(bad_ends) > 1, f"Mutation failed to produce cheats: {bad_ends}"
    print(f"  PASS: {checked} exhaustive (B, M, sgn, i) + {unpruned_checks} unpruned B=2 + mutation test (cheats={bad_ends}).")


def eval_soca_ctl(Q, E_soca, L_soca, q0, i0, phi, c_cap):
    out = {q: [] for q in Q}
    for (src, w, dst) in E_soca:
        out[src].append((w, dst))
    cfgs = {(q0, i0)}
    kadj = {}
    dq = deque([(q0, i0)])
    while dq:
        q, i = dq.popleft()
        outs = []
        for (w, q2) in out[q]:
            if w == "zero":
                if i == 0:
                    outs.append((q2, 0))
            else:
                ni = i + w
                if ni >= 0:
                    if ni > c_cap:
                        raise RuntimeError(f"SOCA cap {c_cap}")
                    outs.append((q2, ni))
        kadj[(q, i)] = outs
        for c2 in outs:
            if c2 not in cfgs:
                cfgs.add(c2)
                dq.append(c2)
    kradj = {}
    for u, outs in kadj.items():
        for v in outs:
            kradj.setdefault(v, []).append(u)

    def ev(f):
        op = f[0]
        if op == "const":
            return set(cfgs) if f[1] else set()
        if op == "prop":
            return {c for c in cfgs if f[1] in L_soca[c[0]]}
        if op == "not":
            return cfgs - ev(f[1])
        if op == "and":
            return ev(f[1]) & ev(f[2])
        if op == "or":
            return ev(f[1]) | ev(f[2])
        if op == "imp":
            return (cfgs - ev(f[1])) | ev(f[2])
        if op == "EX":
            t = ev(f[1])
            return {u for u in cfgs if any(v in t for v in kadj[u])}
        if op == "EF":
            return ev(EU(TOP(), f[1]))
        if op == "EU":
            s1, s2 = ev(f[1]), ev(f[2])
            win = set(s2)
            dq2 = deque(s2)
            while dq2:
                v = dq2.popleft()
                for u in kradj.get(v, ()):
                    if u not in win and u in s1:
                        win.add(u)
                        dq2.append(u)
            return win
        if op == "EWU":
            s1 = ev(f[1])
            eu = ev(EU(f[1], f[2]))
            # Infinite path staying in s1: greatest fixpoint EG s1
            eg = set(s1)
            changed = True
            while changed:
                changed = False
                rem = set()
                for u in eg:
                    if not any(v in eg for v in kadj[u]):
                        rem.add(u)
                        changed = True
                eg -= rem
            return eu | eg
        raise ValueError(f"Bad CTL op: {op}")

    return (q0, i0) in ev(phi)


def eval_literal_ctls_on_ocp(S_new, R_new, L_new, B, psi_step, s_init, c_cap, phi_prime, use_unpruned=False):
    """Directly evaluate the literal translated CTL* formula AST phi_prime
    (built from tau_ctl(phi, psi_step)) on the raw OCP P without discarding it.
    Every E(...) subformula is structurally asserted to match one of the exact
    shapes emitted by tau_ctl / Phi', and psi_step is evaluated literally on
    raw OCP paths (zero gadget pruning when use_unpruned=True)."""
    real = P("real")
    real_init = (s_init, 0)
    kadj = {}
    cfgs = {real_init}
    dq = deque([real_init])
    while dq:
        s, i = dq.popleft()
        if use_unpruned:
            succs_u = unpruned_raw_macro_ends(S_new, R_new, L_new, psi_step, s, i, max_len=1 + ((1 << B) + 1) * B)
        else:
            succs = check_macro_gadget_smart(S_new, R_new, L_new, B, psi_step, s, i)
            succs_u = list(dict.fromkeys(succs))
        for (_, i2) in succs_u:
            if i2 > c_cap:
                raise RuntimeError(f"OCP cap {c_cap}")
        kadj[(s, i)] = succs_u
        for c2 in succs_u:
            if c2 not in cfgs:
                cfgs.add(c2)
                dq.append(c2)
    kradj = {}
    for u, outs in kadj.items():
        for v in outs:
            kradj.setdefault(v, []).append(u)

    def ev_lit(f):
        op = f[0]
        if op == "const":
            return set(cfgs) if f[1] else set()
        if op == "prop":
            return {c for c in cfgs if f[1] in L_new[c[0]]}
        if op == "nprop":
            return {c for c in cfgs if f[1] not in L_new[c[0]]}
        if op == "not":
            return cfgs - ev_lit(f[1])
        if op == "and":
            return ev_lit(f[1]) & ev_lit(f[2])
        if op == "or":
            return ev_lit(f[1]) | ev_lit(f[2])
        if op == "imp":
            return (cfgs - ev_lit(f[1])) | ev_lit(f[2])
        if op == "E":
            chi = f[1]
            # Shape 1 (EX / Phi'): E(psi_step & X(!real U (real & sub)))
            if (
                chi[0] == "and"
                and chi[1] == psi_step
                and chi[2][0] == "X"
                and chi[2][1][0] == "U"
                and chi[2][1][1] == NOT(real)
                and chi[2][1][2][0] == "and"
                and chi[2][1][2][1] == real
            ):
                t = ev_lit(chi[2][1][2][2])
                return {u for u in cfgs if any(v in t and "real" in L_new[v[0]] for v in kadj[u])}
            # Shape 2 (EU): E((real -> (sub1 & psi_step)) U (real & sub2))
            if (
                chi[0] == "U"
                and chi[1][0] == "imp"
                and chi[1][1] == real
                and chi[1][2][0] == "and"
                and chi[1][2][2] == psi_step
                and chi[2][0] == "and"
                and chi[2][1] == real
            ):
                s1 = ev_lit(chi[1][2][1])
                s2 = {c for c in ev_lit(chi[2][2]) if "real" in L_new[c[0]]}
                win = set(s2)
                dq2 = deque(s2)
                while dq2:
                    v = dq2.popleft()
                    for u in kradj.get(v, ()):
                        if u not in win and u in s1:
                            win.add(u)
                            dq2.append(u)
                return win
            # Shape 3 (EG in EWU): E(G(real -> (sub1 & psi_step)))
            if (
                chi[0] == "R"
                and chi[1] == BOT()
                and chi[2][0] == "imp"
                and chi[2][1] == real
                and chi[2][2][0] == "and"
                and chi[2][2][2] == psi_step
            ):
                eg = {c for c in ev_lit(chi[2][2][1]) if "real" in L_new[c[0]]}
                changed = True
                while changed:
                    changed = False
                    rem = set()
                    for u in eg:
                        if not any(v in eg for v in kadj[u]):
                            rem.add(u)
                            changed = True
                    eg -= rem
                return eg
            raise AssertionError(f"Unexpected E(...) AST shape in literal eval: {chi[0]}")
        raise ValueError(f"Unsupported literal CTL* op: {op}")

    return real_init in ev_lit(phi_prime)


def suite_2c_end_to_end():
    print("[Suite 2c] Testing Lemma 4 (literal tau_ctl/Phi' eval on raw OCP, B=2 unpruned + B=3)...")
    Q = ["q0", "q1", "q2", "q3"]
    E_soca = [
        ("q0", 5, "q1"),
        ("q1", -5, "q2"),
        ("q2", "zero", "q3"),
        ("q1", -5, "q0"),
        ("q3", 0, "q3"),
        ("q2", -2, "q3"),
    ]
    L_soca = {
        "q0": frozenset(["a"]),
        "q1": frozenset(["b"]),
        "q2": frozenset(["c"]),
        "q3": frozenset(["d"]),
    }
    a, b, c, d = P("a"), P("b"), P("c"), P("d")
    formulas = [
        EF(d),
        EF(AND(c, NOT(EX(TOP())))),
        EU(OR(a, b), AND(c, EX(d))),
        EWU(a, d),
        EWU(OR(a, b), d),
        EWU(b, d),
        EF(AND(b, EX(AND(c, EX(d))))),
        NOT(EF(AND(c, NOT(EX(d))))),
    ]
    trues = 0
    falses = 0
    for i0 in (0, 2):
        S_new, R_new, L_new, q_init, B = build_ocp_from_soca(Q, E_soca, L_soca, "q0", i0)
        psi_step = build_psi_step(B)
        for phi in formulas:
            phi_prime = E(AND(psi_step, X(U(NOT(P("real")), AND(P("real"), tau_ctl(phi, psi_step))))))
            want = eval_soca_ctl(Q, E_soca, L_soca, "q0", i0, phi, c_cap=12)
            got = eval_literal_ctls_on_ocp(S_new, R_new, L_new, B, psi_step, q_init, 12, phi_prime, use_unpruned=False)
            if want != got:
                raise AssertionError(f"SOCA->OCP mismatch i0={i0} phi={phi}: want={want} got={got}")
            if want:
                trues += 1
            else:
                falses += 1

    # Also test a genuine deadlock-ending SOCA (no self-loop on q3) with EWU,
    # and a non-zero cycle q0 --(+3)--> q1 --(-2)--> q2 --(-2)--> q0 (net -1, bounded!)
    Q2 = ["q0", "q1", "q2"]
    E2 = [("q0", 3, "q1"), ("q1", -2, "q2"), ("q2", -2, "q0"), ("q2", "zero", "q2")]
    L2 = {"q0": frozenset(["a"]), "q1": frozenset(["a"]), "q2": frozenset(["b"])}
    S_new, R_new, L_new, q_init, B = build_ocp_from_soca(Q2, E2, L2, "q0", 2)
    psi_step = build_psi_step(B)
    for phi in (EWU(a, BOT()), EWU(OR(a, b), BOT()), EF(AND(b, EX(b))), EF(AND(a, NOT(EX(TOP()))))):
        phi_prime = E(AND(psi_step, X(U(NOT(P("real")), AND(P("real"), tau_ctl(phi, psi_step))))))
        want = eval_soca_ctl(Q2, E2, L2, "q0", 2, phi, c_cap=10)
        got = eval_literal_ctls_on_ocp(S_new, R_new, L_new, B, psi_step, q_init, 10, phi_prime, use_unpruned=False)
        if want != got:
            raise AssertionError(f"SOCA2 deadlock mismatch phi={phi}: want={want} got={got}")
        if want:
            trues += 1
        else:
            falses += 1

    # B = 2 SOCA evaluated with 100% UNPRUNED raw-path psi_step evaluation on literal Phi' AST!
    Q3 = ["q0", "q1", "q2"]
    E3 = [("q0", 2, "q1"), ("q1", -2, "q2"), ("q2", "zero", "q0"), ("q1", -1, "q2")]
    L3 = {"q0": frozenset(["a"]), "q1": frozenset(["b"]), "q2": frozenset(["c"])}
    for i0 in (0, 1):
        S3, R3, L3_new, q_init3, B3 = build_ocp_from_soca(Q3, E3, L3, "q0", i0)
        assert B3 == 2
        psi3 = build_psi_step(B3)
        for phi in (
            EX(b),
            EF(AND(c, NOT(EX(TOP())))),
            EU(OR(a, b), AND(c, EX(a))),
            EWU(OR(a, OR(b, c)), BOT()),
        ):
            phi_prime = E(AND(psi3, X(U(NOT(P("real")), AND(P("real"), tau_ctl(phi, psi3))))))
            want = eval_soca_ctl(Q3, E3, L3, "q0", i0, phi, c_cap=8)
            got = eval_literal_ctls_on_ocp(S3, R3, L3_new, B3, psi3, q_init3, 8, phi_prime, use_unpruned=True)
            if want != got:
                raise AssertionError(f"SOCA3 unpruned B=2 mismatch i0={i0} phi={phi}: want={want} got={got}")
            if want:
                trues += 1
            else:
                falses += 1

    print(f"  PASS: {trues + falses} literal Phi'/tau_ctl end-to-end checks ({trues} True, {falses} False; incl. 8 unpruned B=2), 0 mismatches.")


def main():
    suite_0_ast_audit()
    suite_1a_gba_equiv()
    suite_1b_ocg_reduction()
    suite_2ab_macro_gadgets()
    suite_2c_end_to_end()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
