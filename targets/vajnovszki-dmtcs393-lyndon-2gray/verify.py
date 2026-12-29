"""Exact stdlib-only, zero-float verifier for LooplessDualReflected (Vajnovszki DMTCS 2007 Part 2).

Verifies:
1. AST self-audit: stdlib-only (ast, sys), zero floats, AND mechanical certification that
   LooplessDualReflected.step() and every helper it calls contain ZERO loops, ZERO recursion,
   ZERO dynamic list mutations, and ONLY Add/Sub arithmetic (no Mult/Div/Mod/Shift).
2. Exhaustive bit-for-bit match against Definition 1 (dual reflected order) for n = 1..14
   across all three families ('pre', 'neck', 'lyn'), with full Zero-Stack Invariant check
   at every single step.
3. Exact reproduction of Table 2 (p. 149, n = 5) and witness of the p. 148 period bug at n = 4.
4. Exact match with corrected gen_Gray for n = 1..14 across all three modes.
5. Larger-n verification (n = 1..20): exact Moreau/Mobius/pre-necklace counts, strict
   Definition-1 monotonicity, <= 3 bit writes, circular Hamming distance <= 3, stack height
   <= max(0, n - 1), and constant worst-case elementary op count per step.
"""

import ast
import sys


class LooplessDualReflected:
    """Loopless O(1) worst-case generator for binary pre-necklaces, necklaces, and Lyndon words
    in Vajnovszki's dual reflected order (Definition 1, DMTCS 9:2, 2007, p. 146).
    """

    def __init__(self, n, mode):
        if n < 1:
            raise ValueError("n must be >= 1")
        if mode not in ("pre", "neck", "lyn"):
            raise ValueError("mode must be 'pre', 'neck', or 'lyn'")
        self.n = n
        self.mode = mode
        self.half = (n + 1) // 2

        # O(n) precomputation of divisor tables (only used when mode == 'neck')
        self.is_div = [False] * (n + 1)
        self.prev_div = [0] * (n + 1)
        self.next_div = [0] * (n + 2)
        if mode == "neck":
            last_d = 0
            for d in range(1, n + 1):
                if n % d == 0:
                    self.is_div[d] = True
                    last_d = d
                self.prev_div[d] = last_d
            nxt_d = n + 1
            for d in range(n, 0, -1):
                if self.is_div[d]:
                    nxt_d = d
                self.next_div[d] = nxt_d
            self.next_div[n + 1] = n + 1

        # Current binary word a[1..n] and zero-position linked stack
        self.a = [1] * (n + 1)
        self.next_z = [0] * (n + 1)
        self.prev_z = [0] * (n + 1)
        self.last_z = 0

        # Pre-allocated fixed-size parallel stack arrays (size n + 1; max height <= max(0, n - 1))
        cap = n + 1
        self.st_kind = [0] * cap       # 0 = DOWN, 1 = UP
        self.st_ts = [0] * cap
        self.st_ps = [0] * cap
        self.st_jmax = [0] * cap
        self.st_salive = [False] * cap
        self.st_j = [0] * cap
        self.st_active = [False] * cap
        self.sp = 0

        self.done = False
        self.emit_all_ones = False
        self.started = False

        # Exact per-step instrumentation
        self.ops = 0
        self.max_ops = 0
        self.max_sp = 0
        self.flips_this_step = 0
        self.max_flips = 0

    def _push_zero(self, j):
        self.ops = self.ops + 5
        self.flips_this_step = self.flips_this_step + 1
        self.a[j] = 0
        self.next_z[self.last_z] = j
        self.prev_z[j] = self.last_z
        self.next_z[j] = 0
        self.last_z = j

    def _pop_zero(self):
        self.ops = self.ops + 4
        self.flips_this_step = self.flips_this_step + 1
        j = self.last_z
        self.a[j] = 1
        self.last_z = self.prev_z[j]
        self.next_z[self.last_z] = 0

    def _is_start_alive(self, ts, ps):
        self.ops = self.ops + 2
        if ts > self.n:
            return False
        if self.mode == "pre":
            return True
        idx = ts - ps
        nz = self.next_z[idx]
        j_star = nz if nz != 0 else ts
        t_next = j_star + ps
        self.ops = self.ops + 4
        if t_next <= self.n:
            return True
        if self.mode == "neck" and self.is_div[ps]:
            self.ops = self.ops + 1
            return True
        return False

    def _compute_j_max(self):
        self.ops = self.ops + 3
        z2 = self.next_z[1]
        if z2 != 0:
            return self.n - z2 + 1
        return self.half

    def _prev_alive_tail(self, hi, ts, jmax):
        self.ops = self.ops + 2
        if hi <= ts:
            return 0
        if self.mode == "pre":
            return hi
        if self.mode == "lyn":
            self.ops = self.ops + 2
            cand = hi if hi <= jmax else jmax
            return cand if cand > ts else 0
        # mode == 'neck'
        self.ops = self.ops + 4
        if hi <= jmax:
            return hi
        d = self.prev_div[hi - 1]
        cand = d + 1 if d > 0 else 0
        if cand < jmax:
            cand = jmax
        return cand if cand > ts else 0

    def _next_alive_tail(self, lo, jmax):
        self.ops = self.ops + 2
        if lo > self.n:
            return 0
        if self.mode == "pre":
            return lo
        if self.mode == "lyn":
            self.ops = self.ops + 1
            return lo if lo <= jmax else 0
        # mode == 'neck'
        self.ops = self.ops + 3
        if lo <= jmax:
            return lo
        cand = self.next_div[lo - 1] + 1
        return cand if cand <= self.n else 0

    def _enter_z1(self, ts, ps):
        self.ops = self.ops + 1
        if ts <= self.n:
            jmax = self._compute_j_max()
            salive = self._is_start_alive(ts, ps)
            jhi = self._prev_alive_tail(self.n, ts, jmax)
            self.ops = self.ops + 2
            if jhi == 0 and salive:
                jhi = ts
            if jhi != 0:
                sp = self.sp
                self.st_kind[sp] = 0
                self.st_ts[sp] = ts
                self.st_ps[sp] = ps
                self.st_jmax[sp] = jmax
                self.st_salive[sp] = salive
                self.st_j[sp] = jhi
                self.st_active[sp] = False
                self.sp = sp + 1
                self.ops = self.ops + 8
                if self.sp > self.max_sp:
                    self.max_sp = self.sp

    def _enter_z0(self, ts, ps):
        self.ops = self.ops + 1
        if ts > self.n:
            return
        jmax = self._compute_j_max()
        salive = self._is_start_alive(ts, ps)
        self.ops = self.ops + 1
        if salive:
            j1 = ts
        else:
            j1 = self._next_alive_tail(ts + 1, jmax)
        if j1 == 0:
            return
        sp = self.sp
        self.st_kind[sp] = 1
        self.st_ts[sp] = ts
        self.st_ps[sp] = ps
        self.st_jmax[sp] = jmax
        self.st_j[sp] = j1
        self.sp = sp + 1
        self.ops = self.ops + 7
        if self.sp > self.max_sp:
            self.max_sp = self.sp
        p1 = ps if j1 == ts else j1 - 1
        self._push_zero(j1)
        t_next1 = self.next_z[j1 - p1] + p1
        self.ops = self.ops + 2
        self._enter_z1(t_next1, p1)

    def step(self):
        self.ops = 0
        self.flips_this_step = 0
        if self.done:
            return False
        if not self.started:
            self.started = True
            self._push_zero(1)
            if self.n == 1:
                self.emit_all_ones = True
            else:
                self._enter_z1(2, 1)
                if self.mode != "lyn":
                    self.emit_all_ones = True
            if self.ops > self.max_ops:
                self.max_ops = self.ops
            return True

        if self.sp == 0:
            if self.emit_all_ones:
                self.emit_all_ones = False
                if self.last_z > 1:
                    self._pop_zero()
                if self.last_z == 1:
                    self._pop_zero()
                self.done = True
                if self.ops > self.max_ops:
                    self.max_ops = self.ops
                if self.flips_this_step > self.max_flips:
                    self.max_flips = self.flips_this_step
                return True
            self.done = True
            return False

        sp = self.sp - 1
        if self.st_kind[sp] == 0:
            ts = self.st_ts[sp]
            ps = self.st_ps[sp]
            jmax = self.st_jmax[sp]
            salive = self.st_salive[sp]
            j = self.st_j[sp]
            if self.st_active[sp]:
                self._pop_zero()
            nxt = self._prev_alive_tail(j - 1, ts, jmax)
            self.ops = self.ops + 5
            if nxt == 0 and j > ts and salive:
                nxt = ts
            if nxt != 0:
                self.st_j[sp] = nxt
                self.st_active[sp] = True
            else:
                self.sp = sp
            pj = ps if j == ts else j - 1
            self._push_zero(j)
            t_next = self.next_z[j - pj] + pj
            self.ops = self.ops + 3
            self._enter_z0(t_next, pj)
        else:
            jmax = self.st_jmax[sp]
            cur_j = self.st_j[sp]
            if self.last_z > cur_j:
                self._pop_zero()
            self._pop_zero()
            j2 = self._next_alive_tail(cur_j + 1, jmax)
            self.ops = self.ops + 4
            if j2 == 0:
                self.sp = sp
            else:
                self.st_j[sp] = j2
                p2 = j2 - 1
                self._push_zero(j2)
                t_next2 = self.next_z[1] + p2
                self.ops = self.ops + 3
                self._enter_z1(t_next2, p2)

        if self.ops > self.max_ops:
            self.max_ops = self.ops
        if self.flips_this_step > self.max_flips:
            self.max_flips = self.flips_this_step
        return True


