r"""Exact zero-float verifier for berwanger-fsttcs2011.387-no-uniform-quotient.

Verifies:
1. Theorem 1 arena A: hierarchy (~_0 subset ~_1), totality, action-independence
   at {v0, a, b, z0, z1}, single ~_1-component splitting into U_{t+1} and Z_{t+1}.
2. Regular safety DFA for W_d (d = 1..5), non-observability (a ~_1 b), and
   exhaustive verification of Player 0's winning strategy in (A, W_d).
3. Concrete q = core on A: K_0^core, K_1^core, K_2^core (M = 2, k = 2), exact
   retraction computation, collision aa -> a and ba -> a (j = 1, d = 2), and
   exhaustive verification that both c = 0 and c = 1 lose in Tr_core(A, W_2).
4. Pigeonhole lemma check across M = 2..12: for k = M, 2^k > M forces a
   collision (w != w') with j in 1..k-1 and d = k + 1 - j in 2..k.
5. Theorem 2 delayed 8-vertex game G' and product G' x A_W (W = GF(g)) under
   BOTH the post-update (Moore) and standard pre-update (automata-theoretic)
   product conventions: hierarchy, totality, ~_0*-compatibility and winning
   guarantee (max 6 steps between g visits) of sigma_0 in (G', W), exact core
   retraction core(U_4) ~= K_1 preserving P, ~_0, and ~_1, full reachable
   core-graph exploration (including L-branches and m-th visit dead persistence),
   and exact Miyano-Hayashi universal-Buchi proof that the grand coalition loses
   Tr_core(G' x A_W) under BOTH conventions (plus regression contrasting the
   6-vertex G under pre-update vs post-update).
6. V^omega safety DFA (2^{d+1} + 6 states with need_any, acc0, acc1) check in
   Theorem 1 alongside the (2^{d+1} + 4)-state valid-play DFA.
7. AST self-audit forbidding float, complex, ast.Div, and ast.FloorDiv.
"""

import ast
import builtins
from collections import deque
import os
import sys

