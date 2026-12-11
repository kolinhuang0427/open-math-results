"""Exact mechanized verifier for the collapse of k-set redundant Delta-balanced
branching programs (Jukna-Zak, ECCC TR01-039, Section 4.3, p. 15).

Checks:
1. Core 3-point Pigeonhole / Majority-XOR decomposition on all 16 two-bit functions.
2. Theorem 1 (literal TR01-039 Definition 4.1 + Section 4.3, k=2, Delta=1):
   exhaustively constructs and verifies 0-balanced 2-set redundant splitting trees
   on |F| = 2^(n-1) for ALL 16 functions (n=2), ALL 256 functions (n=3), and ALL
   65,536 functions (n=4).
3. Theorems 2 & 3 (strict Section 3.2 program-consistent + exact full-node-reachability
   collapse, P*_t): constructs the literal branching program DAG P*_t from an input
   unrestricted BP P_f, and independently verifies every TR01-039 axiom (DAG structure,
   exact computation on all 2^n inputs, exact node-size bound, exact full-node
   reachability F_sigma, exact XOR formula f_sigma, Section 3.1 canonical decision tree
   unfolding/deletion/contraction, Section 3.2 splitting-tree extension, 0-balance via
   exact Fraction arithmetic, and Section 4.3 k=2 redundancy over all 2^n inputs) on:
   - all 16 functions on n=2 (t=1),
   - all 256 functions on n=3 (t=1),
   - constant functions on n=2, 3, 4,
   - Clique_{4,3} (N=6 variables) for t=1, 2, 3 (Delta = 1, 1/2, 1/5),
   - Clique_{5,3} (N=10 variables) for t=1, 2 (Delta = 1, 1/2),
   - Pointer function pi_8 (n=8 variables) for t=1, 2,
   - Ajtai's function (TR01-039 Example 4.5, n=6 and n=8) for t=1, 2,
   - Majority MAJ_6 and Parity PARITY_6 (n=6) for t=1, 2, 3.
4. Sharpness contrast (k=1 vs k=2): verifies TR01-039 Corollary 4.8 strong stability
   witnesses for Clique_{4,3} (k_stab=1) and Clique_{9,4} (k_stab=2).
5. Exact integer density and size-factor inequalities for representative rational Delta in (0, 1].

Arithmetic discipline: exact int and Fraction only; zero float/complex/Div/Pow/pow/random.
"""

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
import itertools


def ipow(base: int, exp: int) -> int:
    """Exact integer exponentiation without ** or pow()."""
    if exp < 0:
        raise ValueError("negative exponent")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def maj3(a: int, b: int, c: int) -> int:
    """Exact majority of three bits."""
    return 1 if (a + b + c) >= 2 else 0


# ---------------------------------------------------------------------------
# Data structures for branching programs and decision trees (TR01-039 Sec 2-4)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class BPNode:
    """A node in a branching program.
    If sink_val is not None (0 or 1), this is a sink node.
    Otherwise, var is in [0, n-1] and child0, child1 are integer node IDs.
    """
    var: int
    child0: int
    child1: int
    sink_val: int | None = None


@dataclass
class BranchingProgram:
    """Branching program P = (V, E) on n Boolean variables x_0, ..., x_{n-1}."""
    n: int
    source: int
    nodes: list[BPNode]

    def size(self) -> int:
        return len(self.nodes)

    def assert_valid_dag(self) -> None:
        m = len(self.nodes)
        assert 0 <= self.source < m
        sinks_seen = set()
        indeg = [0] * m
        adj: list[list[int]] = [[] for _ in range(m)]
        for u, nd in enumerate(self.nodes):
            if nd.sink_val is not None:
                assert nd.sink_val in (0, 1)
                sinks_seen.add(nd.sink_val)
            else:
                assert 0 <= nd.var < self.n
                assert 0 <= nd.child0 < m and 0 <= nd.child1 < m
                adj[u].append(nd.child0)
                adj[u].append(nd.child1)
                indeg[nd.child0] += 1
                indeg[nd.child1] += 1
        assert sinks_seen == {0, 1}, f"Expected both 0- and 1-sinks, got {sinks_seen}"
        # Kahn's topological sort to prove acyclicity
        q = deque(u for u in range(m) if indeg[u] == 0)
        visited = 0
        while q:
            u = q.popleft()
            visited += 1
            for w in adj[u]:
                indeg[w] -= 1
                if indeg[w] == 0:
                    q.append(w)
        assert visited == m, "Branching program graph contains a cycle"

    def trace(self, x: int) -> tuple[int, list[int]]:
        """Evaluate P on input bitmask x (bit i is x_i), returning (output, path_nodes)."""
        u = self.source
        path = [u]
        while True:
            nd = self.nodes[u]
            if nd.sink_val is not None:
                return nd.sink_val, path
            bit = (x >> nd.var) & 1
            u = nd.child1 if bit else nd.child0
            path.append(u)

    def eval_input(self, x: int) -> int:
        val, _ = self.trace(x)
        return val


@dataclass
class DTNode:
    """A node in a decision tree T."""
    var: int = -1
    child0: "DTNode | None" = None
    child1: "DTNode | None" = None
    label: int | None = None  # 0 or 1 for leaves


def eval_dt(root: DTNode, x: int) -> tuple[int, list[tuple[DTNode, int]]]:
    """Evaluate decision tree T on input x, returning (label, list of (node, var) tested)."""
    cur = root
    path: list[tuple[DTNode, int]] = []
    while cur.label is None:
        assert cur.child0 is not None and cur.child1 is not None
        path.append((cur, cur.var))
        bit = (x >> cur.var) & 1
        cur = cur.child1 if bit else cur.child0
    return cur.label, path


def eval_dt_label(root: DTNode, x: int) -> int:
    cur = root
    while cur.label is None:
        assert cur.child0 is not None and cur.child1 is not None
        bit = (x >> cur.var) & 1
        cur = cur.child1 if bit else cur.child0
    return cur.label


def dt_leaf_depths(root: DTNode) -> list[tuple[DTNode, int, list[tuple[DTNode, int, int]]]]:
    """Return list of (leaf_node, depth, [(internal_node, var, bit_taken), ...])."""
    out: list[tuple[DTNode, int, list[tuple[DTNode, int, int]]]] = []

    def dfs(node: DTNode, depth: int, branch: list[tuple[DTNode, int, int]]) -> None:
        if node.label is not None:
            out.append((node, depth, list(branch)))
            return
        assert node.child0 is not None and node.child1 is not None
        branch.append((node, node.var, 0))
        dfs(node.child0, depth + 1, branch)
        branch.pop()
        branch.append((node, node.var, 1))
        dfs(node.child1, depth + 1, branch)
        branch.pop()

    dfs(root, 0, [])
    return out


# ---------------------------------------------------------------------------
# Independent verifier for TR01-039 splitting tree & k-set redundancy axioms
# ---------------------------------------------------------------------------