# ---------------------------------------------------------------------------
# Independent Reference Definitions & Verification Harness
# ---------------------------------------------------------------------------

def dual_reflected_lt(x, y):
    """Exact Definition 1 (Vajnovszki 2007, p. 146): x < y in dual reflected order."""
    zeros = 0
    for a, b in zip(x, y):
        if a != b:
            if zeros % 2 == 0:
                return a < b
            return a > b
        if a == 0:
            zeros = zeros + 1
    return False


def hamming_dist(x, y):
    d = 0
    for a, b in zip(x, y):
        if a != b:
            d = d + 1
    return d


def is_lyndon(w):
    n = len(w)
    for i in range(1, n):
        if not (w < w[i:] + w[:i]):
            return False
    return True


def is_necklace(w):
    n = len(w)
    for i in range(1, n):
        if w > w[i:] + w[:i]:
            return False
    return True


def is_prenecklace(w):
    n = len(w)
    p = 1
    for t in range(2, n + 1):
        if w[t - 1] < w[t - 1 - p]:
            return False
        if w[t - 1] > w[t - 1 - p]:
            p = t
    return True


def enumerate_by_definition(n, mode):
    """Enumerate all words in M directly by filtering {0, 1}^n via exact definitions."""
    res = set()
    limit = 1 << n
    for mask in range(limit):
        w = tuple((mask >> (n - 1 - i)) & 1 for i in range(n))
        if mode == "pre":
            if is_prenecklace(w):
                res.add(w)
        elif mode == "neck":
            if is_necklace(w):
                res.add(w)
        else:
            if is_lyndon(w):
                res.add(w)
    return res


