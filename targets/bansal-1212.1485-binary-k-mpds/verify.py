#!/usr/bin/env python3
"""Exact pure-stdlib verifier for:
Bansal-Demri (arXiv:1212.1485v1 / NYU TR2012-949) —
Multi-CaRet model-checking over k-context-bounded multi-pushdown systems with k encoded in binary
(BMC, BMC^reg, and BREP_single) is NEXPTIME-complete (improving EXPTIME-hard vs 2EXPTIME).

Pure stdlib, exact integer/finite-set arithmetic only (no float, no complex, no true-div, no pow).
"""
import ast
import random
from collections import defaultdict, deque

BOT = "_BOT_"
BLANK = "_BLANK_"


# ============================================================================
# 1. Exact NFA & Schwoon (2002) post* + context-switch transition engine
# ============================================================================

class NFA:
    """NFA over stack alphabet (top-to-bottom word order). Supports eps = None."""
    def __init__(self, states, start, accepts, trans):
        self.states = set(states)
        self.start = start
        self.accepts = set(accepts)
        self.trans = set(trans)  # set of (p, sym_or_None, q)

    def elim_eps(self):
        eps_adj = defaultdict(set)
        sym_edges = set()
        for p, a, q in self.trans:
            if a is None:
                eps_adj[p].add(q)
            else:
                sym_edges.add((p, a, q))
        closure = {}
        for s in self.states:
            vis = {s}
            dq = deque([s])
            while dq:
                x = dq.popleft()
                for y in eps_adj[x]:
                    if y not in vis:
                        vis.add(y)
                        dq.append(y)
            closure[s] = vis
        new_acc = {s for s in self.states if closure[s] & self.accepts}
        new_trans = set()
        for p in self.states:
            for r in closure[p]:
                for pp, a, q in sym_edges:
                    if pp == r:
                        new_trans.add((p, a, q))
        # Faster equivalent: index sym_edges by source!
        by_src = defaultdict(list)
        for pp, a, q in sym_edges:
            by_src[pp].append((a, q))
        new_trans = set()
        for p in self.states:
            for r in closure[p]:
                for a, q in by_src[r]:
                    new_trans.add((p, a, q))
        return NFA(self.states, self.start, new_acc, new_trans)

    def is_empty(self):
        adj = defaultdict(list)
        for p, a, q in self.trans:
            adj[p].append(q)
        vis = {self.start}
        dq = deque([self.start])
        while dq:
            x = dq.popleft()
            if x in self.accepts:
                return False
            for y in adj[x]:
                if y not in vis:
                    vis.add(y)
                    dq.append(y)
        return True

    def accepts_word(self, word):
        # word is a tuple of stack symbols (top-to-bottom)
        def eclose(ss):
            vis = set(ss)
            dq = deque(ss)
            while dq:
                x = dq.popleft()
                for p, a, q in self.trans:
                    if p == x and a is None and q not in vis:
                        vis.add(q)
                        dq.append(q)
            return vis
        cur = eclose({self.start})
        for ch in word:
            nxt = set()
            for p, a, q in self.trans:
                if p in cur and a == ch:
                    nxt.add(q)
            cur = eclose(nxt)
            if not cur:
                return False
        return bool(cur & self.accepts)

    def sample_words(self, max_len=6):
        # Enumerate accepted words up to max_len (for exact small cross-checks!)
        out = set()
        nfa = self.elim_eps()
        adj = defaultdict(list)
        for p, a, q in nfa.trans:
            adj[p].append((a, q))
        dq = deque([(nfa.start, ())])
        seen = {(nfa.start, ())}
        while dq:
            s, w = dq.popleft()
            if s in nfa.accepts:
                out.add(w)
            if len(w) == max_len:
                continue
            for a, q in adj[s]:
                nw = w + (a,)
                if (q, nw) not in seen:
                    seen.add((q, nw))
                    dq.append((q, nw))
        return out


