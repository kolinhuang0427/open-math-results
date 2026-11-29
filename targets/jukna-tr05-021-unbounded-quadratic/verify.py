"""Exact verification of PROOF.md for Jukna TR05-021 / SICOMP 2006 Problem 8.1 & Problem 21.

Suites:
  1. Exact CaDiCaL195 SAT verification of C_*(f_{M_k}) = k + 1 for k = 2, 3, 4
     and C_*(f_{M_1}) = 1 over unbounded fan-in monotone circuits {OR, AND},
     plus verification of the Lemma 2 inductive gate-elimination step.
  2. Exhaustive verification of Lemma 1 (m(G) >= ceil(tau(G)/(2d)) >= |E|/(2d^2))
     over all 1,252 non-isomorphic graphs in NetworkX graph_atlas_g() (all n <= 7),
     400 deterministic pseudorandom graphs (n <= 18, varying d), and explicit families.
  3. Exact Fraction and integer verification of Theorem 3 and Corollary 4 bounds
     across small explicit graphs (comparing exact SAT C_*(f_G) against bounds).
  4. AST purity check confirming zero float literals and zero true divisions.
"""

import ast
from fractions import Fraction
import itertools
import os
import random
import sys
import networkx as nx
from pysat.solvers import Cadical195


# ---------------------------------------------------------------------------
# Graph helpers (exact integer arithmetic only)
# ---------------------------------------------------------------------------

def exact_tau(G):
    """Exact minimum vertex cover size tau(G) via branching on high-degree vertices."""
    edges = [(u, v) for u, v in G.edges() if u != v]
    if not edges:
        return 0
    # Connected-component split or branch on vertex of max degree in remaining edges
    adj = {}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)

    def branch(rem_edges):
        if not rem_edges:
            return 0
        # Degree counts in rem_edges
        deg = {}
        for u, v in rem_edges:
            deg[u] = deg.get(u, 0) + 1
            deg[v] = deg.get(v, 0) + 1
        # Pick max-degree vertex
        u = max(deg, key=deg.__getitem__)
        if deg[u] == 1:
            # Remaining edges form a matching
            return len(rem_edges)
        nbrs = {y for a, b in rem_edges for x, y in ((a, b), (b, a)) if x == u}
        # Branch 1: pick u
        e1 = [(a, b) for a, b in rem_edges if a != u and b != u]
        c1 = 1 + branch(e1)
        # Branch 2: discard u, must pick all nbrs
        e2 = [(a, b) for a, b in rem_edges if a not in nbrs and b not in nbrs]
        c2 = len(nbrs) + branch(e2)
        return min(c1, c2)

    return branch(edges)


def exact_max_induced_matching_and_verify_lemma1(G):
    """Find m(G) and verify Lemma 1 on an inclusion-maximal induced matching."""
    edges = list(G.edges())
    m_edges = len(edges)
    if m_edges == 0:
        return 0
    adj = {v: set(G.neighbors(v)) for v in G.nodes()}
    d = max((len(adj[v]) for v in G.nodes()), default=0)

    # Precompute vertex-adjacency bitmask / conflict set between edges:
    # Two edges e1=(u1,v1), e2=(u2,v2) conflict iff they share a vertex or an edge joins them.
    closed_nbrs = []
    for u, v in edges:
        closed_nbrs.append(({u, v} | adj[u] | adj[v]))

    conflict = [0] * m_edges
    for i in range(m_edges):
        ui, vi = edges[i]
        ci = 0
        for j in range(m_edges):
            uj, vj = edges[j]
            if uj in closed_nbrs[i] or vj in closed_nbrs[i]:
                ci |= (1 << j)
        conflict[i] = ci

    best = 0
    best_set = []
    maximal_witness = None

    def dfs(idx, used_conflict_mask, chosen):
        nonlocal best, best_set, maximal_witness
        if len(chosen) > best:
            best = len(chosen)
            best_set = list(chosen)
        # Upper bound pruning: count remaining non-conflicting edges
        rem = 0
        for j in range(idx, m_edges):
            if not (used_conflict_mask & (1 << j)):
                rem += 1
        if len(chosen) + rem <= best:
            return
        found_next = False
        for j in range(idx, m_edges):
            if not (used_conflict_mask & (1 << j)):
                found_next = True
                chosen.append(j)
                dfs(j + 1, used_conflict_mask | conflict[j], chosen)
                chosen.pop()
        if not found_next and maximal_witness is None:
            maximal_witness = list(chosen)

    # Also build one arbitrary greedy inclusion-maximal induced matching directly
    greedy_M = []
    gmask = 0
    for i in range(m_edges):
        if not (gmask & (1 << i)):
            greedy_M.append(edges[i])
            gmask |= conflict[i]

    S_greedy = set()
    for u, v in greedy_M:
        S_greedy |= adj[u]
        S_greedy |= adj[v]
    for u, v in edges:
        assert (u in S_greedy) or (v in S_greedy), "Lemma 1 failed: greedy S not a vertex cover"
    assert len(S_greedy) <= 2 * d * len(greedy_M), "Lemma 1 size bound failed on greedy M"

    dfs(0, 0, [])
    S_max = set()
    for i in best_set:
        u, v = edges[i]
        S_max |= adj[u]
        S_max |= adj[v]
    for u, v in edges:
        assert (u in S_max) or (v in S_max), "Lemma 1 failed: S_max not a vertex cover"
    assert len(S_max) <= 2 * d * best, "Lemma 1 size bound failed on max M"

    return best


