"""Zero-import, zero-float exact verifier for the counterexample to compactness
of propositional circumscription on an infinite language (Kaluzhny-Lehmann,
JLC 5(1):111-122, 1995; arXiv:cs/0203003v1, main.tex:L975-982).

Uses only Python 3 built-in integers, lists, tuples, and sets.
Contains no imports, no floats, and no division/modulo/power operators.
"""


def eval_Y(val_mask, N):
    """Evaluate all formulas of Y_N on valuation bitmask val_mask over
    variables: bit 0 = q, bit (n + 1) = p_n for 0 <= n <= N + 1.

    Y_N = { q v p_0 }
        U { q -> p_n : 0 <= n <= N }
        U { ~q -> (p_n -> p_{n+1}) : 0 <= n <= N }.
    """
    q = val_mask & 1
    p0 = (val_mask >> 1) & 1
    if not (q or p0):
        return False
    for n in range(N + 1):
        pn = (val_mask >> (n + 1)) & 1
        pn1 = (val_mask >> (n + 2)) & 1
        if q and not pn:
            return False
        if (not q) and pn and (not pn1):
            return False
    return True


def is_subset(a, b):
    return (a & b) == a


def is_proper_subset(a, b):
    return a != b and (a & b) == a


def eval_Y_subset(val_mask, clause_list):
    """Each clause is encoded as:
      (0,)        for q v p_0
      (1, n)      for q -> p_n
      (2, n)      for ~q -> (p_n -> p_{n+1})
    """
    q = val_mask & 1
    for c in clause_list:
        kind = c[0]
        if kind == 0:
            p0 = (val_mask >> 1) & 1
            if not (q or p0):
                return False
        elif kind == 1:
            n = c[1]
            pn = (val_mask >> (n + 1)) & 1
            if q and not pn:
                return False
        else:
            n = c[1]
            pn = (val_mask >> (n + 1)) & 1
            pn1 = (val_mask >> (n + 2)) & 1
            if (not q) and pn and (not pn1):
                return False
    return True


def main():
    # 1. Exhaustively verify Y_N and M_N = {q, p_0, ..., p_N} for N = 0..8.
    #    Also verify:
    #      - |Y_N| = 2*N + 3
    #      - M_N is a subset-minimal model of Y_N
    #      - q in M_N, so ~q is NOT in Circum(Y_N)
    #      - Y_N is well-founded (every model contains a minimal model)
    #      - M_N agrees with M_1 = {q, p_0, p_1, ...} on {q, p_0, ..., p_N}
    total_vals_checked = 0
    for N in range(9):
        n_vars = N + 3  # q, p_0, ..., p_{N+1}
        n_vals = 1 << n_vars
        models = []
        for m in range(n_vals):
            if eval_Y(m, N):
                models.append(m)
        total_vals_checked = total_vals_checked + n_vals

        # Minimal models of Y_N
        min_models = []
        for m in models:
            has_smaller = False
            for m2 in models:
                if is_proper_subset(m2, m):
                    has_smaller = True
                    break
            if not has_smaller:
                min_models.append(m)

        # Well-foundedness of Y_N
        for m in models:
            assert any(is_subset(mm, m) for mm in min_models), "Y_N not well-founded"

        # Construct M_N = {q, p_0, ..., p_N} (bits 0..N+1 set, bit N+2 clear)
        M_N = (1 << (N + 2)) - 1
        assert eval_Y(M_N, N), "M_N does not satisfy Y_N"
        assert M_N in min_models, "M_N is not subset-minimal in Mod(Y_N)"
        assert (M_N & 1) == 1, "q not in M_N"

        # Exact expected minimal models of Y_N:
        #   M_N = {q, p_0, ..., p_N} and M_0_N = {p_0, ..., p_{N+1}} (bit 0 clear)
        M_0_N = (1 << (N + 3)) - 2
        assert min_models == [M_N, M_0_N], f"unexpected min_models for N={N}: {min_models}"

        # Size of Y_N is 1 + (N + 1) + (N + 1) = 2*N + 3
        assert len([(0,)] + [(1, n) for n in range(N + 1)] + [(2, n) for n in range(N + 1)]) == 2 * N + 3

        # Check M_N agrees with M_1 = all-ones on bits 0..N+1 ({q, p_0, ..., p_N})
        all_ones = (1 << (N + 3)) - 1
        mask_N = (1 << (N + 2)) - 1
        assert (M_N & mask_N) == (all_ones & mask_N)

        # Check boundary-closed truncation of X on {q, p_0, ..., p_{N+1}}:
        # adding (q -> p_{N+1}) yields exact model set {M_0_N, all_ones}, so
        # unique minimal model is M_0_N, which satisfies ~q!
        x_trunc_models = [m for m in models if (not (m & 1)) or ((m >> (N + 2)) & 1)]
        assert x_trunc_models == [M_0_N, all_ones]
        assert is_proper_subset(M_0_N, all_ones)
        assert (M_0_N & 1) == 0

    # 2. Verify every subset Z of Y_N (N = 0..2, up to 2^7 = 128 subsets)
    #    is well-founded and has at most 2 minimal models.
    subset_checks = 0
    for N in range(3):
        clauses = [(0,)] + [(1, n) for n in range(N + 1)] + [(2, n) for n in range(N + 1)]
        n_vars = N + 3
        n_vals = 1 << n_vars
        n_sub = 1 << len(clauses)
        for sm in range(n_sub):
            sub = [clauses[i] for i in range(len(clauses)) if (sm >> i) & 1]
            models = [m for m in range(n_vals) if eval_Y_subset(m, sub)]
            min_models = [
                m for m in models
                if not any(is_proper_subset(m2, m) for m2 in models)
            ]
            assert len(min_models) <= 2, "subset Z has > 2 minimal models"
            for m in models:
                assert any(is_subset(mm, m) for mm in min_models), "Z not well-founded"
            subset_checks = subset_checks + 1

    # 3. Verify contrast: if ONLY q is minimized while p_n vary, then M_0_N < M_N
    #    (strictly smaller on q-bit), so ~q would hold in Y_N (explaining why
    #    minimizing all atoms P is essential).
    for N in range(5):
        M_N = (1 << (N + 2)) - 1
        M_0_N = (1 << (N + 3)) - 2
        assert (M_0_N & 1) < (M_N & 1)

    print("PASS")
    print(
        f"Summary: N=0..8 verified ({total_vals_checked} valuations), "
        f"min_models(Y_N)=[M_N, M_0_N] for all N, "
        f"q in M_N (~q not in Circum(Y_N)), "
        f"x_trunc models=[M_0_N, M_1] (~q in Circum(X)), "
        f"subset_checks={subset_checks} (all Z <= Y_N well-founded, <=2 min models)"
    )


if __name__ == "__main__":
    main()