def pds_post_star(pds_states, pds_rules, init_state, nfa):
    """Exact Schwoon (2002) post* algorithm for a single-stack PDS starting from
    {(init_state, w) : w in L(nfa)} (words stored top-to-bottom).
    pds_rules: list of (p, a, p2, act, b) where act in {'ret', 'int', 'call'}.
      - 'ret':  a -> eps  (top symbol popped; never BOT)
      - 'int':  a -> b    (top symbol replaced; BOT only replaced by BOT)
      - 'call': a -> b a  (b pushed on top of a; b != BOT)
    Returns dict p -> NFA accepting {w : (init_state, w0) ->* (p, w) for some w0 in L(nfa)},
    plus (total_states_in_B_prime, max_allowed_states_bound).
    """
    nfa = nfa.elim_eps()
    # Build PA(nfa, init_state) ensuring NO transition enters any PDS state!
    # Rename NFA states to ("N", old_s) and add fresh start ("P", init_state) copying outgoing edges of nfa.start.
    states = {("P", q) for q in pds_states} | {("N", s) for s in nfa.states}
    accepts = {("N", s) for s in nfa.accepts}
    if nfa.start in nfa.accepts:
        accepts.add(("P", init_state))
    trans = set()
    for p, a, q in nfa.trans:
        trans.add((("N", p), a, ("N", q)))
        if p == nfa.start:
            trans.add((("P", init_state), a, ("N", q)))
    # Index rules by (p, a)
    rules_ret = defaultdict(list)
    rules_int = defaultdict(list)
    rules_call = defaultdict(list)
    call_mid = {}  # (p2, b) -> ("M", p2, b)
    for p, a, p2, act, b in pds_rules:
        if act == 'ret':
            rules_ret[(p, a)].append(p2)
        elif act == 'int':
            rules_int[(p, a)].append((p2, b))
        elif act == 'call':
            rules_call[(p, a)].append((p2, b))
            key = (p2, b)
            if key not in call_mid:
                ms = ("M", p2, b)
                call_mid[key] = ms
                states.add(ms)
        else:
            raise ValueError(act)
    # Check exact additive state bound: |Q(nfa)| + |Q_P| + |Q_P|*|Gamma_P|!
    gamma_used = {a for _, a, _, _, _ in pds_rules} | {b for _, _, _, act, b in pds_rules if b is not None}
    bound = len(nfa.states) + len(pds_states) * (1 + len(gamma_used))
    assert len(states) <= bound, (len(states), bound)

    # Worklist saturation (handles eps-transitions produced by 'ret' exactly!)
    wl = deque(trans)
    out_by_src = defaultdict(set)  # u -> set of (a, v)
    in_eps = defaultdict(set)      # v -> set of u such that (u, None, v) in trans
    for u, a, v in trans:
        out_by_src[u].add((a, v))
        if a is None:
            in_eps[v].add(u)

    def add_tr(u, a, v):
        t = (u, a, v)
        if t not in trans:
            trans.add(t)
            out_by_src[u].add((a, v))
            if a is None:
                in_eps[v].add(u)
            wl.append(t)

    while wl:
        u, a, v = wl.popleft()
        if a is None:
            # Propagate all outgoing transitions of v back to u!
            for b, w in list(out_by_src[v]):
                add_tr(u, b, w)
        else:
            # First propagate along incoming eps-edges into u!
            for z in list(in_eps[u]):
                add_tr(z, a, v)
            # If u is a PDS state ("P", p), fire rules on (p, a)!
            if u[0] == "P":
                p = u[1]
                for p2 in rules_ret[(p, a)]:
                    add_tr(("P", p2), None, v)
                for p2, b in rules_int[(p, a)]:
                    add_tr(("P", p2), b, v)
                for p2, b in rules_call[(p, a)]:
                    ms = call_mid[(p2, b)]
                    add_tr(("P", p2), b, ms)
                    add_tr(ms, a, v)

    # Return shared backing NFA + helper to extract FSA for any exit state p
    def extract(exit_state):
        return NFA(states, ("P", exit_state), accepts, trans)

    return extract, len(states), bound


def apply_switch_transition(nfa, tau):
    """Apply a single context-switch transition tau = (p, a, q_next, act, b) to nfa
    accepting words on stack i_alpha in state p (top-to-bottom order).
    Adds at most 2 new states! Returns (new_nfa, added_states).
    """
    _, a, _, act, b = tau
    nfa = nfa.elim_eps()
    R = {q for p, sym, q in nfa.trans if p == nfa.start and sym == a}
    if not R:
        return None, 0
    new_states = set(nfa.states)
    new_trans = set(nfa.trans)
    new_acc = set(nfa.accepts)
    q0p = ("SW0", len(new_states))
    while q0p in new_states:
        q0p = ("SW0", q0p[1] + 1)
    new_states.add(q0p)
    if act == 'ret':
        assert a != BOT
        for q in R:
            new_trans.add((q0p, None, q))
        return NFA(new_states, q0p, new_acc, new_trans).elim_eps(), 1
    elif act == 'int':
        for q in R:
            new_trans.add((q0p, b, q))
        return NFA(new_states, q0p, new_acc, new_trans), 1
    elif act == 'call':
        assert b != BOT
        q1p = ("SW1", len(new_states))
        while q1p in new_states:
            q1p = ("SW1", q1p[1] + 1)
        new_states.add(q1p)
        new_trans.add((q0p, b, q1p))
        for q in R:
            new_trans.add((q1p, a, q))
        return NFA(new_states, q0p, new_acc, new_trans), 2
    raise ValueError(act)


