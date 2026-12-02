"""Exact verification suite for Sloan-Szorenyi-Turan (ECCC TR05-023 Sec. 7)."""

import ast
import inspect


def vmin_num(r):
    """Return exact integer 2**(r-1) * V_min(r)."""
    if r == 1:
        return 1
    if r % 2 == 0:
        t = r // 2
        return (2 * t - 1) * (1 << (t - 1)) + 1
    t = (r - 1) // 2
    return 3 * t * (1 << (t - 1)) + 1


def construct_star_tournament_partition(r):
    """Build explicit almost-regular star-tournament (r-1)-biclique partition of K_r."""
    if r == 1:
        return []
    n = r - 1
    u_star = n
    adj_out = [set() for _ in range(n)]
    if r % 2 == 0:
        t = n // 2
        for i in range(n):
            for s in range(1, t + 1):
                adj_out[i].add((i + s) % n)
    else:
        t = n // 2
        for i in range(n):
            for s in range(1, t):
                adj_out[i].add((i + s) % n)
        for i in range(t):
            adj_out[i].add(i + t)
    parts = []
    for v in range(n):
        parts.append((frozenset([v]), frozenset(adj_out[v] | {u_star})))
    return parts


def verify_partition_and_volume(r, parts):
    """Check parts is a valid (r-1)-biclique partition of K_r and return 2**(r-1)*vol."""
    assert len(parts) == r - 1
    seen_edges = set()
    degs = [0] * r
    for A, B in parts:
        assert len(A) >= 1 and len(B) >= 1
        assert A.isdisjoint(B)
        for u in A:
            assert 0 <= u < r
            degs[u] += 1
        for v in B:
            assert 0 <= v < r
            degs[v] += 1
        for u in A:
            for v in B:
                e = (u, v) if u < v else (v, u)
                assert e not in seen_edges
                seen_edges.add(e)
    assert len(seen_edges) == r * (r - 1) // 2
    scaled_vol = 0
    for d in degs:
        scaled_vol += 1 << (r - 1 - d)
    return scaled_vol, degs


def suite0_ast_purity():
    src = inspect.getsource(inspect.getmodule(suite0_ast_purity))
    tree = ast.parse(src)
    floats = []
    divs = []
    float_calls = []
    rands = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    rands.append(node.lineno)
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            rands.append(node.lineno)
    assert not floats and not divs and not float_calls and not rands, (
        floats, divs, float_calls, rands
    )
    print("Suite 0 PASS: verify.py AST purity clean (0 floats, 0 '/', 0 float(), 0 random).")


def is_almost_regular_star_tournament(r, chosen):
    """Check whether (r-1)-biclique partition chosen matches star-tournament characterization."""
    # Every biclique must be a star
    for A, B in chosen:
        if len(A) > 1 and len(B) > 1:
            return False
    # At r >= 4, min(|A|,|B|)==1 and max(|A|,|B|)>=2 for all, or assign K_{1,1} centers at r=3
    centers = []
    for A, B in chosen:
        if len(A) == 1 and len(B) > 1:
            centers.append(next(iter(A)))
        elif len(B) == 1 and len(A) > 1:
            centers.append(next(iter(B)))
        else:
            centers.append(None)
    # Try resolving any K_{1,1} centers (only relevant at r=3)
    none_idxs = [i for i, c in enumerate(centers) if c is None]
    if len(none_idxs) == 0:
        if len(set(centers)) != r - 1:
            return False
        u_star = (set(range(r)) - set(centers)).pop()
        for (A, B), c in zip(chosen, centers):
            leaves = B if A == frozenset([c]) else A
            if u_star not in leaves:
                return False
        return True
    # For small r (r=3), check if some orientation of K_{1,1} centers yields unique u_star
    # Backtrack over none_idxs
    def bt(pos, cur_c):
        if pos == len(none_idxs):
            if len(set(cur_c)) != r - 1:
                return False
            u_star = (set(range(r)) - set(cur_c)).pop()
            for (A, B), c in zip(chosen, cur_c):
                leaves = B if A == frozenset([c]) else A
                if u_star not in leaves:
                    return False
            return True
        idx = none_idxs[pos]
        A, B = chosen[idx]
        for cand in (next(iter(A)), next(iter(B))):
            cur_c[idx] = cand
            if bt(pos + 1, cur_c):
                return True
        cur_c[idx] = None
        return False

    return bt(0, list(centers))


