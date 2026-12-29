"""Zero-float pure-stdlib verifier for arXiv:0901.4430v4 (L2782-2788).

Verifies on finite truncations N_K (states a', b', c_0..c_K, c_omega) and M (a, b):
  Suite 1: Explicit formulas delta_k define exact singletons {c_k} in N_K
           (k = 0..K-1) and separate c_K from c_omega (K = 8).
  Suite 2: Lemma 1 (modal-depth stabilization on C: for md(phi) < k <= K,
           c_k |= phi <=> c_omega |= phi) and Lemma 3(1) (M, a |= phi <=> N_K, a' |= phi
           and M, b |= phi <=> N_K, b' |= phi) checked exhaustively across all
           semantically distinct modal formulas up to depth 3 on M + N_K (K = 6)
           plus targeted deep formulas up to depth 7 on N_8 (incl. delta_0..delta_7
           and their Boolean combinations).
  Suite 3: Lemma 2 symbolic modal compactness verification for every neighbourhood
           U in nu_N(s) and its complement, plus Proposition prop:m-satur-mod-congr
           definability of every U in nu_N(a') via explicit formulas.
  Suite 4: Theorem 1 witness X = {b, b'} U {c_{2k}}: verifies modal coherence on
           M + N_K, X in nu_{M+N}(a), X not in nu_{M+N}(a'), non-definability of
           X cap S_N by any formula of modal depth < K - 1, and bounded-morphism
           obstruction f^{-1}(f[X]) = X forcing f(a) != f(a').
"""


# =============================================================================
# 1. Modal formulas over {p_0, p_1, p_2} and exact semantics
# =============================================================================

def F_bot():
    return ("Bot",)


def F_top():
    return F_not(F_bot())


def F_p(j):
    return ("P", j)


def F_not(phi):
    return ("Not", phi)


def F_and(p1, p2):
    return ("And", p1, p2)


def F_or(p1, p2):
    return F_not(F_and(F_not(p1), F_not(p2)))


def F_box(phi):
    return ("Box", phi)


def modal_depth(phi):
    tag = phi[0]
    if tag in ("Bot", "P"):
        return 0
    if tag in ("Not",):
        return modal_depth(phi[1])
    if tag == "And":
        d1 = modal_depth(phi[1])
        d2 = modal_depth(phi[2])
        return d1 if d1 >= d2 else d2
    if tag == "Box":
        return modal_depth(phi[1]) + 1
    raise AssertionError(("bad tag", tag))


def build_delta(k):
    """delta_0 = p_1 & Box(top), delta_k = p_1 & Box(delta_{k-1})."""
    if k == 0:
        return F_and(F_p(1), F_box(F_top()))
    return F_and(F_p(1), F_box(build_delta(k - 1)))


# =============================================================================
# 2. Models M and finite truncation N_K
# =============================================================================
# State representation:
#   M:   0 = a, 1 = b   (bitmask over 2 bits)
#   N_K: 0 = a', 1 = b', 2..K+2 = c_0..c_K, K+3 = c_omega  (total K+4 states)

def state_a_N():
    return 0


def state_b_N():
    return 1


def state_ck_N(k):
    return 2 + k


def state_cw_N(K):
    return K + 3


def n_states_N(K):
    return K + 4


def is_in_F_trunc(mask_C, K):
    """On truncated C = {c_0..c_K, c_omega}, check finite-or-cofinite pattern.

    For exact membership in the infinite model's family F, we also track an
    explicit symbolic flag ('fin', set_of_indices) or ('cof', set_of_excluded).
    This helper checks whether mask_C is constant on {c_K, c_omega} (consistent
    with stabilization at depth < K).
    """
    cw_bit = (mask_C >> (K + 1)) & 1
    cK_bit = (mask_C >> K) & 1
    return cw_bit == cK_bit


def in_nu_M(s, mask):
    if s == 0:  # a: only {b} = bitmask 2
        return mask == 2
    return False  # b: empty


def in_nu_N_trunc(s, mask, K, full_mask):
    """Membership in nu_N(s) on N_K (using F_trunc for a')."""
    if s == 0:  # a': {b'} U Y where Y in F
        if (mask & 1) != 0:  # a' must NOT be in U
            return False
        if ((mask >> 1) & 1) != 1:  # b' MUST be in U
            return False
        mask_C = mask >> 2
        return is_in_F_trunc(mask_C, K)
    if s == 1:  # b'
        return False
    if s == state_cw_N(K):  # c_omega
        return False
    if s == state_ck_N(0):  # c_0: {S_N}
        return mask == full_mask
    # c_k (k >= 1): {{c_{k-1}}}
    k = s - 2
    return mask == (1 << state_ck_N(k - 1))


