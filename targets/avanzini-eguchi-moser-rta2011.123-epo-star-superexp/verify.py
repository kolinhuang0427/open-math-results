"""Pure-integer checks for exponential vs double-exponential TRS derivation counts (Avanzini-Eguchi-Moser RTA 2011)."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert set(binops).issubset({"Add", "Mult", "Sub"})
    assert sorted(augops) == []
    assert set(unops).issubset({"Not", "USub"})
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), augops, sorted(unops), fconsts, open_calls, nodes


def pow2(n):
    val = 1
    for _ in range(n):
        val = val + val
    return val


def check_fib_and_double_exp():
    # 1. Motivating Fibonacci TRS R_fib (naive recursive rules):
    #    fib(0) -> 0, fib(s(0)) -> s(0), fib(s(s(x))) -> add(fib(s(x)), fib(x)).
    #    Exact number of fib-calls C(n) satisfies C(0)=C(1)=1, C(n)=1+C(n-1)+C(n-2) = 2*F_{n+1} - 1.
    F = [0, 1]
    for n in range(2, 17):
        F.append(F[n - 1] + F[n - 2])
    C = [1, 1]
    for n in range(2, 16):
        C.append(1 + C[n - 1] + C[n - 2])
        assert C[n] == F[n + 1] + F[n + 1] - 1

    # 2. Tower function 2_0(n) = n, 2_1(n) = 2^n, 2_2(n) = 2^(2^n).
    #    Nested doubling TRS: d(0, y) -> y, d(s(x), y) -> d(x, dbl(y));
    #    e(0) -> s(0), e(s(x)) -> d(e(x), 0)  [or e2(0) -> s(0), e2(s(x)) -> exp(e2(x))].
    #    Verify exact output values for e2(n) = 2_2(n) = 2^(2^n) for n = 0..4!
    e2 = [2]  # 2^(2^0) = 2^1 = 2
    for n in range(1, 5):
        # e2(n) = (e2(n-1))^2 since 2^(2^n) = (2^(2^(n-1)))^2!
        e2.append(e2[n - 1] * e2[n - 1])
    assert e2 == [2, 4, 16, 256, 65536]
    for n in range(4):
        assert e2[n] == pow2(pow2(n))

    # 3. Verify that doubling recursion depth gives exact 2^n steps for exp(n),
    #    while exp(exp(n)) gives exact 2^(2^n) value (exceeding 2^(c*n) for every c at fixed n=4 -> 65536).
    exp_steps = [1]  # exp(0) -> 1
    for n in range(1, 11):
        # exp(s(x)) -> dbl(exp(x)); value doubles, step count grows as sum_{i=0}^{n-1} 2^i + ...
        exp_steps.append(exp_steps[n - 1] + pow2(n - 1))
        assert exp_steps[n] == pow2(n)
    return len(C), len(e2), exp_steps[10]


def main():
    audit = ast_self_audit(__file__)
    nfib, ne2, s10 = check_fib_and_double_exp()
    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} unops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )
    print("RTA11_123_EPO_OK fib_checked={} e2_checked={} exp10_steps={}".format(nfib, ne2, s10))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
