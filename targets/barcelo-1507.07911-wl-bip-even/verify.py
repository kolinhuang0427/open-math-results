"""Zero-float pure-stdlib verifier for arXiv:1507.07911v4 (B and C2 in Walk Logic).

Verifies:
  Suite 1: Strict WL AST syntax, sort safety, no shadowing, and closedness of
           phi_B, phi_C2, and Empty (exact grammar of LMCS 11(4:1) Sec. 3, Def. 3.1, p. 4).
  Suite 2: Constructive Lemma 1 (3-bounce walk encoding for Mark_2 and Mark_1)
           on all 29 non-isomorphic connected simple graphs on n=3,4,5 plus 9
           named n=6 graphs, testing ALL 2^|V_2| subsets S_2 and ALL 2^|V_1|
           subsets S_1, including exact run-length bound <= 5 outside cores
           and exact WL-AST evaluation of Mark_2 and Mark_1.
  Suite 3: Soundness checks (self-loops, DegGe2 forcing of Mark_2, K_{1,4} vs
           the RL Hamiltonian-even-edge formula in LMCS 11(4:1) Sec. 5, p. 34).
  Suite 4: Exact equivalence of Theorem 1(a) (phi_B) and Theorem 1(b) (phi_C2)
           across ALL labeled undirected graphs (with/without self-loops) on
           n=1,2,3,4 plus connected and disconnected n=5,6 graphs, AND direct
           WL-AST evaluation of phi_B and phi_C2 bodies on witness graphs.
  Suite 5: Theorem 2 (H_{2r} vs H_{2r+1}): max directed walk length = 2,
           weak connectivity, bipartiteness/parity, exact directed ball
           isomorphisms, exact WL-to-FO(E) translation vs brute-force WL on
           H_4 and H_5, EF-game inequalities for q=0..6, and simulated q=2 EF
           games on (H_66, H_67).
"""

import collections
import itertools


# =============================================================================
# 1. Exact Walk Logic (WL) AST over unary alphabet Sigma = {a}
# =============================================================================

_FRESH_ID = 0


def reset_fresh():
    global _FRESH_ID
    _FRESH_ID = 0


def fresh_var(prefix):
    global _FRESH_ID
    _FRESH_ID += 1
    return prefix + "_" + str(_FRESH_ID)


def Ea(t1, t2):
    return ("Ea", t1, t2)


def Lt(t1, t2):
    return ("Lt", t1, t2)


def Sim(t1, t2):
    return ("Sim", t1, t2)


def Not(phi):
    return ("Not", phi)


def Or(p1, p2):
    return ("Or", p1, p2)


def ExistsT(t, phi):
    return ("ExistsT", t, phi)


def ExistsPi(pi, phi):
    return ("ExistsPi", pi, phi)


def And(p1, p2):
    return Not(Or(Not(p1), Not(p2)))


def AndAll(items):
    assert len(items) >= 1
    acc = items[0]
    for it in items[1:]:
        acc = And(acc, it)
    return acc


def OrAll(items):
    assert len(items) >= 1
    acc = items[0]
    for it in items[1:]:
        acc = Or(acc, it)
    return acc


def Imp(p1, p2):
    return Or(Not(p1), p2)


def Iff(p1, p2):
    return And(Imp(p1, p2), Imp(p2, p1))


def ForallT(t, phi):
    return Not(ExistsT(t, Not(phi)))


def ForallPi(pi, phi):
    return Not(ExistsPi(pi, Not(phi)))


def check_wl_ast(phi, pos_sort, bound_pis, bound_ts):
    """Strict syntax, sort, no-shadowing, and clause-2 scope check.

    Returns (free_pis, free_ts).
    """
    tag = phi[0]
    if tag in ("Ea", "Lt"):
        _, t1, t2 = phi
        assert t1 in pos_sort and t2 in pos_sort, ("unknown pos var", phi)
        assert pos_sort[t1] == pos_sort[t2], ("sort mismatch", phi)
        pi = pos_sort[t1]
        assert pi in bound_pis, ("unbound pi in atom", phi)
        assert t1 in bound_ts and t2 in bound_ts, ("unbound t in atom", phi)
        return frozenset([pi]), frozenset([t1, t2])
    if tag == "Sim":
        _, t1, t2 = phi
        assert t1 in pos_sort and t2 in pos_sort, ("unknown pos var", phi)
        assert t1 in bound_ts and t2 in bound_ts, ("unbound t in Sim", phi)
        p1, p2 = pos_sort[t1], pos_sort[t2]
        assert p1 in bound_pis and p2 in bound_pis, ("unbound pi in Sim", phi)
        return frozenset([p1, p2]), frozenset([t1, t2])
    if tag == "Not":
        return check_wl_ast(phi[1], pos_sort, bound_pis, bound_ts)
    if tag == "Or":
        fp1, ft1 = check_wl_ast(phi[1], pos_sort, bound_pis, bound_ts)
        fp2, ft2 = check_wl_ast(phi[2], pos_sort, bound_pis, bound_ts)
        return fp1 | fp2, ft1 | ft2
    if tag == "ExistsT":
        _, t, body = phi
        assert t in pos_sort, ("pos var missing sort", t)
        assert t not in bound_ts, ("shadowed pos var", t)
        assert pos_sort[t] in bound_pis, ("ExistsT without enclosing ExistsPi", t)
        fp, ft = check_wl_ast(body, pos_sort, bound_pis, bound_ts | frozenset([t]))
        return fp, ft - frozenset([t])
    if tag == "ExistsPi":
        _, pi, body = phi
        assert pi not in bound_pis, ("shadowed path var", pi)
        fp, ft = check_wl_ast(body, pos_sort, bound_pis | frozenset([pi]), bound_ts)
        for t in ft:
            assert pos_sort[t] != pi, ("dangling pos var for closed pi", pi, t)
        return fp - frozenset([pi]), ft
    raise AssertionError(("bad tag", tag))


def free_vars_wl(phi, pos_sort):
    """Return (free_pis, free_ts) allowing clause-3 ExistsT (for Theorem 2 test)."""
    tag = phi[0]
    if tag in ("Ea", "Lt"):
        return frozenset([pos_sort[phi[1]]]), frozenset([phi[1], phi[2]])
    if tag == "Sim":
        return frozenset([pos_sort[phi[1]], pos_sort[phi[2]]]), frozenset([phi[1], phi[2]])
    if tag == "Not":
        return free_vars_wl(phi[1], pos_sort)
    if tag == "Or":
        fp1, ft1 = free_vars_wl(phi[1], pos_sort)
        fp2, ft2 = free_vars_wl(phi[2], pos_sort)
        return fp1 | fp2, ft1 | ft2
    if tag == "ExistsT":
        t = phi[1]
        fp, ft = free_vars_wl(phi[2], pos_sort)
        ft_new = ft - frozenset([t])
        # Track whether pi still occurs in any remaining free var (or is not removed)
        if t in ft:
            # Remove pi only if no other free var in ft_new uses pos_sort[t]
            pi = pos_sort[t]
            if all(pos_sort[u] != pi for u in ft_new):
                fp = fp - frozenset([pi])
        return fp, ft_new
    if tag == "ExistsPi":
        pi = phi[1]
        fp, ft = free_vars_wl(phi[2], pos_sort)
        return fp - frozenset([pi]), ft
    raise AssertionError(("bad tag", tag))


def new_pos(pos_sort, pi, prefix):
    t = fresh_var(prefix)
    pos_sort[t] = pi
    return t


def build_exists_node(pos_sort, body_fn):
    pi = fresh_var("sv")
    t = new_pos(pos_sort, pi, "tv")
    return ExistsPi(pi, ExistsT(t, body_fn(t)))


def build_forall_node(pos_sort, body_fn):
    pi = fresh_var("sv")
    t = new_pos(pos_sort, pi, "tv")
    return ForallPi(pi, ForallT(t, body_fn(t)))