def verify_splitting_tree_independent(
    n: int,
    f_table: list[int],
    F: set[int],
    T: DTNode,
    I_set: set[int],
    k: int,
    delta_num: int,
    delta_den: int,
    canonical_prefix: DTNode | None = None,
) -> tuple[int, Fraction]:
    """Independently verify all TR01-039 conditions on decision tree T for class F:
    - Every leaf of T is reached by EXACTLY ONE input from F.
    - T is read-once on every branch (no repeated tests).
    - d_ave(T) <= Delta + d_min(T) (exact Fraction check).
    - T(a) = f(a) for all a in F.
    - |I_set| <= k and EVERY branch of T has a test node u labeled x_i (i in I_set)
      such that for EVERY a in {0,1}^n reaching u from root of T, T(a_{i->0}) = T(a_{i->1}).
    - If canonical_prefix is provided, verify T is a valid Section 3.2 extension of it
      (top prefix matches canonical_prefix, extensions test only untested bits and inherit
      leaf labels).
    Returns (d_min, d_ave).
    """
    assert len(I_set) <= k
    assert len(F) >= 2
    N_all = 1 << n

    # Check Section 3.2 extension from canonical_prefix if given
    if canonical_prefix is not None:
        def check_prefix(pref: DTNode, ext: DTNode, tested: set[int]) -> None:
            if pref.label is not None:
                # Every leaf in ext must have label == pref.label and test only bits not in tested
                def check_sub(nd: DTNode, loc_tested: set[int]) -> None:
                    if nd.label is not None:
                        assert nd.label == pref.label, "Extension altered canonical leaf label"
                        return
                    assert nd.var not in loc_tested, "Extension re-tested a variable from prefix"
                    assert nd.child0 is not None and nd.child1 is not None
                    loc_tested.add(nd.var)
                    check_sub(nd.child0, loc_tested)
                    check_sub(nd.child1, loc_tested)
                    loc_tested.remove(nd.var)
                check_sub(ext, set(tested))
                return
            assert ext.label is None and ext.var == pref.var, "Tree does not match canonical prefix"
            assert pref.child0 is not None and pref.child1 is not None
            assert ext.child0 is not None and ext.child1 is not None
            tested.add(pref.var)
            check_prefix(pref.child0, ext.child0, tested)
            check_prefix(pref.child1, ext.child1, tested)
            tested.remove(pref.var)
        check_prefix(canonical_prefix, T, set())

    leaves = dt_leaf_depths(T)
    assert len(leaves) == len(F), f"Leaf count {len(leaves)} != |F|={len(F)}"

    # Map each leaf id to inputs from F reaching it, and check read-once
    leaf_hits: dict[int, list[int]] = {id(lf): [] for lf, _, _ in leaves}
    for a in F:
        cur = T
        seen_vars: set[int] = set()
        while cur.label is None:
            assert cur.var not in seen_vars, "Repeated test on branch"
            seen_vars.add(cur.var)
            assert cur.child0 is not None and cur.child1 is not None
            bit = (a >> cur.var) & 1
            cur = cur.child1 if bit else cur.child0
        leaf_hits[id(cur)].append(a)
        assert cur.label == f_table[a], f"T does not respect f on a={a}"

    for lf, _, br in leaves:
        hits = leaf_hits[id(lf)]
        assert len(hits) == 1, f"Leaf reached by {len(hits)} inputs from F (expected 1)"
        vars_on_branch = [v for _, v, _ in br]
        assert len(vars_on_branch) == len(set(vars_on_branch)), "Repeated test on branch"

    # Balance check with exact Fraction arithmetic
    depths = [d for _, d, _ in leaves]
    d_min = min(depths)
    d_ave = Fraction(sum(depths), len(depths))
    delta_frac = Fraction(delta_num, delta_den)
    assert d_ave <= delta_frac + d_min, f"Not Delta-balanced: d_ave={d_ave}, d_min={d_min}, Delta={delta_frac}"

    # Precompute T(x) on ALL 2^n inputs and the nodes reached by each x in {0,1}^n
    t_vals = [0] * N_all
    node_reach: dict[int, list[int]] = {}
    for x in range(N_all):
        cur = T
        while cur.label is None:
            nid = id(cur)
            if nid not in node_reach:
                node_reach[nid] = []
            node_reach[nid].append(x)
            assert cur.child0 is not None and cur.child1 is not None
            bit = (x >> cur.var) & 1
            cur = cur.child1 if bit else cur.child0
        t_vals[x] = cur.label

    # Check Section 4.3 k-set redundancy condition on EVERY branch of T
    # Cache which internal nodes u satisfy: u.var in I_set and for all a reaching u, T(a_{i->0}) = T(a_{i->1})
    red_node_ok: dict[int, bool] = {}
    for _, _, br in leaves:
        branch_ok = False
        for nd, var, _ in br:
            if var not in I_set:
                continue
            nid = id(nd)
            if nid not in red_node_ok:
                ok = True
                for a in node_reach.get(nid, []):
                    a0 = a & ~(1 << var)
                    a1 = a | (1 << var)
                    if t_vals[a0] != t_vals[a1]:
                        ok = False
                        break
                red_node_ok[nid] = ok
            if red_node_ok[nid]:
                branch_ok = True
                break
        assert branch_ok, "Branch lacks a redundant test on any i in I_set"

    return d_min, d_ave


# ---------------------------------------------------------------------------
# Section 3.1 Canonical Decision Tree T_{F, v} unfolding directly from P
# ---------------------------------------------------------------------------

def build_canonical_dt_from_bp(P: BranchingProgram, v: int, F: set[int]) -> DTNode:
    """Exact implementation of TR01-039 Section 3.1 (p. 4):
    Unfold P starting at v, run all inputs from F, delete unreached subtrees,
    and contract all non-branching (out-degree 1) edges."""
    assert len(F) >= 1

    def unfold(u: int, subF: list[int]) -> DTNode:
        nd = P.nodes[u]
        if nd.sink_val is not None:
            return DTNode(label=nd.sink_val)
        var = nd.var
        f0 = [a for a in subF if ((a >> var) & 1) == 0]
        f1 = [a for a in subF if ((a >> var) & 1) == 1]
        if not f0:
            # child0 subtree deleted -> edge (u, child1) is only edge -> contract
            return unfold(nd.child1, f1)
        if not f1:
            # child1 subtree deleted -> edge (u, child0) is only edge -> contract
            return unfold(nd.child0, f0)
        return DTNode(var=var, child0=unfold(nd.child0, f0), child1=unfold(nd.child1, f1))

    return unfold(v, sorted(F))


# ---------------------------------------------------------------------------
# Construction of strict Section 3.2 BP P*_t (Theorems 2 & 3)
# ---------------------------------------------------------------------------

