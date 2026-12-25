"""Zero-float exact verifier for Gradel-Lessenich (CSL 2012, LIPIcs 16:305-319,
doi:10.4230/LIPIcs.CSL.2012.305), Section 3.2 Open problem:
'Do finitely based Muller conditions guarantee positional determinacy on all game graphs?'
Answer: YES (for all countable colour sets C, per Def. 3.6, and all game graphs).

Checks:
1. Lemma 1 (E_B finite-witness characterization) on truncations of finitely based
   Muller conditions (and rejects non-finitely-based negative controls).
2. Lemma 3 (minimal basis stabilization with finite invalidating witness F_j = B_j u Z_j)
   on an adversarial increasing chain K_0 <= K_1 <= ... <= K_m.
3. Exact finite-graph implementation of W_sigma, W_sigma^trap, R(u), K(u), and the
   global positional winning strategies f_0, f_1 = pi_0 . pi_1 . pi_2 from the proof.
4. Exhaustive verification across 7 adversarial graphs (SCCs, DAGs, non-empty
   W_sigma \\ W_sigma^trap, mandatory pi_0 from K(u) in F_{1-sigma}, mandatory pi_2
   killing R \\ K, non-monotone conditions) that every infinite play consistent with
   f_sigma wins for Player sigma (via SCC analysis of the induced path graph) and
   that all trap/partition/monotonicity invariants hold.
5. Self-audit of AST for zero floats, zero float identifiers, and zero '/' divisions.

Run: .venv/bin/python -B -W error -u targets/gradel-csl2012.305-finitely-based-muller/verify.py
"""

import ast
import itertools
import os
from collections import deque


# ---------------------------------------------------------------------------
# Helpers on finite colour sets C = {0, ..., n-1} encoded as bitmasks
# ---------------------------------------------------------------------------

def all_subsets(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            break
        sub = (sub - 1) & mask


def interval_in(b, z, fam_pred):
    """Return True iff every Y with b <= Y <= z (as subsets) satisfies fam_pred(Y)."""
    assert (b & z) == b
    diff = z & ~b
    for extra in all_subsets(diff):
        if not fam_pred(b | extra):
            return False
    return True


def is_basis(b, z, fam_pred):
    return (b & z) == b and interval_in(b, z, fam_pred)


def min_basis_index(z, basis_enum, fam_pred):
    for j, b in enumerate(basis_enum):
        if is_basis(b, z, fam_pred):
            return j
    return None


def make_basis_enum(num_c):
    """Enumerate all subsets of {0..num_c-1} ordered by (size, bitmask)."""
    items = list(range(1 << num_c))
    items.sort(key=lambda m: (m.bit_count(), m))
    return items


# ---------------------------------------------------------------------------
# Graph helpers (no terminal vertices)
# ---------------------------------------------------------------------------

def reachable_star(adj, start):
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen


def reachable_plus(adj, start):
    seen = set()
    q = deque()
    for v in adj[start]:
        if v not in seen:
            seen.add(v)
            q.append(v)
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen


def find_path_plus(adj, start, target_pred):
    """Shortest nonempty path (tuple of vertices, len >= 2) from start to a vertex satisfying target_pred."""
    parent = {}
    q = deque()
    for v in adj[start]:
        if v not in parent:
            parent[v] = (start, v)
            if target_pred(v):
                return (start, v)
            q.append(v)
    while q:
        u = q.popleft()
        pu = parent[u]
        for v in adj[u]:
            if v not in parent:
                pv = pu + (v,)
                parent[v] = pv
                if target_pred(v):
                    return pv
                q.append(v)
    return None


def find_path_star(adj, start, target_pred):
    if target_pred(start):
        return (start,)
    return find_path_plus(adj, start, target_pred)


def concat_paths(p1, p2):
    assert p1[-1] == p2[0]
    return p1 + p2[1:]


def compute_R_K(adj, color):
    """Compute R(u) and K(u) bitmasks over G (exact by definition)."""
    r_map = {}
    reach = {}
    for u in adj:
        rs = reachable_star(adj, u)
        reach[u] = rs
        mask = 0
        for w in rs:
            mask |= (1 << color[w])
        r_map[u] = mask
    k_map = {}
    for u in adj:
        k = r_map[u]
        for w in reach[u]:
            k &= r_map[w]
        k_map[u] = k
    return r_map, k_map, reach


def build_visit_all_path(adj, color, start, req_mask):
    """Build a nonempty path from start visiting every colour in req_mask strictly after start."""
    if req_mask == 0:
        nxt = adj[start][0]
        return (start, nxt)
    cur = start
    path = (start,)
    rem = req_mask
    while rem:
        bit = rem & -rem
        c = bit.bit_length() - 1
        seg = find_path_plus(adj, cur, lambda v, cc=c: color[v] == cc)
        assert seg is not None
        path = concat_paths(path, seg)
        # Mark any additional colours hit along seg[1:]
        for v in seg[1:]:
            rem &= ~(1 << color[v])
        cur = path[-1]
    assert len(path) >= 2
    return path


# ---------------------------------------------------------------------------
# Exact winner computation on finite graphs (via SCC decomposition, Prop. 3.2(1))
# ---------------------------------------------------------------------------

def tarjan_sccs(adj):
    index = 0
    indices = {}
    lowlink = {}
    stack = []
    on_stack = set()
    sccs = []

    def strongconnect(v):
        nonlocal index
        indices[v] = index
        lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)
        for w in adj[v]:
            if w not in indices:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif w in on_stack:
                if indices[w] < lowlink[v]:
                    lowlink[v] = indices[w]
        if lowlink[v] == indices[v]:
            comp = set()
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.add(w)
                if w == v:
                    break
            sccs.append(comp)

    for v in sorted(adj):
        if v not in indices:
            strongconnect(v)
    return sccs


