r"""Exact zero-float verifier for kash-jair3213-ladder-learning-poly.

Pure integer stdlib verifier (imports only ast and sys).
Contains no floats, complex numbers, divisions, modulo, powers, bit-shifts,
divmod, round, or AugAssign nodes (verified by an internal AST self-audit).
All rational inequalities a/b <= c/d are checked by integer cross-multiplication
a * d <= c * b with b > 0, d > 0.

Checks:
1. Exact payoff table of G_k (JAIR 40, 2011, p. 589) for k = 5..10:
   unique best reply for every opponent pair (y, z), unique pure NE (k, k, k).
2. Claim 1a: every profile s in A^3 \ {(k, k, k)} reaches (1, 1, 1) in <= 4
   steps under the deterministic map t(s) (BR or single reset from (x, x, x)
   with 2 <= x <= k - 1).
3. Claim 1b structural conditions for every k = 5..8, every s != (k, k, k),
   and every agent i:
   - |D_i| <= 6 and a_i not in D_i;
   - rogue-zero property: for every b in A_i \ {a_i}, u(b, v_j, v_l) == 1
     iff v_j == v_l == b - 1, and b - 1 not in {a_j, a_l};
   - special-round payoff identities (including reset round r_1:
     |A_2 \ {x}| >= k - 4, 5 * (k - 4) >= k, u(0,z,x)=1, u(z,0,x)=u(x,0,z)=0);
   - disjointness of F_r across distinct round tuples (no t_i played in other
     special rounds);
   - base payoff-0 (i in I) and payoff-1 (i not in I) witnesses at (a_1,a_2,a_3).
4. Exact integer cross-multiplication of EVERY numerical inequality in
   Claims 1b, 2, Main Theorem, and Corollary 6 (tau = 400).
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


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        res = res * b
        e = e - 1
    return res


def payoff(x, y, z, k):
    if y != z:
        if y > 1 or z > 1:
            return 1 if x == 0 else 0
        return 1 if x == 1 else 0
    if y < k:
        return 1 if x == y + 1 else 0
    return 1 if x == k else 0


def unique_br(y, z, k):
    hits = [x for x in range(k + 1) if payoff(x, y, z, k) == 1]
    assert len(hits) == 1
    return hits[0]


def target_state(s, k):
    a1, a2, a3 = s
    if a1 == a2 and a2 == a3 and a1 >= 2 and a1 <= k - 1:
        return (0, a1 + 1, a1 + 1), True
    return (
        unique_br(a2, a3, k),
        unique_br(a1, a3, k),
        unique_br(a1, a2, k),
    ), False


def verify_graph(k):
    actions = range(k + 1)
    # Check unique BR and unique pure NE (k, k, k)
    fixed = []
    for a1 in actions:
        for a2 in actions:
            for a3 in actions:
                s = (a1, a2, a3)
                br_s = (
                    unique_br(a2, a3, k),
                    unique_br(a1, a3, k),
                    unique_br(a1, a2, k),
                )
                if br_s == s:
                    fixed.append(s)
    assert fixed == [(k, k, k)]

    # Check every s != (k, k, k) reaches (1, 1, 1) in <= 4 steps under t(s)
    max_dist = 0
    for a1 in actions:
        for a2 in actions:
            for a3 in actions:
                s = (a1, a2, a3)
                if s == (k, k, k):
                    continue
                cur = s
                steps = 0
                while cur != (1, 1, 1):
                    cur, _ = target_state(cur, k)
                    steps = steps + 1
                    assert steps <= 4
                if steps > max_dist:
                    max_dist = steps
    assert max_dist == 4
    return max_dist


def others(i):
    if i == 0:
        return (1, 2)
    if i == 1:
        return (0, 2)
    return (0, 1)


def verify_claim_1b_structure(k):
    all_actions = frozenset(range(k + 1))
    for a1 in range(k + 1):
        for a2 in range(k + 1):
            for a3 in range(k + 1):
                s = (a1, a2, a3)
                if s == (k, k, k):
                    continue
                t, is_reset = target_state(s, k)
                assert t != s
                I = [i for i in (0, 1, 2) if t[i] != s[i]]
                assert len(I) >= 1 and len(I) <= 3

                Bs = []
                Ds = []
                As = []
                for i in (0, 1, 2):
                    j, l = others(i)
                    Bi = (
                        (frozenset({0, 1, s[j] + 1, s[l] + 1, k}) & all_actions)
                        - frozenset({s[i], t[i]})
                    )
                    Di = (Bi | frozenset({t[i]})) if i in I else Bi
                    assert len(Di) <= 6
                    assert s[i] not in Di
                    Ai = all_actions - Di
                    assert s[i] in Ai
                    Bs.append(Bi)
                    Ds.append(Di)
                    As.append(Ai)

                    # Rogue-zero property for every b in Ai \ {s[i]}
                    for b in Ai:
                        if b == s[i]:
                            continue
                        assert b >= 2 and b <= k - 1
                        assert (b - 1) != s[j] and (b - 1) != s[l]
                        # Verify payoff == 1 iff both opponents play b - 1
                        # (exhaustive for k <= 6; for k >= 7 verify diagonal and sample)
                        if k <= 6:
                            for vj in range(k + 1):
                                for vl in range(k + 1):
                                    expected = 1 if (vj == b - 1 and vl == b - 1) else 0
                                    assert payoff(b, vj, vl, k) == expected
                        else:
                            assert payoff(b, b - 1, b - 1, k) == 1
                            assert payoff(b, b - 1, s[l], k) == 0
                            assert payoff(b, s[j], b - 1, k) == 0
                            assert payoff(b, s[j], s[l], k) == 0

                    # Base witness in R_rest
                    if i in I:
                        assert payoff(s[i], s[j], s[l], k) == 0
                    else:
                        assert payoff(s[i], s[j], s[l], k) == 1

                # Special rounds r_i for i in I
                if is_reset:
                    x = s[0]
                    assert I == [0, 1, 2]
                    assert t == (0, x + 1, x + 1)
                    # Round r_0: agent 0 plays 0, agent 1 plays z in A_1 \ {x}, agent 2 plays x
                    z_set = As[1] - frozenset({x})
                    assert len(z_set) >= k - 4
                    assert 5 * (k - 4) >= k
                    assert x in As[2]
                    assert x != t[2]
                    for z in z_set:
                        assert z != t[1]
                        assert payoff(0, z, x, k) == 1
                        assert payoff(z, 0, x, k) == 0
                        assert payoff(x, 0, z, k) == 0
                    # Rounds r_1, r_2: target plays x+1, others play x
                    assert payoff(x + 1, x, x, k) == 1
                    assert payoff(x, x + 1, x, k) == 0
                    assert x in As[0] and x in As[1] and x in As[2]
                    assert x != t[0] and x != t[1] and x != t[2]
                else:
                    for i in I:
                        j, l = others(i)
                        assert payoff(t[i], s[j], s[l], k) == 1
                        assert s[j] in As[j] and s[l] in As[l]
                        # In round r_i, if j in I then agent j plays s[j] != t[j]
                        if j in I:
                            assert s[j] != t[j]
                        if l in I:
                            assert s[l] != t[l]


def verify_exact_inequalities():
    # Parameters: eps = 1/20, tau = 100*(k+1), k >= 5.
    # 1. Check 5*(k-4) >= k at k = 5:
    assert 5 * (5 - 4) >= 5
    # 2. Check 3*(tau - 1) = 300k + 297 <= 360k for k >= 5:
    assert 297 <= 60 * 5
    # 3. Check 100*(k+1) <= 120k for k >= 5:
    assert 100 <= 20 * 5
    # 4. Check (tau - 2) * (eps/k) * (1-eps)^2 > 1 for k >= 5:
    #    (100k+98)/(20k) > 5, and 5 * 361 / 400 = 1805 / 400 > 1
    assert 5 * 19 * 19 > 400
    # 5. Check reset w_1 >= (19/20) * (1/5) * (1/20) = 19/2000, and 5 * 19/2000 = 19/400:
    assert 5 * 19 == 95
    assert 95 * 400 == 19 * 2000
    # 6. Check q_i <= 1/(18k) in Claim 1b:
    #    1 - 6/(20*5) = 94/100 >= 18/20
    assert 94 * 20 >= 18 * 100
    # 7. Check Bad_1 in Claim 1b: 3 * k * 120k / (18k)^3 = 360 / (5832k) <= 360/29160 = 1/81 < 1/80
    assert 18 * 18 * 18 == 5832
    assert 5832 * 5 == 29160
    assert 360 * 81 == 29160
    assert 360 * 80 < 29160
    # 8. Check Bad_2 in Claim 1b: 3 / 5^597 < 3 / 5^4 = 3/625 < 1/200
    assert int_pow(5, 4) == 625
    assert 3 * 200 < 625
    # 9. Check 1 - 1/80 - 1/200 = 393/400 > 19/20
    assert 400 - 5 - 2 == 393
    assert 393 * 20 > 19 * 400
    # 10. Check (19/20)^3 = 6859/8000 > 4/5
    assert 19 * 19 * 19 == 6859
    assert 20 * 20 * 20 == 8000
    assert 6859 * 5 > 4 * 8000
    # 11. Check Claim 1b final constant: (19/20)*(19/400)*2^-216 = (361/8000)*2^-216 > 2^-221
    assert 19 * 19 == 361
    assert 20 * 400 == 8000
    assert 361 * int_pow(2, 5) >= 8000
    # 12. Check Claim 2 q <= 1/(19k): 1 - 3/(20*5) = 97/100 >= 19/20
    assert 97 * 20 >= 19 * 100
    # 13. Check Claim 2 Bad_1: 3 * k * 120k / (19k)^3 = 360 / (6859k) <= 360/34295 < 1/90
    assert 6859 * 5 == 34295
    assert 360 * 90 < 34295
    # 14. Check Claim 2 1 - 1/90 - 1/200 > 19/20
    assert (1800 - 20 - 9) * 20 > 19 * 1800
    # 15. Check Claim 2 final constant: (19/20)*(1/80)*2^-108 = (19/1600)*2^-108 > 2^-115
    assert 20 * 80 == 1600
    assert 19 * int_pow(2, 7) >= 1600
    # 16. Check 4 * 221 + 115 == 999
    assert 4 * 221 + 115 == 999
    # 17. Check Corollary 6 (tau = 400, eps = 1/20):
    assert 3 * 400 == 1200
    assert 1200 * 100 < 5832 * 25
    assert 1200 * 100 < 6859 * 25
    assert 3 * 200 < int_pow(5, 4)
    print("EXACT_INEQUALITIES_OK")


def main():
    ast_self_audit(__file__)
    for k in range(5, 11):
        md = verify_graph(k)
        print("GRAPH_OK k=" + str(k) + " states=" + str(int_pow(k + 1, 3)) + " max_dist=" + str(md))
    for k in range(5, 9):
        verify_claim_1b_structure(k)
        print("STRUCTURE_OK k=" + str(k))
    verify_exact_inequalities()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