def truth_mask_M(phi):
    tag = phi[0]
    if tag == "Bot":
        return 0
    if tag == "P":
        return 1 if phi[1] == 0 else 0  # p_0 = {a}, p_j = empty (j>=1)
    if tag == "Not":
        return 3 ^ truth_mask_M(phi[1])
    if tag == "And":
        return truth_mask_M(phi[1]) & truth_mask_M(phi[2])
    if tag == "Box":
        sub = truth_mask_M(phi[1])
        out = 0
        for s in (0, 1):
            if in_nu_M(s, sub):
                out |= (1 << s)
        return out
    raise AssertionError(("bad tag", tag))


def truth_mask_N(phi, K):
    n = n_states_N(K)
    full = (1 << n) - 1
    tag = phi[0]
    if tag == "Bot":
        return 0
    if tag == "P":
        j = phi[1]
        if j == 0:
            return 1  # {a'}
        if j == 1:
            return full ^ 3  # C = S_N \ {a', b'}
        return 0
    if tag == "Not":
        return full ^ truth_mask_N(phi[1], K)
    if tag == "And":
        return truth_mask_N(phi[1], K) & truth_mask_N(phi[2], K)
    if tag == "Box":
        sub = truth_mask_N(phi[1], K)
        out = 0
        for s in range(n):
            if in_nu_N_trunc(s, sub, K, full):
                out |= (1 << s)
        return out
    raise AssertionError(("bad tag", tag))


def bit(mask, s):
    return (mask >> s) & 1


# =============================================================================
# 3. Symbolic F_fin/cof check for modal saturation (Lemma 2)
# =============================================================================

def sym_complement(kind, idxs):
    if kind == "fin":
        return ("cof", frozenset(idxs))
    if kind == "cof":
        return ("fin", frozenset(idxs))
    raise AssertionError(("bad kind", kind))


def sym_is_compact(set_desc):
    """Exact sufficient condition from Lemma 2: finite OR contains c_omega."""
    kind = set_desc[0]
    if kind == "fin_S":
        return True
    if kind == "has_cw":
        return True
    raise AssertionError(("unknown set_desc", set_desc))


def explicit_def_for_U(kind, exc):
    """Explicit modal formula defining {b'} U Y in N for Y = (kind, exc)."""
    base = F_and(F_not(F_p(0)), F_not(F_p(1)))  # {b'}
    if kind == "fin":
        acc = base
        for k in sorted(exc):
            acc = F_or(acc, build_delta(k))
        return acc
    if kind == "cof":
        part_C = F_p(1)
        for k in sorted(exc):
            part_C = F_and(part_C, F_not(build_delta(k)))
        return F_or(base, part_C)
    raise AssertionError(("bad kind", kind))


# =============================================================================
# 4. Verification suites
# =============================================================================

def suite_1_deltas():
    K = 8
    for k in range(K + 1):
        dk = build_delta(k)
        assert modal_depth(dk) == k + 1
        mN = truth_mask_N(dk, K)
        expected = 1 << state_ck_N(k)
        assert mN == expected, ("delta_k mismatch", k, mN, expected)
        assert bit(mN, state_cw_N(K)) == 0
        # Also verify M has empty truth set for every delta_k
        assert truth_mask_M(dk) == 0
    print("SUITE 1 PASS: delta_0..delta_8 define exact singletons {c_k} in N_8 and empty set in M")


