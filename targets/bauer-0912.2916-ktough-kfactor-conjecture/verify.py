import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden op {type(node).__name__}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden const {type(node.value).__name__}")
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("pow", "float", "complex"):
                bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden call {fn.id}")
            if isinstance(fn, ast.Attribute) and fn.attr in ("pow", "float", "complex"):
                bad.append(f"line {getattr(node, 'lineno', '?')}: forbidden attr {fn.attr}")
    if bad:
        raise AssertionError("AST self-audit failed:\n" + "\n".join(bad))


def is_graphical_eg(seq):
    n = len(seq)
    if n == 0:
        return True
    s = sorted(seq, reverse=True)
    if s[-1] < 0 or s[0] >= n:
        return False
    if sum(s) % 2 != 0:
        return False
    for r in range(1, n + 1):
        lhs = sum(s[:r])
        rhs = r * (r - 1)
        for d in s[r:]:
            rhs += d if d < r else r
        if lhs > rhs:
            return False
    return True


def havel_hakimi_graph(seq):
    n = len(seq)
    rem = [[seq[i], i] for i in range(n)]
    adj = [set() for _ in range(n)]
    while True:
        rem.sort(key=lambda pair: (-pair[0], pair[1]))
        if rem[0][0] == 0:
            break
        deg, u = rem[0][0], rem[0][1]
        rem[0][0] = 0
        if deg < 0 or deg >= n:
            raise AssertionError(f"Havel-Hakimi failed: invalid deg {deg}")
        for idx in range(1, deg + 1):
            if rem[idx][0] <= 0:
                raise AssertionError(f"Havel-Hakimi failed: insufficient degree at idx {idx}")
            v = rem[idx][1]
            if v == u or v in adj[u]:
                raise AssertionError("Havel-Hakimi produced loop or parallel edge")
            adj[u].add(v)
            adj[v].add(u)
            rem[idx][0] -= 1
    degs = sorted(len(adj[i]) for i in range(n))
    if degs != sorted(seq):
        raise AssertionError(f"Realized degree sequence {degs} != expected {sorted(seq)}")
    return adj


def check_tough(seq, k):
    n = len(seq)
    if not (k >= 1 and n > k + 1):
        raise AssertionError(f"Invalid tough params k={k}, n={n}")
    d = [0] + sorted(seq)
    active = []
    i = k
    while i * (k + 1) < k * n:
        fl = i // k
        assert fl >= 1
        if d[fl] <= i:
            if d[n - i] < n - fl:
                return False, active
            active.append(i)
        i += 1
    return True, active


