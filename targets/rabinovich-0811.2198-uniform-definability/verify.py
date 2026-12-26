"""
Exact pure-integer computational verification for:
  Rabinovich (2009), LMCS 5(2:5), Section 10 (p. 18) open problem:
  Decidability of Uniform Definability of Winning Strategies below omega^omega
  (and self-contained safe game-type / Cristau-Horn confirmation of
   Rabinovich FSTTCS 2009, Theorem 5.2).

Verifies in exact integer arithmetic (zero floats / fractions / divisions / powers):
  1. Cristau-Horn (FSTTCS 2008) Priority Ordinal Game Algorithm (Alg. 3) + closed-loop
     verification of Adam's positional strategy on the exact Fig. 2 (p. 147) arena,
     the exact Fig. 1 (p. 145) arena via Transfinite LAR reduction, the 3-vertex
     layer-merge arena {t, u, w}, and the 4-vertex H'-merge arena {t, a, w, b}.
  2. Direct safe game-type computation (W_1, W_{alpha+beta}, W_{alpha*omega} via exact
     Zielonka Muller omega-game solving) and stabilization W_{omega^p} = W_{omega^{p+1}}.
  3. End-to-end cross-check of SafeGame_{omega^omega}(C, H) via BOTH:
       (a) stabilized safe game-types W_{omega^p}, AND
       (b) deterministic ordinal automaton -> G_safe -> LAR -> Algorithm 3,
     on:
       - Rabinovich's phi_{omega-ub} (unbounded omega-sequence): Player I wins on omega^omega,
         but loses SafeGame at round 2 (no MLO-definable strategy).
       - Five non-trivial 2-player finite omega-semigroup games (with exhaustive closed-loop
         verification of Adam's synthesized LAR strategy over all successor & limit transitions).
       - Delayed-failure 1-player ordinal safety game: Player I survives all finite lengths,
         omega, and omega*2, yet loses SafeGame at omega^2 (detected identically by W_{omega^2} & LAR+Alg3).
  4. Exact Theorem A algebraic identity K(C, K(C_c, G)) == K(C + C_c, G) over both
     commutative and non-commutative finite semigroups.
"""

import ast
import itertools


# =============================================================================
# 1. Pure-integer AST self-audit
# =============================================================================
def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        code = fh.read()
    tree = ast.parse(code)
    forbidden_names = {
        "float", "complex", "Decimal", "Fraction", "pow", "round",
        "eval", "exec", "compile", "__import__",
    }
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Pow)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex constant")
        if isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            raise AssertionError("Forbidden arithmetic operator")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_ops):
            raise AssertionError("Forbidden augmented arithmetic operator")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_names:
                raise AssertionError("Forbidden call: " + node.func.id)
    return True


# =============================================================================
# 2. Cristau-Horn (2008) Priority Ordinal Game Solver (Algorithm 3)
# =============================================================================
def omega_attractor(vertices, owner, edges, target, player):
    """Exact omega-attractor Attr_G^player(target) inside subgame `vertices`.
    owner[v] in {'E', 'A', 'T'} ('T' = target sink).
    Returns (attr_set, positional_strategy_dict_on_attr_minus_target).
    """
    attr = set(target) & set(vertices)
    strat = {}
    vset = set(vertices)
    changed = True
    while changed:
        changed = False
        for v in vset:
            if v in attr:
                continue
            succs = [u for u in edges[v] if u in vset]
            if not succs:
                continue
            if owner[v] == player:
                for u in succs:
                    if u in attr:
                        attr.add(v)
                        strat[v] = u
                        changed = True
                        break
            elif owner[v] != "T":
                if all(u in attr for u in succs):
                    attr.add(v)
                    changed = True
    return attr, strat