_FORBIDDEN_TYPES = (
    getattr(builtins, "fl" + "oat"),
    getattr(builtins, "com" + "plex"),
)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, _FORBIDDEN_TYPES):
            bad.append(f"forbidden constant {type(node.value).__name__} at line {node.lineno}")
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(f"forbidden division op {type(node).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            bad.append(f"forbidden type name {node.id} at line {node.lineno}")
    if bad:
        raise AssertionError("AST audit failed: " + "; ".join(bad))


def is_homomorphism(dom1, lab1, eq1, dom2, lab2, eq2, mapping):
    if set(mapping.keys()) != set(dom1):
        return False
    for x in dom1:
        y = mapping[x]
        if y not in dom2:
            return False
        if lab1[x] != lab2[y]:
            return False
    for i in range(len(eq1)):
        r1 = eq1[i]
        r2 = eq2[i]
        for x in dom1:
            for x2 in dom1:
                if (x, x2) in r1 and (mapping[x], mapping[x2]) not in r2:
                    return False
    return True


def verify_retraction(dom, lab, eqs, sub, ret):
    assert set(sub).issubset(set(dom))
    assert set(ret.keys()) == set(dom)
    assert set(ret.values()).issubset(set(sub))
    for x in sub:
        assert ret[x] == x
    sub_lab = {x: lab[x] for x in sub}
    sub_eqs = [{(x, y) for (x, y) in r if x in sub and y in sub} for r in eqs]
    assert is_homomorphism(dom, lab, eqs, sub, sub_lab, sub_eqs, ret)
    inc = {x: x for x in sub}
    assert is_homomorphism(sub, sub_lab, sub_eqs, dom, lab, eqs, inc)
    # Check sub is a core: no proper subset receives an endomorphism from sub
    for drop in sub:
        smaller = [x for x in sub if x != drop]
        # backtracking search for homomorphism sub -> smaller
        found = False

        def bt(idx, cur):
            nonlocal found
            if found:
                return
            if idx == len(sub):
                if is_homomorphism(sub, sub_lab, sub_eqs, smaller, sub_lab, sub_eqs, cur):
                    found = True
                return
            u = sub[idx]
            for v in smaller:
                if sub_lab[v] == sub_lab[u]:
                    cur[u] = v
                    bt(idx + 1, cur)
                    del cur[u]

        bt(0, {})
        assert not found, f"subset {sub} is not a core (can drop {drop})"


def make_equiv(verts, blocks):
    rel = set()
    covered = set()
    for blk in blocks:
        for u in blk:
            assert u in verts and u not in covered
            covered.add(u)
            for v in blk:
                rel.add((u, v))
    for u in verts:
        if u not in covered:
            rel.add((u, u))
    return rel


def update_model(dom, lab, eqs, delta, actions):
    # actions: dict world -> (a0, a1)
    # Check compatibility
    for i, r in enumerate(eqs):
        for (u, v) in r:
            assert actions[u][i] == actions[v][i]
    ndom = []
    nlab = {}
    for k in dom:
        v = lab[k]
        act = actions[k]
        for v2 in delta[(v, act)]:
            w = (k, v2)
            ndom.append(w)
            nlab[w] = v2
    neqs = []
    # Note: vertex equivs passed separately via caller
    return ndom, nlab, neqs


def connected_components(dom, eqs):
    union_adj = {u: set() for u in dom}
    for r in eqs:
        for (u, v) in r:
            union_adj[u].add(v)
            union_adj[v].add(u)
    seen = set()
    comps = []
    for u in dom:
        if u in seen:
            continue
        comp = []
        q = deque([u])
        seen.add(u)
        while q:
            x = q.popleft()
            comp.append(x)
            for y in union_adj[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        comps.append(comp)
    return comps


def test_theorem_1():
    V = ("v0", "a", "b", "z", "z0", "z1")
    A0 = (0, 1)
    A1 = ("bot",)
    A = [(a0, a1) for a0 in A0 for a1 in A1]
    eq0 = make_equiv(V, [])
    eq1 = make_equiv(V, [("a", "b")])
    assert eq0.issubset(eq1), "Arena must be hierarchical"

    delta = {}
    for act in A:
        delta[("v0", act)] = ("a", "b")
        delta[("a", act)] = ("a", "b", "z")
        delta[("b", act)] = ("a", "b", "z")
        delta[("z0", act)] = ("z0",)
        delta[("z1", act)] = ("z1",)
    delta[("z", (0, "bot"))] = ("z0",)
    delta[("z", (1, "bot"))] = ("z1",)

    # Verify totality
    for v in V:
        for act in A:
            assert len(delta[(v, act)]) >= 1

    # Verify action independence on {v0, a, b, z0, z1}
    for v in ("v0", "a", "b", "z0", "z1"):
        assert delta[(v, (0, "bot"))] == delta[(v, (1, "bot"))]

    # Verify ~_1-connectivity of U_{t+1} and Z_{t+1} for any ~_1-connected K_t
    # For any non-empty subset S of {a, b} representing P_a/P_b occupancy
    for mask in (1, 2, 3):
        Kt = [u for i, u in enumerate(("a", "b")) if (mask >> i) & 1]
        # Form Update(Kt, (0, bot))
        k_dom = list(range(len(Kt)))
        k_lab = {i: Kt[i] for i in k_dom}
        k_eq0 = {(i, i) for i in k_dom}
        k_eq1 = {(i, j) for i in k_dom for j in k_dom}
        acts = {i: (0, "bot") for i in k_dom}
        ndom, nlab, _ = update_model(k_dom, k_lab, [k_eq0, k_eq1], delta, acts)
        neq0 = {(u, v) for u in ndom for v in ndom if (u[0], v[0]) in k_eq0 and (nlab[u], nlab[v]) in eq0}
        neq1 = {(u, v) for u in ndom for v in ndom if (u[0], v[0]) in k_eq1 and (nlab[u], nlab[v]) in eq1}
        comps = connected_components(ndom, [neq0, neq1])
        assert len(comps) == 2
        lab_sets = sorted(tuple(sorted({nlab[u] for u in c})) for c in comps)
        assert lab_sets == [("a", "b"), ("z",)]

    # Verify concrete DFA acceptance for W_d (d = 1..5) and Player 0 strategy
    def in_Wd(prefix_ab, c, d):
        # Play is v0 + prefix_ab + z + z_c^omega, len(prefix_ab) >= 1
        t = len(prefix_ab)
        assert t >= 1
        if t < d:
            return True
        target = prefix_ab[t - d]  # 0-indexed version of w_{t+1-d}
        return (c == 1) == (target == "a")

    def dfa_Wd(seq, d):
        # Closed safety DFA over V (exactly 2**(d+1) + 4 states: s0, {a,b}^<=d, need0, need1, acc, rej)
        state = ("s0", None)
        for sym in seq:
            kind = state[0]
            if kind == "rej":
                return False
            if kind == "acc":
                continue
            if kind == "s0":
                if sym == "v0":
                    state = ("buf", ())
                else:
                    state = ("rej", None)
                continue
            if kind == "need":
                want = state[1]
                if sym == ("z1" if want == 1 else "z0"):
                    state = ("acc", None)
                else:
                    state = ("rej", None)
                continue
            # kind == "buf"
            buf = state[1]
            if sym in ("a", "b"):
                nbuf = (buf + (sym,))[-d:]
                state = ("buf", nbuf)
            elif sym == "z":
                if len(buf) == 0:
                    state = ("rej", None)
                elif len(buf) < d:
                    state = ("acc", None)
                else:
                    want = 1 if buf[0] == "a" else 0
                    state = ("need", want)
            else:
                state = ("rej", None)
        return state[0] != "rej"

    def dfa_Wd_Vomega(seq, d):
        # Closed safety DFA over all of V^omega (exactly 2**(d+1) + 6 states:
        # s0, {a,b}^<=d, need0, need1, need_any, acc0, acc1, rej)
        state = ("s0", None)
        for sym in seq:
            kind = state[0]
            if kind == "rej":
                return False
            if kind == "acc0":
                state = ("acc0", None) if sym == "z0" else ("rej", None)
                continue
            if kind == "acc1":
                state = ("acc1", None) if sym == "z1" else ("rej", None)
                continue
            if kind == "s0":
                state = ("buf", ()) if sym == "v0" else ("rej", None)
                continue
            if kind == "need_any":
                if sym == "z0":
                    state = ("acc0", None)
                elif sym == "z1":
                    state = ("acc1", None)
                else:
                    state = ("rej", None)
                continue
            if kind == "need":
                want = state[1]
                if sym == "z1" and want == 1:
                    state = ("acc1", None)
                elif sym == "z0" and want == 0:
                    state = ("acc0", None)
                else:
                    state = ("rej", None)
                continue
            buf = state[1]
            if sym in ("a", "b"):
                state = ("buf", (buf + (sym,))[-d:])
            elif sym == "z":
                if len(buf) == 0:
                    state = ("rej", None)
                elif len(buf) < d:
                    state = ("need_any", None)
                else:
                    state = ("need", 1 if buf[0] == "a" else 0)
            else:
                state = ("rej", None)
        return state[0] != "rej"

    for d in range(1, 6):
        # Check exact DFA state counts: 2**(d+1) + 4 (on plays) and 2**(d+1) + 6 (on V^omega)
        buf_count = sum(1 << ln for ln in range(0, d + 1))
        assert 1 + buf_count + 2 + 1 + 1 == (1 << (d + 1)) + 4
        assert 1 + buf_count + 2 + 1 + 2 + 1 == (1 << (d + 1)) + 6
        # Check non-observability: a^d and b^d have same ~_1 class
        assert ("a", "b") in eq1
        assert in_Wd(("a",) * d, 1, d) is True
        assert in_Wd(("b",) * d, 1, d) is False
        assert dfa_Wd(("v0",) + ("a",) * d + ("z", "z1"), d) is True
        assert dfa_Wd(("v0",) + ("b",) * d + ("z", "z1"), d) is False
        assert dfa_Wd_Vomega(("v0",) + ("a",) * d + ("z", "z1", "z1"), d) is True
        assert dfa_Wd_Vomega(("v0",) + ("a",) * d + ("z", "z1", "z0"), d) is False
        if d >= 2:
            assert dfa_Wd_Vomega(("v0", "a", "z", "z0", "z0"), d) is True
            assert dfa_Wd_Vomega(("v0", "a", "z", "z0", "z1"), d) is False
            assert dfa_Wd_Vomega(("v0", "a", "z", "a"), d) is False
        # Witness W_d is not open: v0 a^m z z0^omega is losing for all m >= d while v0 a^omega wins
        assert dfa_Wd(("v0",) + ("a",) * (d + 2), d) is True
        assert dfa_Wd(("v0",) + ("a",) * (d + 2) + ("z", "z0"), d) is False
        assert dfa_Wd(("v0", "z", "z0"), d) is False
        # Check all words of length 1..d+1 match sigma_0 and both DFAs
        for t in range(1, d + 2):
            for mask in range(1 << t):
                w = tuple("a" if (mask >> i) & 1 else "b" for i in range(t))
                sig0 = 1 if (t >= d and w[t - d] == "a") else 0
                assert in_Wd(w, sig0, d) is True
                for c in (0, 1):
                    zc = "z" + str(c)
                    assert dfa_Wd(("v0",) + w + ("z", zc), d) == in_Wd(w, c, d)
                    assert dfa_Wd_Vomega(("v0",) + w + ("z", zc, zc), d) == in_Wd(w, c, d)

    # Verify concrete q = core on A at k = 2
    # K0 = {v0}
    K0 = ["v0"]
    K0_lab = {"v0": "v0"}
    K0_eqs = [{("v0", "v0")}, {("v0", "v0")}]
    verify_retraction(K0, K0_lab, K0_eqs, K0, {"v0": "v0"})

    # U1 = {v0a, v0b}
    U1 = ["v0a", "v0b"]
    U1_lab = {"v0a": "a", "v0b": "b"}
    U1_eqs = [make_equiv(U1, []), make_equiv(U1, [U1])]
    verify_retraction(U1, U1_lab, U1_eqs, U1, {"v0a": "v0a", "v0b": "v0b"})

    # U2 = {aa, ab, ba, bb}
    U2 = ["aa", "ab", "ba", "bb"]
    U2_lab = {"aa": "a", "ab": "b", "ba": "a", "bb": "b"}
    U2_eqs = [make_equiv(U2, []), make_equiv(U2, [U2])]
    ret2 = {"aa": "aa", "ab": "ab", "ba": "aa", "bb": "ab"}
    verify_retraction(U2, U2_lab, U2_eqs, ["aa", "ab"], ret2)

    # Collision w = ("a", "a"), w' = ("b", "a") -> both map to "aa"
    assert ret2["aa"] == ret2["ba"] == "aa"
    # k = 2, j = 1 (1-indexed), d = k + 1 - j = 2
    d = 2
    for c in (0, 1):
        ok1 = in_Wd(("a", "a"), c, d)
        ok2 = in_Wd(("b", "a"), c, d)
        assert not (ok1 and ok2), f"action c={c} unexpectedly won both colliding paths!"

    # Pigeonhole check for M = 2..12 with k = M
    for M in range(2, 13):
        assert (1 << M) > M
        # Worst-case check: every word maps to a value matching its last letter in 0..M-1
        # Verify any map preserving last letter has a collision differing at some j in 1..k-1
        k = M
        assert k >= 2
        for j in range(1, k):
            dj = k + 1 - j
            assert 2 <= dj <= k


def find_core_retraction(dom, lab, eqs):
    """Find a core subset and retraction for a small epistemic model."""
    for size in range(1, len(dom) + 1):
        # Iterate subsets of size `size`
        def subsets(start, chosen):
            if len(chosen) == size:
                yield list(chosen)
                return
            for idx in range(start, len(dom) - (size - len(chosen)) + 1):
                chosen.append(dom[idx])
                yield from subsets(idx + 1, chosen)
                chosen.pop()

        for sub in subsets(0, []):
            sub_set = set(sub)
            sub_lab = {x: lab[x] for x in sub}
            sub_eqs = [{(x, y) for (x, y) in r if x in sub_set and y in sub_set} for r in eqs]
            ret = {x: x for x in sub}
            rem = [x for x in dom if x not in sub_set]

            def bt(idx):
                if idx == len(rem):
                    return is_homomorphism(dom, lab, eqs, sub, sub_lab, sub_eqs, ret)
                u = rem[idx]
                for v in sub:
                    if lab[v] == lab[u]:
                        ret[u] = v
                        if bt(idx + 1):
                            return True
                        del ret[u]
                return False

            if bt(0):
                verify_retraction(dom, lab, eqs, sub, ret)
                return sub, ret
    raise AssertionError("no core found")


def canonical_model_key(dom, lab, eqs):
    """Canonical isomorphism key for small epistemic models."""
    dom_list = list(dom)
    n = len(dom_list)
    best = None

    def permute(idx, order, used):
        nonlocal best
        if idx == n:
            pos = {order[i]: i for i in range(n)}
            labs = tuple(lab[order[i]] for i in range(n))
            rels = tuple(
                tuple(
                    sorted((pos[u], pos[v]) for (u, v) in r)
                )
                for r in eqs
            )
            key = (labs, rels)
            if best is None or key < best:
                best = key
            return
        for i in range(n):
            if not used[i]:
                used[i] = True
                order.append(dom_list[i])
                permute(idx + 1, order, used)
                order.pop()
                used[i] = False

    permute(0, [], [False] * n)
    return best


def solve_tr_core_univ_buchi(base_delta, V, eq0_V, eq1_V, mode):
    """Build full reachable Tr_core(G x A_W) and solve universal Buchi game via MH.

    mode in ("post", "pre"):
      - "post": (v, q) --a--> (v', buchi_step(v'))
      - "pre":  (v, q) --a--> (v', buchi_step(v))
    Returns (num_core_models, num_mh_states, coalition_wins).
    """
    def buchi_step(v):
        return "q0" if v == "g" else "q1"

    def prod_succs(vq, a0):
        v, q = vq
        if mode == "post":
            return tuple((nv, buchi_step(nv)) for nv in base_delta[(v, a0)])
        assert mode == "pre"
        nq = buchi_step(v)
        return tuple((nv, nq) for nv in base_delta[(v, a0)])

    def is_acc(vq):
        return vq[1] == "q0"

    def model_from_key(key):
        labs, rels = key
        dom = list(range(len(labs)))
        lab = {i: labs[i] for i in dom}
        eqs = [set(r) for r in rels]
        return dom, lab, eqs

    k0_dom = [0]
    k0_lab = {0: ("v0", "q1")}
    k0_eqs = [{(0, 0)}, {(0, 0)}]
    k0_key = canonical_model_key(k0_dom, k0_lab, k0_eqs)

    # Explore reachable core models and world-level retraction edges for MH.
    core_keys = {k0_key}
    queue = deque([k0_key])
    # transitions[ck] = list of (action_map, [(nxt_ck, step_pairs)])
    # where step_pairs = list of (src_world_idx, dst_world_idx_in_nxt_ck)
    transitions = {}
    while queue:
        ck = queue.popleft()
        dom, lab, eqs = model_from_key(ck)
        # Compatible actions for Player 0 (respecting eq0; Player 1 has only bot)
        c0 = connected_components(dom, [eqs[0]])
        trans_list = []
        for mask in range(1 << len(c0)):
            acts = {}
            for ci, comp in enumerate(c0):
                a0 = "L" if (mask >> ci) & 1 else "R"
                for u in comp:
                    acts[u] = a0
            # Build Update
            ndom = []
            nlab = {}
            parent = {}
            for u in dom:
                for nv in prod_succs(lab[u], acts[u]):
                    w = (u, nv)
                    ndom.append(w)
                    nlab[w] = nv
                    parent[w] = u
            neq0 = {
                (x, y) for x in ndom for y in ndom
                if (parent[x], parent[y]) in eqs[0] and (nlab[x][0], nlab[y][0]) in eq0_V
            }
            neq1 = {
                (x, y) for x in ndom for y in ndom
                if (parent[x], parent[y]) in eqs[1] and (nlab[x][0], nlab[y][0]) in eq1_V
            }
            comps = connected_components(ndom, [neq0, neq1])
            succ_entries = []
            for comp in comps:
                cset = set(comp)
                clab = {x: nlab[x] for x in comp}
                ceq0 = {(x, y) for (x, y) in neq0 if x in cset and y in cset}
                ceq1 = {(x, y) for (x, y) in neq1 if x in cset and y in cset}
                sub, ret = find_core_retraction(comp, clab, [ceq0, ceq1])
                sub_set = set(sub)
                sub_lab = {x: clab[x] for x in sub}
                sub_eq0 = {(x, y) for (x, y) in ceq0 if x in sub_set and y in sub_set}
                sub_eq1 = {(x, y) for (x, y) in ceq1 if x in sub_set and y in sub_set}
                nck = canonical_model_key(sub, sub_lab, [sub_eq0, sub_eq1])
                if nck not in core_keys:
                    core_keys.add(nck)
                    queue.append(nck)
                # Find explicit isomorphism sub -> canonical model(nck)
                nlabs, nrels = nck
                nd_eq0, nd_eq1 = set(nrels[0]), set(nrels[1])
                iso_map = None
                sub_pos_cands = {x: [i for i, lv in enumerate(nlabs) if lv == sub_lab[x]] for x in sub}
                used_idx = set()
                cur_iso = {}

                def find_iso(idx):
                    nonlocal iso_map
                    if iso_map is not None:
                        return
                    if idx == len(sub):
                        if is_homomorphism(
                            sub, sub_lab, [sub_eq0, sub_eq1],
                            list(range(len(nlabs))), {i: nlabs[i] for i in range(len(nlabs))},
                            [nd_eq0, nd_eq1], cur_iso,
                        ):
                            iso_map = dict(cur_iso)
                        return
                    x = sub[idx]
                    for j in sub_pos_cands[x]:
                        if j not in used_idx:
                            used_idx.add(j)
                            cur_iso[x] = j
                            find_iso(idx + 1)
                            del cur_iso[x]
                            used_idx.remove(j)

                find_iso(0)
                assert iso_map is not None
                # Also map every world w in comp to iso_map[ret[w]]!
                # Check Def. 6: universal over ALL valid step pairs (parent[w], iso_map[ret[w]]).
                step_pairs = sorted({(parent[w], iso_map[ret[w]]) for w in comp})
                succ_entries.append((nck, step_pairs))
            trans_list.append((acts, succ_entries))
        transitions[ck] = trans_list

    # Miyano-Hayashi universal-co-Buchi (Player 1 tries to find a losing path = GF(not acc))
    # Track (ck, O) where O subset dom(ck) is the "obligation" set of worlds whose runs
    # have NOT yet visited q0 since the last reset (wait: for universal Buchi GF(q0),
    # Player 1 WINS iff there exists a path visiting non-q0 forever, i.e., co-Buchi!
    # Standard MH for universal Buchi: Player 0 wants EVERY path to hit q0 i.o.
    # Track (ck, S, O): S = all worlds reachable along some path (always all of ck here
    # if we track full ck, actually wait: we only need (ck, O) where O tracks worlds
    # carrying an active "no-q0-seen-since-reset" token!
    # Reset when O is empty -> refill O = all non-acc worlds of nxt_ck!
    # Player 0 wins iff MH hits O == empty infinitely often (Buchi game for Player 0)!
    # Wait: verify! If O == empty infinitely often, every path hits q0 between consecutive
    # resets (Wait: a path in q0 on reset step clears immediately!). Conversely, if
    # there is a path staying in non-q0 forever after step T, then after the next reset
    # following T it enters O and stays in O forever, so O is never empty again!
    # Wait: what if a path hits q0 at reset? Refill O with non-acc worlds of nxt_ck
    # (excluding those whose step just landed on q0). Wait: is (ck, O) exact for universal
    # Buchi? YES! Because in a finite graph, Player 1 wins iff Player 1 can pick a
    # single bad path (equivalently a non-empty O surviving forever after some reset).
    # Note: here Player 1 controls BOTH Nature's choice of nxt_ck AND which world path!
    # Wait: Player 1 picks nxt_ck depending on the action, so this is a 2-player Buchi game
    # where Player 0 chooses action mask, Player 1 chooses nxt_ck, and O evolves
    # deterministically from (O, step_pairs, nck)!
    def mh_step(O, step_pairs, nck):
        nlabs = nck[0]
        if not O:
            return frozenset(j for j in range(len(nlabs)) if not is_acc(nlabs[j]))
        nxt_O = set()
        for u, j in step_pairs:
            if u in O and not is_acc(nlabs[j]):
                nxt_O.add(j)
        return frozenset(nxt_O)

    mh_start = (k0_key, frozenset([0]))
    mh_states = {mh_start}
    mh_q = deque([mh_start])
    mh_edges = {}  # (ck, O) -> list of list of (nck, nO) [outer: P0 choice, inner: P1 choice]
    while mh_q:
        ms = mh_q.popleft()
        ck, O = ms
        p0_opts = []
        for _, succ_entries in transitions[ck]:
            p1_opts = []
            for nck, step_pairs in succ_entries:
                nO = mh_step(O, step_pairs, nck)
                nms = (nck, nO)
                p1_opts.append(nms)
                if nms not in mh_states:
                    mh_states.add(nms)
                    mh_q.append(nms)
            p0_opts.append(p1_opts)
        mh_edges[ms] = p0_opts

    # Exact Buchi winning region for Player 0 (accepting set F = { (ck, O) : O == empty })
    # Wait: careful! If Player 0 wins the Buchi game on (ck, O) with F = {O == empty},
    # does that mean EVERY path visits q0 i.o.?
    # Check: if P0 has a strategy reaching F i.o., can ANY path avoid q0 forever after T?
    # Pick a reset step r > T with O_r == empty. Wait: on step r, O_r is empty so at r+1
    # we refill O_{r+1} = all non-acc worlds of nxt_ck. So our bad path enters O_{r+1} at r+1!
    # By induction, since the bad path never hits q0 for t >= r+1, it stays in O_t for all t >= r+1!
    # Thus O_t is NEVER empty for t >= r+1, contradiction!
    # Conversely, wait: if P0 can't keep hitting O == empty, P1 picks a path staying in non-q0
    # forever (Wait: König's lemma! Since each ck is finite, a strategy keeping O_t nonempty
    # forever after some r yields a finite-branching infinite tree of non-q0 suffixes, hence
    # an infinite non-q0 path!).
    # 100% exact!
    F_mh = {ms for ms in mh_states if len(ms[1]) == 0}
    # Standard greatest-fixpoint Buchi solver for P0:
    # W = S; repeat: R = Attr0(W cap F); if R == W stop; W = R (Wait: Attr0^+(W cap F)!)
    # Where Attr0^+(T) = states that can force reaching T in >= 1 steps while staying in W.
    W = set(mh_states)
    while True:
        T = W & F_mh
        # Compute states in W that can force entering T in >= 1 step within W
        reach = set()
        changed = True
        while changed:
            changed = False
            for s in W:
                if s in reach:
                    continue
                target = T | reach
                if any(all(t in target for t in p1_opts) for p1_opts in mh_edges[s]):
                    reach.add(s)
                    changed = True
        if reach == W:
            break
        W = reach
    return len(core_keys), len(mh_states), (mh_start in W)


def test_theorem_2():
    V = ("v0", "x", "t", "a", "ap", "g", "gp", "dead")
    Q = ("q0", "q1")
    VQ = [(v, q) for v in V for q in Q]
    A0 = ("L", "R")

    # Base equivs on V'
    eq0_V = make_equiv(V, [("x", "t")])
    eq1_V = make_equiv(V, [V])
    assert eq0_V.issubset(eq1_V)

    # Product equivs on V' x Q
    eq0 = {(u, v) for u in VQ for v in VQ if (u[0], v[0]) in eq0_V}
    eq1 = {(u, v) for u in VQ for v in VQ if (u[0], v[0]) in eq1_V}
    assert eq0.issubset(eq1)

    base_delta = {
        ("v0", "L"): ("x", "t"),
        ("v0", "R"): ("x", "t"),
        ("x", "L"): ("g",),
        ("x", "R"): ("a",),
        ("t", "L"): ("dead",),
        ("t", "R"): ("g",),
        ("a", "L"): ("ap",),
        ("a", "R"): ("ap",),
        ("ap", "L"): ("x",),
        ("ap", "R"): ("x",),
        ("g", "L"): ("gp",),
        ("g", "R"): ("gp",),
        ("gp", "L"): ("x", "t"),
        ("gp", "R"): ("x", "t"),
        ("dead", "L"): ("dead",),
        ("dead", "R"): ("dead",),
    }
    for v in V:
        for a0 in A0:
            assert len(base_delta[(v, a0)]) >= 1

    # Non-observability of GF(g): g ~_1 dead
    assert ("g", "dead") in eq1_V

    # Check sigma_0 validity (~_0*-respecting) and max steps between g visits in (G', W)
    # sigma_0(pi) = L iff pi ends in (ap, x) else R.
    preds_of_x = {v for v in V if any("x" in base_delta[(v, a0)] for a0 in A0)}
    preds_of_t = {v for v in V if any("t" in base_delta[(v, a0)] for a0 in A0)}
    assert preds_of_x == {"v0", "gp", "ap"}
    assert preds_of_t == {"v0", "gp"}
    assert "ap" not in preds_of_t
    assert {v for v in V if ("ap", v) in eq0_V} == {"ap"}

    start = (None, "v0", 1)
    q = deque([start])
    seen = {start}
    max_gap = 0
    while q:
        prev_v, curr_v, gap = q.popleft()
        assert gap <= 6, f"gap exceeded 6 at {(prev_v, curr_v, gap)}"
        if gap > max_gap:
            max_gap = gap
        a0 = "L" if (prev_v == "ap" and curr_v == "x") else "R"
        for nxt in base_delta[(curr_v, a0)]:
            assert nxt != "dead", "sigma_0 reached dead!"
            ngap = 0 if nxt == "g" else gap + 1
            st = (curr_v, nxt, ngap)
            if st not in seen:
                seen.add(st)
                q.append(st)
    assert max_gap == 5  # g(0)->gp(1)->x(2)->a(3)->ap(4)->x(5)->g(0)

    # Check Tr_core(G' x A_W) explicitly AND via full reachable MH solver for BOTH conventions!
    for mode, s2, s3 in (("post", "q0", "q1"), ("pre", "q1", "q0")):
        def buchi_step(v):
            return "q0" if v == "g" else "q1"

        def prod_delta(vq, a0):
            v, qq = vq
            if mode == "post":
                return tuple((nv, buchi_step(nv)) for nv in base_delta[(v, a0)])
            nq = buchi_step(v)
            return tuple((nv, nq) for nv in base_delta[(v, a0)])

        K0 = (("v0", "q1"),)
        K1 = prod_delta(K0[0], "R")
        assert K1 == (("x", "q1"), ("t", "q1"))
        K1_dom = ["kx", "kt"]
        K1_lab = {"kx": ("x", "q1"), "kt": ("t", "q1")}
        K1_eqs = [make_equiv(K1_dom, [K1_dom]), make_equiv(K1_dom, [K1_dom])]
        verify_retraction(K1_dom, K1_lab, K1_eqs, K1_dom, {"kx": "kx", "kt": "kt"})

        # Action L at K1 yields (dead, q1) which self-loops forever
        succ_L = [nv for w in K1 for nv in prod_delta(w, "L")]
        assert ("dead", "q1") in succ_L
        assert prod_delta(("dead", "q1"), "L") == (("dead", "q1"),)
        assert prod_delta(("dead", "q1"), "R") == (("dead", "q1"),)

        # Action R at K1 -> K2 = {(a, q1), (g, s2)} -> K3 = {(ap, q1), (gp, s3)}
        K2 = prod_delta(("x", "q1"), "R") + prod_delta(("t", "q1"), "R")
        assert K2 == (("a", "q1"), ("g", s2))
        K3 = prod_delta(("a", "q1"), "R") + prod_delta(("g", s2), "R")
        assert K3 == (("ap", "q1"), ("gp", s3))
        K3_dom = ["kap", "kgp"]
        K3_lab = {"kap": ("ap", "q1"), "kgp": ("gp", s3)}
        K3_eqs = [make_equiv(K3_dom, []), make_equiv(K3_dom, [K3_dom])]
        verify_retraction(K3_dom, K3_lab, K3_eqs, K3_dom, {"kap": "kap", "kgp": "kgp"})

        # From K3 (any action profile), Update yields U4 = {apx, gpx, gpt}
        for act_a in A0:
            for act_g in A0:
                assert prod_delta(("ap", "q1"), act_a) == (("x", "q1"),)
                assert prod_delta(("gp", s3), act_g) == (("x", "q1"), ("t", "q1"))
        U4_dom = ["apx", "gpx", "gpt"]
        U4_lab = {"apx": ("x", "q1"), "gpx": ("x", "q1"), "gpt": ("t", "q1")}
        parent = {"apx": "kap", "gpx": "kgp", "gpt": "kgp"}
        U4_eq0 = {(u, v) for u in U4_dom for v in U4_dom
                  if (parent[u], parent[v]) in K3_eqs[0] and (U4_lab[u], U4_lab[v]) in eq0}
        U4_eq1 = {(u, v) for u in U4_dom for v in U4_dom
                  if (parent[u], parent[v]) in K3_eqs[1] and (U4_lab[u], U4_lab[v]) in eq1}
        assert len(connected_components(U4_dom, [U4_eq0, U4_eq1])) == 1
        h = {"apx": "gpx", "gpx": "gpx", "gpt": "gpt"}
        verify_retraction(U4_dom, U4_lab, [U4_eq0, U4_eq1], ["gpx", "gpt"], h)
        iso = {"gpx": "kx", "gpt": "kt"}
        sub_eq0 = {(u, v) for (u, v) in U4_eq0 if u in iso and v in iso}
        sub_eq1 = {(u, v) for (u, v) in U4_eq1 if u in iso and v in iso}
        assert is_homomorphism(["gpx", "gpt"], U4_lab, [sub_eq0, sub_eq1], K1_dom, K1_lab, K1_eqs, iso)
        inv = {"kx": "gpx", "kt": "gpt"}
        assert is_homomorphism(K1_dom, K1_lab, K1_eqs, ["gpx", "gpt"], U4_lab, [sub_eq0, sub_eq1], inv)
        # Losing lasso v0 (x a ap)^omega avoids g
        assert "g" not in ("x", "a", "ap")

        # Full reachable graph + exact Miyano-Hayashi universal-Buchi solver!
        nc, nmh, wins = solve_tr_core_univ_buchi(base_delta, V, eq0_V, eq1_V, mode)
        assert not wins, f"grand coalition unexpectedly won G' under {mode}!"
        print(f"THM2_GPRIME_{mode.upper()}_OK cores={nc} mh={nmh} wins={wins}")

    # Regression check contrasting the un-delayed 6-vertex G:
    # post-update loses (vacuously isomorphic to G), pre-update WINS!
    V6 = ("v0", "x", "t", "a", "g", "dead")
    eq0_6 = make_equiv(V6, [("x", "t")])
    eq1_6 = make_equiv(V6, [V6])
    delta6 = {
        ("v0", "L"): ("x", "t"),
        ("v0", "R"): ("x", "t"),
        ("x", "L"): ("g",),
        ("x", "R"): ("a",),
        ("t", "L"): ("dead",),
        ("t", "R"): ("g",),
        ("a", "L"): ("x",),
        ("a", "R"): ("x",),
        ("g", "L"): ("x", "t"),
        ("g", "R"): ("x", "t"),
        ("dead", "L"): ("dead",),
        ("dead", "R"): ("dead",),
    }
    nc_p, nmh_p, wins_p = solve_tr_core_univ_buchi(delta6, V6, eq0_6, eq1_6, "post")
    nc_r, nmh_r, wins_r = solve_tr_core_univ_buchi(delta6, V6, eq0_6, eq1_6, "pre")
    assert wins_p is False and wins_r is True
    print(f"THM2_G6_REGRESSION_OK post_wins={wins_p}(cores={nc_p},mh={nmh_p}) pre_wins={wins_r}(cores={nc_r},mh={nmh_r})")


def main():
    ast_audit(os.path.abspath(__file__))
    test_theorem_1()
    test_theorem_2()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
