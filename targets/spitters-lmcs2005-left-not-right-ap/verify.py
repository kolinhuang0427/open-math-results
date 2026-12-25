"""Exact, zero-float, division-free verification for:
Spitters (LMCS 1(3:3), 2005; doi:10.2168/LMCS-1(3:3)2005; arXiv:cs/0512009v3),
Section 5 (Conclusions): constructive provability of "every left almost periodic
function on a topological group is right almost periodic".

Checks:
  1. Group axioms, parity homomorphism, A_3 / S_3\\A_3 partition, and exact
     sup-distance separation (>= 1) between even and odd permutations in S_3.
  2. Free group F_omega on countably infinitely many generators {x_0, x_1, ...}:
     reduction, multiplication, inverse, group axioms on a test universe, and
     injective proper binary encoding enc: F_omega -> N_{>=1} with exact decode
     and finite compact balls K_M.
  3. Homomorphism rho_alpha: F_omega -> S_3 and function f_alpha(w) = rho_alpha(w)^{-1}(2)
     for multiple binary sequences alpha (all-zero, single-1, multi-1, alternating):
     - homomorphism property on W x W
     - boundedness (0 <= f_alpha <= 2), norm attainment (f_alpha(e) = 2)
     - exact left almost periodicity via fixed 3-element net {x_0^2, x_0, e}
     - exact left Bohr almost-period covering F_omega = cup_j a_j P^L
     - exact isometry between (F_omega, d_{f_alpha}) and S^{f_alpha}
     - exact LPO-extraction theorem (both directions) on finite right nets
     - finite-prefix adversary check (for any finite net, adversarial alpha_K fails)
     - ambient-precompactness remark: 6 functions h_sigma in C_b(F_omega) cover S^{f_alpha}
     - exact subgroup corollary G_alpha <= S_3 (for single-1 sequences)
     - linear span dimension check for S_{f_alpha} and S^{f_alpha} (exact integer determinant)
"""

from __future__ import annotations

import itertools


# ---------------------------------------------------------------------------
# 1. Symmetric group S_3 on {0, 1, 2} (permutations as 3-tuples p with p[i]=p(i))
# ---------------------------------------------------------------------------

E: tuple[int, int, int] = (0, 1, 2)
C: tuple[int, int, int] = (1, 2, 0)     # 3-cycle (0 1 2)
C2: tuple[int, int, int] = (2, 0, 1)    # 3-cycle (0 2 1)
T: tuple[int, int, int] = (1, 0, 2)     # transposition (0 1), fixes 2

S3: list[tuple[int, int, int]] = sorted(itertools.permutations((0, 1, 2)))


def p_mul(p: tuple[int, int, int], q: tuple[int, int, int]) -> tuple[int, int, int]:
    """Composition (p o q)(i) = p(q(i))."""
    return (p[q[0]], p[q[1]], p[q[2]])


def p_inv(p: tuple[int, int, int]) -> tuple[int, int, int]:
    out = [0, 0, 0]
    for i in range(3):
        out[p[i]] = i
    return (out[0], out[1], out[2])


def p_parity(p: tuple[int, int, int]) -> int:
    """0 for even (in A_3), 1 for odd (in S_3 \\ A_3)."""
    inv_count = 0
    for i in range(3):
        for j in range(i + 1, 3):
            if p[i] > p[j]:
                inv_count += 1
    return inv_count & 1


A3: set[tuple[int, int, int]] = {p for p in S3 if p_parity(p) == 0}
ODD_S3: set[tuple[int, int, int]] = {p for p in S3 if p_parity(p) == 1}


def check_s3() -> None:
    assert len(S3) == 6
    assert A3 == {E, C, C2}
    assert len(ODD_S3) == 3
    assert A3.isdisjoint(ODD_S3)
    assert A3 | ODD_S3 == set(S3)
    assert p_mul(C, C) == C2
    assert p_mul(C, C2) == E
    assert p_mul(T, T) == E
    assert T[2] == 2
    assert p_inv(C2)[2] == 0
    assert p_inv(C)[2] == 1
    assert p_inv(E)[2] == 2
    # Associativity, identity, inverse, parity homomorphism
    for p in S3:
        assert p_mul(E, p) == p and p_mul(p, E) == p
        assert p_mul(p, p_inv(p)) == E and p_mul(p_inv(p), p) == E
        assert p_parity(p_inv(p)) == p_parity(p)
        for q in S3:
            assert p_parity(p_mul(p, q)) == (p_parity(p) ^ p_parity(q))
            for r in S3:
                assert p_mul(p_mul(p, q), r) == p_mul(p, p_mul(q, r))
    # Exact separation between A_3 and S_3 \\ A_3
    min_sep = 10
    for s in A3:
        for u in ODD_S3:
            sep = max(abs(s[j] - u[j]) for j in range(3))
            assert sep >= 1
            if sep < min_sep:
                min_sep = sep
    assert min_sep == 1
    print(f"S3_OK order=6 assoc_triples=216 even_odd_min_sep={min_sep}")