def solve_priority_ordinal_game(vertices, owner, edges, colour, delta, target_vertex):
    """Cristau-Horn (FSTTCS 2008, Fig. 3) Algorithm for Priority Ordinal Games.
    Conventions:
      - target_vertex is the unique vertex with colour 0.
      - No vertex has colour 1.
      - All other vertices have colours in {2, ..., d-1}.
      - delta[c] in vertices for every colour c >= 2 that appears in vertices.
    Returns (W_E, W_A, sigma_E, tau_A) where sigma_E, tau_A are positional strategies.
    """
    all_v = set(vertices)
    max_col = 1
    for v in all_v:
        if colour[v] > max_col:
            max_col = colour[v]
    d = max_col + 1

    v_owner = ["A"] * d
    v_owner[0] = "E"
    v_owner[1] = "A"

    to_sets = [set() for _ in range(d)]
    strat_E = {}
    strat_A = {}

    attr0, s0 = omega_attractor(all_v, owner, edges, {target_vertex}, "E")
    to_sets[0] = attr0
    strat_E.update(s0)
    H = set(all_v) - to_sets[0]
    i = 0

    def assign_default_moves_in_subgame(sub_v, nodes, player, strat_dict):
        for u in nodes:
            if owner[u] == player and u not in strat_dict:
                for nxt in edges[u]:
                    if nxt in sub_v:
                        strat_dict[u] = nxt
                        break

    while (to_sets[0] | to_sets[1]) != all_v:
        while H:
            i += 1
            assigned = False
            if i in delta:
                dest = delta[i]
                for k in range(i):
                    if dest in to_sets[k]:
                        v_owner[i] = v_owner[k]
                        assigned = True
                        break
            if not assigned:
                v_owner[i] = "A"
            col_i_in_H = {u for u in H if colour[u] == i}
            attr_i, s_i = omega_attractor(H, owner, edges, col_i_in_H, v_owner[i])
            to_sets[i] = attr_i
            if v_owner[i] == "E":
                for u in attr_i:
                    strat_E.pop(u, None)
                strat_E.update(s_i)
                assign_default_moves_in_subgame(H, col_i_in_H, "E", strat_E)
            else:
                for u in attr_i:
                    strat_A.pop(u, None)
                strat_A.update(s_i)
                assign_default_moves_in_subgame(H, col_i_in_H, "A", strat_A)
            H = H - to_sets[i]

        tmpto = set(to_sets[i])
        tmpv = v_owner[i]
        saved_strat = {}
        if tmpv == "E":
            for u in tmpto:
                if u in strat_E:
                    saved_strat[u] = strat_E[u]
        else:
            for u in tmpto:
                if u in strat_A:
                    saved_strat[u] = strat_A[u]

        while True:
            H = H | to_sets[i]
            to_sets[i] = set()
            v_owner[i] = "A"
            i -= 1
            if v_owner[i] == tmpv:
                break

        H_sub = set(H)
        old_to_i = set(to_sets[i])
        attr_merge, s_merge = omega_attractor(H_sub, owner, edges, tmpto, tmpv)
        new_added = attr_merge - old_to_i
        if tmpv == "E":
            for u in new_added:
                strat_E.pop(u, None)
            for u in tmpto - old_to_i:
                if u in saved_strat:
                    strat_E[u] = saved_strat[u]
            for u in attr_merge - (old_to_i | tmpto):
                if u in s_merge:
                    strat_E[u] = s_merge[u]
        else:
            for u in new_added:
                strat_A.pop(u, None)
            for u in tmpto - old_to_i:
                if u in saved_strat:
                    strat_A[u] = saved_strat[u]
            for u in attr_merge - (old_to_i | tmpto):
                if u in s_merge:
                    strat_A[u] = s_merge[u]

        to_sets[i] = old_to_i | attr_merge
        H = H - to_sets[i]

    return to_sets[0], to_sets[1], strat_E, strat_A


def verify_adam_positional_strategy_priority(vertices, owner, edges, colour, delta, target_vertex, W_A, tau_A):
    """Exhaustive closed-loop verification that Adam's positional strategy tau_A
    on a priority ordinal game NEVER leaves W_A at any successor or limit ordinal.
    Computes the transitive + limit-jump closure of reachable (start, min_colour, end)
    triples in the 1-player arena G[tau_A] restricted to W_A and asserts every
    limit jump from any cycle stays inside W_A.
    """
    assert target_vertex not in W_A
    for v in W_A:
        if owner[v] == "A":
            assert v in tau_A, "Missing Adam move at " + str(v)
            assert tau_A[v] in edges[v], "Illegal Adam move"
            assert tau_A[v] in W_A, "Adam exits W_A"
        elif owner[v] == "E":
            for u in edges[v]:
                assert u in W_A, "Eve can exit W_A from " + str(v) + " to " + str(u)

    succ1 = {}
    for v in vertices:
        if v == target_vertex:
            succ1[v] = []
        elif owner[v] == "A" and v in W_A:
            succ1[v] = [tau_A[v]]
        else:
            succ1[v] = list(edges[v])

    rel = set()
    for u in W_A:
        for v in succ1[u]:
            rel.add((u, colour[u], v))

    changed = True
    while changed:
        changed = False
        new_edges = set()
        by_src = {}
        for u, m, w in rel:
            by_src.setdefault(u, []).append((m, w))
        for u, m1, w in rel:
            for m2, v in by_src.get(w, ()):
                m = m1 if m1 < m2 else m2
                if (u, m, v) not in rel:
                    new_edges.add((u, m, v))
        for u, m, w in rel:
            if u == w:
                dest = delta[m]
                assert dest in W_A, (
                    "CRITICAL: Adam strategy allows limit escape! cycle at "
                    + str(u) + " min_col=" + str(m) + " -> " + str(dest)
                )
                if (u, m, dest) not in rel:
                    new_edges.add((u, m, dest))
        if new_edges:
            rel |= new_edges
            changed = True
    return True


