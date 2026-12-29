"""Exact zero-float verifier for targets/chirkova-1308.4027-expl-wave-conp.

Tests exact equivalence of explicit-wave recognition with graph non-3-colorability
across ALL three constructions in PROOF.md:
  - Main Theorem: Boolean, connected, copy-sensitive-only, M_noncopy = {},
                  4 predicates {e/2, f/1, h/2, a/2}, constants {0,1,2,c_1..c_n}.
  - Corollary 1:  Constant-free, connected, copy-sensitive-only, M_noncopy = {},
                  head vars (r,g,b,c_1..c_n), 4 predicates {e/2, f/1, h/2, a/2}.
  - Corollary 2:  Constant-free AND Boolean, connected, copy-sensitive-only,
                  M_noncopy = {r,g,b,c_1..c_n}, 6 predicates {e/2,f/1,h/2,a/2,t/1,p/2}.

Enumerates ALL noncopy-permuting GCMs mu : Q_{ce} -> Q_{ce} by exact constraint
backtracking (no shortcuts, no heuristics) and checks Definition expl-wave-def
directly against an exact brute-force 3-coloring oracle. Also verifies syntactic
CCQ validity (safety, unique copy variables, copy vars in M, connectedness).

Pure stdlib, exact integer/boolean/string logic only (no float, complex, /, //, **, %).
"""

from collections import deque
import itertools


# --- CCQ representation ---
# {"head": tuple, "atoms": [(pred, args_tuple, copy_var_or_None)],
#  "constants": set, "set_vars": set, "m_noncopy": set, "m_copy": set}
def validate_ccq(q, require_connected=True):
    head = q["head"]
    atoms = q["atoms"]
    consts = q["constants"]
    svars = q["set_vars"]
    mnc = q["m_noncopy"]
    mcopy = q["m_copy"]
    assert len(atoms) >= 1, "Empty body"
    assert svars.isdisjoint(mnc) and svars.isdisjoint(mcopy) and mnc.isdisjoint(mcopy)
    assert consts.isdisjoint(svars) and consts.isdisjoint(mnc) and consts.isdisjoint(mcopy)
    head_set = set(head)
    assert head_set.isdisjoint(mnc) and head_set.isdisjoint(mcopy) and head_set.isdisjoint(svars)
    assert head_set.isdisjoint(consts)
    seen_vars = set()
    seen_copy = set()
    for (pred, args, cv) in atoms:
        for a in args:
            assert a in consts or a in head_set or a in svars or a in mnc
            seen_vars.add(a)
        if cv is not None:
            assert cv in mcopy
            assert cv not in seen_copy, f"Duplicate copy var {cv}"
            seen_copy.add(cv)
    assert head_set.issubset(seen_vars), "Query not safe"
    assert seen_copy == mcopy
    if require_connected:
        # Undirected graph on regular terms appearing in atoms
        adj = {}
        for (_, args, _) in atoms:
            for u in args:
                adj.setdefault(u, set())
                for v in args:
                    if u != v:
                        adj[u].add(v)
        if adj:
            start = next(iter(adj))
            vis = {start}
            dq = deque([start])
            while dq:
                u = dq.popleft()
                for v in adj[u]:
                    if v not in vis:
                        vis.add(v)
                        dq.append(v)
            assert vis == set(adj.keys()), "Query not connected"


def build_q_ce(q):
    # Add fresh distinct copy variable to every relational atom (copy_var is None)
    atoms_ce = []
    mcopy_ce = set(q["m_copy"])
    orig_cs_indices = []
    ctr = 0
    for idx, (pred, args, cv) in enumerate(q["atoms"]):
        if cv is not None:
            atoms_ce.append((pred, args, cv))
            orig_cs_indices.append(idx)
        else:
            ncv = f"__ce_{ctr}"
            ctr += 1
            mcopy_ce.add(ncv)
            atoms_ce.append((pred, args, ncv))
    return atoms_ce, mcopy_ce, orig_cs_indices