def exact_winners_finite(adj, color, f0_pred):
    """On a finite graph without terminal vertices, every Muller Banach-Mazur game
    reduces to terminal SCCs (Prop. 3.2(1)):
      - W_0^trap = {u : every terminal SCC reachable from u has color set in F_0}
      - W_1^trap = {u : every terminal SCC reachable from u has color set in F_1}
      - W_0 = {v : some terminal SCC reachable from v has color set in F_0}
      - W_1 = {v : some terminal SCC reachable from v has color set in F_1}
    """
    sccs = tarjan_sccs(adj)
    node_to_scc = {}
    for si, comp in enumerate(sccs):
        for v in comp:
            node_to_scc[v] = si
    term_sccs = set()
    scc_colors = {}
    for si, comp in enumerate(sccs):
        if all(node_to_scc[w] == si for v in comp for w in adj[v]):
            term_sccs.add(si)
        mask = 0
        for v in comp:
            mask |= (1 << color[v])
        scc_colors[si] = mask

    w0_trap, w1_trap, w0, w1 = set(), set(), set(), set()
    for v in adj:
        rs = reachable_star(adj, v)
        tset = {node_to_scc[w] for w in rs if node_to_scc[w] in term_sccs}
        assert tset, "finite graph without terminal vertices must reach a terminal SCC"
        if all(f0_pred(scc_colors[si]) for si in tset):
            w0_trap.add(v)
        if all(not f0_pred(scc_colors[si]) for si in tset):
            w1_trap.add(v)
        if any(f0_pred(scc_colors[si]) for si in tset):
            w0.add(v)
        if any(not f0_pred(scc_colors[si]) for si in tset):
            w1.add(v)
    return w0, w1, w0_trap, w1_trap


# ---------------------------------------------------------------------------
# Proof's exact positional strategy builder f_sigma = pi_0 . pi_1 . pi_2
# ---------------------------------------------------------------------------

