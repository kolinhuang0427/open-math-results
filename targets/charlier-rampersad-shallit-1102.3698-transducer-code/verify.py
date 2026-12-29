"""Pure-stdlib, division-free, zero-float verifier for PROOF.md.

Disproves Open Problem 15 of Charlier, Rampersad, and Shallit (arXiv:1102.3698v2):
the 5-state, 10-transition, real-time, non-erasing unary-output transducer T with
non-code output labels {"0", "00"} yields f(w) = |T(w)| satisfying f("") = 0,
f(1 0^m 1 0^n) = max(m, n+1) + 1, and det(H_N) = (-1)^(N-1) * (N + 1) != 0,
so f is not K-recognizable over any field K (hence not N-recognizable) and
n -> |T((n)_k)| is not (K, k)-regular for any integer k >= 2.
"""

import ast
import sys

# --- Transducer T: (src_state, input_sym, output_str, dst_state) ---
STATES = (0, 1, 2, 3, 4)
INITIAL = 0
FINAL = frozenset((2, 4))
SIGMA = ("0", "1")
DELTA = ("0",)
TRANSITIONS = (
    (0, "1", "0", 1),
    (0, "1", "00", 3),
    (1, "0", "0", 1),
    (1, "0", "00", 1),
    (1, "1", "0", 2),
    (2, "0", "0", 2),
    (3, "0", "0", 3),
    (3, "1", "0", 4),
    (4, "0", "0", 4),
    (4, "0", "00", 4),
)