def gen_gray_corrected(n, mode):
    """Corrected recursive gen_Gray (fixing p. 148 period update when z == 1)."""
    a = [0] * (n + 1)
    out = []

    def rec(z, t, p):
        if t > n:
            if mode == "pre" or (mode == "neck" and n % p == 0) or (mode == "lyn" and p == n):
                out.append(tuple(a[1:]))
            return
        if a[t - p] == 1:
            a[t] = 1
            rec(z, t + 1, p)
        else:
            a[t] = z
            rec(1, t + 1, p if z == 0 else t)
            a[t] = 1 - z
            rec(0, t + 1, p if z == 1 else t)

    rec(0, 1, 1)
    return out


def gen_gray_unpatched_p148(n, mode):
    """Verbatim printed p. 148 gen_Gray (to witness its period bug at n = 4)."""
    a = [0] * (n + 1)
    out = []

    def rec(z, t, p):
        if t > n:
            if mode == "pre" or (mode == "neck" and n % p == 0) or (mode == "lyn" and p == n):
                out.append(tuple(a[1:]))
            return
        if a[t - p] == 1:
            a[t] = a[t - p]
            rec(z, t + 1, p)
        else:
            a[t] = z
            rec(1, t + 1, p)
            a[t] = 1 - z
            rec(0, t + 1, t)

    rec(0, 1, 1)
    return out


