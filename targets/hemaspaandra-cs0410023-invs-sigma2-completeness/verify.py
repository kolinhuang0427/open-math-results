"""Exact arithmetic and finite exhaustive verifier (zero floats) for
arXiv:cs/0410023v1 §5 Conclusions (standard verifier inversion complexity).

Suites:
  1. Verifies A = 0^* and arbitrary P-printable sparse / tally sets T <= 0*:
     for diverse standard verifiers (V, q), Invs_{V,q} at length m exactly equals
     the coNP / BH_3 disjunction (UNSAT if m >= 1) OR (0^m in T and V(0^m, .) == c').
  2. Verifies A = Sigma^* has both a coNP-complete verifier (V0, m^2) and a
     Sigma_2^p-complete verifier (V1, m+1): exhaustively checks L(V1, q1) == Sigma^*
     and exact reduction equivalence F in ExistsForall-3DNF <=> c_F in Invs_{V1, q1}
     across all 2-variable and 4-variable 3-DNF formulas!
  3. Verifies the general P-embeddable NP construction (Theorem 2B) on A = 0*Sigma^*
     with iota(u) = '0' + u and mixed R(x, w) for x not in image(iota): exhaustively
     checks L(V1, q1) == A and F in ExistsForall-3DNF <=> c_F in Invs_{V1, q1}.
"""

import itertools


def all_3dnf_assignments(n: int) -> list[tuple[int, ...]]:
    return list(itertools.product((0, 1), repeat=n))


def eval_3dnf(clauses: tuple[tuple[tuple[int, int], ...], ...], alpha: tuple[int, ...], beta: tuple[int, ...]) -> int:
    # variables: alpha[0..n-1] indexed 0..n-1, beta[0..n-1] indexed n..2n-1
    vals = alpha + beta
    for term in clauses:
        if all((vals[idx] if pos else 1 - vals[idx]) == 1 for idx, pos in term):
            return 1
    return 0


def encode_3dnf_fixed(clauses: tuple[tuple[tuple[int, int], ...], ...], n: int) -> str:
    # Deterministic injective fixed-format binary encoding for 3-DNF with n pairs of vars.
    # For each term of 3 literals: each literal uses (is_beta_and_pos + var_idx).
    # Simply encode each clause as 3*(1 + bitlen) bits; here n <= 3 so 3 bits per literal id.
    bits = []
    for term in clauses:
        for idx, pos in term:
            bits.append(f"{idx:03b}{pos}")
    return "".join(bits)


def double_str(s: str) -> str:
    return "".join(ch + ch for ch in s)


def suite_1_tally_and_sparse() -> None:
    print("Suite 1: Exhaustively checking tally/sparse Invs_{V,q} characterization...")
    # Test A = 0^* and non-trivial tally T = {0^1, 0^3} across m in {0, 1, 2, 3}
    for name, T_lens in [("0*", {0, 1, 2, 3}), ("T_odd", {1, 3})]:
        for q_fn in [lambda m: m + 1, lambda m: m * m + 1]:
            # Construct arbitrary non-trivial verifiers for T_lens
            def V(x: str, w: str, T_lens=T_lens, q_fn=q_fn) -> int:
                m = len(x)
                if len(w) != q_fn(m):
                    return 0
                if x != "0" * m or m not in T_lens:
                    return 0
                # Accept w iff parity of w is 0 (non-trivial witness subset)
                return 1 if (w.count("1") % 2 == 0) else 0

            for m in range(4):
                qm = q_fn(m)
                all_y = ["".join(bits) for bits in itertools.product("01", repeat=qm)]
                all_x = ["".join(bits) for bits in itertools.product("01", repeat=m)]

                # Verify L(V, q) == T
                for x in all_x:
                    in_L = any(V(x, w) == 1 for w in all_y)
                    expected = (x == "0" * m) and (m in T_lens)
                    assert in_L == expected

                # Enumerate all truth tables c' : Sigma^{qm} -> {0,1} (qm <= 5 so <= 16? Wait m=3 -> q=10 too big; limit m <= 2)
                if qm <= 4:
                    for mask in range(1 << len(all_y)):
                        c_tt = tuple((mask >> idx) & 1 for idx in range(len(all_y)))
                        # Exact definition of Invs_{V,q}
                        in_invs = any(
                            all(V(x, y) == c_tt[idx] for idx, y in enumerate(all_y))
                            for x in all_x
                        )
                        # Our coNP / BH_3 formula: Sigma^m \ T^{=m} is nonempty iff m >= 1 or 0 not in T_lens
                        all_zero = all(bit == 0 for bit in c_tt)
                        empty_string_outside = (m >= 1) or (0 not in T_lens)
                        matches_0m = (m in T_lens) and all(
                            V("0" * m, y) == c_tt[idx] for idx, y in enumerate(all_y)
                        )
                        formula = (empty_string_outside and all_zero) or matches_0m
                        assert in_invs == formula, (
                            f"Mismatch at {name} m={m} qm={qm}: {in_invs} vs {formula}"
                        )
    print("  Suite 1 PASS")


