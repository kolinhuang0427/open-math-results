"""Pure-exact, zero-float verifier for gamel-1305.3642-simple-periodic-toffoli.

Run with:
    .venv/bin/python -B -W error -u targets/gamel-1305.3642-simple-periodic-toffoli/verify.py
"""


def ceil_log2(p: int) -> int:
    """Exact integer ceil(log2(p)) for p >= 1."""
    assert isinstance(p, int) and p >= 1
    return (p - 1).bit_length()


def popcount(x: int) -> int:
    assert isinstance(x, int) and x >= 0
    return x.bit_count()


def build_circuit(p: int) -> tuple[int, list[tuple]]:
    """Construct the zero-ancilla, read-only-x CNOT+Toffoli circuit from PROOF.md."""
    assert isinstance(p, int) and p >= 1
    n = ceil_log2(p)
    if p == 1:
        return 0, []

    k = 0
    q = p
    while (q & 1) == 0:
        q >>= 1
        k += 1

    gates: list[tuple] = []

    def X(i: int) -> int:
        assert 1 <= i <= n
        return i - 1

    def Y(i: int) -> int:
        assert 1 <= i <= n
        return n + i - 1

    # Phase 0: copy low k bits directly
    for i in range(1, k + 1):
        gates.append(("CNOT", X(i), Y(i)))

    if q == 1:
        return n, gates

    m = n - k
    assert m >= 2
    assert (1 << (m - 1)) < q < (1 << m)
    r = (1 << m) - q
    assert (r & 1) == 1 and 1 <= r < (1 << (m - 1))
    assert ((r >> (m - 1)) & 1) == 0

    # Phase 1: initialization
    gates.append(("CNOT", X(n), Y(k + 1)))
    gates.append(("TOFF", X(n), X(k + 1), Y(k + 2)))

    # Phase 2: carry loop j = 2 .. m - 1
    for j in range(2, m):
        i = k + j
        if ((r >> (j - 1)) & 1) == 0:
            gates.append(("TOFF", X(i), Y(i), Y(i + 1)))
        else:
            gates.append(("CNOT", Y(i), Y(i + 1)))
            gates.append(("CNOT", Y(i), Y(k + 1)))
            gates.append(("CNOT", X(i), Y(i)))
            gates.append(("TOFF", Y(k + 1), Y(i), Y(i + 1)))
            gates.append(("CNOT", X(i), Y(i)))
            gates.append(("CNOT", Y(i), Y(k + 1)))

    # Phase 3: output completion
    gates.append(("CNOT", X(k + 1), Y(k + 1)))
    for j in range(2, m):
        i = k + j
        gates.append(("CNOT", X(i), Y(i)))
        if (r >> (j - 1)) & 1:
            gates.append(("CNOT", X(n), Y(i)))
    gates.append(("CNOT", X(n), Y(n)))

    return n, gates


def simulate(n: int, gates: list[tuple], x: int) -> tuple[int, int]:
    """Simulate a CNOT+Toffoli circuit on 2n qubits initialized to |x, 0^n>."""
    w = [(x >> i) & 1 for i in range(n)] + [0] * n
    for g in gates:
        kind = g[0]
        if kind == "CNOT":
            _, c, t = g
            assert 0 <= c < 2 * n and n <= t < 2 * n and c != t
            w[t] ^= w[c]
        elif kind == "TOFF":
            _, c1, c2, t = g
            assert 0 <= c1 < 2 * n and 0 <= c2 < 2 * n and n <= t < 2 * n
            assert len({c1, c2, t}) == 3
            w[t] ^= w[c1] & w[c2]
        else:
            raise AssertionError(f"Unexpected gate: {g}")
    x_out = sum(w[i] << i for i in range(n))
    y_out = sum(w[n + i] << i for i in range(n))
    return x_out, y_out


def verify_monoperiodic_and_formula(p: int, n: int, gates: list[tuple]) -> tuple[int, int]:
    """Verify exact circuit behavior, monoperiodicity, and closed-form counts."""
    n_t = sum(1 for g in gates if g[0] == "TOFF")
    n_cn = sum(1 for g in gates if g[0] == "CNOT")

    if p == 1:
        assert n == 0 and n_t == 0 and n_cn == 0
        return n_t, n_cn

    k = 0
    q = p
    while (q & 1) == 0:
        q >>= 1
        k += 1
    m = n - k

    if q == 1:
        assert n_t == 0 and n_cn == k and n_t <= n - 1
    else:
        r = (1 << m) - q
        assert n_t == m - 1
        assert n_t <= n - 1
        assert n_cn == n + 6 * popcount(r) - 5

    vals: list[int] = []
    for x in range(1 << n):
        xo, yo = simulate(n, gates, x)
        assert xo == x, f"Input modified for p={p}, x={x}: {xo}"
        assert 0 <= yo < (1 << n)
        vals.append(yo)

    # Check periodicity: G_p(x) == G_p(x - p) for p <= x < 2^n
    for x in range(p, 1 << n):
        assert vals[x] == vals[x - p], f"Periodicity failed for p={p}, x={x}"

    # Check injectivity on {0, ..., p - 1}
    assert len(set(vals[:p])) == p, f"Injectivity failed for p={p}"

    # Verify closed-form G_p(x) = 2^k * ((u + u_m * r) mod 2^m) + v when q >= 3
    if q >= 3:
        r = (1 << m) - q
        for x in range(1 << n):
            v = x & ((1 << k) - 1)
            u = x >> k
            u_m = (u >> (m - 1)) & 1
            expected = (((u + u_m * r) & ((1 << m) - 1)) << k) | v
            assert vals[x] == expected, f"Formula mismatch for p={p}, x={x}"

    return n_t, n_cn


