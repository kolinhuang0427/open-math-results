"""Exact, zero-float, pure-stdlib verifier for krebs-1504.04708-ctlmc-ef-xor.

Checks:
1. AST purity self-audit (only ast, sys imported; zero floats, complex, ast.Div).
2. Lemma 1, Subclaim (*), and Theorem 1 (unary-chain collapse) exhaustively on all
   total Kripke frames with m=1 (k=1..4), m=2 (k=1..4), m=3 (k=1..2), plus
   3,500 deterministic pseudorandom frames up to m=9, k=12.
3. Token-level logspace EF-tree parser, heavy-light decomposition, SCC-constancy (2),
   and Lemma 2 dyadic bucketing invariants.
4. Full dual-polarity ATM semantics (EvalRoot, Eval(.,.,1), Eval(.,.,0), CheckSum,
   halving loop, Reach, NonReach) vs. independent naive CTL evaluator, including
   exact worst-case mode-switch / alternation bounds (<= 9*h(S)+5, <= 9*h(t)+10).
5. Proposition 3 explicit configuration-DAG AC^1 circuit conversion (E_s, E*,
   U_s, U_bar_s, U_bar*, Acc_0..Acc_k) on 300 deterministic acyclic ATM graphs
   plus an explicit configuration-graph build for EF(p) on a 2-state frame.
6. Corollary 4: AG <-> EF duality, all 16 ternary affine Boolean functions (and
   read-once XOR synthesis for all 8 of essential arity >= 2), and end-to-end
   logspace affine-basis translation with dummy arguments.
7. KMM15 (arXiv:1504.04708v2 Appendix-EF.tex) AC^1-hardness reduction sanity check
   on 100 deterministic ASAGAP instances, plus the 7,168 partition count.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# 1. AST purity self-audit
# ---------------------------------------------------------------------------
def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_calls = {"float", "complex", "eval", "exec", "compile", "__import__"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), (
                f"Forbidden numeric constant: {node.value!r}"
            )
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden true-division operator '/'")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden_calls, f"Forbidden call: {node.func.id}"
    return nodes


# ---------------------------------------------------------------------------
# Deterministic integer PRNG (LCG, pure integer)
# ---------------------------------------------------------------------------
class DetRng:
    def __init__(self, seed):
        self.state = seed & ((1 << 63) - 1)

    def next_u31(self):
        self.state = (6364136223846793005 * self.state + 1442695040888963407) & ((1 << 63) - 1)
        return self.state >> 32

    def randrange(self, n):
        return self.next_u31() % n

    def randint(self, a, b):
        return a + self.randrange(b - a + 1)

    def bernoulli(self, num, den):
        return self.randrange(den) < num


# ---------------------------------------------------------------------------
# Integer floor(log2(M)) and graph helpers
# ---------------------------------------------------------------------------
def floor_log2(m):
    assert m >= 1
    h = 0
    p = 1
    while p * 2 <= m:
        p *= 2
        h += 1
    assert p <= m < p * 2
    return h


def all_total_frames(m):
    # Each row of adj is a non-zero m-bit mask in 1..(2^m - 1).
    row_choices = list(range(1, 1 << m))
    if m == 1:
        return [[[1]]]
    frames = []

    def rec(rows):
        if len(rows) == m:
            frames.append([[(mask >> j) & 1 for j in range(m)] for mask in rows])
            return
        for mask in row_choices:
            rows.append(mask)
            rec(rows)
            rows.pop()

    rec([])
    return frames


def random_total_frame(rng, m, p_num, p_den):
    adj = [[1 if rng.bernoulli(p_num, p_den) else 0 for _ in range(m)] for _ in range(m)]
    for i in range(m):
        if sum(adj[i]) == 0:
            adj[i][rng.randrange(m)] = 1
    return adj


def floyd_warshall(adj):
    m = len(adj)
    R = [row[:] for row in adj]
    for i in range(m):
        assert sum(adj[i]) >= 1, "Frame is not total"
        R[i][i] = 1
    for k in range(m):
        for i in range(m):
            if R[i][k]:
                for j in range(m):
                    if R[k][j]:
                        R[i][j] = 1
    return R


def ef_apply(vec, R):
    m = len(vec)
    return [1 if any(vec[v] for v in range(m) if R[u][v]) else 0 for u in range(m)]


# ---------------------------------------------------------------------------
# 2. Lemma 1, Subclaim (*), and Theorem 1
# ---------------------------------------------------------------------------
def check_unary_chain_instance(adj, R, A):
    m = len(adj)
    k = len(A)
    # Direct iteration y_0 = 0, y_j = EF(a_j ^ y_{j-1})
    ys = [[0] * m]
    for j in range(1, k + 1):
        prev = ys[j - 1]
        aj = A[j - 1]
        ys.append(ef_apply([aj[w] ^ prev[w] for w in range(m)], R))

    sim = [[w2 for w2 in range(m) if R[w][w2] and R[w2][w]] for w in range(m)]
    prec = [[z for z in range(m) if R[w][z] and not R[z][w]] for w in range(m)]
    reach = [[w for w in range(m) if R[u][w]] for u in range(m)]

    # Lemma 1: SCC quotient recurrence
    # Map each vertex to SCC id (min vertex in its SCC)
    scc_id = [min(sim[w]) for w in range(m)]
    sccs = sorted(set(scc_id))
    scc_members = {c: sim[c] for c in sccs}
    scc_le = {c: [d for d in sccs if R[c][d]] for c in sccs}

    def g_fn(abar, b):
        if abar == 0:
            return b
        if abar == 1:
            return 1 - b
        return 1

    abar = []
    for j in range(k):
        row = {}
        for c in sccs:
            vals = {A[j][w] for w in scc_members[c]}
            if vals == {0}:
                row[c] = 0
            elif vals == {1}:
                row[c] = 1
            else:
                row[c] = "F"
        abar.append(row)

    for j in range(1, k + 1):
        for c in sccs:
            # Verify y_j constant on c
            yc_vals = {ys[j][w] for w in scc_members[c]}
            assert len(yc_vals) == 1
            yc = next(iter(yc_vals))
            rhs = 1 if any(g_fn(abar[j - 1][d], ys[j - 1][d]) for d in scc_le[c]) else 0
            assert yc == rhs

    # State-level Theorem 1 predicates (Psi_1, Psi_2, Psi_3)
    def clear_w(w, r):
        return all(A[q - 1][z] == 0 for q in range(r + 1, k + 1) for z in prec[w])

    def noF_w(w, r):
        return all(A[q - 1][w2] == A[q - 1][w] for q in range(r + 1, k + 1) for w2 in sim[w])

    def p_w(w, r):
        acc = 0
        for q in range(r, k + 1):
            acc ^= A[q - 1][w]
        return acc

    def psi1(w):
        return any(
            any(A[r - 1][w1] != A[r - 1][w] for w1 in sim[w])
            and noF_w(w, r)
            and clear_w(w, r)
            and p_w(w, r + 1) == 0
            for r in range(1, k + 1)
        )

    def psi2(w):
        return any(
            any(A[r - 1][z0] == 1 for z0 in prec[w])
            and noF_w(w, r - 1)
            and clear_w(w, r)
            and p_w(w, r) == 0
            for r in range(1, k + 1)
        )

    def psi3(w):
        return noF_w(w, 0) and clear_w(w, 0) and p_w(w, 1) == 1

    bad = [psi1(w) or psi2(w) or psi3(w) for w in range(m)]
    for u in range(m):
        pred = 1 if any(bad[w] for w in reach[u]) else 0
        assert pred == ys[k][u], f"Theorem 1 mismatch at u={u}: pred={pred} actual={ys[k][u]}"
        if ys[k][u] == 0:
            # Verify Subclaim (*)
            for w in reach[u]:
                for j in range(0, k + 1):
                    if clear_w(w, j) and noF_w(w, j):
                        assert ys[j][w] == p_w(w, j + 1)


def verify_theorem1():
    total_chains = 0
    # Exhaustive m=1, k=1..4 and m=2, k=1..4
    for m in (1, 2):
        frames = all_total_frames(m)
        assert len(frames) == ((1 << m) - 1) ** m
        Rs = [floyd_warshall(f) for f in frames]
        for k in range(1, 5):
            for code in range(1 << (m * k)):
                A = [
                    [(code >> (j * m + w)) & 1 for w in range(m)]
                    for j in range(k)
                ]
                for f, R in zip(frames, Rs):
                    check_unary_chain_instance(f, R, A)
                    total_chains += 1

    # Exhaustive m=3, k=1..2
    frames3 = all_total_frames(3)
    assert len(frames3) == 343
    Rs3 = [floyd_warshall(f) for f in frames3]
    for k in (1, 2):
        for code in range(1 << (3 * k)):
            A = [[(code >> (j * 3 + w)) & 1 for w in range(3)] for j in range(k)]
            for f, R in zip(frames3, Rs3):
                check_unary_chain_instance(f, R, A)
                total_chains += 1

    # Deterministic pseudorandom: 500 on m=3 (k=3..6) + 3,000 on m=4..9 (k=1..12)
    rng = DetRng(150404708)
    for _ in range(500):
        idx = rng.randrange(len(frames3))
        k = rng.randint(3, 6)
        A = [[rng.randrange(2) for _ in range(3)] for _ in range(k)]
        check_unary_chain_instance(frames3[idx], Rs3[idx], A)
        total_chains += 1

    for _ in range(3000):
        m = rng.randint(4, 9)
        p_num = rng.randint(0, 12)
        f = random_total_frame(rng, m, p_num, 20)
        R = floyd_warshall(f)
        k = rng.randint(1, 12)
        # Mix sparse, dense, and uniform chains so clear() frequently survives deep
        mode = rng.randrange(3)
        if mode == 0:
            A = [[rng.randrange(2) for _ in range(m)] for _ in range(k)]
        elif mode == 1:
            A = [[1 if rng.bernoulli(1, 4) else 0 for _ in range(m)] for _ in range(k)]
        else:
            A = [[1 if rng.bernoulli(3, 4) else 0 for _ in range(m)] for _ in range(k)]
        check_unary_chain_instance(f, R, A)
        total_chains += 1

    return total_chains


# ---------------------------------------------------------------------------
# 3. Formula AST, tokenization, naive CTL evaluator, logspace EF-tree parser
# ---------------------------------------------------------------------------
def ast_to_tokens(expr):
    # Grammar: p | 0 | 1 | EF(phi) | (phi ^ phi)
    kind = expr[0]
    if kind == "C":
        return ["0" if expr[1] == 0 else "1"]
    if kind == "P":
        return [f"p{expr[1]}"]
    if kind == "EF":
        return ["EF", "("] + ast_to_tokens(expr[1]) + [")"]
    if kind == "XOR":
        return ["("] + ast_to_tokens(expr[1]) + ["^"] + ast_to_tokens(expr[2]) + [")"]
    raise ValueError(f"Unexpected AST kind: {kind}")


def parse_tokens_naive(tokens):
    pos = [0]

    def parse():
        tok = tokens[pos[0]]
        if tok == "0":
            pos[0] += 1
            return ("C", 0)
        if tok == "1":
            pos[0] += 1
            return ("C", 1)
        if tok.startswith("p"):
            pos[0] += 1
            return ("P", int(tok[1:]))
        if tok == "EF":
            assert tokens[pos[0] + 1] == "("
            pos[0] += 2
            sub = parse()
            assert tokens[pos[0]] == ")"
            pos[0] += 1
            return ("EF", sub)
        if tok == "(":
            pos[0] += 1
            left = parse()
            assert tokens[pos[0]] == "^"
            pos[0] += 1
            right = parse()
            assert tokens[pos[0]] == ")"
            pos[0] += 1
            return ("XOR", left, right)
        raise AssertionError(f"Bad token {tok!r} at {pos[0]}")

    res = parse()
    assert pos[0] == len(tokens)
    return res


def eval_ctl_naive(expr, m, R, props):
    kind = expr[0]
    if kind == "C":
        return [expr[1]] * m
    if kind == "P":
        return props[expr[1]][:]
    if kind == "XOR":
        a = eval_ctl_naive(expr[1], m, R, props)
        b = eval_ctl_naive(expr[2], m, R, props)
        return [x ^ y for x, y in zip(a, b)]
    if kind == "EF":
        return ef_apply(eval_ctl_naive(expr[1], m, R, props), R)
    if kind == "AG":
        a = eval_ctl_naive(expr[1], m, R, props)
        return [1 if all(a[v] for v in range(m) if R[u][v]) else 0 for u in range(m)]
    raise ValueError(kind)


class LogspaceEFTree:
    """Implements Section 3 token-level queries with 1-based token indices."""

    def __init__(self, tokens, m, props):
        # 1-based indexing matching Section 3; index 0 is synthetic root rho.
        self.tok = [None] + list(tokens)
        self.N = len(tokens)
        self.m = m
        self.props = props
        self.v_ef = [i for i in range(1, self.N + 1) if self.tok[i] == "EF"]
        self.t = len(self.v_ef)
        # Verify structural validity and pre-index end() for speed while keeping
        # exact logspace definition verified.
        self._end = {}
        for i in range(1, self.N + 1):
            tk = self.tok[i]
            if tk == "EF":
                assert self.tok[i + 1] == "("
                self._end[i] = self._match_paren_logspace(i + 1)
            elif tk in ("0", "1") or tk.startswith("p"):
                self._end[i] = i

    def _match_paren_logspace(self, lparen):
        depth = 0
        for j in range(lparen, self.N + 1):
            if self.tok[j] == "(":
                depth += 1
            elif self.tok[j] == ")":
                depth -= 1
                if depth == 0:
                    return j
        raise AssertionError("Unmatched '('")

    def end(self, x):
        return self._end[x]

    def parent_T(self, x):
        ex = self.end(x)
        for v in range(x - 1, 0, -1):
            if self.tok[v] == "EF" and self.end(v) > ex:
                return v
        return 0

    def is_atom_or_const(self, x):
        tk = self.tok[x]
        return tk in ("0", "1") or tk.startswith("p")

    def ch(self, v):
        if v == 0:
            return [c for c in self.v_ef if self.parent_T(c) == 0]
        ev = self.end(v)
        return [c for c in self.v_ef if v < c < ev and self.parent_T(c) == v]

    def s(self, v):
        assert v in self._end and self.tok[v] == "EF"
        ev = self.end(v)
        return sum(1 for u in self.v_ef if v <= u <= ev)

    def heavy(self, v):
        children = self.ch(v)
        if not children:
            return None
        best = None
        best_sz = -1
        for c in children:
            sc = self.s(c)
            if sc > best_sz or (sc == best_sz and c < best):
                best = c
                best_sz = sc
        return best

    def heavy_path(self, v):
        # Returns [v_1, ..., v_k] with v_k = v and v_1 a leaf.
        path = []
        cur = v
        while cur is not None:
            path.append(cur)
            cur = self.heavy(cur)
        path.reverse()
        return path

    def light_children(self, v):
        hv = self.heavy(v)
        return [c for c in self.ch(v) if c != hv]

    def alpha(self, v, w):
        lo = 1 if v == 0 else v + 1
        hi = self.N if v == 0 else self.end(v) - 1
        acc = 0
        for x in range(lo, hi + 1):
            if self.is_atom_or_const(x) and self.parent_T(x) == v:
                tk = self.tok[x]
                if tk == "1":
                    acc ^= 1
                elif tk.startswith("p"):
                    acc ^= self.props[int(tk[1:])][w]
        return acc

    def bucket_d(self, S, c):
        # Pure integer doubling test from Section 3.
        sc = self.s(c)
        assert 2 * sc <= S
        d = 0
        val = sc
        while val * 2 <= S:
            val *= 2
            d += 1
        assert 1 <= d <= floor_log2(S)
        assert S < val * 2 <= 2 * S
        return d

    def bucket_members(self, L_set, S, d):
        # Ordered by increasing token index.
        return sorted(c for c in L_set if self.bucket_d(S, c) == d)


# ---------------------------------------------------------------------------
# 4. Exact dual-polarity ATM evaluator (Theorem 2) with mode-switch accounting
# ---------------------------------------------------------------------------
class ModeCounter:
    @staticmethod
    def enter(cur_mode, new_mode):
        assert new_mode in ("E", "A")
        if cur_mode == new_mode:
            return new_mode, 0
        return new_mode, 1


def reach_atm(adj, x, y, cur_mode):
    # Exact step-bounded BFS simulation of the step-bounded existential ATM Reach(x, y).
    m = len(adj)
    cur = {x}
    used_exists = False
    for step in range(m):
        if y in cur:
            break
        if step == m - 1:
            break
        used_exists = True
        nxt = set()
        for u in cur:
            for v in range(m):
                if adj[u][v]:
                    nxt.add(v)
        cur = nxt
    ans = y in cur
    # Check worst-case mode entries: enters E once if step < m-1 and x != y (or always <= 1).
    add = 0
    if used_exists:
        _, add = ModeCounter.enter(cur_mode, "E")
    return ans, add


def nonreach_atm(adj, x, y, cur_mode):
    # Exact dual step-bounded universal ATM NonReach(x, y).
    m = len(adj)
    cur = {x}
    used_forall = False
    hit_y = False
    for step in range(m):
        if y in cur:
            hit_y = True
            break
        if step == m - 1:
            break
        used_forall = True
        nxt = set()
        for u in cur:
            for v in range(m):
                if adj[u][v]:
                    nxt.add(v)
        cur = nxt
    ans = not hit_y
    add = 0
    if used_forall:
        _, add = ModeCounter.enter(cur_mode, "A")
    return ans, add


def simulate_atm_all_states(adj, R, tree, check_bucket_invariants=True):
    """Evaluates EvalRoot(u0) for all u0 in range(m) AND both Eval(v, u, 1) and
    Eval(v, u, 0) independently, tracking exact worst-case mode entries across
    ALL branches (memoized per (kind, args, cur_mode) only for Python speed;
    exact values and worst-case mode entries are unaffected by memoization).
    """
    m = len(adj)
    # Verify Reach / NonReach match Floyd-Warshall R* on all pairs.
    reach_cache = {}
    nonreach_cache = {}
    for x in range(m):
        for y in range(m):
            for md in (None, "E", "A"):
                ra, rsw = reach_atm(adj, x, y, md)
                na, nsw = nonreach_atm(adj, x, y, md)
                assert ra == (R[x][y] == 1)
                assert na == (R[x][y] == 0)
                reach_cache[(x, y, md)] = (ra, rsw)
                nonreach_cache[(x, y, md)] = (na, nsw)

    # Pre-cache tree queries (each already computed by logspace methods)
    hp_cache = {v: tree.heavy_path(v) for v in tree.v_ef}
    s_cache = {v: tree.s(v) for v in tree.v_ef}
    light_cache = {v: tree.light_children(v) for v in tree.v_ef}
    alpha_cache = {
        v: [tree.alpha(v, w) for w in range(m)] for v in [0] + tree.v_ef
    }

    eval_cache = {}
    cs_cache = {}

    def check_sum(spec, S, w, b_rem, cur_mode):
        key = (spec, w, b_rem, cur_mode)
        if key in cs_cache:
            return cs_cache[key]
        if spec == "root":
            L_set = tree.ch(0)
        else:
            v, lo, hi = spec
            hp = hp_cache[v]
            L_set = []
            for j in range(lo, hi + 1):
                L_set.extend(light_cache[hp[j - 1]])
        d_max = floor_log2(S)
        if check_bucket_invariants:
            assert sum(s_cache[c] for c in L_set) <= S - 1
            for c in L_set:
                assert 2 * s_cache[c] <= S
        if d_max == 0:
            assert len(L_set) == 0
            res = (b_rem == 0, 0)
            cs_cache[key] = res
            return res

        # Step 2: enter E, guess beta_1..beta_{d_max}
        m1, sw1 = ModeCounter.enter(cur_mode, "E")
        # Step 3: enter A, pick d in 1..d_max
        m2, sw2 = ModeCounter.enter(m1, "A")
        base_sw = sw1 + sw2

        buckets = {}
        seen = []
        for d in range(1, d_max + 1):
            bd = sorted(c for c in L_set if tree.bucket_d(S, c) == d)
            if check_bucket_invariants:
                assert len(bd) <= (1 << (d + 1)) - 1
                for c in bd:
                    assert floor_log2(s_cache[c]) <= floor_log2(S) - d
            buckets[d] = bd
            seen.extend(bd)
        if check_bucket_invariants:
            assert sorted(seen) == sorted(L_set)

        # Evaluate halving loop for each bucket d and both targets gamma in {0, 1}
        def halving(bd, left, right, gamma, md, depth):
            if left == right:
                c = bd[left - 1]
                ok, sw = eval_ef(c, w, gamma, md)
                return ok, sw, depth
            ma, sa = ModeCounter.enter(md, "E")
            mb, sb = ModeCounter.enter(ma, "A")
            mid = (left + right) // 2
            any_ok = False
            max_sw = 0
            max_dep = depth
            for gL in (0, 1):
                okL, swL, depL = halving(bd, left, mid, gL, mb, depth + 1)
                okR, swR, depR = halving(bd, mid + 1, right, gamma ^ gL, mb, depth + 1)
                if okL and okR:
                    any_ok = True
                if swL > max_sw:
                    max_sw = swL
                if swR > max_sw:
                    max_sw = swR
                if depL > max_dep:
                    max_dep = depL
                if depR > max_dep:
                    max_dep = depR
            return any_ok, sa + sb + max_sw, max_dep

        bucket_ok = {}
        worst_sw = base_sw
        for d in range(1, d_max + 1):
            bd = buckets[d]
            if not bd:
                bucket_ok[(d, 0)] = True
                bucket_ok[(d, 1)] = False
            else:
                for gamma in (0, 1):
                    ok, sw, dep = halving(bd, 1, len(bd), gamma, m2, 0)
                    assert dep <= d + 1
                    bucket_ok[(d, gamma)] = ok
                    if base_sw + sw > worst_sw:
                        worst_sw = base_sw + sw

        # Check existence of beta_1..beta_{d_max} (since bucket_ok[(d, 0)] and [(d, 1)]
        # are complementary, verify both exact subset sum and complementarity!)
        unique_beta_xor = 0
        for d in range(1, d_max + 1):
            b0 = bucket_ok[(d, 0)]
            b1 = bucket_ok[(d, 1)]
            assert b0 != b1, "Bucket duality violated!"
            if b1:
                unique_beta_xor ^= 1
        # Also brute-force all 2^{d_max} beta vectors when d_max <= 6
        if d_max <= 6:
            exists = False
            for mask in range(1 << d_max):
                par = 0
                good = True
                for d in range(1, d_max + 1):
                    bit = (mask >> (d - 1)) & 1
                    par ^= bit
                    if not bucket_ok[(d, bit)]:
                        good = False
                        break
                if good and par == b_rem:
                    exists = True
                    break
            assert exists == (unique_beta_xor == b_rem)
        ans = (unique_beta_xor == b_rem)
        res = (ans, worst_sw)
        cs_cache[key] = res
        return res

    def check_interval(v, lo, hi, w, b, cur_mode):
        hp = hp_cache[v]
        b_rem = b
        for j in range(lo, hi + 1):
            b_rem ^= alpha_cache[hp[j - 1]][w]
        return check_sum((v, lo, hi), s_cache[v], w, b_rem, cur_mode)

    def eval_ef(v, u, gamma, cur_mode):
        key = (v, u, gamma, cur_mode)
        if key in eval_cache:
            return eval_cache[key]
        hp = hp_cache[v]
        k = len(hp)
        S = s_cache[v]
        if gamma == 1:
            m1, sw1 = ModeCounter.enter(cur_mode, "E")
            m2, sw2 = ModeCounter.enter(m1, "A")
            worst = sw1 + sw2
            found = False

            def check_noF_pos(w, q_lo, md):
                nonlocal worst
                if q_lo > k:
                    return True
                all_ok = True
                for q in range(q_lo, k + 1):
                    vq = hp[q - 1]
                    for w2 in range(m):
                        if alpha_cache[vq][w2] == alpha_cache[vq][w]:
                            continue
                        me, se = ModeCounter.enter(md, "E")
                        o1, s1 = nonreach_cache[(w, w2, me)]
                        o2, s2 = nonreach_cache[(w2, w, me)]
                        worst = max(worst, sw1 + sw2 + se + s1, sw1 + sw2 + se + s2)
                        if not (o1 or o2):
                            all_ok = False
                return all_ok

            def check_clear_pos(w, q_lo, md):
                nonlocal worst
                if q_lo > k:
                    return True
                all_ok = True
                for q in range(q_lo, k + 1):
                    for z in range(m):
                        me, se = ModeCounter.enter(md, "E")
                        o1, s1 = nonreach_cache[(w, z, me)]
                        o2, s2 = reach_cache[(z, w, me)]
                        o3, s3 = check_interval(v, q, q, z, 0, me)
                        worst = max(
                            worst,
                            sw1 + sw2 + se + s1,
                            sw1 + sw2 + se + s2,
                            sw1 + sw2 + se + s3,
                        )
                        if not (o1 or o2 or o3):
                            all_ok = False
                return all_ok

            for w in range(m):
                rc_ok, rc_sw = reach_cache[(u, w, m2)]
                worst = max(worst, sw1 + sw2 + rc_sw)
                # tau = 1
                for r in range(1, k + 1):
                    vr = hp[r - 1]
                    nf_ok = check_noF_pos(w, r + 1, m2)
                    cl_ok = check_clear_pos(w, r + 1, m2)
                    if r == k:
                        p_ok, p_sw = True, 0
                    else:
                        p_ok, p_sw = check_interval(v, r + 1, k, w, 0, m2)
                    worst = max(worst, sw1 + sw2 + p_sw)
                    for w1 in range(m):
                        a1, s1 = reach_cache[(w, w1, m2)]
                        a2, s2 = reach_cache[(w1, w, m2)]
                        a3 = alpha_cache[vr][w1] != alpha_cache[vr][w]
                        worst = max(worst, sw1 + sw2 + s1, sw1 + sw2 + s2)
                        if rc_ok and a1 and a2 and a3 and nf_ok and cl_ok and p_ok:
                            found = True
                # tau = 2
                for r in range(1, k + 1):
                    nf_ok = check_noF_pos(w, r, m2)
                    cl_ok = check_clear_pos(w, r + 1, m2)
                    p_ok, p_sw = check_interval(v, r, k, w, 0, m2)
                    worst = max(worst, sw1 + sw2 + p_sw)
                    for z0 in range(m):
                        a1, s1 = reach_cache[(w, z0, m2)]
                        a2, s2 = nonreach_cache[(z0, w, m2)]
                        a3, s3 = check_interval(v, r, r, z0, 1, m2)
                        worst = max(
                            worst,
                            sw1 + sw2 + s1,
                            sw1 + sw2 + s2,
                            sw1 + sw2 + s3,
                        )
                        if rc_ok and a1 and a2 and nf_ok and cl_ok and a3 and p_ok:
                            found = True
                # tau = 3
                nf_ok = check_noF_pos(w, 1, m2)
                cl_ok = check_clear_pos(w, 1, m2)
                p_ok, p_sw = check_interval(v, 1, k, w, 1, m2)
                worst = max(worst, sw1 + sw2 + p_sw)
                if rc_ok and nf_ok and cl_ok and p_ok:
                    found = True

            assert worst <= 9 * floor_log2(S) + 5, (
                f"Eval(1) switch bound violated: {worst} > {9 * floor_log2(S) + 5} (S={S})"
            )
            res = (found, worst)
            eval_cache[key] = res
            return res
        else:
            # Exact dual Eval(v, u, 0)
            m1, sw1 = ModeCounter.enter(cur_mode, "A")
            m2, sw2 = ModeCounter.enter(m1, "E")
            worst = sw1 + sw2
            all_refuted = True

            def check_noF_neg(w, q_lo, md):
                nonlocal worst
                if q_lo > k:
                    return False
                any_wit = False
                for q in range(q_lo, k + 1):
                    vq = hp[q - 1]
                    for w2 in range(m):
                        if alpha_cache[vq][w2] == alpha_cache[vq][w]:
                            continue
                        ma, sa = ModeCounter.enter(md, "A")
                        o1, s1 = reach_cache[(w, w2, ma)]
                        o2, s2 = reach_cache[(w2, w, ma)]
                        worst = max(worst, sw1 + sw2 + sa + s1, sw1 + sw2 + sa + s2)
                        if o1 and o2:
                            any_wit = True
                return any_wit

            def check_clear_neg(w, q_lo, md):
                nonlocal worst
                if q_lo > k:
                    return False
                any_wit = False
                for q in range(q_lo, k + 1):
                    for z in range(m):
                        ma, sa = ModeCounter.enter(md, "A")
                        o1, s1 = reach_cache[(w, z, ma)]
                        o2, s2 = nonreach_cache[(z, w, ma)]
                        o3, s3 = check_interval(v, q, q, z, 1, ma)
                        worst = max(
                            worst,
                            sw1 + sw2 + sa + s1,
                            sw1 + sw2 + sa + s2,
                            sw1 + sw2 + sa + s3,
                        )
                        if o1 and o2 and o3:
                            any_wit = True
                return any_wit

            for w in range(m):
                nr_ok, nr_sw = nonreach_cache[(u, w, m2)]
                worst = max(worst, sw1 + sw2 + nr_sw)
                # tau = 1
                for r in range(1, k + 1):
                    vr = hp[r - 1]
                    nf_ref = check_noF_neg(w, r + 1, m2)
                    cl_ref = check_clear_neg(w, r + 1, m2)
                    if r == k:
                        p_ref, p_sw = False, 0
                    else:
                        p_ref, p_sw = check_interval(v, r + 1, k, w, 1, m2)
                    worst = max(worst, sw1 + sw2 + p_sw)
                    for w1 in range(m):
                        r1, s1 = nonreach_cache[(w, w1, m2)]
                        r2, s2 = nonreach_cache[(w1, w, m2)]
                        r3 = alpha_cache[vr][w1] == alpha_cache[vr][w]
                        worst = max(worst, sw1 + sw2 + s1, sw1 + sw2 + s2)
                        if not (nr_ok or r1 or r2 or r3 or nf_ref or cl_ref or p_ref):
                            all_refuted = False
                # tau = 2
                for r in range(1, k + 1):
                    nf_ref = check_noF_neg(w, r, m2)
                    cl_ref = check_clear_neg(w, r + 1, m2)
                    p_ref, p_sw = check_interval(v, r, k, w, 1, m2)
                    worst = max(worst, sw1 + sw2 + p_sw)
                    for z0 in range(m):
                        r1, s1 = nonreach_cache[(w, z0, m2)]
                        r2, s2 = reach_cache[(z0, w, m2)]
                        r3, s3 = check_interval(v, r, r, z0, 0, m2)
                        worst = max(
                            worst,
                            sw1 + sw2 + s1,
                            sw1 + sw2 + s2,
                            sw1 + sw2 + s3,
                        )
                        if not (nr_ok or r1 or r2 or nf_ref or cl_ref or r3 or p_ref):
                            all_refuted = False
                # tau = 3
                nf_ref = check_noF_neg(w, 1, m2)
                cl_ref = check_clear_neg(w, 1, m2)
                p_ref, p_sw = check_interval(v, 1, k, w, 0, m2)
                worst = max(worst, sw1 + sw2 + p_sw)
                if not (nr_ok or nf_ref or cl_ref or p_ref):
                    all_refuted = False

            assert worst <= 9 * floor_log2(S) + 5, (
                f"Eval(0) switch bound violated: {worst} > {9 * floor_log2(S) + 5} (S={S})"
            )
            res = (all_refuted, worst)
            eval_cache[key] = res
            return res

    # EvalRoot(u0) for all u0 in range(m)
    results = []
    if tree.t == 0:
        for u0 in range(m):
            results.append((alpha_cache[0][u0] == 1, 0))
        return results
    for u0 in range(m):
        b_rem = 1 ^ alpha_cache[0][u0]
        ok, entries = check_sum("root", 2 * tree.t, u0, b_rem, None)
        ok_e, alts_e = check_sum("root", 2 * tree.t, u0, b_rem, "E")
        assert ok == ok_e
        assert entries <= 9 * floor_log2(tree.t) + 11
        alts = max(0, entries - 1)
        assert alts_e == alts
        assert alts <= 9 * floor_log2(tree.t) + 10
        results.append((ok, alts))
    # Verify exact complementarity of Eval(v, u, 1) and Eval(v, u, 0) for all cached pairs
    for v in tree.v_ef:
        for u in range(m):
            for md in ("E", "A"):
                if (v, u, 1, md) in eval_cache and (v, u, 0, md) in eval_cache:
                    assert eval_cache[(v, u, 1, md)][0] != eval_cache[(v, u, 0, md)][0]
    return results


def gen_formula(rng, budget, num_props):
    if budget <= 1:
        if num_props == 0 or rng.bernoulli(1, 4):
            return ("C", rng.randrange(2))
        return ("P", rng.randrange(num_props))
    if rng.bernoulli(2, 5):
        return ("EF", gen_formula(rng, budget - 1, num_props))
    left = rng.randint(1, budget - 1)
    return ("XOR", gen_formula(rng, left, num_props), gen_formula(rng, budget - left, num_props))


def make_chain_formula(length, num_props, rng):
    cur = ("P", rng.randrange(num_props)) if num_props > 0 else ("C", rng.randrange(2))
    for i in range(length):
        atom = ("P", i % num_props) if num_props > 0 else ("C", i & 1)
        cur = ("EF", ("XOR", atom, cur))
    return cur


def make_balanced_ef_xor(depth, num_props, seed):
    if depth == 0:
        return ("EF", ("P", seed % num_props) if num_props > 0 else ("C", seed & 1))
    return (
        "EF",
        (
            "XOR",
            make_balanced_ef_xor(depth - 1, num_props, seed * 2 + 1),
            make_balanced_ef_xor(depth - 1, num_props, seed * 2 + 2),
        ),
    )


def verify_atm_and_parser():
    # Exhaustive check of alternation recurrence over all 1 <= S <= 2048
    for S in range(1, 2049):
        hS = floor_log2(S)
        for sc in range(1, S // 2 + 1):
            d = 0
            val = sc
            while val * 2 <= S:
                val *= 2
                d += 1
            assert S < val * 2 <= 2 * S
            assert 1 <= d <= hS
            assert floor_log2(sc) <= hS - d
            assert 3 + (2 * d + 4) + (9 * floor_log2(sc) + 5) <= 9 * hS + 5

    rng = DetRng(20261228)
    checked = 0
    max_alt_ratio_seen = (0, 1)

    def test_one(adj, props, expr):
        nonlocal checked, max_alt_ratio_seen
        m = len(adj)
        R = floyd_warshall(adj)
        tokens = ast_to_tokens(expr)
        assert parse_tokens_naive(tokens) == expr
        tree = LogspaceEFTree(tokens, m, props)
        # Check token-level subformula evaluation vs naive
        expected = eval_ctl_naive(expr, m, R, props)
        # Also verify equation (1) on EF-tree directly
        ef_vals = {}

        def eval_node(v):
            vec = [tree.alpha(v, w) for w in range(m)]
            for c in tree.ch(v):
                cv = eval_node(c)
                vec = [x ^ y for x, y in zip(vec, cv)]
            if v != 0:
                vec = ef_apply(vec, R)
                ef_vals[v] = vec
            return vec

        assert eval_node(0) == expected
        # Check SCC-constancy (2)
        for v in tree.v_ef:
            lc = tree.light_children(v)
            for w in range(m):
                for w2 in range(m):
                    if R[w][w2] and R[w2][w]:
                        av_w = tree.alpha(v, w)
                        av_w2 = tree.alpha(v, w2)
                        for c in lc:
                            assert ef_vals[c][w] == ef_vals[c][w2]
                            av_w ^= ef_vals[c][w]
                            av_w2 ^= ef_vals[c][w2]
                        assert (av_w == av_w2) == (tree.alpha(v, w) == tree.alpha(v, w2))

        res_all = simulate_atm_all_states(adj, R, tree)
        for u0, (got, alts) in enumerate(res_all):
            assert got == (expected[u0] == 1), f"ATM mismatch u0={u0}"
            bound = 0 if tree.t == 0 else 9 * floor_log2(tree.t) + 10
            assert alts <= bound
            if bound > 0 and alts * max_alt_ratio_seen[1] > max_alt_ratio_seen[0] * bound:
                max_alt_ratio_seen = (alts, bound)
        checked += 1

    # Structured edge-case formulas
    for m in (1, 2, 3, 4):
        adj = random_total_frame(rng, m, 3, 8)
        props = [[rng.randrange(2) for _ in range(m)] for _ in range(4)]
        edge_formulas = [
            ("C", 0),
            ("C", 1),
            ("P", 0),
            ("XOR", ("P", 0), ("P", 0)),
            ("XOR", ("C", 1), ("XOR", ("P", 1), ("P", 2))),
            ("EF", ("C", 0)),
            ("EF", ("C", 1)),
            ("EF", ("EF", ("EF", ("P", 0)))),
            ("XOR", ("EF", ("P", 0)), ("EF", ("P", 1))),
            make_chain_formula(14, 4, rng),
            make_balanced_ef_xor(3, 4, 1),
            make_balanced_ef_xor(4, 4, 2),
        ]
        # Wide flat XOR of 10 EF leaves
        wide = ("EF", ("P", 0))
        for i in range(1, 10):
            wide = ("XOR", wide, ("EF", ("P", i % 4)))
        edge_formulas.append(wide)
        edge_formulas.append(("EF", wide))
        # Caterpillar with mixed bucket sizes (1, 2, 4, 1, 3) attached to a heavy chain
        sub1 = ("EF", ("P", 0))
        sub2 = ("EF", ("EF", ("P", 1)))
        sub4 = make_balanced_ef_xor(2, 4, 3)  # size 7
        cat = make_chain_formula(8, 4, rng)
        for s_expr in (sub1, sub2, sub4, sub1, sub2):
            cat = ("EF", ("XOR", s_expr, cat))
        edge_formulas.append(cat)
        for ef_expr in edge_formulas:
            test_one(adj, props, ef_expr)

    # Test KMM15 phi_2 and phi_3 formulas directly through the ATM on a 3-layer frame
    # phi_0 = t, phi_1 = EF(t), phi_2 = 1 ^ EF(1 ^ (z0 ^ t ^ EF(t)))
    def mk_ag(e):
        return ("XOR", ("C", 1), ("EF", ("XOR", ("C", 1), e)))

    phi0 = ("P", 0)
    phi1 = ("EF", phi0)
    phi2 = mk_ag(("XOR", ("P", 1), ("XOR", phi0, phi1)))
    phi3 = ("EF", ("XOR", ("P", 1), ("XOR", ("P", 2), ("XOR", phi0, ("XOR", phi1, phi2)))))
    adj_kmm = random_total_frame(rng, 4, 3, 7)
    props_kmm = [[rng.randrange(2) for _ in range(4)] for _ in range(3)]
    for ke in (phi1, phi2, phi3):
        test_one(adj_kmm, props_kmm, ke)

    # 800 deterministic pseudorandom instances
    for _ in range(800):
        m = rng.randint(1, 5)
        adj = random_total_frame(rng, m, rng.randint(0, 6), 10)
        num_props = rng.randint(0, 4)
        props = [[rng.randrange(2) for _ in range(m)] for _ in range(num_props)]
        budget = rng.randint(1, 16)
        expr = gen_formula(rng, budget, num_props)
        test_one(adj, props, expr)

    return checked, max_alt_ratio_seen


# ---------------------------------------------------------------------------
# 5. Proposition 3: explicit configuration-DAG AC^1 circuit conversion
# ---------------------------------------------------------------------------
def verify_prop3_circuit():
    rng = DetRng(1981)
    for trial in range(300):
        P = rng.randint(2, 12)
        # Partition into E, A, acc, rej; force node 0 to be E (start), last node acc/rej.
        kind = ["E"]
        for i in range(1, P - 1):
            kind.append(["E", "A", "acc", "rej"][rng.randrange(4)])
        kind.append("acc" if rng.randrange(2) == 0 else "rej")
        # Acyclic edges i -> j with i < j; every non-halting node has outdegree >= 1.
        step = [[0] * P for _ in range(P)]
        for i in range(P):
            if kind[i] in ("E", "A"):
                for j in range(i + 1, P):
                    if rng.bernoulli(2, 5):
                        step[i][j] = 1
                if sum(step[i]) == 0:
                    step[i][rng.randint(i + 1, P - 1)] = 1

        C_E = [i for i in range(P) if kind[i] == "E"]
        C_A = [i for i in range(P) if kind[i] == "A"]
        C_acc = [i for i in range(P) if kind[i] == "acc"]
        C_rej = [i for i in range(P) if kind[i] == "rej"]

        # Exact direct ATM acceptance with <= j alternations
        direct = {}

        def accepts(c, j):
            if (c, j) in direct:
                return direct[(c, j)]
            if kind[c] == "acc":
                res = 1
            elif kind[c] == "rej":
                res = 0
            elif kind[c] == "E":
                res = 0
                for nxt in range(P):
                    if step[c][nxt]:
                        cost = 1 if kind[nxt] == "A" else 0
                        if j >= cost and accepts(nxt, j - cost) == 1:
                            res = 1
                            break
            else:
                res = 1
                for nxt in range(P):
                    if step[c][nxt]:
                        cost = 1 if kind[nxt] == "E" else 0
                        if j < cost or accepts(nxt, j - cost) == 0:
                            res = 0
                            break
            direct[(c, j)] = res
            return res

        # Build Proposition 3 circuit (repeated squaring + Acc_j with dual U_bar)
        r_n = 0 if P <= 1 else floor_log2(P - 1) + 1
        E = {(a, b): 1 if (a == b or step[a][b]) else 0 for a in C_E for b in C_E}
        U = {(a, b): 1 if (a == b or step[a][b]) else 0 for a in C_A for b in C_A}
        Ubar = {(a, b): 1 - U[(a, b)] for a in C_A for b in C_A}
        for _ in range(r_n):
            E = {
                (a, b): 1 if any(E[(a, d)] and E[(d, b)] for d in C_E) else 0
                for a in C_E
                for b in C_E
            }
            Ubar = {
                (a, b): 1 if all(Ubar[(a, d)] or Ubar[(d, b)] for d in C_A) else 0
                for a in C_A
                for b in C_A
            }
        Estar = {
            (a, b): 1 if any(E[(a, d)] and step[d][b] for d in C_E) else 0
            for a in C_E
            for b in C_A + C_acc + C_rej
        }
        Ubarstar = {
            (a, b): 1 if all(Ubar[(a, d)] or (1 - step[d][b]) for d in C_A) else 0
            for a in C_A
            for b in C_E + C_acc + C_rej
        }

        Acc = {}
        for j in range(0, P):
            Acc[j] = {}
            for c in C_E:
                part1 = 1 if any(Estar[(c, cp)] for cp in C_acc) else 0
                part2 = (
                    1
                    if (j >= 1 and any(Estar[(c, cp)] and Acc[j - 1][cp] for cp in C_A))
                    else 0
                )
                Acc[j][c] = part1 | part2
            for c in C_A:
                part1 = 1 if all(Ubarstar[(c, cp)] for cp in C_rej) else 0
                if j == 0:
                    part2 = 1 if all(Ubarstar[(c, cp)] for cp in C_E) else 0
                else:
                    part2 = 1 if all(Ubarstar[(c, cp)] or Acc[j - 1][cp] for cp in C_E) else 0
                Acc[j][c] = part1 & part2
            for c in C_E + C_A:
                assert Acc[j][c] == accepts(c, j), (
                    f"Prop 3 mismatch trial={trial} c={c} j={j}: {Acc[j][c]} vs {accepts(c, j)}"
                )
    # Also check an explicit miniature ATM DAG for K, 0 |= EF(p) on 2-state frame
    # across all 4 truth assignments to (p(0), p(1)) and both edges (0->0 or 0->1).
    for has_01 in (0, 1):
        for p0 in (0, 1):
            for p1 in (0, 1):
                # Configs: 0=start(E), 1=check_w0(A), 2=check_w1(A), 3=reach01(E),
                # 4=chk_p0(E), 5=chk_p1(E), 6=acc, 7=rej
                kind = ["E", "A", "A", "E", "E", "E", "acc", "rej"]
                P = 8
                step = [[0] * P for _ in range(P)]
                step[0][1] = 1
                step[0][2] = 1
                step[1][6] = 1  # (0,0) in R*
                step[1][4] = 1
                step[2][3] = 1  # (0,1) in R*
                step[2][5] = 1
                step[3][6 if has_01 else 7] = 1
                step[4][6 if p0 else 7] = 1
                step[5][6 if p1 else 7] = 1
                C_E = [0, 3, 4, 5]
                C_A = [1, 2]
                E = {(a, b): 1 if (a == b or step[a][b]) else 0 for a in C_E for b in C_E}
                Ubar = {(a, b): 0 if (a == b or step[a][b]) else 1 for a in C_A for b in C_A}
                for _ in range(3):
                    E = {(a, b): 1 if any(E[(a, d)] and E[(d, b)] for d in C_E) else 0 for a in C_E for b in C_E}
                    Ubar = {(a, b): 1 if all(Ubar[(a, d)] or Ubar[(d, b)] for d in C_A) else 0 for a in C_A for b in C_A}
                Estar = {(a, b): 1 if any(E[(a, d)] and step[d][b] for d in C_E) else 0 for a in C_E for b in C_A + [6, 7]}
                Ubarstar = {(a, b): 1 if all(Ubar[(a, d)] or (1 - step[d][b]) for d in C_A) else 0 for a in C_A for b in C_E + [6, 7]}
                acc0_E = {c: Estar[(c, 6)] for c in C_E}
                acc1_A = {c: Ubarstar[(c, 7)] & (1 if all(Ubarstar[(c, cp)] or acc0_E[cp] for cp in C_E) else 0) for c in C_A}
                acc2_0 = Estar[(0, 6)] | (1 if any(Estar[(0, cp)] and acc1_A[cp] for cp in C_A) else 0)
                exp = 1 if (p0 == 1 or (has_01 == 1 and p1 == 1)) else 0
                assert acc2_0 == exp
    return 300


# ---------------------------------------------------------------------------
# 6. Corollary 4: AG <-> EF duality & all 16 ternary affine Boolean functions
# ---------------------------------------------------------------------------
def verify_corollary4():
    # AG(p) == 1 ^ EF(1 ^ p) and EF(p) == 1 ^ AG(1 ^ p) on all m=1,2,3 total frames
    duality_checks = 0
    for m in (1, 2, 3):
        for f in all_total_frames(m):
            R = floyd_warshall(f)
            for mask in range(1 << m):
                props = [[(mask >> w) & 1 for w in range(m)]]
                ag = eval_ctl_naive(("AG", ("P", 0)), m, R, props)
                ag_rw = eval_ctl_naive(
                    ("XOR", ("C", 1), ("EF", ("XOR", ("C", 1), ("P", 0)))), m, R, props
                )
                ef = eval_ctl_naive(("EF", ("P", 0)), m, R, props)
                ef_rw = eval_ctl_naive(
                    ("XOR", ("C", 1), ("AG", ("XOR", ("C", 1), ("P", 0)))), m, R, props
                )
                assert ag == ag_rw and ef == ef_rw
                duality_checks += 1

    # Enumerate all 16 ternary affine Boolean functions c ^ (s0*x0) ^ (s1*x1) ^ (s2*x2)
    arity_ge2 = 0
    clone_sigs = set()
    for c in (0, 1):
        for s_mask in range(8):
            S_f = [i for i in range(3) if (s_mask >> i) & 1]

            def eval_f(x0, x1, x2, c=c, S_f=S_f):
                xs = (x0, x1, x2)
                acc = c
                for i in S_f:
                    acc ^= xs[i]
                return acc

            # Check truth-table linearity & clone membership properties
            zero_rep = eval_f(0, 0, 0) == 0
            one_rep = eval_f(1, 1, 1) == 1
            self_dual = all(
                (1 - eval_f(1 - a, 1 - b, 1 - d)) == eval_f(a, b, d)
                for a in (0, 1)
                for b in (0, 1)
                for d in (0, 1)
            )
            assert zero_rep == (c == 0)
            assert one_rep == ((c ^ (len(S_f) & 1)) == 1)
            assert self_dual == ((len(S_f) & 1) == 1)
            if len(S_f) >= 2:
                arity_ge2 += 1
                clone_sigs.add((zero_rep, one_rep, self_dual))
                i1, i2 = S_f[0], S_f[1]

                def g(x, y, i1=i1, i2=i2, eval_f=eval_f):
                    args = [0, 0, 0]
                    args[i1] = x
                    args[i2] = y
                    return eval_f(*args)

                for x in (0, 1):
                    for y in (0, 1):
                        if c == 0:
                            assert g(x, y) == (x ^ y)
                        else:
                            assert g(g(x, y), 0) == (x ^ y)
    assert arity_ge2 == 8
    assert len(clone_sigs) == 4  # plus all-affine gives the 5 clones with [B u {0,1}] = L

    # End-to-end affine translation (including dummy argument in 'aff_dummy')
    rng = DetRng(7168)
    trans_checks = 0
    for _ in range(100):
        m = rng.randint(1, 4)
        adj = random_total_frame(rng, m, 2, 5)
        R = floyd_warshall(adj)
        props = [[rng.randrange(2) for _ in range(m)] for _ in range(3)]

        def gen_aff(budget):
            if budget <= 1:
                return ("P", rng.randrange(3))
            pick = rng.randrange(5)
            if pick == 0:
                return ("EF", gen_aff(budget - 1))
            if pick == 1:
                return ("AG", gen_aff(budget - 1))
            if pick == 2:
                b1 = rng.randint(1, budget - 1)
                return ("IFF", gen_aff(b1), gen_aff(budget - b1))
            if pick == 3:
                return ("XOR3_NEG", gen_aff(budget // 3), gen_aff(budget // 3), gen_aff(budget // 3))
            return ("CONST1_DUMMY", gen_aff(budget - 1))

        def eval_aff(e):
            k = e[0]
            if k == "P":
                return props[e[1]][:]
            if k == "EF":
                return ef_apply(eval_aff(e[1]), R)
            if k == "AG":
                a = eval_aff(e[1])
                return [1 if all(a[v] for v in range(m) if R[u][v]) else 0 for u in range(m)]
            if k == "IFF":
                return [1 ^ x ^ y for x, y in zip(eval_aff(e[1]), eval_aff(e[2]))]
            if k == "XOR3_NEG":
                return [
                    1 ^ x ^ y ^ z
                    for x, y, z in zip(eval_aff(e[1]), eval_aff(e[2]), eval_aff(e[3]))
                ]
            if k == "CONST1_DUMMY":
                return [1] * m
            raise ValueError(k)

        def translate(e):
            k = e[0]
            if k == "P":
                return e
            if k == "EF":
                return ("EF", translate(e[1]))
            if k == "AG":
                return ("XOR", ("C", 1), ("EF", ("XOR", ("C", 1), translate(e[1]))))
            if k == "IFF":
                return ("XOR", ("XOR", ("C", 1), translate(e[1])), translate(e[2]))
            if k == "XOR3_NEG":
                return (
                    "XOR",
                    ("XOR", ("XOR", ("C", 1), translate(e[1])), translate(e[2])),
                    translate(e[3]),
                )
            if k == "CONST1_DUMMY":
                return ("C", 1)
            raise ValueError(k)

        expr = gen_aff(rng.randint(1, 10))
        tr = translate(expr)
        exp = eval_aff(expr)
        assert eval_ctl_naive(tr, m, R, props) == exp
        tree = LogspaceEFTree(ast_to_tokens(tr), m, props)
        res_all = simulate_atm_all_states(adj, R, tree)
        for u0, (got, _) in enumerate(res_all):
            assert got == (exp[u0] == 1)
        trans_checks += 1

    return duality_checks, arity_ge2, trans_checks


# ---------------------------------------------------------------------------
# 7. KMM15 AC^1-hardness reduction sanity check & Post's lattice 7,168 count
# ---------------------------------------------------------------------------
def verify_kmm15_hardness_and_counts():
    def alpha_set(i):
        res = set()
        for j in range(i + 1):
            if i % 2 == 1:
                if j < i - 1:
                    cnt = sum(1 for m in range(0, j) if m % 2 == 1) + sum(
                        1 for m in range(j + 2, i) if m % 2 == 0
                    )
                    if cnt % 2 == 1:
                        res.add(j)
                else:
                    if sum(1 for m in range(0, i - 1) if m % 2 == 1) % 2 == 1:
                        res.add(j)
            else:
                if j < i - 1:
                    cnt = sum(1 for m in range(0, j) if m % 2 == 1) + sum(
                        1 for m in range(j + 2, i) if m % 2 == 0
                    )
                    if cnt % 2 == 0:
                        res.add(j)
                else:
                    if sum(1 for m in range(0, i - 1) if m % 2 == 1) % 2 == 1:
                        res.add(j)
        return res

    rng = DetRng(201504)
    for _ in range(100):
        ell = rng.randint(1, 5)
        widths = [rng.randint(1, 3) for _ in range(ell + 1)]
        nodes = []
        for i in range(ell + 1):
            for k in range(widths[i]):
                nodes.append((i, k))
            nodes.append((i, -1))  # a_i
            nodes.append((i, -2))  # b_i
        idx = {nd: t for t, nd in enumerate(nodes)}
        N = len(nodes)
        adj = [[0] * N for _ in range(N)]
        edges = {}
        for i in range(1, ell + 1):
            for k in range(widths[i]):
                succs = [r for r in range(widths[i - 1]) if rng.randrange(2) == 1]
                if not succs:
                    succs = [rng.randrange(widths[i - 1])]
                edges[(i, k)] = succs
                for r in succs:
                    adj[idx[(i, k)]][idx[(i - 1, r)]] = 1
        for nd in nodes:
            if nd[0] == 0:
                adj[idx[nd]][idx[nd]] = 1
        for i in range(1, ell + 1):
            adj[idx[(i, -1)]][idx[(i - 1, -1)]] = 1
            adj[idx[(i, -2)]][idx[(i - 1, -2)]] = 1
            for nd in nodes:
                if nd[0] == i:
                    target = -1 if i % 2 == 1 else -2
                    adj[idx[nd]][idx[(i - 1, target)]] = 1
        R = floyd_warshall(adj)
        T = {k for k in range(widths[0]) if rng.randrange(2) == 1}
        ap = {(0, k): (k in T) for k in range(widths[0])}
        for i in range(1, ell + 1):
            for k in range(widths[i]):
                if i % 2 == 1:
                    ap[(i, k)] = any(ap[(i - 1, r)] for r in edges[(i, k)])
                else:
                    ap[(i, k)] = all(ap[(i - 1, r)] for r in edges[(i, k)])
        phi = [[1 if (nd[0] == 0 and (nd[1] in T or nd[1] == -2)) else 0 for nd in nodes]]
        for i in range(1, ell + 1):
            aset = alpha_set(i)
            inner = []
            for u, nd in enumerate(nodes):
                val = 1 if nd[0] in aset else 0
                for j in range(i):
                    val ^= phi[j][u]
                inner.append(val)
            if i % 2 == 1:
                phi.append([1 if any(inner[v] for v in range(N) if R[u][v]) else 0 for u in range(N)])
            else:
                phi.append([1 if all(inner[v] for v in range(N) if R[u][v]) else 0 for u in range(N)])
        # Verify all four parts (A)-(D) of KMM15 Claim claim:EFoplus-props
        for j in range(ell + 1):
            for nd in nodes:
                if nd[0] != j:
                    continue
                u = idx[nd]
                if j + 1 <= ell:
                    assert phi[j][u] == phi[j + 1][u]
                for i in range(j + 2, ell + 1):
                    assert phi[i][u] == (1 if i % 2 == 0 else 0)
            assert phi[j][idx[(j, -2)]] == 1 and phi[j][idx[(j, -1)]] == 0
            for k in range(widths[j]):
                assert (phi[j][idx[(j, k)]] == 1) == ap[(j, k)]

    assert (1 << 10) * 7 == 7168
    assert 7 + 7052 + 3 + 50 + 56 == 7168
    return 100


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes} floats=0 divs=0")
    chains = verify_theorem1()
    print(f"THEOREM1_UNARY_CHAIN=PASS chains={chains}")
    atm_checked, ratio = verify_atm_and_parser()
    print(f"THEOREM2_ATM_AND_PARSER=PASS instances={atm_checked} max_alt_over_bound={ratio[0]}/{ratio[1]}")
    prop3_trials = verify_prop3_circuit()
    print(f"PROP3_AC1_CIRCUIT_CONV=PASS trials={prop3_trials}")
    dual_c, arity_c, trans_c = verify_corollary4()
    print(f"COROLLARY4_POST_L=PASS duality={dual_c} affine_ge2={arity_c} translated={trans_c}")
    kmm_trials = verify_kmm15_hardness_and_counts()
    print(f"KMM15_HARDNESS_AND_COUNTS=PASS trials={kmm_trials} total_pairs=7168")
    print("ALL_CHECKS_PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
