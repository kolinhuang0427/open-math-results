import ast
import itertools
import math
import random
from pathlib import Path

SIGMA = ("X", "Y", "R", "f", "L", "M", "a", "A", "b", "B")
MARKERS = frozenset(("R", "f", "L", "M"))
A_SYMS = frozenset(("a", "A"))
DELIMS = frozenset(("X", "Y"))

RULES = (
    ("RA", "AR"),
    ("Ra", "Af"),
    ("fa", "af"),
    ("fB", "Bf"),
    ("fb", "BL"),
    ("fY", "BMY"),
    ("aL", "La"),
    ("BL", "LB"),
    ("AL", "LA"),
    ("XL", "XR"),
    ("AM", "Ma"),
    ("aM", "Ma"),
    ("BM", "Mb"),
    ("bM", "Mb"),
    ("XM", "XR"),
)

assert len(RULES) == 15
assert len(SIGMA) == 10


def all_steps(w):
    out = []
    for ridx, (lhs, rhs) in enumerate(RULES):
        ll = len(lhs)
        pos = 0
        while True:
            idx = w.find(lhs, pos)
            if idx == -1:
                break
            out.append((ridx, idx, w[:idx] + rhs + w[idx + ll :]))
            pos = idx + 1
    return out


def verify_key_derivations():
    total_pairs = 0
    max_n = 10
    for n in range(1, max_n + 1):
        full_steps = 0
        cur = "X" + "R" + ("a" * n) + "Y"
        for m in range(0, n):
            start = "X" + "R" + ("a" * n) + ("b" * m) + "Y"
            target = "X" + "R" + ("a" * n) + ("b" * (m + 1)) + "Y"
            assert cur == start
            steps = 0
            while cur != target:
                nxts = all_steps(cur)
                assert len(nxts) == 1, (n, m, steps, cur, nxts)
                _, _, cur = nxts[0]
                steps += 1
                assert steps <= 95 * (len(start) ** 3)
            expected = (m + 1) * (2 * n + m + 3)
            assert steps == expected, (n, m, steps, expected)
            full_steps += steps
            total_pairs += 1
        # Verify exact cubic closed form: 6 * full_steps == n * (n + 1) * (8 * n + 7)
        assert 6 * full_steps == n * (n + 1) * (8 * n + 7), (n, full_steps)
        # Continue from XRa^n b^n Y to verify it halts at XA^n R B^n Y
        nf = "X" + ("A" * n) + "R" + ("B" * n) + "Y"
        extra = 0
        while cur != nf:
            nxts = all_steps(cur)
            assert len(nxts) == 1, (n, cur, nxts)
            _, _, cur = nxts[0]
            extra += 1
        assert all_steps(cur) == []
        total_len = n + 3
        assert full_steps + extra <= 95 * (total_len ** 3)
    return total_pairs, max_n


def verify_exhaustive_short():
    memo = {}
    visiting = set()

    def max_len(w):
        if w in memo:
            return memo[w]
        assert w not in visiting, ("cycle", w)
        visiting.add(w)
        best = 0
        for _, _, nxt in all_steps(w):
            cand = 1 + max_len(nxt)
            if cand > best:
                best = cand
        visiting.remove(w)
        memo[w] = best
        return best

    by_len = {}
    total = 0
    for N in range(1, 5):
        mx = 0
        for tup in itertools.product(SIGMA, repeat=N):
            w = "".join(tup)
            val = max_len(w)
            assert val <= 95 * (N ** 3), (N, w, val)
            if val > mx:
                mx = val
            total += 1
        by_len[N] = mx
    return total, by_len


def split_chunks(w):
    chunks = []
    n = len(w)
    i = 0
    while i < n:
        if w[i] in DELIMS:
            i += 1
            continue
        d_left = w[i - 1] if i > 0 and w[i - 1] in DELIMS else ""
        j = i
        while j < n and w[j] not in DELIMS:
            j += 1
        d_right = w[j] if j < n and w[j] in DELIMS else ""
        chunks.append((d_left, w[i:j], d_right))
        i = j
    return chunks


def count_in(s, symset):
    c = 0
    for ch in s:
        if ch in symset:
            c += 1
    return c


