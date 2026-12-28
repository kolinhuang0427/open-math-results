import ast
import sys


def pow2(k):
    res = 1
    for _ in range(k):
        res = res * 2
    return res


def check_ast():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("forbidden numeric constant")
        elif isinstance(
            node,
            (
                ast.Div,
                ast.FloorDiv,
                ast.Mod,
                ast.Pow,
                ast.LShift,
                ast.RShift,
                ast.BitOr,
                ast.BitAnd,
                ast.BitXor,
                ast.Invert,
            ),
        ):
            raise AssertionError("forbidden operator: " + type(node).__name__)
    assert imports == ["ast", "sys"], imports
    return nodes, imports


def all_subsets(elems):
    subs = [()]
    for x in elems:
        extra = []
        for s in subs:
            extra.append(s + (x,))
        subs.extend(extra)
    return subs


def check_odd_gm(m, exhaustive):
    assert m >= 2
    p2_m = pow2(m)
    p2_m1 = pow2(m - 1)
    p2_m2 = pow2(m - 2)
    n = 2 * m + 1
    q = 3 * p2_m1 - 1
    # Player 0 has weight 2^m - 1; for r in 1..m, players 2r-1 (a_r) and 2r (b_r) have weight 2^(m-r).
    weights = [p2_m - 1]
    for r in range(1, m + 1):
        wr = pow2(m - r)
        weights.append(wr)
        weights.append(wr)
    assert len(weights) == n
    for wi in weights:
        assert wi > 0
    total_w = sum(weights)
    assert total_w == 2 * q - 1
    assert 0 < q and q < total_w
    # Superadditivity: total_w < 2*q implies no two disjoint coalitions both win.
    assert total_w < 2 * q
    # No veto player: every player i has w(N \ {i}) >= q.
    for i in range(n):
        assert total_w - weights[i] >= q

    denom = p2_m2 * q
    cert = {}

    def add_coal(coal, mult):
        key = tuple(sorted(coal))
        assert key not in cert, ("duplicate coalition", key)
        wsum = 0
        for idx in key:
            wsum = wsum + weights[idx]
        assert wsum == q, ("not exact quota", key, wsum, q)
        assert mult > 0
        cert[key] = mult

    # Family A_1: {0, a_1}, {0, b_1}
    add_coal((0, 1), p2_m2)
    add_coal((0, 2), p2_m2)

    # Family A_r for r = 2..m: {0, a_r, b_r} plus one choice from each {a_t, b_t} for 2 <= t <= r-1
    for r in range(2, m + 1):
        choices = [()]
        for t in range(2, r):
            nxt = []
            for c in choices:
                nxt.append(c + (2 * t - 1,))
                nxt.append(c + (2 * t,))
            choices = nxt
        for c in choices:
            add_coal((0, 2 * r - 1, 2 * r) + c, 3 * p2_m2)

    # Family B: {a_1, b_1} plus one choice from each {a_t, b_t} for 2 <= t <= m
    b_choices = [()]
    for t in range(2, m + 1):
        nxt = []
        for c in b_choices:
            nxt.append(c + (2 * t - 1,))
            nxt.append(c + (2 * t,))
        b_choices = nxt
    b_mult = 3 * p2_m2 - 1
    for c in b_choices:
        add_coal((1, 2) + c, b_mult)

    expected_count = p2_m + 1
    assert len(cert) == expected_count

    # Verify exact dual equality sum_{S ni i} y_tilde(S) == denom for every player i (holds for all p in R^n).
    player_sums = [0] * n
    total_y = 0
    for key, mult in cert.items():
        total_y = total_y + mult
        for idx in key:
            player_sums[idx] = player_sums[idx] + mult
    for i in range(n):
        assert player_sums[i] == denom, (m, i, player_sums[i], denom)
    assert total_y == p2_m2 * (2 * q - 1)

    # No dummy player: every player belongs to some coalition of exact weight q with positive weight.
    for i in range(n):
        assert player_sums[i] > 0

    # Strict refutation of 2 - 2/(n+1) = (2n)/(n+1) = (2m+1)/(m+1):
    # Check (2q - 1)/q > (2m + 1)/(m + 1) by cross-multiplication.
    lhs = (2 * q - 1) * (m + 1)
    rhs = (2 * m + 1) * q
    assert lhs > rhs

    # Optional exhaustive check over all 2^n coalitions for primal stability and superadditivity.
    if exhaustive:
        subs = all_subsets(list(range(n)))
        assert len(subs) == pow2(n)
        for s in subs:
            ws = 0
            for idx in s:
                ws = ws + weights[idx]
            if ws >= q:
                # Primal vector p_i = w_i / q satisfies p(S) = ws / q >= 1.
                assert ws >= q
                # Complement must lose (hence every pair of disjoint coalitions has at most one winner).
                assert total_w - ws < q
    return n, q, 2 * q - 1, len(cert)


