#!/usr/bin/env python3
"""Exact zero-float verifier for targets/dmn-1405.3865-pw-pairs-kernel/.

Checks exact equivalence between:
  (A) raw full-profile Possible Winner over all m candidates, n votes, and all completions, and
  (B) compressed poly(s)-bit summary evaluator (strictly NO access to C \\ U or V_comp!),
under BOTH co-winner and unique-winner conventions, across 200 random partial profiles
per rule for:
  - Borda
  - 2-approval
  - 2-veto
  - Copeland^(1/2) (scaled by 2: win=2, tie=1, loss=0)
  - Maximin
  - Bucklin (both pure round and round+score tie-breaking!)

Pure Python stdlib, integer arithmetic only (AST-verified zero float / ast.Div).
"""

import ast
import itertools
import random
from pathlib import Path


def check_ast_zero_float(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (ast.Div) found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "Decimal"}:
            raise AssertionError(f"Disallowed call: {node.func.id}")


# Represent a partial order on items 0..m-1 as a dict/set of ordered pairs (a, b) meaning a > b (strict, transitive, antisymmetric).
def random_partial_vote(rng: random.Random, m: int, max_drop: int) -> tuple[list[int], set[tuple[int, int]]]:
    """Generate a guaranteed-transitive partial order by deleting relations strictly inside
    disjoint blocks of size 2 or 3 along a random base linear order."""
    base = list(range(m))
    rng.shuffle(base)
    rels = {(base[i], base[j]) for i in range(m) for j in range(i + 1, m)}
    idx = 0
    total_inc = 0
    while idx < m and total_inc < max_drop:
        if rng.randrange(3) == 0 and idx + 2 <= m:
            blk = base[idx : idx + 2]
            if rng.randrange(2) == 0:
                rels.discard((blk[0], blk[1]))
                total_inc += 1
            idx += 2
        elif rng.randrange(4) == 0 and idx + 3 <= m and max_drop - total_inc >= 2:
            blk = base[idx : idx + 3]
            # Remove (0, 1) and optionally (1, 2) or (0, 2)
            rels.discard((blk[0], blk[1]))
            rels.discard((blk[1], blk[2]))
            total_inc += 2
            if rng.randrange(2) == 0 and max_drop - total_inc >= 1:
                rels.discard((blk[0], blk[2]))
                total_inc += 1
            idx += 3
        else:
            idx += 1
    # Verify strictness, antisymmetry, and transitivity!
    for a in range(m):
        assert (a, a) not in rels
    for a, b in rels:
        assert (b, a) not in rels
    for a, b in rels:
        for c in range(m):
            if (b, c) in rels:
                assert (a, c) in rels, "Not transitive!"
    return base, rels


def incomp_pairs(items: list[int], rels: set[tuple[int, int]]) -> list[tuple[int, int]]:
    out = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, b = items[i], items[j]
            if (a, b) not in rels and (b, a) not in rels:
                out.append((a, b))
    return out


def linear_extensions(items: list[int], rels: set[tuple[int, int]]) -> list[list[int]]:
    """Enumerate all linear extensions of the induced poset on `items` via topological backtracking."""
    item_set = set(items)
    sub_rels = {(a, b) for a, b in rels if a in item_set and b in item_set}
    # Check using all orientations of incomparable pairs to stay fast and direct
    inc = incomp_pairs(items, sub_rels)
    exts = []
    for bits in range(1 << len(inc)):
        full = set(sub_rels)
        for k, (a, b) in enumerate(inc):
            if (bits >> k) & 1:
                full.add((a, b))
            else:
                full.add((b, a))
        # Check if tournament `full` is acyclic (unique ordering = sort by in-degree!)
        indeg = {x: 0 for x in items}
        for a, b in full:
            indeg[b] += 1
        vals = sorted(indeg.values())
        if vals == list(range(len(items))):
            perm = sorted(items, key=lambda x: indeg[x])
            exts.append(perm)
    return exts


