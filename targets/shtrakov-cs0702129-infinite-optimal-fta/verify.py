"""Zero-float, division-free exact decision & construction verifier for
Shtrakov (2007), arXiv:cs/0702129v1: Optimal Automata-Languages when L(A) is infinite.

Implements:
- Complete DFTA evaluation over finite X_n (n >= 0) and infinite X = {x_1, x_2, ...}
- Exact RFI-(i) and RFI-(ii) reducibility checks and computation of Irr_A(X_n) and Min^{d10}_A(X_n)
- Exact Myhill-Nerode minimization A_min(G) for finite ground languages G
- Exact decision & construction algorithms for:
  (Case I)  fixed finite X_n (n >= 0) under both literal d10 and RFI-irreducible (Irr)
  (Case II) countably infinite X under both d10 and Irr, using the exact (2m+1)-power
            automaton R_m(v_1, ..., v_m) of Theorem II.2 to decide exists t in L(A): |Ess(t, A)| >= m
  (Literal) strict Step 3 condition L(A_min) = L(A) = L_min
- Concrete verification on 8 benchmark automata (including Shtrakov's Example 1).
"""

import ast
import itertools
from pathlib import Path


# Terms are represented as:
#   ("c", f0)             -- constant f0 in F_0
#   ("v", idx)            -- variable x_{idx} (1-indexed integer)
#   ("f", sym, (t1,...))  -- operation symbol sym of arity p >= 1


def depth(t):
    if t[0] in ("c", "v"):
        return 0
    return 1 + max(depth(ch) for ch in t[2])


def size_pos(t):
    if t[0] in ("c", "v"):
        return 1
    return 1 + sum(size_pos(ch) for ch in t[2])


def term_vars(t):
    if t[0] == "c":
        return frozenset()
    if t[0] == "v":
        return frozenset([t[1]])
    out = set()
    for ch in t[2]:
        out |= term_vars(ch)
    return frozenset(out)


def leaf_positions(t, prefix=()):
    if t[0] in ("c", "v"):
        return [(prefix, t)]
    out = []
    for idx, ch in enumerate(t[2]):
        out.extend(leaf_positions(ch, prefix + (idx,)))
    return out


def subterm_at(t, pos):
    cur = t
    for idx in pos:
        cur = cur[2][idx]
    return cur


def replace_at(t, pos, u):
    if not pos:
        return u
    idx = pos[0]
    ch = list(t[2])
    ch[idx] = replace_at(ch[idx], pos[1:], u)
    return ("f", t[1], tuple(ch))


def subst_term(t, mapping):
    if t[0] == "c":
        return t
    if t[0] == "v":
        return mapping.get(t[1], t)
    return ("f", t[1], tuple(subst_term(ch, mapping) for ch in t[2]))


def all_subterms(t):
    out = {t}
    if t[0] == "f":
        for ch in t[2]:
            out |= all_subterms(ch)
    return out


def all_positions(t, prefix=()):
    out = [prefix]
    if t[0] == "f":
        for idx, ch in enumerate(t[2]):
            out.extend(all_positions(ch, prefix + (idx,)))
    return out


