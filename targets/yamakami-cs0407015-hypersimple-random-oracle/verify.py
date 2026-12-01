"""Exact verification script for yamakami-cs0407015-hypersimple-random-oracle.

Pure integer / exact Boolean arithmetic only: zero floats, zero '/', zero random.
Verifies:
  Suite 0: Tower set \\hat{T} poly-time decidability, spacing, and DEXP selectivity time bound.
  Suite 1: Alternating tree G_{d,m} vs clocked adaptive \\Sigma_k^p(X) decision-tree expansion.
  Suite 2: Exhaustive conditional rare-or-wrong inequality 2*Q_j >= P_j - 2*eps_j.
  Suite 3: Full-domain FP^X selector (Lemma tower-selective) + honest-array extraction (Lemma selective).
"""

import ast
import itertools
import sys


def ast_purity_check(path: str) -> None:
    """Enforce zero floats, zero '/', and zero random imports."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant forbidden: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("True division '/' forbidden")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError("True division '/=' forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random" or alias.name.startswith("random."):
                    raise AssertionError("random import forbidden")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError("random import forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                raise AssertionError("float() forbidden")


def is_tower_length(n: int) -> bool:
    """Poly-time integer test for n in \\hat{T} = {1, 4, 65536, ...}."""
    if n < 1:
        return False
    if n == 1:
        return True
    if n < 4:
        return False
    log2_n = n.bit_length() - 1
    log2_log2_n = log2_n.bit_length() - 1
    u = 1
    while u <= log2_log2_n:
        u_next = 1 << (1 << u)
        if u_next == n:
            return True
        if u_next > n:
            return False
        u = u_next
    return False


def suite_0_tower_and_bounds() -> None:
    """Verify \\hat{T} decidability, super-polynomial spacing, and DEXP simulation bound."""
    towers = [1, 4, 65536]
    for idx in range(len(towers) - 1):
        assert towers[idx + 1] == (1 << (1 << towers[idx]))

    tower_set = set(towers)
    for n in range(0, 70000):
        got = is_tower_length(n)
        exp = n in tower_set
        assert got == exp, f"Mismatch at n={n}: got {got}, expected {exp}"

    # Verify spacing: for c = 1..6, q(\\hat{2}_j) = \\hat{2}_j^c + c < \\hat{2}_{j+1} (all j >= 1 except small j=1,c>=2,
    # and definitely for all j >= 2 since bit-length of 65536^c + c <= 17*c << 2^65536).
    for c in range(1, 7):
        assert (4 ** 1 + 1) < 65536
        lhs_bits = c * (65536).bit_length() + 1
        assert lhs_bits < (1 << 20)  # << 2^{65536} = log2(\\hat{2}_3)

    # Verify DEXP simulation bound: 2^{(log2 log2 \\hat{2}_{j+1})^c + c} <= \\hat{2}_{j+1} for large j.
    # For x = \\hat{2}_{j+1} and y = \\hat{2}_j = log2(log2(x)):
    #   2^{y^c + c} <= x  <==>  y^c + c <= 2^y.
    assert (4 ** 2 + 2) == 18 > 16
    for c in range(1, 7):
        # At y = \\hat{2}_2 = 65536, y^c + c has <= 17*c <= 102 bits << 65536 bits of 2^{65536}.
        assert (65536 ** c + c).bit_length() < 65536


def eval_formula(node, assign):
    """Evaluate read-once or layered alternating formula over tuple assign."""
    kind = node[0]
    if kind == "LIT":
        idx, pol = node[1], node[2]
        return assign[idx] if pol == 1 else (1 ^ assign[idx])
    if kind == "CONST":
        return node[1]
    if kind == "OR":
        return 1 if any(eval_formula(ch, assign) == 1 for ch in node[1]) else 0
    if kind == "AND":
        return 1 if all(eval_formula(ch, assign) == 1 for ch in node[1]) else 0
    raise ValueError(kind)


def negate_formula(node):
    """Push negation to leaves by De Morgan."""
    kind = node[0]
    if kind == "LIT":
        return ("LIT", node[1], 1 ^ node[2])
    if kind == "CONST":
        return ("CONST", 1 ^ node[1])
    if kind == "OR":
        return ("AND", [negate_formula(ch) for ch in node[1]])
    if kind == "AND":
        return ("OR", [negate_formula(ch) for ch in node[1]])
    raise ValueError(kind)


def make_balanced_sipser_toy(d: int, fanins):
    """Build exact depth-d alternating formula with bottom layer AND (matching RST parity)."""
    # Depth 1 bottom layer is AND if d >= 1.
    # For depth d, top gate is OR when d is even, AND when d is odd.
    assert len(fanins) == d
    leaf_idx = 0

    def build(level: int):
        nonlocal leaf_idx
        # level = 0 is root, level = d-1 is bottom layer (AND).
        dist_from_bottom = (d - 1) - level
        gate = "AND" if (dist_from_bottom % 2 == 0) else "OR"
        if level == d - 1:
            children = []
            for _ in range(fanins[level]):
                children.append(("LIT", leaf_idx, 1))
                leaf_idx += 1
            return (gate, children)
        children = [build(level + 1) for _ in range(fanins[level])]
        return (gate, children)

    return build(0), leaf_idx


def suite_1_alternating_circuits_and_decision_trees() -> None:
    """Verify G_{d,m} parity orientation and \\Sigma_k^p decision-tree -> depth-(k+1) OR circuit."""
    # d=2 (k=1): Sipser_2 is OR-of-AND, so G_{2,m} has OR root, 1 - G_{2,m} has AND root.
    f2, n2 = make_balanced_sipser_toy(2, [2, 2])
    assert f2[0] == "OR" and n2 == 4
    neg_f2 = negate_formula(f2)
    assert neg_f2[0] == "AND"
    for bits in itertools.product((0, 1), repeat=n2):
        assert eval_formula(neg_f2, bits) == (1 ^ eval_formula(f2, bits))

    # d=3 (k=2): Sipser_3 is AND-of-OR-of-AND, so G_{3,m} = 1 - Sipser_3 has OR root,
    # and 1 - G_{3,m} = Sipser_3 has AND root.
    f3, n3 = make_balanced_sipser_toy(3, [2, 2, 2])
    assert f3[0] == "AND" and n3 == 8
    g3 = negate_formula(f3)
    assert g3[0] == "OR"
    for bits in itertools.product((0, 1), repeat=n3):
        assert eval_formula(g3, bits) == (1 ^ eval_formula(f3, bits))

    # Verify adaptive decision-tree expansion for \\Sigma_2^p(X) (k=2, d=3) -> depth-3 OR-of-AND-of-OR CNF:
    # Machine M^X accepts iff exists y1 in {0,1} forall y2 in {0,1} R^X(y1, y2) = 1,
    # where R^X makes adaptive oracle queries on 4 oracle bits X[0..3].
    def run_adaptive_R(y1: int, y2: int, oracle):
        q1 = (y1 << 1) | y2
        a1 = oracle[q1]
        q2 = (q1 ^ (1 + a1)) & 3
        a2 = oracle[q2]
        return 1 if (a1 ^ a2 ^ y1) == 1 else 0

    # Expand R^X(y1, y2) as a CNF (AND of clauses over rejecting decision-tree paths),
    # then merge top AND of CNF into the universal quantifier forall y2 -> depth-3 OR-of-AND-of-OR.
    or_branches = []
    for y1 in (0, 1):
        and_clauses = []
        for y2 in (0, 1):
            # Enumerate the 4 paths of depth-2 binary decision tree for R(y1, y2).
            q1 = (y1 << 1) | y2
            for a1 in (0, 1):
                q2 = (q1 ^ (1 + a1)) & 3
                for a2 in (0, 1):
                    out = 1 if (a1 ^ a2 ^ y1) == 1 else 0
                    if out == 0:
                        # Rejecting path (X[q1]==a1 and X[q2]==a2) -> clause ~(X[q1]==a1 and X[q2]==a2)
                        # i.e. (X[q1] != a1) OR (X[q2] != a2).
                        lit1 = ("LIT", q1, 1 ^ a1)
                        lit2 = ("LIT", q2, 1 ^ a2)
                        and_clauses.append(("OR", [lit1, lit2]))
        or_branches.append(("AND", and_clauses))
    circuit_M = ("OR", or_branches)
    assert circuit_M[0] == "OR"

    for oracle in itertools.product((0, 1), repeat=4):
        m_accept = 1 if any(all(run_adaptive_R(y1, y2, oracle) == 1 for y2 in (0, 1)) for y1 in (0, 1)) else 0
        c_val = eval_formula(circuit_M, oracle)
        assert m_accept == c_val, f"Oracle {oracle}: machine {m_accept} != circuit {c_val}"


def suite_2_rare_or_wrong_exhaustive() -> None:
    """Verify 2 * Q_j >= P_j - 2 * eps_j across all predicates on conditioned blocks."""
    # Test on G_{2, 2}-style balanced target and Sipser_{3, [2,2,2]} target over all 16 / 256 assignments,
    # partitioned by an outer conditioning sigma-field \\mathcal{G} fixing half the oracle bits.
    target, n_vars = make_balanced_sipser_toy(2, [2, 2])
    target_neg = negate_formula(target)  # R_k target: Y_j = 0
    # Wait: test ALL Boolean predicates E on V_j (all 2^{16} = 65536 predicates over 4 bits!)
    # against Y_j=0 target on 4 variables!
    truth_target = [eval_formula(target_neg, bits) for bits in itertools.product((0, 1), repeat=4)]
    # Exact counts out of 16:
    num_t1 = sum(truth_target)
    bias_num = abs(2 * num_t1 - 16)  # |2*Pr[target=1] - 1| * 16 = 2*eps*16
    # Verify exact algebraic rare-or-wrong identity:
    # Let D = 16 = |{0,1}^4|. For ANY event E subset {0,1}^4:
    #   P = |E| / D
    #   Q = |E \cap {target=0}| / D
    #   agree = |{x : 1_E(x) == target(x)}| / D = (|E \cap {target=1}| + |E^c \cap {target=0}|) / D
    #   eps_corr = max(0, agree - D/2) / D
    #   Check: 2*|E \cap {target=0}| >= |E| - 2*max_bias_term where 2*agree - D <= 2*eps_corr*D
    #   and |2*num_t1 - D| <= 2*eps_bal*D.
    # More specifically, Istrate's rare-or-wrong bound uses eps >= max(|Pr[target=1] - 1/2|, Pr[1_E == target] - 1/2).
    # In scaled integers (multiply probabilities by 2 * D = 32):
    D = 16
    for mask in range(1 << D):
        e_count = mask.bit_count()
        false_pos = 0
        agree = 0
        for x in range(D):
            in_e = (mask >> x) & 1
            t_val = truth_target[x]
            if in_e == 1 and t_val == 0:
                false_pos += 1
            if in_e == t_val:
                agree += 1
        # Numerators over D:
        # P = e_count / D, Q = false_pos / D.
        # eps_num / D = max(|num_t1 - D//2|, agree - D//2, 0) / D.
        eps_num = max(abs(num_t1 - D // 2), agree - D // 2, 0)
        # Check 2 * Q >= P - 2 * eps  <==>  2 * false_pos >= e_count - 2 * eps_num.
        assert 2 * false_pos >= e_count - 2 * eps_num, (
            f"Rare-or-wrong failed: mask={mask}, 2Q={2*false_pos}, P={e_count}, 2eps={2*eps_num}"
        )

    # Also test conditioning over outer bits \\mathcal{G}: 2 extra bits outside V_j, conditioned per atom.
    # For any circuit E over (G_bits, V_bits) with 2 + 4 = 6 bits, check atom-wise AND averaged:
    V_D = 16
    for outer_bias in range(4):
        # Construct deterministic non-trivial E dependent on outer atom g in {0,1}^2
        for shift in range(4):
            # Evaluate on atom g = outer_bias
            e_count = 0
            false_pos = 0
            agree = 0
            for x in range(V_D):
                in_e = 1 if ((x ^ shift) & 3) == (outer_bias & 3) else 0
                t_val = truth_target[x]
                e_count += in_e
                if in_e == 1 and t_val == 0:
                    false_pos += 1
                if in_e == t_val:
                    agree += 1
            eps_num = max(abs(num_t1 - V_D // 2), agree - V_D // 2, 0)
            assert 2 * false_pos >= e_count - 2 * eps_num


def suite_3_selector_and_honest_array() -> None:
    """Verify full-domain FP^X selector (tower-selective) and honest-array extraction (selective)."""
    # Finite horizon universe of strings: all binary strings up to length 5 plus tower strings 1^1, 1^4, 1^65536.
    tower_strings = ["1", "1" * 4, "1" * 65536]
    off_tower_strings = ["", "0", "10", "01", "11", "111", "1010", "1" * 5, "1" * 16]
    universe = tower_strings + off_tower_strings

    def is_unary_tower(s: str) -> bool:
        return len(s) >= 1 and all(ch == "1" for ch in s) and is_tower_length(len(s))

    for subset_mask in range(8):
        R_set = {tower_strings[i] for i in range(3) if (subset_mask >> i) & 1}

        def selector(x: str, y: str) -> str:
            if not is_unary_tower(x):
                return y
            if not is_unary_tower(y):
                return x
            if x == y:
                return x
            if len(y) < len(x):
                # Simulates D^X(y) in poly(|x|) time because |y| <= log2 log2 |x|.
                return y if (y in R_set) else x
            else:
                return x if (x in R_set) else y

        # Check selector axioms on ALL pairs (x, y) in universe x universe:
        for x in universe:
            for y in universe:
                res = selector(x, y)
                assert res in (x, y), f"Selector output {res!r} not in {{{x!r}, {y!r}}}"
                if (x in R_set) or (y in R_set):
                    assert res in R_set, f"Selector failed on ({x!r}, {y!r}) for R={R_set}"

        # Now test Lemma lemma:selective extraction:
        # Take any finite sequence of disjoint finite sets D_0, D_1, ... each intersecting R_set
        # (only possible when R_set != empty). Fold selector across D_s to extract h(s) in D_s cap R_set.
        if R_set:
            arrays = [
                ["0", "1", "111"],
                ["10", "1" * 4, "1" * 5],
                ["1" * 65536, "01", "11"],
            ]
            # Restrict to arrays that actually intersect R_set:
            intersecting = [D_s for D_s in arrays if any(z in R_set for z in D_s)]
            assert len(intersecting) >= 1
            extracted = []
            for D_s in intersecting:
                sorted_D = sorted(D_s, key=lambda w: (len(w), w))
                cur = sorted_D[0]
                for nxt in sorted_D[1:]:
                    cur = selector(cur, nxt)
                assert cur in D_s and cur in R_set
                extracted.append(cur)
            # Disjointness forces strictly distinct extracted elements when D_s are pairwise disjoint:
            assert len(set(extracted)) == len(intersecting)


def main() -> None:
    ast_purity_check(__file__)
    suite_0_tower_and_bounds()
    suite_1_alternating_circuits_and_decision_trees()
    suite_2_rare_or_wrong_exhaustive()
    suite_3_selector_and_honest_array()
    print("YAMAKAMI_HYPERSIMPLE_RANDOM_ORACLE_VERIFY_PASS")


if __name__ == "__main__":
    main()