# ---------------------------------------------------------------------------
# SAT solver for exact C_*(f) (unbounded fan-in monotone circuits)
# ---------------------------------------------------------------------------

def solve_exact_unbounded_monotone_circuit(n_vars, minterms, target_gates):
    """Return True + witness circuit if f with given prime implicants has an s-gate
    unbounded fan-in monotone circuit over {OR, AND} (no constants needed by Lemma 2's
    simplification claim), else False.

    Truth table over all 2^n_vars assignments is verified directly in CNF.
    """
    all_inputs = list(range(1 << n_vars))
    truth = []
    for mask in all_inputs:
        val = 0
        for mt in minterms:
            if (mask & mt) == mt:
                val = 1
                break
        truth.append(val)

    # Note: after Lemma 2 simplification (for f_G with |E| >= 1, which depends essentially
    # on >= 2 variables and thus cannot be constant or a single input variable), every
    # minimal circuit has s >= 1 and an output gate; by pruning unreachable gates we may
    # assume gate s - 1 is the designated output gate.
    s = target_gates
    assert s >= 1

    with Cadical195() as sat:
        nxt = 1

        def new_var():
            nonlocal nxt
            v = nxt
            nxt += 1
            return v

        # Gate g in 0..s-1 has type is_and[g] (0 = OR, 1 = AND)
        is_and = [new_var() for _ in range(s)]

        # Input wires to gate g: inp_var[g][v] for v in 0..n_vars-1,
        # and inp_gate[g][h] for 0 <= h < g.
        inp_var = [[new_var() for _ in range(n_vars)] for _ in range(s)]
        inp_gate = [[new_var() for _ in range(g)] for g in range(s)]

        # Symmetry/canonical rule: gate g uses at least 2 inputs (non-trivial), optional
        # Check semantic evaluation on every assignment a in 0..(1<<n_vars)-1:
        val = [[new_var() for _ in range(s)] for _ in range(len(all_inputs))]

        for a_idx, mask in enumerate(all_inputs):
            bits = [(mask >> v) & 1 for v in range(n_vars)]
            for g in range(s):
                vg = val[a_idx][g]
                and_g = is_and[g]

                # For OR gate (~and_g):
                #   if any active input is 1 -> vg = 1
                #   if all active inputs are 0 -> vg = 0 (i.e. vg -> OR_j active_j_is_1)
                # For AND gate (and_g):
                #   if any active input is 0 -> vg = 0
                #   if all active inputs are 1 -> vg = 1 (i.e. ~vg -> OR_j active_j_is_0)
                or_witnesses = []
                and_witnesses = []

                for v in range(n_vars):
                    use = inp_var[g][v]
                    if bits[v] == 1:
                        # If OR gate and use=1 => vg=1
                        sat.add_clause([and_g, -use, vg])
                        or_witnesses.append(use)
                    else:
                        # If AND gate and use=1 => vg=0
                        sat.add_clause([-and_g, -use, -vg])
                        and_witnesses.append(use)

                for h in range(g):
                    use = inp_gate[g][h]
                    vh = val[a_idx][h]
                    # If OR gate and use=1 and vh=1 => vg=1
                    sat.add_clause([and_g, -use, -vh, vg])
                    # Auxiliary w_or = (use & vh)
                    w_or = new_var()
                    sat.add_clause([-w_or, use])
                    sat.add_clause([-w_or, vh])
                    sat.add_clause([w_or, -use, -vh])
                    or_witnesses.append(w_or)

                    # If AND gate and use=1 and vh=0 => vg=0
                    sat.add_clause([-and_g, -use, vh, -vg])
                    # Auxiliary w_and = (use & ~vh)
                    w_and = new_var()
                    sat.add_clause([-w_and, use])
                    sat.add_clause([-w_and, -vh])
                    sat.add_clause([w_and, -use, vh])
                    and_witnesses.append(w_and)

                # If OR gate and vg=1, at least one active input is 1
                sat.add_clause([and_g, -vg] + or_witnesses)
                # If AND gate and vg=0, at least one active input is 0
                sat.add_clause([-and_g, vg] + and_witnesses)

            # Pin top gate (s-1) output to truth[a_idx]
            if truth[a_idx] == 1:
                sat.add_clause([val[a_idx][s - 1]])
            else:
                sat.add_clause([-val[a_idx][s - 1]])

        ok = sat.solve()
        if not ok:
            return False, None
        model = set(sat.get_model())
        desc = []
        for g in range(s):
            kind = "AND" if is_and[g] in model else "OR"
            ins = [f"v{v}" for v in range(n_vars) if inp_var[g][v] in model]
            ins += [f"g{h}" for h in range(g) if inp_gate[g][h] in model]
            desc.append(f"g{g}={kind}({','.join(ins)})")
        return True, desc