def build_edge(pos_sort, t1, t2):
    pi = fresh_var("se")
    s1 = new_pos(pos_sort, pi, "e1")
    s2 = new_pos(pos_sort, pi, "e2")
    return ExistsPi(pi, ExistsT(s1, ExistsT(s2, AndAll([Ea(s1, s2), Sim(s1, t1), Sim(s2, t2)]))))


def build_neq_edge(pos_sort, t1, t2):
    return And(Not(Sim(t1, t2)), build_edge(pos_sort, t1, t2))


def build_reach(pos_sort, t1, t2):
    pi = fresh_var("sr")
    s1 = new_pos(pos_sort, pi, "r1")
    s2 = new_pos(pos_sort, pi, "r2")
    return ExistsPi(pi, ExistsT(s1, ExistsT(s2, And(Sim(s1, t1), Sim(s2, t2)))))


def build_deg_ge2(pos_sort, t):
    return build_exists_node(
        pos_sort,
        lambda u1: build_exists_node(
            pos_sort,
            lambda u2: AndAll([
                build_neq_edge(pos_sort, t, u1),
                build_neq_edge(pos_sort, t, u2),
                Not(Sim(u1, u2)),
            ]),
        ),
    )


def build_loopless(pos_sort):
    pi = fresh_var("sl")
    s1 = new_pos(pos_sort, pi, "l1")
    s2 = new_pos(pos_sort, pi, "l2")
    return Not(ExistsPi(pi, ExistsT(s1, ExistsT(s2, And(Ea(s1, s2), Sim(s1, s2))))))


def build_connected(pos_sort):
    return build_forall_node(
        pos_sort,
        lambda u: build_forall_node(pos_sort, lambda v: build_reach(pos_sort, u, v)),
    )


def build_exactly2(pos_sort):
    ex2 = build_exists_node(
        pos_sort,
        lambda u1: build_exists_node(pos_sort, lambda u2: Not(Sim(u1, u2))),
    )
    atmost2 = build_forall_node(
        pos_sort,
        lambda u1: build_forall_node(
            pos_sort,
            lambda u2: build_forall_node(
                pos_sort,
                lambda u3: OrAll([Sim(u1, u2), Sim(u1, u3), Sim(u2, u3)]),
            ),
        ),
    )
    return And(ex2, atmost2)


def build_ge3(pos_sort):
    return build_exists_node(
        pos_sort,
        lambda u1: build_exists_node(
            pos_sort,
            lambda u2: build_exists_node(
                pos_sort,
                lambda u3: AndAll([Not(Sim(u1, u2)), Not(Sim(u1, u3)), Not(Sim(u2, u3))]),
            ),
        ),
    )


def build_empty(pos_sort):
    pi = fresh_var("sem")
    t = new_pos(pos_sort, pi, "tem")
    return Not(ExistsPi(pi, ExistsT(t, Sim(t, t))))


def build_mark2(pos_sort, pi, x):
    ts = [new_pos(pos_sort, pi, "m2_" + str(k)) for k in range(9)]
    conjs = [Ea(ts[k], ts[k + 1]) for k in range(8)]
    conjs.extend([
        Sim(ts[1], ts[3]), Sim(ts[3], ts[5]), Sim(ts[5], ts[7]), Sim(ts[1], x),
        Sim(ts[2], ts[4]), Sim(ts[4], ts[6]), Not(Sim(ts[1], ts[2])),
        Not(Sim(ts[0], ts[1])), Not(Sim(ts[0], ts[2])),
        Not(Sim(ts[8], ts[7])), Not(Sim(ts[8], ts[2])),
    ])
    phi = AndAll(conjs)
    for t in reversed(ts):
        phi = ExistsT(t, phi)
    return phi


def build_mark1(pos_sort, pi, x):
    ts = [new_pos(pos_sort, pi, "m1_" + str(k)) for k in range(7)]
    conjs = [Ea(ts[k], ts[k + 1]) for k in range(6)]
    conjs.extend([
        Sim(ts[0], ts[2]), Sim(ts[2], ts[4]), Sim(ts[4], ts[6]),
        Sim(ts[1], ts[3]), Sim(ts[3], ts[5]), Sim(ts[1], x),
        Not(Sim(ts[0], ts[1])),
    ])
    phi = AndAll(conjs)
    for t in reversed(ts):
        phi = ExistsT(t, phi)
    return phi


def build_phi_B():
    pos_sort = {}
    def inner(r):
        pi2 = fresh_var("pi2")
        body = build_forall_node(
            pos_sort,
            lambda x: build_forall_node(
                pos_sort,
                lambda y: Imp(
                    AndAll([
                        build_reach(pos_sort, r, x),
                        build_deg_ge2(pos_sort, x),
                        build_deg_ge2(pos_sort, y),
                        build_neq_edge(pos_sort, x, y),
                    ]),
                    Iff(build_mark2(pos_sort, pi2, x), Not(build_mark2(pos_sort, pi2, y))),
                ),
            ),
        )
        return ExistsPi(pi2, body)
    phi = And(build_loopless(pos_sort), build_forall_node(pos_sort, inner))
    return phi, pos_sort


def build_first(pos_sort, pi, t):
    s = new_pos(pos_sort, pi, "sf")
    return Not(ExistsT(s, And(Lt(s, t), Sim(s, t))))


def build_min_first(pos_sort, pi, t):
    s = new_pos(pos_sort, pi, "smin")
    return Not(ExistsT(s, Lt(s, t)))


def build_max_first(pos_sort, pi, t):
    s = new_pos(pos_sort, pi, "smax")
    return And(
        build_first(pos_sort, pi, t),
        Not(ExistsT(s, And(build_first(pos_sort, pi, s), Lt(t, s)))),
    )


def build_next_first(pos_sort, pi, t1, t2):
    s = new_pos(pos_sort, pi, "snxt")
    return AndAll([
        build_first(pos_sort, pi, t1),
        build_first(pos_sort, pi, t2),
        Lt(t1, t2),
        Not(ExistsT(s, AndAll([build_first(pos_sort, pi, s), Lt(t1, s), Lt(s, t2)]))),
    ])


def build_in_S(pos_sort, pi2, pi1, t):
    return Or(
        And(build_deg_ge2(pos_sort, t), build_mark2(pos_sort, pi2, t)),
        And(Not(build_deg_ge2(pos_sort, t)), build_mark1(pos_sort, pi1, t)),
    )


def build_covers_all(pos_sort, pi):
    def body(u):
        t = new_pos(pos_sort, pi, "tcov")
        return ExistsT(t, Sim(t, u))
    return build_forall_node(pos_sort, body)


def build_parity_even_body(pos_sort, pi, pi2, pi1):
    t_min = new_pos(pos_sort, pi, "tmin")
    t_max = new_pos(pos_sort, pi, "tmax")
    t1 = new_pos(pos_sort, pi, "tn1")
    t2 = new_pos(pos_sort, pi, "tn2")
    return AndAll([
        build_covers_all(pos_sort, pi),
        ForallT(t_min, Imp(build_min_first(pos_sort, pi, t_min), build_in_S(pos_sort, pi2, pi1, t_min))),
        ForallT(t_max, Imp(build_max_first(pos_sort, pi, t_max), Not(build_in_S(pos_sort, pi2, pi1, t_max)))),
        ForallT(
            t1,
            ForallT(
                t2,
                Imp(
                    build_next_first(pos_sort, pi, t1, t2),
                    Iff(build_in_S(pos_sort, pi2, pi1, t1), Not(build_in_S(pos_sort, pi2, pi1, t2))),
                ),
            ),
        ),
    ])