def is_type_a(p: int) -> bool:
    """Return True iff odd p has '01' inside [c]_2 = [p]_2[:-1]."""
    assert p >= 3 and (p & 1) == 1
    c_str = bin(p)[2:-1]
    return "01" in c_str


def gf2_rank(vecs: list[int]) -> int:
    basis: list[int] = []
    for v in vecs:
        x = v
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def verify_paper_s11_truth_table(gates: list[tuple]) -> None:
    """Verify our 3-Toffoli p=11 circuit matches Table 5 (S11table) of periodic.tex."""
    expected_s11 = [
        0b0000, 0b0001, 0b0010, 0b0011,
        0b0100, 0b0101, 0b0110, 0b0111,
        0b1101, 0b1110, 0b1111, 0b0000,
        0b0001, 0b0010, 0b0011, 0b0100,
    ]
    for x in range(16):
        xo, yo = simulate(4, gates, x)
        assert xo == x and yo == expected_s11[x]


def main() -> None:
    # 1. Verify all p in 1..256 (covers n = 0..8)
    for p in range(1, 257):
        n, gates = build_circuit(p)
        verify_monoperiodic_and_formula(p, n, gates)

    # 2. Verify explicit p = 11 counterexample to the refined type A conjecture
    assert is_type_a(11)
    n11, g11 = build_circuit(11)
    n_t11, n_cn11 = verify_monoperiodic_and_formula(11, n11, g11)
    assert (n11, n_t11, n_cn11) == (4, 3, 11)
    verify_paper_s11_truth_table(g11)

    # 3. Verify all type A odd periods up to 255 achieve N_T = n - 1 < n
    type_a_checked = 0
    for p in range(3, 256, 2):
        if is_type_a(p):
            n, gates = build_circuit(p)
            n_t, _ = verify_monoperiodic_and_formula(p, n, gates)
            assert n_t == n - 1 < n
            type_a_checked += 1

    # 4. Verify Table 1 type A periods (11, 19, 21, 23, 27) all achieve N_T = n - 1
    for p in (11, 19, 21, 23, 27):
        assert is_type_a(p)
        n, gates = build_circuit(p)
        n_t, n_cn = verify_monoperiodic_and_formula(p, n, gates)
        assert n_t == n - 1
        print(f"type-A counterexample p={p:2d} n={n} N_T={n_t} (paper={n}) N_CN={n_cn}")

    # 5. Verify p = 2^k alternative reading (n = k + 1 binary length)
    for k in range(1, 9):
        p = 1 << k
        n_alt = k + 1
        gates = [("CNOT", i, n_alt + i) for i in range(k)]
        vals = []
        for x in range(1 << n_alt):
            xo, yo = simulate(n_alt, gates, x)
            assert xo == x
            vals.append(yo)
        for x in range(p, 1 << n_alt):
            assert vals[x] == vals[x - p]
        assert len(set(vals[:p])) == p

    # 6. Verify bonus rank lower bound for p = 2^{n-1} + 1 (n = 2..10)
    for n in range(2, 11):
        p = (1 << (n - 1)) + 1
        vecs = [p ^ 0]
        for s in range(1, n - 1):
            i = (1 << s) - 1
            assert 0 <= i < (1 << n) - p
            vecs.append((p + i) ^ i)
            assert vecs[-1] == (1 << (n - 1)) + (1 << (s + 1)) - 1
        assert gf2_rank(vecs) == n - 1

    # 7. Verify bonus parity (degree-n) check for p = 2^n - 1 (n = 2..8)
    for n in range(2, 9):
        p = (1 << n) - 1
        _, gates = build_circuit(p)
        vals = [simulate(n, gates, x)[1] for x in range(1 << n)]
        # Some output coordinate must have odd Hamming weight (degree n)
        has_deg_n = any((sum((v >> j) & 1 for v in vals) & 1) == 1 for j in range(n))
        assert has_deg_n, f"Missing degree-n output bit for p={p}"

    print(f"Verified all p=1..256 (N_T <= n-1 for p>=2), type_a_checked={type_a_checked}, p=11 matches S11table.")
    print("PASS")


if __name__ == "__main__":
    main()