class DFTA:
    """Complete deterministic bottom-up finite tree automaton A = <Q, F, Q_f, Delta>."""

    def __init__(self, Q, F0, ops, Qf, delta0, delta):
        self.Q = tuple(Q)
        self.F0 = tuple(F0)
        self.ops = dict(ops)  # sym -> arity (>= 1)
        self.Qf = frozenset(Qf)
        self.delta0 = dict(delta0)  # f0 -> q
        self.delta = dict(delta)    # (sym, (q1, ..., qp)) -> q
        assert len(self.F0) >= 1
        for f0 in self.F0:
            assert self.delta0[f0] in self.Q
        for sym, ar in self.ops.items():
            assert ar >= 1
            for tup in itertools.product(self.Q, repeat=ar):
                assert self.delta[(sym, tup)] in self.Q
        self.Q0 = tuple(sorted(set(self.delta0.values()), key=self.Q.index))
        self.q0_rep = {}
        for f0 in self.F0:
            q = self.delta0[f0]
            if q not in self.q0_rep:
                self.q0_rep[q] = f0

    def eval_term(self, t, env):
        """Evaluate A(gamma, t) where env maps var index -> f0 in F_0."""
        k = t[0]
        if k == "c":
            return self.delta0[t[1]]
        if k == "v":
            return self.delta0[env[t[1]]]
        qs = tuple(self.eval_term(ch, env) for ch in t[2])
        return self.delta[(t[1], qs)]

    def sem_vec(self, t, n):
        """Semantic function [[t]]_A on Ass(X_n, F_0), indexed over Q0^n (exact canonical table)."""
        if n == 0:
            return (self.eval_term(t, {}),)
        res = []
        for qs in itertools.product(self.Q0, repeat=n):
            env = {i + 1: self.q0_rep[qs[i]] for i in range(n)}
            res.append(self.eval_term(t, env))
        return tuple(res)

    def accepts_vec(self, vec):
        return any(q in self.Qf for q in vec)

    def accepts_term(self, t):
        vs = sorted(term_vars(t))
        if not vs:
            return self.eval_term(t, {}) in self.Qf
        for qs in itertools.product(self.Q0, repeat=len(vs)):
            env = {v: self.q0_rep[q] for v, q in zip(vs, qs)}
            if self.eval_term(t, env) in self.Qf:
                return True
        return False

    def essential_vars(self, t):
        """Compute exact Ess(t, A) subset of Var(t)."""
        vs = sorted(term_vars(t))
        if not vs or len(self.Q0) <= 1:
            return frozenset()
        ess = set()
        for idx, v in enumerate(vs):
            others = [u for u in vs if u != v]
            found = False
            for oqs in itertools.product(self.Q0, repeat=len(others)):
                env = {u: self.q0_rep[q] for u, q in zip(others, oqs)}
                vals = set()
                for q in self.Q0:
                    env[v] = self.q0_rep[q]
                    vals.add(self.eval_term(t, env))
                    if len(vals) >= 2:
                        found = True
                        break
                if found:
                    break
            if found:
                ess.add(v)
        return frozenset(ess)

    def is_rfi_irreducible(self, t):
        """Check exact RFI-(i) and RFI-(ii) irreducibility of t."""
        # RFI-(i): for every variable leaf p1 labeled x_i and every prefix p_j <= p1, x_i in Ess(t|_{p_j}, A).
        for pos, leaf in leaf_positions(t):
            if leaf[0] == "v":
                xi = leaf[1]
                for k in range(len(pos) + 1):
                    sub = subterm_at(t, pos[:k])
                    if xi not in self.essential_vars(sub):
                        return False
        # RFI-(ii): no proper subterm pair t1 <| t2 <=| t with t1 ~_A t2.
        vs = sorted(term_vars(t))
        pos_list = all_positions(t)
        # Map each position to its canonical semantic vector over vs
        pos_sem = {}
        for p in pos_list:
            sub = subterm_at(t, p)
            if not vs:
                pos_sem[p] = (self.eval_term(sub, {}),)
            else:
                vec = []
                for qs in itertools.product(self.Q0, repeat=len(vs)):
                    env = {v: self.q0_rep[q] for v, q in zip(vs, qs)}
                    vec.append(self.eval_term(sub, env))
                pos_sem[p] = tuple(vec)
        for p2 in pos_list:
            for p1 in pos_list:
                if len(p1) > len(p2) and p1[: len(p2)] == p2:
                    if pos_sem[p1] == pos_sem[p2]:
                        return False
        return True

    def reachable_ground_states(self):
        reach = set(self.Q0)
        changed = True
        while changed:
            changed = False
            for sym, ar in self.ops.items():
                for tup in itertools.product(reach, repeat=ar):
                    q = self.delta[(sym, tup)]
                    if q not in reach:
                        reach.add(q)
                        changed = True
        return reach

    def is_empty(self):
        return self.reachable_ground_states().isdisjoint(self.Qf)

    def ground_language_is_infinite(self):
        """Standard decidability of infiniteness of ground tree language L(A) cap W_tau."""
        # A ground language is infinite iff there is a reachable state q that can derive
        # a proper context back to q AND can reach a final state in Q_f.
        reach = self.reachable_ground_states()
        # Compute co-reachable states (can reach Q_f in some ground context using reachable states)
        coreach = set(self.Qf) & reach
        changed = True
        while changed:
            changed = False
            for sym, ar in self.ops.items():
                for tup in itertools.product(reach, repeat=ar):
                    if self.delta[(sym, tup)] in coreach:
                        for q in tup:
                            if q not in coreach:
                                coreach.add(q)
                                changed = True
        # Directed dependency graph on coreach: q1 -> q2 if some f(..., q1, ...) -> q2 with other args in reach
        adj = {q: set() for q in coreach}
        for sym, ar in self.ops.items():
            for tup in itertools.product(reach, repeat=ar):
                q_out = self.delta[(sym, tup)]
                if q_out in coreach:
                    for q_in in tup:
                        if q_in in coreach:
                            adj[q_in].add(q_out)
        # Check for a directed cycle in adj
        for start in coreach:
            seen = set()
            stack = list(adj[start])
            while stack:
                cur = stack.pop()
                if cur == start:
                    return True
                if cur not in seen:
                    seen.add(cur)
                    stack.extend(adj[cur])
        return False

    def realizable_sem_vecs(self, n):
        """Compute exact finite set F_A(X_n) of all A-realizable semantic functions Q0^n -> Q."""
        if n == 0:
            return {(q,) for q in self.reachable_ground_states()}
        grid = list(itertools.product(self.Q0, repeat=n))
        vecs = set()
        for q in self.Q0:
            vecs.add((q,) * len(grid))
        for i in range(n):
            vecs.add(tuple(pt[i] for pt in grid))
        changed = True
        while changed:
            changed = False
            cur_list = list(vecs)
            for sym, ar in self.ops.items():
                for tup in itertools.product(cur_list, repeat=ar):
                    out = tuple(
                        self.delta[(sym, tuple(v[idx] for v in tup))]
                        for idx in range(len(grid))
                    )
                    if out not in vecs:
                        vecs.add(out)
                        changed = True
        return vecs

    def compute_irr(self, n, accepting_only=True):
        """Exact computation of Irr_A(X_n) using bottom-up pruning by RFI-irreducibility.

        Every subterm of an RFI-irreducible tree is itself RFI-(ii)-irreducible;
        moreover, any tree built from subterms where a strict subterm already violates
        RFI-(ii) violates RFI-(ii), and any tree violating RFI-(i) on an internal
        subterm violates RFI-(i). Note: a proper subterm MAY have a variable that is
        essential in the subterm yet fictive in the parent; it can NEVER be fictive in
        the subterm without already triggering RFI-(i) on the parent!
        Hence EVERY subterm of an RFI-irreducible tree is ITSELF RFI-irreducible!
        """
        # Verify: if t is RFI-irreducible and s <| t, then:
        # - any RFI-(i) violation inside s (p_1 <= p_j inside s) is also an RFI-(i) violation in t;
        # - any RFI-(ii) violation inside s (s1 <| s2 <=| s) is also an RFI-(ii) violation in t.
        # Therefore Irr_all(X_n) is CLOSED UNDER TAKING SUBTERMS!
        # Since every tree in Irr_all(X_n) has depth <= |F_A(X_n)| - 1, bottom-up level-by-level
        # generation of RFI-irreducible terms terminates EXACTLY with the complete set Irr_all(X_n)!
        by_depth = []
        lvl0 = [("c", f0) for f0 in self.F0]
        if n > 0 and len(self.Q0) >= 2:
            lvl0.extend(("v", i) for i in range(1, n + 1))
        # Filter level 0 (constants are always irreducible; variables iff |Q0| >= 2)
        lvl0 = [t for t in lvl0 if self.is_rfi_irreducible(t)]
        all_irr = list(lvl0)
        by_depth.append(lvl0)
        seen = set(lvl0)
        max_d = len(self.realizable_sem_vecs(n))
        for _ in range(1, max_d + 1):
            new_lvl = []
            prev = list(all_irr)
            for sym, ar in self.ops.items():
                for tup in itertools.product(prev, repeat=ar):
                    cand = ("f", sym, tup)
                    if cand in seen:
                        continue
                    if self.is_rfi_irreducible(cand):
                        seen.add(cand)
                        new_lvl.append(cand)
            if not new_lvl:
                break
            all_irr.extend(new_lvl)
            by_depth.append(new_lvl)
        if not accepting_only:
            return all_irr
        return [t for t in all_irr if self.accepts_vec(self.sem_vec(t, n))]

    def lift_single(self, u, n):
        """All trees t in W_tau(X_n) with exists gamma in Ass(X_n, F_0): gamma(t) = u."""
        leaves = leaf_positions(u)
        if n == 0 or not leaves:
            return {u}
        # Each leaf p with constant c = u|_p can stay c OR become any x_i in {1..n},
        # SUBJECT TO: if two leaves receive the SAME variable x_i, they MUST have the same constant c in u!
        choices = []
        for pos, leaf in leaves:
            assert leaf[0] == "c"
            opts = [leaf] + [("v", i) for i in range(1, n + 1)]
            choices.append((pos, leaf[1], opts))
        res = set()
        for assign in itertools.product(*(c[2] for c in choices)):
            var_to_c = {}
            ok = True
            for (_, orig_c, _), rep in zip(choices, assign):
                if rep[0] == "v":
                    prev_c = var_to_c.get(rep[1])
                    if prev_c is not None and prev_c != orig_c:
                        ok = False
                        break
                    var_to_c[rep[1]] = orig_c
            if not ok:
                continue
            t = u
            for (pos, _, _), rep in zip(choices, assign):
                if rep[0] == "v":
                    t = replace_at(t, pos, rep)
            res.add(t)
        return res

    def lift_set(self, G, n):
        out = set()
        for u in G:
            out |= self.lift_single(u, n)
        return out

    def exists_term_with_m_essential_vars(self, m):
        """Exact Theorem II.2 decision procedure using the (2m+1)-power automaton R_m(v_1,...,v_m).

        Returns True iff exists t in L(A) subset W_tau(X) with |Ess(t, A)| >= m.
        """
        assert m >= 1
        if len(self.Q0) <= 1:
            return False
        # Build all diagonal tuples (c0, c1, c1, ..., cm, cm) in Q0^{2m+1}
        diag_tuples = set()
        for cs in itertools.product(self.Q0, repeat=m + 1):
            tup = [cs[0]]
            for j in range(1, m + 1):
                tup.append(cs[j])
                tup.append(cs[j])
            diag_tuples.add(tuple(tup))

        # For each r in 1..m, candidate base tuples for v_r:
        # (c0, c1, c1, ..., cr, cr', ..., cm, cm) with cr < cr' in Q0
        # (by symmetry swapping gamma_r <-> gamma'_r leaves A(gamma_r,t) != A(gamma'_r,t) invariant!).
        def vr_candidates(r):
            out = []
            for cs in itertools.product(self.Q0, repeat=m + 1):
                cr_idx = self.Q0.index(cs[r])
                for crp in self.Q0[cr_idx + 1 :]:
                    tup = [cs[0]]
                    for j in range(1, m + 1):
                        tup.append(cs[j])
                        tup.append(crp if j == r else cs[j])
                    out.append(tuple(tup))
            return out

        cand_lists = [vr_candidates(r) for r in range(1, m + 1)]
        # Search over all choices of (v_1, ..., v_m) with frontier BFS
        for v_choice in itertools.product(*cand_lists):
            reach = set(diag_tuples) | set(v_choice)
            for tup in reach:
                if tup[0] in self.Qf and all(tup[2 * r - 1] != tup[2 * r] for r in range(1, m + 1)):
                    return True
            frontier = set(reach)
            while frontier:
                new_front = set()
                cur_list = list(reach)
                front_list = list(frontier)
                for sym, ar in self.ops.items():
                    if ar == 1:
                        for a in front_list:
                            out_tup = tuple(self.delta[(sym, (a[idx],))] for idx in range(2 * m + 1))
                            if out_tup not in reach:
                                if out_tup[0] in self.Qf and all(
                                    out_tup[2 * r - 1] != out_tup[2 * r] for r in range(1, m + 1)
                                ):
                                    return True
                                reach.add(out_tup)
                                new_front.add(out_tup)
                    else:
                        # At least one argument must come from frontier
                        for pos in range(ar):
                            pools = [front_list if k == pos else cur_list for k in range(ar)]
                            for args in itertools.product(*pools):
                                out_tup = tuple(
                                    self.delta[(sym, tuple(a[idx] for a in args))]
                                    for idx in range(2 * m + 1)
                                )
                                if out_tup not in reach:
                                    if out_tup[0] in self.Qf and all(
                                        out_tup[2 * r - 1] != out_tup[2 * r] for r in range(1, m + 1)
                                    ):
                                        return True
                                    reach.add(out_tup)
                                    new_front.add(out_tup)
                frontier = new_front
        return False