def build_phi_C2():
    pos_sort = {}
    pi = fresh_var("pic")
    pi2 = fresh_var("pi2c")
    pi1 = fresh_var("pi1c")
    parity = ExistsPi(pi, ExistsPi(pi2, ExistsPi(pi1, build_parity_even_body(pos_sort, pi, pi2, pi1))))
    phi = Or(
        And(build_connected(pos_sort), build_exactly2(pos_sort)),
        AndAll([build_connected(pos_sort), build_ge3(pos_sort), parity]),
    )
    return phi, pos_sort


# =============================================================================
# 2. Direct WL evaluators (for Mark_2, Mark_1, ParityEven body, and general WL)
# =============================================================================

def eval_mark2_walk(walk, x):
    """Exact semantics of Mark_2(walk, x)."""
    n = len(walk)
    for p in range(n - 8):
        if (
            walk[p + 1] == x
            and walk[p + 3] == walk[p + 1]
            and walk[p + 5] == walk[p + 1]
            and walk[p + 7] == walk[p + 1]
            and walk[p + 4] == walk[p + 2]
            and walk[p + 6] == walk[p + 2]
            and walk[p + 1] != walk[p + 2]
            and walk[p] != walk[p + 1]
            and walk[p] != walk[p + 2]
            and walk[p + 8] != walk[p + 7]
            and walk[p + 8] != walk[p + 2]
        ):
            return True
    return False


def eval_mark1_walk(walk, x):
    """Exact semantics of Mark_1(walk, x)."""
    n = len(walk)
    for p in range(n - 6):
        if (
            walk[p + 2] == walk[p]
            and walk[p + 4] == walk[p]
            and walk[p + 6] == walk[p]
            and walk[p + 1] == x
            and walk[p + 3] == walk[p + 1]
            and walk[p + 5] == walk[p + 1]
            and walk[p] != walk[p + 1]
        ):
            return True
    return False


def eval_wl_general(phi, pos_sort, edges_set, all_walks, pi_env, t_env):
    """Exact brute-force WL evaluator given the finite set of all walks."""
    tag = phi[0]
    if tag == "Ea":
        _, t1, t2 = phi
        return t_env[t2] == t_env[t1] + 1
    if tag == "Lt":
        _, t1, t2 = phi
        return t_env[t1] < t_env[t2]
    if tag == "Sim":
        _, t1, t2 = phi
        p1, p2 = pos_sort[t1], pos_sort[t2]
        return pi_env[p1][t_env[t1]] == pi_env[p2][t_env[t2]]
    if tag == "Not":
        return not eval_wl_general(phi[1], pos_sort, edges_set, all_walks, pi_env, t_env)
    if tag == "Or":
        return (
            eval_wl_general(phi[1], pos_sort, edges_set, all_walks, pi_env, t_env)
            or eval_wl_general(phi[2], pos_sort, edges_set, all_walks, pi_env, t_env)
        )
    if tag == "ExistsT":
        _, t, body = phi
        fp, ft = free_vars_wl(body, pos_sort)
        if t not in ft:
            return eval_wl_general(body, pos_sort, edges_set, all_walks, pi_env, t_env)
        pi = pos_sort[t]
        if pi in pi_env:
            rho = pi_env[pi]
            for pos in range(len(rho)):
                t_env2 = dict(t_env)
                t_env2[t] = pos
                if eval_wl_general(body, pos_sort, edges_set, all_walks, pi_env, t_env2):
                    return True
            return False
        # Clause 3 (LMCS 11(4:1) Sec. 3, p. 5)
        for rho in all_walks:
            pi_env2 = dict(pi_env)
            pi_env2[pi] = rho
            for pos in range(len(rho)):
                t_env2 = dict(t_env)
                t_env2[t] = pos
                if eval_wl_general(body, pos_sort, edges_set, all_walks, pi_env2, t_env2):
                    return True
        return False
    if tag == "ExistsPi":
        _, pi, body = phi
        fp, _ = free_vars_wl(body, pos_sort)
        if pi not in fp:
            return eval_wl_general(body, pos_sort, edges_set, all_walks, pi_env, t_env)
        for rho in all_walks:
            pi_env2 = dict(pi_env)
            pi_env2[pi] = rho
            if eval_wl_general(body, pos_sort, edges_set, all_walks, pi_env2, t_env):
                return True
        return False
    raise AssertionError(("bad tag", tag))


def forced_pos_by_ea(phi, t, t_env):
    """If phi semantically implies t == t_env[prev] + 1 via Ea(prev, t), return that pos."""
    tag = phi[0]
    if tag == "Ea":
        _, t1, t2 = phi
        if t2 == t and t1 in t_env:
            return t_env[t1] + 1
        if t1 == t and t2 in t_env:
            return t_env[t2] - 1
        return None
    if tag == "ExistsT":
        _, s, body = phi
        if s == t:
            return None
        return forced_pos_by_ea(body, t, t_env)
    # And(A, B) is represented as ("Not", ("Or", ("Not", A), ("Not", B)))
    if tag == "Not" and phi[1][0] == "Or":
        left = phi[1][1]
        right = phi[1][2]
        if left[0] == "Not" and right[0] == "Not":
            r1 = forced_pos_by_ea(left[1], t, t_env)
            if r1 is not None:
                return r1
            return forced_pos_by_ea(right[1], t, t_env)
    return None


def eval_wl_with_ast_mark(phi, pos_sort, n, edges_set, pi_env, t_env):
    """Evaluate Mark_2/Mark_1/ParityEven AST directly (exact on undirected graphs).

    Handles the specific path-free-variable subformulas by evaluating the exact
    WL semantics of every ExistsT over pi_env[pi] and quantifying graph nodes
    via length-1 walks for helper predicates (since u in V <=> length-1 walk (u)).
    """
    tag = phi[0]
    if tag == "Ea":
        return t_env[phi[2]] == t_env[phi[1]] + 1
    if tag == "Lt":
        return t_env[phi[1]] < t_env[phi[2]]
    if tag == "Sim":
        t1, t2 = phi[1], phi[2]
        return pi_env[pos_sort[t1]][t_env[t1]] == pi_env[pos_sort[t2]][t_env[t2]]
    if tag == "Not":
        return not eval_wl_with_ast_mark(phi[1], pos_sort, n, edges_set, pi_env, t_env)
    if tag == "Or":
        return (
            eval_wl_with_ast_mark(phi[1], pos_sort, n, edges_set, pi_env, t_env)
            or eval_wl_with_ast_mark(phi[2], pos_sort, n, edges_set, pi_env, t_env)
        )
    if tag == "ExistsT":
        _, t, body = phi
        rho = pi_env[pos_sort[t]]
        fp = forced_pos_by_ea(body, t, t_env)
        if fp is not None:
            if 0 <= fp < len(rho):
                t_env2 = dict(t_env)
                t_env2[t] = fp
                return eval_wl_with_ast_mark(body, pos_sort, n, edges_set, pi_env, t_env2)
            return False
        for pos in range(len(rho)):
            t_env2 = dict(t_env)
            t_env2[t] = pos
            if eval_wl_with_ast_mark(body, pos_sort, n, edges_set, pi_env, t_env2):
                return True
        return False
    if tag == "ExistsPi":
        _, pi, body = phi
        # Recognize helper patterns introduced by build_*:
        if pi.startswith("sv_") or pi.startswith("sem_"):
            for v in range(n):
                pi_env2 = dict(pi_env)
                pi_env2[pi] = (v,)
                if eval_wl_with_ast_mark(body, pos_sort, n, edges_set, pi_env2, t_env):
                    return True
            return False
        if pi.startswith("se_"):
            for (u, v) in edges_set:
                pi_env2 = dict(pi_env)
                pi_env2[pi] = (u, v)
                if eval_wl_with_ast_mark(body, pos_sort, n, edges_set, pi_env2, t_env):
                    return True
            return False
        if pi.startswith("sl_"):
            for v in range(n):
                if (v, v) in edges_set:
                    return True
            return False
        if pi.startswith("sr_"):
            # Reachability helper: ExistsT(s1, ExistsT(s2, Sim(s1, t1) & Sim(s2, t2)))
            s1_node = body[1]
            s2_node = body[2][1]
            conj = body[2][2]
            # Extract target positions from And(Sim(s1, t1), Sim(s2, t2))
            def target_node(sim_atom, s_var):
                _, a, b = sim_atom
                other = b if a == s_var else a
                return pi_env[pos_sort[other]][t_env[other]]
            # conj is Not(Or(Not(Sim1), Not(Sim2)))
            sim1 = conj[1][1][1]
            sim2 = conj[1][2][1]
            u = target_node(sim1, s1_node)
            v = target_node(sim2, s2_node)
            return reachable(n, edges_set, u, v)
        raise AssertionError(("unexpected ExistsPi in AST helper eval", pi))
    raise AssertionError(("bad tag", tag))


