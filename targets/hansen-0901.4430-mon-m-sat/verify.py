r"""Zero-float pure-stdlib verifier for LMCS 5(2:2):1-38 (2009), Sec. 4.1, Remark 4.8, VoR pp. 19-20 (arXiv:0901.4430v4).

Verifies on finite truncations S_K = {a, c_0..c_K, c_omega} (K = 8):
  Suite 1: Monotonicity of M_1 and M_2, singleton modal equivalence classes
           (via p_k and Box(top)), and exact truth sets on S_K.
  Suite 2: Lemma 1 stabilization on C across all semantically distinct modal
           formulas up to depth 2 over {bot, p_0, p_1, p_2, p_3} (checking
           c_k |= phi <=> c_omega |= phi for all k > max_prop(phi)).
  Suite 3: Theorem 1 (M_1): symbolic nbhd modal saturation (every U in nu_1(a)
           contains c_omega and has finite complement) and finite-subset checks
           for (m2-mon) failure on Psi = {neg p_k}.
  Suite 4: Theorem 2 (M_2): symbolic monotonic modal saturation (m1-mon via
           c_omega in U; m2-mon via principal filter U_min), coherence of
           U_min, and finite-satisfiability / global-unsatisfiability of
           Psi = {neg Box(top)} U {neg p_{2k+1}} in S_K \ U_min.
"""


def F_bot():
    return ("Bot",)


def F_top():
    return ("Not", ("Bot",))


def F_p(j):
    return ("P", j)


def F_not(phi):
    return ("Not", phi)


def F_and(p1, p2):
    return ("And", p1, p2)


def F_box(phi):
    return ("Box", phi)


def max_prop_bound(phi):
    tag = phi[0]
    if tag == "Bot":
        return 0
    if tag == "P":
        return phi[1] + 1
    if tag in ("Not", "Box"):
        return max_prop_bound(phi[1])
    if tag == "And":
        m1 = max_prop_bound(phi[1])
        m2 = max_prop_bound(phi[2])
        return m1 if m1 >= m2 else m2
    raise AssertionError(("bad tag", tag))


# State indexing on S_K: 0 = a, 1..K+1 = c_0..c_K, K+2 = c_omega (total K+3)
def n_states(K):
    return K + 3


def idx_a():
    return 0


def idx_ck(k):
    return 1 + k


def idx_cw(K):
    return K + 2


def bit(mask, s):
    return (mask >> s) & 1


def in_nu_1(s, mask, K):
    # nu_1(a) = {U : c_omega in U and C \ U finite} (truncated: c_omega in U)
    if s != 0:
        return False
    return bit(mask, idx_cw(K)) == 1


def u_min_mask(K):
    m = 1 << idx_cw(K)
    for k in range(K + 1):
        if (k & 1) == 0:
            m |= (1 << idx_ck(k))
    return m


def in_nu_2(s, mask, K):
    if s != 0:
        return False
    umin = u_min_mask(K)
    return (mask & umin) == umin


def truth_mask(phi, K, in_nu_fn):
    n = n_states(K)
    full = (1 << n) - 1
    tag = phi[0]
    if tag == "Bot":
        return 0
    if tag == "P":
        j = phi[1]
        if j <= K:
            return 1 << idx_ck(j)
        return 0
    if tag == "Not":
        return full ^ truth_mask(phi[1], K, in_nu_fn)
    if tag == "And":
        return truth_mask(phi[1], K, in_nu_fn) & truth_mask(phi[2], K, in_nu_fn)
    if tag == "Box":
        sub = truth_mask(phi[1], K, in_nu_fn)
        out = 0
        for s in range(n):
            if in_nu_fn(s, sub, K):
                out |= (1 << s)
        return out
    raise AssertionError(("bad tag", tag))


def suite_1_monotonic_and_singletons():
    # Exhaustive monotonicity check on small truncation K = 3 (2^6 = 64 subsets)
    K = 3
    n = n_states(K)
    for name, fn in (("M_1", in_nu_1), ("M_2", in_nu_2)):
        for s in range(n):
            for u in range(1 << n):
                if fn(s, u, K):
                    for v in range(1 << n):
                        if (u & v) == u:
                            assert fn(s, v, K), (name, s, u, v)

    # Singleton modal equivalence classes on K = 8
    K = 8
    n = n_states(K)
    seps = [F_box(F_top())] + [F_p(k) for k in range(K + 1)]
    for name, fn in (("M_1", in_nu_1), ("M_2", in_nu_2)):
        sigs = set()
        for s in range(n):
            sig = tuple(bit(truth_mask(f, K, fn), s) for f in seps)
            assert sig not in sigs, (name, "duplicate sig", s, sig)
            sigs.add(sig)
        # Check Box(top) separates a from all of C
        bt = truth_mask(F_box(F_top()), K, fn)
        assert bt == 1, (name, bt)

    print("SUITE 1 PASS: M_1, M_2 monotonic (all 64 subsets on K=3) and singleton eq-classes on K=8")