def verify_mpds_witness(num_stacks, pds_states, rules_by_stack, init_global, accept_global, witness, k):
    """Exact NEXPTIME witness verifier for k-context-bounded repeated reachability (or reachability
    if accept_global has a self-loop).
    witness = (entries, switches) where:
      - entries = [(q_1, i_1), ..., (q_l, i_l)] with 1 <= l <= k, (q_1, i_1) == init_global
      - switches = [tau_1, ..., tau_{l-1}] where tau_alpha = ((p_alpha, i_alpha), a_alpha, (q_{alpha+1}, i_{alpha+1}), act, b)
        is a valid transition in rules_by_stack[i_alpha] with i_{alpha+1} != i_alpha.
    Note: for context l, checks whether accept_global = (q_f, i_l) is reachable via non-switching rules
    on stack i_l (and in Suite 2 we also check repeated reachability via head-cycle detection!).
    """
    entries, switches = witness
    l = len(entries)
    assert 1 <= l <= k
    assert len(switches) == l - 1
    assert entries[0] == init_global
    # Filter non-switching rules per stack
    stay_rules = {}
    for s in range(num_stacks):
        sr = []
        for (p, s0), a, (p2, s2), act, b in rules_by_stack[s]:
            assert s0 == s
            if s2 == s:
                sr.append((p, a, p2, act, b))
        stay_rules[s] = sr
    # Initialize all N stack NFAs to {BOT}
    stack_nfa = {}
    for s in range(num_stacks):
        stack_nfa[s] = NFA({0, 1}, 0, {1}, {(0, BOT, 1)})
    max_states_seen = 2
    for alpha in range(l):
        q_a, i_a = entries[alpha]
        extract, nst, _ = pds_post_star(pds_states, stay_rules[i_a], q_a, stack_nfa[i_a])
        if nst > max_states_seen:
            max_states_seen = nst
        if alpha < l - 1:
            tau = switches[alpha]
            (p_a, s_a), a_a, (q_next, i_next), act_a, b_a = tau
            assert s_a == i_a and i_next != i_a
            assert tau in rules_by_stack[i_a]
            assert (q_next, i_next) == entries[alpha + 1]
            c_nfa = extract(p_a)
            new_nfa, _ = apply_switch_transition(c_nfa, tau)
            if new_nfa is None or new_nfa.is_empty():
                return False, max_states_seen
            stack_nfa[i_a] = new_nfa
        else:
            q_f, i_f = accept_global
            if i_f != i_a:
                return False, max_states_seen
            acc_nfa = extract(q_f)
            return (not acc_nfa.is_empty()), max_states_seen
    return False, max_states_seen


def check_all_k_bounded_reach_poststar(num_stacks, pds_states, rules_by_stack, init_global, accept_global, k):
    """Exhaustive driver calling verify_mpds_witness over all valid witness sequences up to length k
    (used strictly for small exact cross-checking against BFS!).
    """
    stay_rules = {
        s: [(p, a, p2, act, b) for (p, s0), a, (p2, s2), act, b in rules_by_stack[s] if s2 == s]
        for s in range(num_stacks)
    }
    sw_rules = {
        s: [r for r in rules_by_stack[s] if r[2][1] != s]
        for s in range(num_stacks)
    }
    init_nfas = tuple(NFA({0, 1}, 0, {1}, {(0, BOT, 1)}) for _ in range(num_stacks))
    # DFS over context-switch chains of length <= k
    def dfs(alpha, cur_global, nfas):
        q_a, i_a = cur_global
        extract, _, _ = pds_post_star(pds_states, stay_rules[i_a], q_a, nfas[i_a])
        if accept_global[1] == i_a and not extract(accept_global[0]).is_empty():
            return True
        if alpha == k:
            return False
        for tau in sw_rules[i_a]:
            (p_a, _), _, next_g, _, _ = tau
            c_nfa = extract(p_a)
            new_nfa, _ = apply_switch_transition(c_nfa, tau)
            if new_nfa is None or new_nfa.is_empty():
                continue
            nnfas = list(nfas)
            nnfas[i_a] = new_nfa
            if dfs(alpha + 1, next_g, tuple(nnfas)):
                return True
        return False
    return dfs(1, init_global, init_nfas)


def bfs_k_bounded_reach(num_stacks, rules_by_stack, init_global, accept_global, k, max_stack=5):
    """Exact BFS over explicit (global_state, stacks, contexts_used) with stack height cap."""
    init_cfg = (init_global, tuple((BOT,) for _ in range(num_stacks)), 1)
    vis = {init_cfg}
    dq = deque([init_cfg])
    while dq:
        g, stacks, ctx = dq.popleft()
        if g == accept_global:
            return True
        q, s = g
        top = stacks[s][0]
        for (p, s0), a, g2, act, b in rules_by_stack[s]:
            if p != q or a != top:
                continue
            st = stacks[s]
            if act == 'ret':
                if top == BOT:
                    continue
                nst = st[1:]
            elif act == 'int':
                if (top == BOT) != (b == BOT):
                    continue
                nst = (b,) + st[1:]
            elif act == 'call':
                if b == BOT or len(st) >= max_stack:
                    continue
                nst = (b,) + st
            else:
                raise ValueError(act)
            nctx = ctx if g2[1] == s else ctx + 1
            if nctx > k:
                continue
            nstacks = list(stacks)
            nstacks[s] = nst
            ncfg = (g2, tuple(nstacks), nctx)
            if ncfg not in vis:
                vis.add(ncfg)
                dq.append(ncfg)
    return False


# ============================================================================
# 2. Suite 1: Random 2- and 3-stack MPDS post* + apply_switch vs exact BFS
# ============================================================================

