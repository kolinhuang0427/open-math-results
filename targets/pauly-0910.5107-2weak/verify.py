#!/usr/bin/env python3
"""
Exact finite-state & witness verifier for targets/pauly-0910.5107-2weak:
  2-Weak, BipDirSub, and DirSub are NP-complete.

All arithmetic is exact integer arithmetic (0 floats, 0 '/', 0 '//', 0 'random').
"""

import ast
import itertools
import time
from collections import deque


# ---------------------------------------------------------------------------
# 1. Exact Pauly (2009 / ToCS 2016) definitions: 2-Weak, DirSub, BipDirSub
# ---------------------------------------------------------------------------

def distinct_payoff_counts(A, B):
    """Return (max_per_player_distinct, joint_union_distinct)."""
    vals_A = {v for row in A for v in row}
    vals_B = {v for row in B for v in row}
    return max(len(vals_A), len(vals_B)), len(vals_A | vals_B)


def is_weakly_dominated_row(A, i, i0, active_cols):
    return all(A[i0][j] >= A[i][j] for j in active_cols)


def is_weakly_dominated_col(B, j, j0, active_rows):
    return all(B[i][j0] >= B[i][j] for i in active_rows)


def verify_2weak_sequence(A, B, target_row, steps):
    """
    Verify an explicit elimination sequence:
      steps = list of ('R', elim_idx, dom_idx) or ('C', elim_idx, dom_idx).
    Returns final (active_rows_set, active_cols_set) after checking every step.
    """
    n = len(A)
    m = len(A[0])
    I = set(range(n))
    J = set(range(m))
    for kind, elim, dom in steps:
        if kind == 'R':
            assert elim in I and dom in I and elim != dom
            assert is_weakly_dominated_row(A, elim, dom, J)
            I.remove(elim)
        elif kind == 'C':
            assert elim in J and dom in J and elim != dom
            assert is_weakly_dominated_col(B, elim, dom, I)
            J.remove(elim)
        else:
            raise AssertionError(f"Unknown step kind: {kind}")
    assert target_row not in I
    return I, J


def game_to_bipdirsub(A, B):
    """
    Direct bipartition digraph construction (used in PROOF.md Corollary for our
    reduced {0,1} game, and proposed in Pauly ToCS 2016 Prop. 2 for general
    {0,1} games — where it fails at |I_t|=1 or |J_t|=1):
      G = I_0 (0..n-1) + J_0 (n..n+m-1)
      Edge r -> n+j iff A[r][j] == 1; edge n+j -> r iff B[r][j] == 1.
    """
    n = len(A)
    m = len(A[0])
    N = n + m
    adj = [0] * N
    for i in range(n):
        mask = 0
        for j in range(m):
            if A[i][j] == 1:
                mask |= (1 << (n + j))
        adj[i] = mask
    for j in range(m):
        mask = 0
        for i in range(n):
            if B[i][j] == 1:
                mask |= (1 << i)
        adj[n + j] = mask
    return N, adj


def verify_dirsub_sequence(N, adj, target_vertex, steps):
    """Verify an explicit DirSub elimination sequence."""
    mask = (1 << N) - 1
    for elim, dom in steps:
        assert 0 <= elim < N and 0 <= dom < N and elim != dom
        assert ((mask >> elim) & 1) and ((mask >> dom) & 1)
        o_elim = adj[elim] & mask
        o_dom = adj[dom] & mask
        assert (o_elim & o_dom) == o_elim
        mask ^= (1 << elim)
    assert ((mask >> target_vertex) & 1) == 0
    return mask


