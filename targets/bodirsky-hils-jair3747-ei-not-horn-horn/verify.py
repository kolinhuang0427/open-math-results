"""Exact zero-float verifier for bodirsky-hils-jair3747-ei-not-horn-horn.

Pure integer / frozenset stdlib verifier (imports only ast and sys).
Contains no floats, complex numbers, divisions, modulo, powers, bit-shifts,
divmod, round, or AugAssign nodes (verified by an internal AST self-audit).

Checks:
1. On the 4-element universe U = {0, 1, 2, 3} (representing the 4 infinite
   blocks P_1, P_2, P_3, P_4 of N) and its 3-element restriction V = {1, 2, 3}
   (representing Q_2, Q_3, Q_4):
   - s* = ({3}, {0, 1, 2}, {2}, {1, 3}) fails phi (Example 13).
   - s' = ({3}, {1, 2}, {2}, {1, 3}) satisfies phi.
   - rho(S) = S & V is a Boolean-algebra homomorphism sending s* to s' on
     every subset pair tested exhaustively.
2. Exhaustively over ALL 2^10 = 1024 inner clauses c drawn from
   {x, ~x, y, ~y, u, ~u, v, ~v, 0, 1}:
   - c(s*) == U implies c(s') == V (so no negative outer literal t != 1
     can be false on s* and true on s');
   - c(s*) != U and c(s') == V implies BOTH positive literals u and v lie
     in c (so c is NOT inner Horn).
3. Double-check finite-model realization of Part A (preservation by e and i):
   - e on P({0, 1}) -> P(Fin*({0, 1})) (all 16 tuples with phi check);
   - i on P({0, 1}) x P({0, 1}) -> P({0, 1, 2, 3}) exhaustively on all
     phi-satisfying pairs from P({0, 1})^4.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_names = {"float", "complex", "round", "divmod", "pow", "eval", "exec"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("Disallowed float/complex literal")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("Disallowed name: " + node.id)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("Disallowed AugAssign at line " + str(node.lineno))
    print("AST_SELF_AUDIT=PASS")


def phi_holds(s, univ):
    x, y, u, v = s
    c1 = ((x | y) != univ) or ((u | v) == univ)
    c2 = ((univ - x) | y) != univ
    c3 = (x | (univ - y)) != univ
    return c1 and c2 and c3


def eval_lit(lit, s, univ):
    x, y, u, v = s
    if lit == "x":
        return x
    if lit == "~x":
        return univ - x
    if lit == "y":
        return y
    if lit == "~y":
        return univ - y
    if lit == "u":
        return u
    if lit == "~u":
        return univ - u
    if lit == "v":
        return v
    if lit == "~v":
        return univ - v
    if lit == "0":
        return frozenset()
    if lit == "1":
        return univ
    raise AssertionError("Unknown literal: " + lit)


def eval_clause(clause, s, univ):
    acc = frozenset()
    for lit in clause:
        acc = acc | eval_lit(lit, s, univ)
    return acc


def all_subsets(base):
    res = [frozenset()]
    for elem in base:
        extra = [sub | frozenset({elem}) for sub in res]
        res = res + extra
    return res


def check_main_separation():
    U = frozenset({0, 1, 2, 3})
    V = frozenset({1, 2, 3})
    s_star = (frozenset({3}), frozenset({0, 1, 2}), frozenset({2}), frozenset({1, 3}))
    s_prime = (frozenset({3}), frozenset({1, 2}), frozenset({2}), frozenset({1, 3}))

    assert not phi_holds(s_star, U)
    assert phi_holds(s_prime, V)
    for w in range(4):
        assert (s_star[w] & V) == s_prime[w]

    # Check rho(S) = S & V is a Boolean-algebra homomorphism U -> V
    subs_U = all_subsets(sorted(U))
    assert len(subs_U) == 16
    assert (frozenset() & V) == frozenset()
    assert (U & V) == V
    for a in subs_U:
        assert ((U - a) & V) == (V - (a & V))
        for b in subs_U:
            assert ((a | b) & V) == ((a & V) | (b & V))
            assert ((a & b) & V) == ((a & V) & (b & V))

    # Exhaustively test all 2^10 = 1024 inner clauses
    lits = ("x", "~x", "y", "~y", "u", "~u", "v", "~v", "0", "1")
    all_clauses = all_subsets(lits)
    assert len(all_clauses) == 1024
    sep_count = 0
    for cl in all_clauses:
        val_star = eval_clause(cl, s_star, U)
        val_prime = eval_clause(cl, s_prime, V)
        # Homomorphism check on every clause
        assert (val_star & V) == val_prime
        if val_star == U:
            assert val_prime == V
        if val_star != U and val_prime == V:
            sep_count = sep_count + 1
            assert "u" in cl and "v" in cl
            assert "~x" not in cl and "y" not in cl
            assert "~u" not in cl and "~v" not in cl
            assert "1" not in cl
    # Exactly the clauses containing u, v, and any subset of {x, ~y, 0} -> 2^3 = 8
    assert sep_count == 8
    print("SEPARATION_EXHAUSTIVE_OK clauses=1024 separating_clauses=8 all_non_horn=True")


def check_preservation_models():
    # Check preservation by e on U2 = {0, 1} -> Fin*(U2) = {{0}, {1}, {0,1}}
    U2 = frozenset({0, 1})
    fin_star = all_subsets(sorted(U2))
    fin_star = frozenset(t for t in fin_star if len(t) > 0)
    assert len(fin_star) == 3

    def e_map(S):
        return frozenset(t for t in fin_star if t.issubset(S))

    subs_2 = all_subsets(sorted(U2))
    sat_tuples = []
    for x in subs_2:
        for y in subs_2:
            for u in subs_2:
                for v in subs_2:
                    s = (x, y, u, v)
                    if phi_holds(s, U2):
                        sat_tuples.append(s)
                        es = (e_map(x), e_map(y), e_map(u), e_map(v))
                        assert phi_holds(es, fin_star)
                        # Check witness {a, b} not in e(x) | e(y)
                        assert (es[0] | es[1]) != fin_star
    assert len(sat_tuples) > 0

    # Check preservation by i: P({0,1})^2 -> P({0,1,2,3}) on all pairs of sat_tuples
    U4 = frozenset({0, 1, 2, 3})

    def i_map(a, b):
        return frozenset(2 * elem for elem in a) | frozenset(2 * elem + 1 for elem in b)

    pairs = 0
    for s1 in sat_tuples:
        for s2 in sat_tuples:
            si = (
                i_map(s1[0], s2[0]),
                i_map(s1[1], s2[1]),
                i_map(s1[2], s2[2]),
                i_map(s1[3], s2[3]),
            )
            assert phi_holds(si, U4)
            pairs = pairs + 1
    print("PRESERVATION_FINITE_OK e_checked=" + str(len(sat_tuples)) + " i_pairs=" + str(pairs))


def main():
    ast_self_audit(__file__)
    check_main_separation()
    check_preservation_models()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
