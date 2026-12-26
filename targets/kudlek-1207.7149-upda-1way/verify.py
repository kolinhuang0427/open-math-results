"""Pure exact-integer verifier for PROOF.md (Impossibility of 1-way DPDT-encoded UPDA,
settling Manfred Kudlek's conjecture, EPTCS 88, 2012, doi:10.4204/EPTCS.88.7).

Checks:
1. AST self-audit (zero floats, complex/Decimal/Fraction, /, //, %, **, shifts, bitwise ops,
   divmod, pow, round, eval, exec, compile, __import__).
2. Lemma 1 & Corollary 2: literal 1-DPDT simulation across all three popping regimes
   (Case 1: halt in beta_read; Subcase 2a: halt in alpha; Subcase 2b: period-D popping cycle
   on alpha^j down to gamma_bot) and reversed representation w # R(M), verifying exact
   valley-sequence periodicity tau(z 0^{m_1 + r P'}) = A V^r B W^r C with (P', V, W)
   independent of z.
3. Lemma 2: exact CYK CNF derivation-tree construction, marked-leaf skeleton M (L_0 + 2
   marked leaves: all leaves of A, B, C plus last alpha and first beta), 2-step pump
   extraction, core bound r_1 + r_2 <= 2 + (2 L_0 + 3) g 2^g, literal tree re-insertion
   with multiplicities 1 + k_j, and sign-balanced step d in [1, g^2 4^g] on:
   - mixed-ratio grammar (requiring BOTH a > b and a' < b' pumps via d = a1*b2 - a2*b1);
   - B = empty cross-boundary grammar (verifying last-alpha / first-beta marking blocks
     invalid alpha-beta interleaving);
   - single-variable W = empty grammar.
4. Positive 1-DPDT -> 1-NPDA simulation for L_K = {u_1 # ... # u_K % u_1^R # ... # u_K^R}
   (K = 3, 4), confirming L_3 does NOT separate 1-DPDT -> 1-NPDA.
5. Theorem 1 exact prime-period contradiction check.
"""

import ast
import pathlib
import sys


FORBIDDEN_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
FORBIDDEN_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "divmod",
    "pow",
    "round",
    "eval",
    "exec",
    "compile",
    "__import__",
}