def bfs_2weak(A, B, target_row=0, max_states=150000):
    """Exact BFS over the full weak-dominance elimination DAG."""
    n = len(A)
    m = len(A[0])
    init = ((1 << n) - 1, (1 << m) - 1)
    visited = {init}
    q = deque([init])
    while q:
        if len(visited) > max_states:
            raise RuntimeError("BFS state cap exceeded")
        rmask, cmask = q.popleft()
        active_r = [i for i in range(n) if (rmask >> i) & 1]
        active_c = [j for j in range(m) if (cmask >> j) & 1]
        if len(active_r) >= 2:
            for i in active_r:
                for i0 in active_r:
                    if i0 != i and is_weakly_dominated_row(A, i, i0, active_c):
                        if i == target_row:
                            return True, len(visited)
                        nxt = (rmask ^ (1 << i), cmask)
                        if nxt not in visited:
                            visited.add(nxt)
                            q.append(nxt)
                        break
        if len(active_c) >= 2:
            for j in active_c:
                for j0 in active_c:
                    if j0 != j and is_weakly_dominated_col(B, j, j0, active_r):
                        nxt = (rmask, cmask ^ (1 << j))
                        if nxt not in visited:
                            visited.add(nxt)
                            q.append(nxt)
                        break
    return False, len(visited)


def bfs_dirsub(N, adj, target_v=0, max_states=150000):
    """Exact BFS over the full DirSub elimination DAG."""
    init = (1 << N) - 1
    visited = {init}
    q = deque([init])
    while q:
        if len(visited) > max_states:
            raise RuntimeError("DirSub BFS state cap exceeded")
        mask = q.popleft()
        active = [v for v in range(N) if (mask >> v) & 1]
        if len(active) < 2:
            continue
        for v in active:
            ov = adj[v] & mask
            for u in active:
                if u != v and (ov & (adj[u] & mask)) == ov:
                    if v == target_v:
                        return True, len(visited)
                    nxt = mask ^ (1 << v)
                    if nxt not in visited:
                        visited.add(nxt)
                        q.append(nxt)
                    break
    return False, len(visited)


# ---------------------------------------------------------------------------
# 2. Logspace 3SAT normalizer (P1)-(P3) & binary 2-Weak reduction
# ---------------------------------------------------------------------------

def lit_key(lit):
    return (abs(lit), 0 if lit > 0 else 1)


def normalize_3sat(clauses, num_vars):
    """
    Deterministic logspace-style normalization of arbitrary 3SAT (or k-CNF, k<=3)
    to satisfy (P1) |C| >= 1, (P2) 3 distinct vars per clause, (P3) distinct 3-literal sets.
    """
    next_var = num_vars + 1
    emitted = []
    seen_k3 = []  # canonical tuples emitted by earlier k_r == 3 clauses

    for cl in clauses:
        vars_pos = {l for l in cl if l > 0}
        vars_neg = {-l for l in cl if l < 0}
        if vars_pos & vars_neg:
            continue  # tautology
        uniq = sorted(set(cl), key=lit_key)
        k = len(uniq)
        if k == 3:
            tup = tuple(uniq)
            if tup not in seen_k3:
                seen_k3.append(tup)
                emitted.append(tup)
        elif k == 2:
            a, b = uniq
            u = next_var
            next_var += 1
            emitted.append(tuple(sorted((a, b, u), key=lit_key)))
            emitted.append(tuple(sorted((a, b, -u), key=lit_key)))
        elif k == 1:
            a = uniq[0]
            u = next_var
            v = next_var + 1
            next_var += 2
            emitted.append(tuple(sorted((a, u, v), key=lit_key)))
            emitted.append(tuple(sorted((a, u, -v), key=lit_key)))
            emitted.append(tuple(sorted((a, -u, v), key=lit_key)))
            emitted.append(tuple(sorted((a, -u, -v), key=lit_key)))
        else:
            raise ValueError(f"Expected 1..3 literals, got {cl}")

    if not emitted:
        # All original clauses were tautologies -> trivially satisfiable normalized 3-clause
        y1, y2, y3 = next_var, next_var + 1, next_var + 2
        next_var += 3
        emitted.append((y1, y2, y3))

    norm_vars = next_var - 1
    # Check (P1)-(P3)
    assert len(emitted) >= 1
    for c in emitted:
        assert len(c) == 3
        assert len({abs(l) for l in c}) == 3
    assert len({frozenset(c) for c in emitted}) == len(emitted)
    return emitted, norm_vars