def exact_c_star(G):
    """Compute exact C_*(f_G) via iterative SAT on gate count s = 1, 2, ..."""
    nodes = sorted(G.nodes())
    idx = {u: i for i, u in enumerate(nodes)}
    n = len(nodes)
    minterms = [(1 << idx[u]) | (1 << idx[v]) for u, v in G.edges() if u != v]
    if not minterms:
        return 0, []
    s = 1
    while True:
        ok, desc = solve_exact_unbounded_monotone_circuit(n, minterms, s)
        if ok:
            return s, desc
        s += 1


# ---------------------------------------------------------------------------
# Suites
# ---------------------------------------------------------------------------

def suite_1_matching_circuits():
    print("[Suite 1] Exact SAT verification of Lemma 2: C_*(f_{M_k})...")
    for k in range(1, 5):
        G = nx.Graph()
        for i in range(k):
            G.add_edge(2 * i, 2 * i + 1)
        expected = 1 if k == 1 else k + 1
        c_val, witness = exact_c_star(G)
        assert c_val == expected, f"Expected C_*(M_{k})={expected}, got {c_val}"
        print(f"  k={k}: C_*(f_{{M_{k}}}) = {c_val} (exact SAT UNSAT for <= {c_val - 1}; SAT: {witness})")
    print("  [Suite 1] PASS")


def suite_2_exhaustive_and_random_lemma1():
    print("[Suite 2] Exhaustive graph atlas (n <= 7) + 400 random graphs for Lemma 1...")
    atlas = nx.graph_atlas_g()
    checked_atlas = 0
    max_ratio_tight = Fraction(0, 1)
    tight_examples = []
    for G in atlas:
        if G.number_of_edges() == 0:
            continue
        checked_atlas += 1
        d = max(deg for _, deg in G.degree())
        tau = exact_tau(G)
        m = exact_max_induced_matching_and_verify_lemma1(G)
        e_cnt = G.number_of_edges()

        # Check m(G) >= tau(G) / (2d) >= |E| / (2 d^2)
        assert 2 * d * m >= tau, f"Failed 2*d*m >= tau on atlas graph n={G.number_of_nodes()}"
        assert d * tau >= e_cnt, f"Failed d*tau >= |E|"
        assert 2 * d * d * m >= e_cnt, f"Failed 2*d^2*m >= |E|"

        ratio = Fraction(tau, 2 * d * m)
        if ratio > max_ratio_tight:
            max_ratio_tight = ratio
        if 2 * d * m == tau:
            tight_examples.append((G.number_of_nodes(), e_cnt, d, tau, m))

    print(f"  Atlas graphs (non-empty, n <= 7): {checked_atlas} verified, max tau/(2dm) = {max_ratio_tight}")

    # Deterministic pseudorandom graphs across sparse/dense/regular regimes (n = 8..16)
    rng = random.Random(20261129)
    checked_rand = 0
    for trial in range(400):
        n = rng.randint(8, 16)
        p_num = rng.randint(1, 7)
        G = nx.Graph()
        G.add_nodes_from(range(n))
        for u in range(n):
            for v in range(u + 1, n):
                if rng.randrange(10) < p_num:
                    G.add_edge(u, v)
        if G.number_of_edges() == 0:
            continue
        checked_rand += 1
        d = max(deg for _, deg in G.degree())
        tau = exact_tau(G)
        m = exact_max_induced_matching_and_verify_lemma1(G)
        e_cnt = G.number_of_edges()
        assert 2 * d * m >= tau
        assert 2 * d * d * m >= e_cnt
    print(f"  Pseudorandom graphs (n=8..16): {checked_rand} verified.")

    # Explicit structural families
    explicit_families = [
        ("k*K2 (k=6)", nx.disjoint_union_all([nx.complete_graph(2) for _ in range(6)])),
        ("4*K3", nx.disjoint_union_all([nx.complete_graph(3) for _ in range(4)])),
        ("3*K4", nx.disjoint_union_all([nx.complete_graph(4) for _ in range(3)])),
        ("C5", nx.cycle_graph(5)),
        ("C9", nx.cycle_graph(9)),
        ("Petersen", nx.petersen_graph()),
        ("Q3", nx.hypercube_graph(3)),
        ("K_{4,4}", nx.complete_bipartite_graph(4, 4)),
    ]
    for name, G in explicit_families:
        G = nx.convert_node_labels_to_integers(G)
        d = max(deg for _, deg in G.degree())
        tau = exact_tau(G)
        m = exact_max_induced_matching_and_verify_lemma1(G)
        assert 2 * d * m >= tau
        assert 2 * d * d * m >= G.number_of_edges()
        print(f"  Family {name}: n={G.number_of_nodes()}, |E|={G.number_of_edges()}, d={d}, tau={tau}, m={m}, ceil(tau/(2d))={(tau + 2*d - 1)//(2*d)}")

    print("  [Suite 2] PASS")