class BPBuilder:
    """Mutable builder for a branching program with strictly 2 sinks (IDs 0 and 1)."""
    def __init__(self, n: int) -> None:
        self.n = n
        self.nodes: list[BPNode] = [
            BPNode(var=-1, child0=-1, child1=-1, sink_val=0),
            BPNode(var=-1, child0=-1, child1=-1, sink_val=1),
        ]

    def add_node(self, var: int, c0: int, c1: int) -> int:
        idx = len(self.nodes)
        self.nodes.append(BPNode(var=var, child0=c0, child1=c1, sink_val=None))
        return idx

    def embed_restricted(
        self,
        P_base: BranchingProgram,
        fixed_bits: dict[int, int],
        exit0: int,
        exit1: int,
    ) -> int:
        """Embed a fresh copy of P_base with variables in fixed_bits hardwired,
        redirecting 0-sinks to exit0 and 1-sinks to exit1. Returns entry node ID."""
        # First resolve each node in P_base through fixed_bits
        resolved: dict[int, int] = {}

        def resolve(u: int) -> int:
            if u in resolved:
                return resolved[u]
            nd = P_base.nodes[u]
            if nd.sink_val is not None:
                res = exit1 if nd.sink_val == 1 else exit0
                resolved[u] = res
                return res
            if nd.var in fixed_bits:
                nxt = nd.child1 if fixed_bits[nd.var] == 1 else nd.child0
                res = resolve(nxt)
                resolved[u] = res
                return res
            c0 = resolve(nd.child0)
            c1 = resolve(nd.child1)
            res = self.add_node(nd.var, c0, c1)
            resolved[u] = res
            return res

        return resolve(P_base.source)

    def embed_xor_f_sigma(
        self,
        P_f: BranchingProgram,
        sigma: tuple[str, ...],
        extra_fixed: dict[int, int],
        exit0: int,
        exit1: int,
    ) -> int:
        """Embed a fresh sub-BP computing f_sigma(z) = XOR_{alpha in A(sigma)} f(alpha, z)
        with extra_fixed variables additionally hardwired.
        Only tests variables outside {0, ..., 2*len(sigma)-1} union extra_fixed.
        """
        # Build A(sigma) as list of prefix assignments on {0, ..., 2*len(sigma)-1}
        choices_per_pair: list[list[tuple[int, int]]] = []
        for ch in sigma:
            if ch == "C":
                choices_per_pair.append([(1, 1)])
            else:
                assert ch == "Q"
                choices_per_pair.append([(0, 0), (0, 1), (1, 0)])
        alphas: list[dict[int, int]] = []
        for prod in itertools.product(*choices_per_pair):
            fixed = dict(extra_fixed)
            for idx_pair, (u_val, v_val) in enumerate(prod):
                fixed[2 * idx_pair] = u_val
                fixed[2 * idx_pair + 1] = v_val
            alphas.append(fixed)

        # Build backward from last alpha to first, maintaining 1-bit parity state
        # After last alpha: parity 0 -> exit0, parity 1 -> exit1
        cur0, cur1 = exit0, exit1
        for idx in range(len(alphas) - 1, 0, -1):
            # If incoming parity is 0: output b goes to cur_b
            new0 = self.embed_restricted(P_f, alphas[idx], cur0, cur1)
            # If incoming parity is 1: output b goes to cur_{1-b}
            new1 = self.embed_restricted(P_f, alphas[idx], cur1, cur0)
            cur0, cur1 = new0, new1
        # First alpha starts at parity 0
        return self.embed_restricted(P_f, alphas[0], cur0, cur1)

    def embed_maj_sigma(
        self,
        P_f: BranchingProgram,
        sigma: tuple[str, ...],
        n: int,
        f_table: list[int],
    ) -> int:
        """Embed P_{maj, sigma} computing MAJ(b_00, b_01, b_10) for f_sigma,
        testing ONLY variables in {2d+2, ..., n-1} (or 1 dummy node if constant).
        Returns dedicated non-sink entry node v_sigma.
        """
        d = len(sigma)
        u_var = 2 * d
        v_var = 2 * d + 1
        # Shared copy of P(f_sigma)_{1,0}
        e10 = self.embed_xor_f_sigma(P_f, sigma, {u_var: 1, v_var: 0}, 0, 1)
        # Copy 1 of P(f_sigma)_{0,1} (entered when b_00 = 0): 0 -> sink 0, 1 -> e10
        e01_from0 = self.embed_xor_f_sigma(P_f, sigma, {u_var: 0, v_var: 1}, 0, e10)
        # Copy 2 of P(f_sigma)_{0,1} (entered when b_00 = 1): 0 -> e10, 1 -> sink 1
        e01_from1 = self.embed_xor_f_sigma(P_f, sigma, {u_var: 0, v_var: 1}, e10, 1)
        # Copy of P(f_sigma)_{0,0}
        entry = self.embed_xor_f_sigma(P_f, sigma, {u_var: 0, v_var: 0}, e01_from0, e01_from1)
        if entry in (0, 1):
            # Constant v_sigma(w) == entry: insert 1 dedicated dummy node so v_sigma
            # is a non-sink node reached by EXACTLY F_sigma.
            if 2 * d + 2 < n:
                return self.add_node(2 * d + 2, entry, entry)
            # Degenerate 2d + 2 == n (empty w): test x_{i_sigma(empty)}
            b00 = eval_f_sigma_exact(n, f_table, sigma, 0, 0, 0)
            b01 = eval_f_sigma_exact(n, f_table, sigma, 0, 1, 0)
            test_var = v_var if b00 == b01 else u_var
            return self.add_node(test_var, entry, entry)
        return entry


def eval_f_sigma_exact(
    n: int,
    f_table: list[int],
    sigma: tuple[str, ...],
    u_val: int,
    v_val: int,
    w_bits: int,
) -> int:
    """Compute f_sigma(u_val, v_val, w_bits) using the closed-form XOR identity."""
    d = len(sigma)
    choices_per_pair: list[list[tuple[int, int]]] = []
    for ch in sigma:
        if ch == "C":
            choices_per_pair.append([(1, 1)])
        else:
            choices_per_pair.append([(0, 0), (0, 1), (1, 0)])
    acc = 0
    base_tail = (u_val << (2 * d)) | (v_val << (2 * d + 1)) | (w_bits << (2 * d + 2))
    for prod in itertools.product(*choices_per_pair):
        prefix = 0
        for idx_pair, (a_u, a_v) in enumerate(prod):
            prefix |= (a_u << (2 * idx_pair)) | (a_v << (2 * idx_pair + 1))
        acc ^= f_table[prefix | base_tail]
    return acc


def prune_unreachable(P: BranchingProgram, watch_nodes: dict[tuple[str, ...], int]) -> tuple[BranchingProgram, dict[tuple[str, ...], int]]:
    """Remove all non-sink nodes unreachable from P.source, keeping sinks 0 and 1."""
    reachable: set[int] = {0, 1}
    q = deque([P.source])
    reachable.add(P.source)
    while q:
        u = q.popleft()
        nd = P.nodes[u]
        if nd.sink_val is None:
            for w in (nd.child0, nd.child1):
                if w not in reachable:
                    reachable.add(w)
                    q.append(w)
    old_to_new: dict[int, int] = {0: 0, 1: 1}
    new_nodes: list[BPNode] = [P.nodes[0], P.nodes[1]]
    for u in range(2, len(P.nodes)):
        if u in reachable:
            old_to_new[u] = len(new_nodes)
            new_nodes.append(P.nodes[u])
    remapped: list[BPNode] = []
    for nd in new_nodes:
        if nd.sink_val is not None:
            remapped.append(nd)
        else:
            remapped.append(BPNode(nd.var, old_to_new[nd.child0], old_to_new[nd.child1], None))
    new_watch = {sig: old_to_new[u] for sig, u in watch_nodes.items()}
    return BranchingProgram(P.n, old_to_new[P.source], remapped), new_watch