def build_2weak_game(clauses, num_vars):
    """
    Construct the binary {0,1}-payoff game (A, B) from normalized CNF clauses.
    (Also supports distinct-var k>=2 clauses for Suite 1 exhaustive 2-literal tests.)
    """
    C = len(clauses)
    rows = ['s'] + [f'sd_{d}' for d in range(C)]
    for v in range(1, num_vars + 1):
        rows.extend([f's_{v}+', f's_{v}-'])

    cols = [f'tc_{c}' for c in range(C)]
    for c, cl in enumerate(clauses):
        for q in range(len(cl)):
            cols.append(f'tc_{c}_{q}')
    for v in range(1, num_vars + 1):
        cols.append(f'tv_{v}')

    r_idx = {r: i for i, r in enumerate(rows)}
    c_idx = {c: j for j, c in enumerate(cols)}
    A = [[0] * len(cols) for _ in range(len(rows))]
    B = [[0] * len(cols) for _ in range(len(rows))]

    for c in range(C):
        A[r_idx['s']][c_idx[f'tc_{c}']] = 1
    for v in range(1, num_vars + 1):
        B[r_idx['s']][c_idx[f'tv_{v}']] = 1

    for d, cl in enumerate(clauses):
        ri = r_idx[f'sd_{d}']
        for q in range(len(cl)):
            cj = c_idx[f'tc_{d}_{q}']
            A[ri][cj] = 1
            B[ri][cj] = 1

    for v in range(1, num_vars + 1):
        for sign, lit in [('+', v), ('-', -v)]:
            ri = r_idx[f's_{v}{sign}']
            A[ri][c_idx[f'tv_{v}']] = 1
            B[ri][c_idx[f'tv_{v}']] = 1
            for c, cl in enumerate(clauses):
                if lit in cl:
                    B[ri][c_idx[f'tc_{c}']] = 1
                    for q in range(len(cl)):
                        if cl[q] != lit:
                            B[ri][c_idx[f'tc_{c}_{q}']] = 1

    max_u, union_u = distinct_payoff_counts(A, B)
    assert max_u <= 2 and union_u <= 2
    return rows, cols, A, B, r_idx, c_idx


def solve_cnf_bruteforce(clauses, num_vars):
    """Exact truth-table search returning satisfying tuple (1-indexed booleans) or None."""
    for bits in itertools.product([False, True], repeat=num_vars):
        ok = True
        for cl in clauses:
            if not any((l > 0 and bits[l - 1]) or (l < 0 and not bits[-l - 1]) for l in cl):
                ok = False
                break
        if ok:
            return bits
    return None


def construct_elimination_witness(clauses, num_vars, assign, r_idx, c_idx):
    """Construct the Step 1-3 weak-dominance witness sequence from assignment."""
    steps = []
    # Step 1: eliminate s_{v+} if assign[v-1] else s_{v-}
    for v in range(1, num_vars + 1):
        if assign[v - 1]:
            steps.append(('R', r_idx[f's_{v}+'], r_idx[f's_{v}-']))
        else:
            steps.append(('R', r_idx[f's_{v}-'], r_idx[f's_{v}+']))
    # Step 2: eliminate each t_c using t_c^q for a true literal c_q
    for c, cl in enumerate(clauses):
        chosen_q = None
        for q, lit in enumerate(cl):
            val = assign[lit - 1] if lit > 0 else (not assign[-lit - 1])
            if val:
                chosen_q = q
                break
        assert chosen_q is not None
        steps.append(('C', c_idx[f'tc_{c}'], c_idx[f'tc_{c}_{chosen_q}']))
    # Step 3: eliminate s using sd_0
    steps.append(('R', r_idx['s'], r_idx['sd_0']))
    return steps