# ---------------------------------------------------------------------------
# 2. Free group F_omega on generators {x_0, x_1, x_2, ...}
#    Signed letters: +(j+1) represents x_j, -(j+1) represents x_j^{-1}.
# ---------------------------------------------------------------------------

Word = tuple[int, ...]


def w_reduce(raw: list[int] | tuple[int, ...]) -> Word:
    stack: list[int] = []
    for lit in raw:
        assert lit != 0
        if stack and stack[-1] == -lit:
            stack.pop()
        else:
            stack.append(lit)
    return tuple(stack)


def w_is_reduced(w: Word) -> bool:
    for i, lit in enumerate(w):
        if lit == 0:
            return False
        if i > 0 and w[i - 1] == -lit:
            return False
    return True


def w_mul(u: Word, v: Word) -> Word:
    return w_reduce(u + v)


def w_inv(u: Word) -> Word:
    return tuple(-lit for lit in reversed(u))


def letter_to_pos(lit: int) -> int:
    """Bijection Z\\{0} -> N_{>=1}: 1->1, -1->2, 2->3, -2->4, ..."""
    assert lit != 0
    if lit > 0:
        return (lit << 1) - 1
    return (-lit) << 1


def pos_to_letter(c: int) -> int:
    """Inverse bijection N_{>=1} -> Z\\{0}."""
    assert c >= 1
    if (c & 1) == 1:
        return (c + 1) >> 1
    return -(c >> 1)


def w_enc(w: Word) -> int:
    """Prefix-free positive binary encoding enc: F_omega -> N_{>=1}.
    bits = '1' + concat('1'^letter_to_pos(lit) + '0' for lit in w)
    """
    assert w_is_reduced(w)
    parts = ["1"]
    for lit in w:
        parts.append("1" * letter_to_pos(lit) + "0")
    return int("".join(parts), 2)


def w_dec(m: int) -> Word | None:
    """Exact decoder from N_{>=1} to reduced Word, or None if invalid code."""
    if m < 1:
        return None
    bits = bin(m)[2:]
    assert bits[0] == "1"
    rest = bits[1:]
    if rest == "":
        return ()
    if rest[-1] != "0":
        return None
    letters: list[int] = []
    run = 0
    for ch in rest:
        if ch == "1":
            run += 1
        else:
            if run == 0:
                return None
            letters.append(pos_to_letter(run))
            run = 0
    assert run == 0
    w = tuple(letters)
    if not w_is_reduced(w):
        return None
    return w


def ball_k(M: int) -> list[Word]:
    """Finite compact ball K_M = {w in F_omega : enc(w) <= M}."""
    out: list[Word] = []
    for m in range(1, M + 1):
        w = w_dec(m)
        if w is not None:
            out.append(w)
    return out


# Fixed reference elements a_0 = x_0^2, a_1 = x_0, a_2 = e
W_E: Word = ()
W_A0: Word = (1, 1)   # x_0^2: rho(a0)^{-1}(2) = c(2) = 0
W_A1: Word = (1,)     # x_0:   rho(a1)^{-1}(2) = c^2(2) = 1
W_A2: Word = ()       # e:     rho(a2)^{-1}(2) = e(2) = 2
A_NET: tuple[Word, Word, Word] = (W_A0, W_A1, W_A2)

# Bohr covering representatives b_j hitting rho(b_j)(2) = j:
# c(2)=0 -> x_0, c^2(2)=1 -> x_0^2, e(2)=2 -> e
BOHR_NET: tuple[Word, Word, Word] = ((1,), (1, 1), ())