def build_strict_relaxed_bp(
    P_f: BranchingProgram,
    f_table: list[int],
    t: int,
) -> tuple[BranchingProgram, dict[tuple[str, ...], int]]:
    """Construct P*_t (Theorems 2 & 3) for depth parameter t in {1, ..., n // 2}."""
    n = P_f.n
    assert 1 <= t <= n // 2

    # Special case: constant function (s == 0 or truth table constant)
    if len(set(f_table)) == 1:
        c = f_table[0]
        b = BPBuilder(n)
        v_root = b.add_node(0, c, c)
        P_const = BranchingProgram(n, v_root, b.nodes)
        return P_const, {(): v_root}

    b = BPBuilder(n)
    # Single shared copy of P_f for inputs outside A
    r_f = b.embed_restricted(P_f, {}, 0, 1)

    v_nodes: dict[tuple[str, ...], int] = {}

    def build_router(sigma: tuple[str, ...]) -> int:
        d = len(sigma)
        u_var = 2 * d
        v_var = 2 * d + 1
        # Build P_{maj, sigma} rooted at dedicated node v_sigma
        v_sig = b.embed_maj_sigma(P_f, sigma, n, f_table)
        v_nodes[sigma] = v_sig

        if d + 1 < t:
            nxt_C = build_router(sigma + ("C",))
            nxt_Q = build_router(sigma + ("Q",))
        else:
            nxt_C = r_f
            nxt_Q = r_f

        # Decision gadget on (u_var, v_var)
        if nxt_C == nxt_Q:
            # Optimized 4-node gadget when nxt_C == nxt_Q (e.g. t=1 or bottom level)
            u1 = b.add_node(u_var, v_sig, nxt_C)      # Case 1: u=0 -> F, u=1 -> out
            u2 = b.add_node(v_var, v_sig, nxt_C)      # Case 2a: v=0 -> F, v=1 -> out
            u4 = b.add_node(v_var, nxt_C, v_sig)      # Case 2b (u=0): v=1 -> F
            u3 = b.add_node(u_var, u4, u2)            # Case 2b: u XOR v = 1 -> F
            case1, case2a, case2b = u1, u2, u3
        else:
            # General 7-node 3-way gadget
            g2 = b.add_node(v_var, nxt_Q, nxt_C)
            g1 = b.add_node(u_var, v_sig, g2)         # Case 1
            g4 = b.add_node(u_var, nxt_Q, nxt_C)
            g3 = b.add_node(v_var, v_sig, g4)         # Case 2a
            g6 = b.add_node(v_var, nxt_Q, v_sig)
            g7 = b.add_node(v_var, v_sig, nxt_C)
            g5 = b.add_node(u_var, g6, g7)            # Case 2b
            case1, case2a, case2b = g1, g3, g5

        # Wire b_00, b_01, b_10 checks
        # Branch b_00 = 0, b_01 = 1 -> compute b_10: 0 -> case2a, 1 -> case2b
        r10_01 = b.embed_xor_f_sigma(P_f, sigma, {u_var: 1, v_var: 0}, case2a, case2b)
        # Branch b_00 = 1, b_01 = 0 -> compute b_10: 0 -> case2b, 1 -> case2a
        r10_10 = b.embed_xor_f_sigma(P_f, sigma, {u_var: 1, v_var: 0}, case2b, case2a)
        # Branch b_00 = 0 -> compute b_01: 0 -> case1, 1 -> r10_01
        r01_0 = b.embed_xor_f_sigma(P_f, sigma, {u_var: 0, v_var: 1}, case1, r10_01)
        # Branch b_00 = 1 -> compute b_01: 0 -> r10_10, 1 -> case1
        r01_1 = b.embed_xor_f_sigma(P_f, sigma, {u_var: 0, v_var: 1}, r10_10, case1)
        # Root of router: compute b_00
        return b.embed_xor_f_sigma(P_f, sigma, {u_var: 0, v_var: 0}, r01_0, r01_1)

    src = build_router(())
    P_raw = BranchingProgram(n, src, b.nodes)
    return prune_unreachable(P_raw, v_nodes)


def extend_canonical_to_splitting_tree(
    n: int,
    f_table: list[int],
    sigma: tuple[str, ...],
    canon: DTNode,
) -> DTNode:
    """Extend the Section 3.1 canonical tree T_{F_sigma, v_sigma} to a 0-balanced
    2-set redundant splitting tree T_sigma (Section 3.2)."""
    d = len(sigma)
    # Constant-function special case when canon is root test on x_0 for all of {0,1}^n
    if len(set(f_table)) == 1:
        c = f_table[0]
        def build_full(var_idx: int) -> DTNode:
            if var_idx == n:
                return DTNode(label=c)
            return DTNode(var=var_idx, child0=build_full(var_idx + 1), child1=build_full(var_idx + 1))
        return build_full(0)

    tail_vars = list(range(2 * d + 2, n))
    u_var = 2 * d
    v_var = 2 * d + 1

    if not tail_vars:
        # 2d + 2 == n: canon is already depth-1 test on x_{i_sigma(empty)}
        return canon

    def extend_node(nd: DTNode, assigned: dict[int, int]) -> DTNode:
        if nd.label is None:
            assert nd.child0 is not None and nd.child1 is not None
            a0 = dict(assigned)
            a0[nd.var] = 0
            a1 = dict(assigned)
            a1[nd.var] = 1
            return DTNode(
                var=nd.var,
                child0=extend_node(nd.child0, a0),
                child1=extend_node(nd.child1, a1),
            )
        # Leaf of canonical tree with label nd.label: test remaining tail_vars, then x_{i_sigma(w)}
        rem = [v for v in tail_vars if v not in assigned]
        leaf_label = nd.label

        def build_rem(idx: int, cur_assign: dict[int, int]) -> DTNode:
            if idx == len(rem):
                w_bits = 0
                for tv in tail_vars:
                    w_bits |= (cur_assign[tv] << (tv - (2 * d + 2)))
                b00 = eval_f_sigma_exact(n, f_table, sigma, 0, 0, w_bits)
                b01 = eval_f_sigma_exact(n, f_table, sigma, 0, 1, w_bits)
                test_var = v_var if b00 == b01 else u_var
                return DTNode(
                    var=test_var,
                    child0=DTNode(label=leaf_label),
                    child1=DTNode(label=leaf_label),
                )
            var = rem[idx]
            a0 = dict(cur_assign)
            a0[var] = 0
            a1 = dict(cur_assign)
            a1[var] = 1
            return DTNode(
                var=var,
                child0=build_rem(idx + 1, a0),
                child1=build_rem(idx + 1, a1),
            )

        return build_rem(0, assigned)

    return extend_node(canon, {})


# ---------------------------------------------------------------------------
# End-to-end strict verifier for a (P_f, f_table, t, Delta) instance
# ---------------------------------------------------------------------------