def minimize_finite_ground_dfta(F0, ops, G):
    """Compute exact minimum-state complete DFTA A_min(G) via Myhill-Nerode on finite G subset W_tau.

    Returns (num_states, dfta) and verifies L(dfta) cap W_tau == G on all depth <= max_d + 2.
    """
    G = frozenset(G)
    if not G:
        Q = ("q_dead",)
        d0 = {f0: "q_dead" for f0 in F0}
        dl = {(sym, ("q_dead",) * ar): "q_dead" for sym, ar in ops.items()}
        return 1, DFTA(Q, F0, ops, (), d0, dl)

    # All subterms of G
    subs = set()
    for w in G:
        subs |= all_subterms(w)
    # All contexts w[Box]_p for w in G, p in Pos(w)
    ctxs = set()
    for w in G:
        for p in all_positions(w):
            ctxs.add(replace_at(w, p, ("HOLE",)))

    def plug(ctx, u):
        if ctx == ("HOLE",):
            return u
        if ctx[0] == "c":
            return ctx
        return ("f", ctx[1], tuple(plug(ch, u) for ch in ctx[2]))

    def sig(u):
        return frozenset(c for c in ctxs if plug(c, u) in G)

    # Map each subterm to its Myhill-Nerode signature; include dead class frozenset() if reachable
    sig_to_rep = {}
    for u in sorted(subs, key=lambda x: (depth(x), str(x))):
        s = sig(u)
        if s not in sig_to_rep:
            sig_to_rep[s] = u

    # Check whether the dead class (empty context set) is needed by transitions or constants
    need_dead = False
    for f0 in F0:
        if ("c", f0) not in subs:
            need_dead = True
    rep_list = list(sig_to_rep.items())
    for sym, ar in ops.items():
        for tup in itertools.product(rep_list, repeat=ar):
            term = ("f", sym, tuple(u for _, u in tup))
            if sig(term) not in sig_to_rep:
                need_dead = True
                break
        if need_dead:
            break

    sigs = list(sig_to_rep.keys())
    if need_dead and frozenset() not in sig_to_rep:
        sigs.append(frozenset())

    sig_to_q = {s: f"q{i}" for i, s in enumerate(sigs)}
    Q = tuple(sig_to_q[s] for s in sigs)
    Qf = frozenset(sig_to_q[s] for s in sigs if ("HOLE",) in s)
    d0 = {f0: sig_to_q[sig(("c", f0)) if sig(("c", f0)) in sig_to_q else frozenset()] for f0 in F0}
    dl = {}
    for sym, ar in ops.items():
        for s_tup in itertools.product(sigs, repeat=ar):
            if any(s == frozenset() for s in s_tup):
                out_s = frozenset()
            else:
                term = ("f", sym, tuple(sig_to_rep[s] for s in s_tup))
                out_s = sig(term)
                if out_s not in sig_to_q:
                    out_s = frozenset()
            dl[(sym, tuple(sig_to_q[s] for s in s_tup))] = sig_to_q[out_s]

    a_min = DFTA(Q, F0, ops, Qf, d0, dl)
    # Cross-check: ground language of a_min is finite and equals G exactly!
    assert not a_min.ground_language_is_infinite()
    max_d = max(depth(w) for w in G)
    # Enumerate all ground terms up to depth max_d + 1
    g_by_d = [[("c", f0) for f0 in F0]]
    all_g = list(g_by_d[0])
    for _ in range(1, max_d + 2):
        nxt = []
        for sym, ar in ops.items():
            for tup in itertools.product(all_g, repeat=ar):
                t = ("f", sym, tup)
                if depth(t) == len(g_by_d):
                    nxt.append(t)
        g_by_d.append(nxt)
        all_g.extend(nxt)
    acc_g = {t for t in all_g if a_min.eval_term(t, {}) in a_min.Qf}
    assert acc_g == G, (acc_g, G)
    return len(Q), a_min