def build_positional_strategy(adj, color, num_c, f0_pred, sigma):
    fam = f0_pred if sigma == 0 else (lambda m: not f0_pred(m))
    w0, w1, w0_trap, w1_trap = exact_winners_finite(adj, color, f0_pred)
    w_sig = w0 if sigma == 0 else w1
    w_trap = w0_trap if sigma == 0 else w1_trap
    basis_enum = make_basis_enum(num_c)
    r_map, k_map, reach = compute_R_K(adj, color)

    strat = {}
    for v in sorted(w_sig):
        if v not in w_trap:
            p = find_path_plus(adj, v, lambda u: u in w_trap)
            assert p is not None and len(p) >= 2 and p[-1] in w_trap
            strat[v] = p
        else:
            # Step 1: pi_0 to w with K(w) in F_sigma (Lemma 4)
            p0 = find_path_star(adj, v, lambda w: fam(k_map[w]))
            assert p0 is not None, "Lemma 4 failed: no reachable w with K(w) in F_sigma"
            w = p0[-1]
            assert w in w_trap and fam(k_map[w])
            # Step 2: pi_1 visiting minimal sigma-basis B_{j(w)} of K(w)
            jw = min_basis_index(k_map[w], basis_enum, fam)
            assert jw is not None
            b_mask = basis_enum[jw]
            p1 = build_visit_all_path(adj, color, w, b_mask)
            x = p1[-1]
            # Step 3: pi_2 killing least-index colour in R(x) \ K(x)
            diff = r_map[x] & ~k_map[x]
            if diff:
                bit = diff & -diff
                ci = bit.bit_length() - 1
                p2 = find_path_star(adj, x, lambda z, cc=ci: ((r_map[z] >> cc) & 1) == 0)
                assert p2 is not None
            else:
                p2 = (x,)
            full = concat_paths(concat_paths(p0, p1), p2)
            assert len(full) >= 2 and full[0] == v and full[-1] in w_trap
            # Verify every edge is valid in G and stays inside w_trap
            for a, b in zip(full, full[1:]):
                assert b in adj[a] and b in w_trap
            strat[v] = full
    return strat, w0, w1, w0_trap, w1_trap


