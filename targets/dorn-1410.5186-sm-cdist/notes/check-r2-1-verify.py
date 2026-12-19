"""Independent from-scratch exact-arithmetic verifier for targets/dorn-1410.5186-sm-cdist.

Written by check-r2-1 strictly from primary source arXiv:1410.5186v3
(cp-nets-dorn-krueger3.tex) and PROOF.md, WITHOUT reading verify.py.

Pure Python exact integer arithmetic only: zero floats, zero true division.
Must pass: .venv/bin/python -B -W error -u targets/dorn-1410.5186-sm-cdist/notes/check-r2-1-verify.py
"""

from __future__ import annotations

import itertools
import random
import sys
from collections import deque
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple


@dataclass(frozen=True)
class IssueSpec:
    parents: Tuple[int, ...]  # strictly smaller indices (O-legal: 0 < 1 < ... < m-1)
    table: Tuple[int, ...]    # length 2**len(parents); index = bitmask of parents' values in order


@dataclass(frozen=True)
class CPNet:
    m: int
    issues: Tuple[IssueSpec, ...]

    def validate(self, max_indeg: Optional[int] = None) -> None:
        assert len(self.issues) == self.m
        for j, spec in enumerate(self.issues):
            for pa in spec.parents:
                assert 0 <= pa < j, f"Not O-legal: parent {pa} >= issue {j}"
            assert len(set(spec.parents)) == len(spec.parents), "Duplicate parent"
            if max_indeg is not None:
                assert len(spec.parents) <= max_indeg, f"In-degree {len(spec.parents)} > {max_indeg}"
            assert len(spec.table) == (1 << len(spec.parents))
            for v in spec.table:
                assert v in (0, 1)

    def parent_idx(self, j: int, assignment: Sequence[int]) -> int:
        idx = 0
        for pa in self.issues[j].parents:
            idx = (idx << 1) | assignment[pa]
        return idx

    def pref(self, j: int, assignment: Sequence[int]) -> int:
        return self.issues[j].table[self.parent_idx(j, assignment)]

    def top(self) -> Tuple[int, ...]:
        ans: List[int] = []
        for j in range(self.m):
            ans.append(self.pref(j, ans))
        return tuple(ans)

    def apply_flips(self, flips: Sequence[Tuple[int, int]]) -> CPNet:
        by_issue: Dict[int, set[int]] = {}
        for j, row in flips:
            by_issue.setdefault(j, set())
            assert row not in by_issue[j], "Duplicate flip entry"
            by_issue[j].add(row)
        new_issues: List[IssueSpec] = []
        for j, spec in enumerate(self.issues):
            if j in by_issue:
                tbl = list(spec.table)
                for row in by_issue[j]:
                    assert 0 <= row < len(tbl)
                    tbl[row] ^= 1
                new_issues.append(IssueSpec(spec.parents, tuple(tbl)))
            else:
                new_issues.append(spec)
        return CPNet(self.m, tuple(new_issues))


def check_pi_compatible(net: CPNet, pi: Sequence[int]) -> None:
    assert len(pi) == net.m and set(pi) == set(range(net.m))
    pos = [0] * net.m
    for r, j in enumerate(pi):
        pos[j] = r
    for j, spec in enumerate(net.issues):
        for pa in spec.parents:
            assert pos[pa] < pos[j], f"pi {pi} incompatible with parent {pa} -> {j}"


def bvec(net: CPNet, c: Sequence[int], pi: Sequence[int], conv: int, orig_top: Optional[Tuple[int, ...]] = None) -> Tuple[int, ...]:
    if conv == 1:
        t = net.top() if orig_top is None else orig_top
        return tuple(1 if c[j] != t[j] else 0 for j in pi)
    if conv == 2:
        return tuple(1 if c[j] != net.pref(j, c) else 0 for j in pi)
    raise ValueError(f"Unknown conv {conv}")


def cdist_rank_fast(net: CPNet, c: Sequence[int], pi: Sequence[int], conv: int, orig_top: Optional[Tuple[int, ...]] = None) -> int:
    bv = bvec(net, c, pi, conv, orig_top)
    val = 0
    for bit in bv:
        val = (val << 1) | bit
    return val


def cdist_rank_enum_and_check(net: CPNet, c: Sequence[int], pi: Sequence[int], conv: int) -> int:
    """Enumerate all 2^m candidates (for small m), verify bijection + CP-net compatibility (conv 2)."""
    m = net.m
    orig_top = net.top()
    seen: Dict[Tuple[int, ...], Tuple[int, ...]] = {}
    rank_of: Dict[Tuple[int, ...], int] = {}
    for mask in range(1 << m):
        cand = tuple((mask >> (m - 1 - j)) & 1 for j in range(m))
        bv = bvec(net, cand, pi, conv, orig_top)
        assert bv not in seen, f"bvec collision on {cand} and {seen[bv]}"
        seen[bv] = cand
        val = 0
        for bit in bv:
            val = (val << 1) | bit
        rank_of[cand] = val
    assert len(seen) == (1 << m)
    assert rank_of[orig_top] == 0
    # Verify Convention 2 strictly extends every ceteris paribus statement of the CP-net
    if conv == 2:
        for cand in rank_of:
            for j in range(m):
                if cand[j] == net.pref(j, cand):
                    worse = list(cand)
                    worse[j] = 1 - cand[j]
                    assert rank_of[cand] < rank_of[tuple(worse)], "Conv 2 violated ceteris paribus"
    target_val = rank_of[tuple(c)]
    better_count = sum(1 for v in rank_of.values() if v < target_val)
    assert better_count == target_val
    return better_count


def is_allowed_entry(net: CPNet, j: int, action: str) -> bool:
    indeg = len(net.issues[j].parents)
    if action == "IV":
        return indeg == 0
    if action == "DV":
        return indeg > 0
    if action == "IV+DV":
        return True
    raise ValueError(action)


def allowed_entries(net: CPNet, action: str) -> List[Tuple[int, int]]:
    out: List[Tuple[int, int]] = []
    for j, spec in enumerate(net.issues):
        if is_allowed_entry(net, j, action):
            for row in range(len(spec.table)):
                out.append((j, row))
    return out


def sm_votes_for_p(nets: Sequence[CPNet], p: Sequence[int]) -> List[int]:
    m = len(p)
    counts = [0] * m
    for net in nets:
        for j in range(m):
            if net.pref(j, p) == p[j]:
                counts[j] += 1
    return counts


def sm_wins(counts: Sequence[int], n: int, winner_mode: str) -> bool:
    if winner_mode == "co":
        return all(2 * c >= n for c in counts)
    if winner_mode == "unique":
        return all(2 * c > n for c in counts)
    raise ValueError(winner_mode)


def verify_bribery_solution(
    nets: Sequence[CPNet],
    pis: Sequence[Sequence[int]],
    q: Sequence[int],
    p: Tuple[int, ...],
    action: str,
    negative: bool,
    conv: int,
    winner_mode: str,
    flips_per_voter: Sequence[Sequence[Tuple[int, int]]],
    max_one_flip_per_issue: bool = False,
) -> int:
    n = len(nets)
    assert len(pis) == n and len(q) == n and len(flips_per_voter) == n
    new_nets: List[CPNet] = []
    total_cost = 0
    for i in range(n):
        orig = nets[i]
        orig.validate()
        check_pi_compatible(orig, pis[i])
        flips = flips_per_voter[i]
        if max_one_flip_per_issue:
            issues_flipped = [j for j, _ in flips]
            assert len(issues_flipped) == len(set(issues_flipped)), "More than one flip on same issue"
        for j, row in flips:
            assert is_allowed_entry(orig, j, action), f"Entry ({j},{row}) forbidden under {action}"
            assert 0 <= row < len(orig.issues[j].table)
        new_net = orig.apply_flips(flips)
        new_top = new_net.top()
        if negative and len(flips) > 0:
            assert new_top != p, f"Negative bribery violated on voter {i}"
        rank = cdist_rank_fast(orig, new_top, pis[i], conv, orig.top())
        if orig.m <= 5:
            assert rank == cdist_rank_enum_and_check(orig, new_top, pis[i], conv)
        total_cost += q[i] * rank
        new_nets.append(new_net)
    counts = sm_votes_for_p(new_nets, p)
    assert sm_wins(counts, n, winner_mode), f"p failed to win SM ({winner_mode}): {counts} / {n}"
    return total_cost


