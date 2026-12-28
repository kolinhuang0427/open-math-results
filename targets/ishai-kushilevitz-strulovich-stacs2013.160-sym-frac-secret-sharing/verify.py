"""Exact pure-integer verification for the refutation of ideal fractional secret sharing
for symmetric access structures (IKS STACS 2013, LIPIcs 20:160-171, Defs 8-9, Sec 5 p. 171).

Imports only ast and sys; uses strictly integer +, -, * arithmetic (no floats, division,
modulo, exponentiation, bitwise, or shift operations).
"""
import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
                               ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd)):
            raise AssertionError("forbidden arithmetic/bitwise op: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("pow", "divmod", "round", "eval", "exec", "compile", "__import__", "float", "complex"):
                raise AssertionError("forbidden call: " + node.func.id)
            if node.func.id == "open":
                open_calls += 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert open_calls == 1, open_calls


def wrap(val, mod):
    while val >= mod:
        val = val - mod
    while val < 0:
        val = val + mod
    return val


def check_uniform_exact(secret_counts, expected_size):
    nonzero = [c for c in secret_counts if c > 0]
    assert len(nonzero) == expected_size, (len(nonzero), expected_size)
    first = nonzero[0]
    for c in nonzero:
        assert c == first, (nonzero, expected_size)


def verify_k1_tight_scheme(n, r):
    """Verify exact (n, r) construction at k=1: |S| = r+1, N = r, |S_i| = r*(r+1)."""
    S_size = r + 1
    N = r
    # Enumerate all (z, j, a_0..a_{n-2}) with equal weight 1
    outcomes = []
    tuples_a = [()]
    for _ in range(n - 1):
        nxt = []
        for t in tuples_a:
            for a in range(r):
                nxt.append(t + (a,))
        tuples_a = nxt

    for z in range(S_size):
        block = [x for x in range(S_size) if x != z]
        for j in range(r):
            s = block[j]
            for prefix in tuples_a:
                total = 0
                for a in prefix:
                    total = total + a
                last = wrap(j - total, r)
                shares = tuple((z, a) for a in prefix) + ((z, last),)
                outcomes.append((s, shares))

    # Share domain check: each party sees pairs in {0..r} x {0..r-1}
    for i in range(n):
        dom = set(sh[i] for _, sh in outcomes)
        assert len(dom) == r * S_size

    # Check every subset Q of {0..n-1}
    all_masks = 1
    for _ in range(n):
        all_masks = all_masks * 2
    for mask in range(all_masks):
        q_idx = []
        tmp = mask
        for i in range(n):
            bit = 0
            half = 0
            while half + half + 1 < tmp:
                half = half + 1
            if half + half == tmp:
                bit = 0
            else:
                bit = 1
            if bit == 1:
                q_idx.append(i)
            tmp = half
        q_len = len(q_idx)
        if q_len == 0:
            expected = S_size
        elif q_len == n:
            expected = 1
        else:
            expected = N
        buckets = {}
        for s, sh in outcomes:
            key = tuple(sh[i] for i in q_idx)
            if key not in buckets:
                buckets[key] = [0] * S_size
            buckets[key][s] = buckets[key][s] + 1
        for key in buckets:
            check_uniform_exact(buckets[key], expected)


def verify_r2_k2_n3_tight():
    """Verify exact tightness at n=3, r=2, k=2: |S|=5, N=3, b=4, |S_i|=12=2|S|+2."""
    S_size = 5
    N = 3
    blocks = [
        ((0, 1, 2), 2),
        ((0, 3, 4), 1),
        ((1, 3, 4), 1),
        ((2, 3, 4), 1),
    ]
    # Build weighted outcomes (s, (s0, s1, s2), weight)
    outcomes = []
    for b_idx in range(4):
        blk, wt = blocks[b_idx]
        for j in range(3):
            s = blk[j]
            for a0 in range(3):
                for a1 in range(3):
                    a2 = wrap(j - a0 - a1, 3)
                    outcomes.append((s, ((b_idx, a0), (b_idx, a1), (b_idx, a2)), wt))
    # Verify share domain sizes are exactly 12 = 2 * 5 + 2
    for i in range(3):
        dom = set(sh[i] for _, sh, _ in outcomes)
        assert len(dom) == 12
    # Check all 8 coalitions Q
    for b0 in (0, 1):
        for b1 in (0, 1):
            for b2 in (0, 1):
                q_idx = [i for i, b in enumerate((b0, b1, b2)) if b == 1]
                q_len = len(q_idx)
                if q_len == 0:
                    expected = 5
                elif q_len == 3:
                    expected = 1
                else:
                    expected = 3
                buckets = {}
                for s, sh, wt in outcomes:
                    key = tuple(sh[i] for i in q_idx)
                    if key not in buckets:
                        buckets[key] = [0] * S_size
                    buckets[key][s] = buckets[key][s] + wt
                for key in buckets:
                    check_uniform_exact(buckets[key], expected)


def verify_proof_inequalities():
    for r in range(2, 7):
        for k in range(1, 51):
            S = r * k + 1
            N = (r - 1) * k + 1
            assert 2 <= N and N < S
            # (2) p_B <= k / S, and (r-1)*k < N so d(x) >= r
            assert (r - 1) * k < N
            assert r * k >= N
            # (3) exact identity for (r+1)*N vs r*S
            assert (r + 1) * N == r * S + (1 - k)
            if k == 1:
                assert (r + 1) * N == r * S
            else:
                assert (r + 1) * N < r * S
                # (r+2)*N = r*S + (r-2)*k + 2 > r*S
                assert (r + 2) * N == r * S + (r - 2) * k + 2
                assert (r + 2) * N > r * S
            # Verify |S_i| >= r*S always and ceil(log2) strictly increases
            lb = (r + 1) * N if k == 1 else (r + 2) * N
            assert lb >= r * S
            if r == 2:
                assert lb >= 2 * S


def verify_no_3block_cover_r2_k2():
    """Confirm at r=2, k=2 (|S|=5, N=3), every triple of 3-subsets leaves some element in <=1 block."""
    subs = []
    for a in range(5):
        for b in range(a + 1, 5):
            for c in range(b + 1, 5):
                subs.append((a, b, c))
    assert len(subs) == 10
    triples_checked = 0
    for i in range(10):
        for j in range(i + 1, 10):
            for k in range(j + 1, 10):
                deg = [0, 0, 0, 0, 0]
                for x in subs[i]:
                    deg[x] = deg[x] + 1
                for x in subs[j]:
                    deg[x] = deg[x] + 1
                for x in subs[k]:
                    deg[x] = deg[x] + 1
                min_deg = min(deg)
                assert min_deg <= 1
                triples_checked = triples_checked + 1
    assert triples_checked == 120


def main():
    ast_self_audit(sys.argv[0])
    verify_proof_inequalities()
    for n, r in ((3, 2), (3, 3), (3, 4), (4, 2)):
        verify_k1_tight_scheme(n, r)
    verify_r2_k2_n3_tight()
    verify_no_3block_cover_r2_k2()
    print(
        "AST_SELF_AUDIT=PASS | INEQ_R2_TO_6_K1_TO_50=PASS | "
        "K1_TIGHT=[(3,2),(3,3),(3,4),(4,2)] | K2_TIGHT_3_2_NONUNIF=12 | "
        "NO_3BLK_R2K2=120 | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