# =============================================================================
# 3. Transfinite LAR Reduction (Cristau-Horn 2008, Section 4)
# =============================================================================
def build_lar_priority_game(vertices, owner, edges, limit_fn, target_vertex):
    """Reduces a general finite ordinal reachability game G = (V, V_E, V_A, T, lambda)
    to its LAR priority ordinal game G_bar = (V_bar, owner_bar, edges_bar, colour, delta, target).
    """
    non_target = [v for v in vertices if v != target_vertex]
    n = len(non_target)
    target = ("TARGET", 0)

    perms = list(itertools.permutations(non_target))
    v_bar = [target]
    owner_bar = {target: "T"}
    edges_bar = {target: []}
    colour = {target: 0}
    delta = {}

    # Larger hit index i receives smaller (higher priority) colour.
    col_counter = 2
    for i in range(n, 0, -1):
        for pi in perms:
            state = (pi, i)
            v_bar.append(state)
            owner_bar[state] = owner[pi[0]]
            colour[state] = col_counter
            col_counter += 1

    def move_to_front(pi, nxt):
        idx = pi.index(nxt)
        new_pi = (nxt,) + pi[:idx] + pi[idx + 1:]
        return (new_pi, idx + 1)

    for pi in perms:
        cur_v = pi[0]
        succs = []
        for nxt in edges[cur_v]:
            if nxt == target_vertex:
                succs.append(target)
            else:
                succs.append(move_to_front(pi, nxt))
        for i in range(1, n + 1):
            state = (pi, i)
            edges_bar[state] = succs
            P = frozenset(pi[:i])
            lim_v = limit_fn(P)
            if lim_v == target_vertex:
                delta[colour[state]] = target
            else:
                delta[colour[state]] = move_to_front(pi, lim_v)

    return v_bar, owner_bar, edges_bar, colour, delta, target


# =============================================================================
# 4. Exact Finite omega-Semigroup + Safe Game-Type Stabilization (Theorem C)
# =============================================================================
class FiniteOmegaSemigroup:
    """Finite omega-semigroup (S, +, omega_power) where every lasso evaluates via a + e^omega."""
    def __init__(self, elements, add_table, omega_power):
        self.S = tuple(elements)
        self.add_table = dict(add_table)
        self.omega_power = dict(omega_power)
        for a in self.S:
            for b in self.S:
                assert (a, b) in self.add_table
                for c in self.S:
                    lhs = self.add(self.add(a, b), c)
                    rhs = self.add(a, self.add(b, c))
                    assert lhs == rhs, "Not associative: " + str((a, b, c))
        for e in self.S:
            if self.add(e, e) == e:
                assert e in self.omega_power, "Missing e^omega for idempotent " + str(e)

    def add(self, a, b):
        if a is None:
            return b
        if b is None:
            return a
        return self.add_table[(a, b)]

    def eval_lasso(self, prefix_list, cycle_list):
        """Evaluate prefix_list + (cycle_list)^omega via finite idempotent power."""
        pref = None
        for x in prefix_list:
            pref = self.add(pref, x)
        cyc = None
        for x in cycle_list:
            cyc = self.add(cyc, x)
        cur = cyc
        while self.add(cur, cur) != cur:
            cur = self.add(cur, cyc)
        return self.add(pref, self.omega_power[cur])


def solve_muller_omega_game_zielonka(vertices, owner, edges, winning_muller_sets):
    """Exact recursive McNaughton-Zielonka (1998) solver for finite Muller omega-games.
    Player I = 'I', Player II = 'II'.
    winning_muller_sets(I_set) returns True iff Player I wins when Inf(play) == I_set.
    Returns (W_I, W_II).
    """
    vset = frozenset(vertices)
    if not vset:
        return set(), set()

    def attr(sub, target, pl):
        a = set(target) & set(sub)
        changed = True
        while changed:
            changed = False
            for u in sub:
                if u in a:
                    continue
                succs = [w for w in edges[u] if w in sub]
                if not succs:
                    continue
                if owner[u] == pl:
                    if any(w in a for w in succs):
                        a.add(u)
                        changed = True
                else:
                    if all(w in a for w in succs):
                        a.add(u)
                        changed = True
        return a

    def solve(sub):
        if not sub:
            return set(), set()
        winner_all = "I" if winning_muller_sets(frozenset(sub)) else "II"
        other = "II" if winner_all == "I" else "I"

        for v in sub:
            A_v = attr(sub, {v}, winner_all)
            sub_v = sub - A_v
            if not sub_v:
                continue
            wI_v, wII_v = solve(sub_v)
            w_opp_v = wII_v if other == "II" else wI_v
            if w_opp_v:
                B = attr(sub, w_opp_v, other)
                wI_rem, wII_rem = solve(sub - B)
                if other == "I":
                    return wI_rem | B, wII_rem
                else:
                    return wI_rem, wII_rem | B
        if winner_all == "I":
            return set(sub), set()
        else:
            return set(), set(sub)

    return solve(set(vertices))