def check_claims_abc_on_state(I, J, C, num_vars, r_idx, c_idx):
    """Verify Claims A and B on any subgame where s is still present."""
    assert r_idx['s'] in I
    for d in range(C):
        assert r_idx[f'sd_{d}'] in I
        assert any(c_idx[f'tc_{d}_{q}'] in J for q in range(3))
    for v in range(1, num_vars + 1):
        assert c_idx[f'tv_{v}'] in J
        assert (r_idx[f's_{v}+'] in I) or (r_idx[f's_{v}-'] in I)


# ---------------------------------------------------------------------------
# 3. Deterministic LCG PRNG (integer-only)
# ---------------------------------------------------------------------------

def lcg_next(state):
    return (1664525 * state + 1013904223) % 4294967296


# ---------------------------------------------------------------------------
# 4. Verification Suites 0 - 3
# ---------------------------------------------------------------------------

def run_suite_0():
    """Suite 0: Definitions, normalizer truth-table preservation, Prop. 2 checks."""
    # Test normalize_3sat truth-table equivalence on diverse edge-case formulas
    edge_formulas = [
        (2, [(1, -1, 2)]),                                  # pure tautology -> padded
        (3, [(1, 1, 1), (-1, -1, 2), (2, 2, -2)]),          # unit + 2-lit + tautology
        (3, [(1, 2, 3), (3, 1, 2), (-1, -2, -3)]),          # duplicate clause order
        (2, [(1, 1, 2), (-1, -1, 2), (1, 1, -2), (-1, -1, -2)]),  # 2-var UNSAT
        (3, [(1, 1, 1), (-1, -1, -1)]),                     # contradictory unit clauses
    ]
    for nvars, cl in edge_formulas:
        norm_cl, norm_v = normalize_3sat(cl, nvars)
        orig_sat = solve_cnf_bruteforce(cl, nvars) is not None
        norm_sat = solve_cnf_bruteforce(norm_cl, norm_v) is not None
        assert orig_sat == norm_sat

        # Check bipartition equivalence on a game derived from small normalized formulas
        if norm_v <= 3 and len(norm_cl) <= 2:
            rows, cols, A, B, _, _ = build_2weak_game(norm_cl, norm_v)
            res_w, st_w = bfs_2weak(A, B, target_row=0)
            N, adj = game_to_bipdirsub(A, B)
            res_d, st_d = bfs_dirsub(N, adj, target_v=0)
            assert res_w == res_d == norm_sat
            assert st_w == st_d

    # Verify match on small general bimatrix {0,1} games (True and False cases)
    G_A = [[1, 0, 0], [0, 1, 0], [0, 1, 1]]
    G_B = [[0, 1, 0], [1, 0, 1], [0, 0, 1]]
    res_w, _ = bfs_2weak(G_A, G_B, target_row=0)
    N, adj = game_to_bipdirsub(G_A, G_B)
    res_d, _ = bfs_dirsub(N, adj, target_v=0)
    assert res_w is True and res_d is True

    I_A = [[1, 0], [0, 1]]
    I_B = [[1, 0], [0, 1]]
    res_w2, _ = bfs_2weak(I_A, I_B, target_row=0)
    N2, adj2 = game_to_bipdirsub(I_A, I_B)
    res_d2, _ = bfs_dirsub(N2, adj2, target_v=0)
    assert res_w2 is False and res_d2 is False

    # Verify counterexamples to Pauly ToCS 2016 Prop. 2 on general {0,1} games
    # when |I_t|=1 or |J_t|=1 unlocks a cross-player elimination in BipDirSub:
    CE2_A = [[1, 0], [0, 0]]
    CE2_B = [[0, 0], [1, 0]]
    res_ce2_w, _ = bfs_2weak(CE2_A, CE2_B, target_row=0)
    N_ce2, adj_ce2 = game_to_bipdirsub(CE2_A, CE2_B)
    res_ce2_d, _ = bfs_dirsub(N_ce2, adj_ce2, target_v=0)
    assert res_ce2_w is False and res_ce2_d is True

    CE3_A = [[1, 0], [0, 1], [0, 0]]
    CE3_B = [[0, 0], [1, 0], [0, 0]]
    res_ce3_w, _ = bfs_2weak(CE3_A, CE3_B, target_row=0)
    N_ce3, adj_ce3 = game_to_bipdirsub(CE3_A, CE3_B)
    res_ce3_d, _ = bfs_dirsub(N_ce3, adj_ce3, target_v=0)
    assert res_ce3_w is False and res_ce3_d is True

    print("Suite 0 PASS: normalizer (P1)-(P3), payoff bounds, BipDirSub map, and Prop. 2 edge-case counterexamples verified.")