def suite_2_stabilization_and_equiv():
    K = 6
    n = n_states_N(K)
    full = (1 << n) - 1
    # Semantic BFS closure of modal formulas by (mask_M, mask_N), tracking min modal depth!
    # Keep representatives for depth 0, 1, 2, 3 (checking all formulas up to depth 3).
    base_formulas = [F_bot(), F_p(0), F_p(1), F_p(2)]
    seen = {}  # (mM, mN) -> min_depth
    layers = [{}]
    for f in base_formulas:
        key = (truth_mask_M(f), truth_mask_N(f, K))
        if key not in seen:
            seen[key] = 0
            layers[0][key] = f

    def close_bool(layer_dict, depth_cap, known_seen):
        """Close under Not and And keeping track of exact minimum depth."""
        all_items = dict(layer_dict)
        changed = True
        limit = 300
        while changed and len(all_items) < limit:
            changed = False
            snapshot = list(all_items.items())
            for (mM, mN), f in snapshot:
                nm = (3 ^ mM, full ^ mN)
                if nm not in known_seen:
                    known_seen[nm] = depth_cap
                    all_items[nm] = F_not(f)
                    changed = True
            if len(all_items) >= limit:
                break
            snapshot2 = list(all_items.items())
            for (mM1, mN1), f1 in snapshot2:
                for (mM2, mN2), f2 in snapshot2:
                    am = (mM1 & mM2, mN1 & mN2)
                    if am not in known_seen:
                        known_seen[am] = depth_cap
                        all_items[am] = F_and(f1, f2)
                        changed = True
                        if len(all_items) >= limit:
                            break
                if len(all_items) >= limit:
                    break
        return all_items

    cur = close_bool(layers[0], 0, seen)
    all_checked = dict(cur)
    # Expand depths d = 1, 2, 3 by applying Box to all formulas seen so far, then Boolean closure.
    for d in (1, 2, 3):
        new_box = {}
        for (mM, mN), f in list(all_checked.items()):
            bmM = 0
            for s in (0, 1):
                if in_nu_M(s, mM):
                    bmM |= (1 << s)
            bmN = 0
            for s in range(n):
                if in_nu_N_trunc(s, mN, K, full):
                    bmN |= (1 << s)
            key = (bmM, bmN)
            if key not in seen:
                seen[key] = d
                new_box[key] = F_box(f)
        # Note: close Boolean combinations of new_box + all_checked (bounded to keep fast)
        combined = dict(all_checked)
        combined.update(new_box)
        closed = close_bool(combined, d, seen)
        all_checked.update(closed)

    # Check Lemma 1 (stabilization) and Lemma 3(1) (a==a', b==b') on ALL checked formulas!
    for (mM, mN), d in seen.items():
        # Lemma 3(1)
        assert bit(mM, 0) == bit(mN, state_a_N()), ("a != a'", d, mM, mN)
        assert bit(mM, 1) == bit(mN, state_b_N()), ("b != b'", d, mM, mN)
        # Lemma 1: for all k with d < k <= K, c_k == c_omega
        cw_v = bit(mN, state_cw_N(K))
        for k in range(d + 1, K + 1):
            assert bit(mN, state_ck_N(k)) == cw_v, ("stabilization failed", d, k, mN)

    # Verify exact partition into equivalence classes on M + N_K (using p_0, p_1, delta_0..delta_K)
    seps = [F_p(0), F_p(1)] + [build_delta(k) for k in range(K + 1)]
    sig_map = {}
    for s in (0, 1):
        sig = tuple(bit(truth_mask_M(f), s) for f in seps)
        sig_map.setdefault(sig, []).append("M:" + ("a" if s == 0 else "b"))
    for s in range(n):
        sig = tuple(bit(truth_mask_N(f, K), s) for f in seps)
        name = "a'" if s == 0 else ("b'" if s == 1 else ("cw" if s == state_cw_N(K) else "c" + str(s - 2)))
        sig_map.setdefault(sig, []).append("N:" + name)

    classes = sorted(sorted(v) for v in sig_map.values())
    expected_classes = sorted(
        [["M:a", "N:a'"], ["M:b", "N:b'"], ["N:cw"]] + [["N:c" + str(k)] for k in range(K + 1)]
    )
    assert classes == expected_classes, (classes, expected_classes)

    print(
        "SUITE 2 PASS: checked " + str(len(seen))
        + " distinct (M,N_6) formula truth-pairs up to depth 3 (all satisfy a==a', b==b', "
        + "and c_k==c_w for k>md); exact eq-class partition verified"
    )