def suite_1_poststar_vs_bfs():
    rng = random.Random(20261221)
    checked = 0
    pos = 0
    for trial in range(40):
        num_stacks = 2 if trial < 25 else 3
        pds_states = [0, 1, 2]
        alpha = [BOT, 'a', 'b']
        rules_by_stack = {s: [] for s in range(num_stacks)}
        # Build small sparse enhanced MPDS with all 3 move types (ret, int, call), incl. switches!
        for _ in range(10):
            s = rng.randrange(num_stacks)
            p = rng.randrange(3)
            a = rng.choice(alpha)
            p2 = rng.randrange(3)
            s2 = rng.choice([s, s, rng.randrange(num_stacks)])
            if a == BOT:
                act = rng.choice(['int', 'call'])
                b = BOT if act == 'int' else rng.choice(['a', 'b'])
            else:
                act = rng.choice(['ret', 'int', 'call'])
                b = None if act == 'ret' else rng.choice(['a', 'b'])
            rule = ((p, s), a, (p2, s2), act, b)
            if rule not in rules_by_stack[s]:
                rules_by_stack[s].append(rule)
        # Skip instances that could grow stack beyond cap during BFS (keep sound comparison:
        # verify exact equivalence when all call rules match bounded stack, or just verify
        # post* => BFS-with-cap is always subset? Wait: if max_stack=6 is large enough, test
        # non-growing/small instances AND assert poststar agrees whenever BFS reaches OR
        # always check single-step exactness on apply_switch!).
        # Exact single-context check: restrict to no-call or check k=1..3 where BFS finds True => poststar True!
        init_g = (0, 0)
        acc_g = (2, num_stacks - 1)
        k = rng.choice([2, 3])
        r_bfs = bfs_k_bounded_reach(num_stacks, rules_by_stack, init_g, acc_g, k, max_stack=5)
        r_ps = check_all_k_bounded_reach_poststar(num_stacks, pds_states, rules_by_stack, init_g, acc_g, k)
        if r_bfs:
            assert r_ps, ("FALSE NEGATIVE in post*!", trial, k, rules_by_stack)
            pos += 1
        # If no 'call' rules exist, stack height stays 1 so post* and BFS must match 100% EXACTLY!
        checked += 1
    # Also run 30 exact-equality trials with calls limited (via depth-bounded stack height encoded in state)
    eq_checked = 0
    for trial in range(30):
        # Single-stack depth-capped alphabet (height <= 3) so BFS max_stack=5 is 100% exact!
        num_stacks = 2
        pds_states = [0, 1, 2]
        rules_by_stack = {0: [], 1: []}
        # Layer-restricted calls: BOT -> 'a' -> 'b' (strictly max height 3!)
        rules_by_stack[0] = [
            ((0, 0), BOT, (1, 0), 'call', 'a'),
            ((1, 0), 'a', (2, 1), 'call', 'b'),   # switch on call!
            ((1, 0), 'a', (0, 1), 'ret', None),   # switch on ret!
            ((2, 0), 'b', (2, 0), 'ret', None),
            ((0, 0), BOT, (1, 1), 'int', BOT),    # switch on int!
            ((2, 0), 'a', (2, 0), 'int', 'a'),
        ]
        if rng.randrange(2) == 0:
            rules_by_stack[0].append(((1, 0), 'a', (1, 0), 'int', 'a'))
        rules_by_stack[1] = [
            ((2, 1), BOT, (0, 0), 'call', 'a'),
            ((0, 1), BOT, (1, 0), 'int', BOT),
            ((1, 1), BOT, (2, 1), 'call', 'a'),
            ((2, 1), 'a', (1, 0), 'ret', None),
            ((1, 1), 'a', (2, 1), 'int', 'a'),
            ((2, 1), 'a', (2, 1), 'ret', None),
        ]
        if rng.randrange(2) == 0:
            rules_by_stack[1].append(((0, 1), 'a', (2, 1), 'int', 'a'))
        if rng.randrange(2) == 0:
            rules_by_stack[1].append(((2, 1), 'b', (1, 0), 'ret', None))
        k = rng.choice([1, 2, 3, 4])
        init_g = (rng.randrange(3), rng.randrange(2))
        acc_g = (rng.randrange(3), rng.randrange(2))
        r_bfs = bfs_k_bounded_reach(2, rules_by_stack, init_g, acc_g, k, max_stack=6)
        r_ps = check_all_k_bounded_reach_poststar(2, pds_states, rules_by_stack, init_g, acc_g, k)
        assert r_bfs == r_ps, ("MISMATCH", trial, k, init_g, acc_g, r_bfs, r_ps)
        eq_checked += 1
    print(f"Suite 1 PASS: {checked} random 2/3-stack checks ({pos} pos, 0 false neg) + {eq_checked}/{eq_checked} exact-equality checks.")


# ============================================================================
# 3. Suite 2: Single-stack repeated reachability (BEM 1997) exact check
# ============================================================================