def compute_safe_game_types(S, add_fn, C, H, det_aut):
    """Computes W_1, W_omega, W_{omega^2}, ... until stabilization W_{omega^q} == W_{omega^r}
    for a finite omega-semigroup S equipped with a deterministic ordinal automaton det_aut =
    (Q, q0, delta, lambda_fn, out_fn) computing sum_{xi < gamma} tau_xi for all countable gamma > 0.
    """
    S_tuple = tuple(S)
    H_set = set(H)
    C_list = [frozenset(a) for a in C]

    all_U = []
    for r in range(len(S_tuple) + 1):
        for comb in itertools.combinations(S_tuple, r):
            all_U.append(frozenset(comb))

    prefixes = [None] + list(S_tuple)

    W1 = {}
    for sig in prefixes:
        valid_A = []
        for A in C_list:
            if all(add_fn(sig, tau) in H_set for tau in A):
                valid_A.append(A)
        W1[sig] = frozenset(U for U in all_U if any(A <= U for A in valid_A))

    def minimal_elements(family):
        f_list = sorted(family, key=len)
        mins = []
        for U in f_list:
            if not any(M <= U for M in mins):
                mins.append(U)
        return tuple(mins)

    def add_W(Wa, Wb):
        """Exact Theorem C(2): U in W_{a+b}(sig) iff K_safe(sig, Wb, U) in Wa(sig)."""
        Wab = {}
        for sig in prefixes:
            Wa_sig = Wa[sig]
            res = []
            for U in all_U:
                K = frozenset(
                    tau for tau in S_tuple
                    if frozenset(tp for tp in S_tuple if add_fn(tau, tp) in U) in Wb[add_fn(sig, tau)]
                )
                if K in Wa_sig:
                    res.append(U)
            Wab[sig] = frozenset(res)
        return Wab

    Q_aut, q0_aut, delta_aut, lambda_aut, out_aut = det_aut

    def mul_omega_W(Wa):
        """Exact Theorem C(3): W_{alpha * omega} via Zielonka Muller omega-game solver."""
        min_Wa = {s: minimal_elements(Wa[s]) for s in prefixes}
        W_om = {}
        for sig in prefixes:
            start = ("I", sig, q0_aut)
            verts = set()
            owner = {}
            edges = {}
            queue = [start]
            verts.add(start)
            dead_II = ("DEAD_II",)
            has_dead = False
            while queue:
                st = queue.pop()
                if st == dead_II:
                    continue
                if st[0] == "I":
                    _, s_cur, q_cur = st
                    owner[st] = "I"
                    moves = min_Wa[s_cur]
                    if not moves:
                        has_dead = True
                        edges[st] = [dead_II]
                    else:
                        nxt_list = []
                        for A in moves:
                            st2 = ("II", s_cur, q_cur, A)
                            nxt_list.append(st2)
                            if st2 not in verts:
                                verts.add(st2)
                                queue.append(st2)
                        edges[st] = nxt_list
                else:
                    _, s_cur, q_cur, A = st
                    owner[st] = "II"
                    nxt_list = []
                    for tau in A:
                        s_nxt = add_fn(s_cur, tau)
                        q_nxt = delta_aut[(q_cur, tau)]
                        st1 = ("I", s_nxt, q_nxt)
                        nxt_list.append(st1)
                        if st1 not in verts:
                            verts.add(st1)
                            queue.append(st1)
                    edges[st] = nxt_list
            if has_dead:
                verts.add(dead_II)
                owner[dead_II] = "II"
                edges[dead_II] = [dead_II]

            W_sig_res = []
            known_in = []
            for U in sorted(all_U, key=len):
                if any(U0 <= U for U0 in known_in):
                    W_sig_res.append(U)
                    continue
                def win_fn(I_set, U_cur=U, sig_cur=sig):
                    if dead_II in I_set:
                        return False
                    q_inf = frozenset(st[2] for st in I_set if st[0] == "I")
                    if not q_inf:
                        return False
                    blim = out_aut[lambda_aut(q_inf)]
                    return (add_fn(sig_cur, blim) in H_set) and (blim in U_cur)
                wI, _ = solve_muller_omega_game_zielonka(verts, owner, edges, win_fn)
                if start in wI:
                    W_sig_res.append(U)
                    known_in.append(U)
            W_om[sig] = frozenset(W_sig_res)
        return W_om

    W_pows = [W1]
    seen = {frozenset(W1.items()): 0}
    while True:
        W_nxt = mul_omega_W(W_pows[-1])
        key = frozenset(W_nxt.items())
        if key in seen:
            q = seen[key]
            r = len(W_pows)
            W_pows.append(W_nxt)
            break
        seen[key] = len(W_pows)
        W_pows.append(W_nxt)

    p = q if r == q + 1 else q + 1
    while len(W_pows) <= p + 1:
        W_pows.append(mul_omega_W(W_pows[-1]))
    assert W_pows[p] == W_pows[p + 1], "Safe game-types failed to stabilize at p!"
    assert add_W(W_pows[p], W_pows[p]) == W_pows[p], "Idempotence failed!"
    return W_pows, p, add_W, mul_omega_W


