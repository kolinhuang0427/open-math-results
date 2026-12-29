#!/usr/bin/env python3
"""Exact zero-float verifier for targets/fijalkow-1104.3055-q2-markov-witness.

Verifies:
1. AST audit: zero floats, zero float()/math/numpy/scipy/random, zero `/` operator.
2. Exact Markov monoid closure for Fig. 1 of arXiv:1104.3055v5 (5 states, 2 letters):
   - every element is a valid limit-word (no dead-end rows),
   - closed under Boolean matrix multiplication and idempotent sharp,
   - |M| == 19,
   - every element is invariant under sigma = (L R)(top bot) fixing 0,
   - 0 value-1 witnesses.
3. Exact Fraction matrix exponentiation matching the closed-form formula for
   (b a^n)^N and (b a^n)^N b on both (r, p, q) = (1/2, 2/3, 1/3) and (1/3, 4/5, 1/2),
   plus explicit epsilon witnesses (eps = 1/10, 1/100) exceeding 1 - eps.
4. Positive control: an asymmetric 5-state PA whose Markov monoid DOES contain
   a value-1 witness.
"""

import ast
import sys
from fractions import Fraction

STATES = ("0", "L", "R", "top", "bot")
IDX = {s: i for i, s in enumerate(STATES)}
N = len(STATES)
INIT = IDX["0"]
FINAL = frozenset([IDX["top"]])
SIGMA = (IDX["0"], IDX["R"], IDX["L"], IDX["bot"], IDX["top"])


def check_ast_zero_float() -> int:
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    forbidden_imports = {"math", "cmath", "decimal", "numpy", "scipy", "random", "statistics"}
    checked = 0
    for stmt in tree.body:
        if isinstance(stmt, ast.FunctionDef) and stmt.name == "check_ast_zero_float":
            continue
        for node in ast.walk(stmt):
            checked += 1
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"float literal at line {node.lineno}: {node.value!r}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"float reference at line {node.lineno}")
            if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
                raise AssertionError(f"division/mod op at line {node.lineno}: {type(node).__name__}")
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.split(".")[0] in forbidden_imports:
                        raise AssertionError(f"forbidden import {alias.name} at line {node.lineno}")
            if isinstance(node, ast.ImportFrom) and node.module:
                if node.module.split(".")[0] in forbidden_imports:
                    raise AssertionError(f"forbidden import-from {node.module} at line {node.lineno}")
    return checked


def bmat_from_adj(adj: dict[str, tuple[str, ...]]) -> tuple[tuple[int, ...], ...]:
    rows = [[0] * N for _ in range(N)]
    for u, vs in adj.items():
        for v in vs:
            rows[IDX[u]][IDX[v]] = 1
    return tuple(tuple(r) for r in rows)


def is_limit_word(m: tuple[tuple[int, ...], ...]) -> bool:
    return len(m) == N and all(len(r) == N and any(v == 1 for v in r) for r in m)


def bmul(a: tuple[tuple[int, ...], ...], b: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(1 if any(a[i][k] == 1 and b[k][j] == 1 for k in range(N)) else 0 for j in range(N))
        for i in range(N)
    )