def make_test_universe() -> list[Word]:
    """All reduced words of length <= 3 over {x_0, x_1, x_2, x_3} and inverses,
    plus a few longer words using x_4, x_5, x_7, x_10 to test arbitrary indices.
    """
    alpha_lits = [1, -1, 2, -2, 3, -3, 4, -4]
    words: set[Word] = {()}
    frontier: list[Word] = [()]
    for _depth in range(3):
        nxt: list[Word] = []
        for w in frontier:
            for lit in alpha_lits:
                if w and w[-1] == -lit:
                    continue
                nw = w + (lit,)
                if nw not in words:
                    words.add(nw)
                    nxt.append(nw)
        frontier = nxt
    extras = [
        (5,), (-5,), (6,), (-6,), (8,), (-8,), (11,), (-11,),
        (1, 5), (5, 1), (1, 1, 5), (1, 1, -5), (2, -1, 6, -2),
        (1, 2, -1, -2), (1, 11, -11, -1), (1, 1, 1),
    ]
    for w in extras:
        words.add(w_reduce(w))
    return sorted(words, key=lambda w: (len(w), w))


def check_free_group(W: list[Word]) -> None:
    # Letter bijection round-trip
    for lit in range(-20, 21):
        if lit == 0:
            continue
        assert pos_to_letter(letter_to_pos(lit)) == lit
    for c in range(1, 41):
        assert letter_to_pos(pos_to_letter(c)) == c

    # Encoding / decoding round-trip & injectivity on W
    seen_codes: set[int] = set()
    for w in W:
        assert w_is_reduced(w)
        assert w_reduce(w) == w
        code = w_enc(w)
        assert code >= 1
        assert code not in seen_codes
        seen_codes.add(code)
        assert w_dec(code) == w

    # Compact ball K_M check for M = 256
    km = ball_k(256)
    assert () in km
    assert (1,) in km and (-1,) in km and (1, 1) in km
    for w in km:
        assert w_enc(w) <= 256
        assert w_dec(w_enc(w)) == w
    # Every valid code in 1..256 is in km
    km_set = set(km)
    for m in range(1, 257):
        d = w_dec(m)
        if d is not None:
            assert d in km_set
            assert w_enc(d) == m

    # Group axioms on sample slice
    sample = W[:80]
    for u in sample:
        assert w_mul(W_E, u) == u and w_mul(u, W_E) == u
        assert w_mul(u, w_inv(u)) == W_E and w_mul(w_inv(u), u) == W_E
        for v in sample[:30]:
            # Check (uv)^{-1} = v^{-1} u^{-1}
            assert w_inv(w_mul(u, v)) == w_mul(w_inv(v), w_inv(u))
            for z in sample[:12]:
                assert w_mul(w_mul(u, v), z) == w_mul(u, w_mul(v, z))

    print(
        f"FREE_GROUP_OK universe={len(W)} ball_256={len(km)} "
        f"enc_e={w_enc(())} enc_x0={w_enc((1,))} enc_x0sq={w_enc((1, 1))}"
    )


# ---------------------------------------------------------------------------
# 3. Homomorphism rho_alpha: F_omega -> S_3 and function f_alpha
# ---------------------------------------------------------------------------

def rho_letter(alpha_fn, lit: int) -> tuple[int, int, int]:
    idx = abs(lit)
    if idx == 1:
        base = C
    else:
        k = idx - 2
        val = alpha_fn(k)
        assert val in (0, 1)
        base = T if val == 1 else E
    return base if lit > 0 else p_inv(base)


def rho(alpha_fn, w: Word) -> tuple[int, int, int]:
    acc = E
    for lit in w:
        acc = p_mul(acc, rho_letter(alpha_fn, lit))
    return acc


def f_alpha(alpha_fn, w: Word) -> int:
    return p_inv(rho(alpha_fn, w))[2]


def net_cutoff_K(net: list[Word]) -> int:
    """Return K = max({0} U {k + 1 : +/-(k+2) occurs in some b in net})."""
    K = 0
    for b in net:
        for lit in b:
            idx = abs(lit)
            if idx >= 2:
                cand = idx - 1  # (idx - 2) + 1
                if cand > K:
                    K = cand
    return K


def decide_lpo_from_right_net(alpha_fn, net: list[Word]) -> tuple[str, int | None]:
    K = net_cutoff_K(net)
    for k in range(K):
        if alpha_fn(k) == 1:
            return ("exists", k)
    return ("forall_zero", None)