def verify_strict_instance(
    name: str,
    P_f: BranchingProgram,
    f_table: list[int],
    t: int,
    delta_num: int,
    delta_den: int,
) -> tuple[int, int, int]:
    """Build P*_t from P_f and independently verify ALL strict Section 3.2 + 4.3 axioms.
    Returns (size(P_f), size(P*_t), |A|).
    """
    n = P_f.n
    N_all = 1 << n
    P_f.assert_valid_dag()
    for x in range(N_all):
        assert P_f.eval_input(x) == f_table[x], f"Input P_f wrong on {x} for {name}"

    P_star, v_nodes = build_strict_relaxed_bp(P_f, f_table, t)
    P_star.assert_valid_dag()

    L = P_f.size()
    L_star = P_star.size()
    is_const = len(set(f_table)) == 1
    if is_const:
        assert L_star <= 3
    else:
        bound = (6 * ipow(4, t) - 9 * ipow(2, t) + 4) * L - 11
        assert L_star <= bound, f"{name}: size {L_star} > bound {bound}"
        if t == 1:
            assert L_star <= 10 * L - 14, f"{name}: t=1 size {L_star} > {10 * L - 14}"

    # Verify exact computation on ALL 2^n inputs AND collect exact full-node reach sets
    watch_to_sig = {u: sig for sig, u in v_nodes.items()}
    assert len(watch_to_sig) == len(v_nodes), "Class nodes are not distinct"
    reach_sets: dict[tuple[str, ...], set[int]] = {sig: set() for sig in v_nodes}
    for x in range(N_all):
        val, path = P_star.trace(x)
        assert val == f_table[x], f"{name}: P*_t wrong on input {x}"
        hit_sigs = [watch_to_sig[u] for u in path if u in watch_to_sig]
        assert len(hit_sigs) <= 1, f"{name}: input {x} reached multiple class nodes {hit_sigs}"
        if hit_sigs:
            reach_sets[hit_sigs[0]].add(x)

    # Verify sizes and |A| >= 2^{n - Delta} using exact integer exponentiation:
    # |A|^delta_den >= 2^(n * delta_den - delta_num)
    A_total = 0
    for sig, F_sig in reach_sets.items():
        if not is_const:
            expected_sz = 1 << (n - 2 * len(sig) - 1)
            assert len(F_sig) == expected_sz, f"{name}: |F_{sig}|={len(F_sig)} != {expected_sz}"
        A_total += len(F_sig)

    if is_const:
        assert A_total == N_all
    else:
        expected_A = ((1 << t) - 1) * (1 << (n - t))
        assert A_total == expected_A, f"{name}: |A|={A_total} != {expected_A}"

    lhs_int = ipow(A_total, delta_den)
    rhs_exp = n * delta_den - delta_num
    assert rhs_exp >= 0
    rhs_int = 1 << rhs_exp
    assert lhs_int >= rhs_int, f"{name}: |A|={A_total} < 2^(n - {delta_num}/{delta_den})"

    # Verify closed-form XOR identity f_sigma and every splitting tree T_sigma
    if not is_const:
        # Also verify inductive Φ_sigma & f_sigma identity directly!
        R_map: dict[tuple[str, ...], dict[int, int]] = {(): {x: x for x in range(N_all)}}
        for d in range(t):
            for sig in itertools.product(("C", "Q"), repeat=d):
                phi = R_map[sig]
                tail_len = n - 2 * d - 2
                phi_C: dict[int, int] = {}
                phi_Q: dict[int, int] = {}
                F_expected: set[int] = set()
                for w in range(1 << tail_len):
                    z00 = w << 2
                    z01 = (w << 2) | 2
                    z10 = (w << 2) | 1
                    z11 = (w << 2) | 3
                    b00 = f_table[phi[z00]]
                    b01 = f_table[phi[z01]]
                    b10 = f_table[phi[z10]]
                    # Verify exact closed-form XOR formula agrees with inductive f_sigma
                    assert b00 == eval_f_sigma_exact(n, f_table, sig, 0, 0, w)
                    assert b01 == eval_f_sigma_exact(n, f_table, sig, 0, 1, w)
                    assert b10 == eval_f_sigma_exact(n, f_table, sig, 1, 0, w)
                    phi_C[w] = phi[z11]
                    if b00 == b01:
                        F_expected.add(phi[z00])
                        F_expected.add(phi[z01])
                        phi_Q[w] = phi[z10]
                    elif b10 == b00:
                        F_expected.add(phi[z00])
                        F_expected.add(phi[z10])
                        phi_Q[w] = phi[z01]
                    else:
                        F_expected.add(phi[z01])
                        F_expected.add(phi[z10])
                        phi_Q[w] = phi[z00]
                    # Verify Identity 1 (MAJ) and Identity 2 (XOR)
                    m_val = maj3(b00, b01, b10)
                    for a_in in (phi[z00], phi[z01], phi[z10]):
                        if a_in in F_expected:
                            assert f_table[a_in] == m_val
                    assert f_table[phi_Q[w]] == (b00 ^ b01 ^ b10)
                assert reach_sets[sig] == F_expected, f"{name}: reach set mismatch at {sig}"
                if d + 1 < t:
                    R_map[sig + ("C",)] = phi_C
                    R_map[sig + ("Q",)] = phi_Q

    # For each class node v_sigma, unfold canonical DT from P*_t, extend to T_sigma,
    # and run the independent verifier
    for sig, v_sig in v_nodes.items():
        F_sig = reach_sets[sig]
        canon = build_canonical_dt_from_bp(P_star, v_sig, F_sig)
        T_sig = extend_canonical_to_splitting_tree(n, f_table, sig, canon)
        I_set = {0} if is_const else {2 * len(sig), 2 * len(sig) + 1}
        d_min, d_ave = verify_splitting_tree_independent(
            n=n,
            f_table=f_table,
            F=F_sig,
            T=T_sig,
            I_set=I_set,
            k=2,
            delta_num=delta_num,
            delta_den=delta_den,
            canonical_prefix=canon,
        )
        # Verify our splitting trees are strictly 0-balanced!
        assert d_ave == Fraction(d_min, 1), f"{name}: T_{sig} not 0-balanced"

    return L, L_star, A_total


# ---------------------------------------------------------------------------
# Explicit benchmark Boolean functions and unrestricted BPs for them
# ---------------------------------------------------------------------------

def bp_from_truth_table(n: int, f_table: list[int]) -> BranchingProgram:
    """Build a reduced OBDD (unrestricted BP) computing f_table on n variables."""
    # Bottom-up canonical OBDD reduction
    cache: dict[tuple[int, int, int], int] = {}
    b = BPBuilder(n)

    # Order variables from n-1 down to 0 so sub[:half] has bit (n-1) == 0
    def build_msb(bit_pos: int, sub: tuple[int, ...]) -> int:
        if len(sub) == 1:
            return sub[0]
        half = len(sub) >> 1
        lo = build_msb(bit_pos - 1, sub[:half])
        hi = build_msb(bit_pos - 1, sub[half:])
        if lo == hi:
            return lo
        key = (bit_pos, lo, hi)
        if key in cache:
            return cache[key]
        nid = b.add_node(bit_pos, lo, hi)
        cache[key] = nid
        return nid

    src = build_msb(n - 1, tuple(f_table))
    return BranchingProgram(n, src, b.nodes)