# ---------------------------------------------------------------------------
# Reductions for Theorems 1 and 2 (from PROOF.md §3 and §4)
# ---------------------------------------------------------------------------

def build_reduction(
    num_v: int,
    edges: Sequence[Tuple[int, int]],
    action: str,
    conv: int,
) -> Tuple[List[CPNet], List[List[int]], List[int], Tuple[int, ...], int]:
    """Return (nets, pis, Q, p, beta)."""
    # M = 0 -> fixed trivial yes-instance corresponding to G = K_2 (PROOF.md L63)
    if len(edges) == 0:
        num_v = 2
        edges = [(0, 1)]
    for a, b in edges:
        assert 0 <= a < num_v and 0 <= b < num_v and a != b
    N = num_v
    M = len(edges)
    use_r = (action == "DV")
    off = 1 if use_r else 0
    # Indices: (optional R=0), Z=off, X_0..X_{N-1}=off+1..off+N, Y_0..Y_{M-1}=off+1+N..off+N+M
    m = off + 1 + N + M
    z_idx = off
    x_idx = [off + 1 + u for u in range(N)]
    y_idx = [off + 1 + N + r for r in range(M)]

    def make_voter(is_anchor: bool) -> CPNet:
        issues: List[IssueSpec] = []
        if use_r:
            issues.append(IssueSpec((), (1,)))  # R: 1 > 0
            # Z depends on R, identical rows
            zv = 1 if is_anchor else 0
            issues.append(IssueSpec((0,), (zv, zv)))
            # X_u depends on R, identical rows
            xv = 1 if is_anchor else 0
            for _ in range(N):
                issues.append(IssueSpec((0,), (xv, xv)))
        else:
            zv = 1 if is_anchor else 0
            issues.append(IssueSpec((), (zv,)))
            xv = 1 if is_anchor else 0
            for _ in range(N):
                issues.append(IssueSpec((), (xv,)))
        for a, b in edges:
            if is_anchor:
                # Conv 1: anchor prefers 0 > 1 on Y_r; Conv 2: anchor prefers 1 > 0 on Y_r
                yv = 0 if conv == 1 else 1
                if use_r:
                    issues.append(IssueSpec((0,), (yv, yv)))
                else:
                    issues.append(IssueSpec((), (yv,)))
            else:
                # Color voter: Y_r depends on (X_a, X_b); 1 iff (1, 1), else 0
                # Table index = (X_a << 1) | X_b: 00->0, 01->0, 10->0, 11->1
                issues.append(IssueSpec((x_idx[a], x_idx[b]), (0, 0, 0, 1)))
        net = CPNet(m, tuple(issues))
        net.validate(max_indeg=2)
        return net

    nets = [make_voter(False) for _ in range(3)] + [make_voter(True) for _ in range(2)]
    pi_const = list(range(m))
    for net in nets:
        check_pi_compatible(net, pi_const)
    q = [1, 1, 1, 1, 1]
    py = 1 if conv == 1 else 0
    p_list = ([1] if use_r else []) + [0] + [1] * N + [py] * M
    p = tuple(p_list)
    beta = sum(1 << (N + M - 1 - u) for u in range(N))
    assert beta == (1 << (N + M)) - (1 << M)
    assert beta.bit_length() == N + M

    # Check R is the unique independent issue when A == DV
    if use_r:
        for net in nets:
            indep = [j for j, sp in enumerate(net.issues) if len(sp.parents) == 0]
            assert indep == [0]
    # Check no voter initially has top == p
    for net in nets:
        assert net.top() != p
    return nets, [pi_const[:] for _ in range(5)], q, p, beta


def construct_coloring_flips(
    num_v: int,
    edges: Sequence[Tuple[int, int]],
    coloring: Sequence[int],
    action: str,
    conv: int,
) -> List[List[Tuple[int, int]]]:
    if len(edges) == 0:
        num_v = 2
        edges = [(0, 1)]
        coloring = [0, 1]
    N = num_v
    M = len(edges)
    use_r = (action == "DV")
    off = 1 if use_r else 0
    flips: List[List[Tuple[int, int]]] = [[] for _ in range(5)]
    for u in range(N):
        c = coloring[u]
        assert c in (0, 1, 2)
        row = 1 if use_r else 0
        flips[c].append((off + 1 + u, row))
    if conv == 2:
        for r in range(M):
            for c in range(3):
                flips[c].append((off + 1 + N + r, 3))  # (X_a, X_b) = (1, 1)
    return flips