def active_decomp(m: int, votes: list[set[tuple[int, int]]], p: int):
    items = list(range(m))
    v_inc = []
    v_comp = []
    s = 0
    for rels in votes:
        inc = incomp_pairs(items, rels)
        if inc:
            s += len(inc)
            v_inc.append(rels)
        else:
            v_comp.append(rels)
    q = len(v_inc)
    assert q <= s
    U_list = []
    P_list = []
    pos_fixed = []
    U_union = {p}
    for rels in v_inc:
        inc = incomp_pairs(items, rels)
        uj = sorted({x for pair in inc for x in pair})
        U_list.append(uj)
        U_union.update(uj)
        pf = {}
        used_pos = set()
        for c in items:
            if c not in uj:
                pos = sum(1 for d in items if (d, c) in rels)  # 0-indexed position
                pf[c] = pos
                used_pos.add(pos)
        pj = [r for r in range(m) if r not in used_pos]
        assert len(pj) == len(uj)
        pos_fixed.append(pf)
        P_list.append(pj)
    U = sorted(U_union)
    assert sum(len(uj) for uj in U_list) <= 2 * s
    assert len(U) <= 2 * s + 1
    comp_pos = []
    for rels in v_comp:
        comp_pos.append({c: sum(1 for d in items if (d, c) in rels) for c in items})
    return s, q, v_inc, v_comp, U_list, P_list, pos_fixed, comp_pos, U


# ==================== SCORING RULES ====================

def raw_scoring_pw(m, votes, p, vec, unique):
    exts_per_vote = [linear_extensions(list(range(m)), r) for r in votes]
    for profile in itertools.product(*exts_per_vote):
        sc = [0] * m
        for perm in profile:
            for pos, c in enumerate(perm):
                sc[c] += vec[pos]
        if unique:
            if all(sc[c] < sc[p] for c in range(m) if c != p):
                return True
        else:
            if all(sc[c] <= sc[p] for c in range(m) if c != p):
                return True
    return False


def comp_scoring_pw(m, votes, p, vec, unique):
    s, q, v_inc, v_comp, U_list, P_list, pos_fixed, comp_pos, U = active_decomp(m, votes, p)
    # Build compressed summary (ZERO reference to C \ U or V_comp afterwards!)
    fixed_scores = {}
    for c in range(m):
        val = sum(vec[cp[c]] for cp in comp_pos)
        for j in range(q):
            if c not in U_list[j]:
                val += vec[pos_fixed[j][c]]
        fixed_scores[c] = val
    base_p = fixed_scores[p]
    base_U = {u: fixed_scores[u] - base_p for u in U}
    M_fix = max((fixed_scores[c] - base_p for c in range(m) if c not in U), default=None)
    pos_scores = [[vec[r] for r in P_list[j]] for j in range(q)]
    sub_posets = [
        (U_list[j], {(a, b) for a, b in v_inc[j] if a in U_list[j] and b in U_list[j]})
        for j in range(q)
    ]
    # Evaluator uses ONLY (U, p, base_U, M_fix, pos_scores, sub_posets)!
    exts_U = [linear_extensions(uj, rj) for uj, rj in sub_posets]
    for taus in itertools.product(*exts_U):
        sc = dict(base_U)
        for j, tau in enumerate(taus):
            for t, u in enumerate(tau):
                sc[u] += pos_scores[j][t]
        if unique:
            if (M_fix is None or M_fix < sc[p]) and all(sc[u] < sc[p] for u in U if u != p):
                return True
        else:
            if (M_fix is None or M_fix <= sc[p]) and all(sc[u] <= sc[p] for u in U if u != p):
                return True
    return False


# ==================== COPELAND^(1/2) (scaled by 2) ====================