def run_suite_1():
    """Suite 1: Exhaustive BFS over all 2-literal 2-var CNFs and small 3-var 3SAT."""
    all_2clauses = [(1, 2), (-1, 2), (1, -2), (-1, -2)]
    total_checked = 0
    unsat_states = 0
    for k in range(1, 5):
        for sub in itertools.combinations(all_2clauses, k):
            sat = solve_cnf_bruteforce(list(sub), 2) is not None
            _, _, A, B, r_idx, c_idx = build_2weak_game(list(sub), 2)
            res_w, st_w = bfs_2weak(A, B, target_row=0)
            N, adj = game_to_bipdirsub(A, B)
            res_d, st_d = bfs_dirsub(N, adj, target_v=0)
            assert res_w == sat and res_d == sat
            assert st_w == st_d
            if not sat:
                unsat_states = st_w
            total_checked += 1

    # Also test 3-var 1-clause and 2-clause 3SAT under full BFS
    for cl in [
        [(1, 2, 3)],
        [(1, 2, 3), (-1, -2, -3)],
    ]:
        _, _, A, B, r_idx, c_idx = build_2weak_game(cl, 3)
        res_w, _ = bfs_2weak(A, B, target_row=0)
        N, adj = game_to_bipdirsub(A, B)
        res_d, _ = bfs_dirsub(N, adj, target_v=0)
        assert res_w is True and res_d is True
        ass = solve_cnf_bruteforce(cl, 3)
        steps = construct_elimination_witness(cl, 3, ass, r_idx, c_idx)
        verify_2weak_sequence(A, B, r_idx['s'], steps)
        total_checked += 1

    print(f"Suite 1 PASS: {total_checked} exhaustive BFS games match SAT/UNSAT & DirSub (4-cl UNSAT states={unsat_states}).")


def precompute_bitmasks(A, B):
    n = len(A)
    m = len(A[0])
    row_masks = [0] * n
    for i in range(n):
        mask = 0
        for j in range(m):
            if A[i][j] == 1:
                mask |= (1 << j)
        row_masks[i] = mask
    col_masks = [0] * m
    for j in range(m):
        mask = 0
        for i in range(n):
            if B[i][j] == 1:
                mask |= (1 << i)
        col_masks[j] = mask
    return row_masks, col_masks


def find_weak_moves_bitmask(row_masks, col_masks, active_r, active_c, rmask, cmask):
    moves = []
    if len(active_r) >= 2:
        for i in active_r:
            ri = row_masks[i] & cmask
            for i0 in active_r:
                if i0 != i and (ri & (row_masks[i0] & cmask)) == ri:
                    moves.append(('R', i, i0))
                    break
    if len(active_c) >= 2:
        for j in active_c:
            cj = col_masks[j] & rmask
            for j0 in active_c:
                if j0 != j and (cj & (col_masks[j0] & rmask)) == cj:
                    moves.append(('C', j, j0))
                    break
    return moves