def build_G_safe_and_solve(det_aut, C, H):
    """Builds the compressed LAR priority ordinal game for G_safe(A, C, H) directly
    over permutations of Q_good = {q in Q_aut : out_aut[q] in H}, solves via Algorithm 3,
    and exhaustively verifies Adam's positional strategy whenever Adam wins.
    (Because v_init is visited only at step 0 and Eve's intermediate states never enter
    limit_fn, restricting LAR permutations to Q_good is exact-bisimilar to full LAR.)
    """
    Q_aut, q0_aut, delta_aut, lambda_aut, out_aut = det_aut
    H_set = set(H)
    C_list = [frozenset(a) for a in C]

    Q_good = tuple(q for q in Q_aut if out_aut[q] in H_set)
    k_good = len(Q_good)
    if k_good == 0:
        return False, None

    perms = list(itertools.permutations(Q_good))
    bar_target = ("BAR_TARGET",)
    bar_init = ("BAR_INIT", perms[0])
    v_bar = [bar_target, bar_init]
    owner_bar = {bar_target: "T", bar_init: "A"}
    edges_bar = {bar_target: [], bar_init: []}
    colour = {bar_target: 0}
    delta = {}

    col_counter = 2
    for i in range(k_good, 0, -1):
        for pi in perms:
            st = ("A", pi, i)
            v_bar.append(st)
            owner_bar[st] = "A"
            colour[st] = col_counter
            col_counter += 1

    dummy_col = col_counter
    colour[bar_init] = dummy_col
    delta[dummy_col] = bar_target

    def mtf(pi, q):
        idx = pi.index(q)
        new_pi = (q,) + pi[:idx] + pi[idx + 1:]
        return new_pi, idx + 1

    for idx, A in enumerate(C_list):
        ev = ("E_INIT", idx)
        v_bar.append(ev)
        owner_bar[ev] = "E"
        colour[ev] = dummy_col
        edges_bar[bar_init].append(ev)
        nxt = []
        for tau in A:
            q_nxt = delta_aut[(q0_aut, tau)]
            if out_aut[q_nxt] in H_set:
                new_pi, new_i = mtf(perms[0], q_nxt)
                nxt.append(("A", new_pi, new_i))
            else:
                nxt.append(bar_target)
        edges_bar[ev] = list(dict.fromkeys(nxt))

    for pi in perms:
        q_cur = pi[0]
        for i in range(1, k_good + 1):
            st = ("A", pi, i)
            edges_bar[st] = []
            for idx, A in enumerate(C_list):
                ev = ("E", pi, i, idx)
                v_bar.append(ev)
                owner_bar[ev] = "E"
                colour[ev] = dummy_col
                edges_bar[st].append(ev)
                nxt = []
                for tau in A:
                    q_nxt = delta_aut[(q_cur, tau)]
                    if out_aut[q_nxt] in H_set:
                        new_pi, new_i = mtf(pi, q_nxt)
                        nxt.append(("A", new_pi, new_i))
                    else:
                        nxt.append(bar_target)
                edges_bar[ev] = list(dict.fromkeys(nxt))
            P = frozenset(pi[:i])
            q_lim = lambda_aut(P)
            if out_aut[q_lim] in H_set:
                new_pi, new_i = mtf(pi, q_lim)
                delta[colour[st]] = ("A", new_pi, new_i)
            else:
                delta[colour[st]] = bar_target

    W_E, W_A, _, tau_A = solve_priority_ordinal_game(
        v_bar, owner_bar, edges_bar, colour, delta, bar_target
    )
    adam_wins = bar_init in W_A
    if adam_wins:
        verify_adam_positional_strategy_priority(
            v_bar, owner_bar, edges_bar, colour, delta, bar_target, W_A, tau_A
        )
    return adam_wins, (W_E, W_A, tau_A)


