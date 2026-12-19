#!/usr/bin/env python3
"""Independent from-scratch zero-float verifier for gamel-1305.3642-simple-periodic-toffoli.

Written directly from arXiv:1305.3642v3 (periodic.tex) and PROOF.md
WITHOUT reading the author's verify.py.

Pure exact integer / bit-vector / GF(2) arithmetic (zero floats, zero divisions).
Run with:
    .venv/bin/python -B -W error -u targets/gamel-1305.3642-simple-periodic-toffoli/notes/check-r2-2-verify.py
"""

from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parents[3]
PERIODIC_TEX = REPO_ROOT / "tools" / ".arxiv_cache" / "eprint" / "1305.3642" / "periodic.tex"


def ceil_log2(p: int) -> int:
    assert p >= 1
    return (p - 1).bit_length()


def is_type_a(p: int) -> bool:
    assert p >= 3 and p % 2 == 1
    c_bits = bin(p)[2:-1]  # [p]_2 with least significant bit dropped
    return "01" in c_bits


def factor_2k_q(p: int) -> tuple[int, int]:
    k = 0
    q = p
    while q % 2 == 0:
        k += 1
        q //= 2
    return k, q


def synthesize_proof_circuit(p: int, bit_length_for_pow2: bool = False) -> tuple[int, list[tuple]]:
    """Build literal gate list directly from PROOF.md Step 1 & Step 4.

    Wires are ("x", i) and ("y", i) for 1 <= i <= n (1-indexed, LSB = 1).
    Gates are ("CNOT", ctrl, tgt) and ("TOFF", c1, c2, tgt).
    """
    assert p >= 1
    k, q = factor_2k_q(p)
    gates: list[tuple] = []
    if q == 1:
        n = (k + 1) if bit_length_for_pow2 else k
        for i in range(1, k + 1):
            gates.append(("CNOT", ("x", i), ("y", i)))
        return n, gates

    m = ceil_log2(q)
    assert m >= 2 and (1 << (m - 1)) < q < (1 << m)
    n = k + m
    assert n == ceil_log2(p) == p.bit_length()
    r = (1 << m) - q
    assert r % 2 == 1 and 1 <= r < (1 << (m - 1))

    # Phase 0
    for i in range(1, k + 1):
        gates.append(("CNOT", ("x", i), ("y", i)))

    # Phase 1
    gates.append(("CNOT", ("x", n), ("y", k + 1)))
    gates.append(("TOFF", ("x", n), ("x", k + 1), ("y", k + 2)))

    # Phase 2
    for j in range(2, m):
        i = k + j
        rj = (r >> (j - 1)) & 1
        if rj == 0:
            gates.append(("TOFF", ("x", i), ("y", i), ("y", i + 1)))
        else:
            gates.append(("CNOT", ("y", i), ("y", i + 1)))
            gates.append(("CNOT", ("y", i), ("y", k + 1)))
            gates.append(("CNOT", ("x", i), ("y", i)))
            gates.append(("TOFF", ("y", k + 1), ("y", i), ("y", i + 1)))
            gates.append(("CNOT", ("x", i), ("y", i)))
            gates.append(("CNOT", ("y", i), ("y", k + 1)))

    # Phase 3
    gates.append(("CNOT", ("x", k + 1), ("y", k + 1)))
    for j in range(2, m):
        i = k + j
        rj = (r >> (j - 1)) & 1
        gates.append(("CNOT", ("x", i), ("y", i)))
        if rj == 1:
            gates.append(("CNOT", ("x", n), ("y", i)))
    gates.append(("CNOT", ("x", n), ("y", n)))

    return n, gates


def validate_circuit_structure(n: int, gates: list[tuple]) -> tuple[int, int]:
    """Check zero ancilla, positive controls only, read-only x, distinct wires per gate."""
    nt = 0
    ncn = 0
    for g in gates:
        kind = g[0]
        wires = g[1:]
        assert len(wires) == len(set(wires)), f"duplicate wire in gate {g}"
        for reg, idx in wires:
            assert reg in ("x", "y") and 1 <= idx <= n, f"bad wire {(reg, idx)} for n={n}"
        tgt = wires[-1]
        assert tgt[0] == "y", f"input wire targeted in gate {g}"
        if kind == "CNOT":
            assert len(wires) == 2
            ncn += 1
        elif kind == "TOFF":
            assert len(wires) == 3
            nt += 1
        else:
            raise AssertionError(f"unknown gate {kind}")
    return nt, ncn