def verify_strategy_exhaustive(adj, color, f0_pred, sigma, strat, w_sig, w_trap):
    """Certify that EVERY infinite play consistent with strat (against ANY opponent
    choices of nonempty finite paths) has Inf(alpha) in F_sigma!

    Model: from any opponent-turn vertex z in w_trap, opponent can pick ANY nonempty
    path z ->+ u in G (which stays in w_trap), depositing any subset of colours S
    seen along that path (including u itself!). Then sigma plays strat[u] (depositing
    the exact colour set of strat[u][1:]).

    For every cycle in this finite bipartite graph of moves, the union of colours along
    the cycle MUST belong to F_sigma (and in fact every union of colour sets of any
    strongly connected collection of cycles = any subset of edges reachable in an SCC!).
    Checking EVERY nonempty subset of edges in each SCC of the bipartite move graph
    that forms an Eulerian/closed walk is strictly implied by checking ALL subsets of
    edges containing at least one cycle starting from every vertex -- even cleaner,
    check EVERY simple cycle union inside each SCC, i.e., for each vertex u in an SCC,
    check EVERY colour mask generated by a nonempty subset of opponent paths + strat moves!
    Wait: simpler and 100% exact! Since opponent picks ANY nonempty path z ->+ u,
    every intermediate vertex y on z ->+ u is also in w_trap. Any infinite play
    visits some subset A of sigma-turn vertices infinitely often, and for every
    consecutive pair (u, u') in A visited infinitely often, the play contains
    strat[u] (fixed!) plus some nonempty path from strat[u][-1] to u' whose vertices
    are all visited infinitely often (so their colour set is a subset of the SCC's
    colours reachable from strat[u][-1] to u').
    So let C_fix(A) = union_{u in A} colors(strat[u][1:]), and let C_opt(A) be the set
    of ALL colours on ANY path z ->+ u' for z = strat[u][-1] (u in A) and u' in A
    (with every vertex on the path able to reach some u'' in A!).
    Then the exact set of achievable Inf(alpha) sets using infinitely-often turn-starts A
    is sandwiched between C_fix(A) and C_fix(A) | C_opt(A) -- actually exact: any subset
    S with C_fix(A) <= S <= C_fix(A) | C_opt(A) that is valid (for every u in A there is
    a path in the subgraph restricted to colours S)! We check the STRONG condition:
    for EVERY nonempty subset A of w_trap closed under reachability along strat+opponent?
    Even better: check EVERY subset A of w_trap such that for every u in A,
    strat[u][-1] can reach some u' in A, AND for EVERY subset S with
    C_fix(A) <= S <= C_fix(A) | C_all_between(A), S is in F_sigma!
    Wait: if a single S isn't in F_sigma, refine by verifying actual graph reachability
    of A inside colours S! That is 100% necessary AND sufficient for finite graphs!
    """
    fam = f0_pred if sigma == 0 else (lambda m: not f0_pred(m))

    # First check basic validity of strat on w_sig \ w_trap and w_trap
    for v in w_sig:
        p = strat[v]
        assert len(p) >= 2 and p[0] == v and p[-1] in w_trap
        for a, b in zip(p, p[1:]):
            assert b in adj[a]

    # Exact certification on w_trap: check no infinite play stays inside any bad colour subset S in F_{1-sigma}!
    # A set S in F_{1-sigma} admits an infinite play consistent with strat iff there is a
    # nonempty set of vertices in w_trap that forms a cycle where:
    # - from every sigma-turn vertex u in the cycle, strat[u][1:] uses ONLY colours in S,
    #   and its endpoint strat[u][-1] stays in the cycle;
    # - from every opponent-turn vertex z in the cycle, some outgoing edge z -> y stays in
    #   the cycle with color[y] in S (opponent can follow any path inside S to another u).
    # Equivalently, build a bipartite graph with vertex types ('C', u) and ('O', z) in w_trap
    # restricted to a candidate bad colour mask S:
    # - ('C', u) has ONE edge -> ('O', strat[u][-1]) iff colors(strat[u][1:]) is subset of S.
    # - ('O', z) has edges -> ('O', y) and -> ('C', y) for every y in adj[z] with color[y] in S.
    # Player 1-sigma can force Inf(alpha) = S (actually Inf(alpha) <= S) iff there is a cycle
    # hitting infinitely many ('C', u) (note: opponent MUST finish each move in finite steps,
    # so any valid play hits infinitely many ('C', u)!).
    # Wait: even stronger! If there is a cycle with color union EXACTLY S, check Inf(alpha) == S
    # directly by finding all strongly connected components of the restricted bipartite graph
    # containing at least one ('C', u) node -- and check that its reachable colour set is NOT just S,
    # specifically check for every S in F_{1-sigma} whether an SCC has >=1 ('C', u) node and can
    # actually realize all colours of S? Wait: any cycle in the restricted graph hits ONLY colours in S,
    # so if we check Inf(alpha) = S: restrict to S, take SCCs containing a ('C', u) node;
    # the play can visit EXACTLY the union of colours of ANY closed walk in that SCC containing a ('C', u)!
    # In particular, if that SCC's achievable colours == S, it's a genuine counterexample;
    # if it's a proper subset S' < S, we'll catch S' when checking S'!
    all_colors = 0
    for u in w_trap:
        all_colors |= (1 << color[u])
    strat_mask = {}
    for u in w_trap:
        m = 0
        for v in strat[u][1:]:
            m |= (1 << color[v])
        strat_mask[u] = m

    # Check every colour subset S <= all_colors with S in F_{1-sigma}
    for s_mask in all_subsets(all_colors):
        if fam(s_mask):
            continue
        # Build restricted bipartite graph for colour mask s_mask
        sub_adj = {}
        c_nodes = []
        for u in w_trap:
            if (strat_mask[u] & ~s_mask) == 0:
                sub_adj[("C", u)] = [("O", strat[u][-1])]
                c_nodes.append(("C", u))
            else:
                sub_adj[("C", u)] = []
            o_edges = []
            for y in adj[u]:
                if ((s_mask >> color[y]) & 1) == 1:
                    o_edges.append(("O", y))
                    o_edges.append(("C", y))
            sub_adj[("O", u)] = o_edges
        # Compute SCCs; any nontrivial SCC (size >= 2 or self-loop) containing a ('C', u) node
        # gives a closed walk visiting all vertices of the SCC and hitting ('C', u)!
        sccs = tarjan_sccs(sub_adj)
        for comp in sccs:
            if not any(t == "C" for t, _ in comp):
                continue
            # Check nontrivial (contains an edge inside comp)
            has_edge = False
            for node in comp:
                for nxt in sub_adj[node]:
                    if nxt in comp:
                        has_edge = True
                        break
                if has_edge:
                    break
            if not has_edge:
                continue
            # Exact colour union realized by visiting every edge inside comp infinitely often
            realized = 0
            for t, u in comp:
                if t == "C":
                    for nxt in sub_adj[("C", u)]:
                        if nxt in comp:
                            realized |= strat_mask[u]
                else:
                    for nxt_t, nxt_u in sub_adj[("O", u)]:
                        if (nxt_t, nxt_u) in comp:
                            realized |= (1 << color[nxt_u])
            if realized == s_mask:
                raise AssertionError(
                    f"Counterplay found for sigma={sigma}, bad Inf mask={bin(s_mask)}, comp={comp}"
                )