def run_suite_2():
    """Suite 2: Canonical 8-clause UNSAT 3SAT & deterministic LCG adversarial trajectories."""
    # Canonical minimal 3-distinct-variable UNSAT 3SAT (all 8 sign combinations)
    unsat_3sat = [
        (s1, s2 * 2, s3 * 3)
        for s1 in (1, -1)
        for s2 in (1, -1)
        for s3 in (1, -1)
    ]
    assert solve_cnf_bruteforce(unsat_3sat, 3) is None
    rows, cols, A, B, r_idx, c_idx = build_2weak_game(unsat_3sat, 3)
    n, m = len(rows), len(cols)
    C = len(unsat_3sat)
    N, adj = game_to_bipdirsub(A, B)
    row_masks, col_masks = precompute_bitmasks(A, B)

    seed = 20261204
    traj_count = 0
    total_steps = 0
    for _ in range(500):
        I = set(range(n))
        J = set(range(m))
        rmask = (1 << n) - 1
        cmask = (1 << m) - 1
        d_mask = (1 << (n + m)) - 1
        while True:
            check_claims_abc_on_state(I, J, C, 3, r_idx, c_idx)
            assert len(I) >= C + 4 and len(J) >= C + 3
            moves = find_weak_moves_bitmask(row_masks, col_masks, I, J, rmask, cmask)
            if not moves:
                break
            seed = lcg_next(seed)
            kind, elim, dom = moves[seed % len(moves)]
            assert not (kind == 'R' and elim == r_idx['s'])
            if kind == 'R':
                I.remove(elim)
                rmask ^= (1 << elim)
                o_e = adj[elim] & d_mask
                o_d = adj[dom] & d_mask
                assert (o_e & o_d) == o_e
                d_mask ^= (1 << elim)
            else:
                J.remove(elim)
                cmask ^= (1 << elim)
                o_e = adj[n + elim] & d_mask
                o_d = adj[n + dom] & d_mask
                assert (o_e & o_d) == o_e
                d_mask ^= (1 << (n + elim))
            total_steps += 1
        assert any(c_idx[f'tc_{c}'] in J for c in range(C))
        traj_count += 1

    # Also run 500 full DirSub trajectories permitting cross-player eliminations
    dirsub_traj = 0
    dirsub_steps = 0
    cross_moves = 0
    for _ in range(500):
        I = set(range(n))
        J = set(range(m))
        d_mask = (1 << (n + m)) - 1
        while True:
            check_claims_abc_on_state(I, J, C, 3, r_idx, c_idx)
            assert len(I) >= 5 and len(J) >= 4
            active = sorted(I) + [n + j for j in sorted(J)]
            dmoves = []
            for v in active:
                o_v = adj[v] & d_mask
                for u in active:
                    if u != v and (o_v & adj[u]) == o_v:
                        dmoves.append((v, u))
            if not dmoves:
                break
            seed = lcg_next(seed)
            v, u = dmoves[seed % len(dmoves)]
            assert v != r_idx['s']
            v_is_row = v < n
            u_is_row = u < n
            if v_is_row != u_is_row:
                assert (adj[v] & d_mask) == 0
                assert len(I) >= 5 and len(J) >= 4
                cross_moves += 1
            if v_is_row:
                I.remove(v)
            else:
                J.remove(v - n)
            d_mask ^= (1 << v)
            dirsub_steps += 1
        assert any(c_idx[f'tc_{c}'] in J for c in range(C))
        dirsub_traj += 1

    assert cross_moves > 0
    print(f"Suite 2 PASS: 8-clause UNSAT 3SAT Claims A/B/C & DirSub simultaneous induction verified ({traj_count} 2-Weak/{total_steps} steps + {dirsub_traj} DirSub/{dirsub_steps} steps, cross_moves={cross_moves}).")