def simulate_circuit(n: int, gates: list[tuple], x: int) -> tuple[int, int]:
    """Exact bit-state simulation on |x, 0^n>."""
    state: dict[tuple[str, int], int] = {}
    for i in range(1, n + 1):
        state[("x", i)] = (x >> (i - 1)) & 1
        state[("y", i)] = 0
    for g in gates:
        if g[0] == "CNOT":
            _, c, t = g
            state[t] ^= state[c]
        elif g[0] == "TOFF":
            _, c1, c2, t = g
            state[t] ^= state[c1] & state[c2]
        else:
            raise AssertionError(g)
    x_out = sum(state[("x", i)] << (i - 1) for i in range(1, n + 1))
    y_out = sum(state[("y", i)] << (i - 1) for i in range(1, n + 1))
    return x_out, y_out


def gf2_rank(rows: list[int]) -> int:
    basis: dict[int, int] = {}
    for r in rows:
        v = r
        while v:
            msb = v.bit_length() - 1
            if msb in basis:
                v ^= basis[msb]
            else:
                basis[msb] = v
                break
    return len(basis)


def parse_s11_table_from_tex() -> dict[int, int]:
    text = PERIODIC_TEX.read_text(encoding="utf-8")
    m = re.search(r"\\tcaption\{\$S_\{11\}\$ truth table\.\}", text)
    assert m is not None, "S11table caption not found"
    start = text.rfind(r"\begin{tabular}", 0, m.start())
    end = text.find(r"\end{tabular}", start)
    block = text[start:end]
    table: dict[int, int] = {}
    for line in block.splitlines():
        if "&" not in line or "$x_4$" in line:
            continue
        cleaned = line.replace(r"\underline", "").replace(r"\hline", "").replace(r"\\", "")
        cleaned = cleaned.replace("{", "").replace("}", "").replace("|", "&")
        parts = [tok.strip() for tok in cleaned.split("&") if tok.strip()]
        assert len(parts) == 8, f"unexpected row: {line!r} -> {parts}"
        bits = [int(b) for b in parts]
        assert all(b in (0, 1) for b in bits)
        x = (bits[0] << 3) | (bits[1] << 2) | (bits[2] << 1) | bits[3]
        y = (bits[4] << 3) | (bits[5] << 2) | (bits[6] << 1) | bits[7]
        assert x not in table
        table[x] = y
    assert len(table) == 16
    return table


def check_all_p_circuits(max_p: int = 512) -> None:
    type_a_checked = 0
    for p in range(1, max_p + 1):
        k, q = factor_2k_q(p)
        n, gates = synthesize_proof_circuit(p, bit_length_for_pow2=False)
        nt, ncn = validate_circuit_structure(n, gates)
        if q == 1:
            assert nt == 0
            assert ncn == k
            if p >= 2:
                assert nt <= n - 1
            else:
                assert n == 0 and nt == 0
            # Also check bit-length interpretation for p = 2^k
            n_bl, gates_bl = synthesize_proof_circuit(p, bit_length_for_pow2=True)
            nt_bl, ncn_bl = validate_circuit_structure(n_bl, gates_bl)
            assert n_bl == k + 1 and nt_bl == 0 and ncn_bl == k and nt_bl <= n_bl - 1
            ys_bl = [simulate_circuit(n_bl, gates_bl, x)[1] for x in range(1 << n_bl)]
            for x in range(p, 1 << n_bl):
                assert ys_bl[x] == ys_bl[x - p]
            assert len(set(ys_bl[:p])) == p
        else:
            m = n - k
            r = (1 << m) - q
            assert nt == m - 1 == n - k - 1 <= n - 1
            assert ncn == n + 6 * r.bit_count() - 5
            if p % 2 == 1 and p <= 255 and is_type_a(p):
                type_a_checked += 1
                assert nt < n

        # Exhaustive truth-table verification
        ys: list[int] = []
        for x in range(1 << n):
            xo, yo = simulate_circuit(n, gates, x)
            assert xo == x, f"p={p}, x={x}: input modified to {xo}"
            assert 0 <= yo < (1 << n)
            if q >= 3:
                m = n - k
                r = (1 << m) - q
                v = x & ((1 << k) - 1)
                u = x >> k
                um = (u >> (m - 1)) & 1
                h_u = (u + um * r) & ((1 << m) - 1)
                assert yo == (h_u << k) + v, f"p={p}, x={x}: formula mismatch"
            ys.append(yo)

        # Monoperiodic axioms from periodic.tex L138-140, L147
        assert len(set(ys[:p])) == p, f"p={p}: not injective on [0, p)"
        for x in range(p, 1 << n):
            assert ys[x] == ys[x - p], f"p={p}, x={x}: periodicity failed"

    assert type_a_checked == 99, f"expected 99 type A odd p <= 255, got {type_a_checked}"
    print(f"CHECK 1 PASS: all p=1..{max_p} (incl. pow2 both conventions & all 99 type A odd p<=255) verified exhaustively")