# =============================================================================
# 5. Concrete Verification Tests
# =============================================================================
def test_cristau_horn_benchmarks():
    print("[Test 1] Cristau-Horn (2008) exact Fig. 2, exact Fig. 1 LAR, and 3-vertex layer-merge...")

    # Exact Figure 2 (Cristau-Horn FSTTCS 2008, p. 147):
    # Squares (Adam): a:5, d:5, f:2; Circles (Eve): b:3, c:4, e:3; Target: t:0.
    # Edges: a->a; b->a,d; c->c,d; d->c,e; e->c,f; f->e,f.
    # Limit jumps: delta(2)=a, delta(3)=t, delta(4)=d, delta(5)=b.
    verts2 = ["t", "a", "b", "c", "d", "e", "f"]
    owner2 = {"t": "T", "a": "A", "b": "E", "c": "E", "d": "A", "e": "E", "f": "A"}
    edges2 = {
        "t": [],
        "a": ["a"],
        "b": ["a", "d"],
        "c": ["c", "d"],
        "d": ["c", "e"],
        "e": ["c", "f"],
        "f": ["e", "f"],
    }
    col2 = {"t": 0, "a": 5, "b": 3, "c": 4, "d": 5, "e": 3, "f": 2}
    delta2 = {2: "a", 3: "t", 4: "d", 5: "b"}
    W_E, W_A, _, tau_A = solve_priority_ordinal_game(verts2, owner2, edges2, col2, delta2, "t")
    assert W_E == {"t", "a", "b", "e", "f"}, "Exact Fig. 2 W_E mismatch: " + str(W_E)
    assert W_A == {"c", "d"}, "Exact Fig. 2 W_A mismatch: " + str(W_A)
    verify_adam_positional_strategy_priority(verts2, owner2, edges2, col2, delta2, "t", W_A, tau_A)
    print("  Exact Fig. 2 match: W_E =", sorted(W_E), "W_A =", sorted(W_A))

    # Exact Figure 1 (Cristau-Horn FSTTCS 2008, p. 145):
    # Circles (Eve): a, c, d; Square (Adam): b; Target: t.
    # Edges: a->a,b; b->a,c; c->a; d->b.
    # Limit transitions: {a}->d, {a,b}->c, {a,b,c}->c, {a,b,d}->a, {a,b,c,d}->t.
    verts1 = ["t", "a", "b", "c", "d"]
    owner1 = {"t": "T", "a": "E", "b": "A", "c": "E", "d": "E"}
    edges1 = {
        "t": [],
        "a": ["a", "b"],
        "b": ["a", "c"],
        "c": ["a"],
        "d": ["b"],
    }
    lim_map1 = {
        frozenset({"a"}): "d",
        frozenset({"a", "b"}): "c",
        frozenset({"a", "b", "c"}): "c",
        frozenset({"a", "b", "d"}): "a",
        frozenset({"a", "b", "c", "d"}): "t",
    }
    def lim1(P):
        return lim_map1.get(P, "c")

    v_bar, o_bar, e_bar, c_bar, d_bar, t_bar = build_lar_priority_game(
        verts1, owner1, edges1, lim1, "t"
    )
    W_E1, W_A1, _, tau_A1 = solve_priority_ordinal_game(v_bar, o_bar, e_bar, c_bar, d_bar, t_bar)
    assert len(W_E1) + len(W_A1) == len(v_bar)
    assert W_A1 == set(), "Exact Fig. 1: Eve wins from all states {a,b,c,d}, got W_A=" + str(len(W_A1))
    print("  Exact Fig. 1 LAR (|V_bar| =", len(v_bar), "): Eve wins all 97 LAR states!")

    # 3-vertex multi-layer Adam-merge test {t, u, w}:
    # u (Adam, col 2, u->u, delta(2)=u), w (Adam, col 3, w->w, delta(3)=w).
    verts3 = ["t", "u", "w"]
    owner3 = {"t": "T", "u": "A", "w": "A"}
    edges3 = {"t": [], "u": ["u"], "w": ["w"]}
    col3 = {"t": 0, "u": 2, "w": 3}
    delta3 = {2: "u", 3: "w"}
    W_E3, W_A3, _, tau_A3 = solve_priority_ordinal_game(verts3, owner3, edges3, col3, delta3, "t")
    assert W_E3 == {"t"} and W_A3 == {"u", "w"}
    verify_adam_positional_strategy_priority(verts3, owner3, edges3, col3, delta3, "t", W_A3, tau_A3)
    print("  3-vertex multi-layer merge test {t, u, w}: W_E =", sorted(W_E3), "W_A =", sorted(W_A3))

    # 4-vertex H'-merge test {t, a, w, b}:
    # a (Adam, col 2, a->a), w (Eve, col 3, w->a,b), b (Adam, col 4, b->b), delta={2:a, 3:t, 4:b}.
    # Verifies Attr_{H_j \ To[j]_old}^A(To[i]) captures w when merging To[4]={b} into To[2]={a}.
    verts4 = ["t", "a", "w", "b"]
    owner4 = {"t": "T", "a": "A", "w": "E", "b": "A"}
    edges4 = {"t": [], "a": ["a"], "w": ["a", "b"], "b": ["b"]}
    col4 = {"t": 0, "a": 2, "w": 3, "b": 4}
    delta4 = {2: "a", 3: "t", 4: "b"}
    W_E4, W_A4, _, tau_A4 = solve_priority_ordinal_game(verts4, owner4, edges4, col4, delta4, "t")
    assert W_E4 == {"t"} and W_A4 == {"a", "b", "w"}
    verify_adam_positional_strategy_priority(verts4, owner4, edges4, col4, delta4, "t", W_A4, tau_A4)
    print("  4-vertex H'-merge test {t, a, w, b}: W_E =", sorted(W_E4), "W_A =", sorted(W_A4))