def trace_chunk_invariants(d_left, u0, d_right, rng):
    L = len(u0)
    if L == 0:
        assert all_steps(d_left + d_right) == []
        return 0
    K0 = count_in(u0, MARKERS)
    A0 = count_in(u0, A_SYMS)
    w = d_left + u0 + d_right
    steps = 0
    fY_count = 0
    r15_count = 0
    max_u = L
    # Track marker 1 epoch b-count between m1 and m2 (or d_right)
    in_m1_epoch = False
    prev_b_between = None
    while True:
        nxts = all_steps(w)
        if not nxts:
            break
        ridx, pos, nxt = rng.choice(nxts)
        # Check invariants before/after step
        interior = nxt[len(d_left) : len(nxt) - len(d_right)]
        assert count_in(interior, MARKERS) == K0
        assert count_in(interior, A_SYMS) == A0
        if len(interior) > max_u:
            max_u = len(interior)
        # Check m1 is the marker firing if pos matches first marker position
        m_positions = [idx for idx, ch in enumerate(w) if ch in MARKERS]
        assert len(m_positions) == K0
        m1_pos = m_positions[0]
        m2_pos = m_positions[1] if K0 >= 2 else (len(w) - len(d_right))
        # Determine if this rule acted on m1
        lhs = RULES[ridx][0]
        acts_on_m1 = (pos <= m1_pos < pos + len(lhs))
        if ridx == 5:  # fY -> BMY
            fY_count += 1
            if acts_on_m1:
                in_m1_epoch = False
                prev_b_between = None
        if ridx == 14:  # XM -> XR
            r15_count += 1
            assert acts_on_m1
            in_m1_epoch = True
            prev_b_between = None
        # Track b count strictly between m1 and m2 (or d_right) during any m1 {R,f,L} epoch
        nm_positions = [idx for idx, ch in enumerate(nxt) if ch in MARKERS]
        nm1_pos = nm_positions[0]
        nm2_pos = nm_positions[1] if K0 >= 2 else (len(nxt) - len(d_right))
        nm1_ch = nxt[nm1_pos]
        if nm1_ch in ("R", "f", "L") and not (ridx == 5 and acts_on_m1):
            cur_b = 0
            for idx in range(nm1_pos + 1, nm2_pos):
                if nxt[idx] == "b":
                    cur_b += 1
            if in_m1_epoch and prev_b_between is not None:
                if ridx == 4 and acts_on_m1:
                    assert cur_b == prev_b_between - 1
                else:
                    assert cur_b <= prev_b_between, (w, nxt, ridx, cur_b, prev_b_between)
            in_m1_epoch = True
            prev_b_between = cur_b
        else:
            in_m1_epoch = False
            prev_b_between = None
        w = nxt
        steps += 1
        assert steps <= 95 * (L ** 3), (d_left, u0, d_right, steps)
    assert fY_count <= A0 + 1
    if K0 == 0 or d_right == "":
        assert fY_count == 0
    if K0 >= 2 or d_left == "":
        assert fY_count <= 1
    assert r15_count <= fY_count + 1
    assert max_u <= 2 * L + 1
    assert steps <= 95 * (L ** 3)
    return steps


def verify_adversarial_and_random():
    rng = random.Random(2010357)
    adversarial = [
        "XRaabaaY",
        "XRaaBaY",
        "XRaabMY",
        "XRRaaY",
        "XRaRaY",
        "XRaaaaabbaaaY",
        "XRRRaaaaaY",
        "XRAAAABBBfY",
        "XRaMbY",
        "XLMabY",
        "XfbMbY",
        "XRaaMbY",
        "XRaBBMabY",
        "XLaaBbMfY",
        "XMMaaBBfY",
        "XRaaMfbbY",
        "XRaabYY",
        "XXRaabYXRaabY",
        "RaabY",
        "XRaab",
        "XfY",
        "XMY",
        "XLY",
        "XRY",
    ]
    adv_steps = {}
    for w in adversarial:
        tot = 0
        for d_left, u0, d_right in split_chunks(w):
            tot += trace_chunk_invariants(d_left, u0, d_right, rng)
        assert tot <= 95 * (len(w) ** 3)
        adv_steps[w] = tot

    rand_count = 2000
    max_rand_steps = 0
    for _ in range(rand_count):
        L = rng.randint(5, 12)
        d_left = rng.choice(("", "X"))
        d_right = rng.choice(("", "Y"))
        u0 = "".join(rng.choice(SIGMA[2:]) for _ in range(L))
        # Repeat 2 nondeterministic choices per random chunk when branching occurs
        for _trial in range(2):
            s = trace_chunk_invariants(d_left, u0, d_right, rng)
            if s > max_rand_steps:
                max_rand_steps = s

    # Also test multi-chunk strings with internal X and Y delimiters
    multi_count = 300
    for _ in range(multi_count):
        N = rng.randint(6, 16)
        w = "".join(rng.choice(SIGMA) for _ in range(N))
        tot = 0
        for d_left, u0, d_right in split_chunks(w):
            tot += trace_chunk_invariants(d_left, u0, d_right, rng)
        assert tot <= 95 * (N ** 3)

    return len(adversarial), adv_steps["XRaaaaabbaaaY"], rand_count, max_rand_steps, multi_count