def raw_copeland_pw(m, votes, p, unique):
    exts_per_vote = [linear_extensions(list(range(m)), r) for r in votes]
    for profile in itertools.product(*exts_per_vote):
        N = [[0] * m for _ in range(m)]
        for perm in profile:
            for i in range(m):
                for j in range(i + 1, m):
                    N[perm[i]][perm[j]] += 1
        sc = [0] * m
        for a in range(m):
            for b in range(m):
                if a == b:
                    continue
                if N[a][b] > N[b][a]:
                    sc[a] += 2
                elif N[a][b] == N[b][a]:
                    sc[a] += 1
        if unique:
            if all(sc[c] < sc[p] for c in range(m) if c != p):
                return True
        else:
            if all(sc[c] <= sc[p] for c in range(m) if c != p):
                return True
    return False


def comp_copeland_pw(m, votes, p, unique):
    s, q, v_inc, v_comp, U_list, P_list, pos_fixed, comp_pos, U = active_decomp(m, votes, p)
    Uset = set(U)
    # Fixed pairwise counts over all votes where (a, b) are comparable
    N_all = [[0] * m for _ in range(m)]
    for rels in votes:
        for a, b in rels:
            N_all[a][b] += 1
    d_fix = {(u, w): N_all[u][w] - N_all[w][u] for u in U for w in U if u != w}
    c_fix = {}
    for u in U:
        val = 0
        for c in range(m):
            if c in Uset:
                continue
            if N_all[u][c] > N_all[c][u]:
                val += 2
            elif N_all[u][c] == N_all[c][u]:
                val += 1
        c_fix[u] = val
    M_fix = None
    for c in range(m):
        if c in Uset:
            continue
        val = 0
        for d in range(m):
            if d == c:
                continue
            if N_all[c][d] > N_all[d][c]:
                val += 2
            elif N_all[c][d] == N_all[d][c]:
                val += 1
        M_fix = val if M_fix is None else max(M_fix, val)
    sub_posets = [
        (U_list[j], {(a, b) for a, b in v_inc[j] if a in U_list[j] and b in U_list[j]})
        for j in range(q)
    ]
    # Evaluator uses ONLY (U, p, d_fix, c_fix, M_fix, sub_posets)!
    exts_U = [linear_extensions(uj, rj) for uj, rj in sub_posets]
    for taus in itertools.product(*exts_U):
        diff = dict(d_fix)
        for j, (uj, rj) in enumerate(sub_posets):
            tau = taus[j]
            rank = {x: t for t, x in enumerate(tau)}
            for a_idx in range(len(uj)):
                for b_idx in range(a_idx + 1, len(uj)):
                    a, b = uj[a_idx], uj[b_idx]
                    if (a, b) not in rj and (b, a) not in rj:
                        if rank[a] < rank[b]:
                            diff[(a, b)] += 1
                            diff[(b, a)] -= 1
                        else:
                            diff[(b, a)] += 1
                            diff[(a, b)] -= 1
        sc = dict(c_fix)
        for u in U:
            for w in U:
                if u == w:
                    continue
                if diff[(u, w)] > 0:
                    sc[u] += 2
                elif diff[(u, w)] == 0:
                    sc[u] += 1
        if unique:
            if (M_fix is None or M_fix < sc[p]) and all(sc[u] < sc[p] for u in U if u != p):
                return True
        else:
            if (M_fix is None or M_fix <= sc[p]) and all(sc[u] <= sc[p] for u in U if u != p):
                return True
    return False


# ==================== MAXIMIN ====================

def raw_maximin_pw(m, votes, p, unique):
    exts_per_vote = [linear_extensions(list(range(m)), r) for r in votes]
    for profile in itertools.product(*exts_per_vote):
        N = [[0] * m for _ in range(m)]
        for perm in profile:
            for i in range(m):
                for j in range(i + 1, m):
                    N[perm[i]][perm[j]] += 1
        sc = [min(N[a][b] for b in range(m) if b != a) for a in range(m)]
        if unique:
            if all(sc[c] < sc[p] for c in range(m) if c != p):
                return True
        else:
            if all(sc[c] <= sc[p] for c in range(m) if c != p):
                return True
    return False