def assert_zero_stack_invariant(g):
    """Verify the exact Zero-Stack Invariant on g."""
    zeros_actual = [i for i in range(1, g.n + 1) if g.a[i] == 0]
    for i in range(1, g.n + 1):
        assert g.a[i] in (0, 1)
    chain = []
    cur = g.next_z[0]
    prev = 0
    while cur != 0:
        assert cur > prev
        assert g.prev_z[cur] == prev
        chain.append(cur)
        prev = cur
        cur = g.next_z[cur]
    assert prev == g.last_z
    assert chain == zeros_actual, f"Zero-stack mismatch: {chain} vs {zeros_actual}"


def euler_phi(m):
    res = m
    d = 2
    tmp = m
    while d * d <= tmp:
        if tmp % d == 0:
            while tmp % d == 0:
                tmp = tmp // d
            res = res - (res // d)
        d = d + 1
    if tmp > 1:
        res = res - (res // tmp)
    return res


def mobius(m):
    d = 2
    tmp = m
    cnt = 0
    while d * d <= tmp:
        if tmp % d == 0:
            tmp = tmp // d
            if tmp % d == 0:
                return 0
            cnt = cnt + 1
        d = d + 1
    if tmp > 1:
        cnt = cnt + 1
    return -1 if (cnt % 2 == 1) else 1


def exact_counts(n):
    """Exact Moreau/Mobius counts for N(n), L(n), and P(n) = sum_{k=1..n} L(k)."""
    num_neck = 0
    num_lyn = 0
    for d in range(1, n + 1):
        if n % d == 0:
            q = n // d
            num_neck = num_neck + euler_phi(q) * (1 << d)
            num_lyn = num_lyn + mobius(q) * (1 << d)
    assert num_neck % n == 0 and num_lyn % n == 0
    neck_n = num_neck // n
    lyn_n = num_lyn // n
    # Pre-necklace count P(n) = sum_{k=1..n} L(k)
    pre_n = 0
    for k in range(1, n + 1):
        lk_num = 0
        for d in range(1, k + 1):
            if k % d == 0:
                lk_num = lk_num + mobius(k // d) * (1 << d)
        assert lk_num % k == 0
        pre_n = pre_n + (lk_num // k)
    return pre_n, neck_n, lyn_n


def ast_self_audit():
    """Verify stdlib-only imports, zero floats, and strict loop/recursion/div-free step()."""
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)

    imports = set()
    fconsts = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            fconsts = fconsts + 1

    assert imports == {"ast", "sys"}, f"Unexpected imports: {imports}"
    assert fconsts == 0, f"Found {fconsts} float constants"

    # Locate LooplessDualReflected class
    cls_node = None
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == "LooplessDualReflected":
            cls_node = node
            break
    assert cls_node is not None

    methods = {}
    for item in cls_node.body:
        if isinstance(item, ast.FunctionDef):
            methods[item.name] = item

    # Inspect step() and all methods reachable from step()
    step_methods = {
        "step",
        "_push_zero",
        "_pop_zero",
        "_is_start_alive",
        "_compute_j_max",
        "_prev_alive_tail",
        "_next_alive_tail",
        "_enter_z1",
        "_enter_z0",
    }
    loop_types = (ast.For, ast.AsyncFor, ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    forbidden_binops = (ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift)

    call_graph = {m: set() for m in step_methods}
    binops_in_step = set()
    for mname in sorted(step_methods):
        fn = methods[mname]
        for node in ast.walk(fn):
            assert not isinstance(node, loop_types), f"Loop found in {mname}: {type(node).__name__}"
            if isinstance(node, ast.BinOp):
                assert not isinstance(node.op, forbidden_binops), (
                    f"Forbidden binop {type(node.op).__name__} in {mname}"
                )
                binops_in_step.add(type(node.op).__name__)
            if isinstance(node, ast.AugAssign):
                raise AssertionError(f"Unexpected AugAssign in {mname}")
            if isinstance(node, ast.Call):
                assert isinstance(node.func, ast.Attribute), f"Non-method call in {mname}"
                assert isinstance(node.func.value, ast.Name) and node.func.value.id == "self", (
                    f"External call in {mname}: {ast.dump(node.func)}"
                )
                callee = node.func.attr
                assert callee in step_methods, f"Unexpected callee {callee} in {mname}"
                call_graph[mname].add(callee)

    # Verify call graph is a strict DAG (acyclic => zero recursion) and compute max call depth
    visiting = set()
    memo_depth = {}

    def dfs_depth(u):
        if u in memo_depth:
            return memo_depth[u]
        assert u not in visiting, f"Cycle detected involving {u}"
        visiting.add(u)
        d = 0
        for v in call_graph[u]:
            cd = 1 + dfs_depth(v)
            if cd > d:
                d = cd
        visiting.remove(u)
        memo_depth[u] = d
        return d

    max_depth = dfs_depth("step")
    assert max_depth == 3, f"Expected call DAG depth 3, got {max_depth}"
    print(
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} fconsts={fconsts} "
        f"step_loops=0 step_cycles=0 step_dag_depth={max_depth} step_binops={sorted(binops_in_step)}"
    )


def verify_table2_and_p148_bug():
    # Verbatim Table 2 (p. 149, n = 5)
    t2_pre = [
        (0, 1, 1, 1, 1),
        (0, 1, 1, 1, 0),
        (0, 1, 1, 0, 1),
        (0, 1, 0, 1, 0),
        (0, 1, 0, 1, 1),
        (0, 0, 0, 1, 1),
        (0, 0, 0, 1, 0),
        (0, 0, 0, 0, 0),
        (0, 0, 0, 0, 1),
        (0, 0, 1, 0, 1),
        (0, 0, 1, 0, 0),
        (0, 0, 1, 1, 0),
        (0, 0, 1, 1, 1),
        (1, 1, 1, 1, 1),
    ]
    t2_neck = [
        (0, 1, 1, 1, 1),
        (0, 1, 0, 1, 1),
        (0, 0, 0, 1, 1),
        (0, 0, 0, 0, 0),
        (0, 0, 0, 0, 1),
        (0, 0, 1, 0, 1),
        (0, 0, 1, 1, 1),
        (1, 1, 1, 1, 1),
    ]
    t2_lyn = [
        (0, 1, 1, 1, 1),
        (0, 1, 0, 1, 1),
        (0, 0, 0, 1, 1),
        (0, 0, 0, 0, 1),
        (0, 0, 1, 0, 1),
        (0, 0, 1, 1, 1),
    ]
    for mode, expected in (("pre", t2_pre), ("neck", t2_neck), ("lyn", t2_lyn)):
        g = LooplessDualReflected(5, mode)
        got = []
        while g.step():
            got.append(tuple(g.a[1:]))
        assert got == expected, f"Table 2 mismatch for {mode}"
    # Verify caption remark: 01101 -> 01010 has Hamming distance 3 in pre-necklaces
    assert hamming_dist(t2_pre[2], t2_pre[3]) == 3

    # Witness p. 148 printed pseudocode bug at n = 4
    buggy_pre4 = gen_gray_unpatched_p148(4, "pre")
    true_pre4 = enumerate_by_definition(4, "pre")
    assert set(buggy_pre4) != true_pre4, "Expected unpatched p. 148 gen_Gray to fail at n = 4"
    print("TABLE2_AND_P148_BUG_WITNESS=PASS")


def main():
    ast_self_audit()
    verify_table2_and_p148_bug()

    # 1. Exhaustive Definition-1 + corrected gen_Gray + Zero-Stack Invariant for n = 1..14
    max_ops_seen = {"pre": 0, "neck": 0, "lyn": 0}
    for n in range(1, 15):
        sp_bound = 0 if n == 1 else n - 1
        for mode in ("pre", "neck", "lyn"):
            ref_set = enumerate_by_definition(n, mode)
            ref_rec = gen_gray_corrected(n, mode)

            g = LooplessDualReflected(n, mode)
            got = []
            prev_w = None
            while g.step():
                assert_zero_stack_invariant(g)
                assert g.sp <= sp_bound, f"Stack overflow: n={n} mode={mode} sp={g.sp}"
                w = tuple(g.a[1:])
                if prev_w is not None:
                    assert dual_reflected_lt(prev_w, w), f"Order violation n={n} mode={mode}: {prev_w} vs {w}"
                    assert g.flips_this_step <= 3, f"Flips > 3: {g.flips_this_step}"
                    assert hamming_dist(prev_w, w) <= 3, f"Hamming > 3: {prev_w} -> {w}"
                got.append(w)
                prev_w = w
            assert g.step() is False

            # Exact set equality + strict <-monotonicity proves unique Def-1 exact listing
            assert len(got) == len(ref_set) and set(got) == ref_set
            assert got == ref_rec

            # Circular wrap-around check
            if len(got) >= 2:
                wrap_hd = hamming_dist(got[-1], got[0])
                assert wrap_hd <= 3, f"Circular Hamming > 3: n={n} mode={mode} hd={wrap_hd}"
                if mode in ("pre", "neck") or n >= 3:
                    assert wrap_hd == 1, f"Expected circular Hamming == 1, got {wrap_hd}"

            if g.max_ops > max_ops_seen[mode]:
                max_ops_seen[mode] = g.max_ops

    print(
        f"EXHAUSTIVE_DEF1_N1_TO_14=PASS max_ops={max_ops_seen} "
        f"(all_flips<=3, all_circular_hd<=1, zero_stack_invariant=100%)"
    )

    # 2. Larger-n verification (n = 15..20): exact Moreau/Mobius counts, strict Def-1 order,
    #    constant worst-case op bound, <= 3 bit writes, stack bound <= n - 1
    for n in range(15, 21):
        exp_pre, exp_neck, exp_lyn = exact_counts(n)
        exp_map = {"pre": exp_pre, "neck": exp_neck, "lyn": exp_lyn}
        sp_bound = n - 1
        for mode in ("pre", "neck", "lyn"):
            g = LooplessDualReflected(n, mode)
            cnt = 0
            first_w = None
            prev_w = None
            while g.step():
                assert g.sp <= sp_bound
                w = tuple(g.a[1:])
                if first_w is None:
                    first_w = w
                else:
                    assert dual_reflected_lt(prev_w, w)
                    assert g.flips_this_step <= 3
                    assert hamming_dist(prev_w, w) <= 3
                prev_w = w
                cnt = cnt + 1
            assert cnt == exp_map[mode], f"Count mismatch n={n} mode={mode}: {cnt} vs {exp_map[mode]}"
            assert hamming_dist(prev_w, first_w) == 1
            # Spot-check final zero-stack invariant on exit
            assert_zero_stack_invariant(g)
            if g.max_ops > max_ops_seen[mode]:
                max_ops_seen[mode] = g.max_ops

    # Absolute constant worst-case op bounds across all n = 1..20
    assert max_ops_seen["pre"] <= 58
    assert max_ops_seen["neck"] <= 80
    assert max_ops_seen["lyn"] <= 75
    print(f"LARGE_N_15_TO_20_COUNTS_AND_CONST_OPS=PASS max_ops={max_ops_seen}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