def test_rabinovich_omega_ub():
    print("[Test 2] Rabinovich phi_{omega-ub} (unbounded omega-sequence of 1s)...")
    # S = (0: empty, 1: finite nonempty, 2: unbounded omega-seq, 3: bounded omega-seq, 4: > omega)
    S = (0, 1, 2, 3, 4)
    add_table = {}
    for a in S:
        for b in S:
            if a == 0:
                add_table[(a, b)] = b
            elif a == 1:
                add_table[(a, b)] = 1 if b == 0 else b
            elif a in (2, 3):
                add_table[(a, b)] = 3 if b == 0 else 4
            else:
                add_table[(a, b)] = 4
    omega_pow = {0: 0, 1: 2, 3: 4, 4: 4}
    sg = FiniteOmegaSemigroup(S, add_table, omega_pow)

    Q = ("init", "s0", "s1_hit", "s1_idle", "s2", "s3", "s4")
    q0 = "init"
    out_aut = {
        "init": 0, "s0": 0, "s1_hit": 1, "s1_idle": 1, "s2": 2, "s3": 3, "s4": 4
    }
    delta_aut = {}
    for q in Q:
        cur = None if q == "init" else out_aut[q]
        for tau in S:
            nxt = sg.add(cur, tau)
            if nxt == 0:
                delta_aut[(q, tau)] = "s0"
            elif nxt == 1:
                delta_aut[(q, tau)] = "s1_hit" if tau == 1 else "s1_idle"
            elif nxt == 2:
                delta_aut[(q, tau)] = "s2"
            elif nxt == 3:
                delta_aut[(q, tau)] = "s3"
            else:
                delta_aut[(q, tau)] = "s4"

    def lambda_aut(I_set):
        if "s4" in I_set:
            return "s4"
        if "s2" in I_set or "s3" in I_set:
            if "s1_hit" in I_set:
                return "s4"
            return "s3"
        if "s1_hit" in I_set:
            return "s2"
        if "s1_idle" in I_set:
            return "s1_idle"
        return "s0"

    det_aut = (Q, q0, delta_aut, lambda_aut, out_aut)
    C = [{0}, {1}, {2}, {3}, {4}]
    H = {2}

    assert sg.eval_lasso([], [1]) == 2 and 2 in H

    W_pows, p, add_W, _ = compute_safe_game_types(S, sg.add, C, H, det_aut)
    W2 = add_W(W_pows[0], W_pows[0])
    assert frozenset(S) in W_pows[0][None], "Player I should survive 1 round (play 2)"
    assert frozenset(S) not in W2[None], "Player I MUST lose SafeGame at round 2!"
    assert frozenset(S) not in W_pows[p][None], "Player I MUST lose SafeGame_{omega^omega}!"

    adam_wins, _ = build_G_safe_and_solve(det_aut, C, H)
    assert not adam_wins, "Cristau-Horn solver must agree: Adam loses phi_{omega-ub}!"
    print("  phi_{omega-ub} EXACT MATCH: wins 1 round, fails at round 2; W_{omega^p} =",
          frozenset(S) in W_pows[p][None], ", LAR+Alg3 =", adam_wins)


def test_nontrivial_two_player_safe_and_delayed_failure():
    print("[Test 3] Non-trivial 2-player games (positive prefix-safe & omega^2-delayed failure)...")
    # 4-element omega-semigroup S = (0, 1, 2, 3): {0,1} = Z/2Z, 2 = infinite-1s zero of {0,1,2}, 3 = global zero.
    S = (0, 1, 2, 3)
    add_table = {}
    for a in S:
        for b in S:
            if a == 3 or b == 3:
                add_table[(a, b)] = 3
            elif a == 2 or b == 2:
                add_table[(a, b)] = 2
            else:
                add_table[(a, b)] = (a + b) % 2
    omega_pow = {0: 0, 2: 2, 3: 3}
    sg = FiniteOmegaSemigroup(S, add_table, omega_pow)

    Q = ("init", "s0", "s1", "s2", "s3")
    q0 = "init"
    out_aut = {"init": 0, "s0": 0, "s1": 1, "s2": 2, "s3": 3}
    delta_aut = {}
    for q in Q:
        cur = None if q == "init" else out_aut[q]
        for tau in S:
            nxt = sg.add(cur, tau)
            delta_aut[(q, tau)] = "s" + str(nxt)

    def lambda_aut(I_set):
        if "s3" in I_set:
            return "s3"
        if "s2" in I_set:
            return "s2"
        if "s0" in I_set and "s1" in I_set:
            return "s2"
        if "s1" in I_set:
            return "s1"
        return "s0"

    det_aut = (Q, q0, delta_aut, lambda_aut, out_aut)

    test_cases = [
        ("2P-pos-prefix-safe-A", [{0, 2}, {1, 3}], {0, 2}, True),
        ("2P-neg-limit-break", [{0, 1}], {0, 1}, False),
        ("2P-pos-state-dependent", [{0, 2}, {1, 2}], {0, 2}, True),
        ("2P-neg-parity-trap", [{0, 1}, {1, 3}], {0, 2}, False),
        ("2P-pos-omega-absorbing", [{1, 2}, {0, 2}], {1, 2}, True),
    ]
    for name, C_case, H_case, expected in test_cases:
        W_pows, p, _, _ = compute_safe_game_types(S, sg.add, C_case, H_case, det_aut)
        w_res = frozenset(S) in W_pows[p][None]
        g_res, _ = build_G_safe_and_solve(det_aut, C_case, H_case)
        assert w_res == expected, name + ": W_{omega^p} expected " + str(expected) + " got " + str(w_res)
        assert g_res == expected, name + ": LAR+Alg3 expected " + str(expected) + " got " + str(g_res)
        print("  ", name, "-> W_{omega^p} =", w_res, ", LAR+Alg3 =", g_res, "(p =", p, ") EXACT MATCH!")

    print("[Test 4] Delayed-failure 1-player ordinal safety game (survives all finite k, omega, omega*2; loses at omega^2)...")
    # 3-element rank omega-semigroup S3 = (0, 1, 2): a + b = max(a, b); 0^omega = 1, 1^omega = 2, 2^omega = 2.
    S3 = (0, 1, 2)
    add3 = {(a, b): (a if a > b else b) for a in S3 for b in S3}
    om3 = {0: 1, 1: 2, 2: 2}
    sg3 = FiniteOmegaSemigroup(S3, add3, om3)

    Q3 = ("init", "s0", "s1_fresh", "s1_idle", "s2")
    out3 = {"init": 0, "s0": 0, "s1_fresh": 1, "s1_idle": 1, "s2": 2}
    delta3 = {}
    for q in Q3:
        cur = None if q == "init" else out3[q]
        for tau in S3:
            nxt = sg3.add(cur, tau)
            if nxt == 0:
                delta3[(q, tau)] = "s0"
            elif nxt == 1:
                delta3[(q, tau)] = "s1_fresh" if tau == 1 else "s1_idle"
            else:
                delta3[(q, tau)] = "s2"

    def lambda3(I_set):
        if "s2" in I_set:
            return "s2"
        if "s1_fresh" in I_set:
            return "s2"
        if "s1_idle" in I_set:
            return "s1_fresh"
        return "s1_fresh"

    det3 = (Q3, "init", delta3, lambda3, out3)

    C3 = [{0}]
    H3 = {0, 1}
    W_pows3, p3, add_W3, _ = compute_safe_game_types(S3, sg3.add, C3, H3, det3)
    assert frozenset(S3) in W_pows3[0][None], "Must survive 1 round"
    assert frozenset(S3) in W_pows3[1][None], "Must survive omega rounds"
    W_om2_times = add_W3(W_pows3[1], W_pows3[1])
    assert frozenset(S3) in W_om2_times[None], "Must survive omega*2 rounds"
    assert frozenset(S3) not in W_pows3[2][None], "Must LOSE at omega^2 rounds!"
    assert frozenset(S3) not in W_pows3[p3][None], "Must LOSE at omega^omega!"

    adam_wins3, _ = build_G_safe_and_solve(det3, C3, H3)
    assert not adam_wins3, "Cristau-Horn LAR+Alg3 must detect omega^2 failure!"
    print("  Delayed omega^2 failure EXACT MATCH: W_1=True, W_omega=True, W_{omega*2}=True, W_{omega^2}=False, LAR+Alg3=False (p =", p3, ")!")