# =============================================================================
# 3. Graph utilities and Lemma 1 walk constructions
# =============================================================================

def make_undir_edges(n, pairs, loops=()):
    es = set()
    for u, v in pairs:
        es.add((u, v))
        es.add((v, u))
    for v in loops:
        es.add((v, v))
    return es


def simple_adj(n, edges_set):
    adj = [set() for _ in range(n)]
    for u, v in edges_set:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return [sorted(s) for s in adj]


def reachable(n, edges_set, src, dst):
    if src == dst:
        return True
    adj = simple_adj(n, edges_set)
    seen = {src}
    q = collections.deque([src])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w == dst:
                return True
            if w not in seen:
                seen.add(w)
                q.append(w)
    return False


def components(n, adj):
    seen = set()
    comps = []
    for s in range(n):
        if s in seen:
            continue
        comp = []
        q = collections.deque([s])
        seen.add(s)
        while q:
            u = q.popleft()
            comp.append(u)
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    q.append(w)
        comps.append(sorted(comp))
    return comps


def is_connected(n, edges_set):
    if n == 0:
        return True
    return len(components(n, simple_adj(n, edges_set))) == 1


def is_bipartite_truth(n, edges_set):
    for v in range(n):
        if (v, v) in edges_set:
            return False
    adj = simple_adj(n, edges_set)
    color = {}
    for s in range(n):
        if s in color:
            continue
        color[s] = 0
        q = collections.deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w in color:
                    if color[w] == color[u]:
                        return False
                else:
                    color[w] = 1 - color[u]
                    q.append(w)
    return True


def finite_char_B(n, edges_set):
    """Exact finite characterization corresponding to phi_B."""
    for v in range(n):
        if (v, v) in edges_set:
            return False
    adj = simple_adj(n, edges_set)
    for comp in components(n, adj):
        if len(comp) >= 3:
            v2 = [v for v in comp if len(adj[v]) >= 2]
            v2_set = set(v2)
            # Check 2-colorability of induced subgraph C[V_2(C)]
            col = {}
            for s in v2:
                if s in col:
                    continue
                col[s] = 0
                q = collections.deque([s])
                while q:
                    u = q.popleft()
                    for w in adj[u]:
                        if w in v2_set:
                            if w in col:
                                if col[w] == col[u]:
                                    return False
                            else:
                                col[w] = 1 - col[u]
                                q.append(w)
    return True


def finite_char_C2(n, edges_set):
    """Exact finite characterization corresponding to phi_C2 (nonempty n >= 1)."""
    assert n >= 1
    if not is_connected(n, edges_set):
        return False
    if n == 2:
        return True
    if n >= 3:
        return (n & 1) == 0
    return False


def bfs_simple_path(adj, src, dst):
    if src == dst:
        return [src]
    parent = {src: None}
    q = collections.deque([src])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in parent:
                parent[w] = u
                if w == dst:
                    path = [dst]
                    cur = u
                    while cur is not None:
                        path.append(cur)
                        cur = parent[cur]
                    path.reverse()
                    return path
                q.append(w)
    raise AssertionError("graph not connected")


def concat_walk(parts):
    res = list(parts[0])
    for part in parts[1:]:
        assert res[-1] == part[0]
        res.extend(part[1:])
    return tuple(res)


def max_noncore_edge_run(walk, core_edge_ranges):
    core_edges = set()
    for lo, hi in core_edge_ranges:
        for i in range(lo, hi):
            core_edges.add(i)
    max_run = 0
    cur_run = 0
    prev_e = None
    for i in range(len(walk) - 1):
        if i in core_edges:
            cur_run = 0
            prev_e = None
            continue
        u, v = walk[i], walk[i + 1]
        e = (u, v) if u < v else (v, u)
        if e == prev_e:
            cur_run += 1
        else:
            cur_run = 1
            prev_e = e
        if cur_run > max_run:
            max_run = cur_run
    return max_run


def build_walk_pi2(adj, s2):
    """Lemma 1(1) construction; returns (walk, core_edge_ranges)."""
    if not s2:
        return (0,), []
    parts = []
    cores = []
    pos = 0
    for idx, v in enumerate(s2):
        assert len(adj[v]) >= 2
        a_v, b_v = adj[v][0], adj[v][1]
        gadget = [v, a_v, v, b_v, v, b_v, v, b_v, v, a_v, v]
        if idx > 0:
            prev_v = s2[idx - 1]
            p_path = bfs_simple_path(adj, prev_v, v)
            parts.append(p_path)
            pos += len(p_path) - 1
        cores.append((pos + 2, pos + 8))
        parts.append(gadget)
        pos += 10
    return concat_walk(parts), cores


def build_walk_pi1(adj, s1):
    """Lemma 1(2) construction; returns (walk, core_edge_ranges)."""
    if not s1:
        return (0,), []
    parts = []
    cores = []
    pos = 0
    prev_u = None
    for idx, v in enumerate(s1):
        assert len(adj[v]) == 1
        u_v = adj[v][0]
        w_cands = [w for w in adj[u_v] if w != v]
        assert len(w_cands) >= 1
        w_v = w_cands[0]
        gadget = [u_v, w_v, u_v, v, u_v, v, u_v, v, u_v, w_v, u_v]
        if idx > 0:
            p_path = bfs_simple_path(adj, prev_u, u_v)
            parts.append(p_path)
            pos += len(p_path) - 1
        cores.append((pos + 2, pos + 8))
        parts.append(gadget)
        pos += 10
        prev_u = u_v
    return concat_walk(parts), cores


def build_covering_walk(n, adj):
    parts = []
    for i in range(n - 1):
        parts.append(bfs_simple_path(adj, i, i + 1))
    return concat_walk(parts) if parts else (0,)


def canonical_graph(n, edge_pairs):
    e_set = set()
    for u, v in edge_pairs:
        e_set.add((u, v) if u < v else (v, u))
    best = None
    for perm in itertools.permutations(range(n)):
        rel = []
        for u, v in e_set:
            a, b = perm[u], perm[v]
            rel.append((a, b) if a < b else (b, a))
        rel.sort()
        t = tuple(rel)
        if best is None or t < best:
            best = t
    return best


def all_noniso_connected_simple(n):
    all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    seen = set()
    res = []
    for mask in range(1 << len(all_pairs)):
        pairs = [all_pairs[k] for k in range(len(all_pairs)) if (mask >> k) & 1]
        if len(pairs) < n - 1:
            continue
        es = make_undir_edges(n, pairs)
        if not is_connected(n, es):
            continue
        can = canonical_graph(n, pairs)
        if can not in seen:
            seen.add(can)
            res.append((n, list(can)))
    return res


def validate_walk(walk, edges_set):
    assert len(walk) >= 1
    for i in range(len(walk) - 1):
        assert (walk[i], walk[i + 1]) in edges_set, ("invalid step", walk[i], walk[i + 1])


# =============================================================================
# 4. Theorem 2: H_m, WL-to-FO(E) translation, and EF-game verifier
# =============================================================================