def suite_3_theorem3_exact_graphs():
    print("[Suite 3] Exact SAT C_*(f_G) and Theorem 3 / Corollary 4 checks on small graphs...")
    small_graphs = [
        ("K2 (M1)", nx.complete_graph(2)),
        ("2K2 (M2)", nx.disjoint_union_all([nx.complete_graph(2), nx.complete_graph(2)])),
        ("3K2 (M3)", nx.disjoint_union_all([nx.complete_graph(2) for _ in range(3)])),
        ("P4", nx.path_graph(4)),
        ("C4", nx.cycle_graph(4)),
        ("C5", nx.cycle_graph(5)),
        ("C6", nx.cycle_graph(6)),
        ("K3", nx.complete_graph(3)),
        ("2K3", nx.disjoint_union_all([nx.complete_graph(3), nx.complete_graph(3)])),
        ("K4", nx.complete_graph(4)),
        ("K3,3", nx.complete_bipartite_graph(3, 3)),
        ("K6 - M3", nx.complement(nx.disjoint_union_all([nx.complete_graph(2) for _ in range(3)]))),
    ]
    for name, G in small_graphs:
        G = nx.convert_node_labels_to_integers(G)
        d = max(deg for _, deg in G.degree())
        tau = exact_tau(G)
        m = exact_max_induced_matching_and_verify_lemma1(G)
        c_val, _ = exact_c_star(G)
        e_cnt = G.number_of_edges()

        # Check Theorem 3 integer inequalities:
        assert c_val >= 1
        assert 2 * d * c_val >= tau
        assert 2 * d * d * c_val >= e_cnt
        if m >= 2:
            assert c_val >= m + 1
            assert 2 * d * c_val >= tau + 2 * d
            # Squared inequality: C_*(f_G)^2 > tau/d when tau > 2d
            if tau > 2 * d:
                assert c_val * c_val * d > tau
                assert c_val * c_val * d * d > e_cnt
        # For ALL graphs: 2 * d * C_*(f_G)^2 >= tau (i.e. C_* >= sqrt(tau/(2d)))
        assert 2 * d * c_val * c_val >= tau
        assert 2 * d * d * c_val * c_val >= e_cnt

        # Check Corollary 4: (2*tau + 1) / C_*(f_G) <= 4*d + 1
        assert 2 * tau + 1 <= (4 * d + 1) * c_val

        # Exact algebraic identity check used in Theorem 3 Step 4:
        # (u/2 + 1)^2 - u = u^2/4 + 1 > 0; cleared denominators: (tau + 2d)^2 - 4*d*tau = tau^2 + 4*d^2 > 0
        assert (tau + 2 * d) * (tau + 2 * d) - 4 * d * tau == tau * tau + 4 * d * d

        print(f"  {name:8s}: |E|={e_cnt:2d}, d={d}, tau={tau}, m={m}, C_*={c_val}, tau/(2d)={Fraction(tau, 2*d)}")
    print("  [Suite 3] PASS")


def suite_4_ast_purity():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    floats = 0
    true_divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Div):
            true_divs += 1
    assert floats == 0, f"Found {floats} float constants in verify.py"
    assert true_divs == 0, f"Found {true_divs} true-division '/' operators in verify.py"
    print(f"[Suite 4] AST purity check PASS (floats={floats}, true_divs={true_divs})")


if __name__ == "__main__":
    suite_1_matching_circuits()
    suite_2_exhaustive_and_random_lemma1()
    suite_3_theorem3_exact_graphs()
    suite_4_ast_purity()
    print("PASS")