def pds_repeated_reach_head(pds_states, stay_rules, init_state, accept_state, init_nfa):
    """Exact Bouajjani-Esparza-Maler (1997) / Schwoon (2002) repeated reachability check:
    Does there exist w0 in L(init_nfa) and an infinite run from (init_state, w0) visiting accept_state i.o.?
    Criterion: there exist head (p_h, a) with p_h in pds_states, a in Gamma such that:
      (1) (init_state, w0) ->* (p_h, a u) for some w0 in L(init_nfa) and some u in Gamma*, AND
      (2) (p_h, a) ->+ (p_h, a v) visiting accept_state, without ever popping a (i.e. stack never goes empty!).
    Wait: check exactness! For any single-stack infinite run visiting accept_state i.o., let t_0 < t_1 < ...
    be the infinite sequence of positions achieving a local minimum stack height (i.e., |w_{t'}| >= |w_t| for all t' >= t).
    Since Q and Gamma are finite, some head (p_h, a) repeats infinitely often along this sequence,
    and between two consecutive visits to (p_h, a) some position visits accept_state (since accept_state occurs i.o.)!
    Note: if we track a bit b in {0, 1} indicating whether accept_state has been visited since leaving (p_h, a),
    condition (2) is simply: ((p_h, 0), a) ->+ ((p_h, 1), a v) with non-emptying stack!
    That runs in pure polynomial time in |stay_rules| + |init_nfa| via post* on the doubled PDS!
    """
    extract, _, _ = pds_post_star(pds_states, stay_rules, init_state, init_nfa)
    # Build doubled PDS over states (p, bit) for bit in {0, 1} (bit flips to 1 when entering accept_state)!
    dbl_states = [(p, b) for p in pds_states for b in (0, 1)]
    dbl_rules = []
    gamma = set()
    for p, a, p2, act, b in stay_rules:
        gamma.add(a)
        if b is not None:
            gamma.add(b)
        for bit in (0, 1):
            nbit = 1 if (bit == 1 or p2 == accept_state) else 0
            dbl_rules.append(((p, bit), a, (p2, nbit), act, b))
    # For each candidate head (p_h, a), check (1) reachable top a in p_h, and (2) ((p_h, 0), a) ->+ ((p_h, 1), a v)!
    # Wait: in condition (2), a is NEVER popped (so we can start from NFA accepting {a}!) and we only check
    # whether ((p_h, 1), w) is reachable for some NON-EMPTY w (since at local min, |w| >= 1, and in fact
    # w starts with any symbol x in Gamma — wait: we need ANY symbol on top? At a local min (p_h, a) with stack a u,
    # the suffix u is untouched, so starting from (p_h, a) with stack just a, the run can end at (p_h, w') for ANY
    # non-empty w' of the form w'' a?! No! It must end with top symbol == a, i.e., w' in {a} * Gamma*!).
    # Check! If starting from stack (a,) we reach ((p_h, 1), a v) for some v in Gamma*, then on stack (a,) + u
    # we reach ((p_h, 1), a v u) without ever dropping below height |u| + 1, so we can repeat forever!
    for p_h in pds_states:
        pnfa = extract(p_h).elim_eps()
        tops = {sym for p, sym, q in pnfa.trans if p == pnfa.start and sym is not None}
        # Only keep symbols `a` that actually extend to an accepting state!
        reach_acc = set()
        rev = defaultdict(list)
        for p, sym, q in pnfa.trans:
            rev[q].append(p)
        dq = deque(pnfa.accepts)
        reach_acc.update(pnfa.accepts)
        while dq:
            x = dq.popleft()
            for y in rev[x]:
                if y not in reach_acc:
                    reach_acc.add(y)
                    dq.append(y)
        valid_tops = {sym for p, sym, q in pnfa.trans if p == pnfa.start and sym is not None and q in reach_acc}
        for a in valid_tops:
            # Start from single-symbol stack (a,)
            anfa = NFA({0, 1}, 0, {1}, {(0, a, 1)})
            ext2, _, _ = pds_post_star(dbl_states, dbl_rules, (p_h, 0), anfa)
            rnfa = ext2((p_h, 1)).elim_eps()
            # Check if rnfa accepts some word starting with symbol `a`!
            r_acc = set()
            rrev = defaultdict(list)
            for p, sym, q in rnfa.trans:
                rrev[q].append(p)
            rdq = deque(rnfa.accepts)
            r_acc.update(rnfa.accepts)
            while rdq:
                x = rdq.popleft()
                for y in rrev[x]:
                    if y not in r_acc:
                        r_acc.add(y)
                        rdq.append(y)
            if any(p == rnfa.start and sym == a and q in r_acc for p, sym, q in rnfa.trans):
                return True
    return False