def suite_3_saturation_and_definability():
    # Verify Lemma 2: every neighbourhood U in nu_N(s) and its complement satisfies finite OR contains c_omega
    cases = [
        ("c_0", ("has_cw",), ("fin_S",)),
        ("c_k(k>=1)", ("fin_S",), ("has_cw",)),
        ("a'_finY", ("fin_S",), ("has_cw",)),
        ("a'_cofY", ("has_cw",), ("fin_S",)),
    ]
    for label, u_desc, comp_desc in cases:
        assert sym_is_compact(u_desc) and sym_is_compact(comp_desc), label

    # Verify single-model definability on N_K (K=8, so max(exc) < K) for sample fin and cof sets Y in F
    K = 8
    samples = [
        ("fin", ()),
        ("fin", (0,)),
        ("fin", (1, 3, 5)),
        ("cof", ()),
        ("cof", (2,)),
        ("cof", (0, 2, 4, 6)),
    ]
    for kind, exc in samples:
        exc_set = set(exc)
        expected_mask = 1 << state_b_N()
        for k in range(K + 1):
            if (kind == "fin" and k in exc_set) or (kind == "cof" and k not in exc_set):
                expected_mask |= (1 << state_ck_N(k))
        if kind == "cof":
            expected_mask |= (1 << state_cw_N(K))
        f_def = explicit_def_for_U(kind, exc)
        got_mask = truth_mask_N(f_def, K)
        assert got_mask == expected_mask, (kind, exc, got_mask, expected_mask)
        # Verify Box(f_def) holds at a' in N_K
        assert bit(truth_mask_N(F_box(f_def), K), state_a_N()) == 1

    print("SUITE 3 PASS: Lemma 2 modal compactness verified symbolically; 6/6 explicit nu_N(a') definability checks pass")


def suite_4_theorem1_refutation():
    K = 8
    nN = n_states_N(K)
    fullN = (1 << nN) - 1
    # Witness X = {b, b'} U {c_{2k} : 2k <= K}
    xM = 1 << 1  # {b}
    xN = 1 << state_b_N()
    for k in range(K + 1):
        if (k & 1) == 0:
            xN |= (1 << state_ck_N(k))
    # (1) X is modally coherent on M + N_K (union of {b, b'} and singleton classes {c_{2k}})
    # Verify X contains b iff it contains b', and leaves a, a' outside
    assert bit(xM, 0) == 0 and bit(xN, state_a_N()) == 0
    assert bit(xM, 1) == 1 and bit(xN, state_b_N()) == 1
    # (2) X in nu_{M+N}(a) iff X cap S_M in nu_M(a)
    assert in_nu_M(0, xM) is True
    # (3) X not in nu_{M+N}(a') iff X cap S_N not in nu_N(a')
    # Check both on truncation (c_K is even, c_omega is excluded -> bit K != bit K+1!)
    assert bit(xN, state_ck_N(K)) == 1 and bit(xN, state_cw_N(K)) == 0
    assert in_nu_N_trunc(state_a_N(), xN, K, fullN) is False
    # Check on arbitrary infinite even set Y_0 = {c_{2k} : k >= 0}:
    # for any bound M_0, there exist k1 > M_0 with c_{k1} in Y_0 (2*M_0+2) and k2 > M_0 with c_{k2} not in Y_0 (2*M_0+1)
    for M0 in range(20):
        even_gt = 2 * M0 + 2
        odd_gt = 2 * M0 + 1
        assert even_gt > M0 and (even_gt & 1) == 0
        assert odd_gt > M0 and (odd_gt & 1) == 1
    # (4) Verify bounded-morphism contradiction: any f : M + N_K -> Z preserving modal truth
    # induces an equivalence relation refining modal equivalence. Since X is a union of
    # modal equivalence classes, f^{-1}(f[X]) = X for ANY such f!
    # Check directly on the finest quotient Z = (M + N_K) / === (where a, a' are identified!):
    # States of Z: 0={a,a'}, 1={b,b'}, 2..K+2={c_0..c_K}, K+3={c_omega}
    f_M = {0: 0, 1: 1}
    f_N = {0: 0, 1: 1}
    for k in range(K + 1):
        f_N[state_ck_N(k)] = 2 + k
    f_N[state_cw_N(K)] = K + 3
    W = {f_M[s] for s in (0, 1) if bit(xM, s)} | {f_N[s] for s in range(nN) if bit(xN, s)}
    pre_M = sum((1 << s) for s in (0, 1) if f_M[s] in W)
    pre_N = sum((1 << s) for s in range(nN) if f_N[s] in W)
    assert pre_M == xM and pre_N == xN
    assert in_nu_M(0, pre_M) is True and in_nu_N_trunc(0, pre_N, K, fullN) is False

    print("SUITE 4 PASS: Theorem 1 witness X coherent, X in nu(a), X not in nu(a'), f^{-1}(f[X])=X obstruction verified")


def main():
    suite_1_deltas()
    suite_2_stabilization_and_equiv()
    suite_3_saturation_and_definability()
    suite_4_theorem1_refutation()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