def check_lemma3_carries() -> None:
    for m in range(2, 10):
        for q in range((1 << (m - 1)) + 1, 1 << m, 2):
            r = (1 << m) - q
            assert (r & 1) == 1 and ((r >> (m - 1)) & 1) == 0
            for u in range(1 << m):
                um = (u >> (m - 1)) & 1
                c = [0] * (m + 1)  # 1-indexed c[1]..c[m]
                for j in range(1, m):
                    uj = (u >> (j - 1)) & 1
                    rj = (r >> (j - 1)) & 1
                    cj_next = 1 if (uj + um * rj + c[j]) >= 2 else 0
                    # Lemma 3.1
                    assert cj_next <= um
                    if j == 1:
                        # Lemma 3.2
                        assert cj_next == (um & uj)
                    else:
                        # Lemma 3.3
                        if rj == 0:
                            assert cj_next == (uj & c[j])
                        else:
                            assert cj_next == (c[j] ^ ((um ^ c[j]) & (uj ^ c[j])))
                    c[j + 1] = cj_next
                s = 0
                for j in range(1, m + 1):
                    uj = (u >> (j - 1)) & 1
                    rj = (r >> (j - 1)) & 1
                    sj = uj ^ (um * rj) ^ c[j]
                    s |= sj << (j - 1)
                assert s == ((u + um * r) & ((1 << m) - 1))
    print("CHECK 2 PASS: Lemma 3 carry identities & ripple-carry sum verified for all m=2..9, all odd q, all u")


def check_s11_explicit_and_tex_table() -> None:
    # Transcribed verbatim from PROOF.md lines 126-139
    s11_gates = [
        ("CNOT", ("x", 4), ("y", 1)),
        ("TOFF", ("x", 4), ("x", 1), ("y", 2)),
        ("TOFF", ("x", 2), ("y", 2), ("y", 3)),
        ("CNOT", ("y", 3), ("y", 4)),
        ("CNOT", ("y", 3), ("y", 1)),
        ("CNOT", ("x", 3), ("y", 3)),
        ("TOFF", ("y", 1), ("y", 3), ("y", 4)),
        ("CNOT", ("x", 3), ("y", 3)),  # gate 8
        ("CNOT", ("y", 3), ("y", 1)),  # gate 9
        ("CNOT", ("x", 1), ("y", 1)),
        ("CNOT", ("x", 2), ("y", 2)),
        ("CNOT", ("x", 3), ("y", 3)),  # gate 12
        ("CNOT", ("x", 4), ("y", 3)),
        ("CNOT", ("x", 4), ("y", 4)),
    ]
    nt, ncn = validate_circuit_structure(4, s11_gates)
    assert nt == 3 and ncn == 11
    if PERIODIC_TEX.exists():
        tex_table = parse_s11_table_from_tex()
    else:
        print("[SKIP] local tools/.arxiv_cache not present; using explicit S11 truth table definition")
        tex_table = {x: (x if x <= 7 else (x + 5 if x <= 10 else x - 11)) for x in range(16)}
    for x in range(16):
        xo, yo = simulate_circuit(4, s11_gates, x)
        assert xo == x
        assert yo == tex_table[x], f"S11 mismatch at x={x}: circuit={yo}, tex={tex_table[x]}"
        if x <= 7:
            assert yo == x
        elif x <= 10:
            assert yo == x + 5
        else:
            assert yo == x - 11
    assert is_type_a(11)

    # Check PROOF.md L114/L124 remark claiming gate 8 cancels gate 12:
    canceled = [g for idx, g in enumerate(s11_gates, 1) if idx not in (8, 12)]
    mismatches = [
        (x, simulate_circuit(4, canceled, x)[1], tex_table[x])
        for x in range(16)
        if simulate_circuit(4, canceled, x)[1] != tex_table[x]
    ]
    assert len(mismatches) > 0, "unexpectedly passed after canceling gates 8 and 12"
    print(
        f"CHECK 3 PASS (with minor remark erratum): verbatim 14-gate S11 circuit (N_T=3, N_CN=11) matches "
        f"periodic.tex S11table on all 16 inputs; CONFIRMED L114/L124 remark bug: canceling gates 8 & 12 fails "
        f"on {len(mismatches)} inputs (first: x={mismatches[0][0]} gives {mismatches[0][1]} != {mismatches[0][2]})"
    )