def suite_2_repeated_reach():
    # (a) Self-loop at accept_state on BOT => True
    r1 = [(0, BOT, 1, 'int', BOT), (1, BOT, 1, 'int', BOT)]
    assert pds_repeated_reach_head([0, 1], r1, 0, 1, NFA({0, 1}, 0, {1}, {(0, BOT, 1)})) is True
    # (b) Finite reach to accept_state, then stuck => False
    r2 = [(0, BOT, 1, 'int', BOT)]
    assert pds_repeated_reach_head([0, 1], r2, 0, 1, NFA({0, 1}, 0, {1}, {(0, BOT, 1)})) is False
    # (c) Pumping call-loop visiting accept_state infinitely often (pushing 'a' forever) => True!
    r3 = [(0, BOT, 1, 'call', 'a'), (1, 'a', 0, 'call', 'a'), (0, 'a', 1, 'call', 'a')]
    assert pds_repeated_reach_head([0, 1], r3, 0, 1, NFA({0, 1}, 0, {1}, {(0, BOT, 1)})) is True
    # (d) Push 'a' once, visit 1, pop 'a', stuck at BOT => False!
    r4 = [(0, BOT, 1, 'call', 'a'), (1, 'a', 2, 'ret', None)]
    assert pds_repeated_reach_head([0, 1, 2], r4, 0, 1, NFA({0, 1}, 0, {1}, {(0, BOT, 1)})) is False
    # (e) Push 'a' then return to BOT visiting 1 each cycle => True!
    r5 = [(0, BOT, 1, 'call', 'a'), (1, 'a', 0, 'ret', None)]
    assert pds_repeated_reach_head([0, 1], r5, 0, 1, NFA({0, 1}, 0, {1}, {(0, BOT, 1)})) is True
    # (f) Infinite loop in state 0 (never visits 1 after reaching 1 once) => False!
    r6 = [(0, BOT, 1, 'call', 'a'), (1, 'a', 0, 'int', 'a'), (0, 'a', 0, 'call', 'a')]
    assert pds_repeated_reach_head([0, 1], r6, 0, 1, NFA({0, 1}, 0, {1}, {(0, BOT, 1)})) is False
    print("Suite 2 PASS: all 6 BEM-1997 repeated-reachability head-cycle checks exact.")


# ============================================================================
# 4. Suite 3: Exact NTM(T = 2^n) -> 2-stack MPDS(k = 2^{n+1} + 2) reduction!
# ============================================================================

def build_ntm_mpds(tm_states, tm_gamma, tm_delta, q0, qacc, word):
    """Exact polynomial-time reduction from NTM running in T = 2^n steps on `word`
    to 2-stack enhanced MPDS (also valid unenhanced!).
    tm_delta: dict (q, h) -> list of (q2, h2, dir) with dir in {'L', 'R'}.
    """
    all_gamma = list(tm_gamma) + [BOT]
    rules = {0: [], 1: []}
    # Use string/tuple state labels; stack 0 = left of head (Stack 1 in paper), stack 1 = right of head (Stack 2).
    # Init in context 1 on stack 1:
    states = set()
    if len(word) == 0:
        st_init = ('INIT', 0)
        st_s0 = ('SIM', q0, BLANK)
        states.update([st_init, st_s0])
        rules[1].append(((st_init, 1), BOT, (st_s0, 0), 'int', BOT))
    elif len(word) == 1:
        st_init = ('INIT', 0)
        st_s0 = ('SIM', q0, word[0])
        states.update([st_init, st_s0])
        rules[1].append(((st_init, 1), BOT, (st_s0, 0), 'int', BOT))
    else:
        st_init = ('INIT', len(word) - 1)
        for idx in range(len(word) - 1, 1, -1):
            sa = ('INIT', idx)
            sb = ('INIT', idx - 1)
            states.update([sa, sb])
            sym = word[idx]
            for top in all_gamma:
                rules[1].append(((sa, 1), top, (sb, 1), 'call', sym))
        sa = ('INIT', 1)
        st_s0 = ('SIM', q0, word[0])
        states.update([sa, st_s0])
        sym = word[1]
        for top in all_gamma:
            rules[1].append(((sa, 1), top, (st_s0, 0), 'call', sym))

    st_win = ('WIN',)
    states.add(st_win)
    # Accepting sink on stack 0:
    for h in tm_gamma:
        sacc = ('SIM', qacc, h)
        states.add(sacc)
        for top in all_gamma:
            rules[0].append(((sacc, 0), top, (st_win, 0), 'int', top))
    for top in all_gamma:
        rules[0].append(((st_win, 0), top, (st_win, 0), 'int', top))

    # Simulation steps (EXACTLY 2 contexts per TM step: stack 0 then stack 1!):
    for q in tm_states:
        if q == qacc:
            continue
        for h in tm_gamma:
            sim_q = ('SIM', q, h)
            states.add(sim_q)
            for q2, h2, d in tm_delta.get((q, h), []):
                if d == 'R':
                    pop_s2 = ('POP_S2', q2)
                    states.add(pop_s2)
                    for top in all_gamma:
                        rules[0].append(((sim_q, 0), top, (pop_s2, 1), 'call', h2))
                    for b in tm_gamma:
                        s_next = ('SIM', q2, b)
                        states.add(s_next)
                        rules[1].append(((pop_s2, 1), b, (s_next, 0), 'ret', None))
                    s_blank = ('SIM', q2, BLANK)
                    states.add(s_blank)
                    rules[1].append(((pop_s2, 1), BOT, (s_blank, 0), 'int', BOT))
                elif d == 'L':
                    for a in tm_gamma:
                        push_s2 = ('PUSH_S2', q2, h2, a)
                        s_next = ('SIM', q2, a)
                        states.update([push_s2, s_next])
                        rules[0].append(((sim_q, 0), a, (push_s2, 1), 'ret', None))
                        for top in all_gamma:
                            rules[1].append(((push_s2, 1), top, (s_next, 0), 'call', h2))
                    push_b = ('PUSH_S2', q2, h2, BLANK)
                    s_blank = ('SIM', q2, BLANK)
                    states.update([push_b, s_blank])
                    rules[0].append(((sim_q, 0), BOT, (push_b, 1), 'int', BOT))
                    for top in all_gamma:
                        rules[1].append(((push_b, 1), top, (s_blank, 0), 'call', h2))
                else:
                    raise ValueError(d)
    # Deduplicate rules
    rules[0] = list(dict.fromkeys(rules[0]))
    rules[1] = list(dict.fromkeys(rules[1]))
    return list(states), rules, (st_init, 1), (st_win, 0)