def suite1_exhaustive_small_r():
    # Exact exhaustive search over ALL (r-1)-biclique partitions for r = 3, 4, 5, 6
    for r in (3, 4, 5, 6):
        edges = [(i, j) for i in range(r) for j in range(i + 1, r)]
        eidx = {e: k for k, e in enumerate(edges)}
        full = (1 << len(edges)) - 1
        by_low = [[] for _ in range(len(edges))]
        for mA in range(1, 1 << r):
            A = frozenset(i for i in range(r) if (mA >> i) & 1)
            a0 = min(A)
            for mB in range(1, 1 << r):
                if mA & mB:
                    continue
                B = frozenset(i for i in range(r) if (mB >> i) & 1)
                if a0 > min(B):
                    continue
                em = 0
                for u in A:
                    for v in B:
                        e = (u, v) if u < v else (v, u)
                        em |= 1 << eidx[e]
                lsb = (em & -em).bit_length() - 1
                by_low[lsb].append((mA | mB, em, A, B))

        target = vmin_num(r)
        best_vol = 1 << (2 * r)
        minimizers = []
        chosen = []

        def dfs(rem, k_left, cur_inc):
            nonlocal best_vol, minimizers
            if k_left == 0:
                if rem == 0:
                    degs = [sum((vm >> v) & 1 for vm, _, _, _ in chosen) for v in range(r)]
                    sv = sum(1 << (r - 1 - d) for d in degs)
                    if sv < best_vol:
                        best_vol = sv
                        minimizers = [[(A, B) for _, _, A, B in chosen]]
                    elif sv == best_vol:
                        minimizers.append([(A, B) for _, _, A, B in chosen])
                return
            rem_e = rem.bit_count()
            if rem_e < k_left:
                return
            # Fast integer lower bound using sum d <= cur_inc + rem_e + k_left
            max_inc = cur_inc + rem_e + k_left
            q = max_inc // r
            rem_d = max_inc % r
            if q <= r - 1:
                lb = (r - rem_d) * (1 << (r - 1 - q)) + (
                    rem_d * (1 << (r - 2 - q)) if q + 1 <= r - 1 else 0
                )
                if lb > target:
                    return
            lsb = (rem & -rem).bit_length() - 1
            for vm, em, A, B in by_low[lsb]:
                if (em & rem) == em:
                    chosen.append((vm, em, A, B))
                    dfs(rem ^ em, k_left - 1, cur_inc + vm.bit_count())
                    chosen.pop()

        dfs(full, r - 1, 0)
        assert best_vol == target, (r, best_vol, target)
        assert len(minimizers) >= 1
        for part in minimizers:
            assert is_almost_regular_star_tournament(r, part), (r, part)
    print("Suite 1 PASS: Exhaustive exact search for K_3..K_6 matches V_min(r) and characterization (100% of minimizers).")


def suite2_constructive_tightness():
    for r in range(1, 51):
        parts = construct_star_tournament_partition(r)
        sv, degs = verify_partition_and_volume(r, parts)
        assert sv == vmin_num(r), (r, sv, vmin_num(r))
        if r >= 2:
            assert degs.count(r - 1) >= 1
            if r % 2 == 0:
                assert degs.count(r // 2) >= r - 1
            else:
                t = (r - 1) // 2
                assert sorted(degs) == [t] * t + [t + 1] * t + [2 * t]
    print("Suite 2 PASS: Constructive almost-regular star-tournament partitions verified for r=1..50.")


def suite3_lemma2_and_algebraic_bounds():
    # Lemma 2 integer check: for s = d - q in [-60..60]:
    # 2^{-d} >= 2^{-q}(1 - s/2) <=> 2^{q-d+1} >= 2 - s (if s <= 0: 2^{1+|s|} >= 2 + |s|)
    for s in range(-60, 61):
        if s <= 0:
            n = -s
            assert (1 << (n + 1)) >= 2 + n
        elif s == 1:
            assert 1 == 2 - s
        else:
            assert 0 >= 2 - s

    # Case 4a (m = r - 1, k = 0) & Case 4b (1 <= m <= r - 2) for all r in [4..200]:
    for r in range(4, 201):
        target = vmin_num(r)
        # Case 4a: sum d_v <= r*(r-1)//2
        sum_all = r * (r - 1) // 2
        if r % 2 == 0:
            t = r // 2
            q = t - 1
            # 2^(r-1) * LB = 2^(r-1-q-1) * (r*(2+q) - sum_all)
            lb4a = (1 << (r - 2 - q)) * (r * (2 + q) - sum_all)
            assert lb4a == 3 * t * (1 << (t - 1))
        else:
            t = (r - 1) // 2
            q = t
            lb4a = (1 << (r - 2 - q)) * (r * (2 + q) - sum_all)
            assert lb4a == (2 * t + 1) * (1 << t)
        assert lb4a > target

        # Case 4b: 1 <= m <= r - 2
        for m in range(1, r - 1):
            k = r - 1 - m
            if r % 2 == 0:
                t = r // 2
                q = t - 1
            else:
                t = (r - 1) // 2
                q = t - 1 if m == 2 * t - 1 else t
            # Exact scaled 2-chord bound with m0+DA cancelled cleanly:
            # 2^q * LB = k*(1 + q/2) - k*(k+1)/4 + (m+1)*(1 + (q+1)/2)/2 - ((m+1)*(m+2) - 2 + 2*k*(m+1))/8
            # Multiply by 2^(r - 1 - q) and subtract 3rd power factor /8:
            # Note r - 1 - q >= 1, and wait: for 2^(r-1) * LB we compute num8 = 8 * 2^q * LB:
            num8 = (
                4 * k * (2 + q)
                - 2 * k * (k + 1)
                + 2 * (m + 1) * (3 + q)
                - ((m + 1) * (m + 2) - 2 + 2 * k * (m + 1))
            )
            # Check exact polynomial identity matches PROOF.md:
            assert num8 == -m * m - 2 * m * q + 2 * m * r - 3 * m + 4 * q * r - 2 * q - 2 * r * r + 8 * r
            # Multiply by 2^(r - 1 - q) to compare with 8 * target:
            scaled_lb8 = num8 * (1 << (r - 1 - q))
            assert scaled_lb8 > 8 * target, (r, m, q, scaled_lb8, 8 * target)
            if r % 2 == 0:
                assert num8 == (m - 1) * (2 * t - 2 - m) + 8 * t
            elif m == 2 * t - 1:
                assert num8 == 2 * (3 * t + 1)
            else:
                assert num8 == (m - 1) * (2 * t - 2 - m) + 12 * t + 4
    print("Suite 3 PASS: Lemma 2 and all algebraic Case 4a/4b inequalities verified exactly for r=4..200.")


if __name__ == "__main__":
    suite0_ast_purity()
    suite1_exhaustive_small_r()
    suite2_constructive_tightness()
    suite3_lemma2_and_algebraic_bounds()
    print("ALL VERIFICATION SUITES PASS")