def solve_finite_Xn(A, n, mode="d10"):
    """Exact decision & construction algorithm for Case I (fixed finite X_n, n >= 0).

    mode in {"d10", "irr"}.
    Returns dict with exists, optimal_states, G, L_min_size, literal_eq_LA.
    """
    if A.is_empty():
        st, _ = minimize_finite_ground_dfta(A.F0, A.ops, set())
        return {"exists": True, "states": st, "G": frozenset(), "L_size": 0, "literal_eq_LA": True}

    acc_classes = {v for v in A.realizable_sem_vecs(n) if A.accepts_vec(v)}

    if mode == "irr":
        # Ground-first exact algorithm: G_star subset Irr_A(emptyset) (depth <= |Q| - 1)!
        G_cand = A.compute_irr(0, accepting_only=True)
        G_star = [u for u in G_cand if all(A.is_rfi_irreducible(t) for t in A.lift_single(u, n))]
        L_star = A.lift_set(G_star, n)
        if {A.sem_vec(t, n) for t in L_star} != acc_classes:
            return {"exists": False, "reason": "G_star_lift_misses_class"}
        best_st = None
        best_G = None
        best_L = None
        if len(G_star) <= 12:
            for r in range(1, len(G_star) + 1):
                for sub in itertools.combinations(G_star, r):
                    L_sub = A.lift_set(sub, n)
                    if {A.sem_vec(t, n) for t in L_sub} == acc_classes:
                        st, _ = minimize_finite_ground_dfta(A.F0, A.ops, sub)
                        if best_st is None or st < best_st:
                            best_st = st
                            best_G = frozenset(sub)
                            best_L = L_sub
        else:
            best_st, _ = minimize_finite_ground_dfta(A.F0, A.ops, G_star)
            best_G = frozenset(G_star)
            best_L = L_star
        lit = (not A.ground_language_is_infinite()) and check_ground_eq(A, best_G)
        return {"exists": True, "states": best_st, "G": best_G, "L_size": len(best_L), "literal_eq_LA": lit}

    assert mode == "d10"
    # Fast necessary pre-check on ground classes before computing full Irr_A(X_n)
    irr0 = A.compute_irr(0, accepting_only=True)
    by_q0 = {}
    for u in irr0:
        by_q0.setdefault(A.eval_term(u, {}), set()).add(u)
    if any(len(ts) != 1 for ts in by_q0.values()):
        return {"exists": False, "reason": "non_unique_irr_in_ground_class"}
    irr = set(A.compute_irr(n, accepting_only=True))
    by_cls = {}
    for t in irr:
        by_cls.setdefault(A.sem_vec(t, n), set()).add(t)
    assert set(by_cls.keys()) == acc_classes
    # Theorem I.2: exists d10-minimal language iff every accepting class has |C cap Irr| == 1
    if any(len(ts) != 1 for ts in by_cls.values()):
        return {"exists": False, "reason": "non_unique_irr_in_class"}
    G = frozenset(t for t in irr if not term_vars(t))
    if A.lift_set(G, n) != irr:
        return {"exists": False, "reason": "not_lift_of_ground"}
    st, _ = minimize_finite_ground_dfta(A.F0, A.ops, G)
    lit = (not A.ground_language_is_infinite()) and check_ground_eq(A, G)
    return {"exists": True, "states": st, "G": G, "L_size": len(irr), "literal_eq_LA": lit}