def make_clique_triangle_bp(num_vertices: int) -> tuple[BranchingProgram, list[int]]:
    """Construct an explicit unrestricted BP for Clique_{num_vertices, 3} (Triangle)
    on N = C(num_vertices, 2) edge variables."""
    edges = list(itertools.combinations(range(num_vertices), 2))
    edge_idx = {e: idx for idx, e in enumerate(edges)}
    N = len(edges)
    triangles = list(itertools.combinations(range(num_vertices), 3))

    # Build simple sequential BP testing each triangle (e1, e2, e3)
    b = BPBuilder(N)
    nxt = 0  # if no triangle found -> 0-sink
    for u, v, w in reversed(triangles):
        e1 = edge_idx[(u, v)]
        e2 = edge_idx[(u, w)]
        e3 = edge_idx[(v, w)]
        n3 = b.add_node(e3, nxt, 1)
        n2 = b.add_node(e2, nxt, n3)
        n1 = b.add_node(e1, nxt, n2)
        nxt = n1
    P = BranchingProgram(N, nxt, b.nodes)
    # Build truth table directly from definition
    f_table = [0] * (1 << N)
    tri_masks = [
        (1 << edge_idx[(u, v)]) | (1 << edge_idx[(u, w)]) | (1 << edge_idx[(v, w)])
        for u, v, w in triangles
    ]
    for x in range(1 << N):
        for tm in tri_masks:
            if (x & tm) == tm:
                f_table[x] = 1
                break
    return P, f_table


def make_pointer_bp() -> tuple[BranchingProgram, list[int]]:
    """Construct the TR01-039 Section 4.3 pointer function pi_8 with t_rows=2, r=2
    (n = 8 variables arranged as 2 rows of 2 blocks of size 2; 2 address bits
    epsilon_1, epsilon_0 point to x_0, x_1, x_2, x_3)."""
    n = 8
    # Row 0: blocks (0,1) and (2,3) -> eps0 = (x0 & x1) | (x2 & x3)
    # Row 1: blocks (4,5) and (6,7) -> eps1 = (x4 & x5) | (x6 & x7)
    # Address j = 2*eps1 + eps0 in {0, 1, 2, 3}, output x_j
    f_table = []
    for x in range(1 << n):
        b = [(x >> i) & 1 for i in range(n)]
        eps0 = (b[0] & b[1]) | (b[2] & b[3])
        eps1 = (b[4] & b[5]) | (b[6] & b[7])
        j = (eps1 << 1) | eps0
        f_table.append(b[j])
    # Explicit small BP: compute eps0, then eps1, then read x_j
    b = BPBuilder(n)
    read_x = [b.add_node(j, 0, 1) for j in range(4)]

    def build_eps1(e0: int) -> int:
        # eps1 = (x4 & x5) | (x6 & x7): if 1 -> read_x[2 + e0], else -> read_x[e0]
        t1 = read_x[2 + e0]
        t0 = read_x[e0]
        n7 = b.add_node(7, t0, t1)
        n6 = b.add_node(6, t0, n7)
        n5 = b.add_node(5, n6, t1)
        n4 = b.add_node(4, n6, n5)
        return n4

    e1_when_0 = build_eps1(0)
    e1_when_1 = build_eps1(1)
    n3 = b.add_node(3, e1_when_0, e1_when_1)
    n2 = b.add_node(2, e1_when_0, n3)
    n1 = b.add_node(1, n2, e1_when_1)
    n0 = b.add_node(0, n2, n1)
    return BranchingProgram(n, n0, b.nodes), f_table


def make_ajtai_bp(n: int) -> tuple[BranchingProgram, list[int]]:
    """Construct Ajtai's function (TR01-039 Example 4.5) on n variables:
    parity of unordered pairs (i, j) with 1 <= i < j and i + j <= n such that
    x_i = x_j = x_{i+j} = 1."""
    pairs = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1) if i + j <= n]
    f_table = []
    for x in range(1 << n):
        p = 0
        for i, j in pairs:
            bi = (x >> (i - 1)) & 1
            bj = (x >> (j - 1)) & 1
            bs = (x >> (i + j - 1)) & 1
            p ^= (bi & bj & bs)
        f_table.append(p)
    # Explicit polynomial-size BP computing parity of pairs sequentially
    b = BPBuilder(n)
    cur0, cur1 = 0, 1
    for i, j in reversed(pairs):
        # For parity state p: if x_i & x_j & x_{i+j} == 1 -> flip parity, else keep parity
        # Build for state 0 and state 1
        s0_c = b.add_node(i + j - 1, cur0, cur1)
        s0_b = b.add_node(j - 1, cur0, s0_c)
        new0 = b.add_node(i - 1, cur0, s0_b)
        s1_c = b.add_node(i + j - 1, cur1, cur0)
        s1_b = b.add_node(j - 1, cur1, s1_c)
        new1 = b.add_node(i - 1, cur1, s1_b)
        cur0, cur1 = new0, new1
    return BranchingProgram(n, cur0, b.nodes), f_table


def make_maj_bp(n: int) -> tuple[BranchingProgram, list[int]]:
    """Construct an explicit layered BP for Majority_n (output 1 iff weight >= (n+1)//2)."""
    thresh = (n + 1) // 2
    f_table = [1 if bin(x).count("1") >= thresh else 0 for x in range(1 << n)]
    b = BPBuilder(n)
    # Layer i has states for count c in [0, i]
    next_layer = {c: (1 if c >= thresh else 0) for c in range(n + 1)}
    for i in range(n - 1, -1, -1):
        cur_layer = {}
        for c in range(i + 1):
            lo = next_layer[c]
            hi = next_layer[c + 1]
            cur_layer[c] = lo if lo == hi else b.add_node(i, lo, hi)
        next_layer = cur_layer
    return BranchingProgram(n, next_layer[0], b.nodes), f_table


def make_parity_bp(n: int) -> tuple[BranchingProgram, list[int]]:
    """Construct an explicit linear-size BP for Parity_n."""
    f_table = [bin(x).count("1") & 1 for x in range(1 << n)]
    b = BPBuilder(n)
    cur0, cur1 = 0, 1
    for i in range(n - 1, 0, -1):
        new0 = b.add_node(i, cur0, cur1)
        new1 = b.add_node(i, cur1, cur0)
        cur0, cur1 = new0, new1
    src = b.add_node(0, cur0, cur1)
    return BranchingProgram(n, src, b.nodes), f_table


# ---------------------------------------------------------------------------
# Test suites
# ---------------------------------------------------------------------------

def test_lemma1_all_16_two_bit_functions() -> None:
    """Exhaustively verify Lemma 1 (3-point Pigeonhole / Majority-XOR decomposition)
    on all 16 Boolean functions h : {0,1}^2 -> {0,1}."""
    for h_int in range(16):
        h = {(0, 0): (h_int >> 0) & 1, (0, 1): (h_int >> 1) & 1,
             (1, 0): (h_int >> 2) & 1, (1, 1): (h_int >> 3) & 1}
        b00, b01, b10 = h[(0, 0)], h[(0, 1)], h[(1, 0)]
        S_C = {(1, 1)}
        if b00 == b01:
            S_F = {(0, 0), (0, 1)}
            S_Q = {(1, 0)}
            test_coord = 1
        elif b10 == b00:
            S_F = {(0, 0), (1, 0)}
            S_Q = {(0, 1)}
            test_coord = 0
        else:
            S_F = {(0, 1), (1, 0)}
            S_Q = {(0, 0)}
            test_coord = 0
        # Partition check
        assert len(S_F) == 2 and len(S_C) == 1 and len(S_Q) == 1
        assert S_F | S_C | S_Q == {(0, 0), (0, 1), (1, 0), (1, 1)}
        # Splitting on test_coord
        p0, p1 = list(S_F)
        assert p0[test_coord] != p1[test_coord]
        # Majority identity on S_F
        m_val = maj3(b00, b01, b10)
        assert h[p0] == m_val and h[p1] == m_val
        # XOR identity on S_Q
        (q_pt,) = S_Q
        assert h[q_pt] == (b00 ^ b01 ^ b10)
    print("[OK] Test 1: Lemma 1 (3-point Pigeonhole / MAJ-XOR) verified on all 16 two-bit functions.")