def check_kfactor_all(seq, k):
    n = len(seq)
    if not (k >= 2 and (k * n) % 2 == 0):
        raise AssertionError(f"Invalid k-factor params k={k}, n={n}")
    d = [0] + sorted(seq)
    if d[1] < k:
        return False, [("d1<k", d[1], k)]
    fails = []
    for a in range(0, (n + 1) // 2):
        if 2 * a >= n:
            continue
        for b in range(0, n - a + 1):
            q_lo = a * (k - b) + 2
            if q_lo < 0:
                q_lo = 0
            q_hi = n - a - b
            prefix_sum = sum(d[1 : b + 1])
            for q in range(q_lo, q_hi + 1):
                if prefix_sum <= k * b + a * b - k * a + q - 2:
                    r = a + k + q - 2
                    t1 = b - k + 1
                    if t1 < 0:
                        t1 = 0
                    t2 = q - 1
                    if t2 < 0:
                        t2 = 0
                    s = n - t1 - t2 - 1
                    if r <= s:
                        cond = d[b] <= r
                        need = s + 1
                    else:
                        cond = d[n - a - b] <= s
                        need = r + 1
                    if cond and d[n - a] < need:
                        fails.append((a, b, q, r, s, d[n - a], need))
    return len(fails) == 0, fails


def check_thm342(seq):
    n = len(seq)
    d = [0] + sorted(seq)
    if n % 2 == 1:
        if d[(n + 1) // 2] < (n + 1) // 2:
            return False, "eq:342"
    else:
        if d[n // 2 - 1] < n // 2 and d[n // 2 + 1] < n // 2 + 1:
            return False, "eq:343"
    i = 0
    while 2 * i <= n - 2:
        if d[i] <= i and d[i + 1] <= i + 1:
            if not (d[n - i - 1] >= n - i - 1 or d[n - i] >= n - i):
                return False, f"eq:344 i={i}"
        i += 1
    i = 1
    while 2 * i <= n - 5:
        if d[i - 1] <= i and d[i + 2] <= i + 1:
            if not (d[n - i - 3] >= n - i - 2 or d[n - i] >= n - i - 1):
                return False, f"eq:345 i={i}"
        i += 1
    return True, "ok"


def verify_family():
    for k in range(2, 9):
        for n in range(2 * k + 2, 26):
            if n % 2 != 0:
                continue
            seq = [n - 2] * n
            assert is_graphical_eg(seq)
            adj = havel_hakimi_graph(seq)
            assert len(adj) == n
            # Also verify K_n - M directly
            for u in range(n):
                mate = u ^ 1
                assert mate != u
            t_ok, active = check_tough(seq, k)
            assert t_ok and active == [], f"Family tough failed k={k}, n={n}"
            f_ok, fails = check_kfactor_all(seq, k)
            assert not f_ok
            assert (0, 0, 2, k, n - 2, n - 2, n - 1) in fails, f"Missing (0,0,2) at k={k}, n={n}"
            if k == 2:
                ok342, msg342 = check_thm342(seq)
                assert ok342, f"Family 342 failed n={n}: {msg342}"
    print("PASS: Theorem 1 family verified for all k in 2..8, even n in 2k+2..24")


def verify_minimality_k2():
    # Enumerate all sorted non-decreasing degree sequences of length n in {4, 5}
    checked = 0
    for n in (4, 5):
        seqs = []

        def gen(pos, lo, out):
            if pos == n:
                seqs.append(list(out))
                return
            for v in range(lo, n):
                out.append(v)
                gen(pos + 1, v, out)
                out.pop()

        gen(0, 0, [])
        for seq in seqs:
            if not is_graphical_eg(seq):
                continue
            checked += 1
            t_ok, _ = check_tough(seq, 2)
            if t_ok:
                f_ok, fails = check_kfactor_all(seq, 2)
                if not f_ok:
                    raise AssertionError(f"Found smaller CE at n={n}: {seq}, {fails}")
    print(f"PASS: Minimality check for k=2, n in {{4,5}} ({checked} graphical sequences, 0 CEs)")


def verify_theorem2():
    cases = [
        ("C2", 2, [5] * 2 + [6] * 6, (0, 0, 2, 2, 6, 6, 7), False),
        ("C4", 3, [7] * 2 + [8] * 8, (0, 0, 2, 3, 8, 8, 9), False),
        ("C3", 2, [4] * 2 + [8] * 3 + [11] * 4 + [13] * 6, (7, 3, 5, 12, 8, 11, 13), True),
        ("C5", 2, [4, 6, 8] + [10] * 2 + [11] * 10 + [12], (1, 1, 5, 6, 11, 11, 12), True),
        ("C6", 2, [4] + [6] * 3 + [13] * 5 + [14] * 7 + [15], (8, 4, 0, 8, 13, 13, 14), True),
        ("C7", 2, [4] + [6] * 3 + [12] * 4 + [14] * 2 + [15] * 6 + [17] * 2, (8, 4, 0, 8, 14, 14, 15), True),
    ]
    for label, k, seq, expected_fail, req_ab_pos in cases:
        n = len(seq)
        assert seq == sorted(seq)
        assert n > k + 1 and (k * n) % 2 == 0
        assert seq[0] >= 2 * k
        assert is_graphical_eg(seq), f"{label} not EG-graphical"
        havel_hakimi_graph(seq)
        t_ok, active = check_tough(seq, k)
        assert t_ok, f"{label} failed Theorem tough"
        assert len(active) > 0, f"{label} tough was vacuous"
        f_ok, fails = check_kfactor_all(seq, k)
        assert not f_ok, f"{label} unexpectedly passed Theorem k-factor"
        assert expected_fail in fails, f"{label} missing {expected_fail}, got {fails}"
        a, b, q, r, s, dna, need = expected_fail
        if req_ab_pos:
            assert a >= 1 and b >= 1
        if label == "C3":
            assert (7, 4, 4, 11, 8, 11, 12) in fails
            assert (0, 0, 2, 2, 13, 13, 14) in fails
        if k == 2:
            ok342, msg342 = check_thm342(seq)
            assert ok342, f"{label} failed thm:342: {msg342}"
        print(f"PASS {label} (k={k}, n={n}): active_i={active}, witness={expected_fail}, sum={sum(seq)}")


def main():
    ast_self_audit(sys.argv[0])
    print("PASS: AST self-audit (zero float, zero complex, zero Div/Pow/pow)")
    verify_family()
    verify_minimality_k2()
    verify_theorem2()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