def det3(m: list[list[int]]) -> int:
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def check_alpha_family(W: list[Word]) -> None:
    cases: list[tuple[str, object, int | None]] = [
        ("all_zero", lambda k: 0, None),
        ("single_0", lambda k: 1 if k == 0 else 0, 0),
        ("single_1", lambda k: 1 if k == 1 else 0, 1),
        ("single_2", lambda k: 1 if k == 2 else 0, 2),
        ("single_5", lambda k: 1 if k == 5 else 0, 5),
        ("single_10", lambda k: 1 if k == 10 else 0, 10),
        ("pair_0_3", lambda k: 1 if k in (0, 3) else 0, 0),
        ("triple_2_4_7", lambda k: 1 if k in (2, 4, 7) else 0, 2),
        ("alternating", lambda k: k & 1, 1),
    ]

    # Precompute a dense subset for exhaustive W x W checks
    W_sub = W[:120]
    total_hom_pairs = 0
    total_left_pairs = 0
    total_iso_pairs = 0

    for name, alpha_fn, first_one in cases:
        # Check reference elements
        for j, aj in enumerate(A_NET):
            assert p_inv(rho(alpha_fn, aj))[2] == j
        for j, bj in enumerate(BOHR_NET):
            assert rho(alpha_fn, bj)[2] == j

        # Homomorphism check on W_sub x W_sub (and all extras vs A_NET)
        for u in W_sub:
            ru = rho(alpha_fn, u)
            fu = f_alpha(alpha_fn, u)
            assert fu in (0, 1, 2)
            assert rho(alpha_fn, w_inv(u)) == p_inv(ru)
            for v in W_sub:
                assert rho(alpha_fn, w_mul(u, v)) == p_mul(ru, rho(alpha_fn, v))
                total_hom_pairs += 1
        assert f_alpha(alpha_fn, W_E) == 2

        # Exact left almost periodicity with fixed 3-element net A_NET
        for s in W:
            j = p_inv(rho(alpha_fn, s))[2]
            aj = A_NET[j]
            for w in W_sub:
                assert f_alpha(alpha_fn, w_mul(s, w)) == f_alpha(alpha_fn, w_mul(aj, w))
                total_left_pairs += 1
            # Left Bohr almost-period decomposition: s = b_r * p with T_p f = f
            r = rho(alpha_fn, s)[2]
            br = BOHR_NET[r]
            p = w_mul(w_inv(br), s)
            assert w_mul(br, p) == s
            assert rho(alpha_fn, p) in (E, T)
            for w in W_sub[:25]:
                assert f_alpha(alpha_fn, w_mul(p, w)) == f_alpha(alpha_fn, w)

        # Exact isometry: d_{f_alpha}(u, v) = max_{w in W} |f(wu)-f(wv)| = max_j |f(a_j u)-f(a_j v)|
        for u in W_sub[:40]:
            for v in W_sub[:40]:
                d_net = max(abs(f_alpha(alpha_fn, w_mul(aj, u)) - f_alpha(alpha_fn, w_mul(aj, v))) for aj in A_NET)
                d_full = max(abs(f_alpha(alpha_fn, w_mul(w, u)) - f_alpha(alpha_fn, w_mul(w, v))) for w in W_sub[:40])
                d_perm = max(abs(p_inv(rho(alpha_fn, u))[j] - p_inv(rho(alpha_fn, v))[j]) for j in range(3))
                assert d_net == d_full == d_perm
                total_iso_pairs += 1

        # Ambient precompactness check: 6 functions h_sigma(w) = sigma(f_alpha(w)) cover S^{f_alpha}
        for s in W:
            sig = p_inv(rho(alpha_fn, s))
            assert sig in S3
            for w in W_sub[:25]:
                assert f_alpha(alpha_fn, w_mul(w, s)) == sig[f_alpha(alpha_fn, w)]

        # Converse exact right net check (using first_one witness from LPO)
        if first_one is None:
            right_net = list(A_NET)
            assert len(right_net) == 3
        else:
            xk = (first_one + 2,)
            right_net = [(), (1,), (1, 1), xk, (1,) + xk, (1, 1) + xk]
            assert len(right_net) == 6
        for s in W:
            matches = [
                b for b in right_net
                if all(f_alpha(alpha_fn, w_mul(w, s)) == f_alpha(alpha_fn, w_mul(w, b)) for w in A_NET)
            ]
            assert len(matches) >= 1
            b0 = matches[0]
            # Exact pointwise agreement on all of W_sub
            for w in W_sub[:25]:
                assert f_alpha(alpha_fn, w_mul(w, s)) == f_alpha(alpha_fn, w_mul(w, b0))

        # LPO extraction check on the valid right_net
        tag, wit = decide_lpo_from_right_net(alpha_fn, right_net)
        if first_one is None:
            assert tag == "forall_zero" and wit is None
            # Verify every b in right_net has rho(b) in A_3
            assert all(rho(alpha_fn, b) in A3 for b in right_net)
        else:
            assert tag == "exists" and wit is not None and alpha_fn(wit) == 1

    # Linear independence of {T_{a_0} f, T_{a_1} f, T_{a_2} f}
    mat = [[p_inv(rho(lambda k: 0, w_mul(A_NET[i], A_NET[j])))[2] for j in range(3)] for i in range(3)]
    assert det3(mat) == -9

    print(
        f"ALPHA_FAMILY_OK cases={len(cases)} hom_pairs={total_hom_pairs} "
        f"left_pairs={total_left_pairs} iso_pairs={total_iso_pairs} det3_span={det3(mat)}"
    )