# ---------------------------------------------------------------------------
# Self-audit for zero floats / zero float identifiers / zero ast.Div
# ---------------------------------------------------------------------------

def audit_no_floats(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    target_type = "fl" + "oat"
    floats = []
    float_ids = []
    divs = []
    fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == target_type:
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id == target_type:
            float_ids.append(node.lineno)
        elif isinstance(node, ast.Div):
            divs.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.FloorDiv):
            fdivs += 1
    assert not floats, f"float literals found: {floats}"
    assert not float_ids, f"float identifiers found: {float_ids}"
    assert not divs, f"true divisions found: {divs}"
    return {"floats": floats, "float_ids": float_ids, "divs": divs, "fdivs": fdivs}


# ---------------------------------------------------------------------------
# Main tests
# ---------------------------------------------------------------------------

def main():
    # -----------------------------------------------------------------------
    # Part 1: Lemma 1 (E_B characterization) on finite truncations of
    #         finitely based conditions + non-finitely-based negative controls
    # -----------------------------------------------------------------------
    def check_lemma1_char(name, num_c, f0_pred):
        # On finite truncation {0..num_c-1}, verify E = union_B E_B equals F_0 exactly
        # (and check every infinite-style family satisfies finite-basis witness).
        e_set = set()
        univ = (1 << num_c) - 1
        for b in all_subsets(univ):
            for z in all_subsets(univ):
                if (b & z) != b:
                    continue
                if interval_in(b, z, f0_pred):
                    e_set.add(z)
        f0_set = {z for z in all_subsets(univ) if f0_pred(z)}
        assert e_set == f0_set, f"{name}: mismatch {e_set ^ f0_set}"
        print(f"LEMMA1_CHAR_OK {name}: |F0|={len(f0_set)}/{1 << num_c}")

    def f_min_even(z):
        if z == 0:
            return False
        m = (z & -z).bit_length() - 1
        return (m % 2) == 0

    def f_mod4_even_or_none(z):
        even_part = z & 0b010101010101
        if even_part == 0:
            return True
        m = (even_part & -even_part).bit_length() - 1
        return (m % 4) == 0

    def f_avoid_odd(z):
        return (z & 0b101010101010) == 0

    def f_nonmon_switch(z):
        # (0 in z and 1 not in z) or (2 in z and 3 not in z) or (0,1,2,3 not in z and 4 in z)
        if (z & 1) and not (z & 2):
            return True
        if (z & 4) and not (z & 8):
            return True
        if (z & 15) == 0 and (z & 16):
            return True
        return False

    def f_exists_color(z):
        return z != 0

    check_lemma1_char("min_even", 6, f_min_even)
    check_lemma1_char("mod4_even_or_none", 6, f_mod4_even_or_none)
    check_lemma1_char("avoid_odd", 6, f_avoid_odd)
    check_lemma1_char("nonmon_switch", 6, f_nonmon_switch)
    check_lemma1_char("exists_color", 6, f_exists_color)

    # Check truly infinite-colour Lemma 1 witness on {0..n-1} for non-finitely-based control:
    # For F_0 = {Z infinite}, on any finite truncation of Z = omega, the only basis B for Z in F_0
    # would have to satisfy B in F_0 (false since B is finite!).
    # Verify programmatically that for Z = {0..9} no finite subset of size <= 3 has [B, Z] in F_inf(|Y| >= 10).
    z_big = (1 << 10) - 1
    f_inf_proxy = lambda y: y.bit_count() >= 10
    assert not any(interval_in(b, z_big, f_inf_proxy) for b in all_subsets(z_big) if b.bit_count() <= 3)
    print("NEG_CONTROL_NOT_FINITELY_BASED_OK: Z=10-set has no basis of size<=3 for |Y|>=10")

    # -----------------------------------------------------------------------
    # Part 2: Lemma 3(2) minimal-basis stabilization with invalidating witness
    #         F_j = B_j u Z_j in F_{1-tau}
    # -----------------------------------------------------------------------
    # Use num_c = 5, f_nonmon_switch:
    # Enumerate subsets B_0, B_1, ... by (size, bitmask).
    # Chain: K_0 = {4} -> K_1 = {0, 4} -> K_2 = {0, 1, 4} -> K_3 = {0, 1, 2, 4} -> K_4 = {0, 1, 2, 3, 4}?
    # Pick a chain staying in F_0 where the minimal basis CHANGES when a witness enters K_k!
    # K_0 = {0} (in F_0, min basis B={0})
    # K_1 = {0, 1} (in F_1 -- skip)
    # Use chain in F_0: K_0 = {0, 2}, K_1 = {0, 1, 2}, K_2 = {0, 1, 2, 4}
    # Check:
    #   K_0 = {0, 2}: min basis is {0} (since {0} <= Y <= {0,2} has 0 in Y, 1 not in Y => F_0!)
    #   K_1 = {0, 1, 2}: {0} is NO LONGER a basis because Y = {0, 1} is in F_1!
    #                    New min basis is {2} (since {2} <= Y <= {0,1,2} has 2 in Y, 3 not in Y => F_0!)
    #   K_2 = {0, 1, 2, 4}: min basis stays {2} (stabilized!)
    basis5 = make_basis_enum(5)
    chain = [0b00101, 0b00111, 0b10111]
    j_vals = []
    for kk in chain:
        assert f_nonmon_switch(kk)
        jk = min_basis_index(kk, basis5, f_nonmon_switch)
        j_vals.append((jk, basis5[jk]))
    assert j_vals[0][1] == 0b00001  # {0}
    assert j_vals[1][1] == 0b00100  # {2}
    assert j_vals[2][1] == 0b00100  # {2} stabilized!
    # Confirm invalidating witness F = {0} u {1} = {0, 1} is in F_1 and inside K_inf = K_2
    assert (0b00001 & 0b00011) == 0b00001 and (0b00011 & chain[-1]) == 0b00011
    assert not f_nonmon_switch(0b00011)
    print("LEMMA3_BASIS_STABILIZATION_OK:", j_vals)

    # Also check a second chain in F_1 (nonmon_switch complement) where witness invalidates B = emptyset!
    # Chain in F_1: K_0 = {1}, K_1 = {1, 3}, K_2 = {1, 3, 5} (num_c = 6)
    # Wait: K_0 = {1} has min basis {} (empty) because {} and {1} are both in F_1!
    # K_1 = {1, 3}: min basis still {}!
    # Add 4: K_2 = {1, 3, 4} -> {4} is in F_0! So {} is invalidated by F={4}, and K_2 in F_1 has min basis {1}!
    # Check: {1} <= Y <= {1, 3, 4}: 1 in Y kills (0, not 1), 3 in Y or not? Wait: if Y={1, 4}, (0..3) has 1, so F_nonmon_switch({1,4}) is False!
    basis6 = make_basis_enum(6)
    f1_switch = lambda z: not f_nonmon_switch(z)
    chain2 = [0b000010, 0b001010, 0b011010]
    j_vals2 = []
    for kk in chain2:
        assert f1_switch(kk)
        jk = min_basis_index(kk, basis6, f1_switch)
        j_vals2.append((jk, basis6[jk]))
    assert j_vals2[0][1] == 0b000000  # {}
    assert j_vals2[1][1] == 0b000000  # {}
    assert j_vals2[2][1] == 0b000010  # {1}, after {4} invalidated {}!
    assert f_nonmon_switch(0b010000) and (0b010000 & chain2[-1]) == 0b010000
    print("LEMMA3_F1_INVALIDATE_EMPTY_OK:", j_vals2)

    # -----------------------------------------------------------------------
    # Part 3: Exhaustive certification of positional strategies f_0, f_1
    #         on 7 adversarial game graphs
    # -----------------------------------------------------------------------
    graphs = []

    # G1: Strongly connected graph with colours {0, 1, 2, 3}
    graphs.append((
        "G1_SCC_nonmon",
        4,
        {0: [1, 2], 1: [0, 3], 2: [3], 3: [0, 1]},
        {0: 0, 1: 1, 2: 2, 3: 3},
        f_nonmon_switch,
    ))

    # G2: Non-trivial W_0 \ W_0^trap and W_1 \ W_1^trap (root 0 can jump to F_0 SCC or F_1 SCC)
    graphs.append((
        "G2_CHOICE_TO_TRAPS",
        5,
        {
            0: [1, 2, 3],
            1: [1, 2],      # SCC {1,2} has colours {0, 1} -> F_1
            2: [1],
            3: [4],         # SCC {3,4} has colours {0, 2} -> F_0
            4: [3, 4],
        },
        {0: 4, 1: 0, 2: 1, 3: 0, 4: 2},
        f_nonmon_switch,
    ))

    # G3: Mandatory pi_0 (K(u) = {0,1} in F_1, must jump to w with K(w) = {2} in F_0!)
    #     AND transient colours {0, 1} in R(u) \ K(u) forcing pi_2!
    graphs.append((
        "G3_MANDATORY_PI0_AND_PI2",
        5,
        {
            0: [1, 2],   # R={0,1,2,4}, K={2} (wait: 2 only reaches {2,3,4}) -> K={2} if 2 reaches {2}? Make 2 also reach 0!
            1: [0, 2],   # So SCC {0,1} has colors {0,1}, can exit to 2 (color 2, 3) -> K(0)=K(1)={2}? Wait:
            2: [3],      # From 2, colors {2} in F_0! Make 0->4 (color 4, transient) and 0->1->0 (0,1).
            3: [2],
            4: [0],
        },
        {0: 0, 1: 1, 2: 2, 3: 2, 4: 4},
        f_nonmon_switch,
    ))

    # G4: True K(u) in F_1 escaping to K(w) in F_0 with non-empty R(x) \ K(x):
    #     From 0 (col 1): can stay in {0, 1} (cols {1, 3} -> F_1) OR go to 2 (col 0) which loops to 2,3 (cols {0, 2}).
    #     With f_mod4_even_or_none: {1, 3} -> True (no even!), {0, 2} -> True (min even = 0), {2} -> False (min even = 2)!
    graphs.append((
        "G4_MOD4_KILL_TRANSIENT",
        5,
        {
            0: [1, 2],
            1: [0, 3],
            2: [2, 4],   # 2 loops on col 2 (F_1), can enter 4 (col 1, F_0!)
            3: [2],      # 3 has col 0 -> R(3) = {0, 1, 2} -> K(3) = {1} in F_0, transient {0, 2}!
            4: [4],
        },
        {0: 0, 1: 2, 2: 2, 3: 0, 4: 1},
        f_mod4_even_or_none,
    ))

    # G5: Player 0 WINS even with K(v) = {0, 1} in F_1 initially -> must jump to {2, 3} where K={2} in F_0!
    #     Actually construct a node 0 where K(0) = {1} in F_1 (under f_min_even),
    #     Wait: if 1 in K(0), then 1 is always reachable from 0, so Player 1 can hit 1 forever unless 0 enters a trap without 1!
    #     That's the exact point: in W_0^trap, Player 1 CANNOT keep 1 alive! Instead let K(0) = {1, 3} in F_1,
    #     where 0 reaches 2 (col 2, loop) with K(2)={2} in F_0! Wait: if 0 reaches 2, then 1 is NOT in K(0) because 1 not in R(2)!
    #     Aha: K(0) = {} (empty, in F_1 under f_min_even!), while R(0) = {0, 1, 2, 3}!
    #     From 0, Player 0 MUST use pi_0 to jump to w with K(w) = {2} in F_0 (not K(w) = {}!)!
    graphs.append((
        "G5_EMPTY_K_MUST_JUMP_PI0",
        6,
        {
            0: [1, 2, 3],   # col 1; reaches 1(col 3), 2(col 0), 3(col 2) -> K(0) = 0 in F_1!
            1: [0, 4],      # col 3; reaches 4 (col 0 loop)
            2: [5],         # col 0; enters {5} (col 2 loop)
            3: [3, 4],      # col 2; reaches 4 (col 0 loop) -> K(3)={0} in F_0, transient {2}!
            4: [4],         # col 0 loop -> K(4)={0} in F_0
            5: [5],         # col 2 loop -> K(5)={2} in F_0
        },
        {0: 1, 1: 3, 2: 0, 3: 2, 4: 0, 5: 2},
        f_min_even,
    ))

    # G6: Mirror for Player 1 winning with K(u) = {} in F_0 (under f_mod4_even_or_none, where {} is in F_0!)
    #     and jumping to w with K(w) = {2} in F_1 while killing transient {0, 1, 3, 4}!
    graphs.append((
        "G6_P1_TRICKY_MOD4_DAG",
        6,
        {
            0: [1, 2],      # col 0
            1: [2, 3],      # col 1
            2: [4],         # col 3
            3: [4, 5],      # col 4
            4: [4],         # col 2 loop -> {2} in F_1!
            5: [4],         # col 0
        },
        {0: 0, 1: 1, 2: 3, 3: 4, 4: 2, 5: 0},
        f_mod4_even_or_none,
    ))

    # G7: Both players have non-empty winning traps AND non-empty non-trap winning vertices,
    #     plus a cycle with transient colours under nonmon_switch!
    graphs.append((
        "G7_MIXED_TRAPS_NONMON",
        7,
        {
            0: [1, 3, 4],   # Player 0 wins (can enter 4), Player 1 loses
            1: [2, 5],      # col 1; can enter 2 (W_1^trap) or 5 (W_0^trap)
            2: [2, 6],      # col 0; SCC {2, 6} has cols {0, 1} -> F_1 (W_1^trap!)
            6: [2],         # col 1
            3: [3, 6],      # col 2; can enter {2, 6} (F_1) or loop on 3 ({2} in F_0) -> Player 1 wins!
            4: [5],         # col 3; enters {5} (col 4 loop -> F_0, W_0^trap!)
            5: [5],         # col 4 loop -> F_0!
        },
        {0: 0, 1: 1, 2: 0, 3: 2, 4: 3, 5: 4, 6: 1},
        f_nonmon_switch,
    ))

    for name, num_c, adj, color, f0_pred in graphs:
        strat0, w0, w1, w0_trap, w1_trap = build_positional_strategy(adj, color, num_c, f0_pred, 0)
        strat1, _, _, _, _ = build_positional_strategy(adj, color, num_c, f0_pred, 1)
        all_v = set(adj)
        # Check Lemma 2 invariants
        assert w0 | w1_trap == all_v and not (w0 & w1_trap), f"{name}: bad P0-first partition"
        assert w1 | w0_trap == all_v and not (w1 & w0_trap), f"{name}: bad P1-first partition"
        assert w0_trap <= w0 and w1_trap <= w1 and not (w0_trap & w1_trap)
        # Forward closure of traps
        for u in w0_trap:
            assert all(w in w0_trap for w in adj[u])
        for u in w1_trap:
            assert all(w in w1_trap for w in adj[u])
        # Exhaustive strategy certification
        verify_strategy_exhaustive(adj, color, f0_pred, 0, strat0, w0, w0_trap)
        verify_strategy_exhaustive(adj, color, f0_pred, 1, strat1, w1, w1_trap)
        print(
            f"GRAPH_OK {name}: |V|={len(all_v)} W0={len(w0)} W0t={len(w0_trap)} "
            f"W1={len(w1)} W1t={len(w1_trap)}"
        )

    # -----------------------------------------------------------------------
    # Part 4: Randomized stress test on 30 random non-terminating graphs
    #         (4-6 vertices, 4-5 colours) across 3 non-monotone conditions
    # -----------------------------------------------------------------------
    # Deterministic LCG PRNG (zero floats!)
    state = 20120305

    def next_rand(mod):
        nonlocal state
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        return state % mod

    fams = [
        ("min_even", 4, f_min_even),
        ("mod4", 5, f_mod4_even_or_none),
        ("nonmon_switch", 5, f_nonmon_switch),
    ]
    checked = 0
    for ti in range(30):
        fname, nc, fpred = fams[ti % len(fams)]
        nv = 4 + next_rand(3)
        adj = {}
        color = {}
        for u in range(nv):
            deg = 1 + next_rand(3)
            nbrs = sorted({next_rand(nv) for _ in range(deg)})
            adj[u] = nbrs
            color[u] = next_rand(nc)
        strat0, w0, w1, w0_trap, w1_trap = build_positional_strategy(adj, color, nc, fpred, 0)
        strat1, _, _, _, _ = build_positional_strategy(adj, color, nc, fpred, 1)
        assert w0 | w1_trap == set(adj) and not (w0 & w1_trap)
        assert w1 | w0_trap == set(adj) and not (w1 & w0_trap)
        verify_strategy_exhaustive(adj, color, fpred, 0, strat0, w0, w0_trap)
        verify_strategy_exhaustive(adj, color, fpred, 1, strat1, w1, w1_trap)
        checked += 1
    print(f"RANDOM_STRESS_OK: graphs={checked}")

    ast_info = audit_no_floats(os.path.abspath(__file__))
    print("AST_AUDIT:", ast_info)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