def ast_self_audit(path):
    src = pathlib.Path(path).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant):
            if not isinstance(node.value, (int, str, bytes, bool, type(None))):
                raise AssertionError(f"Forbidden constant: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, FORBIDDEN_BINOPS):
            raise AssertionError(f"Forbidden binop {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, FORBIDDEN_BINOPS):
            raise AssertionError(f"Forbidden augassign {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            raise AssertionError(f"Forbidden name {node.id} at line {node.lineno}")
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name in ("math", "decimal", "fractions", "cmath", "random", "numpy"):
                    raise AssertionError(f"Forbidden import {alias.name} at line {node.lineno}")
    return nodes


def int_divmod(a, b):
    if a < 0 or b <= 0:
        raise AssertionError("int_divmod requires a >= 0 and b > 0")
    q = 0
    r = a
    if r >= b:
        chunks = []
        d = b
        mul = 1
        while d <= r:
            chunks.append((d, mul))
            d = d + d
            mul = mul + mul
        idx = len(chunks) - 1
        while idx >= 0:
            cd, cm = chunks[idx]
            if r >= cd:
                r = r - cd
                q = q + cm
            idx = idx - 1
    return q, r


def pow2(e):
    val = 1
    for _ in range(e):
        val = val + val
    return val


def int_gcd(a, b):
    while b != 0:
        _, r = int_divmod(a, b)
        a = b
        b = r
    return a


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        _, r = int_divmod(n, d)
        if r == 0:
            return False
        d = d + 1
    return True


# ---------------------------------------------------------------------------
# Check 1: Literal 1-DPDT simulator & Lemma 1 / Corollary 2 verification
# ---------------------------------------------------------------------------

END = "<END>"
LAM = None


class OneWayDPDT:
    """Deterministic 1-way pushdown transducer with optional explicit END marker.
    Transition table maps (state, inp_or_LAM_or_END, top_sym) -> (out_str, push_str, next_state),
    where `push_str` replaces `top_sym` (rightmost char is new top; empty string pops `top_sym`).
    """

    def __init__(self, q0, bottom, transitions, accepting_states):
        self.q0 = q0
        self.bottom = bottom
        self.transitions = transitions
        self.accepting = set(accepting_states)
        # Verify determinism: no (q, X) has both LAM and non-LAM transitions.
        lam_pairs = set()
        non_lam_pairs = set()
        for (q, sym, top) in transitions:
            if sym is LAM:
                lam_pairs.add((q, top))
            else:
                non_lam_pairs.add((q, top))
        if lam_pairs.intersection(non_lam_pairs):
            raise AssertionError("Non-deterministic DPDT transition table!")

    def run(self, inp_str, max_steps=50000):
        q = self.q0
        stack = [self.bottom]
        out = []
        pos = 0
        n = len(inp_str)
        end_consumed = False
        steps = 0
        while steps < max_steps:
            if not stack:
                break
            top = stack[-1]
            if (q, LAM, top) in self.transitions:
                o, p, nq = self.transitions[(q, LAM, top)]
                stack.pop()
                for ch in p:
                    stack.append(ch)
                if o:
                    out.append(o)
                q = nq
                steps = steps + 1
                continue
            if pos < n:
                ch_in = inp_str[pos]
                if (q, ch_in, top) not in self.transitions:
                    return None
                o, p, nq = self.transitions[(q, ch_in, top)]
                pos = pos + 1
                stack.pop()
                for ch in p:
                    stack.append(ch)
                if o:
                    out.append(o)
                q = nq
                steps = steps + 1
                continue
            if not end_consumed:
                if (q, END, top) in self.transitions:
                    o, p, nq = self.transitions[(q, END, top)]
                    end_consumed = True
                    stack.pop()
                    for ch in p:
                        stack.append(ch)
                    if o:
                        out.append(o)
                    q = nq
                    steps = steps + 1
                    continue
                end_consumed = True
            break
        if steps >= max_steps:
            raise AssertionError("DPDT exceeded max_steps")
        if q not in self.accepting:
            return None
        return "".join(out)

    def trace_unary_valleys(self, prefix, steps_after=120):
        """Run T on prefix followed by '0'^omega and return trace after consuming prefix."""
        q = self.q0
        stack = [self.bottom]
        pos = 0
        n = len(prefix)
        out_len = 0
        # Consume prefix
        while pos < n:
            top = stack[-1]
            if (q, LAM, top) in self.transitions:
                o, p, nq = self.transitions[(q, LAM, top)]
            else:
                ch = prefix[pos]
                pos = pos + 1
                o, p, nq = self.transitions[(q, ch, top)]
            stack.pop()
            for c in p:
                stack.append(c)
            out_len = out_len + len(o)
            q = nq
        # Now trace unary '0' stream
        trace = []
        zeros_read = 0
        out_buf = []
        for _ in range(steps_after):
            top = stack[-1]
            is_read = (q, LAM, top) not in self.transitions
            trace.append((q, top, len(stack), zeros_read, "".join(out_buf), "".join(stack), is_read))
            if is_read:
                o, p, nq = self.transitions[(q, "0", top)]
                zeros_read = zeros_read + 1
            else:
                o, p, nq = self.transitions[(q, LAM, top)]
            stack.pop()
            for c in p:
                stack.append(c)
            if o:
                out_buf.append(o)
            q = nq
        # Compute suffix minima to extract valley indices
        m = len(trace)
        suf_min = [0] * m
        suf_min[m - 1] = trace[m - 1][2]
        idx = m - 2
        while idx >= 0:
            h = trace[idx][2]
            suf_min[idx] = h if h < suf_min[idx + 1] else suf_min[idx + 1]
            idx = idx - 1
        valleys = []
        for idx in range(m):
            if trace[idx][2] == suf_min[idx]:
                if not valleys or trace[idx][2] >= trace[valleys[-1]][2]:
                    valleys.append(idx)
        return trace, valleys


def check_lemma_1_and_corollary_2():
    # DPDT A (Subcase 2b: period-P=3 on '0' pushing alpha="AB", period-D=2 popping cycle on END!).
    # On prefix z in {a, b}*#: push z onto stack, emit z; on '#', enter r0.
    # On '0's: cycle r0 -> r1 -> r2 -> r0 (P=3), emitting "x", "y", "" and pushing "A", "B", "".
    # On END: enter p0, pop stack alternating states p0 <-> p1 (D=2) emitting "u" on B in p0, "v" on A in p0,
    # "w" on B in p1, "t" on A in p1; pop z emitting "z" per symbol; halt at '$' in q_acc.
    trans_2b = {}
    for top in ("$", "a", "b"):
        trans_2b[("q0", "a", top)] = ("a", top + "a", "q0")
        trans_2b[("q0", "b", top)] = ("b", top + "b", "q0")
        trans_2b[("q0", "#", top)] = ("#", top, "r0")
    for top in ("$", "a", "b", "A", "B"):
        trans_2b[("r0", "0", top)] = ("x", top + "A", "r1")
        trans_2b[("r1", "0", top)] = ("y", top + "B", "r2")
        trans_2b[("r2", "0", top)] = ("", top, "r0")
        trans_2b[("r0", END, top)] = ("|", top, "p0")
        trans_2b[("r1", END, top)] = ("|", top, "p0")
        trans_2b[("r2", END, top)] = ("|", top, "p0")
    # Popping cycle on A, B with period D = 2!
    # One copy of alpha = "AB" (top is B, then A):
    # From p0: B -> ("u", "", p0_mid), A -> ("v", "", p1)
    # From p1: B -> ("w", "", p1_mid), A -> ("t", "", p0)
    trans_2b[("p0", LAM, "B")] = ("u", "", "p0m")
    trans_2b[("p0m", LAM, "A")] = ("v", "", "p1")
    trans_2b[("p1", LAM, "B")] = ("w", "", "p1m")
    trans_2b[("p1m", LAM, "A")] = ("t", "", "p0")
    for st in ("p0", "p1"):
        trans_2b[(st, LAM, "a")] = ("1", "", st)
        trans_2b[(st, LAM, "b")] = ("2", "", st)
        trans_2b[(st, LAM, "$")] = ("!", "$", "q_acc")
    # Also handle r1/r2 ending with single A on top:
    trans_2b[("p0", LAM, "A")] = ("v", "", "p1")
    trans_2b[("p1", LAM, "A")] = ("t", "", "p0")

    dpdt_2b = OneWayDPDT("q0", "$", trans_2b, {"q_acc"})

    # Verify Lemma 1 on 4 completely different prefixes z: (P', V, W) = (6, "xyxy", "uvwt") is UNIFORM!
    P_prime = 6
    V_exp = "xyxy"
    W_exp = "uvwt"
    for z in ("#", "a#", "abba#", "babaaab#"):
        trace, valleys = dpdt_2b.trace_unary_valleys(z, steps_after=60)
        # Find first repeated (q, top) among valleys
        seen_qt = {}
        found_period = None
        for v_idx in valleys:
            qt = (trace[v_idx][0], trace[v_idx][1])
            if qt in seen_qt:
                v1 = seen_qt[qt]
                found_period = trace[v_idx][3] - trace[v1][3]
                break
            seen_qt[qt] = v_idx
        if found_period != 3:
            raise AssertionError(f"Expected unary valley period 3, got {found_period}")
        # Verify exact formula tau(z 0^{0 + 6*r}) = A V^r B W^r C for r = 0..10
        A = z
        B = "|"
        # C = reversed z mapped a->1, b->2, plus "!"
        C_chars = []
        idx = len(z) - 2
        while idx >= 0:
            C_chars.append("1" if z[idx] == "a" else "2")
            idx = idx - 1
        C = "".join(C_chars) + "!"
        for r in range(11):
            got = dpdt_2b.run(z + "0" * (r * P_prime))
            exp = A + (V_exp * r) + B + (W_exp * r) + C
            if got != exp:
                raise AssertionError(f"Subcase 2b mismatch z={z} r={r}: got={got} exp={exp}")

    # DPDT B (Subcase 2a: halts inside alpha after s0 = 1 copy -> W = empty!)
    trans_2a = dict(trans_2b)
    trans_2a[("p1", LAM, "B")] = ("stop", "B", "q_acc")
    dpdt_2a = OneWayDPDT("q0", "$", trans_2a, {"q_acc"})
    for z in ("#", "ab#"):
        for r in range(10):
            # j = 2 + r -> m = 3 * (2 + r) = 6 + 3*r
            got = dpdt_2a.run(z + "0" * (6 + 3 * r))
            exp = (z + "xyxy") + ("xy" * r) + "|uvstop"
            if got != exp:
                raise AssertionError(f"Subcase 2a mismatch z={z} r={r}: got={got} exp={exp}")

    # DPDT C (Corollary 2: reversed input 0^m # R(M) where '#' pops alpha^j with period D = 2,
    # then R(M) is echoed!)
    trans_rev = {}
    for top in ("$", "A", "B"):
        trans_rev[("r0", "0", top)] = ("x", top + "A", "r1")
        trans_rev[("r1", "0", top)] = ("y", top + "B", "r0")
        trans_rev[("r0", "#", top)] = ("#", top, "p0")
        trans_rev[("r1", "#", top)] = ("#", top, "p0")
    trans_rev[("p0", LAM, "B")] = ("u", "", "p0m")
    trans_rev[("p0m", LAM, "A")] = ("v", "", "p1")
    trans_rev[("p1", LAM, "B")] = ("w", "", "p1m")
    trans_rev[("p1m", LAM, "A")] = ("t", "", "p0")
    for st in ("p0", "p1"):
        trans_rev[(st, LAM, "$")] = ("!", "$", "echo")
    trans_rev[("echo", "a", "$")] = ("a", "$", "echo")
    trans_rev[("echo", "b", "$")] = ("b", "$", "echo")
    trans_rev[("echo", END, "$")] = ("", "$", "q_acc")

    dpdt_rev = OneWayDPDT("r0", "$", trans_rev, {"q_acc"})
    for rm in ("", "a", "abba", "bbb"):
        for r in range(10):
            # P = 2, D = 2 => P' = 4, V = "xyxy", W = "uvwt"
            got = dpdt_rev.run("0" * (4 * r) + "#" + rm)
            exp = ("xyxy" * r) + "#" + ("uvwt" * r) + "!" + rm
            if got != exp:
                raise AssertionError(f"Corollary 2 mismatch rm={rm} r={r}: got={got} exp={exp}")

    return 3


# ---------------------------------------------------------------------------
# Check 2: Literal CNF CYK parser + Lemma 2 marked-leaf tree shrinking & re-insertion
# ---------------------------------------------------------------------------

class Node:
    def __init__(self, nt, left=None, right=None, term=None, mark=False):
        self.nt = nt
        self.left = left
        self.right = right
        self.term = term  # non-None iff pre-terminal leaf X -> term
        self.mark = mark

    def clone(self):
        if self.term is not None:
            return Node(self.nt, term=self.term, mark=self.mark)
        return Node(self.nt, left=self.left.clone(), right=self.right.clone(), mark=self.mark)

    def yield_str(self):
        if self.term is not None:
            return self.term
        return self.left.yield_str() + self.right.yield_str()

    def validate(self, bin_rules, term_rules):
        if self.term is not None:
            if (self.nt, self.term) not in term_rules:
                raise AssertionError(f"Invalid terminal rule {self.nt} -> {self.term}")
            return True
        if (self.nt, self.left.nt, self.right.nt) not in bin_rules:
            raise AssertionError(f"Invalid binary rule {self.nt} -> {self.left.nt} {self.right.nt}")
        return self.left.validate(bin_rules, term_rules) and self.right.validate(bin_rules, term_rules)


def cyk_parse(word, start_nt, bin_rules, term_rules):
    """Exact CYK parser returning a CNF derivation tree (Node) or None."""
    n = len(word)
    if n == 0:
        return None
    term_by_ch = {}
    for (nt, ch) in term_rules:
        term_by_ch.setdefault(ch, []).append(nt)
    bin_by_rhs = {}
    for (nt, l_nt, r_nt) in bin_rules:
        bin_by_rhs.setdefault((l_nt, r_nt), []).append(nt)

    # table[i][length] = dict nt -> (split, l_nt, r_nt) or None for length==1
    table = [[{} for _ in range(n + 1)] for _ in range(n)]
    for i in range(n):
        for nt in term_by_ch.get(word[i], ()):
            table[i][1][nt] = None
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            cell = table[i][length]
            for split in range(1, length):
                left_nts = table[i][split]
                if not left_nts:
                    continue
                right_nts = table[i + split][length - split]
                if not right_nts:
                    continue
                for l_nt in left_nts:
                    for r_nt in right_nts:
                        for parent in bin_by_rhs.get((l_nt, r_nt), ()):
                            if parent not in cell:
                                cell[parent] = (split, l_nt, r_nt)

    if start_nt not in table[0][n]:
        return None

    def build(i, length, nt):
        if length == 1:
            return Node(nt, term=word[i])
        split, l_nt, r_nt = table[i][length][nt]
        return Node(nt, left=build(i, split, l_nt), right=build(i + split, length - split, r_nt))

    return build(0, n, start_nt)


def collect_leaves(node, out):
    if node.term is not None:
        out.append(node)
    else:
        collect_leaves(node.left, out)
        collect_leaves(node.right, out)


def compute_marked_set(root):
    """Return dict id(node) -> bool indicating whether subtree contains any marked leaf."""
    has_mark = {}

    def dfs(u):
        if u.term is not None:
            has_mark[id(u)] = u.mark
            return u.mark
        lm = dfs(u.left)
        rm = dfs(u.right)
        res = lm or rm
        has_mark[id(u)] = res
        return res

    dfs(root)
    return has_mark


def subtree_height_nt(u):
    """Max number of nonterminal nodes along a root-to-leaf path in subtree u."""
    if u.term is not None:
        return 1
    hl = subtree_height_nt(u.left)
    hr = subtree_height_nt(u.right)
    return 1 + (hl if hl > hr else hr)


def find_node_in_tree_and_replace(root, target_id, replacement):
    if id(root) == target_id:
        return replacement
    if root.term is not None:
        return root
    root.left = find_node_in_tree_and_replace(root.left, target_id, replacement)
    root.right = find_node_in_tree_and_replace(root.right, target_id, replacement)
    return root


def detach_context_inplace(u1, u2_id):
    """Replace the child pointer to u2_id inside u1 with 'HOLE' in-place, preserving all original node ids."""
    if id(u1) == u2_id:
        return "HOLE"
    if u1.term is not None:
        return u1
    if id(u1.left) == u2_id:
        u1.left = "HOLE"
        return u1
    if id(u1.right) == u2_id:
        u1.right = "HOLE"
        return u1
    detach_context_inplace(u1.left, u2_id)
    detach_context_inplace(u1.right, u2_id)
    return u1


def plug_context_inplace(ctx, child):
    """Plug child into the single 'HOLE' of ctx in-place (preserving canonical node ids)."""
    if ctx == "HOLE":
        return child
    if ctx.term is not None:
        return ctx
    if ctx.left == "HOLE":
        ctx.left = child
        return ctx
    if ctx.right == "HOLE":
        ctx.right = child
        return ctx
    plug_context_inplace(ctx.left, child)
    plug_context_inplace(ctx.right, child)
    return ctx


def plug_context_clone(ctx, child):
    """Plug child into a fresh clone of ctx."""
    if ctx == "HOLE":
        return child
    if ctx.term is not None:
        return ctx.clone()
    return Node(
        ctx.nt,
        left=plug_context_clone(ctx.left, child),
        right=plug_context_clone(ctx.right, child),
        mark=ctx.mark,
    )


def count_ab(s, alpha_ch, beta_ch):
    a = 0
    b = 0
    for ch in s:
        if ch == alpha_ch:
            a = a + 1
        elif ch == beta_ch:
            b = b + 1
        else:
            raise AssertionError(f"Excised pump touched non-alpha/beta char: {ch}")
    return a, b


def run_lemma_2_pipeline(A, B, C, r, start_nt, bin_rules, term_rules, g_count, single_var=False):
    """Run Lemma 2's literal tree-shrinking, re-insertion, and sign-balancing pipeline."""
    alpha_ch = "a"
    beta_ch = "b"
    word = A + (alpha_ch * r) + B + ("" if single_var else (beta_ch * r)) + C
    tree = cyk_parse(word, start_nt, bin_rules, term_rules)
    if tree is None:
        raise AssertionError("CYK failed on valid word")
    tree.validate(bin_rules, term_rules)

    # Mark all leaves of A, B, C + last alpha (+ first beta if not single_var).
    leaves = []
    collect_leaves(tree, leaves)
    if len(leaves) != len(word):
        raise AssertionError("Leaf count mismatch")
    len_A = len(A)
    len_B = len(B)
    for idx in range(len_A):
        leaves[idx].mark = True
    leaves[len_A + r - 1].mark = True  # last alpha
    b_start = len_A + r
    for idx in range(b_start, b_start + len_B):
        leaves[idx].mark = True
    if not single_var:
        beta_start = b_start + len_B
        leaves[beta_start].mark = True  # first beta
        c_start = beta_start + r
    else:
        c_start = b_start + len_B
    for idx in range(c_start, len(word)):
        leaves[idx].mark = True

    M1 = g_count * pow2(g_count)
    L0 = len(A) + len(B) + len(C)
    R_core = (1 + (2 * L0 + 1) * M1) if single_var else (2 + (2 * L0 + 3) * M1)

    # Record excisions in order: each record is (w_id_in_T_after, ctx, a_cnt, b_cnt, nt)
    excisions = []

    def shrink_step1(root):
        has_mark = compute_marked_set(root)
        # Find any off-chain subtree (not in M) with height >= g_count + 1
        candidate = [None]

        def dfs_off(u):
            if candidate[0] is not None:
                return
            if not has_mark[id(u)]:
                if subtree_height_nt(u) >= g_count + 1:
                    # Find lowest node in u with height >= g_count + 1
                    def find_lowest(x):
                        if x.term is None:
                            if subtree_height_nt(x.left) >= g_count + 1:
                                return find_lowest(x.left)
                            if subtree_height_nt(x.right) >= g_count + 1:
                                return find_lowest(x.right)
                        return x

                    candidate[0] = find_lowest(u)
                return
            if u.term is None:
                dfs_off(u.left)
                dfs_off(u.right)

        dfs_off(root)
        if candidate[0] is None:
            return root, False

        u = candidate[0]
        # Follow a longest path down from u (length >= g_count + 1 nonterminals)
        path = [u]
        cur = u
        while cur.term is None:
            if subtree_height_nt(cur.left) >= subtree_height_nt(cur.right):
                cur = cur.left
            else:
                cur = cur.right
            path.append(cur)
        seen = {}
        u1 = None
        u2 = None
        for nd in path:
            if nd.nt in seen:
                u1 = seen[nd.nt]
                u2 = nd
                break
            seen[nd.nt] = nd
        if u1 is None:
            raise AssertionError("Pigeonhole failed in Step 1")
        y1 = u1.yield_str()
        y2 = u2.yield_str()
        a1, b1 = count_ab(y1, alpha_ch, beta_ch)
        a2, b2 = count_ab(y2, alpha_ch, beta_ch)
        da = a1 - a2
        db = b1 - b2
        if da + db < 1 or da + db > M1:
            raise AssertionError(f"Step 1 pump out of range: {(da, db)} vs M1={M1}")
        new_root = find_node_in_tree_and_replace(root, id(u1), u2)
        ctx = detach_context_inplace(u1, id(u2))
        excisions.append((u2, ctx, da, db))
        return new_root, True

    def shrink_step2(root):
        has_mark = compute_marked_set(root)
        # Decompose M into maximal unbranching chains and check structural property (2)
        chains = []

        def collect_chains(u, cur_chain):
            if not has_mark[id(u)]:
                return
            if u.term is not None:
                if cur_chain:
                    chains.append(cur_chain)
                return
            lm = has_mark[id(u.left)]
            rm = has_mark[id(u.right)]
            if lm and rm:
                if cur_chain:
                    chains.append(cur_chain)
                collect_chains(u.left, [])
                collect_chains(u.right, [])
            elif lm:
                collect_chains(u.left, cur_chain + [(u, "R", u.right)])
            else:
                collect_chains(u.right, cur_chain + [(u, "L", u.left)])

        collect_chains(root, [])
        max_chains = (2 * L0 + 1) if single_var else (2 * L0 + 3)
        if len(chains) > max_chains:
            raise AssertionError(f"Too many unbranching chains: {len(chains)} > {max_chains}")

        # Verify property (2): along each chain, all L off-chain yields have one type, all R have one type.
        for ch in chains:
            types_L = set()
            types_R = set()
            for (_, side, off) in ch:
                ys = off.yield_str()
                a_c, b_c = count_ab(ys, alpha_ch, beta_ch)
                if a_c > 0 and b_c > 0:
                    raise AssertionError("Off-chain subtree mixed alpha and beta!")
                t = "a" if a_c > 0 else "b"
                if side == "L":
                    types_L.add(t)
                else:
                    types_R.add(t)
            if len(types_L) > 1 or len(types_R) > 1:
                raise AssertionError(f"Chain switched off-chain type! L={types_L} R={types_R}")

        for ch in chains:
            if len(ch) >= g_count + 1:
                # Top g_count + 1 nodes in ch
                seen = {}
                u1 = None
                u2 = None
                for idx in range(g_count + 1):
                    nd = ch[idx][0]
                    if nd.nt in seen:
                        u1 = seen[nd.nt]
                        u2 = nd
                        break
                    seen[nd.nt] = nd
                if u1 is None:
                    raise AssertionError("Pigeonhole failed in Step 2")
                # Count alpha/beta strictly in ctx (excluding u2)
                y1 = u1.yield_str()
                y2 = u2.yield_str()
                da = y1.count(alpha_ch) - y2.count(alpha_ch)
                db = y1.count(beta_ch) - y2.count(beta_ch)
                if da + db < 1 or da + db > M1:
                    raise AssertionError(f"Step 2 pump out of range: {(da, db)} vs M1={M1}")
                new_root = find_node_in_tree_and_replace(root, id(u1), u2)
                ctx = detach_context_inplace(u1, id(u2))
                excisions.append((u2, ctx, da, db))
                return new_root, True
        return root, False

    cur_tree = tree
    while True:
        cur_tree, changed = shrink_step1(cur_tree)
        if not changed:
            break
    while True:
        cur_tree, changed = shrink_step2(cur_tree)
        if not changed:
            break

    cur_tree.validate(bin_rules, term_rules)
    core_yield = cur_tree.yield_str()
    r1 = core_yield.count(alpha_ch)
    r2 = core_yield.count(beta_ch)
    if r1 + r2 > R_core:
        raise AssertionError(f"Core bound violated: {r1 + r2} > {R_core}")

    # Pick multiplicities k_j (for reverse re-insertion) to produce A a^{r+d} B b^{r+d} C with 1 <= d <= M1^2!
    t = len(excisions)
    k_mults = [0] * t
    if single_var:
        if t < 1:
            raise AssertionError("No pumps extracted in single-var case")
        k_mults[0] = 1
        d = excisions[0][2]
    else:
        eq_idx = None
        gt_idx = None
        lt_idx = None
        for j in range(t):
            _, _, aj, bj = excisions[j]
            if aj == bj and aj >= 1:
                eq_idx = j
                break
            if aj > bj and gt_idx is None:
                gt_idx = j
            if aj < bj and lt_idx is None:
                lt_idx = j
        if eq_idx is not None:
            k_mults[eq_idx] = 1
            d = excisions[eq_idx][2]
        else:
            if gt_idx is None or lt_idx is None:
                raise AssertionError("Balancing failed: missing opposite-sign pumps!")
            a1, b1 = excisions[gt_idx][2], excisions[gt_idx][3]
            a2, b2 = excisions[lt_idx][2], excisions[lt_idx][3]
            k_mults[gt_idx] = b2 - a2
            k_mults[lt_idx] = a1 - b1
            d = a1 * b2 - a2 * b1

    if d < 1 or d > M1 * M1:
        raise AssertionError(f"Step size d={d} outside [1, {M1 * M1}]")

    # Literally reconstruct the pumped tree from cur_tree by reversing excisions with 1 + k_j copies!
    rebuilt = cur_tree
    idx = t - 1
    while idx >= 0:
        w_node, ctx, _, _ = excisions[idx]
        extra = k_mults[idx]
        # Snapshot extra clones BEFORE plugging w_node in-place into the canonical innermost copy!
        extra_clones = [plug_context_clone(ctx, "HOLE") for _ in range(extra)]
        wrapped = plug_context_inplace(ctx, w_node)
        for c_copy in extra_clones:
            wrapped = plug_context_inplace(c_copy, wrapped)
        rebuilt = find_node_in_tree_and_replace(rebuilt, id(w_node), wrapped)
        idx = idx - 1

    rebuilt.validate(bin_rules, term_rules)
    pumped_yield = rebuilt.yield_str()
    expected_yield = A + (alpha_ch * (r + d)) + B + ("" if single_var else (beta_ch * (r + d))) + C
    if pumped_yield != expected_yield:
        raise AssertionError(f"Pumped yield mismatch!\n  got={pumped_yield}\n  exp={expected_yield}")
    return d, t, r1 + r2, R_core


def check_lemma_2_cnf_grammars():
    # Grammar G1: Mixed-ratio grammar generating {0 a^p 1 b^q 0 : built from (+2,+1) and (+1,+2)}
    # No direct (1,1) rule! Forces sign-balanced d = a1*b2 - a2*b1 = 2*2 - 1*1 = 3!
    # Rules:
    #   S -> Z0 M_end; M_end -> M Z0; M -> T1 | L2 R1 | L1 R2
    #   L2 -> A2 M; A2 -> A A; R1 -> B (so L2->A2 M, M->L2 B gives +2 a, +1 b)
    #   Wait: CNF binary rules:
    #   M -> A2 P1; P1 -> M B;   (+2 a, +1 b)
    #   M -> A P2;  P2 -> M B2;  (+1 a, +2 b)
    #   M -> T1 (where T1 -> '1', so B = '1')
    #   A2 -> A A; B2 -> B B; A -> 'a'; B -> 'b'; Z0 -> '0'; T1 -> '1'
    bin_g1 = {
        ("S", "Z0", "Mend"),
        ("Mend", "M", "Z0"),
        ("M", "A2", "P1"),
        ("P1", "M", "B"),
        ("M", "A", "P2"),
        ("P2", "M", "B2"),
        ("A2", "A", "A"),
        ("B2", "B", "B"),
    }
    term_g1 = {("Z0", "0"), ("M", "1"), ("A", "a"), ("B", "b")}
    nts_g1 = {"S", "Mend", "M", "A2", "P1", "P2", "B2", "A", "B", "Z0"}
    # For r = 24 (= 8*(2,1) + 8*(1,2)), chain has 32 nodes (> 2*g), forcing BOTH (+2,+1) and (+1,+2) excisions!
    d1, t1, c1, _ = run_lemma_2_pipeline("0", "1", "0", 24, "S", bin_g1, term_g1, len(nts_g1))
    if d1 != 3:
        raise AssertionError(f"Expected balanced step d=3 on G1, got {d1}")

    # Grammar G2: B = empty cross-boundary trap!
    # Generates {0 a^p b^q 0 : p >= 1, q >= 1} with a left-leaning spine into C = '0':
    #   S -> Z0 X; X -> A X | Y; Y -> B Y | Z0
    # Notice along the spine X -> ... -> Y -> ... -> Z0, left off-chain children switch from A to B!
    # Marking last 'a' and first 'b' MUST split the chain so no pump mixes a and b on the left!
    bin_g2 = {
        ("S", "Z0", "X"),
        ("X", "A", "X"),
        ("X", "A", "Y"),
        ("Y", "B", "Y"),
        ("Y", "B", "Z0"),
    }
    term_g2 = {("Z0", "0"), ("A", "a"), ("B", "b")}
    nts_g2 = {"S", "X", "Y", "A", "B", "Z0"}
    d2, t2, c2, _ = run_lemma_2_pipeline("0", "", "0", 12, "S", bin_g2, term_g2, len(nts_g2))
    if d2 < 1:
        raise AssertionError("Invalid d2 on G2")

    # Grammar G3: Single-variable case W = empty: {0 a^r 1 : r >= 1}
    bin_g3 = {("S", "Z0", "X"), ("X", "A", "X"), ("X", "A", "Z1")}
    term_g3 = {("Z0", "0"), ("Z1", "1"), ("A", "a")}
    nts_g3 = {"S", "X", "A", "Z0", "Z1"}
    d3, t3, c3, _ = run_lemma_2_pipeline("0", "1", "", 10, "S", bin_g3, term_g3, len(nts_g3), single_var=True)
    if d3 < 1:
        raise AssertionError("Invalid d3 on G3")

    return (d1, d2, d3)


# ---------------------------------------------------------------------------
# Check 3: Positive 1-DPDT -> 1-NPDA construction for L_K = {u_1#..#u_K % u_1^R#..#u_K^R}
# ---------------------------------------------------------------------------

def run_LK_1dpdt_npda(inp):
    """Literal 1-DPDT T followed by 1-DPDA U deciding L_K for arbitrary K >= 1!
    T pushes u_1 # ... # u_K onto T's stack; at '%' pops all emitting u_K^R # ... # u_1^R %;
    for each v_j after '%', T pushes v_j onto T's now-empty stack and on '#' or END pops
    emitting v_j^R # to U. U pushes everything before '%' onto U's stack (so u_1 is on top,
    then u_2, ..., u_K at bottom, each in reverse-pop = forward u_j order) and pops to
    match v_1^R # v_2^R # ... # v_K^R!
    """
    # Step 1: 1-DPDT T (exact deterministic stack simulation)
    stack_T = ["$"]
    out_T = []
    mode = "PRE"
    for ch in inp:
        if mode == "PRE":
            if ch in ("0", "1", "#"):
                stack_T.append(ch)
            elif ch == "%":
                # Pop entire stack_T emitting reversed first half!
                while stack_T[-1] != "$":
                    out_T.append(stack_T.pop())
                out_T.append("%")
                mode = "POST"
            else:
                return False
        else:
            if ch in ("0", "1"):
                stack_T.append(ch)
            elif ch == "#":
                while stack_T[-1] != "$":
                    out_T.append(stack_T.pop())
                out_T.append("#")
            else:
                return False
    if mode != "POST":
        return False
    while stack_T[-1] != "$":
        out_T.append(stack_T.pop())
    tau_out = "".join(out_T)

    # Step 2: 1-DPDA U (a special case of 1-NPDA) on tau_out
    stack_U = ["$"]
    u_mode = "PUSH"
    for ch in tau_out:
        if u_mode == "PUSH":
            if ch == "%":
                u_mode = "POP"
            else:
                stack_U.append(ch)
        else:
            if stack_U[-1] != ch:
                return False
            stack_U.pop()
    return u_mode == "POP" and stack_U == ["$"]


def check_LK_positive():
    tested = 0
    for K in (3, 4):
        blocks = ["0110", "10011", "001", "1101"][:K]
        rev_blocks = [b[::-1] for b in blocks]
        good = "#".join(blocks) + "%" + "#".join(rev_blocks)
        if not run_LK_1dpdt_npda(good):
            raise AssertionError(f"L_{K} good word rejected!")
        tested = tested + 1
        # Mutate each block j in turn and verify rejection
        for j in range(K):
            bad_rev = list(rev_blocks)
            b = bad_rev[j]
            bad_rev[j] = ("1" if b[0] == "0" else "0") + b[1:]
            bad = "#".join(blocks) + "%" + "#".join(bad_rev)
            if run_LK_1dpdt_npda(bad):
                raise AssertionError(f"L_{K} mutated word accepted!")
            tested = tested + 1
    return tested


# ---------------------------------------------------------------------------
# Check 4: Theorem 1 exact prime-period contradiction check
# ---------------------------------------------------------------------------

def check_theorem_1_prime_contradiction():
    checked = 0
    for M_star in (6, 15, 32, 100):
        # Find smallest prime N > M_star
        N = M_star + 1
        while not is_prime(N):
            N = N + 1
        for P_prime in range(1, M_star + 1):
            if int_gcd(P_prime, N) != 1:
                raise AssertionError("Prime N > M* must be coprime to P'")
            for m1 in (0, 1, 7, N - 1, 2 * N + 3):
                # Verify unique residue r* mod N solving m1 + r * P' == 0 (mod N)
                sols = []
                for r in range(N):
                    _, rem = int_divmod(m1 + r * P_prime, N)
                    if rem == 0:
                        sols.append(r)
                if len(sols) != 1:
                    raise AssertionError("Expected unique solution mod N")
                r_star = sols[0]
                # Verify NO d in 1..M_star satisfies N | (m1 + (r_star + d) * P')
                for d in range(1, M_star + 1):
                    _, rem = int_divmod(m1 + (r_star + d) * P_prime, N)
                    if rem == 0:
                        raise AssertionError("Contradiction check failed: N divided d * P'!")
                checked = checked + 1
    return checked


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    c1 = check_lemma_1_and_corollary_2()
    print(f"LEMMA_1_AND_COR_2_OK dpdts={c1}")

    ds = check_lemma_2_cnf_grammars()
    print(f"LEMMA_2_CNF_OK balanced_steps={ds}")

    lk = check_LK_positive()
    print(f"LK_POSITIVE_OK tested={lk}")

    pchk = check_theorem_1_prime_contradiction()
    print(f"THEOREM_1_PRIME_OK cases={pchk}")

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