# ---------------------------------------------------------------------------
# 4. Finite-prefix adversary verification of LPO extraction
# ---------------------------------------------------------------------------

def check_adversary_and_subgroup() -> None:
    candidate_nets: list[list[Word]] = [
        [()],
        list(A_NET),
        [(), (1,), (1, 1), (2,), (1, 2), (1, 1, 2)],
        [(2,), (3,), (4,), (1, 5, -2, 3)],
        [(1, 10, -1, 11)],
        [(1, 2, -1, -2), (3, -4, 5)],
    ]
    checked = 0
    for net in candidate_nets:
        K = net_cutoff_K(net)
        # Adversarial sequence: 0 on 0..K-1, 1 at K, 0 elsewhere
        alpha_adv = lambda k, target=K: 1 if k == target else 0
        tag, wit = decide_lpo_from_right_net(alpha_adv, net)
        assert tag == "forall_zero" and wit is None
        # Every b in net lands in A_3
        for b in net:
            assert rho(alpha_adv, b) in A3
        # Witness s = x_{K+1} = (K + 2,) is strictly >= 1 away from every T^b f on A_NET
        s = (K + 2,)
        assert rho(alpha_adv, s) == T
        for b in net:
            dist = max(
                abs(f_alpha(alpha_adv, w_mul(aj, s)) - f_alpha(alpha_adv, w_mul(aj, b)))
                for aj in A_NET
            )
            assert dist >= 1
        checked += 1

    # Explicit subgroup corollary G_alpha <= S_3 (represented as decidable subset of N)
    # Elements: 0->E, 1->C, 2->C2, and 3k+3+r -> (T, C*T, C^2*T)[r] iff alpha(k)=1
    odd_imgs = (T, p_mul(C, T), p_mul(C2, T))
    assert set(odd_imgs) == ODD_S3

    def g_mem(alpha_fn, n: int) -> bool:
        if n in (0, 1, 2):
            return True
        if n < 3:
            return False
        # Avoid division: subtract 3 repeatedly
        rem = n - 3
        k = 0
        while rem >= 3:
            rem -= 3
            k += 1
        return alpha_fn(k) == 1

    def g_pi(n: int) -> tuple[int, int, int]:
        if n == 0:
            return E
        if n == 1:
            return C
        if n == 2:
            return C2
        rem = n - 3
        while rem >= 3:
            rem -= 3
        return odd_imgs[rem]

    for k0 in (None, 0, 3):
        alpha_s = (lambda k, t=k0: 1 if (t is not None and k == t) else 0)
        elems = [n for n in range(20) if g_mem(alpha_s, n)]
        expected_len = 3 if k0 is None else 6
        assert len(elems) == expected_len
        # Check closure under multiplication and inverse via S_3 image
        img_set = {g_pi(n) for n in elems}
        assert len(img_set) == expected_len  # injective!
        for p in img_set:
            assert p_inv(p) in img_set
            for q in img_set:
                assert p_mul(p, q) in img_set
        # Left translates equal {T_0, T_1, T_2}
        for s_p in img_set:
            j = p_inv(s_p)[2]
            aj_p = g_pi((2, 1, 0)[j])
            for x_p in img_set:
                assert p_inv(p_mul(s_p, x_p))[2] == p_inv(p_mul(aj_p, x_p))[2]
        # If k0 is not None, odd element differs from all A_3 elements on {2, 1, 0}
        if k0 is not None:
            for e_p in A3:
                assert any(p_inv(p_mul(g_pi(j), T))[2] != p_inv(p_mul(g_pi(j), e_p))[2] for j in (2, 1, 0))

    print(f"ADVERSARY_AND_SUBGROUP_OK nets={checked} subgroup_cases=3")


def main() -> None:
    check_s3()
    W = make_test_universe()
    check_free_group(W)
    check_alpha_family(W)
    check_adversary_and_subgroup()
    print("ALL_OK")


if __name__ == "__main__":
    main()