def check_ground_eq(A, G):
    """Decide whether L(A) cap W_tau == G for finite G when L(A) cap W_tau is finite."""
    if A.ground_language_is_infinite():
        return False
    # Every ground tree in a finite L(A) cap W_tau has depth <= |Q| - 1!
    max_d = len(A.Q) - 1
    all_g = [("c", f0) for f0 in A.F0]
    for d in range(1, max_d + 1):
        nxt = []
        for sym, ar in A.ops.items():
            for tup in itertools.product(all_g, repeat=ar):
                t = ("f", sym, tup)
                if depth(t) == d:
                    nxt.append(t)
        all_g.extend(nxt)
    acc = {t for t in all_g if A.eval_term(t, {}) in A.Qf}
    return acc == set(G)


def solve_infinite_X(A, mode="d10"):
    """Exact decision & construction algorithm for Case II (countably infinite X = {x_1, x_2, ...}).

    Uses:
    - Depth bound <= |Q| - 1 for ground trees G subset Irr_A(emptyset)
    - Local lifting check on X_{|FPos(u)|} for G^*_X (and d10 uniqueness check on X_{|Var(t)|})
    - Theorem II.2 exact (2K+3)-power automaton R_{K+1} for Condition (A): forall t in L(A), |Ess(t, A)| <= K
    - Exact finite clone check on X_K for Condition (B): Lift_{X_K}(G) ~ L(A) cap W_tau(X_K)
    """
    if A.is_empty():
        st, _ = minimize_finite_ground_dfta(A.F0, A.ops, set())
        return {"exists": True, "states": st, "G": frozenset(), "literal_eq_LA": True}

    irr_ground = A.compute_irr(0, accepting_only=True)
    # Build G_star_X
    G_star = []
    # Cache Irr_A(X_m) by m for d10 uniqueness check
    irr_cache = {}

    def is_d10_minimal_in_X(t):
        # By Theorem I.2 + Var(s) = Ess(s, A) = Ess(t, A) = Var(t):
        # t is d10-minimal in W_tau(X) iff [t] cap Irr_A(Var(t)) == {t}!
        vs = sorted(term_vars(t))
        m = len(vs)
        ren = {v: ("v", idx + 1) for idx, v in enumerate(vs)}
        t_norm = subst_term(t, ren)
        if m not in irr_cache:
            irr_m = A.compute_irr(m, accepting_only=True)
            by_cls = {}
            for s in irr_m:
                by_cls.setdefault(A.sem_vec(s, m), set()).add(s)
            irr_cache[m] = by_cls
        cls_set = irr_cache[m].get(A.sem_vec(t_norm, m), set())
        return cls_set == {t_norm}

    for u in irr_ground:
        m = len(leaf_positions(u))
        lifted = A.lift_single(u, m)
        if mode == "irr":
            if all(A.is_rfi_irreducible(t) for t in lifted):
                G_star.append(u)
        else:
            assert mode == "d10"
            if all(A.is_rfi_irreducible(t) and is_d10_minimal_in_X(t) for t in lifted):
                G_star.append(u)

    if not G_star:
        return {"exists": False, "reason": "G_star_X_empty"}

    def valid_G_for_X(G_sub):
        K = max(len(leaf_positions(u)) for u in G_sub)
        # Condition (A): no t in L(A) has >= K + 1 essential variables (Theorem II.2!)
        if A.exists_term_with_m_essential_vars(K + 1):
            return False, "unbounded_or_gt_K_essential_vars"
        # Condition (B): Lift_{X_K}(G_sub) ~ L(A) cap W_tau(X_K)
        acc_K = {v for v in A.realizable_sem_vecs(K) if A.accepts_vec(v)}
        L_K = A.lift_set(G_sub, K)
        if {A.sem_vec(t, K) for t in L_K} != acc_K:
            return False, "misses_accepting_class_in_XK"
        return True, "ok"

    ok, reason = valid_G_for_X(G_star)
    if not ok:
        return {"exists": False, "reason": reason, "G_star": frozenset(G_star)}

    if mode == "d10":
        # Unique G = G_star!
        st, _ = minimize_finite_ground_dfta(A.F0, A.ops, G_star)
        lit = check_ground_eq(A, G_star)
        return {"exists": True, "states": st, "G": frozenset(G_star), "literal_eq_LA": lit}

    # Mode "irr": optimize subset G <= G_star for minimum DFTA states
    best_st = None
    best_G = None
    if len(G_star) <= 10:
        for r in range(1, len(G_star) + 1):
            for sub in itertools.combinations(G_star, r):
                sub_ok, _ = valid_G_for_X(sub)
                if sub_ok:
                    st, _ = minimize_finite_ground_dfta(A.F0, A.ops, sub)
                    if best_st is None or st < best_st:
                        best_st = st
                        best_G = frozenset(sub)
    else:
        best_st, _ = minimize_finite_ground_dfta(A.F0, A.ops, G_star)
        best_G = frozenset(G_star)
    lit = check_ground_eq(A, best_G)
    return {"exists": True, "states": best_st, "G": best_G, "literal_eq_LA": lit}