def run_suite_3():
    """Suite 3: 40 deterministic LCG arbitrary 3SAT stress tests (SAT witnesses + UNSAT invariants)."""
    seed = 9105107
    sat_tested = 0
    unsat_tested = 0

    for idx in range(40):
        nvars = 3 + (idx % 3)  # 3..5 vars
        nclauses = 2 + (idx % 10)  # 2..11 clauses (with possible repeats/tautologies)
        raw_clauses = []
        for _ in range(nclauses):
            cl = []
            for _ in range(3):
                seed = lcg_next(seed)
                v = 1 + (seed % nvars)
                seed = lcg_next(seed)
                lit = v if (seed % 2 == 0) else -v
                cl.append(lit)
            raw_clauses.append(tuple(cl))

        # Inject an explicit UNSAT core on every 4th test so UNSAT is strongly exercised
        if idx % 4 == 3:
            raw_clauses = [(s1, s2 * 2, s3 * 3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)] + raw_clauses[:2]

        norm_cl, norm_v = normalize_3sat(raw_clauses, nvars)
        orig_ass = solve_cnf_bruteforce(raw_clauses, nvars)
        norm_ass = solve_cnf_bruteforce(norm_cl, norm_v)
        assert (orig_ass is not None) == (norm_ass is not None)

        rows, cols, A, B, r_idx, c_idx = build_2weak_game(norm_cl, norm_v)
        n, m = len(rows), len(cols)
        N, adj = game_to_bipdirsub(A, B)
        C = len(norm_cl)

        if norm_ass is not None:
            steps = construct_elimination_witness(norm_cl, norm_v, norm_ass, r_idx, c_idx)
            verify_2weak_sequence(A, B, r_idx['s'], steps)
            dir_steps = [
                (elim if kind == 'R' else n + elim, dom if kind == 'R' else n + dom)
                for kind, elim, dom in steps
            ]
            verify_dirsub_sequence(N, adj, 0, dir_steps)
            sat_tested += 1
        else:
            row_masks, col_masks = precompute_bitmasks(A, B)
            # Run 25 adversarial LCG elimination trajectories verifying Claims A, B, C
            for _ in range(25):
                I = set(range(n))
                J = set(range(m))
                rmask = (1 << n) - 1
                cmask = (1 << m) - 1
                while True:
                    check_claims_abc_on_state(I, J, C, norm_v, r_idx, c_idx)
                    moves = find_weak_moves_bitmask(row_masks, col_masks, I, J, rmask, cmask)
                    if not moves:
                        break
                    seed = lcg_next(seed)
                    kind, elim, _ = moves[seed % len(moves)]
                    assert not (kind == 'R' and elim == r_idx['s'])
                    if kind == 'R':
                        I.remove(elim)
                        rmask ^= (1 << elim)
                    else:
                        J.remove(elim)
                        cmask ^= (1 << elim)
                assert any(c_idx[f'tc_{c}'] in J for c in range(C))
            unsat_tested += 1

    print(f"Suite 3 PASS: 40 LCG 3SAT reductions verified (sat={sat_tested} constructive 2-Weak+DirSub witnesses, unsat={unsat_tested} x 25 adversarial trajectories).")


def ast_self_audit():
    with open(__file__, 'r', encoding='utf-8') as f:
        src = f.read()
    tree = ast.parse(src)
    floats = []
    divs = []
    rands = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if 'random' in alias.name:
                    rands.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module and 'random' in node.module:
            rands.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'float':
            float_calls.append(node.lineno)
    assert not floats and not divs and not rands and not float_calls, (
        f"AST check failed: floats={floats}, divs={divs}, rands={rands}, float_calls={float_calls}"
    )


if __name__ == '__main__':
    t0 = time.monotonic_ns()
    ast_self_audit()
    run_suite_0()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    elapsed_ms = divmod(time.monotonic_ns() - t0, 1000000)[0]
    print(f"ALL VERIFICATION SUITES PASS (elapsed_ms={elapsed_ms})")