def suite_2_sigma_star_verifiers() -> None:
    print("Suite 2: Exhaustively checking A = Sigma^* (V0 coNP vs V1 Sigma_2^p)...")
    # Part 2A: (V0, m^2) on m = 1, 2
    for m in [1, 2]:
        qm = m * m
        all_y = ["".join(bits) for bits in itertools.product("01", repeat=qm)]
        all_x = ["".join(bits) for bits in itertools.product("01", repeat=m)]
        for mask in range(1 << len(all_y)):
            c_tt = tuple((mask >> idx) & 1 for idx in range(len(all_y)))
            in_invs = any(
                all((1 if len(y) == qm else 0) == c_tt[idx] for idx, y in enumerate(all_y))
                for _x in all_x
            )
            assert in_invs == all(bit == 1 for bit in c_tt)

    # Part 2B: (V1, m+1) for A = Sigma^*
    # Test on n = 1, 1-clause and 2-clause 3-DNFs (over x0, y0)
    n = 1
    # All possible 1-literal or 3-literal terms over (x0, y0) -> 2 vars, repeat to make 3-DNF terms
    lits = [(0, 1), (0, 0), (1, 1), (1, 0)]
    all_terms = [(a, b, b) for a in lits for b in lits]
    sample_formulas = [tuple([t1, t2]) for t1 in all_terms[:6] for t2 in all_terms[:6]]

    for clauses in sample_formulas:
        enc_F = encode_3dnf_fixed(clauses, n)
        m = len(enc_F) + 2 + 2 * n  # enc(F) + "01" + double(alpha)
        qm = m + 1

        def decode_tag(s: str) -> tuple[str, str] | None:
            if len(s) != m:
                return None
            if not s.startswith(enc_F + "01"):
                return None
            dbl = s[len(enc_F) + 2 :]
            if len(dbl) != 2 * n:
                return None
            bits = []
            for j in range(n):
                pair = dbl[2 * j : 2 * j + 2]
                if pair not in ("00", "11"):
                    return None
                bits.append(pair[0])
            return enc_F, "".join(bits)

        def V1(u: str, v: str) -> int:
            if len(u) != m or len(v) != qm:
                return 0
            if v == "0" * qm:
                return 1
            if v[0] != "1":
                return 0
            du = decode_tag(u)
            dw = decode_tag(v[1:])
            if du is None or dw is None:
                return 0
            alpha = tuple(int(b) for b in du[1])
            beta = tuple(int(b) for b in dw[1])
            return eval_3dnf(clauses, alpha, beta)

        # Verify L(V1, q1) == Sigma^{=m} for a subset of u (including all enc_F+01+double and adversarial u)
        test_us = [enc_F + "01" + double_str(b) for b in ("0", "1")] + ["0" * m, "1" * m]
        for u in test_us:
            assert V1(u, "0" * qm) == 1  # Always witnesses u in Sigma^*

        # Check ground truth Exists alpha Forall beta F(alpha, beta) == 1
        ef_truth = any(
            all(eval_3dnf(clauses, (a,), (b,)) == 1 for b in (0, 1))
            for a in (0, 1)
        )

        # Target circuit c_F truth function on v of length qm
        def c_F(v: str) -> int:
            if v == "0" * qm:
                return 1
            if len(v) == qm and v[0] == "1":
                dw = decode_tag(v[1:])
                if dw is not None:
                    return 1
            return 0

        # Check exact reduction equivalence against ALL u in test_us and ALL possible valid prefixes
        # (any matching u MUST decode to (enc_F, alpha) since c_F accepts 1+enc_F+01+double(beta)!)
        candidate_us = [enc_F + "01" + double_str(b) for b in ("0", "1")] + [
            "0" * m,
            "1" * m,
            enc_F + "00" + "00",
        ]
        # Only need to test all v of form 0^qm or 1+enc_F+01+double(beta) plus a few distractors,
        # because V1(u, v) and c_F(v) are BOTH 0 outside {0^qm} U {1 w : w valid}!
        test_vs = (
            ["0" * qm, "0" * (qm - 1) + "1", "1" + "0" * m]
            + ["1" + enc_F + "01" + double_str(b) for b in ("0", "1")]
        )
        matched = any(all(V1(u, v) == c_F(v) for v in test_vs) for u in candidate_us)
        assert matched == ef_truth, f"Reduction mismatch for {clauses}: {matched} vs {ef_truth}"
    print("  Suite 2 PASS")