def check_n4():
    weights = [2, 1, 1, 1]
    q = 3
    n = 4
    total_w = sum(weights)
    assert total_w == 5 and total_w < 2 * q
    for i in range(n):
        assert total_w - weights[i] >= q
    subs = all_subsets([0, 1, 2, 3])
    assert len(subs) == 16
    for s in subs:
        ws = sum(weights[i] for i in s)
        if ws >= q:
            assert total_w - ws < q
    # Dual scaled by 3: {0,1},{0,2},{0,3} -> 1, {1,2,3} -> 2.
    cert = {(0, 1): 1, (0, 2): 1, (0, 3): 1, (1, 2, 3): 2}
    sums = [0, 0, 0, 0]
    tot = 0
    for key, mult in cert.items():
        assert sum(weights[i] for i in key) == q
        tot = tot + mult
        for i in key:
            sums[i] = sums[i] + mult
    assert sums == [3, 3, 3, 3]
    assert tot == 5
    # 5/3 > 8/5 = 2 - 2/(4+1)
    assert 5 * 5 > 8 * 3
    return total_w, q


def check_n6_nodummy():
    weights = [5, 3, 3, 2, 1, 1]
    q = 8
    n = 6
    total_w = sum(weights)
    assert total_w == 15 and total_w < 2 * q
    for i in range(n):
        assert total_w - weights[i] >= q
    subs = all_subsets([0, 1, 2, 3, 4, 5])
    assert len(subs) == 64
    for s in subs:
        ws = sum(weights[i] for i in s)
        if ws >= q:
            assert total_w - ws < q
    # Dual scaled by 8: {0,1}->1, {0,2}->1, {0,3,4}->3, {0,3,5}->3, {1,2,3}->2, {1,2,4,5}->5
    cert = {
        (0, 1): 1,
        (0, 2): 1,
        (0, 3, 4): 3,
        (0, 3, 5): 3,
        (1, 2, 3): 2,
        (1, 2, 4, 5): 5,
    }
    sums = [0] * n
    tot = 0
    for key, mult in cert.items():
        assert sum(weights[i] for i in key) == q
        tot = tot + mult
        for i in key:
            sums[i] = sums[i] + mult
    assert sums == [8, 8, 8, 8, 8, 8], sums
    assert tot == 15
    # 15/8 > 12/7 = 2 - 2/(6+1)
    assert 15 * 7 > 12 * 8
    return total_w, q


def check_even_padded_m(m):
    # G'_m = [2*w_0, ..., 2*w_{2m}, 1; 2*q] has strictly positive weights, n' = 2m+2, CoS^x = (2q-1)/q.
    p2_m = pow2(m)
    p2_m1 = pow2(m - 1)
    q = 3 * p2_m1 - 1
    q_prime = 2 * q
    n_prime = 2 * m + 2
    total_w_prime = 2 * (2 * q - 1) + 1
    assert total_w_prime == 4 * q - 1 and total_w_prime < 2 * q_prime
    # No veto player in G'_m
    assert total_w_prime - 2 * (p2_m - 1) >= q_prime
    # Compare (2q-1)/q > 2 - 2/(n'+1) = 2*(2m+2)/(2m+3) iff (2q-1)*(2m+3) > 2*(2m+2)*q
    assert (2 * q - 1) * (2 * m + 3) > 2 * (2 * m + 2) * q
    return n_prime, q_prime, 2 * q - 1, q


def main():
    nodes, imports = check_ast()
    r4 = check_n4()
    r6 = check_n6_nodummy()
    odd_res = []
    for m in [2, 3, 4, 5, 6]:
        odd_res.append(check_odd_gm(m, m <= 4))
    even_res = []
    for m in [2, 3, 4, 5]:
        even_res.append(check_even_padded_m(m))
    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " | H4="
        + str(r4[0])
        + "/"
        + str(r4[1])
        + " H6="
        + str(r6[0])
        + "/"
        + str(r6[1])
        + " | GM_M2_TO_6="
        + str([(r[0], str(r[2]) + "/" + str(r[1]), "SUP=" + str(r[3])) for r in odd_res])
        + " | EVEN_PAD_N6_12_OK=True"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