def run_benchmarks():
    # Benchmark 1: Identity-unary DFTA (infinite L(A), d10 & Irr BOTH EXIST everywhere!)
    A1 = DFTA(
        Q=("q0", "q1"),
        F0=("0", "1"),
        ops={"f": 1},
        Qf=("q1",),
        delta0={"0": "q0", "1": "q1"},
        delta={("f", ("q0",)): "q0", ("f", ("q1",)): "q1"},
    )
    assert A1.ground_language_is_infinite()
    for n in (0, 1, 2):
        r_d10 = solve_finite_Xn(A1, n, "d10")
        r_irr = solve_finite_Xn(A1, n, "irr")
        assert r_d10["exists"] and r_d10["states"] == 2 and r_d10["G"] == frozenset([("c", "1")])
        assert not r_d10["literal_eq_LA"]
        assert r_irr["exists"] and r_irr["states"] == 2 and r_irr["G"] == frozenset([("c", "1")])
    r1_X_d10 = solve_infinite_X(A1, "d10")
    r1_X_irr = solve_infinite_X(A1, "irr")
    assert r1_X_d10["exists"] and r1_X_d10["states"] == 2 and r1_X_d10["G"] == frozenset([("c", "1")])
    assert not r1_X_d10["literal_eq_LA"]
    assert r1_X_irr["exists"] and r1_X_irr["states"] == 2

    # Benchmark 2: Boolean-NOT unary DFTA (infinite L(A), d10 FAILS, Irr EXISTS with state drop on n=0!)
    A2 = DFTA(
        Q=("q0", "q1"),
        F0=("0", "1"),
        ops={"f": 1},
        Qf=("q1",),
        delta0={"0": "q0", "1": "q1"},
        delta={("f", ("q0",)): "q1", ("f", ("q1",)): "q0"},
    )
    assert A2.ground_language_is_infinite()
    for n in (0, 1, 2):
        assert not solve_finite_Xn(A2, n, "d10")["exists"]
    assert not solve_infinite_X(A2, "d10")["exists"]
    r2_0 = solve_finite_Xn(A2, 0, "irr")
    assert r2_0["exists"] and r2_0["states"] == 2 and r2_0["G"] == frozenset([("c", "1")])
    for n in (1, 2):
        r2_n = solve_finite_Xn(A2, n, "irr")
        assert r2_n["exists"] and r2_n["states"] == 3 and r2_n["G"] == frozenset([("c", "1"), ("f", "f", (("c", "0"),))])
    r2_X = solve_infinite_X(A2, "irr")
    assert r2_X["exists"] and r2_X["states"] == 3 and r2_X["G"] == frozenset([("c", "1"), ("f", "f", (("c", "0"),))])

    # Benchmark 3: Depth-1 Binary g + Unary Identity f (infinite L(A), d10 & Irr BOTH EXIST on X!)
    Qs3 = ("q0", "q1", "q2", "qd")
    d3 = {}
    for q in Qs3:
        d3[("f", (q,))] = q
    for a, b in itertools.product(Qs3, repeat=2):
        d3[("g", (a, b))] = "q2" if (a == "q0" and b == "q1") else "qd"
    A3 = DFTA(Q=Qs3, F0=("0", "1"), ops={"f": 1, "g": 2}, Qf=("q2",), delta0={"0": "q0", "1": "q1"}, delta=d3)
    assert A3.ground_language_is_infinite()
    g01 = ("f", "g", (("c", "0"), ("c", "1")))
    for n in (0, 1, 2):
        r3_d10 = solve_finite_Xn(A3, n, "d10")
        assert r3_d10["exists"] and r3_d10["G"] == frozenset([g01]) and r3_d10["states"] == 4
    assert A3.exists_term_with_m_essential_vars(2)
    assert not A3.exists_term_with_m_essential_vars(3)
    r3_X = solve_infinite_X(A3, "d10")
    assert r3_X["exists"] and r3_X["G"] == frozenset([g01]) and r3_X["states"] == 4

    # Benchmark 4: Shtrakov's OWN Example 1 (Boolean NOT/OR/AND)
    d4 = {
        ("f1", ("q0",)): "q1",
        ("f1", ("q1",)): "q0",
        ("g1", ("q0", "q0")): "q0",
        ("g1", ("q0", "q1")): "q1",
        ("g1", ("q1", "q0")): "q1",
        ("g1", ("q1", "q1")): "q1",
        ("g2", ("q0", "q0")): "q0",
        ("g2", ("q0", "q1")): "q0",
        ("g2", ("q1", "q0")): "q0",
        ("g2", ("q1", "q1")): "q1",
    }
    A4 = DFTA(Q=("q0", "q1"), F0=("0", "1"), ops={"f1": 1, "g1": 2, "g2": 2}, Qf=("q1",), delta0={"0": "q0", "1": "q1"}, delta=d4)
    assert A4.ground_language_is_infinite()
    assert not solve_finite_Xn(A4, 0, "d10")["exists"]
    assert solve_finite_Xn(A4, 0, "irr")["exists"] and solve_finite_Xn(A4, 0, "irr")["states"] == 2
    r4_1 = solve_finite_Xn(A4, 1, "irr")
    assert r4_1["exists"] and r4_1["states"] == 3 and r4_1["G"] == frozenset([("c", "1"), ("f", "f1", (("c", "0"),))])
    assert not solve_finite_Xn(A4, 2, "irr")["exists"]
    assert not solve_infinite_X(A4, "d10")["exists"]
    assert not solve_infinite_X(A4, "irr")["exists"]
    # Verify 3 distinct RFI-irreducible trees in [g1(x1, x2)]_{~_A} in Shtrakov's Example 1!
    x1, x2 = ("v", 1), ("v", 2)
    ex_or1 = ("f", "g1", (x1, x2))
    ex_or2 = ("f", "g1", (x2, x1))
    ex_dem = ("f", "f1", (("f", "g2", (("f", "f1", (x1,)), ("f", "f1", (x2,)))),))
    assert A4.sem_vec(ex_or1, 2) == A4.sem_vec(ex_or2, 2) == A4.sem_vec(ex_dem, 2)
    assert all(A4.is_rfi_irreducible(t) for t in (ex_or1, ex_or2, ex_dem))
    assert A4.exists_term_with_m_essential_vars(3)

    # Benchmark 5: Binary XOR DFTA (EXISTS under d10 on ground W_tau, FAILS even under Irr on X_1 and X!)
    d5 = {
        ("g", ("q0", "q0")): "q0",
        ("g", ("q0", "q1")): "q1",
        ("g", ("q1", "q0")): "q1",
        ("g", ("q1", "q1")): "q0",
    }
    A5 = DFTA(Q=("q0", "q1"), F0=("0", "1"), ops={"g": 2}, Qf=("q1",), delta0={"0": "q0", "1": "q1"}, delta=d5)
    assert A5.ground_language_is_infinite()
    r5_0 = solve_finite_Xn(A5, 0, "d10")
    assert r5_0["exists"] and r5_0["G"] == frozenset([("c", "1")]) and r5_0["states"] == 2
    assert not solve_finite_Xn(A5, 1, "irr")["exists"]
    assert not solve_infinite_X(A5, "irr")["exists"]

    # Benchmark 6: Single-constant-state DFTA (|Delta_0(F_0)| = 1)
    A6 = DFTA(
        Q=("q0", "q1"),
        F0=("0", "1"),
        ops={"f": 1},
        Qf=("q1",),
        delta0={"0": "q0", "1": "q0"},
        delta={("f", ("q0",)): "q1", ("f", ("q1",)): "q1"},
    )
    assert A6.ground_language_is_infinite()
    assert not solve_finite_Xn(A6, 0, "d10")["exists"]
    r6_0 = solve_finite_Xn(A6, 0, "irr")
    assert r6_0["exists"] and r6_0["states"] == 3
    assert not solve_finite_Xn(A6, 1, "irr")["exists"]
    assert not solve_infinite_X(A6, "irr")["exists"]

    # Benchmark 7: Already-minimal infinite L(A) = {1} U X (literal Step 3 L(A_min) = L(A) = L_min HOLDS!)
    A7 = DFTA(
        Q=("p0", "p1"),
        F0=("0", "1"),
        ops={"f": 1},
        Qf=("p1",),
        delta0={"0": "p0", "1": "p1"},
        delta={("f", ("p0",)): "p0", ("f", ("p1",)): "p0"},
    )
    assert not A7.ground_language_is_infinite()  # ground part {1} is finite, full L(A7) = {1} U X is infinite!
    r7_X = solve_infinite_X(A7, "d10")
    assert r7_X["exists"] and r7_X["states"] == 2 and r7_X["literal_eq_LA"]

    # Benchmark 8: 3-essential-variable trap (G^*_X = {g(0,1)} nonempty with K=2, yet Theorem II.2 finds 3 ess vars!)
    Qs8 = ("q0", "q1", "q2")
    d8 = {}
    for a, b in itertools.product(Qs8, repeat=2):
        d8[("g", (a, b))] = "q2" if (a == "q0" and b == "q1") else "q0"
    A8 = DFTA(Q=Qs8, F0=("0", "1"), ops={"g": 2}, Qf=("q2",), delta0={"0": "q0", "1": "q1"}, delta=d8)
    assert A8.ground_language_is_infinite()
    # Explicit 3-essential-variable witness g(g(x1, x2), x3) in L(A8):
    w3 = ("f", "g", (("f", "g", (("v", 1), ("v", 2))), ("v", 3)))
    assert A8.accepts_term(w3) and A8.essential_vars(w3) == frozenset([1, 2, 3])
    assert A8.exists_term_with_m_essential_vars(3)
    r8_X = solve_infinite_X(A8, "irr")
    assert not r8_X["exists"] and r8_X["reason"] == "unbounded_or_gt_K_essential_vars"
    assert r8_X["G_star"] == frozenset([g01])
    return 8


def audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats, divs, bad_calls = [], [], []
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            floats.append((n.lineno, n.value))
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Div, ast.FloorDiv)):
            divs.append(n.lineno)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex", "eval", "exec"):
            bad_calls.append((n.lineno, n.func.id))
    assert not floats and not divs and not bad_calls, (floats, divs, bad_calls)
    return "clean"


if __name__ == "__main__":
    n_bench = run_benchmarks()
    ast_res = audit_ast()
    print(f"PASS benchmarks={n_bench} thmI_d10_irr=OK thmII_power_automaton=OK myhill_nerode=OK ast={ast_res}")