def ast_self_audit(path):
    """Forbid floats, div, floordiv, mod, pow, shifts, bitwise ops, non-stdlib imports."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = frozenset(("ast", "sys"))
    forbidden_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden numeric constant: " + repr(node.value))
        if isinstance(node, forbidden_ops):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden from-import: " + repr(node.module))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow", "divmod", "eval", "exec"):
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count


def transduce(word):
    """Exact output set T(word) via state-output set propagation."""
    current = set()
    current.add((INITIAL, ""))
    for ch in word:
        nxt = set()
        for st, out in current:
            for src, sym, label, dst in TRANSITIONS:
                if src == st and sym == ch:
                    nxt.add((dst, out + label))
        current = nxt
        if not current:
            break
    result = set()
    for st, out in current:
        if st in FINAL:
            result.add(out)
    return result


def transduce_paths(word):
    """All accepting paths and their outputs on word."""
    paths = [(INITIAL, "", ())]
    for ch in word:
        nxt = []
        for st, out, hist in paths:
            for idx, (src, sym, label, dst) in enumerate(TRANSITIONS):
                if src == st and sym == ch:
                    nxt.append((dst, out + label, hist + (idx,)))
        paths = nxt
    return [(out, hist) for st, out, hist in paths if st in FINAL]


def parse_10m10n(word):
    """If word is in 1 0* 1 0*, return (m, n); else return None."""
    if not word or word[0] != "1":
        return None
    pos = 1
    length = len(word)
    while pos < length and word[pos] == "0":
        pos = pos + 1
    if pos == length or word[pos] != "1":
        return None
    m = pos - 1
    pos = pos + 1
    while pos < length and word[pos] == "0":
        pos = pos + 1
    if pos != length:
        return None
    n = length - m - 2
    return (m, n)


def expected_outputs(m, n):
    """Expected output set {0^k : A <= k <= A + max(m, n+1)} with A = m + n + 2."""
    a = m + n + 2
    hi = m
    if n + 1 > hi:
        hi = n + 1
    out = set()
    k = a
    limit = a + hi
    while k <= limit:
        out.add("0" * k)
        k = k + 1
    return out


def check_structural():
    assert len(STATES) == 5
    assert len(TRANSITIONS) == 10
    assert INITIAL not in FINAL
    seen_p_a_y = set()
    labels = set()
    for src, sym, label, dst in TRANSITIONS:
        assert src in STATES and dst in STATES
        assert sym in SIGMA
        assert len(label) >= 1
        for c in label:
            assert c in DELTA
        key = (src, sym, label)
        assert key not in seen_p_a_y, "duplicate (state, input, output): " + repr(key)
        seen_p_a_y.add(key)
        labels.add(label)
    # Output labels are {"0", "00"}, which fail code condition: "0"+"0" == "00"
    assert labels == frozenset(("0", "00"))
    assert "0" + "0" == "00"
    # Accessibility from INITIAL
    acc = set((INITIAL,))
    changed = True
    while changed:
        changed = False
        for src, sym, label, dst in TRANSITIONS:
            if src in acc and dst not in acc:
                acc.add(dst)
                changed = True
    assert acc == frozenset(STATES)
    # Co-accessibility to FINAL
    coacc = set(FINAL)
    changed = True
    while changed:
        changed = False
        for src, sym, label, dst in TRANSITIONS:
            if dst in coacc and src not in coacc:
                coacc.add(src)
                changed = True
    assert coacc == frozenset(STATES)
    # Empty word
    assert transduce("") == set()
    # Explicit cross-branch collision on "101" (output "0000")
    p101 = transduce_paths("101")
    coll_101 = [hist for out, hist in p101 if out == "0000"]
    assert len(coll_101) == 2
    assert coll_101[0] != coll_101[1]
    # Explicit intra-branch collision on "1001" (output "00000")
    p1001 = transduce_paths("1001")
    coll_1001 = [hist for out, hist in p1001 if out == "00000"]
    assert len(coll_1001) >= 2
    assert coll_1001[0] != coll_1001[1]


def check_all_words_up_to(max_len):
    total = 0
    layer = [""]
    length = 0
    while length <= max_len:
        for w in layer:
            total = total + 1
            got = transduce(w)
            parsed = parse_10m10n(w)
            if parsed is None:
                assert got == set(), "unexpected output on " + repr(w)
            else:
                m, n = parsed
                exp = expected_outputs(m, n)
                assert got == exp, "mismatch on " + repr(w)
                hi = m if m >= n + 1 else n + 1
                assert len(got) == hi + 1
        if length < max_len:
            nxt = []
            for w in layer:
                nxt.append(w + "0")
                nxt.append(w + "1")
            layer = nxt
        length = length + 1
    assert total == 8191
    return total


def build_hankel(n):
    rows = []
    i = 1
    while i <= n:
        row = []
        j = 1
        while j <= n:
            val = i if i >= j else j
            row.append(val + 1)
            j = j + 1
        rows.append(row)
        i = i + 1
    return rows


def row_reduce_det(mat):
    """Exact division-free determinant via R_i <- R_i - R_{i+1} for i=0..n-2."""
    n = len(mat)
    work = [list(r) for r in mat]
    i = 0
    while i < n - 1:
        j = 0
        while j < n:
            work[i][j] = work[i][j] - work[i + 1][j]
            j = j + 1
        i = i + 1
    # Verify lower triangular with -1 on first n-1 diagonal entries and n+1 at (n-1,n-1)
    det = 1
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            assert work[i][j] == 0
            j = j + 1
        if i < n - 1:
            assert work[i][i] == -1
        else:
            assert work[i][i] == n + 1
        det = det * work[i][i]
        i = i + 1
    return det


def leibniz_det(mat):
    """Exact determinant by permutation expansion (pure addition/subtraction/mul)."""
    n = len(mat)
    used = [False] * n
    perm = [0] * n
    acc = [0]

    def dfs(pos, sign):
        if pos == n:
            prod = sign
            idx = 0
            while idx < n:
                prod = prod * mat[idx][perm[idx]]
                idx = idx + 1
            acc[0] = acc[0] + prod
            return
        col = 0
        while col < n:
            if not used[col]:
                inv = 0
                prev = 0
                while prev < pos:
                    if perm[prev] > col:
                        inv = inv + 1
                    prev = prev + 1
                used[col] = True
                perm[pos] = col
                step_sign = sign
                t = 0
                while t < inv:
                    step_sign = -step_sign
                    t = t + 1
                dfs(pos + 1, step_sign)
                used[col] = False
            col = col + 1

    dfs(0, 1)
    return acc[0]


def neg_one_pow(e):
    val = 1
    t = 0
    while t < e:
        val = -val
        t = t + 1
    return val


def check_hankel():
    n = 1
    while n <= 25:
        h = build_hankel(n)
        d = row_reduce_det(h)
        exp = neg_one_pow(n - 1) * (n + 1)
        assert d == exp and d != 0
        if n <= 7:
            ld = leibniz_det(h)
            assert ld == d
        n = n + 1
    # Confirm Hankel entries match f(x_i y_j) for x_i = 1 0^i, y_j = 1 0^(j-1)
    h6 = build_hankel(6)
    i = 1
    while i <= 6:
        j = 1
        while j <= 6:
            w = "1" + ("0" * i) + "1" + ("0" * (j - 1))
            assert len(transduce(w)) == h6[i - 1][j - 1]
            j = j + 1
        i = i + 1


def is_multiple(x, p):
    """Return True iff p divides x (x >= 0, p >= 2), without div or mod."""
    s = 0
    while s < x:
        s = s + p
    return s == x


def check_char_p():
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    for p in primes:
        r = 0
        while r <= 20:
            n1 = r + 1
            n2 = r + 2
            chosen = n2 if is_multiple(n1 + 1, p) else n1
            assert chosen >= r + 1
            assert not is_multiple(chosen + 1, p)
            r = r + 1


def int_pow(base, exp):
    res = 1
    t = 0
    while t < exp:
        res = res * base
        t = t + 1
    return res


def eval_base_k(word, k):
    val = 0
    for ch in word:
        digit = ord(ch) - ord("0")
        assert 0 <= digit < k
        val = val * k + digit
    return val


def check_base_k_kernel():
    for k in (2, 3, 4, 5):
        i = 1
        while i <= 6:
            j = 1
            while j <= 6:
                e_val = int_pow(k, j)
                c_val = int_pow(k, j - 1)
                n_arg = int_pow(k, i)
                assert 0 < c_val < e_val
                target_int = e_val * n_arg + c_val
                word = "1" + ("0" * i) + "1" + ("0" * (j - 1))
                assert word[0] != "0"
                assert eval_base_k(word, k) == target_int
                got_card = len(transduce(word))
                exp_card = (i if i >= j else j) + 1
                assert got_card == exp_card
                j = j + 1
            i = i + 1


def main():
    ast_nodes = ast_self_audit(__file__)
    check_structural()
    words_checked = check_all_words_up_to(12)
    check_hankel()
    check_char_p()
    check_base_k_kernel()
    print(
        "ALL_CHECKS_PASSED"
        + " AST_NODES="
        + str(ast_nodes)
        + " WORDS="
        + str(words_checked)
        + " HANKEL_MAX_N=25"
        + " LEIBNIZ_MAX_N=7"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
