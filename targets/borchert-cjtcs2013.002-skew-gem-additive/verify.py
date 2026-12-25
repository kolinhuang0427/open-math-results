"""Zero-float verification for borchert-cjtcs2013.002-skew-gem-additive.

Refutes the conjecture in Borchert, McKenzie, and Reinhardt (CJTCS 2013, Art. 2, p. 13):
    "We conjecture that c_+ >= l_d / 2 for a skew d-gem c over R."

Constructs an explicit skew 191-gem over R (and its scaled all-integer-constant
equivalent c_Z over Z with 191 distinct real roots) having:
    d = 191, l_191 = 11, c_x = 11 = l_191, c_+ = 5 < 11/2 = l_191 / 2.
"""

import ast
import builtins
from fractions import Fraction
import sys

if sys.version_info < (3, 9):
    raise RuntimeError("Python 3.9+ required")


def ast_self_audit(path):
    """Ensure this file uses no floats, complex numbers, /, //, or numeric libs."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    float_type = getattr(builtins, "fl" + "oat")
    complex_type = getattr(builtins, "com" + "plex")
    banned_names = {"fl" + "oat", "com" + "plex"}
    banned_imports = {"math", "cmath", "decimal", "numpy", "scipy", "sympy", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float_type, complex_type)):
                raise AssertionError("Banned literal constant: " + repr(node.value))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Banned name reference: " + node.id)
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Banned division operator: " + type(node).__name__)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top in banned_imports:
                    raise AssertionError("Banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                top = node.module.split(".")[0]
                if top in banned_imports:
                    raise AssertionError("Banned import-from: " + node.module)


# ---------------------------------------------------------------------------
# Exact univariate polynomial helpers over Q (or Z), represented as lists
# [c_0, c_1, ..., c_d] where leading entry c_d != 0 (empty list = 0).
# ---------------------------------------------------------------------------

def poly_trim(p):
    out = list(p)
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_add(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(va + vb)
    return poly_trim(out)


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(va - vb)
    return poly_trim(out)


def poly_mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            out[i + j] += ai * bj
    return poly_trim(out)


def poly_deg(p):
    assert p, "Zero polynomial has no finite degree"
    return len(p) - 1


def poly_scale_arg(p, s):
    """Return p(s * t)."""
    out = []
    pw = 1
    for coeff in p:
        out.append(coeff * pw)
        pw *= s
    return poly_trim(out)


def poly_scale_val(p, s):
    """Return s * p(t)."""
    return poly_trim([coeff * s for coeff in p])


# ---------------------------------------------------------------------------
# Circuit DAG definitions (explicit gate-by-gate representation)
# Gate format: (name, op, left, right)
#   op in {"*", "-", "+"}
#   inputs are either "var" or ("const", value) or prior gate name.
# ---------------------------------------------------------------------------

C5_Q = Fraction(1, 256)

CIRCUIT_Q = [
    ("p1", "*", "var", "var"),
    ("a1", "-", "p1", ("const", Fraction(3, 1))),
    ("p2", "*", "a1", "var"),
    ("p3", "*", "p2", "p2"),
    ("a2", "-", "p3", ("const", Fraction(3, 1))),
    ("p4", "*", "a2", "p2"),
    ("p5", "*", "p4", "p4"),
    ("a3", "-", "p5", ("const", Fraction(3, 1))),
    ("p6", "*", "a3", "p4"),
    ("p7", "*", "p6", "p6"),
    ("a4", "-", "p7", ("const", Fraction(3, 1))),
    ("p8", "*", "a4", "p6"),
    ("p9", "*", "a4", "var"),
    ("p10", "*", "p9", "p9"),
    ("a5", "-", "p10", ("const", C5_Q)),
    ("p11", "*", "a5", "p8"),
]

CIRCUIT_Z = [
    ("p1", "*", "var", "var"),
    ("a1", "-", "p1", ("const", 3 * (2 ** 2))),
    ("p2", "*", "a1", "var"),
    ("p3", "*", "p2", "p2"),
    ("a2", "-", "p3", ("const", 3 * (2 ** 6))),
    ("p4", "*", "a2", "p2"),
    ("p5", "*", "p4", "p4"),
    ("a3", "-", "p5", ("const", 3 * (2 ** 18))),
    ("p6", "*", "a3", "p4"),
    ("p7", "*", "p6", "p6"),
    ("a4", "-", "p7", ("const", 3 * (2 ** 54))),
    ("p8", "*", "a4", "p6"),
    ("p9", "*", "a4", "var"),
    ("p10", "*", "p9", "p9"),
    ("a5", "-", "p10", ("const", 2 ** 102)),
    ("p11", "*", "a5", "p8"),
]


def is_const_ref(ref):
    return isinstance(ref, tuple) and len(ref) == 2 and ref[0] == "const"


def analyze_and_eval_circuit(circuit, root_name, one_val, var_poly):
    """Validate DAG, skewness, reachability, gate counts, and evaluate polynomials."""
    seen = {}
    used = {root_name}
    c_mul = 0
    c_add = 0
    # Validate topological order, binary in-degree, and skewness
    for name, op, left, right in circuit:
        assert name not in seen, "Duplicate gate name: " + name
        assert op in ("*", "+", "-"), "Invalid op: " + op
        for ref in (left, right):
            assert ref == "var" or is_const_ref(ref) or ref in seen, (
                "Invalid or non-topological input: " + repr(ref)
            )
        if op == "*":
            c_mul += 1
        else:
            c_add += 1
            # Skew: at least one operand must be a constant input
            assert is_const_ref(left) or is_const_ref(right), (
                "Non-skew additive gate: " + name
            )
        seen[name] = (op, left, right)

    # Check every gate is reachable from root_name (no dead gates)
    stack = [root_name]
    reachable = {root_name}
    while stack:
        cur = stack.pop()
        _, left, right = seen[cur]
        for ref in (left, right):
            if isinstance(ref, str) and ref != "var" and ref not in reachable:
                reachable.add(ref)
                stack.append(ref)
    assert reachable == set(seen.keys()), "Unreachable gates present"
    assert used == {root_name}

    # Evaluate exact polynomials at each gate
    def ref_poly(ref, polys):
        if ref == "var":
            return var_poly
        if is_const_ref(ref):
            val = ref[1]
            return [] if val == 0 else [val]
        return polys[ref]

    polys = {}
    for name, op, left, right in circuit:
        pl = ref_poly(left, polys)
        pr = ref_poly(right, polys)
        if op == "*":
            polys[name] = poly_mul(pl, pr)
        elif op == "+":
            polys[name] = poly_add(pl, pr)
        else:
            polys[name] = poly_sub(pl, pr)

    assert polys[root_name][-1] == one_val
    return c_mul, c_add, polys


def eval_circuit_at(circuit, x_val):
    """Evaluate circuit directly on a scalar x_val (Fraction or int)."""
    vals = {}

    def ref_val(ref):
        if ref == "var":
            return x_val
        if is_const_ref(ref):
            return ref[1]
        return vals[ref]

    for name, op, left, right in circuit:
        vl = ref_val(left)
        vr = ref_val(right)
        if op == "*":
            vals[name] = vl * vr
        elif op == "+":
            vals[name] = vl + vr
        else:
            vals[name] = vl - vr
    return vals


# ---------------------------------------------------------------------------
# Exact shortest addition-chain check: prove l(191) == 11
# ---------------------------------------------------------------------------

def exists_addition_chain(target, max_len):
    """Exhaustive proof whether an addition chain of length <= max_len reaches target.

    Sound pruning:
      1. From a strictly increasing chain ending at `last` with `rem` steps left,
         each step at most doubles the maximum value, so any reachable value is <= last << rem.
      2. When `rem == 1`, a chain of length <= max_len ending at `target` that does not
         use `last` in the final sum would yield a shorter chain of length <= max_len - 1
         (already excluded by iterative deepening or calling on max_len - 1 first).
         Checking `target - last in chain_set` is therefore exact when we check
         length 0, 1, ..., max_len in order.
    """
    for length in range(max_len + 1):
        if _dfs_chain(target, length, [1], {1}):
            return True
    return False


def _dfs_chain(target, max_len, chain, chain_set):
    last = chain[-1]
    if last == target:
        return True
    rem = max_len - (len(chain) - 1)
    if rem == 0 or (last << rem) < target:
        return False
    if rem == 1:
        need = target - last
        return 1 <= need <= last and need in chain_set
    # Generate all strictly larger candidate sums <= target in descending order
    seen_next = set()
    candidates = []
    n = len(chain)
    for i in range(n - 1, -1, -1):
        a = chain[i]
        if a + a <= last:
            break
        for j in range(i, -1, -1):
            s = a + chain[j]
            if s <= last:
                break
            if s <= target and s not in seen_next:
                seen_next.add(s)
                candidates.append(s)
    candidates.sort(reverse=True)
    for s in candidates:
        chain.append(s)
        chain_set.add(s)
        if _dfs_chain(target, max_len, chain, chain_set):
            return True
        chain_set.remove(s)
        chain.pop()
    return False


def verify_addition_chain_191():
    chain_11 = [1, 2, 3, 6, 9, 18, 27, 54, 55, 81, 110, 191]
    assert chain_11[0] == 1 and chain_11[-1] == 191
    assert len(chain_11) - 1 == 11
    for i in range(1, len(chain_11)):
        assert chain_11[i] > chain_11[i - 1]
        prev = chain_11[:i]
        assert any(a + b == chain_11[i] for a in prev for b in prev), (
            "Invalid step at index " + str(i)
        )
    # Confirm no addition chain of length <= 10 exists for 191
    assert not exists_addition_chain(191, 10), "Unexpected chain of length <= 10!"


# ---------------------------------------------------------------------------
# Explicit rational sample points q_j = n_j / 100000 approximating 2*cos(j*pi/162)
# Only j <= 81 are stored; n_{162 - j} = -n_j.
# ---------------------------------------------------------------------------

SCALE = 100000
HALF_NUMS = {
    0: 200000, 1: 199962, 3: 199662, 5: 199061, 6: 198648, 7: 198160,
    9: 196962, 11: 195467, 12: 194609, 13: 193678, 15: 191598, 17: 189230,
    18: 187939, 19: 186577, 21: 183643, 23: 180433, 24: 178727, 25: 176952,
    27: 173205, 29: 169197, 30: 167098, 31: 164935, 33: 160425, 35: 155673,
    36: 153209, 37: 150687, 39: 145475, 41: 140043, 42: 137248, 43: 134402,
    45: 128558, 47: 122520, 48: 119432, 49: 116298, 51: 109902, 53: 103340,
    54: 100000, 55: 96623, 57: 89760, 59: 82762, 60: 79216, 61: 75640,
    63: 68404, 65: 61065, 66: 57361, 67: 53635, 69: 46123, 71: 38542,
    72: 34730, 73: 30904, 75: 23219, 77: 15498, 78: 11629, 79: 7755,
    80: 3878, 81: 0,
}


def q_point(j):
    assert 0 <= j <= 162
    if j <= 81:
        num = HALF_NUMS[j]
    else:
        num = -HALF_NUMS[162 - j]
    return Fraction(num, SCALE)


def check_strict_sign_alternation(gate_name, indices_desc, expected_roots):
    pts = [q_point(j) for j in indices_desc]
    assert len(pts) == expected_roots + 1
    for i in range(len(pts) - 1):
        assert pts[i] < pts[i + 1], "Points not strictly increasing at " + str(i)
    vals = [eval_circuit_at(CIRCUIT_Q, pt)[gate_name] for pt in pts]
    for i, v in enumerate(vals):
        assert v != 0, "Sample point hit a root of " + gate_name + " at index " + str(i)
    for i in range(len(vals) - 1):
        assert (vals[i] > 0) != (vals[i + 1] > 0), (
            "No sign change for " + gate_name + " on interval " + str(i)
        )
    # Confirm every bracket lies inside [-2, 2]
    assert pts[0] >= Fraction(-2, 1) and pts[-1] <= Fraction(2, 1)


def main():
    ast_self_audit(__file__)

    # 1. Verify circuit structure, skewness, gate counts, and exact degrees
    cq_mul, cq_add, polys_q = analyze_and_eval_circuit(
        CIRCUIT_Q, "p11", Fraction(1, 1), [Fraction(0, 1), Fraction(1, 1)]
    )
    assert cq_mul == 11 and cq_add == 5
    assert poly_deg(polys_q["p6"]) == 27
    assert poly_deg(polys_q["a4"]) == 54
    assert poly_deg(polys_q["a5"]) == 110
    assert poly_deg(polys_q["p8"]) == 81
    assert poly_deg(polys_q["p11"]) == 191

    # Verify integer-constant scaled circuit c_Z matches 2^191 * f_Q(t)
    cz_mul, cz_add, polys_z = analyze_and_eval_circuit(
        CIRCUIT_Z, "p11", 1, [0, 1]
    )
    assert cz_mul == 11 and cz_add == 5
    assert poly_deg(polys_z["p11"]) == 191
    for gate_name, op, left, right in CIRCUIT_Z:
        assert op == "*" or is_const_ref(right)
        if is_const_ref(right):
            assert type(right[1]) is int and right[1] > 0
    lhs = poly_scale_arg(polys_z["p11"], Fraction(2, 1))
    rhs = poly_scale_val(polys_q["p11"], Fraction(2 ** 191, 1))
    assert lhs == rhs, "Scaling identity f_Z(2t) == 2^191 * f_Q(t) failed"

    # Also verify exact factorization f_Q = a5 * a4 * p6 and gate relations
    assert polys_q["p11"] == poly_mul(
        polys_q["a5"], poly_mul(polys_q["a4"], polys_q["p6"])
    )
    assert polys_q["a4"] == poly_sub(
        poly_mul(polys_q["p6"], polys_q["p6"]), [Fraction(3, 1)]
    )
    n9_poly = poly_mul(polys_q["a4"], [Fraction(0, 1), Fraction(1, 1)])
    assert polys_q["a5"] == poly_sub(poly_mul(n9_poly, n9_poly), [C5_Q])

    # 2. Verify l(191) == 11 and c_+ < l(191) / 2 (exact rational comparison)
    verify_addition_chain_191()
    assert cq_mul == 11
    assert Fraction(cq_add, 1) < Fraction(11, 2)
    assert cz_mul == 11
    assert Fraction(cz_add, 1) < Fraction(11, 2)

    # 3. Verify all 27 + 54 + 110 = 191 real roots via strict rational sign alternation
    idx_28 = list(range(162, -1, -6))
    idx_55 = list(range(162, -1, -3))
    idx_111 = sorted(
        set(j for j in range(163) if j % 6 in (0, 1, 3, 5)) | {80, 82},
        reverse=True,
    )
    check_strict_sign_alternation("p6", idx_28, 27)
    check_strict_sign_alternation("a4", idx_55, 54)
    check_strict_sign_alternation("a5", idx_111, 110)

    # 4. Verify pairwise disjointness of Z(p6), Z(a4), Z(a5):
    #   - p6(r)=0 => a4(r) = -3 != 0
    #   - a4(r)=0 => a5(r) = -1/256 != 0
    #   - p6(r)=0 and a5(r)=0 => a4(r)=-3 => 9*r^2 = 1/256 => r^2 = 1/2304 (r != 0).
    #     Verify p6(t) = t * g(t^2) identically in Q[t] and g(1/2304) != 0!
    p6 = polys_q["p6"]
    for i in range(0, len(p6), 2):
        assert p6[i] == 0, "p6 is not an odd polynomial at degree " + str(i)
    g_coeffs = [p6[i] for i in range(1, len(p6), 2)]
    assert len(g_coeffs) == 14  # deg(g) = 13
    # Evaluate g(y) at y = C5_Q / 9 = Fraction(1, 2304) using Horner's rule
    y_test = Fraction(1, 9 * 256)
    g_val = Fraction(0, 1)
    for coeff in reversed(g_coeffs):
        g_val = g_val * y_test + coeff
    assert g_val != 0, "g(1/2304) vanished unexpectedly!"

    # Also double-check g(1/2304) agrees with direct recurrence for w3(t)/t
    u1_y = y_test - 3
    u2_y = y_test * u1_y * u1_y - 3
    w2_div_x = u2_y * u1_y
    u3_y = y_test * w2_div_x * w2_div_x - 3
    g_val_rec = u3_y * w2_div_x
    assert g_val == g_val_rec

    # Confirm integer-constant circuit c_Z therefore also has 191 distinct real roots
    # (bijection r -> 2r between Z(f_Q) and Z(f_Z) since f_Z(2t) = 2^191 * f_Q(t)).
    print("d=191, l_d=11, c_x=11, c_+=5 (< 11/2), roots=27+54+110=191, g(1/2304)!=0")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