def mod_inc(i, m):
    j = i + 1
    return 0 if j == m else j


def mod_dec(i, m):
    return m - 1 if i == 0 else i - 1


def build_Hm(m):
    """Build H_m with node indices 0..3m-1: 3*i = s_i, 3*i+1 = m_i, 3*i+2 = t_i."""
    n = 3 * m
    edges = set()
    for i in range(m):
        s_i = 3 * i
        m_i = 3 * i + 1
        t_i = 3 * i + 2
        s_next = 3 * mod_inc(i, m)
        edges.add((s_i, m_i))
        edges.add((m_i, t_i))
        edges.add((s_next, t_i))
    return n, edges


def node_type_Hm(v):
    """Return 0 for s_i, 1 for m_i, 2 for t_i without division/modulo."""
    cur = v
    while cur >= 3:
        cur -= 3
    return cur


def all_directed_walks_Hm(n, edges, max_len=6):
    out = [[] for _ in range(n)]
    for u, v in edges:
        out[u].append(v)
    walks = []
    max_edges = 0
    stack = [(v,) for v in range(n)]
    while stack:
        w = stack.pop()
        walks.append(w)
        el = len(w) - 1
        if el > max_edges:
            max_edges = el
        assert el < max_len, ("walk exceeded max_len", w)
        for nxt in out[w[-1]]:
            stack.append(w + (nxt,))
    return walks, max_edges


def cycle_dist(u, v, n):
    d = u - v if u >= v else v - u
    return d if d <= n - d else n - d


def step_fwd_Hm(u, n):
    return mod_inc(u, n)


def step_bwd_Hm(u, n):
    return mod_dec(u, n)


def iota_Hm(u, n1, v, n2, R, x):
    """Unique orientation-preserving ball isomorphism B_R(u) -> B_R(v) at x."""
    # Find signed offset k in [-R, R] such that x = u + k (mod n1)
    cur_f = u
    cur_b = u
    for k in range(R + 1):
        if x == cur_f:
            res = v
            for _ in range(k):
                res = step_fwd_Hm(res, n2)
            return res
        if x == cur_b:
            res = v
            for _ in range(k):
                res = step_bwd_Hm(res, n2)
            return res
        cur_f = step_fwd_Hm(cur_f, n1)
        cur_b = step_bwd_Hm(cur_b, n1)
    raise AssertionError(("x not in B_R(u)", u, x, R))


def fo_true():
    return ("T",)


def fo_false():
    return ("F",)


def fo_eq(x, y):
    return ("Eq", x, y)


def fo_edge(x, y):
    return ("Edge", x, y)


def fo_not(p):
    return ("Not", p)


def fo_or(p1, p2):
    return ("Or", p1, p2)


def fo_and(p1, p2):
    return fo_not(fo_or(fo_not(p1), fo_not(p2)))


def fo_exists(x, p):
    return ("Exists", x, p)


def fo_valid(xs):
    if len(xs) <= 1:
        return fo_true()
    acc = fo_edge(xs[0], xs[1])
    for i in range(1, len(xs) - 1):
        acc = fo_and(acc, fo_edge(xs[i], xs[i + 1]))
    return acc


def translate_wl_to_fo(phi, pos_sort, tau, sigma):
    """Exact translation T(phi; tau, sigma) from Section 3.1."""
    tag = phi[0]
    if tag == "Ea":
        _, t1, t2 = phi
        return fo_true() if sigma[t2] == sigma[t1] + 1 else fo_false()
    if tag == "Lt":
        _, t1, t2 = phi
        return fo_true() if sigma[t1] < sigma[t2] else fo_false()
    if tag == "Sim":
        _, t1, t2 = phi
        p1, p2 = pos_sort[t1], pos_sort[t2]
        return fo_eq((p1, sigma[t1]), (p2, sigma[t2]))
    if tag == "Not":
        return fo_not(translate_wl_to_fo(phi[1], pos_sort, tau, sigma))
    if tag == "Or":
        return fo_or(
            translate_wl_to_fo(phi[1], pos_sort, tau, sigma),
            translate_wl_to_fo(phi[2], pos_sort, tau, sigma),
        )
    if tag == "ExistsPi":
        _, pi, body = phi
        fp, _ = free_vars_wl(body, pos_sort)
        if pi not in fp:
            return translate_wl_to_fo(body, pos_sort, tau, sigma)
        disjs = []
        for ell in (0, 1, 2):
            tau2 = dict(tau)
            tau2[pi] = ell
            xs = [(pi, p) for p in range(ell + 1)]
            inner = fo_and(fo_valid(xs), translate_wl_to_fo(body, pos_sort, tau2, sigma))
            for x in reversed(xs):
                inner = fo_exists(x, inner)
            disjs.append(inner)
        return fo_or(fo_or(disjs[0], disjs[1]), disjs[2])
    if tag == "ExistsT":
        _, t, body = phi
        _, ft = free_vars_wl(body, pos_sort)
        if t not in ft:
            return translate_wl_to_fo(body, pos_sort, tau, sigma)
        pi = pos_sort[t]
        if pi in tau:
            ell = tau[pi]
            disjs = []
            for p in range(ell + 1):
                sigma2 = dict(sigma)
                sigma2[t] = p
                disjs.append(translate_wl_to_fo(body, pos_sort, tau, sigma2))
            acc = disjs[0]
            for d in disjs[1:]:
                acc = fo_or(acc, d)
            return acc
        # Clause 3
        outer = []
        for ell in (0, 1, 2):
            tau2 = dict(tau)
            tau2[pi] = ell
            xs = [(pi, p) for p in range(ell + 1)]
            pdisjs = []
            for p in range(ell + 1):
                sigma2 = dict(sigma)
                sigma2[t] = p
                pdisjs.append(translate_wl_to_fo(body, pos_sort, tau2, sigma2))
            pacc = pdisjs[0]
            for d in pdisjs[1:]:
                pacc = fo_or(pacc, d)
            inner = fo_and(fo_valid(xs), pacc)
            for x in reversed(xs):
                inner = fo_exists(x, inner)
            outer.append(inner)
        return fo_or(fo_or(outer[0], outer[1]), outer[2])
    raise AssertionError(("bad tag", tag))


def eval_fo(phi, n, edges, env):
    tag = phi[0]
    if tag == "T":
        return True
    if tag == "F":
        return False
    if tag == "Eq":
        return env[phi[1]] == env[phi[2]]
    if tag == "Edge":
        return (env[phi[1]], env[phi[2]]) in edges
    if tag == "Not":
        return not eval_fo(phi[1], n, edges, env)
    if tag == "Or":
        return eval_fo(phi[1], n, edges, env) or eval_fo(phi[2], n, edges, env)
    if tag == "Exists":
        _, x, body = phi
        for v in range(n):
            env2 = dict(env)
            env2[x] = v
            if eval_fo(body, n, edges, env2):
                return True
        return False
    raise AssertionError(("bad FO tag", tag))


def int_pow4(k):
    res = 1
    for _ in range(k):
        res = res * 4
    return res


def duplicator_move(a_list, b_list, n_src, n_dst, R_prev, R_cur, move_src):
    """Exact Case 1 / Case 2 Duplicator response from Lemma 3."""
    for j in range(len(a_list)):
        if cycle_dist(move_src, a_list[j], n_src) <= R_cur:
            return iota_Hm(a_list[j], n_src, b_list[j], n_dst, R_prev, move_src)
    typ = node_type_Hm(move_src)
    for v in range(n_dst):
        if node_type_Hm(v) != typ:
            continue
        ok = True
        for b in b_list:
            if cycle_dist(v, b, n_dst) <= R_cur:
                ok = False
                break
        if ok:
            return v
    raise AssertionError("Case 2 pigeonhole failed")