def test_theorem_a_k_composition_identity():
    print("[Test 5] Theorem A algebraic identity K(C, K(C_c, G)) == K(C + C_c, G)...")

    def check_semigroup(label, S, add_table, C_gens, Cc_gens):
        for a in S:
            for b in S:
                for c in S:
                    assert add_table[(add_table[(a, b)], c)] == add_table[(a, add_table[(b, c)])]
        all_U = [
            frozenset(comb)
            for r in range(len(S) + 1)
            for comb in itertools.combinations(S, r)
        ]
        def upward_closure(gens):
            return frozenset(U for U in all_U if any(g <= U for g in gens))
        def K_op(C2, G):
            return frozenset(
                tau for tau in S
                if frozenset(tp for tp in S if add_table[(tau, tp)] in G) in C2
            )
        def add_game_types(C1, C2):
            return frozenset(G for G in all_U if K_op(C2, G) in C1)
        C = upward_closure(C_gens)
        C_c = upward_closure(Cc_gens)
        C_sum = add_game_types(C, C_c)
        for G in all_U:
            assert K_op(C, K_op(C_c, G)) == K_op(C_sum, G), label + " mismatch on G=" + str(G)
        print(" ", label, "verified over all", len(all_U), "targets G!")

    # (a) Commutative 4-element parity-zero semigroup
    S_comm = (0, 1, 2, 3)
    add_comm = {}
    for a in S_comm:
        for b in S_comm:
            if a == 3 or b == 3:
                add_comm[(a, b)] = 3
            elif a == 2 or b == 2:
                add_comm[(a, b)] = 2
            else:
                add_comm[(a, b)] = (a + b) % 2
    check_semigroup(
        "Commutative 4-elt semigroup",
        S_comm, add_comm,
        [frozenset({0, 2}), frozenset({1, 2})],
        [frozenset({0, 1}), frozenset({2, 3})],
    )

    # (b) Non-commutative 3-element right-zero + identity semigroup: 0 is identity; a+b = b for b in {1, 2}
    S_nc = (0, 1, 2)
    add_nc = {(a, b): (a if b == 0 else b) for a in S_nc for b in S_nc}
    assert add_nc[(1, 2)] != add_nc[(2, 1)]
    check_semigroup(
        "Non-commutative 3-elt reset semigroup",
        S_nc, add_nc,
        [frozenset({0, 1}), frozenset({1, 2})],
        [frozenset({0, 2}), frozenset({1})],
    )


def main():
    assert ast_self_audit()
    print("[AST Self-Audit] Pure integer arithmetic check PASSED.")
    test_cristau_horn_benchmarks()
    test_rabinovich_omega_ub()
    test_nontrivial_two_player_safe_and_delayed_failure()
    test_theorem_a_k_composition_identity()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