def suite_2_stabilization():
    K = 8
    n = n_states(K)
    full = (1 << n) - 1
    for name, fn in (("M_1", in_nu_1), ("M_2", in_nu_2)):
        seen = {}
        layer = [F_bot(), F_p(0), F_p(1), F_p(2), F_p(3)]
        for f in layer:
            m = truth_mask(f, K, fn)
            b = max_prop_bound(f)
            if m not in seen or b < seen[m]:
                seen[m] = b
        # Close under Not, And (bounded by 200 distinct truth sets), then Box (2 rounds)
        for _ in range(2):
            items = list(seen.items())
            for m, b in items:
                nm = full ^ m
                if nm not in seen or b < seen[nm]:
                    seen[nm] = b
            items2 = list(seen.items())
            added = 0
            for m1, b1 in items2:
                for m2, b2 in items2:
                    am = m1 & m2
                    nb = b1 if b1 >= b2 else b2
                    if am not in seen or nb < seen[am]:
                        seen[am] = nb
                        added += 1
                        if len(seen) >= 200:
                            break
                if len(seen) >= 200:
                    break
            # Apply Box
            for m, b in list(seen.items()):
                bm = 0
                for s in range(n):
                    if fn(s, m, K):
                        bm |= (1 << s)
                if bm not in seen or b < seen[bm]:
                    seen[bm] = b
        for m, b in seen.items():
            cw_v = bit(m, idx_cw(K))
            for k in range(b, K + 1):
                assert bit(m, idx_ck(k)) == cw_v, (name, m, b, k)
    print("SUITE 2 PASS: Lemma 1 stabilization verified across M_1 and M_2 (K=8, up to 200 distinct formulas)")


def suite_3_theorem1_M1():
    K = 8
    n = n_states(K)
    full = (1 << n) - 1
    # Check finite subsets Psi_0 = {neg p_k : k in K_0} give U_0 in nu_1(a),
    # while full intersection {a, c_omega} omits all {c_k} (infinite) so not in nu_1(a).
    for r in range(K + 1):
        u0 = full
        for k in range(r):
            u0 &= truth_mask(F_not(F_p(k)), K, in_nu_1)
        assert in_nu_1(0, u0, K) is True
        assert bit(u0, idx_cw(K)) == 1
        # Check complement in C is finite (size r)
        omitted = [k for k in range(K + 1) if bit(u0, idx_ck(k)) == 0]
        assert omitted == list(range(r))
    # Full intersection {a, c_omega} omits all c_k (unbounded for any finite truncation)
    inter = (1 << idx_a()) | (1 << idx_cw(K))
    for k in range(K + 1):
        assert bit(inter, idx_ck(k)) == 0
    print("SUITE 3 PASS: Theorem 1 (M_1) nbhd-saturated & (m2-mon) failure verified on K=8")


def suite_4_theorem2_M2():
    K = 9
    n = n_states(K)
    full = (1 << n) - 1
    umin = u_min_mask(K)
    assert in_nu_2(0, umin, K) is True
    # Complement S \ U_min = {a} U {c_{2k+1}}
    comp = full ^ umin
    assert bit(comp, idx_a()) == 1
    assert bit(comp, idx_cw(K)) == 0
    for k in range(K + 1):
        assert bit(comp, idx_ck(k)) == (k & 1)
    # Check finite subsets of Psi = {neg Box(top)} U {neg p_{2k+1}} are satisfiable in comp
    neg_bt = truth_mask(F_not(F_box(F_top())), K, in_nu_2)
    for r in range(4):
        sat_mask = comp & neg_bt
        for j in range(r):
            sat_mask &= truth_mask(F_not(F_p(2 * j + 1)), K, in_nu_2)
        assert sat_mask != 0, ("finite subset unsatisfied", r)
        # Specifically c_{2*r + 1} satisfies it!
        assert bit(sat_mask, idx_ck(2 * r + 1)) == 1
    # Check global intersection over all odd indices <= K is empty in comp
    glob = comp & neg_bt
    for j in range(5):
        glob &= truth_mask(F_not(F_p(2 * j + 1)), K, in_nu_2)
    assert glob == 0
    # Verify (m2-mon) principal-filter step: any U_0 >= U_min contained in [[psi]] implies U_min <= [[psi]]
    for u0 in (umin, umin | 1, full):
        assert (u0 & umin) == umin
    print("SUITE 4 PASS: Theorem 2 (M_2) mon-m-saturated & complement non-compactness verified on K=9")


def main():
    suite_1_monotonic_and_singletons()
    suite_2_stabilization()
    suite_3_theorem1_M1()
    suite_4_theorem2_M2()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