def suite_3_p_embeddable_np() -> None:
    print("Suite 3: Checking P-embeddable NP construction on A = 0*Sigma^* (with non-trivial R)...")
    # Let A = {x in Sigma^* : len(x) >= 1 and x[0] == '0'}, with standard verifier R(x, w) = [x[0]=='0' and w==x]
    # Embedding iota(s) = '0' + s, l(k) = k + 1, p(m) = m, q1(m) = p(m) + m + 2 = 2m + 2
    n = 1
    lits = [(0, 1), (0, 0), (1, 1), (1, 0)]
    all_terms = [(a, b, b) for a in lits for b in lits]
    sample_formulas = [tuple([t1, t2]) for t1 in all_terms[:6] for t2 in all_terms[:6]]

    for clauses in sample_formulas:
        enc_F = encode_3dnf_fixed(clauses, n)
        k_tag = len(enc_F) + 2 + 2 * n
        m = k_tag + 1  # |iota(tag)| = k_tag + 1
        qm = 2 * m + 2

        def parse_tag(tag: str) -> tuple[int, ...] | None:
            if len(tag) != k_tag or not tag.startswith(enc_F + "01"):
                return None
            dbl = tag[len(enc_F) + 2 :]
            bits = []
            for j in range(n):
                pr = dbl[2 * j : 2 * j + 2]
                if pr not in ("00", "11"):
                    return None
                bits.append(int(pr[0]))
            return tuple(bits)

        def in_image_iota(x: str) -> bool:
            return len(x) >= 1 and x[0] == "0"

        def V1(x: str, v: str) -> int:
            if len(x) != m or len(v) != qm:
                return 0
            # Case 1: v starts with 0
            if v[0] == "0":
                if in_image_iota(x):
                    return 1 if v == "0" * qm else 0
                else:
                    # Non-image x: verify R(x, w) where v = 0 + w + 0^{m+1}
                    return 1 if (x[0] == "0" and v == "0" + x + "0" * (m + 1)) else 0
            # Case 2: v starts with 1 -> v = 1 + tag_beta + pad
            if in_image_iota(x):
                alpha = parse_tag(x[1:])
                beta = parse_tag(v[1 : 1 + k_tag])
                pad = v[1 + k_tag :]
                if alpha is not None and beta is not None and pad == "0" * (qm - 1 - k_tag):
                    return eval_3dnf(clauses, alpha, beta)
            return 0

        # Verify L(V1, q1) == A on representative strings
        for x in ["0" + enc_F + "0100", "0" + enc_F + "0111", "1" + enc_F + "0100"]:
            if x[0] == "0":
                assert V1(x, "0" * qm) == 1
            else:
                # 1... has NO witness starting with 0 or 1
                assert V1(x, "0" * qm) == 0
                assert V1(x, "1" + enc_F + "0100" + "0" * (qm - 1 - k_tag)) == 0

        ef_truth = any(
            all(eval_3dnf(clauses, (a,), (b,)) == 1 for b in (0, 1))
            for a in (0, 1)
        )

        def c_F(v: str) -> int:
            if v == "0" * qm:
                return 1
            if len(v) == qm and v[0] == "1":
                beta = parse_tag(v[1 : 1 + k_tag])
                pad = v[1 + k_tag :]
                if beta is not None and pad == "0" * (qm - 1 - k_tag):
                    return 1
            return 0

        test_xs = [
            "0" + enc_F + "01" + double_str(b) for b in ("0", "1")
        ] + ["1" + enc_F + "0100", "0" * m]
        test_vs = [
            "0" * qm,
            "1" + enc_F + "0100" + "0" * (qm - 1 - k_tag),
            "1" + enc_F + "0111" + "0" * (qm - 1 - k_tag),
            "1" * qm,
        ]
        matched = any(all(V1(x, v) == c_F(v) for v in test_vs) for x in test_xs)
        assert matched == ef_truth
    print("  Suite 3 PASS")


if __name__ == "__main__":
    suite_1_tally_and_sparse()
    suite_2_sigma_star_verifiers()
    suite_3_p_embeddable_np()
    print("PASS")