def all_noncopy_permuting_gcms(q):
    """Exact exhaustive enumeration of ALL noncopy-permuting GCMs mu: Q_ce -> Q_ce.
    Returns list of dicts mapping every regular term to a regular term (plus
    unique copy-var mapping checked via atom membership)."""
    atoms_ce, mcopy_ce, orig_cs = build_q_ce(q)
    # Build index of core templates by predicate
    core_by_pred = {}
    for (pred, args, cv) in atoms_ce:
        core_by_pred.setdefault(pred, set()).add(args)
    # Collect distinct (pred, args) constraints
    constraints = []
    seen_t = set()
    for (pred, args, _) in atoms_ce:
        if (pred, args) not in seen_t:
            seen_t.add((pred, args))
            constraints.append((pred, args))

    head_set = set(q["head"])
    consts = q["constants"]
    mnc = q["m_noncopy"]
    all_reg_terms = set(consts) | head_set | q["set_vars"] | mnc

    # Initial fixed mapping: constants and head vars map to themselves
    init_map = {}
    for t in consts | head_set:
        init_map[t] = t

    # Order unassigned variables by smallest candidate domain (derived from single-arg / unary predicates)
    unassigned = sorted(q["set_vars"] | mnc)
    domains = {}
    for v in unassigned:
        dom = set(all_reg_terms)
        for (pred, args) in constraints:
            for pos, arg in enumerate(args):
                if arg == v:
                    allowed = {cand[pos] for cand in core_by_pred[pred]}
                    dom &= allowed
        domains[v] = sorted(dom)
    # Sort variables by domain size, mnc first
    unassigned.sort(key=lambda v: (0 if v in mnc else 1, len(domains[v]), v))

    # Index constraints by involved variables for fast exact pruning
    results = []
    used_mnc_targets = set()

    def consistent_partial(mp):
        for (pred, args) in constraints:
            if all(a in mp for a in args):
                if tuple(mp[a] for a in args) not in core_by_pred[pred]:
                    return False
            else:
                # Forward-check: must exist at least one tuple matching bound positions
                ok = False
                for cand in core_by_pred[pred]:
                    good = True
                    for pos, a in enumerate(args):
                        if a in mp:
                            if mp[a] != cand[pos]:
                                good = False
                                break
                        elif a in mnc and cand[pos] not in mnc:
                            good = False
                            break
                    if good:
                        ok = True
                        break
                if not ok:
                    return False
        return True

    def backtrack(idx, mp):
        if idx == len(unassigned):
            # Verify exact GCM conditions 1-3 + noncopy-permuting
            for t in consts | head_set:
                assert mp[t] == t
            for (pred, args, cv) in atoms_ce:
                tgt = tuple(mp[a] for a in args)
                assert tgt in core_by_pred[pred]
            mnc_img = {mp[v] for v in mnc}
            assert mnc_img == mnc
            results.append(dict(mp))
            return
        v = unassigned[idx]
        is_mnc = v in mnc
        for val in domains[v]:
            if is_mnc and (val not in mnc or val in used_mnc_targets):
                continue
            mp[v] = val
            if is_mnc:
                used_mnc_targets.add(val)
            if consistent_partial(mp):
                backtrack(idx + 1, mp)
            del mp[v]
            if is_mnc:
                used_mnc_targets.remove(val)

    backtrack(0, init_map)
    return results


def is_explicit_wave_exact(q):
    atoms_ce, _, orig_cs = build_q_ce(q)
    if len(orig_cs) <= 1:
        return True, None, 0
    gcms = all_noncopy_permuting_gcms(q)
    mnc = sorted(q["m_noncopy"])
    # Group by restriction on M_noncopy
    groups = {}
    for mu in gcms:
        key = tuple(mu[v] for v in mnc)
        groups.setdefault(key, []).append(mu)
    for key, grp in groups.items():
        if len(grp) < 2:
            continue
        mu0 = grp[0]
        for mu in grp[1:]:
            for idx in orig_cs:
                pred, args, _ = atoms_ce[idx]
                t0 = (pred, tuple(mu0[a] for a in args))
                t1 = (pred, tuple(mu[a] for a in args))
                if t0 != t1:
                    return False, (mu0, mu, t0, t1), len(gcms)
    return True, None, len(gcms)


# --- Reduction constructors ---
def make_main_q(n, edges):
    """Main Theorem: Boolean, M_noncopy={}, 4 predicates, constants {0,1,2,c_1..c_n}."""
    atoms = []
    idx = 0

    def add(pred, args):
        nonlocal idx
        atoms.append((pred, args, f"i_{idx}"))
        idx += 1

    # K_3 on constants '0', '1', '2'
    for x, y in (("0", "1"), ("1", "0"), ("1", "2"), ("2", "1"), ("2", "0"), ("0", "2")):
        add("e", (x, y))
    # Graph G on set variables v_1..v_n
    for (u, v) in edges:
        add("e", (f"v_{u}", f"v_{v}"))
        if u != v:
            add("e", (f"v_{v}", f"v_{u}"))
    # Flag atoms
    add("f", ("z",))
    add("f", ("0",))
    # Link atoms
    for k in range(1, n + 1):
        add("h", ("z", f"v_{k}"))
    for x in ("0", "1", "2"):
        add("h", ("0", x))
    # Pinning atoms
    for k in range(1, n + 1):
        ck = f"c_{k}"
        add("a", (ck, f"v_{k}"))
        for x in ("0", "1", "2"):
            add("a", (ck, x))
    q = {
        "head": (),
        "atoms": atoms,
        "constants": {"0", "1", "2"} | {f"c_{k}" for k in range(1, n + 1)},
        "set_vars": {"z"} | {f"v_{k}" for k in range(1, n + 1)},
        "m_noncopy": set(),
        "m_copy": {f"i_{j}" for j in range(idx)},
    }
    validate_ccq(q, require_connected=True)
    return q