def build_theorem1_tree_and_F(n: int, f_table: list[int]) -> tuple[set[int], DTNode]:
    """Direct construction from Theorem 1 (Delta=1, k=2, I={0, 1})."""
    F: set[int] = set()

    def build(var: int, y_bits: int) -> DTNode:
        if var == n:
            b00 = f_table[y_bits]
            b01 = f_table[y_bits | 2]
            b10 = f_table[y_bits | 1]
            m_val = maj3(b00, b01, b10)
            if b00 == b01:
                F.add(y_bits)
                F.add(y_bits | 2)
                return DTNode(var=1, child0=DTNode(label=m_val), child1=DTNode(label=m_val))
            elif b10 == b00:
                F.add(y_bits)
                F.add(y_bits | 1)
                return DTNode(var=0, child0=DTNode(label=m_val), child1=DTNode(label=m_val))
            else:
                F.add(y_bits | 2)
                F.add(y_bits | 1)
                return DTNode(var=0, child0=DTNode(label=m_val), child1=DTNode(label=m_val))
        return DTNode(
            var=var,
            child0=build(var + 1, y_bits),
            child1=build(var + 1, y_bits | (1 << var)),
        )

    T = build(2, 0)
    return F, T


def test_theorem1_exhaustive() -> None:
    """Exhaustively verify Theorem 1 on ALL functions for n=2 (16), n=3 (256), and n=4 (65,536)."""
    for n in (2, 3):
        N_all = 1 << n
        total = 1 << N_all
        for f_int in range(total):
            f_table = [(f_int >> x) & 1 for x in range(N_all)]
            F, T = build_theorem1_tree_and_F(n, f_table)
            assert len(F) == (1 << (n - 1))
            d_min, d_ave = verify_splitting_tree_independent(
                n=n, f_table=f_table, F=F, T=T, I_set={0, 1}, k=2, delta_num=1, delta_den=1
            )
            assert d_min == n - 1 and d_ave == Fraction(n - 1, 1)
        print(f"[OK] Test 2a: Theorem 1 verified exhaustively on all {total} functions for n={n}.")

    # For n=4, verify all 65,536 functions (fast exact verification of every condition!)
    n = 4
    N_all = 16
    total = 1 << N_all
    for f_int in range(total):
        f_table = [(f_int >> x) & 1 for x in range(N_all)]
        F, T = build_theorem1_tree_and_F(n, f_table)
        assert len(F) == 8
        # Fast direct check of all TR01-039 axioms on all 16 inputs:
        # 1. Exact depth 3 on every branch and 1 input from F per leaf
        leaves = dt_leaf_depths(T)
        assert len(leaves) == 8
        seen_F: set[int] = set()
        for lf, depth, br in leaves:
            assert depth == 3
            # Check bottom test var in {0, 1}
            bot_nd, bot_var, _ = br[-1]
            assert bot_var in (0, 1)
            assert bot_nd.child0 is not None and bot_nd.child1 is not None
            assert bot_nd.child0.label == bot_nd.child1.label
            # Reconstruct fixed assignment from branch
            y_val = 0
            for _, v, bit in br:
                if bit:
                    y_val |= (1 << v)
            other_var = 1 - bot_var
            matches = [x for x in F if (x & ~(1 << other_var)) == y_val]
            assert len(matches) == 1
            a = matches[0]
            assert lf.label == f_table[a]
            seen_F.add(a)
        assert seen_F == F
        # 2. Redundancy on ALL 16 inputs reaching bottom test nodes
        t_vals = [eval_dt_label(T, x) for x in range(N_all)]
        for x in range(N_all):
            _, path = eval_dt(T, x)
            _, bot_var = path[-1]
            assert bot_var in (0, 1)
            assert t_vals[x & ~(1 << bot_var)] == t_vals[x | (1 << bot_var)]
    print(f"[OK] Test 2b: Theorem 1 verified exhaustively on all {total} functions for n=4.")


def test_theorem2_and_3_strict() -> None:
    """Verify Theorems 2 & 3 (strict Section 3.2 program-consistent + full-node-reachability
    collapse) on all n=2, n=3 functions and explicit benchmark families."""
    # 1. All 16 functions on n=2 (t=1, Delta=1)
    for f_int in range(16):
        f_table = [(f_int >> x) & 1 for x in range(4)]
        P_f = bp_from_truth_table(2, f_table)
        verify_strict_instance(f"n2_f{f_int}", P_f, f_table, t=1, delta_num=1, delta_den=1)
    print("[OK] Test 3a: Strict Theorem 2 verified on all 16 functions for n=2 (t=1, Delta=1).")

    # 2. All 256 functions on n=3 (t=1, Delta=1)
    max_ratio_num, max_ratio_den = 0, 1
    for f_int in range(256):
        f_table = [(f_int >> x) & 1 for x in range(8)]
        P_f = bp_from_truth_table(3, f_table)
        L, L_star, _ = verify_strict_instance(f"n3_f{f_int}", P_f, f_table, t=1, delta_num=1, delta_den=1)
        if L_star * max_ratio_den > max_ratio_num * L:
            max_ratio_num, max_ratio_den = L_star, L
    print(
        f"[OK] Test 3b: Strict Theorem 2 verified on all 256 functions for n=3 "
        f"(t=1, Delta=1; max observed size(P*)/size(P) = {Fraction(max_ratio_num, max_ratio_den)} <= 10)."
    )

    # 3. Constant functions on n=4
    for c in (0, 1):
        f_table = [c] * 16
        P_f = bp_from_truth_table(4, f_table)
        verify_strict_instance(f"const_{c}_n4", P_f, f_table, t=2, delta_num=1, delta_den=2)

    # 4. Explicit benchmark functions across t=1, 2, 3 and fractional Delta < 1
    benchmarks: list[tuple[str, BranchingProgram, list[int], list[tuple[int, int, int]]]] = []

    P_c43, f_c43 = make_clique_triangle_bp(4)
    benchmarks.append(("Clique_{4,3} (N=6)", P_c43, f_c43, [(1, 1, 1), (2, 1, 2), (3, 1, 5)]))

    P_c53, f_c53 = make_clique_triangle_bp(5)
    benchmarks.append(("Clique_{5,3} (N=10)", P_c53, f_c53, [(1, 1, 1), (2, 1, 2)]))

    P_ptr, f_ptr = make_pointer_bp()
    benchmarks.append(("Pointer pi_8 (n=8)", P_ptr, f_ptr, [(1, 1, 1), (2, 1, 2)]))

    P_aj6, f_aj6 = make_ajtai_bp(6)
    benchmarks.append(("Ajtai_6 (n=6)", P_aj6, f_aj6, [(1, 1, 1), (2, 1, 2)]))

    P_aj8, f_aj8 = make_ajtai_bp(8)
    benchmarks.append(("Ajtai_8 (n=8)", P_aj8, f_aj8, [(1, 1, 1), (2, 1, 2)]))

    P_maj6, f_maj6 = make_maj_bp(6)
    benchmarks.append(("MAJ_6 (n=6)", P_maj6, f_maj6, [(1, 1, 1), (2, 1, 2), (3, 1, 5)]))

    P_par6, f_par6 = make_parity_bp(6)
    benchmarks.append(("PARITY_6 (n=6)", P_par6, f_par6, [(1, 1, 1), (2, 1, 2), (3, 1, 5)]))

    for label, P_f, f_table, configs in benchmarks:
        for t, d_num, d_den in configs:
            L, L_star, A_sz = verify_strict_instance(label, P_f, f_table, t, d_num, d_den)
            print(
                f"  [OK] {label:20s} | t={t}, Delta={Fraction(d_num, d_den)} | "
                f"size(P_f)={L:3d} -> size(P*_t)={L_star:4d} | |A|={A_sz}/{1 << P_f.n}"
            )
    print("[OK] Test 3c: Strict Theorems 2 & 3 verified on all explicit benchmark families.")