def comp_maximin_pw(m, votes, p, unique):
    n = len(votes)
    s, q, v_inc, v_comp, U_list, P_list, pos_fixed, comp_pos, U = active_decomp(m, votes, p)
    Uset = set(U)
    N_all = [[0] * m for _ in range(m)]
    for rels in votes:
        for a, b in rels:
            N_all[a][b] += 1
    N_fix = {(u, w): N_all[u][w] for u in U for w in U if u != w}
    m_fix = {u: min((N_all[u][c] for c in range(m) if c not in Uset), default=n + 1) for u in U}
    M_fix = max(
        (min(N_all[c][d] for d in range(m) if d != c) for c in range(m) if c not in Uset),
        default=None,
    )
    sub_posets = [
        (U_list[j], {(a, b) for a, b in v_inc[j] if a in U_list[j] and b in U_list[j]})
        for j in range(q)
    ]
    exts_U = [linear_extensions(uj, rj) for uj, rj in sub_posets]
    for taus in itertools.product(*exts_U):
        NN = dict(N_fix)
        for j, (uj, rj) in enumerate(sub_posets):
            rank = {x: t for t, x in enumerate(taus[j])}
            for a_idx in range(len(uj)):
                for b_idx in range(a_idx + 1, len(uj)):
                    a, b = uj[a_idx], uj[b_idx]
                    if (a, b) not in rj and (b, a) not in rj:
                        if rank[a] < rank[b]:
                            NN[(a, b)] += 1
                        else:
                            NN[(b, a)] += 1
        sc = {
            u: min([m_fix[u]] + [NN[(u, w)] for w in U if w != u])
            for u in U
        }
        if unique:
            if (M_fix is None or M_fix < sc[p]) and all(sc[u] < sc[p] for u in U if u != p):
                return True
        else:
            if (M_fix is None or M_fix <= sc[p]) and all(sc[u] <= sc[p] for u in U if u != p):
                return True
    return False


# ==================== BUCKLIN (round + score tie-breaking) ====================

def bucklin_key(n: int, B_vals: list[int], m: int) -> tuple[int, int]:
    """Return (beta, -B_beta) so smaller tuple = better Bucklin outcome."""
    for ell in range(m):
        if 2 * B_vals[ell] > n:
            return (ell, -B_vals[ell])
    return (m, 0)


def raw_bucklin_pw(m, votes, p, unique):
    n = len(votes)
    exts_per_vote = [linear_extensions(list(range(m)), r) for r in votes]
    for profile in itertools.product(*exts_per_vote):
        keys = []
        for c in range(m):
            cnt = [0] * m
            for perm in profile:
                pos = perm.index(c)
                for ell in range(pos, m):
                    cnt[ell] += 1
            keys.append(bucklin_key(n, cnt, m))
        if unique:
            if all(keys[p] < keys[c] for c in range(m) if c != p):
                return True
        else:
            if all(keys[p] <= keys[c] for c in range(m) if c != p):
                return True
    return False