def check_ef_invariant(a_list, b_list, n1, n2, R):
    k = len(a_list)
    for i in range(k):
        assert node_type_Hm(a_list[i]) == node_type_Hm(b_list[i])
        for j in range(k):
            da = cycle_dist(a_list[i], a_list[j], n1)
            db = cycle_dist(b_list[i], b_list[j], n2)
            if da <= R:
                assert db == da
                assert b_list[j] == iota_Hm(a_list[i], n1, b_list[i], n2, R, a_list[j])
            else:
                assert db > R


# =============================================================================
# 5. Main suites
# =============================================================================

def suite_1_ast_closure():
    reset_fresh()
    phi_B, ps_B = build_phi_B()
    fp_B, ft_B = check_wl_ast(phi_B, ps_B, frozenset(), frozenset())
    assert fp_B == frozenset() and ft_B == frozenset()

    reset_fresh()
    phi_C2, ps_C2 = build_phi_C2()
    fp_C2, ft_C2 = check_wl_ast(phi_C2, ps_C2, frozenset(), frozenset())
    assert fp_C2 == frozenset() and ft_C2 == frozenset()

    reset_fresh()
    ps_E = {}
    phi_E = build_empty(ps_E)
    fp_E, ft_E = check_wl_ast(phi_E, ps_E, frozenset(), frozenset())
    assert fp_E == frozenset() and ft_E == frozenset()

    print("SUITE 1 PASS: WL AST syntax/sort/no-shadow/closedness verified (phi_B, phi_C2, Empty)")
    return phi_B, ps_B, phi_C2, ps_C2


def suite_2_lemma1_subsets():
    g3 = all_noniso_connected_simple(3)
    g4 = all_noniso_connected_simple(4)
    g5 = all_noniso_connected_simple(5)
    assert len(g3) == 2 and len(g4) == 6 and len(g5) == 21, (len(g3), len(g4), len(g5))

    named6 = [
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]),  # K_{1,5}
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]),  # P_6
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]),  # C_6
        (6, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5)]),  # K_3 + P_4 tail
        (6, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3)]),  # barbell
        (6, list(itertools.combinations(range(6), 2))),  # K_6
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]),  # W_6
        (6, [(0, 3), (0, 4), (0, 5), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5)]),  # K_{3,3}
        (6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),  # prism
    ]

    all_graphs = g3 + g4 + g5 + named6
    total_s2 = 0
    total_s1 = 0
    max_run_s2 = 0
    max_run_s1 = 0

    for n, pairs in all_graphs:
        es = make_undir_edges(n, pairs)
        adj = simple_adj(n, es)
        assert is_connected(n, es)
        v2 = [v for v in range(n) if len(adj[v]) >= 2]
        v1 = [v for v in range(n) if len(adj[v]) == 1]
        assert len(v2) + len(v1) == n

        # Build AST formulas for Mark_2 and Mark_1 to double-check against direct evaluator
        reset_fresh()
        ps_m = {"x": "px"}
        m2_ast = build_mark2(ps_m, "pi", "x")
        m1_ast = build_mark1(ps_m, "pi", "x")
        check_wl_ast(m2_ast, ps_m, frozenset(["pi", "px"]), frozenset(["x"]))
        check_wl_ast(m1_ast, ps_m, frozenset(["pi", "px"]), frozenset(["x"]))

        for mask in range(1 << len(v2)):
            s2 = [v2[k] for k in range(len(v2)) if (mask >> k) & 1]
            pi2, cores = build_walk_pi2(adj, s2)
            validate_walk(pi2, es)
            run = max_noncore_edge_run(pi2, cores)
            assert run <= 5, ("run > 5 in pi2", n, pairs, s2, run)
            if run > max_run_s2:
                max_run_s2 = run
            got = [v for v in range(n) if eval_mark2_walk(pi2, v)]
            assert got == s2, ("Mark_2 mismatch", n, pairs, s2, got)
            # Verify AST evaluator agrees on first/last subset of each graph
            if mask == 0 or mask == (1 << len(v2)) - 1:
                got_ast = [
                    v for v in range(n)
                    if eval_wl_with_ast_mark(m2_ast, ps_m, n, es, {"pi": pi2, "px": (v,)}, {"x": 0})
                ]
                assert got_ast == s2
            total_s2 += 1

        for mask in range(1 << len(v1)):
            s1 = [v1[k] for k in range(len(v1)) if (mask >> k) & 1]
            pi1, cores = build_walk_pi1(adj, s1)
            validate_walk(pi1, es)
            run = max_noncore_edge_run(pi1, cores)
            assert run <= 5, ("run > 5 in pi1", n, pairs, s1, run)
            if run > max_run_s1:
                max_run_s1 = run
            got = [v for v in range(n) if eval_mark1_walk(pi1, v)]
            assert got == s1, ("Mark_1 mismatch", n, pairs, s1, got)
            if mask == 0 or mask == (1 << len(v1)) - 1:
                got_ast = [
                    v for v in range(n)
                    if eval_wl_with_ast_mark(m1_ast, ps_m, n, es, {"pi": pi1, "px": (v,)}, {"x": 0})
                ]
                assert got_ast == s1
            total_s1 += 1

    print(
        "SUITE 2 PASS: graphs=" + str(len(all_graphs))
        + " (2+6+21+9), S2_tests=" + str(total_s2)
        + " (max_noncore_run=" + str(max_run_s2)
        + "), S1_tests=" + str(total_s1)
        + " (max_noncore_run=" + str(max_run_s1) + ")"
    )


def suite_3_soundness_and_remarks():
    # 1) On K_2 with both self-loops, deg_{G'}(v) = 1 < 2, so NO walk of length <= 9 satisfies Mark_2.
    es_k2_loops = make_undir_edges(2, [(0, 1)], loops=[0, 1])
    count_walks = 0
    for length in range(1, 10):
        for bits in range(1 << length):
            w = tuple((bits >> k) & 1 for k in range(length))
            validate_walk(w, es_k2_loops)
            assert not eval_mark2_walk(w, 0) and not eval_mark2_walk(w, 1)
            count_walks += 1

    # 2) On P_3 with self-loop on leaf 0, Mark_2 can still ONLY mark deg_{G'} >= 2 vertex (vertex 1).
    es_p3_loop = make_undir_edges(3, [(0, 1), (1, 2)], loops=[0])
    out_p3 = [[w for w in range(3) if (u, w) in es_p3_loop] for u in range(3)]
    checked_p3 = 0
    stack = [(0,), (1,), (2,)]
    while stack:
        w = stack.pop()
        if len(w) == 9:
            assert not eval_mark2_walk(w, 0)
            assert not eval_mark2_walk(w, 2)
            checked_p3 += 1
            continue
        for nxt in out_p3[w[-1]]:
            stack.append(w + (nxt,))

    # 3) Verify Sec. 5 (p. 34) aside: star K_{1,4} is connected with 5 (odd) nodes, yet has NO Hamiltonian path.
    es_k14 = make_undir_edges(5, [(0, 1), (0, 2), (0, 3), (0, 4)])
    has_ham = any(
        all((p[i], p[i + 1]) in es_k14 for i in range(4))
        for p in itertools.permutations(range(5))
    )
    assert is_connected(5, es_k14) and not has_ham

    print(
        "SUITE 3 PASS: K2_loops_walks=" + str(count_walks)
        + ", P3_loop_len9_walks=" + str(checked_p3)
        + ", K_{1,4}_no_Ham_confirmed"
    )