def mat_mul(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        row = A[i]
        for k in range(n):
            rik = row[k]
            if rik == 0:
                continue
            brow = B[k]
            crow = C[i]
            for j in range(n):
                crow[j] += rik * brow[j]
    return C


def mat_pow(A, e):
    n = len(A)
    res = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    base = [list(row) for row in A]
    while e > 0:
        if e & 1:
            res = mat_mul(res, base)
        e >>= 1
        if e > 0:
            base = mat_mul(base, base)
    return res


def mat_le(A, B):
    n = len(A)
    for i in range(n):
        for j in range(n):
            if A[i][j] > B[i][j]:
                return False
    return True


def verify_walk_pumping_lemma():
    # Concrete polynomially bounded matrix B (m = 10) with:
    # - self-loop of weight 1 at state 0 (representing state 1 of mu(b))
    # - 2-cycle {2, 3} of weight 1
    # - 3-cycle {5, 6, 7} of weight 1
    # - transient edges of weight > 1 (e.g., 3, 5, 7) between SCCs
    # - self-loop of weight 1 at state 9 (representing state d+1 of mu(b))
    # p = lcm(1, 2, 3, 1) = 6; check B^m <= B^{m+p} and B^k <= B^{k+p} for all k >= m
    m = 10
    B = [[0] * m for _ in range(m)]
    edges = [
        (0, 0, 1),
        (0, 1, 5),
        (1, 2, 3),
        (2, 3, 1),
        (3, 2, 1),
        (3, 4, 7),
        (4, 5, 4),
        (5, 6, 1),
        (6, 7, 1),
        (7, 5, 1),
        (7, 8, 2),
        (8, 9, 9),
        (9, 9, 1),
        (1, 4, 6),
        (0, 8, 3),
        (4, 8, 2),
    ]
    for u, v, w in edges:
        B[u][v] = w
    p = math.lcm(1, 2, 3)
    assert p == 6
    # Verify exact matrix inequality B^m <= B^{m+p} (and for m..m+6)
    for k in range(m, m + 7):
        Bk = mat_pow(B, k)
        Bkp = mat_pow(B, k + p)
        assert mat_le(Bk, Bkp), (k, p)
    # Also verify B^m is NOT <= B^{m+1} (period p=6 is genuinely needed!)
    assert not mat_le(mat_pow(B, m), mat_pow(B, m + 1))
    # Check an incompatible example: no positive vectors l_vec, r_vec can make
    # l_vec^T B^m r_vec > l_vec^T B^{m+p} r_vec.
    l_vec = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    r_vec = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    Bm = mat_pow(B, m)
    Bmp = mat_pow(B, m + p)
    lhs = sum(l_vec[i] * Bm[i][j] * r_vec[j] for i in range(m) for j in range(m))
    rhs = sum(l_vec[i] * Bmp[i][j] * r_vec[j] for i in range(m) for j in range(m))
    assert lhs <= rhs
    return m, p, lhs, rhs


def audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats.append(node.value)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            float_calls.append(node.lineno)
    assert not floats and not divs and not float_calls, (floats, divs, float_calls)
    return "clean"


def main():
    pairs, max_n = verify_key_derivations()
    ex_total, ex_by_len = verify_exhaustive_short()
    adv_n, adv_example, rand_n, rand_max, multi_n = verify_adversarial_and_random()
    m, p, lhs, rhs = verify_walk_pumping_lemma()
    ast_status = audit_ast()
    print(
        f"PASS key_deriv_pairs={pairs} max_n={max_n} "
        f"exhaustive_words={ex_total} max_by_len={ex_by_len} "
        f"adv={adv_n} XRaaaaabbaaaY={adv_example} "
        f"rand_chunks={rand_n} rand_max_steps={rand_max} multi_words={multi_n} "
        f"pumping_m={m} pumping_p={p} pumping_lhs={lhs} pumping_rhs={rhs} "
        f"ast={ast_status}"
    )


if __name__ == "__main__":
    main()