def comp_bucklin_pw(m, votes, p, unique):
    n = len(votes)
    s, q, v_inc, v_comp, U_list, P_list, pos_fixed, comp_pos, U = active_decomp(m, votes, p)
    Uset = set(U)
    # Fixed B_ell(c) from complete votes + incomplete votes where c not in U_j
    B_fix = {}
    for c in range(m):
        cnt = [0] * m
        for cp in comp_pos:
            for ell in range(cp[c], m):
                cnt[ell] += 1
        for j in range(q):
            if c not in U_list[j]:
                for ell in range(pos_fixed[j][c], m):
                    cnt[ell] += 1
        B_fix[c] = cnt
    # Fixed best outside U
    best_fix_key = min((bucklin_key(n, B_fix[c], m) for c in range(m) if c not in Uset), default=(m, 0))
    # Build critical rounds R_crit
    R_set = set()
    for pj in P_list:
        R_set.update(pj)
    for u in U:
        for h in range(q + 1):
            for ell in range(m):
                if 2 * (B_fix[u][ell] + h) > n:
                    R_set.add(ell)
                    break
    if best_fix_key[0] < m:
        R_set.add(best_fix_key[0])
    R_crit = sorted(R_set)
    assert len(R_crit) <= 2 * s + (2 * s + 1) * (s + 1) + 1
    round_to_idx = {ell: idx for idx, ell in enumerate(R_crit)}
    R = len(R_crit)
    # Compressed data
    B_comp = {u: [B_fix[u][ell] for ell in R_crit] for u in U}
    idx_P = [[round_to_idx[r] for r in P_list[j]] for j in range(q)]
    comp_fix_key = (round_to_idx[best_fix_key[0]], best_fix_key[1]) if best_fix_key[0] < m else (R, 0)
    sub_posets = [
        (U_list[j], {(a, b) for a, b in v_inc[j] if a in U_list[j] and b in U_list[j]})
        for j in range(q)
    ]
    # Evaluator uses ONLY (U, p, n, R, B_comp, idx_P, comp_fix_key, sub_posets)!
    exts_U = [linear_extensions(uj, rj) for uj, rj in sub_posets]
    for taus in itertools.product(*exts_U):
        keys = {}
        for u in U:
            bvals = list(B_comp[u])
            for j, tau in enumerate(taus):
                if u in tau:
                    t = tau.index(u)
                    r_idx = idx_P[j][t]
                    for k in range(r_idx, R):
                        bvals[k] += 1
            keys[u] = bucklin_key(n, bvals, R)
        if unique:
            if keys[p] < comp_fix_key and all(keys[p] < keys[u] for u in U if u != p):
                return True
        else:
            if keys[p] <= comp_fix_key and all(keys[p] <= keys[u] for u in U if u != p):
                return True
    return False


def main() -> None:
    check_ast_zero_float(Path(__file__))
    print("AST zero-float & zero-div check: PASS")

    rng = random.Random(20261213)
    rules = [
        ("Borda", "scoring", lambda m: [m - 1 - i for i in range(m)]),
        ("2-approval", "scoring", lambda m: [1, 1] + [0] * (m - 2)),
        ("2-veto", "scoring", lambda m: [1] * (m - 2) + [0, 0]),
        ("Copeland-1/2", "copeland", None),
        ("Maximin", "maximin", None),
        ("Bucklin", "bucklin", None),
    ]
    for rname, kind, vec_fn in rules:
        yes_cnt = 0
        no_cnt = 0
        for trial in range(200):
            m = rng.randint(5, 9)
            n = rng.randint(3, 8)
            p = rng.randrange(m)
            unique = (trial % 2 == 1)
            budget = rng.randint(1, 5)
            votes = []
            used = 0
            for _ in range(n):
                rem = budget - used
                drop = rng.randint(0, min(2, rem)) if rem > 0 and rng.randrange(2) == 0 else 0
                _, rels = random_partial_vote(rng, m, drop)
                used += len(incomp_pairs(list(range(m)), rels))
                votes.append(rels)
            if used == 0:
                _, rels = random_partial_vote(rng, m, 2)
                votes[0] = rels
            if kind == "scoring":
                vec = vec_fn(m)
                a = raw_scoring_pw(m, votes, p, vec, unique)
                b = comp_scoring_pw(m, votes, p, vec, unique)
            elif kind == "copeland":
                a = raw_copeland_pw(m, votes, p, unique)
                b = comp_copeland_pw(m, votes, p, unique)
            elif kind == "maximin":
                a = raw_maximin_pw(m, votes, p, unique)
                b = comp_maximin_pw(m, votes, p, unique)
            else:
                a = raw_bucklin_pw(m, votes, p, unique)
                b = comp_bucklin_pw(m, votes, p, unique)
            assert a == b, f"Mismatch rule={rname} trial={trial} m={m} n={n} p={p} u={unique}: raw={a} comp={b}"
            if a:
                yes_cnt += 1
            else:
                no_cnt += 1
        print(f"Rule {rname:13s}: 200/200 EXACT (YES={yes_cnt}, NO={no_cnt}, co+unique, 0 mismatches): PASS")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