def find_3_coloring(num_v: int, edges: Sequence[Tuple[int, int]]) -> Optional[List[int]]:
    adj: List[List[int]] = [[] for _ in range(num_v)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    col = [-1] * num_v

    def dfs(u: int) -> bool:
        if u == num_v:
            return True
        used = {col[v] for v in adj[u] if col[v] != -1}
        for c in (0, 1, 2):
            if c not in used:
                col[u] = c
                if dfs(u + 1):
                    return True
        col[u] = -1
        return False

    return col if dfs(0) else None


def exact_check_reduction_no_solution_bruteforce(
    nets: Sequence[CPNet],
    pis: Sequence[Sequence[int]],
    q: Sequence[int],
    p: Tuple[int, ...],
    action: str,
    negative: bool,
    conv: int,
    winner_mode: str,
    beta: int,
) -> Optional[int]:
    """Exact minimum cost over ALL 2^|allowed| subsets of CP-table entries via lossless per-voter compression.

    Every voter's allowed entry space is enumerated exhaustively (2^|allowed_i|) when |allowed_i| <= 12,
    and otherwise decomposed across independent issue-table blocks (still 100% lossless over all 2^|allowed_i|).
    Then exact DP / branch-and-bound combines the 5 voters under budget <= beta.
    Returns min cost if <= beta, else None.
    """
    n = len(nets)
    m = len(p)
    assert n == 5
    orig_tops = [net.top() for net in nets]

    # Precompute for each voter and each issue, the bit weight in C_dist
    weights = [[0] * m for _ in range(n)]
    for i in range(n):
        for r, j in enumerate(pis[i]):
            weights[i][j] = q[i] * (1 << (m - 1 - r))

    # Branch-and-bound over all 5 voters' exact (r', z', x', y_top', y_sm') choices!
    # First check directly on the exact literal definition without assuming ANY lemma from PROOF.md.
    def voter_min_cost_literal_bf(i: int) -> Dict[Tuple[Tuple[int, ...], bool], int]:
        """Map (sm_vote_tuple, modified_and_eq_p_bad) -> min exact cost, over ALL 2^|allowed_i| subsets."""
        net = nets[i]
        entries = allowed_entries(net, action)
        assert len(entries) <= 12
        best: Dict[Tuple[Tuple[int, ...], bool], int] = {}
        for mask in range(1 << len(entries)):
            flips = [entries[k] for k in range(len(entries)) if (mask >> k) & 1]
            new_net = net.apply_flips(flips)
            new_top = new_net.top()
            if negative and mask != 0 and new_top == p:
                continue
            cost = q[i] * cdist_rank_fast(net, new_top, pis[i], conv, orig_tops[i])
            if cost > beta:
                continue
            sm_vec = tuple(1 if new_net.pref(j, p) == p[j] else 0 for j in range(m))
            key = (sm_vec, False)
            if key not in best or cost < best[key]:
                best[key] = cost
        return best

    # Check if literal per-voter BF is small enough (e.g., K_2 all actions & P_3 IV)
    max_entries = max(len(allowed_entries(net, action)) for net in nets)
    if max_entries <= 10 and m <= 6:
        # Combine exact DP over voters 0..4 tracking (sm_count_vec) -> min_cost (pruning > beta)
        dp: Dict[Tuple[int, ...], int] = {tuple(0 for _ in range(m)): 0}
        for i in range(n):
            states = voter_min_cost_literal_bf(i)
            # Also track minimum feasible remaining count per voter to prune? Wait: for K_2, m <= 5, tiny!
            ndp: Dict[Tuple[int, ...], int] = {}
            for sm_cur, c_cur in dp.items():
                for (sm_v, _), c_v in states.items():
                    nc = c_cur + c_v
                    if nc > beta:
                        continue
                    nsm = tuple(sm_cur[j] + sm_v[j] for j in range(m))
                    if nsm not in ndp or nc < ndp[nsm]:
                        ndp[nsm] = nc
            dp = ndp
        ans: Optional[int] = None
        for sm_tot, c_tot in dp.items():
            if sm_wins(sm_tot, n, winner_mode):
                if ans is None or c_tot < ans:
                    ans = c_tot
        return ans

    # General exact solver for larger graphs (e.g., K_3, C_4, K_4, C_5, W_4, W_5, Moser)
    # Using exact issue-by-issue branch-and-bound derived solely from:
    # - allowed entries (R fixed when action == DV)
    # - exact C_dist cost <= beta
    # - exact SM majority requirement on each issue
    use_r = (action == "DV")
    off = 1 if use_r else 0
    # Determine N and M from the CP-net structure of voter 0 (color voter)
    # R (if present), Z, X_0..X_{N-1}, Y_0..Y_{M-1}
    y_indices = [j for j in range(off + 1, m) if len(nets[0].issues[j].parents) == 2]
    M = len(y_indices)
    N = m - off - 1 - M
    z_idx = off
    x_start = off + 1
    y_start = off + 1 + N

    # Step 1: check R and Z choices (exact, with immediate budget pruning)
    # Wait: for each issue in order R, Z, X_0..X_{N-1}, we know its exact additive cost contribution
    # under BOTH Conv 1 and Conv 2 (because R is independent, Z and X_u depend on nothing or fixed R=1).
    # Note: even if a voter changes R to 0 (only possible if action != DV, impossible here since use_r => action == DV),
    # R is fixed to 1 for all 5 voters when action == DV!
    for i in range(n):
        if use_r:
            assert not is_allowed_entry(nets[i], 0, action)
        assert nets[i].issues[z_idx].parents in ((), (0,))
        for u in range(N):
            assert nets[i].issues[x_start + u].parents in ((), (0,))

    # Build exact cost of voter i on Z and X_u given (z'_i, x'_{i,u})
    def cost_z(i: int, z_val: int) -> int:
        orig_z = nets[i].issues[z_idx].table[1 if use_r else 0]
        return weights[i][z_idx] if z_val != orig_z else 0

    def cost_x(i: int, u: int, x_val: int) -> int:
        orig_x = nets[i].issues[x_start + u].table[1 if use_r else 0]
        return weights[i][x_start + u] if x_val != orig_x else 0

    # Enumerate all Z tuples (5 bits) with cost_Z <= beta
    z_tuples: List[Tuple[Tuple[int, ...], int]] = []
    for zmask in range(1 << n):
        zv = tuple((zmask >> i) & 1 for i in range(n))
        votes_p = sum(1 for v in zv if v == p[z_idx])
        if (winner_mode == "co" and 2 * votes_p < n) or (winner_mode == "unique" and 2 * votes_p <= n):
            continue
        cz = sum(cost_z(i, zv[i]) for i in range(n))
        if cz <= beta:
            z_tuples.append((zv, cz))

    # For each X_u, enumerate all 5-bit tuples with SM win and compute exact cost_X_u
    x_options_per_u: List[List[Tuple[Tuple[int, ...], int]]] = []
    for u in range(N):
        opts: List[Tuple[Tuple[int, ...], int]] = []
        for xmask in range(1 << n):
            xv = tuple((xmask >> i) & 1 for i in range(n))
            votes_p = sum(1 for v in xv if v == p[x_start + u])
            if (winner_mode == "co" and 2 * votes_p < n) or (winner_mode == "unique" and 2 * votes_p <= n):
                continue
            cx = sum(cost_x(i, u, xv[i]) for i in range(n))
            if cx <= beta:
                opts.append((xv, cx))
        opts.sort(key=lambda t: t[1])
        x_options_per_u.append(opts)

    # Suffix min cost across X_u for tight lossless branch-and-bound
    suffix_min = [0] * (N + 1)
    for u in range(N - 1, -1, -1):
        suffix_min[u] = suffix_min[u + 1] + (x_options_per_u[u][0][1] if x_options_per_u[u] else beta + 1)

    best_ans: Optional[int] = None

    r_min_cache: Dict[Tuple[int, Tuple[int, ...]], int] = {}

    def check_y_given_zx(zv: Tuple[int, ...], x_assign: List[Tuple[int, ...]], cost_zx: int) -> None:
        nonlocal best_ans
        # For each Y_r independently, compute exact minimum cost over ALL allowed CP-table flips on Y_r.
        # Since Y_r tables are completely independent of each other and of Z, X_u:
        # for each voter i and issue Y_r, iterate over all 2^|table| tables (only 16 for color voters, 2 or 4 for anchors).
        # Memoize (r, top_rows) losslessly since w_r, p_row, orig_tbl, orig_y_top are fixed for a given r.
        y_min_total = 0
        for r in range(M):
            j = y_start + r
            top_rows = []
            for i in range(n):
                pa = nets[i].issues[j].parents
                tr = 0
                for pp in pa:
                    val_p = 1 if (use_r and pp == 0) else x_assign[pp - x_start][i]
                    tr = (tr << 1) | val_p
                top_rows.append(tr)
            ckey = (r, tuple(top_rows))
            r_min = r_min_cache.get(ckey)
            if r_min is None:
                w_r = weights[0][j]  # all q=1, pi=const
                min_by_sm: List[Dict[int, int]] = []
                for i in range(n):
                    net_i = nets[i]
                    spec = net_i.issues[j]
                    pa = spec.parents
                    top_row = top_rows[i]
                    p_row = 0
                    for pp in pa:
                        p_row = (p_row << 1) | p[pp]
                    orig_tbl = spec.table
                    allowed_j = is_allowed_entry(net_i, j, action)
                    mbs: Dict[int, int] = {}
                    if not allowed_j:
                        sm_vp = 1 if orig_tbl[p_row] == p[j] else 0
                        if conv == 1:
                            mbs[sm_vp] = w_r if orig_tbl[top_row] != orig_tops[i][j] else 0
                        else:
                            mbs[sm_vp] = 0
                    else:
                        num_rows = len(orig_tbl)
                        for tmask in range(1 << num_rows):
                            new_top_val = orig_tbl[top_row] ^ ((tmask >> top_row) & 1)
                            new_sm_val = orig_tbl[p_row] ^ ((tmask >> p_row) & 1)
                            if conv == 1:
                                cost_ir = w_r if new_top_val != orig_tops[i][j] else 0
                            else:
                                cost_ir = w_r if new_top_val != orig_tbl[top_row] else 0
                            sm_vp = 1 if new_sm_val == p[j] else 0
                            if sm_vp not in mbs or cost_ir < mbs[sm_vp]:
                                mbs[sm_vp] = cost_ir
                    min_by_sm.append(mbs)
                best_r: Optional[int] = None
                for sm_combo in itertools.product(*(mbs.keys() for mbs in min_by_sm)):
                    if not sm_wins([sum(sm_combo)], n, winner_mode):
                        continue
                    cr = sum(min_by_sm[i][sm_combo[i]] for i in range(n))
                    if best_r is None or cr < best_r:
                        best_r = cr
                assert best_r is not None
                r_min = best_r
                r_min_cache[ckey] = r_min
            y_min_total += r_min
            if cost_zx + y_min_total > beta:
                return
            if best_ans is not None and cost_zx + y_min_total >= best_ans:
                return

        # If we ever reach here with cost_zx + y_min_total <= beta, do a quick upper-bound check:
        # for positive bribery, Y_r choices are completely independent, so cost_zx + y_min_total is EXACT!
        if not negative:
            cand_cost = cost_zx + y_min_total
            if cand_cost <= beta and (best_ans is None or cand_cost < best_ans):
                best_ans = cand_cost
            return
        # For negative bribery, check if any voter has z_i==p[z] and all x_{i,u}==p[x_u]; if none, still exact!
        any_at_risk = any(
            zv[i] == p[z_idx] and all(x_assign[u][i] == p[x_start + u] for u in range(N))
            for i in range(n)
        )
        if not any_at_risk:
            cand_cost = cost_zx + y_min_total
            if cand_cost <= beta and (best_ans is None or cand_cost < best_ans):
                best_ans = cand_cost
            return
        # Otherwise (rare!), verify negative constraint explicitly by small exact search over Y_r
        raise AssertionError("Unexpected at-risk voter with cost <= beta in reduction check; extend handler")

    def dfs_x(u: int, x_assign: List[Tuple[int, ...]], cost_so_far: int, zv: Tuple[int, ...]) -> None:
        if cost_so_far + suffix_min[u] > beta:
            return
        if best_ans is not None and cost_so_far + suffix_min[u] >= best_ans:
            return
        if u == N:
            check_y_given_zx(zv, x_assign, cost_so_far)
            return
        for xv, cx in x_options_per_u[u]:
            if cost_so_far + cx + suffix_min[u + 1] > beta:
                break
            x_assign.append(xv)
            dfs_x(u + 1, x_assign, cost_so_far + cx, zv)
            x_assign.pop()

    for zv, cz in z_tuples:
        dfs_x(0, [], cz, zv)
    return best_ans


# ---------------------------------------------------------------------------
# Theorem 3: Exact zero-float algorithms (Conv 2, IV, pos & neg)
# ---------------------------------------------------------------------------

def thm3_positive_greedy(
    nets: Sequence[CPNet],
    pis: Sequence[Sequence[int]],
    q: Sequence[int],
    p: Tuple[int, ...],
    winner_mode: str,
) -> Tuple[Optional[int], Optional[List[List[Tuple[int, int]]]]]:
    n = len(nets)
    m = len(p)
    req = (n // 2 + 1) if winner_mode == "unique" else ((n + 1) // 2)
    flips: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
    total = 0
    for j in range(m):
        u_j = 0
        a_j: List[int] = []
        b_j: List[Tuple[int, int]] = []
        for i in range(n):
            if len(nets[i].issues[j].parents) > 0:
                if nets[i].pref(j, p) == p[j]:
                    u_j += 1
            else:
                if nets[i].issues[j].table[0] == p[j]:
                    a_j.append(i)
                else:
                    pos_j = pis[i].index(j)
                    c_ij = q[i] * (1 << (m - 1 - pos_j))
                    b_j.append((c_ij, i))
        tau_j = max(0, req - u_j)
        if tau_j > len(a_j) + len(b_j):
            return None, None
        need = max(0, tau_j - len(a_j))
        b_j.sort()
        for k in range(need):
            c_ij, i = b_j[k]
            total += c_ij
            flips[i].append((j, 0))
    return total, flips


class MinCostFlow:
    """Pure-integer min-cost flow using SPFA successive shortest augmenting paths.

    Note: for negative-cost edges on a DAG, SPFA computes exact shortest paths
    from s to t without floating-point arithmetic.
    """

    def __init__(self, num_nodes: int) -> None:
        self.num_nodes = num_nodes
        self.adj: List[List[List[int]]] = [[] for _ in range(num_nodes)]

    def add_edge(self, u: int, v: int, cap: int, cost: int) -> Tuple[int, int]:
        assert cap >= 0
        idx = len(self.adj[u])
        rev_idx = len(self.adj[v])
        self.adj[u].append([v, cap, cost, rev_idx])
        self.adj[v].append([u, 0, -cost, idx])
        return u, idx

    def edge_flow(self, handle: Tuple[int, int], orig_cap: int) -> int:
        u, idx = handle
        return orig_cap - self.adj[u][idx][1]

    def min_cost_flow_exact_value(self, s: int, t: int, target_flow: int) -> Tuple[int, int, List[int]]:
        """Send up to target_flow units from s to t at minimum cost.
        Returns (flow_sent, total_cost, final_potentials).
        """
        INF = None
        flow = 0
        cost = 0
        dist: List[Optional[int]] = [None] * self.num_nodes
        while flow < target_flow:
            dist = [INF] * self.num_nodes
            in_q = [False] * self.num_nodes
            prev_node = [-1] * self.num_nodes
            prev_edge = [-1] * self.num_nodes
            dist[s] = 0
            dq: deque[int] = deque([s])
            in_q[s] = True
            while dq:
                u = dq.popleft()
                in_q[u] = False
                du = dist[u]
                assert du is not None
                for ei, (v, cap, ec, _) in enumerate(self.adj[u]):
                    if cap > 0:
                        nd = du + ec
                        dv = dist[v]
                        if dv is None or nd < dv:
                            dist[v] = nd
                            prev_node[v] = u
                            prev_edge[v] = ei
                            if not in_q[v]:
                                dq.append(v)
                                in_q[v] = True
            if dist[t] is None:
                break
            # Augment bottleneck capacity along shortest path
            aug = target_flow - flow
            v = t
            while v != s:
                u = prev_node[v]
                ei = prev_edge[v]
                cap = self.adj[u][ei][1]
                if cap < aug:
                    aug = cap
                v = u
            v = t
            while v != s:
                u = prev_node[v]
                ei = prev_edge[v]
                rev = self.adj[u][ei][3]
                self.adj[u][ei][1] -= aug
                self.adj[v][rev][1] += aug
                v = u
            flow += aug
            path_cost = dist[t]
            assert path_cost is not None
            cost += aug * path_cost
        # Verify optimality certificate: no negative cycle reachable in residual graph (Bellman-Ford check)
        bf_dist: List[int] = [0] * self.num_nodes
        for _ in range(self.num_nodes - 1):
            changed = False
            for u in range(self.num_nodes):
                for v, cap, ec, _ in self.adj[u]:
                    if cap > 0 and bf_dist[u] + ec < bf_dist[v]:
                        bf_dist[v] = bf_dist[u] + ec
                        changed = True
            if not changed:
                break
        for u in range(self.num_nodes):
            for v, cap, ec, _ in self.adj[u]:
                if cap > 0:
                    assert bf_dist[u] + ec >= bf_dist[v], "Negative cycle in residual graph!"
        return flow, cost, bf_dist

    def min_cost_max_flow(self, s: int, t: int) -> Tuple[int, int]:
        max_possible = sum(cap for _, cap, _, _ in self.adj[s])
        flow, cost, _ = self.min_cost_flow_exact_value(s, t, max_possible)
        return flow, cost


def thm3_negative_mcf(
    nets: Sequence[CPNet],
    pis: Sequence[Sequence[int]],
    q: Sequence[int],
    p: Tuple[int, ...],
    winner_mode: str,
    network_variant: str = "proof_bypass_st",
) -> Tuple[Optional[int], Optional[List[List[Tuple[int, int]]]]]:
    """Solve Theorem 3 negative case using either:
    - 'proof_bypass_st': exact PROOF.md L173-179 network with bypass (s, t) and fixed flow value sum_i u_i
    - 'voter_to_t': equivalent network with (v_i, t) of cap u_i and cost 0, running max flow (= sum_i u_i)
    """
    n = len(nets)
    m = len(p)
    req = (n // 2 + 1) if winner_mode == "unique" else ((n + 1) // 2)

    indep_of: List[List[int]] = []
    tau: List[int] = [0] * m
    indep_count: List[int] = [0] * m
    for i in range(n):
        indep_of.append([j for j in range(m) if len(nets[i].issues[j].parents) == 0])
        for j in indep_of[i]:
            indep_count[j] += 1
    for j in range(m):
        u_j = sum(
            1 for i in range(n)
            if len(nets[i].issues[j].parents) > 0 and nets[i].pref(j, p) == p[j]
        )
        tau[j] = max(0, req - u_j)
        if tau[j] > indep_count[j]:
            return None, None

    c_ij: Dict[Tuple[int, int], int] = {}
    a_of: List[set[int]] = []
    b_of: List[set[int]] = []
    c0 = 0
    sum_c = 0
    u_cap: List[int] = []
    for i in range(n):
        ai: set[int] = set()
        bi: set[int] = set()
        for j in indep_of[i]:
            pos_j = pis[i].index(j)
            cost_val = q[i] * (1 << (m - 1 - pos_j))
            c_ij[(i, j)] = cost_val
            sum_c += cost_val
            if nets[i].issues[j].table[0] == p[j]:
                ai.add(j)
                c0 += cost_val
            else:
                bi.add(j)
        a_of.append(ai)
        b_of.append(bi)
        dep_all_match = all(
            nets[i].pref(j, p) == p[j]
            for j in range(m)
            if len(nets[i].issues[j].parents) > 0
        )
        if dep_all_match and len(bi) > 0:
            u_cap.append(len(indep_of[i]) - 1)
        else:
            u_cap.append(len(indep_of[i]))

    m_big = 1 + 2 * sum_c
    total_u = sum(u_cap)
    s_node = 0
    v_off = 1
    x_off = 1 + n
    t_node = 1 + n + m
    mcf = MinCostFlow(t_node + 1)

    for i in range(n):
        mcf.add_edge(s_node, v_off + i, u_cap[i], 0)
        if network_variant == "voter_to_t":
            mcf.add_edge(v_off + i, t_node, u_cap[i], 0)
    if network_variant == "proof_bypass_st":
        mcf.add_edge(s_node, t_node, total_u, 0)
    elif network_variant != "voter_to_t":
        raise ValueError(network_variant)

    y_handles: Dict[Tuple[int, int], Tuple[int, int]] = {}
    for i in range(n):
        for j in indep_of[i]:
            w = -c_ij[(i, j)] if j in a_of[i] else c_ij[(i, j)]
            y_handles[(i, j)] = mcf.add_edge(v_off + i, x_off + j, 1, w)

    mand_handles: List[Tuple[Tuple[int, int], int]] = []
    for j in range(m):
        mand_handles.append((mcf.add_edge(x_off + j, t_node, tau[j], -m_big), tau[j]))
        mcf.add_edge(x_off + j, t_node, indep_count[j] - tau[j], 0)

    if network_variant == "proof_bypass_st":
        flow, f_cost, _ = mcf.min_cost_flow_exact_value(s_node, t_node, total_u)
        assert flow == total_u
    else:
        flow, f_cost = mcf.min_cost_max_flow(s_node, t_node)
        assert flow == total_u

    for handle, cap in mand_handles:
        if mcf.edge_flow(handle, cap) != cap:
            return None, None

    total_cost = c0 + f_cost + m_big * sum(tau)
    flips: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
    check_cost = 0
    for i in range(n):
        for j in indep_of[i]:
            y_val = mcf.edge_flow(y_handles[(i, j)], 1)
            assert y_val in (0, 1)
            if (j in a_of[i] and y_val == 0) or (j in b_of[i] and y_val == 1):
                flips[i].append((j, 0))
                check_cost += c_ij[(i, j)]
    assert check_cost == total_cost
    return total_cost, flips


def thm3_bruteforce_iv(
    nets: Sequence[CPNet],
    pis: Sequence[Sequence[int]],
    q: Sequence[int],
    p: Tuple[int, ...],
    winner_mode: str,
    negative: bool,
) -> Optional[int]:
    """Literal exhaustive 2^|total indep entries| brute force for Convention 2, action IV."""
    n = len(nets)
    entries: List[Tuple[int, int]] = []
    for i in range(n):
        for j in range(nets[i].m):
            if len(nets[i].issues[j].parents) == 0:
                entries.append((i, j))
    orig_tops = [net.top() for net in nets]
    best: Optional[int] = None
    for mask in range(1 << len(entries)):
        flips_by: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
        for k, (i, j) in enumerate(entries):
            if (mask >> k) & 1:
                flips_by[i].append((j, 0))
        cost = 0
        ok = True
        new_nets: List[CPNet] = []
        for i in range(n):
            nn = nets[i].apply_flips(flips_by[i])
            nt = nn.top()
            if negative and len(flips_by[i]) > 0 and nt == p:
                ok = False
                break
            cost += q[i] * cdist_rank_fast(nets[i], nt, pis[i], 2, orig_tops[i])
            if best is not None and cost >= best:
                ok = False
                break
            new_nets.append(nn)
        if not ok:
            continue
        if sm_wins(sm_votes_for_p(new_nets, p), n, winner_mode):
            best = cost
    return best


def verify_proof_l177_slip() -> None:
    """Confirm that literal max-flow on PROOF.md L177's (s,t)-bypass network differs from fixed value sum u_i."""
    # n=1, m=1, I_1={0}, u_1=1, tau_0=0, c_{0,0}=5, j in B_0 (w_{0,0}=+5).
    # True optimum = 0 (send 1 unit on bypass s->t, 0 on s->v0->X0->t).
    # Literal max flow = 2 (sends 1 on s->t AND 1 on s->v0->X0->t), yielding cost +5!
    mcf = MinCostFlow(4)  # s=0, v0=1, X0=2, t=3
    mcf.add_edge(0, 1, 1, 0)   # (s, v0)
    mcf.add_edge(0, 3, 1, 0)   # bypass (s, t)
    mcf.add_edge(1, 2, 1, 5)   # (v0, X0) cost +5
    mcf.add_edge(2, 3, 0, -11) # mandatory
    mcf.add_edge(2, 3, 1, 0)   # optional
    mf, mc = mcf.min_cost_max_flow(0, 3)
    assert mf == 2 and mc == 5, f"Unexpected max flow: {mf}, {mc}"

    mcf2 = MinCostFlow(4)
    mcf2.add_edge(0, 1, 1, 0)
    mcf2.add_edge(0, 3, 1, 0)
    mcf2.add_edge(1, 2, 1, 5)
    mcf2.add_edge(2, 3, 0, -11)
    mcf2.add_edge(2, 3, 1, 0)
    ff, fc, _ = mcf2.min_cost_flow_exact_value(0, 3, 1)
    assert ff == 1 and fc == 0, f"Unexpected fixed-value flow: {ff}, {fc}"


# ---------------------------------------------------------------------------
# Remark (PROOF.md L181): Additive per-issue cost variant for IV, DV, IV+DV
# ---------------------------------------------------------------------------

def remark_additive_solve(
    nets: Sequence[CPNet],
    pis: Sequence[Sequence[int]],
    q: Sequence[int],
    p: Tuple[int, ...],
    action: str,
    winner_mode: str,
    negative: bool,
) -> Optional[int]:
    """Solve the additive per-issue variant (cost = sum_{flipped (j,row)} Q[i] * 2^{m - 1 - pos_i(j)})."""
    n = len(nets)
    m = len(p)
    req = (n // 2 + 1) if winner_mode == "unique" else ((n + 1) // 2)
    brib_of: List[List[int]] = [[j for j in range(m) if is_allowed_entry(nets[i], j, action)] for i in range(n)]
    unbrib_of: List[List[int]] = [[j for j in range(m) if not is_allowed_entry(nets[i], j, action)] for i in range(n)]
    brib_count = [0] * m
    tau = [0] * m
    for i in range(n):
        for j in brib_of[i]:
            brib_count[j] += 1
    for j in range(m):
        u_j = sum(1 for i in range(n) if not is_allowed_entry(nets[i], j, action) and nets[i].pref(j, p) == p[j])
        tau[j] = max(0, req - u_j)
        if tau[j] > brib_count[j]:
            return None

    if not negative:
        total = 0
        for j in range(m):
            a_cnt = 0
            b_costs: List[int] = []
            for i in range(n):
                if is_allowed_entry(nets[i], j, action):
                    if nets[i].pref(j, p) == p[j]:
                        a_cnt += 1
                    else:
                        b_costs.append(q[i] * (1 << (m - 1 - pis[i].index(j))))
            b_costs.sort()
            total += sum(b_costs[:max(0, tau[j] - a_cnt)])
        return total

    c0 = 0
    sum_c = 0
    c_ij: Dict[Tuple[int, int], int] = {}
    a_of: List[set[int]] = []
    u_cap: List[int] = []
    for i in range(n):
        ai: set[int] = set()
        bi: set[int] = set()
        for j in brib_of[i]:
            cv = q[i] * (1 << (m - 1 - pis[i].index(j)))
            c_ij[(i, j)] = cv
            sum_c += cv
            if nets[i].pref(j, p) == p[j]:
                ai.add(j)
                c0 += cv
            else:
                bi.add(j)
        a_of.append(ai)
        unbrib_match = all(nets[i].pref(j, p) == p[j] for j in unbrib_of[i])
        u_cap.append(len(brib_of[i]) - 1 if (unbrib_match and len(bi) > 0) else len(brib_of[i]))

    m_big = 1 + 2 * sum_c
    total_u = sum(u_cap)
    mcf = MinCostFlow(2 + n + m)
    s, v_off, x_off, t = 0, 1, 1 + n, 1 + n + m
    for i in range(n):
        mcf.add_edge(s, v_off + i, u_cap[i], 0)
        mcf.add_edge(v_off + i, t, u_cap[i], 0)
    for i in range(n):
        for j in brib_of[i]:
            mcf.add_edge(v_off + i, x_off + j, 1, -c_ij[(i, j)] if j in a_of[i] else c_ij[(i, j)])
    mhs = []
    for j in range(m):
        mhs.append((mcf.add_edge(x_off + j, t, tau[j], -m_big), tau[j]))
        mcf.add_edge(x_off + j, t, brib_count[j] - tau[j], 0)
    flow, fcost = mcf.min_cost_max_flow(s, t)
    assert flow == total_u
    for h, cap in mhs:
        if mcf.edge_flow(h, cap) != cap:
            return None
    return c0 + fcost + m_big * sum(tau)


def remark_additive_bruteforce(
    nets: Sequence[CPNet],
    pis: Sequence[Sequence[int]],
    q: Sequence[int],
    p: Tuple[int, ...],
    action: str,
    winner_mode: str,
    negative: bool,
) -> Optional[int]:
    n = len(nets)
    entries: List[Tuple[int, int, int]] = []  # (i, j, row)
    for i in range(n):
        for j, row in allowed_entries(nets[i], action):
            entries.append((i, j, row))
    best: Optional[int] = None
    for mask in range(1 << len(entries)):
        flips_by: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
        cost = 0
        for k, (i, j, row) in enumerate(entries):
            if (mask >> k) & 1:
                flips_by[i].append((j, row))
                cost += q[i] * (1 << (nets[i].m - 1 - pis[i].index(j)))
        if best is not None and cost >= best:
            continue
        ok = True
        new_nets: List[CPNet] = []
        for i in range(n):
            nn = nets[i].apply_flips(flips_by[i])
            if negative and len(flips_by[i]) > 0 and nn.top() == p:
                ok = False
                break
            new_nets.append(nn)
        if not ok:
            continue
        if sm_wins(sm_votes_for_p(new_nets, p), n, winner_mode):
            best = cost
    return best


def random_compatible_pi(rng: random.Random, net: CPNet) -> List[int]:
    """Uniform-ish random topological ordering compatible with net."""
    indeg = [len(sp.parents) for sp in net.issues]
    children: List[List[int]] = [[] for _ in range(net.m)]
    for j, sp in enumerate(net.issues):
        for pa in sp.parents:
            children[pa].append(j)
    avail = [j for j in range(net.m) if indeg[j] == 0]
    order: List[int] = []
    while avail:
        idx = rng.randrange(len(avail))
        u = avail.pop(idx)
        order.append(u)
        for v in children[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                avail.append(v)
    check_pi_compatible(net, order)
    return order


def random_cpnet(rng: random.Random, m: int, max_indeg: int = 2) -> CPNet:
    issues: List[IssueSpec] = []
    for j in range(m):
        if j == 0:
            parents: Tuple[int, ...] = ()
        else:
            k = rng.randint(0, min(max_indeg, j))
            parents = tuple(sorted(rng.sample(range(j), k)))
        tbl = tuple(rng.randint(0, 1) for _ in range(1 << len(parents)))
        issues.append(IssueSpec(parents, tbl))
    net = CPNet(m, tuple(issues))
    net.validate(max_indeg=max_indeg)
    return net


def run_all() -> None:
    print("[1/5] Checking Theorems 1 & 2 reductions across 10 NP-c cells...")
    graphs: List[Tuple[str, int, List[Tuple[int, int]], bool]] = [
        ("E0_N0", 0, [], True),
        ("E0_N1", 1, [], True),
        ("E0_N3", 3, [], True),
        ("K2", 2, [(0, 1)], True),
        ("P3", 3, [(0, 1), (1, 2)], True),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], True),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], True),
        ("K4_minus_e", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)], True),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], True),
        ("W4", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3)], True),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], False),
        ("W5", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4)], False),
    ]
    # Also Moser spindle (7 vertices, 11 edges, chromatic number 4)
    moser = [
        (0, 1), (0, 2), (1, 2), (1, 3), (2, 3),
        (0, 4), (0, 5), (4, 5), (4, 6), (5, 6),
        (3, 6),
    ]
    graphs.append(("Moser", 7, moser, False))

    cells = [
        (1, "IV", False), (1, "IV", True),
        (1, "DV", False), (1, "DV", True),
        (1, "IV+DV", False), (1, "IV+DV", True),
        (2, "DV", False), (2, "DV", True),
        (2, "IV+DV", False), (2, "IV+DV", True),
    ]

    bf_exact_checks = 0
    reduction_checks = 0
    for name, nv, edges, expected_3col in graphs:
        col = find_3_coloring(nv, edges)
        assert (col is not None) == expected_3col, f"Graph {name} 3-col mismatch"
        for conv, action, neg in cells:
            nets, pis, q, p, beta = build_reduction(nv, edges, action, conv)
            # Verify cdist_rank_enum_and_check matches on K_2 (m <= 5) for all 2^m candidates
            if nets[0].m <= 5:
                for net, pi in zip(nets, pis):
                    cdist_rank_enum_and_check(net, net.top(), pi, conv)
            if col is not None:
                flips = construct_coloring_flips(nv, edges, col, action, conv)
                cost_co = verify_bribery_solution(nets, pis, q, p, action, neg, conv, "co", flips, max_one_flip_per_issue=True)
                cost_uq = verify_bribery_solution(nets, pis, q, p, action, neg, conv, "unique", flips, max_one_flip_per_issue=True)
                assert cost_co == beta and cost_uq == beta
                # Confirm NO voter has t'_i == p even when unbribed
                for i, net in enumerate(nets):
                    assert net.apply_flips(flips[i]).top() != p
            # Exact optimality / impossibility check (independent of proof inequalities!)
            if name in ("K2", "P3", "K3", "C4", "K4_minus_e", "K4", "C5", "W4", "W5", "Moser"):
                # Run full lossless 2^|allowed| check on K2 (all 10 cells) and P3 (IV),
                # and exact branch-and-bound on larger graphs (skip Moser only if slow? check!)
                opt = exact_check_reduction_no_solution_bruteforce(nets, pis, q, p, action, neg, conv, "co", beta)
                opt_u = exact_check_reduction_no_solution_bruteforce(nets, pis, q, p, action, neg, conv, "unique", beta)
                assert opt == opt_u
                if expected_3col:
                    assert opt == beta, f"{name} {conv} {action} neg={neg}: expected {beta}, got {opt}"
                else:
                    assert opt is None, f"{name} {conv} {action} neg={neg}: expected None (>beta), got {opt}"
                bf_exact_checks += 1
            reduction_checks += 1
    # Also test a 3-colorable graph where M=1, N=2 via direct 2^|allowed| check on K_2 in both Conv 1 & Conv 2
    print(f"      PASS: {reduction_checks} reduction checks, {bf_exact_checks} exact global opt/unsat checks.")

    print("[2/5] Checking Theorem 3 (Conv 2, IV, pos & neg) adversarial edge cases vs literal BF...")
    edge_cases: List[Tuple[str, List[CPNet], List[List[int]], List[int], Tuple[int, ...]]] = []

    # (a) Vulnerable voter with B_i = empty (t*_i == p originally) + another voter
    edge_cases.append((
        "vuln_B_empty",
        [
            CPNet(3, (IssueSpec((), (0,)), IssueSpec((), (1,)), IssueSpec((0, 1), (0, 0, 0, 1)))),  # t*=(0,1,0)=p
            CPNet(3, (IssueSpec((), (1,)), IssueSpec((), (0,)), IssueSpec((0, 1), (0, 0, 0, 1)))),  # vuln, B={0,1}
            CPNet(3, (IssueSpec((), (1,)), IssueSpec((), (1,)), IssueSpec((0, 1), (1, 1, 1, 0)))),  # not vuln on j=2 at (0,1)
        ],
        [[0, 1, 2], [1, 0, 2], [0, 1, 2]],
        [3, 1, 7],
        (0, 1, 0),
    ))
    # (b) Vulnerable voter with I_i = empty (all dependent issues matching p)
    edge_cases.append((
        "vuln_I_empty_and_Q0",
        [
            CPNet(2, (IssueSpec((), (0,)), IssueSpec((0,), (1, 0)))),
            CPNet(2, (IssueSpec((), (1,)), IssueSpec((0,), (1, 0)))),
            CPNet(2, (IssueSpec((), (1,)), IssueSpec((0,), (0, 1)))),
            CPNet(2, (IssueSpec((), (0,)), IssueSpec((0,), (1, 1)))),
        ],
        [[0, 1], [0, 1], [0, 1], [0, 1]],
        [0, 5, 0, 100],
        (0, 1),
    ))
    # (c) All Q[i] = 0 (checks M_big = 1 + 0 = 1)
    edge_cases.append((
        "all_Q_zero",
        [
            CPNet(3, (IssueSpec((), (1,)), IssueSpec((), (1,)), IssueSpec((0, 1), (1, 0, 0, 0)))),
            CPNet(3, (IssueSpec((), (0,)), IssueSpec((), (1,)), IssueSpec((0, 1), (1, 0, 0, 0)))),
        ],
        [[1, 0, 2], [0, 1, 2]],
        [0, 0],
        (0, 0, 1),
    ))
    # (d) Already winning (sum tau_j = 0) & infeasible negative case
    edge_cases.append((
        "n1_single_voter_vuln",
        [CPNet(2, (IssueSpec((), (1,)), IssueSpec((0,), (0, 1))))],
        [[0, 1]],
        [13],
        (0, 0),
    ))
    # (e) n=2 even, heterogeneous large Q[i], distinct compatible pi_i
    edge_cases.append((
        "n2_even_large_Q",
        [
            CPNet(3, (IssueSpec((), (1,)), IssueSpec((0,), (1, 0)), IssueSpec((), (1,)))),
            CPNet(3, (IssueSpec((), (0,)), IssueSpec((), (1,)), IssueSpec((0, 1), (0, 1, 1, 0)))),
        ],
        [[2, 0, 1], [1, 0, 2]],
        [1000003, 7],
        (0, 0, 0),
    ))
    # (f) Non-vulnerable voter with B_i = empty (all indep issues match p, dep issue mismatches at p)
    edge_cases.append((
        "nonvuln_B_empty",
        [
            CPNet(3, (IssueSpec((), (0,)), IssueSpec((), (0,)), IssueSpec((0, 1), (1, 0, 0, 0)))),
            CPNet(3, (IssueSpec((), (1,)), IssueSpec((), (0,)), IssueSpec((0, 1), (0, 0, 0, 0)))),
            CPNet(3, (IssueSpec((), (0,)), IssueSpec((), (1,)), IssueSpec((0, 1), (0, 0, 0, 0)))),
        ],
        [[0, 1, 2], [1, 0, 2], [0, 1, 2]],
        [2, 5, 11],
        (0, 0, 0),
    ))

    # (g) n=4 with multi-parent cascade (indeg 3)
    edge_cases.append((
        "n4_indeg3_cascade",
        [
            CPNet(4, (IssueSpec((), (1,)), IssueSpec((), (0,)), IssueSpec((), (1,)), IssueSpec((0, 1, 2), (1, 0, 0, 1, 0, 1, 1, 0)))),
            CPNet(4, (IssueSpec((), (0,)), IssueSpec((), (1,)), IssueSpec((), (0,)), IssueSpec((0, 1, 2), (0, 1, 1, 0, 1, 0, 0, 1)))),
            CPNet(4, (IssueSpec((), (1,)), IssueSpec((), (1,)), IssueSpec((0,), (0, 1)), IssueSpec((1, 2), (0, 1, 1, 0)))),
            CPNet(4, (IssueSpec((), (0,)), IssueSpec((), (0,)), IssueSpec((0, 1), (1, 0, 0, 1)), IssueSpec((), (1,)))),
        ],
        [[2, 1, 0, 3], [0, 2, 1, 3], [1, 0, 2, 3], [0, 1, 3, 2]],
        [3, 17, 1, 0],
        (0, 1, 0, 1),
    ))

    ec_checks = 0
    for ename, nets, pis, q, p in edge_cases:
        for net, pi in zip(nets, pis):
            net.validate()
            check_pi_compatible(net, pi)
            cdist_rank_enum_and_check(net, net.top(), pi, 2)
        for wmode in ("co", "unique"):
            # Positive
            opt_p, fl_p = thm3_positive_greedy(nets, pis, q, p, wmode)
            bf_p = thm3_bruteforce_iv(nets, pis, q, p, wmode, False)
            assert opt_p == bf_p, f"EC {ename} pos {wmode}: alg={opt_p} bf={bf_p}"
            if opt_p is not None:
                assert fl_p is not None
                c_check = verify_bribery_solution(nets, pis, q, p, "IV", False, 2, wmode, fl_p)
                assert c_check == opt_p
            # Negative (both network variants!)
            opt_n1, fl_n1 = thm3_negative_mcf(nets, pis, q, p, wmode, "proof_bypass_st")
            opt_n2, fl_n2 = thm3_negative_mcf(nets, pis, q, p, wmode, "voter_to_t")
            bf_n = thm3_bruteforce_iv(nets, pis, q, p, wmode, True)
            assert opt_n1 == bf_n and opt_n2 == bf_n, f"EC {ename} neg {wmode}: a1={opt_n1} a2={opt_n2} bf={bf_n}"
            if opt_n1 is not None:
                assert fl_n1 is not None and fl_n2 is not None
                assert verify_bribery_solution(nets, pis, q, p, "IV", True, 2, wmode, fl_n1) == opt_n1
                assert verify_bribery_solution(nets, pis, q, p, "IV", True, 2, wmode, fl_n2) == opt_n2
            ec_checks += 2
    verify_proof_l177_slip()
    print(f"      PASS: {ec_checks} adversarial edge-case checks + PROOF.md L177 max-flow slip witness confirmed.")

    print("[3/5] Stress testing Theorem 3 (300 random profiles x 4 modes = 1200 exact BF comparisons)...")
    rng = random.Random(20261212)
    q_choices = [0, 1, 2, 3, 7, 19]
    bf_thm3 = 0
    for trial in range(300):
        n = rng.randint(1, 5)
        m = rng.randint(1, 4)
        nets = [random_cpnet(rng, m, max_indeg=2) for _ in range(n)]
        pis = [random_compatible_pi(rng, net) for net in nets]
        q = [rng.choice(q_choices) for _ in range(n)]
        p = tuple(rng.randint(0, 1) for _ in range(m))
        # Ensure we stay well within quick BF (<= 11 total indep entries)
        tot_indep = sum(1 for net in nets for sp in net.issues if len(sp.parents) == 0)
        if tot_indep > 11:
            # Force a few voters to have dependencies
            nets = [random_cpnet(rng, m, max_indeg=2) for _ in range(n)]
            tot_indep = sum(1 for net in nets for sp in net.issues if len(sp.parents) == 0)
            while tot_indep > 11:
                i = rng.randrange(n)
                j = rng.randrange(1, m)
                if len(nets[i].issues[j].parents) == 0:
                    pa = (rng.randrange(j),)
                    new_iss = list(nets[i].issues)
                    new_iss[j] = IssueSpec(pa, (rng.randint(0, 1), rng.randint(0, 1)))
                    nets[i] = CPNet(m, tuple(new_iss))
                    tot_indep -= 1
            pis = [random_compatible_pi(rng, net) for net in nets]
        for wmode in ("co", "unique"):
            opt_p, fl_p = thm3_positive_greedy(nets, pis, q, p, wmode)
            bf_p = thm3_bruteforce_iv(nets, pis, q, p, wmode, False)
            assert opt_p == bf_p, f"Trial {trial} pos {wmode}: alg={opt_p} bf={bf_p}"
            if opt_p is not None:
                assert fl_p is not None
                assert verify_bribery_solution(nets, pis, q, p, "IV", False, 2, wmode, fl_p) == opt_p

            opt_n1, fl_n1 = thm3_negative_mcf(nets, pis, q, p, wmode, "proof_bypass_st")
            opt_n2, _ = thm3_negative_mcf(nets, pis, q, p, wmode, "voter_to_t")
            bf_n = thm3_bruteforce_iv(nets, pis, q, p, wmode, True)
            assert opt_n1 == bf_n and opt_n2 == bf_n, f"Trial {trial} neg {wmode}: a1={opt_n1} a2={opt_n2} bf={bf_n}"
            if opt_n1 is not None:
                assert fl_n1 is not None
                assert verify_bribery_solution(nets, pis, q, p, "IV", True, 2, wmode, fl_n1) == opt_n1
            bf_thm3 += 2
    print(f"      PASS: {bf_thm3} exact BF comparisons with 0 mismatches.")

    print("[4/5] Testing Theorem 3 on larger instances (n=10, m=8, huge Q, distinct pi_i) with residual-graph certificate...")
    large_checks = 0
    for trial in range(15):
        n = rng.randint(6, 10)
        m = rng.randint(5, 8)
        nets = [random_cpnet(rng, m, max_indeg=2) for _ in range(n)]
        pis = [random_compatible_pi(rng, net) for net in nets]
        q = [rng.choice([0, 1, 2, 10**6 + 3, 10**9 + 7]) for _ in range(n)]
        p = tuple(rng.randint(0, 1) for _ in range(m))
        for wmode in ("co", "unique"):
            opt_p, fl_p = thm3_positive_greedy(nets, pis, q, p, wmode)
            if opt_p is not None:
                assert fl_p is not None
                assert verify_bribery_solution(nets, pis, q, p, "IV", False, 2, wmode, fl_p) == opt_p
            opt_n1, fl_n1 = thm3_negative_mcf(nets, pis, q, p, wmode, "proof_bypass_st")
            opt_n2, _ = thm3_negative_mcf(nets, pis, q, p, wmode, "voter_to_t")
            assert opt_n1 == opt_n2
            if opt_n1 is not None:
                assert fl_n1 is not None
                assert verify_bribery_solution(nets, pis, q, p, "IV", True, 2, wmode, fl_n1) == opt_n1
                assert opt_p is not None and opt_n1 >= opt_p
            large_checks += 1
    print(f"      PASS: {large_checks} large-instance checks (dual optimality + witness verified).")

    print("[5/5] Testing Remark (PROOF.md L181) additive per-issue variant vs literal BF...")
    rem_checks = 0
    for trial in range(40):
        n = rng.randint(1, 3)
        m = rng.randint(2, 3)
        nets = [random_cpnet(rng, m, max_indeg=1) for _ in range(n)]
        pis = [random_compatible_pi(rng, net) for net in nets]
        q = [rng.choice([0, 1, 3, 5]) for _ in range(n)]
        p = tuple(rng.randint(0, 1) for _ in range(m))
        for action in ("IV", "DV", "IV+DV"):
            tot_entries = sum(len(allowed_entries(net, action)) for net in nets)
            if tot_entries > 10:
                continue
            for wmode in ("co", "unique"):
                for neg in (False, True):
                    alg = remark_additive_solve(nets, pis, q, p, action, wmode, neg)
                    bf = remark_additive_bruteforce(nets, pis, q, p, action, wmode, neg)
                    assert alg == bf, f"Remark trial {trial} {action} {wmode} neg={neg}: alg={alg} bf={bf}"
                    rem_checks += 1
    print(f"      PASS: {rem_checks} additive per-issue variant BF comparisons.")
    print("PASS")


if __name__ == "__main__":
    run_all()