def make_cor1_q(n, edges):
    """Corollary 1: constant-free, M_noncopy={}, head vars (r,g,b,c_1..c_n), 4 predicates."""
    atoms = []
    idx = 0

    def add(pred, args):
        nonlocal idx
        atoms.append((pred, args, f"i_{idx}"))
        idx += 1

    for x, y in (("r", "g"), ("g", "r"), ("g", "b"), ("b", "g"), ("b", "r"), ("r", "b")):
        add("e", (x, y))
    for (u, v) in edges:
        add("e", (f"v_{u}", f"v_{v}"))
        if u != v:
            add("e", (f"v_{v}", f"v_{u}"))
    add("f", ("z",))
    add("f", ("r",))
    for k in range(1, n + 1):
        add("h", ("z", f"v_{k}"))
    for x in ("r", "g", "b"):
        add("h", ("r", x))
    for k in range(1, n + 1):
        ck = f"c_{k}"
        add("a", (ck, f"v_{k}"))
        for x in ("r", "g", "b"):
            add("a", (ck, x))
    q = {
        "head": ("r", "g", "b") + tuple(f"c_{k}" for k in range(1, n + 1)),
        "atoms": atoms,
        "constants": set(),
        "set_vars": {"z"} | {f"v_{k}" for k in range(1, n + 1)},
        "m_noncopy": set(),
        "m_copy": {f"i_{j}" for j in range(idx)},
    }
    validate_ccq(q, require_connected=True)
    return q


def make_cor2_q(n, edges):
    """Corollary 2: constant-free AND Boolean, M_noncopy={r,g,b,c_1..c_n}, 6 predicates."""
    atoms = []
    idx = 0

    def add(pred, args):
        nonlocal idx
        atoms.append((pred, args, f"i_{idx}"))
        idx += 1

    for x, y in (("r", "g"), ("g", "r"), ("g", "b"), ("b", "g"), ("b", "r"), ("r", "b")):
        add("e", (x, y))
    for (u, v) in edges:
        add("e", (f"v_{u}", f"v_{v}"))
        if u != v:
            add("e", (f"v_{v}", f"v_{u}"))
    add("f", ("z",))
    for x in ("r", "g", "b"):
        add("f", (x,))
    for k in range(1, n + 1):
        add("h", ("z", f"v_{k}"))
    for x in ("r", "g", "b"):
        for y in ("r", "g", "b"):
            add("h", (x, y))
    for k in range(1, n + 1):
        ck = f"c_{k}"
        add("a", (ck, f"v_{k}"))
        for x in ("r", "g", "b"):
            add("a", (ck, x))
    for x in ("r", "g", "b"):
        add("t", (x,))
    for k in range(1, n):
        add("p", (f"c_{k}", f"c_{k + 1}"))
    q = {
        "head": (),
        "atoms": atoms,
        "constants": set(),
        "set_vars": {"z"} | {f"v_{k}" for k in range(1, n + 1)},
        "m_noncopy": {"r", "g", "b"} | {f"c_{k}" for k in range(1, n + 1)},
        "m_copy": {f"i_{j}" for j in range(idx)},
    }
    validate_ccq(q, require_connected=True)
    return q