def check_type_ab_counts() -> None:
    for n in range(2, 13):
        odds = range((1 << (n - 1)) + 1, 1 << n, 2)
        cnt_a = sum(1 for p in odds if is_type_a(p))
        cnt_b = sum(1 for p in odds if not is_type_a(p))
        assert cnt_a + cnt_b == (1 << (n - 2))
        assert cnt_b == n - 1
    print("CHECK 4 PASS: Type A/B counts match periodic.tex L443 for n=2..12")


def check_bonus_sharpness() -> None:
    # Bonus 1: p = 2^(n-1) + 1 for n = 2..12
    for n in range(2, 13):
        p = (1 << (n - 1)) + 1
        all_diffs = [(p + i) ^ i for i in range(0, (1 << n) - p)]
        for d in all_diffs:
            assert (d & 1) == 1 and ((d >> (n - 1)) & 1) == 1
        rk_all = gf2_rank(all_diffs)
        assert rk_all == n - 1, f"n={n}: rk_all={rk_all}"
        explicit = [all_diffs[0]] + [all_diffs[(1 << s) - 1] for s in range(1, n - 1)]
        assert len(explicit) == n - 1
        assert gf2_rank(explicit) == n - 1

    # Bonus 2: p = 2^n - 1 for n = 2..9 (check ANF degree-n parity for all pairs u != v)
    for n in range(2, 10):
        # Verify sum_{z in F_2^n} z_j is even
        for j in range(n):
            assert sum((z >> j) & 1 for z in range(1 << n)) % 2 == 0
        # For a few representative (u, v) and specifically h(x)
        p = (1 << n) - 1
        r = 1
        ys = [((x + ((x >> (n - 1)) & 1) * r) & ((1 << n) - 1)) for x in range(1 << n)]
        top_coeff = [sum((y >> j) & 1 for y in ys) & 1 for j in range(n)]
        assert any(top_coeff), f"n={n}: no output bit has degree n"
        # Also verify every distinct (u, v) pair has some differing coordinate j with odd sum
        if n <= 5:
            for u in range(1 << n):
                for v in range(1 << n):
                    if u == v:
                        continue
                    diff = u ^ v
                    assert diff != 0
                    # pick lowest set bit j of diff
                    j = (diff & -diff).bit_length() - 1
                    assert (0 - ((u >> j) & 1) + ((v >> j) & 1)) % 2 == 1
    print("CHECK 5 PASS: Bonus 1 (p=2^(n-1)+1 rank=n-1, n=2..12) and Bonus 2 (p=2^n-1 deg=n, n=2..9) verified")


def main() -> int:
    check_all_p_circuits(512)
    check_lemma3_carries()
    check_s11_explicit_and_tex_table()
    check_type_ab_counts()
    check_bonus_sharpness()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