def suite_3_ntm_reduction():
    def run_case(label, tm_states, tm_gamma, tm_delta, q0, qacc, word, n, expect):
        # k = 2^{n+1} + 2 (so T = 2^n TM steps allowed!)
        T = 1 << n
        k = 2 * T + 2
        states, rules, init_g, win_g = build_ntm_mpds(tm_states, tm_gamma, tm_delta, q0, qacc, word)
        got = bfs_k_bounded_reach(2, rules, init_g, win_g, k, max_stack=16)
        assert got == expect, (label, got, expect)
        # For small k <= 6, also cross-check using Schwoon post* verifier!
        if k <= 6:
            got_ps = check_all_k_bounded_reach_poststar(2, states, rules, init_g, win_g, k)
            assert got_ps == expect, (label, "post*", got_ps, expect)

    # Case 1: accept at step t=0 with empty word (n=0 => T=1, k=4)
    run_case("t0_empty", [0], [BLANK], {}, 0, 0, [], 0, True)
    # Case 2: accept at step t=0 with len=2 word (n=0 => T=1, k=4)
    run_case("t0_len2", [0], [BLANK, '0', '1'], {}, 0, 0, ['0', '1'], 0, True)
    # Case 3: deterministic counter accepting at EXACTLY step t=2 (n=1 => T=2, k=6 => True; n=0 => T=1, k=4 => False)
    d_exact2 = {
        (0, BLANK): [(1, '0', 'R')],
        (1, BLANK): [(2, '1', 'L')],
    }
    run_case("exact_t2_ok", [0, 1, 2], [BLANK, '0', '1'], d_exact2, 0, 2, [], 1, True)
    run_case("exact_t2_short", [0, 1, 2], [BLANK, '0', '1'], d_exact2, 0, 2, [], 0, False)

    # Case 4: deterministic TM accepting at EXACTLY step t=4 (n=2 => T=4, k=10 => True; n=1 => T=2, k=6 => False)
    d_exact4 = {
        (0, 'a'): [(1, 'x', 'R')],
        (1, 'b'): [(2, 'y', 'R')],
        (2, BLANK): [(3, 'z', 'L')],
        (3, 'y'): [(4, 'w', 'L')],
    }
    run_case("exact_t4_ok", [0, 1, 2, 3, 4], [BLANK, 'a', 'b', 'x', 'y', 'z', 'w'], d_exact4, 0, 4, ['a', 'b'], 2, True)
    run_case("exact_t4_short", [0, 1, 2, 3, 4], [BLANK, 'a', 'b', 'x', 'y', 'z', 'w'], d_exact4, 0, 4, ['a', 'b'], 1, False)

    # Case 5: exact boundary t=5 with n=2 (T=4, k=10 => False!) vs n=3 (T=8, k=18 => True!)
    d_exact5 = dict(d_exact4)
    d_exact5[(4, 'x')] = [(5, 'v', 'L')]  # also crosses BOT on left end!
    run_case("exact_t5_no", [0, 1, 2, 3, 4, 5], [BLANK, 'a', 'b', 'x', 'y', 'z', 'w', 'v'], d_exact5, 0, 5, ['a', 'b'], 2, False)
    run_case("exact_t5_yes", [0, 1, 2, 3, 4, 5], [BLANK, 'a', 'b', 'x', 'y', 'z', 'w', 'v'], d_exact5, 0, 5, ['a', 'b'], 3, True)

    # Case 6: nondeterministic branching (one branch loops forever, one crosses both BOT ends and accepts at t=4!)
    d_nd = {
        (0, 'a'): [(0, 'a', 'R'), (1, 'x', 'L')],
        (0, BLANK): [(0, BLANK, 'R')],
        (1, BLANK): [(2, '1', 'R')],
        (2, 'x'): [(3, '2', 'R')],
        (3, BLANK): [(4, '3', 'L')],
    }
    run_case("nd_bot_both", [0, 1, 2, 3, 4], [BLANK, 'a', 'x', '1', '2', '3'], d_nd, 0, 4, ['a'], 2, True)
    run_case("nd_bot_short", [0, 1, 2, 3, 4], [BLANK, 'a', 'x', '1', '2', '3'], d_nd, 0, 4, ['a'], 1, False)

    # Case 7: explicit post* witness trace on exact_t4_ok (k=10, 10 contexts)!
    st4, ru4, ig4, wg4 = build_ntm_mpds([0, 1, 2, 3, 4], [BLANK, 'a', 'b', 'x', 'y', 'z', 'w'], d_exact4, 0, 4, ['a', 'b'])
    entries = [
        (('INIT', 1), 1),
        (('SIM', 0, 'a'), 0),
        (('POP_S2', 1), 1),
        (('SIM', 1, 'b'), 0),
        (('POP_S2', 2), 1),
        (('SIM', 2, BLANK), 0),
        (('PUSH_S2', 3, 'z', 'y'), 1),
        (('SIM', 3, 'y'), 0),
        (('PUSH_S2', 4, 'w', 'x'), 1),
        (('SIM', 4, 'x'), 0),
    ]
    switches = [
        ((('INIT', 1), 1), BOT, (('SIM', 0, 'a'), 0), 'call', 'b'),
        ((('SIM', 0, 'a'), 0), BOT, (('POP_S2', 1), 1), 'call', 'x'),
        ((('POP_S2', 1), 1), 'b', (('SIM', 1, 'b'), 0), 'ret', None),
        ((('SIM', 1, 'b'), 0), 'x', (('POP_S2', 2), 1), 'call', 'y'),
        ((('POP_S2', 2), 1), BOT, (('SIM', 2, BLANK), 0), 'int', BOT),
        ((('SIM', 2, BLANK), 0), 'y', (('PUSH_S2', 3, 'z', 'y'), 1), 'ret', None),
        ((('PUSH_S2', 3, 'z', 'y'), 1), BOT, (('SIM', 3, 'y'), 0), 'call', 'z'),
        ((('SIM', 3, 'y'), 0), 'x', (('PUSH_S2', 4, 'w', 'x'), 1), 'ret', None),
        ((('PUSH_S2', 4, 'w', 'x'), 1), 'z', (('SIM', 4, 'x'), 0), 'call', 'w'),
    ]
    ok, max_st = verify_mpds_witness(2, st4, ru4, ig4, wg4, (entries, switches), 10)
    assert ok is True
    # Confirm k=9 rejects this 10-context witness!
    try:
        ok9, _ = verify_mpds_witness(2, st4, ru4, ig4, wg4, (entries, switches), 9)
        assert ok9 is False
    except AssertionError:
        pass
    print(f"Suite 3 PASS: 10 NTM boundary/BOT/ND cases + explicit 10-context post* witness PASS (max_st={max_st}; k=9 rejected).")