def count_3_colorings(n, edges):
    cnt = 0
    for col in itertools.product((0, 1, 2), repeat=n):
        ok = True
        for (u, v) in edges:
            if col[u - 1] == col[v - 1]:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def main():
    graphs = [
        ("K1", 1, []),
        ("K2", 2, [(1, 2)]),
        ("K3", 3, [(1, 2), (2, 3), (3, 1)]),
        ("self_loop", 1, [(1, 1)]),
        ("K4_minus_e", 4, [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]),
        ("K4", 4, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]),
        ("K4_plus_iso", 5, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]),
        ("C4", 4, [(1, 2), (2, 3), (3, 4), (4, 1)]),
        ("C5", 5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]),
        ("K3_disj_K2", 5, [(1, 2), (2, 3), (3, 1), (4, 5)]),
        ("W5_odd", 6, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5)]),
        ("K5", 5, [(i, j) for i in range(1, 6) for j in range(i + 1, 6)]),
        ("G_sym_3col", 6, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (1, 4)]),
        # Petersen graph (10 vertices, 15 edges, 3-colorable) - keep small for full enum:
        ("prism_6", 6, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4), (1, 4), (2, 5), (3, 6)]),
        # Moser spindle (7 vertices, 11 edges, chromatic number 4, K4-free!)
        ("Moser_spindle", 7, [
            (1, 2), (1, 3), (2, 3), (2, 4), (3, 4),
            (1, 5), (1, 6), (5, 6), (5, 7), (6, 7),
            (4, 7),
        ]),
        # Odd-wheel W3 (=K4) with leaf
        ("K4_leaf", 5, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4), (4, 5)]),
        # Bipartite K_{3,3}
        ("K33", 6, [(i, j) for i in (1, 2, 3) for j in (4, 5, 6)]),
        # Disjoint two triangles + bridge
        ("two_K3_bridge", 6, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4), (3, 4)]),
        # 2-vertex self-loop + edge
        ("loop_edge", 2, [(1, 1), (1, 2)]),
        # Empty 3-vertex graph
        ("E3", 3, []),
    ]

    print("[Suite 1] Testing Main Theorem, Corollary 1, and Corollary 2 on 20 graphs (exact GCM count!)...")
    for name, n, edges in graphs:
        c3 = count_3_colorings(n, edges)
        want_ew = (c3 == 0)
        # Main Theorem
        qm = make_main_q(n, edges)
        ew_m, _, ng_m = is_explicit_wave_exact(qm)
        assert ew_m == want_ew, f"Main FAIL {name}: ew={ew_m} want={want_ew}"
        assert ng_m == 1 + c3, f"Main GCM count FAIL {name}: got={ng_m} want={1 + c3}"
        # Corollary 1
        q1 = make_cor1_q(n, edges)
        ew_1, _, ng_1 = is_explicit_wave_exact(q1)
        assert ew_1 == want_ew, f"Cor1 FAIL {name}: ew={ew_1} want={want_ew}"
        assert ng_1 == 1 + c3, f"Cor1 GCM count FAIL {name}: got={ng_1} want={1 + c3}"
        # Corollary 2: 6 permutations of {r,g,b}; for each perm, 1 identity-on-V + c3 colorings * 3 choices of mu(z) in {r,g,b}
        q2 = make_cor2_q(n, edges)
        ew_2, _, ng_2 = is_explicit_wave_exact(q2)
        assert ew_2 == want_ew, f"Cor2 FAIL {name}: ew={ew_2} want={want_ew}"
        assert ng_2 == 6 * (1 + 3 * c3), f"Cor2 GCM count FAIL {name}: got={ng_2} want={6 * (1 + 3 * c3)}"
        print(f"  {name:14s}: chi>3?={str(want_ew):5s} | #3col={c3:3d} | #GCM(M/C1/C2)={ng_m}/{ng_1}/{ng_2}")

    # Suite 2: Verify Chirkova's Example 4.1 (L4954-4962) is NOT explicit-wave!
    print("[Suite 2] Verifying Chirkova Example 4.1 (arXiv:1308.4027v2 L4954-4962)...")
    q_ex = {
        "head": ("X1",),
        "atoms": [
            ("r", ("X1", "Y1", "Y2", "X2"), "Y3"),
            ("r", ("X1", "Y1", "Y2", "X3"), "Y4"),
        ],
        "constants": set(),
        "set_vars": {"X2", "X3"},
        "m_noncopy": {"Y1", "Y2"},
        "m_copy": {"Y3", "Y4"},
    }
    validate_ccq(q_ex, require_connected=True)
    ew_ex, wit_ex, ng_ex = is_explicit_wave_exact(q_ex)
    assert ew_ex is False, "Example 4.1 must be non-explicit-wave"
    print(f"  PASS: Example 4.1 non-explicit-wave (#GCM={ng_ex}, witness templates={wit_ex[2]} != {wit_ex[3]}).")

    # Suite 3: Verify exact non-explicit-wave check handles relational atoms (Q_ce != Q)
    print("[Suite 3] Verifying Q_ce construction on query with relational + copy-sensitive atoms...")
    q_rel = {
        "head": ("X",),
        "atoms": [
            ("p", ("X", "Y"), "i1"),
            ("p", ("X", "Z"), "i2"),
            ("q", ("Y", "Z"), None),
        ],
        "constants": set(),
        "set_vars": {"Y", "Z"},
        "m_noncopy": set(),
        "m_copy": {"i1", "i2"},
    }
    validate_ccq(q_rel, require_connected=True)
    ew_r, _, ng_r = is_explicit_wave_exact(q_rel)
    assert ew_r is True and ng_r == 1
    print(f"  PASS: relational+CS query explicit-wave (#GCM={ng_r}).")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