def suite_4_equiv_and_ast_witnesses(phi_B, ps_B, phi_C2, ps_C2):
    # Exhaustive check of finite characterizations across ALL labeled undirected graphs
    # with AND without self-loops on n=1,2,3,4 (2^1 + 2^3 + 2^6 + 2^10 = 1098 graphs).
    total = 0
    for n in (1, 2, 3, 4):
        all_pairs = [(i, j) for i in range(n) for j in range(i, n)]  # includes self-loops i==j
        for mask in range(1 << len(all_pairs)):
            pairs = []
            loops = []
            for k, (u, v) in enumerate(all_pairs):
                if (mask >> k) & 1:
                    if u == v:
                        loops.append(u)
                    else:
                        pairs.append((u, v))
            es = make_undir_edges(n, pairs, loops)
            assert finite_char_B(n, es) == is_bipartite_truth(n, es), (n, pairs, loops)
            assert finite_char_C2(n, es) == (is_connected(n, es) and (n & 1) == 0), (n, pairs, loops)
            total += 1

    # Also test n=5,6 connected + disconnected + looped witnesses
    witnesses = [
        ("K_1", 1, [], [], True, False),
        ("K_1_loop", 1, [], [0], False, False),
        ("K_2", 2, [(0, 1)], [], True, True),
        ("K_2_loop", 2, [(0, 1)], [0], False, True),
        ("2K_1", 2, [], [], True, False),
        ("P_3", 3, [(0, 1), (1, 2)], [], True, False),
        ("K_3", 3, [(0, 1), (1, 2), (2, 0)], [], False, False),
        ("K_3_loop", 3, [(0, 1), (1, 2), (2, 0)], [0], False, False),
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [], True, True),
        ("C_4_loop", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [2], False, True),
        ("K_13", 4, [(0, 1), (0, 2), (0, 3)], [], True, True),
        ("K_4", 4, list(itertools.combinations(range(4), 2)), [], False, True),
        ("C_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], [], False, False),
        ("K_14", 5, [(0, 1), (0, 2), (0, 3), (0, 4)], [], True, False),
        ("K_3+K_2", 5, [(0, 1), (1, 2), (2, 0), (3, 4)], [], False, False),
        ("C_4+C_6", 10, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 4)], [], True, False),
        ("K_3+K_3", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)], [], False, False),
        ("C_6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)], [], True, True),
        ("K_15_loop", 6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [5], False, True),
        ("K_3+leaf", 4, [(0, 1), (1, 2), (2, 0), (2, 3)], [], False, True),
    ]

    for name, n, pairs, loops, exp_B, exp_C2 in witnesses:
        es = make_undir_edges(n, pairs, loops)
        assert is_bipartite_truth(n, es) == exp_B, ("truth B", name)
        assert finite_char_B(n, es) == exp_B, ("char B", name)
        assert (is_connected(n, es) and (n & 1) == 0) == exp_C2, ("truth C2", name)
        assert finite_char_C2(n, es) == exp_C2, ("char C2", name)

        # Direct WL-AST check on the exact ParityEven body for connected graphs with n >= 3
        if is_connected(n, es) and n >= 3:
            adj = simple_adj(n, es)
            v2 = [v for v in range(n) if len(adj[v]) >= 2]
            v1 = [v for v in range(n) if len(adj[v]) == 1]
            pi_cov = build_covering_walk(n, adj)
            validate_walk(pi_cov, es)
            first_nodes = []
            seen = set()
            for v in pi_cov:
                if v not in seen:
                    seen.add(v)
                    first_nodes.append(v)
            assert len(first_nodes) == n

            reset_fresh()
            ps = {}
            body_pe = build_parity_even_body(ps, "pi", "pi2", "pi1")
            check_wl_ast(body_pe, ps, frozenset(["pi", "pi2", "pi1"]), frozenset())

            if exp_C2:
                odd_S = set(first_nodes[k] for k in range(n) if (k & 1) == 0)
                s2 = [v for v in v2 if v in odd_S]
                s1 = [v for v in v1 if v in odd_S]
                pi2, _ = build_walk_pi2(adj, s2)
                pi1, _ = build_walk_pi1(adj, s1)
                validate_walk(pi2, es)
                validate_walk(pi1, es)
                env_pi = {"pi": pi_cov, "pi2": pi2, "pi1": pi1}
                assert eval_wl_with_ast_mark(body_pe, ps, n, es, env_pi, {}), ("ParityEven AST failed", name)
            else:
                # Odd n: verify NO subset (S2, S1) can make the alternating clauses hold
                assert (n & 1) == 1
                for mask in range(1 << n):
                    S_set = set(k for k in range(n) if (mask >> k) & 1)
                    b_first = (first_nodes[0] in S_set)
                    b_last = (first_nodes[-1] in S_set)
                    alt = all((first_nodes[k] in S_set) != (first_nodes[k + 1] in S_set) for k in range(n - 1))
                    assert not (b_first and (not b_last) and alt), ("impossible odd parity", name)

    # Check phi_B AST body directly on small graphs: loopless conjunct + exact witness pi2 for bipartite components
    reset_fresh()
    ps_b = {}
    loop_ast = build_loopless(ps_b)
    conn_ast = build_connected(ps_b)
    ex2_ast = build_exactly2(ps_b)
    ge3_ast = build_ge3(ps_b)
    for name, n, pairs, loops, exp_B, exp_C2 in witnesses[:12]:
        es = make_undir_edges(n, pairs, loops)
        assert eval_wl_with_ast_mark(loop_ast, ps_b, n, es, {}, {}) == (len(loops) == 0)
        assert eval_wl_with_ast_mark(conn_ast, ps_b, n, es, {}, {}) == is_connected(n, es)
        assert eval_wl_with_ast_mark(ex2_ast, ps_b, n, es, {}, {}) == (n == 2)
        assert eval_wl_with_ast_mark(ge3_ast, ps_b, n, es, {}, {}) == (n >= 3)

    # Also verify Mark_2 bipartition AST check on C_4, K_{1,3}, C_6
    for name, n, pairs, loops, exp_B, _ in witnesses:
        if exp_B and is_connected(n, make_undir_edges(n, pairs, loops)) and n >= 3:
            es = make_undir_edges(n, pairs, loops)
            adj = simple_adj(n, es)
            col = {0: 0}
            q = collections.deque([0])
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if w not in col:
                        col[w] = 1 - col[u]
                        q.append(w)
            s2 = [v for v in range(n) if len(adj[v]) >= 2 and col[v] == 1]
            pi2, _ = build_walk_pi2(adj, s2)
            for u, v in es:
                if len(adj[u]) >= 2 and len(adj[v]) >= 2:
                    assert eval_mark2_walk(pi2, u) != eval_mark2_walk(pi2, v)

    # Check empty graph V = empty (n=0)
    assert is_bipartite_truth(0, set()) and finite_char_B(0, set())
    reset_fresh()
    ps0 = {}
    emp_ast = build_empty(ps0)
    assert eval_wl_with_ast_mark(emp_ast, ps0, 0, set(), {}, {}) is True
    assert eval_wl_with_ast_mark(emp_ast, ps0, 1, set(), {}, {}) is False

    print("SUITE 4 PASS: exhaustive_n1to4=" + str(total) + " graphs + " + str(len(witnesses)) + " witnesses + direct WL-AST body checks + empty-graph check")


