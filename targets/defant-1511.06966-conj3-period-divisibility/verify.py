"""Exact pure-stdlib verifier for targets/defant-1511.06966-conj3-period-divisibility/.

Verifies:
  1. AST self-audit: pure stdlib only (ast, sys), zero float/complex/ast.Div/ast.Pow/pow.
  2. Example 1 from 1511.06966v4 (L91): F_{2,4}(1,0,1,1) == (0,1,1,0).
  3. Exact 1-step and (n-1)-step F_2 formulas from Proof Step 2 for all n = 3..40,
     delta in {0, 1}, all basis vectors e_j and 0, confirming Mtilde^{2(n-1)} == I mod 2.
  4. Exact modular lift Mtilde^{m(n-1)} == I mod m and M^{m(n-1)} == I mod m for all
     n = 3..20 and m in {2, 4, 8, 16, 32, 64}.
  5. Direct sequential-update (matrix-free) exhaustive orbit verification for
     (m, n) in {(2,3..8), (4,3..5), (8,3)} confirming every orbit period r divides m(n-1),
     plus direct verification of G_{2,3}^1 having 0 fixed points (scope note check).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"Disallowed import-from: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("Disallowed ast.Div")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Disallowed ast.Pow")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError(f"Disallowed constant type: {tname}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("pow", "eval", "exec"):
                raise AssertionError(f"Disallowed call: {node.func.id}")
        elif isinstance(node, ast.Name):
            if node.id in ("float", "complex"):
                raise AssertionError(f"Disallowed name: {node.id}")


def step_seq(x, m, delta):
    n = len(x)
    y = list(x)
    for i in range(n):
        prev_v = y[n - 1] if i == 0 else y[i - 1]
        next_v = y[0] if i == n - 1 else y[i + 1]
        y[i] = (delta + prev_v + y[i] + next_v) % m
    return tuple(y)


def build_Mtilde_mod(n, m):
    cols = []
    for j in range(n):
        x = [0] * n
        x[j] = 1
        y = step_seq(x, m, 0)
        cols.append(y)
    c = step_seq([0] * n, m, 1)
    Mt = [[0] * (n + 1) for _ in range(n + 1)]
    for r in range(n):
        for col in range(n):
            Mt[r][col] = cols[col][r]
        Mt[r][n] = c[r]
    Mt[n][n] = 1
    return Mt


def mat_mul_mod(A, B, m):
    d = len(A)
    out = [[0] * d for _ in range(d)]
    for i in range(d):
        ai = A[i]
        oi = out[i]
        for k in range(d):
            aik = ai[k]
            if aik:
                bk = B[k]
                for j in range(d):
                    oi[j] = (oi[j] + aik * bk[j]) % m
    return out


def mat_pow_mod(A, e, m):
    d = len(A)
    R = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
    B = [[x % m for x in r] for r in A]
    while e:
        if e & 1:
            R = mat_mul_mod(R, B, m)
        B = mat_mul_mod(B, B, m)
        e >>= 1
    return R


def identity(d):
    return [[1 if i == j else 0 for j in range(d)] for i in range(d)]


def verify_example1():
    res = step_seq((1, 0, 1, 1), 2, 0)
    assert res == (0, 1, 1, 0), f"Example 1 mismatch: {res}"
    # Verify scope-note sanity: G_{2,3}^1 has no fixed points
    fps = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                if step_seq((a, b, c), 2, 1) == (a, b, c):
                    fps += 1
    assert fps == 0, f"Expected 0 fixed points for G_{{2,3}}^1, got {fps}"
    print("Example 1 F_{2,4}(1,0,1,1)=(0,1,1,0) & |Per_1(G_{2,3}^1)|=0: PASS")


def verify_f2_closed_forms():
    for n in range(3, 41):
        for delta in (0, 1):
            # Test 0 and all n basis vectors (spans all affine combinations over F_2)
            for j in range(n + 1):
                x = [0] * n
                if j < n:
                    x[j] = 1
                x = tuple(x)
                s0 = (x[0] + x[n - 1]) & 1
                # 1-step check
                y = step_seq(x, 2, delta)
                for k in range(n - 2):
                    exp = (x[k + 1] + s0 + (k + 1) * delta) & 1
                    assert y[k] == exp, f"1-step fail n={n}, d={delta}, j={j}, k={k}"
                assert y[n - 2] == ((x[0] + (n - 1) * delta) & 1)
                assert y[n - 1] == ((x[1] + (n - 1) * delta) & 1)
                assert ((y[0] + y[n - 1]) & 1) == ((s0 + n * delta) & 1)
                # (n-1)-step check
                cur = x
                for _ in range(n - 1):
                    cur = step_seq(cur, 2, delta)
                rem = n & 3
                for k in range(n):
                    if rem == 0:
                        exp = x[k]
                    elif rem == 2:
                        exp = (x[k] + delta) & 1
                    else:
                        exp = (x[k] + s0 + (k & 1) * delta) & 1
                    assert cur[k] == exp, f"(n-1)-step fail n={n}, d={delta}, j={j}, k={k}"
                # 2(n-1)-step check
                for _ in range(n - 1):
                    cur = step_seq(cur, 2, delta)
                assert cur == x, f"2(n-1)-step fail n={n}, d={delta}, j={j}"
    print("F_2 1-step, (n-1)-step, and 2(n-1)-step closed forms verified for n=3..40: PASS")


def verify_modular_lift():
    for n in range(3, 21):
        eye = identity(n + 1)
        for m in (2, 4, 8, 16, 32, 64):
            Mt = build_Mtilde_mod(n, m)
            exp = m * (n - 1)
            res = mat_pow_mod(Mt, exp, m)
            assert res == eye, f"Lift fail n={n}, m={m}"
        # Also verify the exact squaring step directly: B_{k+1} = (I + 2^k B_k)^2 mod 2^{k+1}
        Mt64 = build_Mtilde_mod(n, 64)
        cur = mat_pow_mod(Mt64, 2 * (n - 1), 64)
        for k in range(1, 6):
            modk = 1 << k
            for r in range(n + 1):
                for c in range(n + 1):
                    assert (cur[r][c] % modk) == (1 if r == c else 0)
            cur = mat_mul_mod(cur, cur, 64)
        assert cur == eye
    print("Modular lift Mtilde^{m(n-1)} == I mod m verified for n=3..20, m in {2,4,8,16,32,64}: PASS")


def verify_exhaustive_orbits():
    cases = [(2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (4, 3), (4, 4), (4, 5), (8, 3)]
    for m, n in cases:
        total = 1
        for _ in range(n):
            total *= m
        target = m * (n - 1)
        for delta, name in ((0, "F"), (1, "G")):
            seen = bytearray(total)
            periods = set()
            for idx in range(total):
                if seen[idx]:
                    continue
                cur = idx
                L = 0
                while not seen[cur]:
                    seen[cur] = 1
                    tmp = cur
                    x = [0] * n
                    for i in range(n):
                        x[i] = tmp % m
                        tmp //= m
                    y = step_seq(x, m, delta)
                    nxt = 0
                    for i in range(n - 1, -1, -1):
                        nxt = nxt * m + y[i]
                    cur = nxt
                    L += 1
                assert cur == idx, f"Not a bijection at {name}_{{{m},{n}}}"
                assert (target % L) == 0, f"Period {L} does not divide {target} in {name}_{{{m},{n}}}"
                periods.add(L)
            print(f"  {name}_{{{m},{n}}} (states={total}, m(n-1)={target}): periods={sorted(periods)} all divide {target}")


def main():
    ast_self_audit(__file__)
    print("AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow/pow)")
    verify_example1()
    verify_f2_closed_forms()
    verify_modular_lift()
    verify_exhaustive_orbits()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