def bsharp(a: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    assert bmul(a, a) == a, "sharp called on non-idempotent matrix"
    rec = [all(a[s][t] == 0 or a[t][s] == 1 for t in range(N)) for s in range(N)]
    return tuple(
        tuple(1 if (a[i][j] == 1 and rec[j]) else 0 for j in range(N))
        for i in range(N)
    )


def apply_sigma(m: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(m[SIGMA[i]][SIGMA[j]] for j in range(N)) for i in range(N))


def is_value1_witness(m: tuple[tuple[int, ...], ...]) -> bool:
    return all((m[INIT][j] == 0) or (j in FINAL) for j in range(N))


def markov_monoid(gens: list[tuple[tuple[int, ...], ...]]) -> set[tuple[tuple[int, ...], ...]]:
    ident = tuple(tuple(1 if i == j else 0 for j in range(N)) for i in range(N))
    mon = {ident}
    for g in gens:
        assert is_limit_word(g)
        mon.add(g)
    changed = True
    while changed:
        changed = False
        cur = list(mon)
        for u in cur:
            if bmul(u, u) == u:
                s = bsharp(u)
                assert is_limit_word(s)
                if s not in mon:
                    mon.add(s)
                    changed = True
            for v in cur:
                p = bmul(u, v)
                assert is_limit_word(p)
                if p not in mon:
                    mon.add(p)
                    changed = True
    return mon


def fmul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [
        [sum((a[i][k] * b[k][j] for k in range(N)), Fraction(0)) for j in range(N)]
        for i in range(N)
    ]


def fpow(a: list[list[Fraction]], exp: int) -> list[list[Fraction]]:
    assert exp >= 0
    res = [[Fraction(1 if i == j else 0) for j in range(N)] for i in range(N)]
    base = a
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = fmul(res, base)
        base = fmul(base, base)
        e >>= 1
    return res


def support_of(m: list[list[Fraction]]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(1 if v > 0 else 0 for v in row) for row in m)


def check_stochastic(m: list[list[Fraction]]) -> None:
    for row in m:
        for v in row:
            assert v >= 0 and v <= 1
        assert sum(row, Fraction(0)) == Fraction(1)


def build_fig1_matrices(r: Fraction, p: Fraction, q: Fraction) -> tuple[list[list[Fraction]], list[list[Fraction]]]:
    zero = Fraction(0)
    one = Fraction(1)
    ma = [[zero for _ in range(N)] for _ in range(N)]
    ma[IDX["0"]][IDX["0"]] = one
    ma[IDX["L"]][IDX["L"]] = p
    ma[IDX["L"]][IDX["0"]] = one - p
    ma[IDX["R"]][IDX["R"]] = q
    ma[IDX["R"]][IDX["0"]] = one - q
    ma[IDX["top"]][IDX["top"]] = one
    ma[IDX["bot"]][IDX["bot"]] = one

    mb = [[zero for _ in range(N)] for _ in range(N)]
    mb[IDX["0"]][IDX["L"]] = r
    mb[IDX["0"]][IDX["R"]] = one - r
    mb[IDX["L"]][IDX["top"]] = one
    mb[IDX["R"]][IDX["bot"]] = one
    mb[IDX["top"]][IDX["top"]] = one
    mb[IDX["bot"]][IDX["bot"]] = one
    return ma, mb


def ceil_frac_pos(num: Fraction, den: Fraction) -> int:
    # Exact ceil(num / den) without division operator
    ratio = num * Fraction(den.denominator, den.numerator)
    assert ratio > 0
    return _ceil_int(ratio.numerator, ratio.denominator)


def _ceil_int(a: int, b: int) -> int:
    assert a > 0 and b > 0
    # Binary search smallest k >= 1 with k * b >= a
    lo, hi = 1, a
    while lo < hi:
        mid = (lo + hi) >> 1
        if mid * b >= a:
            hi = mid
        else:
            lo = mid + 1
    return lo


def main() -> int:
    ast_nodes = check_ast_zero_float()

    # Exact positivity pattern of fig1.pdf (arXiv:1104.3055v5 Fig. \ref{fig:x})
    a_hat = bmat_from_adj({
        "0": ("0",),
        "L": ("L", "0"),
        "R": ("R", "0"),
        "top": ("top",),
        "bot": ("bot",),
    })
    b_hat = bmat_from_adj({
        "0": ("L", "R"),
        "L": ("top",),
        "R": ("bot",),
        "top": ("top",),
        "bot": ("bot",),
    })

    # Lemma 2: sigma-invariance of generators
    assert apply_sigma(a_hat) == a_hat
    assert apply_sigma(b_hat) == b_hat
    assert SIGMA[INIT] == INIT
    assert SIGMA[IDX["top"]] == IDX["bot"] and IDX["bot"] not in FINAL

    # Full closure verification of M(A_0)
    mon = markov_monoid([a_hat, b_hat])
    assert len(mon) == 19, f"expected |M| == 19, got {len(mon)}"
    assert all(apply_sigma(u) == u for u in mon)
    witnesses = [u for u in mon if is_value1_witness(u)]
    assert len(witnesses) == 0, f"unexpected witnesses: {len(witnesses)}"

    # Verify explicit closure axioms on mon
    for u in mon:
        if bmul(u, u) == u:
            assert bsharp(u) in mon
        for v in mon:
            assert bmul(u, v) in mon

    # Lemma 3: exact Fraction verification of closed form and epsilon witnesses
    params = [
        (Fraction(1, 2), Fraction(2, 3), Fraction(1, 3)),
        (Fraction(1, 3), Fraction(4, 5), Fraction(1, 2)),
    ]
    formula_checks = 0
    for r, p, q in params:
        ma, mb = build_fig1_matrices(r, p, q)
        check_stochastic(ma)
        check_stochastic(mb)
        assert support_of(ma) == a_hat
        assert support_of(mb) == b_hat
        assert p > q

        for n in range(1, 7):
            p_n = r * (p ** n)
            q_n = (Fraction(1) - r) * (q ** n)
            d_n = Fraction(1) - p_n - q_n
            assert Fraction(0) < d_n < Fraction(1)

            u_n = fmul(mb, fpow(ma, n))
            assert u_n[INIT][IDX["0"]] == d_n
            assert u_n[INIT][IDX["L"]] == p_n
            assert u_n[INIT][IDX["R"]] == q_n
            assert u_n[INIT][IDX["top"]] == Fraction(0)
            assert u_n[INIT][IDX["bot"]] == Fraction(0)
            assert u_n[IDX["L"]][IDX["top"]] == Fraction(1)
            assert u_n[IDX["R"]][IDX["bot"]] == Fraction(1)
            assert u_n[IDX["top"]][IDX["top"]] == Fraction(1)
            assert u_n[IDX["bot"]][IDX["bot"]] == Fraction(1)

            # Check induction formula for (b a^n)^k and (b a^n)^k b
            cur = u_n
            sum_p = Fraction(0)
            sum_q = Fraction(0)
            for k in range(1, 9):
                assert cur[INIT][IDX["0"]] == d_n ** k
                assert cur[INIT][IDX["L"]] == (d_n ** (k - 1)) * p_n
                assert cur[INIT][IDX["R"]] == (d_n ** (k - 1)) * q_n
                assert cur[INIT][IDX["top"]] == sum_p
                assert cur[INIT][IDX["bot"]] == sum_q

                sum_p = sum_p + (d_n ** (k - 1)) * p_n
                sum_q = sum_q + (d_n ** (k - 1)) * q_n

                w = fmul(cur, mb)
                closed_lhs = sum_p
                # Closed form: p_n * (1 - d_n^k) == (p_n + q_n) * P_acc (division-free)
                assert closed_lhs == w[INIT][IDX["top"]]
                assert (p_n + q_n) * w[INIT][IDX["top"]] == p_n * (Fraction(1) - d_n ** k)
                formula_checks += 1
                cur = fmul(cur, u_n)

    # Explicit epsilon witnesses for Delta_0 = (1/2, 2/3, 1/3)
    r0, p0, q0 = Fraction(1, 2), Fraction(2, 3), Fraction(1, 3)
    ma0, mb0 = build_fig1_matrices(r0, p0, q0)
    eps_results = []
    for eps in (Fraction(1, 10), Fraction(1, 100)):
        # Smallest n >= 1 with 2^{-n} <= eps / 2, i.e., 2^n * eps >= 2
        n_w = 1
        while (2 ** n_w) * eps < Fraction(2):
            n_w += 1
        p_n = r0 * (p0 ** n_w)
        q_n = (Fraction(1) - r0) * (q0 ** n_w)
        alpha_n = p_n + q_n
        # Choose N >= 2 / (eps * alpha_n), i.e., N * eps * alpha_n >= 2
        n_rounds = ceil_frac_pos(Fraction(2), eps * alpha_n)
        u_n = fmul(mb0, fpow(ma0, n_w))
        w = fmul(fpow(u_n, n_rounds), mb0)
        acc = w[INIT][IDX["top"]]
        assert acc > Fraction(1) - eps
        eps_results.append((str(eps), n_w, n_rounds, acc > Fraction(1) - eps))

    # Positive control: breaking symmetry (R -> 0 on b) yields a value-1 witness
    b_ctrl = bmat_from_adj({
        "0": ("L", "R"),
        "L": ("top",),
        "R": ("0",),
        "top": ("top",),
        "bot": ("bot",),
    })
    mon_ctrl = markov_monoid([a_hat, b_ctrl])
    wits_ctrl = [u for u in mon_ctrl if is_value1_witness(u)]
    assert len(wits_ctrl) >= 1, "positive control failed to find value-1 witness"

    print(f"AST_SELF_AUDIT=PASS nodes={ast_nodes}")
    print(f"FIG1_MARKOV_MONOID=PASS size={len(mon)} sigma_invariant=True witnesses=0")
    print(f"CLOSED_FORM_CHECKS=PASS count={formula_checks}")
    print(f"EPS_WITNESSES=PASS results={eps_results}")
    print(f"POSITIVE_CONTROL=PASS size={len(mon_ctrl)} witnesses={len(wits_ctrl)}")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