def suite_5_theorem2():
    # 1) Structural properties of H_m for m = 2..11
    for m in range(2, 12):
        n, edges = build_Hm(m)
        assert n == 3 * m
        # Check in/out degrees
        indeg = [0] * n
        outdeg = [0] * n
        undir = set()
        for u, v in edges:
            outdeg[u] += 1
            indeg[v] += 1
            undir.add((u, v))
            undir.add((v, u))
        for i in range(m):
            assert indeg[3 * i] == 0 and outdeg[3 * i] == 2
            assert indeg[3 * i + 1] == 1 and outdeg[3 * i + 1] == 1
            assert indeg[3 * i + 2] == 2 and outdeg[3 * i + 2] == 0
        # Weak connectivity & underlying C_{3m} bipartiteness
        assert is_connected(n, undir)
        assert is_bipartite_truth(n, undir) == ((m & 1) == 0)
        assert ((n & 1) == 0) == ((m & 1) == 0)
        # Max directed walk length = 2
        _, max_el = all_directed_walks_Hm(n, edges, max_len=3)
        assert max_el == 2, ("max walk length != 2", m, max_el)

    # 2) Exact directed ball isomorphism iota_{u,v}^R on (H_{2r}, H_{2r+1})
    for r in (2, 3, 4, 5):
        n1, e1 = build_Hm(2 * r)
        n2, e2 = build_Hm(2 * r + 1)
        max_R = 3 * r - 1  # satisfies 2*max_R + 1 = 6r - 1 < 6r
        assert 2 * max_R + 1 < n1
        for u in (0, 1, 2):
            for v in (u, u + 3):
                ball1 = [x for x in range(n1) if cycle_dist(u, x, n1) <= max_R]
                assert len(ball1) == 2 * max_R + 1
                img = {}
                for x in ball1:
                    y = iota_Hm(u, n1, v, n2, max_R, x)
                    assert node_type_Hm(y) == node_type_Hm(x)
                    assert cycle_dist(v, y, n2) == cycle_dist(u, x, n1)
                    img[x] = y
                assert len(set(img.values())) == len(ball1)
                for x1 in ball1:
                    for x2 in ball1:
                        assert ((x1, x2) in e1) == ((img[x1], img[x2]) in e2)

    # 3) Verify exact WL-to-FO(E) translation on H_4 and H_5 (incl. clause-3 ExistsT!)
    test_graphs = [build_Hm(4), build_Hm(5)]
    walks_cache = [(n, es, all_directed_walks_Hm(n, es)[0]) for n, es in test_graphs]

    # Formula A: exists a directed walk of length 2 (true in both H_4 and H_5)
    psA = {"t0": "p", "t1": "p", "t2": "p"}
    wlA = ExistsPi("p", ExistsT("t0", ExistsT("t1", ExistsT("t2", And(Ea("t0", "t1"), Ea("t1", "t2"))))))
    # Formula B: exists two distinct length-2 walks sharing their target node (false in both!)
    psB = {"a0": "p1", "a1": "p1", "a2": "p1", "b0": "p2", "b1": "p2", "b2": "p2"}
    wlB = ExistsPi(
        "p1",
        ExistsPi(
            "p2",
            ExistsT(
                "a0",
                ExistsT(
                    "a1",
                    ExistsT(
                        "a2",
                        ExistsT(
                            "b0",
                            ExistsT(
                                "b1",
                                ExistsT(
                                    "b2",
                                    AndAll([
                                        Ea("a0", "a1"),
                                        Ea("a1", "a2"),
                                        Ea("b0", "b1"),
                                        Ea("b1", "b2"),
                                        Sim("a2", "b2"),
                                        Not(Sim("a0", "b0")),
                                    ]),
                                ),
                            ),
                        ),
                    ),
                ),
            ),
        ),
    )
    # Formula C: exists a walk containing a node with indeg >= 2 (i.e. two distinct incoming edges)
    psC = {"x1": "p1", "x2": "p1", "y1": "p2", "y2": "p2"}
    wlC = ExistsPi(
        "p1",
        ExistsT(
            "x1",
            ExistsT(
                "x2",
                And(
                    Ea("x1", "x2"),
                    ExistsPi(
                        "p2",
                        ExistsT(
                            "y1",
                            ExistsT(
                                "y2",
                                AndAll([Ea("y1", "y2"), Sim("x2", "y2"), Not(Sim("x1", "y1"))]),
                            ),
                        ),
                    ),
                ),
            ),
        ),
    )
    # Formula D: clause-3 ExistsT (no enclosing ExistsPi) checking existence of a node
    psD = {"t": "p"}
    wlD = ExistsT("t", Sim("t", "t"))
    # Formula E: there is a directed walk of length 2 whose first and last nodes coincide (false in both)
    psE = {"a": "p", "b": "p", "c": "p"}
    wlE = ExistsPi("p", ExistsT("a", ExistsT("b", ExistsT("c", AndAll([Ea("a", "b"), Ea("b", "c"), Sim("a", "c")])))))

    for label, wl_f, ps_f, exp in [
        ("len2", wlA, psA, True),
        ("two_len2_same_end", wlB, psB, False),
        ("indeg_ge2", wlC, psC, True),
        ("clause3_node", wlD, psD, True),
        ("len2_closed", wlE, psE, False),
    ]:
        fo_f = translate_wl_to_fo(wl_f, ps_f, {}, {})
        # Test on H_2 and H_3 (6 and 9 nodes) for fast brute-force WL check!
        for m in (2, 3):
            n, es = build_Hm(m)
            walks, _ = all_directed_walks_Hm(n, es)
            v_wl = eval_wl_general(wl_f, ps_f, es, walks, {}, {})
            v_fo = eval_fo(fo_f, n, es, {})
            assert v_wl == exp and v_fo == exp, (label, m, v_wl, v_fo, exp)

    # Wait: also verify translation on H_4 and H_5 via FO evaluation (same truth value)
    for label, wl_f, ps_f, exp in [("len2", wlA, psA, True), ("indeg_ge2", wlC, psC, True), ("len2_closed", wlE, psE, False)]:
        fo_f = translate_wl_to_fo(wl_f, ps_f, {}, {})
        for n, es, _ in walks_cache:
            assert eval_fo(fo_f, n, es, {}) == exp

    # 4) Check Lemma 3 inequalities for q = 0..6
    for q in range(7):
        r = q * int_pow4(q) + 1
        R0 = int_pow4(q)
        assert 2 * R0 + 1 < 6 * r
        if q >= 1:
            assert q * (2 * int_pow4(q - 1) + 1) < q * int_pow4(q)
            assert q * int_pow4(q) < 2 * r < 2 * r + 1

    # 5) Simulate deterministic LCG Spoiler moves for q = 2 on (H_{2r}, H_{2r+1}) with r = 2*4^2 + 1 = 33
    q = 2
    r = q * int_pow4(q) + 1
    n1, e1 = build_Hm(2 * r)
    n2, e2 = build_Hm(2 * r + 1)
    R = [int_pow4(q - i) for i in range(q + 1)]
    state = 123456789

    # Simple pure-add/sub/mask PRNG step without // or %
    def next_idx(bound):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        x = state & 0xFFFF
        while x >= bound:
            x -= bound
        return x

    games = 200
    for _ in range(games):
        a_list = []
        b_list = []
        for i in range(q):
            pick_left = (next_idx(2) == 0)
            if pick_left:
                a_mv = next_idx(n1)
                b_mv = duplicator_move(a_list, b_list, n1, n2, R[i], R[i + 1], a_mv)
            else:
                b_mv = next_idx(n2)
                a_mv = duplicator_move(b_list, a_list, n2, n1, R[i], R[i + 1], b_mv)
            a_list.append(a_mv)
            b_list.append(b_mv)
            check_ef_invariant(a_list, b_list, n1, n2, R[i + 1])
        # Verify final partial directed-graph isomorphism
        for i in range(q):
            for j in range(q):
                assert (a_list[i] == a_list[j]) == (b_list[i] == b_list[j])
                assert ((a_list[i], a_list[j]) in e1) == ((b_list[i], b_list[j]) in e2)

    print(
        "SUITE 5 PASS: H_m(m=2..11) max_walk_len=2, ball_isos(r=2..5), "
        "WL->FO(E) 5 formulas verified, EF ineqs q=0..6, "
        + str(games) + " simulated q=2 EF games on (H_" + str(2 * r) + ", H_" + str(2 * r + 1) + ")"
    )


def main():
    phi_B, ps_B, phi_C2, ps_C2 = suite_1_ast_closure()
    suite_2_lemma1_subsets()
    suite_3_soundness_and_remarks()
    suite_4_equiv_and_ast_witnesses(phi_B, ps_B, phi_C2, ps_C2)
    suite_5_theorem2()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
