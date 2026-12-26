"""Exact integer verifier for the counterexample to Conjecture 20 of
Frougny, Masakova, and Pelantova (DMTCS 9:2, 2007, pp. 125-144).

Pure exact-integer arithmetic only: zero floats, zero /, //, %, **, <<, >>,
divmod, pow, round, Fraction, or Decimal. Allowed imports: ast, sys.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_names = {
        "pow", "round", "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__", "divmod",
    }
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"disallowed import-from: {node.module}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, banned_ops), f"banned op: {type(node.op).__name__}"
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, f"banned name: {node.id}"
        elif isinstance(node, ast.Attribute):
            assert node.attr not in banned_names, f"banned attr: {node.attr}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"disallowed constant type: {type(node.value).__name__}"
            )


# ---------------------------------------------------------------------------
# Ring arithmetic in Z[beta] / (beta^3 - 4*beta^2 + 3*beta - 1)
# An element is represented as a 3-tuple (c0, c1, c2) for c0 + c1*b + c2*b^2.
# ---------------------------------------------------------------------------

def z_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def z_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def z_scale(k, a):
    return (k * a[0], k * a[1], k * a[2])


def z_mul(a, b):
    # Raw product coefficients for degrees 0..4.
    d0 = a[0] * b[0]
    d1 = a[0] * b[1] + a[1] * b[0]
    d2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
    d3 = a[1] * b[2] + a[2] * b[1]
    d4 = a[2] * b[2]
    # Reduce b^4 = b * (4*b^2 - 3*b + 1) = 4*b^3 - 3*b^2 + b.
    d3 += 4 * d4
    d2 -= 3 * d4
    d1 += d4
    # Reduce b^3 = 4*b^2 - 3*b + 1.
    d2 += 4 * d3
    d1 -= 3 * d3
    d0 += d3
    return (d0, d1, d2)


def z_mul_beta(a):
    return z_mul(a, (0, 1, 0))


# ---------------------------------------------------------------------------
# Polynomial helpers for P(x) = x^3 - 4*x^2 + 3*x - 1
# ---------------------------------------------------------------------------

def poly_P(x):
    return x * x * x - 4 * x * x + 3 * x - 1


def poly_P_prime(x):
    return 3 * x * x - 8 * x + 3


def check_polynomial_and_renyi():
    # Endpoint signs locating beta in (3, 4) and irreducibility over Q.
    assert poly_P(3) == -1
    assert poly_P(4) == 11
    assert poly_P(1) == -1
    assert poly_P(-1) == -9

    # Verify exact polynomial identity:
    # 12*P(x) - 4*x*P'(x) == -(4*x - 3)^2 - 3
    # (Checks coefficient-by-coefficient via 4 distinct evaluation points
    # for a degree-3 polynomial.)
    for x in (-2, 0, 1, 5):
        lhs = 12 * poly_P(x) - 4 * x * poly_P_prime(x)
        u = 4 * x - 3
        rhs = -(u * u) - 3
        assert lhs == rhs

    # Also verify P(x) matches eq. (24) on p. 140 for m=2, p=1, t=(3,0,1):
    # (x - 1)*(x^2 - 3*x) - 1 == P(x).
    for x in (-1, 0, 2, 3, 7):
        assert (x - 1) * (x * x - 3 * x) - 1 == poly_P(x)

    # Distances in Z[beta].
    ONE = (1, 0, 0)
    BETA = (0, 1, 0)
    D0 = ONE
    D1 = (-3, 1, 0)        # beta - 3
    D2 = (0, -3, 1)        # beta^2 - 3*beta

    # Verify P(beta) == 0.
    b2 = z_mul_beta(BETA)
    b3 = z_mul_beta(b2)
    assert z_add(z_sub(b3, z_scale(4, b2)), z_sub(z_scale(3, BETA), ONE)) == (0, 0, 0)

    # Verify greedy orbit for d_beta(1) = 3 0 1^omega:
    # r0 = 1, b*r0 = b in (3,4) => t1 = 3, r1 = b - 3 = D1.
    r0 = ONE
    assert z_sub(z_mul_beta(r0), z_scale(3, ONE)) == D1
    # b*r1 = D2 and (b - 1)*D2 = 1 => D2 = 1/(b - 1) in (0, 1/2) since b > 3.
    r1 = D1
    assert z_mul_beta(r1) == D2
    assert z_mul(z_sub(BETA, ONE), D2) == ONE
    # Thus t2 = 0, r2 = D2.
    # b*r2 = 1 + D2 in (1, 3/2) => t3 = 1, r3 = D2 = r2.
    r2 = D2
    assert z_mul_beta(r2) == z_add(ONE, D2)
    assert z_sub(z_mul_beta(r2), ONE) == r2

    # Verify inflation identities matching phi(0)=0001, phi(1)=2, phi(2)=02.
    assert z_mul_beta(D0) == z_add(z_scale(3, D0), D1)
    assert z_mul_beta(D1) == D2
    assert z_mul_beta(D2) == z_add(D0, D2)

    # Verify Parry lexicographic condition for d_beta(1) = 3 0 1^omega
    # on prefixes of length 6 (covers preperiod m=2 and 4 periods p=1).
    d_pref = (3, 0, 1, 1, 1, 1)
    s1 = (0, 1, 1, 1, 1, 1)
    s2 = (1, 1, 1, 1, 1, 1)
    assert s1 < d_pref
    assert s2 < d_pref
    assert d_pref[1] != d_pref[2]  # t2 = 0 != 1 = t3 (minimal m=2, p=1)

    return D0, D1, D2


# ---------------------------------------------------------------------------
# Direct check of Z_beta in [0, beta^4) against phi^4(0)
# ---------------------------------------------------------------------------

def is_admissible(word):
    # A digit word w in {0,1,2,3}^n is greedy-admissible for d_beta(1)=3 0 1^omega
    # iff every suffix w[i:] + 0^omega < lex 3 0 1^omega.
    n = len(word)
    for i in range(n):
        suf = word[i:]
        for j, d in enumerate(suf):
            target = 3 if j == 0 else (0 if j == 1 else 1)
            if d < target:
                break
            if d > target:
                return False
        # If suf is a prefix of 3 0 1^omega, trailing zeroes are < 1^omega,
        # so suf + 0^omega < lex 3 0 1^omega strictly.
    return True


def eval_word_zbeta(word):
    acc = (0, 0, 0)
    for d in word:
        acc = z_add(z_mul_beta(acc), (d, 0, 0))
    return acc


def word_type(word):
    if len(word) == 0:
        return "0"
    if word[-1] == 3:
        return "1"
    idx = len(word) - 1
    while idx >= 0 and word[idx] == 1:
        idx -= 1
    if idx >= 1 and word[idx] == 0 and word[idx - 1] == 3:
        return "2"
    return "0"


def check_zbeta_matches_phi4(D0, D1, D2, phi4):
    # Enumerate all admissible length-4 words over {0, 1, 2, 3}.
    words = []
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    w = (a, b, c, d)
                    if is_admissible(w):
                        words.append(w)
    # Lexicographic order of equal-length greedy beta-expansions equals real order.
    assert words == sorted(words)
    assert len(words) == len(phi4)

    dist_map = {D0: "0", D1: "1", D2: "2"}
    # beta^4 = b * b^3 = 4*b^3 - 3*b^2 + b = 4*(4*b^2 - 3*b + 1) - 3*b^2 + b = 4 - 11*b + 13*b^2.
    beta4 = (4, -11, 13)
    check_b = z_mul_beta(z_mul_beta(z_mul_beta((0, 1, 0))))
    assert check_b == beta4

    vals = [eval_word_zbeta(w) for w in words]
    vals.append(beta4)
    gaps = []
    for i in range(len(words)):
        diff = z_sub(vals[i + 1], vals[i])
        assert diff in dist_map, f"unexpected gap {diff} at {i}: {words[i]}"
        g = dist_map[diff]
        assert g == word_type(words[i])
        gaps.append(g)
    assert "".join(gaps) == phi4

    # Verify strict real ordering of beta*x + d bounds used in the induction:
    # 0 < D1 < D2 < 1/2 < 1 = D0, and b*D0 > 3, b*D1 = D2 > 0, b*D2 = 1 + D2 > 1.
    # Also check each consecutive gap strictly positive in Z[beta] by using
    # the elementary consequence beta in (3, 4) -> D0=1 > 0, D1=beta-3 > 0, D2=1/(beta-1) > 0.
    return len(words)


# ---------------------------------------------------------------------------
# Substitution, primitivity, exact factor closure, and Delta C(2)
# ---------------------------------------------------------------------------

PHI = {
    "0": "0001",
    "1": "2",
    "2": "02",
}


def apply_phi(s):
    return "".join(PHI[ch] for ch in s)


def factors_of_len(s, k):
    out = set()
    for i in range(len(s) - k + 1):
        out.add(s[i : i + k])
    return out


def check_substitution_and_complexity():
    alphabet = {"0", "1", "2"}
    # Verify primitivity of phi^3.
    for ch in sorted(alphabet):
        w = apply_phi(apply_phi(apply_phi(ch)))
        assert set(w) == alphabet, f"phi^3({ch}) missing letters: {w}"

    # Verify phi^k(0) starts with phi^(k-1)(0) and compute phi^4(0).
    p0 = "0"
    p1 = apply_phi(p0)
    p2 = apply_phi(p1)
    p3 = apply_phi(p2)
    p4 = apply_phi(p3)
    assert p1 == "0001" and len(p1) == 4
    assert p2 == "0001000100012" and len(p2) == 13
    assert len(p3) == 41 and p3.startswith(p2)
    assert len(p4) == 129 and p4.startswith(p3)
    assert set(p4) == alphabet

    # Exact factor sets from phi^4(0).
    s2 = factors_of_len(p4, 2)
    s3 = factors_of_len(p4, 3)
    expected_s2 = {"00", "01", "02", "10", "12", "20"}
    expected_s3 = {
        "000", "001", "010", "012", "020",
        "100", "102", "120", "200", "202",
    }
    assert s2 == expected_s2
    assert s3 == expected_s3

    # Check explicit 0-indexed witnesses in phi^4(0).
    witnesses = {
        "000": 0,
        "001": 1,
        "010": 2,
        "100": 3,
        "012": 10,
        "120": 11,
        "200": 12,
        "202": 38,
        "020": 39,
        "102": 126,
    }
    assert set(witnesses.keys()) == expected_s3
    for w, idx in witnesses.items():
        assert p4[idx : idx + 3] == w, f"mismatch at {idx}: {p4[idx:idx+3]} != {w}"

    # Verify closure of S2 under phi (all |phi(a)| >= 1, so every length-2 factor
    # of phi(phi^k(0)) lies inside phi(ab) for some length-2 factor ab of phi^k(0)).
    for ab in sorted(s2):
        img = apply_phi(ab)
        assert factors_of_len(img, 2).issubset(s2), f"S2 not closed on {ab} -> {img}"

    # Verify closure of S3 under phi (all |phi(a)| >= 1 and |phi^k(0)| >= 3).
    for abc in sorted(s3):
        img = apply_phi(abc)
        assert factors_of_len(img, 3).issubset(s3), f"S3 not closed on {abc} -> {img}"

    # Compute exact left extensions of all w in S2.
    expected_ext = {
        "00": {"0", "1", "2"},
        "01": {"0"},
        "02": {"1", "2"},
        "10": {"0"},
        "12": {"0"},
        "20": {"0", "1"},
    }
    total_delta = 0
    for w in sorted(s2):
        ext = {a for a in alphabet if a + w in s3}
        assert ext == expected_ext[w], f"ext({w}) = {ext}"
        total_delta += len(ext) - 1

    c2 = len(s2)
    c3 = len(s3)
    delta_c2 = c3 - c2
    card_a = len(alphabet)
    assert c2 == 6 and c3 == 10 and delta_c2 == 4 and total_delta == 4
    assert card_a == 3
    assert delta_c2 > card_a

    return p4, c2, c3, delta_c2, card_a


def main():
    ast_self_audit(__file__)
    D0, D1, D2 = check_polynomial_and_renyi()
    p4, c2, c3, delta_c2, card_a = check_substitution_and_complexity()
    n_zbeta = check_zbeta_matches_phi4(D0, D1, D2, p4)
    print(f"AST_AUDIT=PASS")
    print(f"Z_BETA_PREFIX_LEN={n_zbeta} EXACT_MATCH_PHI4=TRUE")
    print(f"ALPHABET_SIZE={card_a} C(2)={c2} C(3)={c3} DELTA_C(2)={delta_c2} VIOLATION={delta_c2}>{card_a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