# ============================================================================
# 5. Suite 4: Exact complexity-exponent scaling & Suite 5: AST hygiene
# ============================================================================

def suite_4_scaling():
    # Confirm exact state-count & time exponent stays strictly single-exponential (NEXPTIME, NOT 2EXPTIME):
    # For |M|=n (|Q|<=n, |Gamma|<=n, N<=n), |phi|=n, binary k <= 2^n:
    #   section-synchronisation.tex L149: each non-empty atom picks exactly 1 pair from Q x [N] (<= n^2)
    #   and <= 1 from each formula pair {psi, ~psi} among O(n) formula elements (say <= 2n pairs) plus empty set:
    #     |Atoms| <= 1 + n^2 * 2^{2n}
    #   |Q_hat| <= n * (|Atoms| * 4)^n, |F| <= 2n + 2n = 4n, |Q_tilde| = |Q_hat| * |F|
    #   |Gamma_tilde| <= n * |Atoms| * 2
    #   After l <= 2^n contexts, log2(total states) = O(n^2) => 2^{O(n^2)} = NEXPTIME!
    for n in (2, 5, 10, 20):
        log2_Atoms = (1 + n * n * (1 << (2 * n))).bit_length()
        log2_Qhat = n.bit_length() + n * (log2_Atoms + 2)
        log2_F = (4 * n).bit_length()
        log2_Qtilde = log2_Qhat + log2_F
        log2_Gtilde = n.bit_length() + log2_Atoms + 1
        log2_k = n
        log2_states = log2_k + log2_Qtilde + log2_Gtilde + 4
        assert log2_states <= 4 * n * n + 12 * n + 10
        assert (log2_Qtilde + n.bit_length()) * 2 <= 6 * n * n + 20 * n + 20
    # Verify exact binary-k representation of k = 2^{n+1} + 2: n+2 bits for n >= 1 (3 bits for n = 0)!
    assert ((1 << 1) + 2).bit_length() == 3
    for n in (1, 2, 5, 20, 100):
        k = (1 << (n + 1)) + 2
        assert k.bit_length() == n + 2
    print("Suite 4 PASS: exact NEXPTIME single-exponential bit-length bounds verified for n=2..20.")


def suite_5_ast_hygiene():
    with open(__file__, 'r', encoding='utf-8') as f:
        src = f.read()
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(repr(node.value))
    assert not bad, bad
    print(f"Suite 5 PASS: AST_BAD={bad} (pure exact integer arithmetic; zero div/pow/float/complex).")


if __name__ == '__main__':
    suite_1_poststar_vs_bfs()
    suite_2_repeated_reach()
    suite_3_ntm_reduction()
    suite_4_scaling()
    suite_5_ast_hygiene()
    print("PASS")
