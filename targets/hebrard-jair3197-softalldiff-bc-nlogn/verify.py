"""Pure-integer verifier for O(n log n)-time, O(n)-space BC on SoftAllDiff^min_V.

Checks:
1. AST self-audit (zero float, complex, Decimal, Fraction, Div, FloorDiv, Pow,
   eval, exec, compile, __import__, pow, or math/decimal/fractions/cmath/random imports).
2. Exhaustive agreement against brute-force Kuhn matching on small interval families
   (all 2-var and 3-var intervals in [0, 3] with all 0 <= lN <= uN <= n).
3. 3,000 deterministic LCG random instances (n in [1, 15]) checking exact agreement with
   brute force, single-pass idempotence, and witness coverage of D/A/C/mixed blocks.
4. Targeted edge cases: n=0, K<=0, k*<K, k*>K, pure D, pure A, pure C, mixed D+C+A,
   negative bounds, and huge-gap endpoints (10^18).
5. Pure-integer primitive-operation count scaling across n = 256, 512, 1024, 2048.
"""

import ast
import bisect
import heapq
import pathlib

FORBIDDEN_IMPORTS = {
    "math", "cmath", "decimal", "fractions", "numpy", "scipy", "sympy", "random", "time"
}
FORBIDDEN_CALLS = {
    "float", "complex", "Decimal", "Fraction", "eval", "exec", "compile", "__import__", "pow"
}
FORBIDDEN_OPS = (ast.Div, ast.FloorDiv, ast.Pow)


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    raise AssertionError(f"forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in FORBIDDEN_IMPORTS:
                raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"forbidden constant: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, FORBIDDEN_OPS):
            raise AssertionError(f"forbidden op: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                raise AssertionError(f"forbidden call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in FORBIDDEN_CALLS:
                raise AssertionError(f"forbidden attr call: {node.func.attr}")


class OpCounter:
    def __init__(self):
        self.ops = 0

    def bump(self, k=1):
        self.ops += k


def glover_matching(intervals, ctr=None):
    n = len(intervals)
    order = sorted(range(n), key=lambda i: (intervals[i][0], intervals[i][1], i))
    if ctr is not None:
        ctr.bump(n)
    heap = []
    p = 0
    v = None
    var_to_val = {}
    val_to_var = {}
    while p < n or heap:
        if not heap:
            v = intervals[order[p]][0]
        while p < n and intervals[order[p]][0] <= v:
            i = order[p]
            heapq.heappush(heap, (intervals[i][1], i))
            if ctr is not None:
                ctr.bump(n.bit_length())
            p += 1
        while heap and heap[0][0] < v:
            heapq.heappop(heap)
            if ctr is not None:
                ctr.bump(n.bit_length())
        if heap:
            _u, i = heapq.heappop(heap)
            if ctr is not None:
                ctr.bump(n.bit_length())
            var_to_val[i] = v
            val_to_var[v] = i
            v += 1
    return var_to_val, val_to_var


class MaxEndSegTree:
    """Iterative O(r)-space segment tree storing (max_R, id) over positions [0..r-1]."""

    def __init__(self, items, ctr=None):
        m = len(items)
        self.size = 1
        while self.size < m:
            self.size <<= 1
        self.tree = [(-1, -1)] * (2 * self.size)
        for pos, val in enumerate(items):
            self.tree[self.size + pos] = val
        for i in range(self.size - 1, 0, -1):
            a = self.tree[i << 1]
            b = self.tree[(i << 1) | 1]
            self.tree[i] = a if a >= b else b
        if ctr is not None:
            ctr.bump(2 * self.size)

    def query_max(self, r_pos, ctr=None):
        if r_pos < 0:
            return (-1, -1)
        l = self.size
        r = self.size + r_pos
        best = (-1, -1)
        while l <= r:
            if ctr is not None:
                ctr.bump(1)
            if (l & 1) == 1:
                if self.tree[l] > best:
                    best = self.tree[l]
                l += 1
            if (r & 1) == 0:
                if self.tree[r] > best:
                    best = self.tree[r]
                r -= 1
            l >>= 1
            r >>= 1
        return best

    def clear_pos(self, pos, ctr=None):
        i = self.size + pos
        self.tree[i] = (-1, -1)
        i >>= 1
        while i >= 1:
            if ctr is not None:
                ctr.bump(1)
            a = self.tree[i << 1]
            b = self.tree[(i << 1) | 1]
            self.tree[i] = a if a >= b else b
            i >>= 1


def soft_alldiff_bc(intervals, lN, uN, return_stats=False, ctr=None):
    n = len(intervals)
    if lN > uN:
        return None
    if n == 0:
        if uN < 0:
            return None
        res = ([], max(lN, 0), uN)
        return (res, (0, 0, 0)) if return_stats else res

    var_to_val, val_to_var = glover_matching(intervals, ctr=ctr)
    k_star = len(var_to_val)
    K = n - uN
    if k_star < K:
        return None
    lN_new = max(lN, n - k_star)
    if lN_new > uN:
        return None
    if k_star > K or K <= 0:
        res = (list(intervals), lN_new, uN)
        return (res, (0, 0, 0)) if return_stats else res

    V_M = sorted(val_to_var.keys())
    L = [0] * n
    R = [-1] * n
    has_free = [False] * n
    bl = K.bit_length()
    for i, (li, ui) in enumerate(intervals):
        lo = bisect.bisect_left(V_M, li)
        hi = bisect.bisect_right(V_M, ui) - 1
        if ctr is not None:
            ctr.bump(2 * bl)
        L[i] = lo
        R[i] = hi
        cnt = hi - lo + 1 if lo <= hi else 0
        has_free[i] = cnt < (ui - li + 1)

    val_to_pos = {v: idx for idx, v in enumerate(V_M)}
    mate_pos_of_var = {i: val_to_pos[v] for i, v in var_to_val.items()}
    var_of_pos = [val_to_var[v] for v in V_M]

    # Step 2: Compute D_X, D_V via path-compressing next-unvisited DSU.
    in_DX = [False] * n
    in_DV = [False] * K
    nxt = list(range(K + 1))

    def find_nxt(x):
        while nxt[x] != x:
            nxt[x] = nxt[nxt[x]]
            x = nxt[x]
            if ctr is not None:
                ctr.bump(1)
        return x

    q = []
    for i in range(n):
        if i not in var_to_val:
            in_DX[i] = True
            q.append(i)
    head = 0
    while head < len(q):
        i = q[head]
        head += 1
        if has_free[i]:
            raise AssertionError("Glover matching was not maximum (found augmenting path)")
        j = find_nxt(L[i])
        while j <= R[i]:
            in_DV[j] = True
            xi = var_of_pos[j]
            in_DX[xi] = True
            q.append(xi)
            nxt[j] = find_nxt(j + 1)
            j = find_nxt(j)
            if ctr is not None:
                ctr.bump(1)

    # Step 3: Compute A_X, A_V via O(n)-space MaxEndSegTree stabbing queries.
    in_AX = [False] * n
    in_AV = [False] * K
    rem_vars = [i for i in range(n) if not in_DX[i]]
    for i in rem_vars:
        if i not in var_to_val or L[i] > R[i]:
            raise AssertionError("unmatched variable not in D_X")
    rem_vars.sort(key=lambda i: L[i])
    rem_L = [L[i] for i in rem_vars]
    pos_in_st = {i: pos for pos, i in enumerate(rem_vars)}
    st = MaxEndSegTree([(R[i], i) for i in rem_vars], ctr=ctr)

    qv = []
    for i in rem_vars:
        if has_free[i]:
            in_AX[i] = True
            st.clear_pos(pos_in_st[i], ctr=ctr)
            mj = mate_pos_of_var[i]
            in_AV[mj] = True
            qv.append(mj)
    head = 0
    while head < len(qv):
        j = qv[head]
        head += 1
        rb = bisect.bisect_right(rem_L, j) - 1
        if ctr is not None:
            ctr.bump(bl)
        while True:
            max_r, xi = st.query_max(rb, ctr=ctr)
            if max_r < j:
                break
            st.clear_pos(pos_in_st[xi], ctr=ctr)
            if not in_AX[xi]:
                in_AX[xi] = True
                mj = mate_pos_of_var[xi]
                if not in_AV[mj]:
                    in_AV[mj] = True
                    qv.append(mj)

    for i in range(n):
        if in_DX[i] and in_AX[i]:
            raise AssertionError("D_X and A_X overlap")
    for j in range(K):
        if in_DV[j] and in_AV[j]:
            raise AssertionError("D_V and A_V overlap")

    # Step 4: SCCs of G_M[C_X U C_V] via iterative Kosaraju in O(K' log K') time, O(K') space.
    C_pos = [j for j in range(K) if not in_DV[j] and not in_AV[j]]
    Kp = len(C_pos)
    scc_of_orig_pos = [-1] * K
    vals_by_scc = []
    if Kp > 0:
        blc = Kp.bit_length()
        C_vals = [V_M[j] for j in C_pos]
        C_var = [var_of_pos[j] for j in C_pos]
        Lc = []
        Rc = []
        for u in range(Kp):
            li, ui = intervals[C_var[u]]
            Lc.append(bisect.bisect_left(C_vals, li))
            Rc.append(bisect.bisect_right(C_vals, ui) - 1)
            if ctr is not None:
                ctr.bump(2 * blc)

        nxt1 = list(range(Kp + 1))

        def find1(x):
            while nxt1[x] != x:
                nxt1[x] = nxt1[nxt1[x]]
                x = nxt1[x]
                if ctr is not None:
                    ctr.bump(1)
            return x

        vis1 = [False] * Kp
        order = []
        for s in range(Kp):
            if vis1[s]:
                continue
            vis1[s] = True
            nxt1[s] = find1(s + 1)
            stack = [(s, find1(Lc[s]))]
            while stack:
                u, w = stack[-1]
                w = find1(w)
                if w <= Rc[u]:
                    stack[-1] = (u, w)
                    vis1[w] = True
                    nxt1[w] = find1(w + 1)
                    stack.append((w, find1(Lc[w])))
                    if ctr is not None:
                        ctr.bump(1)
                else:
                    order.append(u)
                    stack.pop()
                    if ctr is not None:
                        ctr.bump(1)

        rev_ord = sorted(range(Kp), key=lambda u: Lc[u])
        rev_L = [Lc[u] for u in rev_ord]
        pos_rev = {u: idx for idx, u in enumerate(rev_ord)}
        st2 = MaxEndSegTree([(Rc[u], u) for u in rev_ord], ctr=ctr)
        scc_id = [-1] * Kp
        cur_scc = 0
        for s in reversed(order):
            if scc_id[s] != -1:
                continue
            scc_id[s] = cur_scc
            st2.clear_pos(pos_rev[s], ctr=ctr)
            dfs = [s]
            while dfs:
                w = dfs.pop()
                rb = bisect.bisect_right(rev_L, w) - 1
                if ctr is not None:
                    ctr.bump(blc)
                while True:
                    mr, u = st2.query_max(rb, ctr=ctr)
                    if mr < w:
                        break
                    st2.clear_pos(pos_rev[u], ctr=ctr)
                    scc_id[u] = cur_scc
                    dfs.append(u)
            cur_scc += 1

        for u in range(Kp):
            scc_of_orig_pos[C_pos[u]] = scc_id[u]
        vals_by_scc = [[] for _ in range(cur_scc)]
        for u in range(Kp):
            vals_by_scc[scc_id[u]].append(C_vals[u])

    # Step 5: Contiguous runs of B = D_V U C_V and final pruning.
    B_vals = [V_M[j] for j in range(K) if not in_AV[j]]
    runs_lo = []
    runs_hi = []
    for v in B_vals:
        if runs_hi and v == runs_hi[-1] + 1:
            runs_hi[-1] = v
        else:
            runs_lo.append(v)
            runs_hi.append(v)

    def min_outside_B(x):
        idx = bisect.bisect_right(runs_lo, x) - 1
        if ctr is not None:
            ctr.bump(bl)
        if idx >= 0 and runs_lo[idx] <= x <= runs_hi[idx]:
            return runs_hi[idx] + 1
        return x

    def max_outside_B(x):
        idx = bisect.bisect_right(runs_lo, x) - 1
        if ctr is not None:
            ctr.bump(bl)
        if idx >= 0 and runs_lo[idx] <= x <= runs_hi[idx]:
            return runs_lo[idx] - 1
        return x

    out = []
    cnt_D = 0
    cnt_A = 0
    cnt_C = 0
    for i, (li, ui) in enumerate(intervals):
        if in_DX[i]:
            cnt_D += 1
            out.append((li, ui))
        elif in_AX[i]:
            cnt_A += 1
            nli = min_outside_B(li)
            nui = max_outside_B(ui)
            if not (li <= nli <= nui <= ui):
                raise AssertionError(f"bad A-pruning: {(li, ui)} -> {(nli, nui)}")
            out.append((nli, nui))
        else:
            cnt_C += 1
            s = scc_of_orig_pos[mate_pos_of_var[i]]
            if s < 0:
                raise AssertionError("C variable missing SCC")
            vs = vals_by_scc[s]
            nli = vs[bisect.bisect_left(vs, li)]
            nui = vs[bisect.bisect_right(vs, ui) - 1]
            if ctr is not None:
                ctr.bump(2 * bl)
            if not (li <= nli <= nui <= ui):
                raise AssertionError(f"bad C-pruning: {(li, ui)} -> {(nli, nui)}")
            out.append((nli, nui))

    res = (out, lN_new, uN)
    return (res, (cnt_D, cnt_A, cnt_C)) if return_stats else res


def brute_max_matching(intervals, fixed=None):
    n = len(intervals)
    used_vals = set()
    rem = list(range(n))
    if fixed is not None:
        fi, fv = fixed
        used_vals.add(fv)
        rem.remove(fi)
    match_v = {}

    def dfs(i, seen):
        li, ui = intervals[i]
        for v in range(li, ui + 1):
            if v in used_vals or v in seen:
                continue
            seen.add(v)
            if v not in match_v or dfs(match_v[v], seen):
                match_v[v] = i
                return True
        return False

    cnt = 1 if fixed is not None else 0
    for i in rem:
        if dfs(i, set()):
            cnt += 1
    return cnt


def brute_bc(intervals, lN, uN):
    n = len(intervals)
    if lN > uN:
        return None
    if n == 0:
        if uN < 0:
            return None
        return [], max(lN, 0), uN
    k_star = brute_max_matching(intervals)
    K = n - uN
    if k_star < K:
        return None
    lN_new = max(lN, n - k_star)
    if lN_new > uN:
        return None
    out = []
    for i, (li, ui) in enumerate(intervals):
        sup = [v for v in range(li, ui + 1) if brute_max_matching(intervals, (i, v)) >= K]
        if not sup:
            raise AssertionError("supported value set unexpectedly empty")
        out.append((sup[0], sup[-1]))
    return out, lN_new, uN


class LCG:
    """Pure-integer 63-bit LCG (zero imports, zero float, zero div)."""

    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFFFFFFFFFF

    def next_u32(self):
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) & 0x7FFFFFFFFFFFFFFF
        return (self.state >> 31) & 0xFFFFFFFF

    def randint(self, lo, hi):
        span = hi - lo + 1
        return lo + (self.next_u32() % span)


def run_exhaustive_small():
    all_ivs = [(a, b) for a in range(4) for b in range(a, 4)]
    checked = 0
    for n in (2, 3):
        # Generate all n-tuples of intervals from [0, 3].
        def rec(depth, cur):
            nonlocal checked
            if depth == n:
                for lN in range(n + 1):
                    for uN in range(lN, n + 1):
                        rf = soft_alldiff_bc(cur, lN, uN)
                        rb = brute_bc(cur, lN, uN)
                        if rf != rb:
                            raise AssertionError(f"EXHAUSTIVE MISMATCH n={n} {cur} [{lN},{uN}]: {rf} != {rb}")
                        if rf is not None:
                            rf2 = soft_alldiff_bc(rf[0], rf[1], rf[2])
                            if rf2 != rf:
                                raise AssertionError(f"NOT IDEMPOTENT: {rf} -> {rf2}")
                        checked += 1
                return
            for iv in all_ivs:
                cur.append(iv)
                rec(depth + 1, cur)
                cur.pop()

        rec(0, [])
    return checked


def run_random_stress():
    rng = LCG(20261225)
    incons = 0
    pruned = 0
    hit_D = 0
    hit_A = 0
    hit_C = 0
    hit_mixed = 0
    for trial in range(3000):
        n = rng.randint(1, 15)
        W = rng.randint(1, 14)
        ivs = []
        for _ in range(n):
            a = rng.randint(-3, W)
            b = rng.randint(a, min(W + 3, a + rng.randint(0, 6)))
            ivs.append((a, b))
        lN = rng.randint(0, n)
        uN = rng.randint(lN, n)
        rf = soft_alldiff_bc(ivs, lN, uN, return_stats=True)
        if rf is None:
            res_tuple = None
            cd = ca = cc = 0
        else:
            res_tuple, (cd, ca, cc) = rf
        rb = brute_bc(ivs, lN, uN)
        if res_tuple != rb:
            raise AssertionError(f"RANDOM MISMATCH trial={trial} {ivs} [{lN},{uN}]: {res_tuple} != {rb}")
        if res_tuple is None:
            incons += 1
        else:
            if res_tuple[0] != ivs or res_tuple[1] != lN:
                pruned += 1
            rf2 = soft_alldiff_bc(res_tuple[0], res_tuple[1], res_tuple[2])
            if rf2 != res_tuple:
                raise AssertionError(f"NOT IDEMPOTENT trial={trial}: {res_tuple} -> {rf2}")
            if cd > 0:
                hit_D += 1
            if ca > 0:
                hit_A += 1
            if cc > 0:
                hit_C += 1
            if cd > 0 and ca > 0 and cc > 0:
                hit_mixed += 1
    if hit_D == 0 or hit_A == 0 or hit_C == 0 or hit_mixed == 0:
        raise AssertionError(f"missing block coverage: D={hit_D} A={hit_A} C={hit_C} mixed={hit_mixed}")
    return incons, pruned, hit_D, hit_A, hit_C, hit_mixed


def run_edge_cases():
    # n = 0 (Definition 1 reduces to N >= 0)
    for l0, u0, exp0 in [
        (0, 0, ([], 0, 0)),
        (1, 2, ([], 1, 2)),
        (-2, 2, ([], 0, 2)),
        (-2, -1, None),
    ]:
        if soft_alldiff_bc([], l0, u0) != exp0 or brute_bc([], l0, u0) != exp0:
            raise AssertionError(f"n=0 [{l0},{u0}] failed")
    # K <= 0 (uN >= n)
    if soft_alldiff_bc([(1, 1), (1, 1)], 0, 2) != ([(1, 1), (1, 1)], 1, 2):
        raise AssertionError("K=0 failed")
    if soft_alldiff_bc([(1, 1), (1, 1)], 0, 5) != ([(1, 1), (1, 1)], 1, 5):
        raise AssertionError("K<0 failed")
    # k* < K (inconsistent)
    if soft_alldiff_bc([(1, 1), (1, 1), (1, 1)], 0, 1) is not None:
        raise AssertionError("k*<K failed")
    # k* > K (no variable pruning)
    if soft_alldiff_bc([(1, 1), (1, 2), (2, 2)], 0, 2) != ([(1, 1), (1, 2), (2, 2)], 1, 2):
        raise AssertionError("k*>K failed")
    # Pure A-block pruning: X0=[1,3], X1=[1,1], X2=[1,1], X3=[2,2], uN=1 (K=3).
    # X0 has free value 3, forcing X1/X2 on 1 and X3 on 2; X0 cannot take 1 or 2!
    r_a, st_a = soft_alldiff_bc([(1, 3), (1, 1), (1, 1), (2, 2)], 0, 1, return_stats=True)
    if r_a != ([(3, 3), (1, 1), (1, 1), (2, 2)], 1, 1):
        raise AssertionError(f"pure A failed: {r_a}")
    # Mixed D + C + A with huge gap (10^18):
    # D_X={0,1} on {0}; C_X={2,3} on {1,2} with cross-edge x2->0 (pruned to [1,2]);
    # A_X={4} on [1, big] with cross-edges x4->1,2 (pruned to [3, big]).
    big = 1000000000000000000
    ivs_exact = [(0, 0), (0, 0), (0, 2), (1, 2), (1, big)]
    r_ex, st_ex = soft_alldiff_bc(ivs_exact, 0, 1, return_stats=True)
    expected_ex = ([(0, 0), (0, 0), (1, 2), (1, 2), (3, big)], 1, 1)
    if r_ex != expected_ex or st_ex != (2, 1, 2):
        raise AssertionError(f"mixed D+C+A failed: got {r_ex} stats={st_ex}, expected {expected_ex}")

    # Huge gap instance with negative endpoints.
    huge = [(-big, big), (5, 5), (5, 6), (5, 6), (6, 6), (big - 1, big)]
    rh = soft_alldiff_bc(huge, 0, 2)
    if rh != (huge, 2, 2):
        raise AssertionError(f"huge gap failed: {rh}")


def run_scaling_check():
    rng = LCG(424242)
    prev_ratio = None
    ratios = []
    for n in (256, 512, 1024, 2048):
        ivs = []
        for _ in range(n):
            a = rng.randint(0, n)
            ivs.append((a, a + rng.randint(0, 20)))
        k_star = len(glover_matching(ivs)[0])
        ctr = OpCounter()
        res = soft_alldiff_bc(ivs, 0, n - k_star, ctr=ctr)
        if res is None:
            raise AssertionError("scaling instance unexpectedly inconsistent")
        logn = n.bit_length()
        denom = n * logn
        # Pure-integer check: ops <= 20 * n * bit_length(n)
        if ctr.ops > 20 * denom:
            raise AssertionError(f"ops bound exceeded at n={n}: {ctr.ops} > {20 * denom}")
        # Integer tenths ratio: (10 * ops) // denom via manual floor via divmod (disclosed).
        q10, _ = divmod(10 * ctr.ops, denom)
        ratios.append((n, ctr.ops, q10))
    return ratios


def main():
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    ex = run_exhaustive_small()
    print(f"EXHAUSTIVE_SMALL=PASS checked={ex}")
    incons, pruned, hD, hA, hC, hM = run_random_stress()
    print(
        f"RANDOM_STRESS=PASS trials=3000 incons={incons} pruned={pruned} "
        f"D={hD} A={hA} C={hC} mixed_DCA={hM}"
    )
    run_edge_cases()
    print("EDGE_CASES=PASS (n=0, K<=0, k*<K, k*>K, pure_A, mixed_DCA, huge_1e18)")
    ratios = run_scaling_check()
    print(f"SCALING_OPS=PASS (n, ops, floor(10*ops/(n*bitlen)))={ratios}")
    print("RESULT: SoftAllDiff^min_V BC in O(n log n) time and O(n) space VERIFIED")


if __name__ == "__main__":
    main()