def test_k1_vs_k2_contrast() -> None:
    """Verify the exact phase transition between k=1 and k=2:
    1. Verify Jukna-Zak's strong k_stab-stability witness for Clique_{m, s}
       (e.g., m=5, s=3, k_stab=1 and m=8, s=4, k_stab=2 on a fixed edge e={0,1}).
    2. For a concrete strongly 1-stable function on n=3 (Wait: check if any n=3
       function is strongly 1-stable! By Definition 4.6, f(c') = c'_i XOR eps for all
       c' at Hamming distance <= 1 from c. Check n=4 and Clique_{4,3}!).
    """
    # Check Clique_{4,3} strong 1-stability: for every edge e={u,v} in K_4,
    # take k_stab = s - 2 = 1 -> need k+1 = 2 disjoint 1-cliques on V\{u,v}:
    # those are just the remaining 2 vertices {w1, w2}!
    # Wait: in K_4, edges {u,w1},{v,w1},{u,w2},{v,w2} form two triangles with e={u,v}!
    # Check exhaustively on all graphs G' at Hamming distance <= 1 from G!
    P_c43, f_c43 = make_clique_triangle_bp(4)
    edges = list(itertools.combinations(range(4), 2))
    edge_idx = {e: idx for idx, e in enumerate(edges)}
    for e_i, (u, v) in enumerate(edges):
        others = [w for w in range(4) if w not in (u, v)]
        # Witness graph G has e plus edges connecting each w in others to both u and v
        # (matching TR01-039 Corollary 4.8 p. 14: e in E(G), so e notin E' spends 1 edit)
        G_mask = 1 << e_i
        for w in others:
            e_uw = (u, w) if u < w else (w, u)
            e_vw = (v, w) if v < w else (w, v)
            G_mask |= (1 << edge_idx[e_uw]) | (1 << edge_idx[e_vw])
        # Check EVERY G' at Hamming distance <= 1 from G_mask:
        # Must satisfy f(G') == bit e_i of G'
        ball = [G_mask] + [G_mask ^ (1 << j) for j in range(6)]
        for gp in ball:
            bit_e = (gp >> e_i) & 1
            assert f_c43[gp] == bit_e, f"Clique_{{4,3}} failed strong 1-stability at edge {e_i}"
    # For Clique_{9, 4} (s=4, k_stab = 2, k(k+1)=6 <= 9-2=7), verify strong 2-stability on edge (0,1)!
    n_v = 9
    edges9 = list(itertools.combinations(range(n_v), 2))
    # 3 disjoint 2-cliques on {2,3,4,5,6,7}: U1={2,3}, U2={4,5}, U3={6,7}, plus e=(0,1) in G
    e01 = (0, 1)
    G9_edges: set[tuple[int, int]] = {e01}
    for a, b in ((2, 3), (4, 5), (6, 7)):
        G9_edges.add((a, b))
        for x in (0, 1):
            for y in (a, b):
                G9_edges.add((x, y) if x < y else (y, x))

    def has_k4(edge_set: set[tuple[int, int]]) -> int:
        for quad in itertools.combinations(range(n_v), 4):
            ok = True
            for p, q in itertools.combinations(quad, 2):
                if (p, q) not in edge_set:
                    ok = False
                    break
            if ok:
                return 1
        return 0

    # Check ALL graphs at Hamming distance <= 2 from G9 (1 + 36 + 630 = 667 graphs)
    assert has_k4(G9_edges) == 1
    for r in (1, 2):
        for flip_edges in itertools.combinations(edges9, r):
            G_p = set(G9_edges)
            for fe in flip_edges:
                if fe in G_p:
                    G_p.remove(fe)
                else:
                    G_p.add(fe)
            expected = 1 if e01 in G_p else 0
            assert has_k4(G_p) == expected, f"Clique_{{9,4}} failed strong 2-stability on {flip_edges}"
    print("[OK] Test 4: Strong stability (k=1 hardness) verified for Clique_{4,3} (k_stab=1) and Clique_{9,4} (k_stab=2).")


def test_delta_inequality_exact() -> None:
    """Verify via exact rational arithmetic that for rational Delta = p/q in (0, 1]
    and t = ceil(log2(2/Delta)), (1 - 2^{-t})^q >= 2^{-p}, i.e., (2^t - 1)^q * 2^p >= 2^(t*q)."""
    sample_deltas = [
        (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 10), (1, 100),
        (2, 3), (3, 4), (7, 10), (99, 100), (1, 1000),
    ]
    for p, q in sample_deltas:
        # Compute smallest integer t >= 1 such that 2^t * p >= 2 * q  <=>  2^{-t} <= p/(2q) = Delta/2
        t = 1
        while (1 << t) * p < 2 * q:
            t += 1
        # Check exact inequality (2^t - 1)^q * 2^p >= 2^(t*q)
        lhs = ipow((1 << t) - 1, q) * (1 << p)
        rhs = 1 << (t * q)
        assert lhs >= rhs, f"Failed for Delta={p}/{q}, t={t}"
        # Also verify 4^t < 16 / Delta^2 <=> 4^t * p^2 < 16 * q^2
        assert ipow(4, t) * p * p < 16 * q * q, f"Size bound 4^t < 16/Delta^2 failed for {p}/{q}"
    print("[OK] Test 5: Exact integer density & size-factor inequalities verified for representative rational Delta in (0, 1].")


def main() -> None:
    test_lemma1_all_16_two_bit_functions()
    test_theorem1_exhaustive()
    test_theorem2_and_3_strict()
    test_k1_vs_k2_contrast()
    test_delta_inequality_exact()
    print("PASS")


if __name__ == "__main__":
    main()
