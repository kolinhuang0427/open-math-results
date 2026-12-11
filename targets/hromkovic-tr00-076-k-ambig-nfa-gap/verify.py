"""Exact pure-stdlib verification suite for PROOF.md.

Verifies Lemmas 1-3, Theorems 4-5, Lemmas 6-9, and Theorem 3 arithmetic
using only exact int, Fraction, itertools, and exact integer math.comb.
"""

from fractions import Fraction
import itertools
from math import comb


def ipow(base, exp):
    """Exact integer exponentiation without ** or pow()."""
    result = 1
    for _ in range(exp):
        result *= base
    return result


def fpow(base, exp):
    """Exact Fraction exponentiation without ** or pow()."""
    result = Fraction(1, 1)
    for _ in range(exp):
        result *= base
    return result


def fdiv(a, b):
    """Exact Fraction division without /."""
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def ceil_div(num, den):
    """Exact ceiling division for positive integers."""
    return (num + den - 1) // den


def ceil_frac(q):
    """Exact ceiling of a nonnegative Fraction."""
    return (q.numerator + q.denominator - 1) // q.denominator


def floor_frac(q):
    """Exact floor of a Fraction."""
    return q.numerator // q.denominator


def build_tl_terms(s, ell):
    """Build all s^(s+1) DNF terms T_{j, i, pi} for TL_s (Lemma 1)."""
    cell_bits = 2 + (s - 1) * ell
    terms = []
    for j in range(s):
        other_cols = [c for c in range(s) if c != j]
        for i in range(s):
            for pi_tuple in itertools.product(range(s), repeat=s - 1):
                cons = {}
                # m_{i', j} = 1 for all i' in [s]
                for r_idx in range(s):
                    base = (j * s + r_idx) * cell_bits
                    cons[base + 0] = 1
                # f_{i', j} = 0 for all i' < i
                for r_idx in range(i):
                    base = (j * s + r_idx) * cell_bits
                    cons[base + 1] = 0
                # f_{i, j} = 1
                base_ij = (j * s + i) * cell_bits
                cons[base_ij + 1] = 1
                # p_{i, j} = enc(pi)
                bit_pos = base_ij + 2
                for target_row in pi_tuple:
                    for b_idx in range(ell):
                        shift = ell - 1 - b_idx
                        cons[bit_pos] = (target_row >> shift) & 1
                        bit_pos += 1
                # m_{pi(j'), j'} = 0 for all j' != j
                for col_other, target_row in zip(other_cols, pi_tuple):
                    base_other = (col_other * s + target_row) * cell_bits
                    cons[base_other + 0] = 0
                terms.append(((j, i, pi_tuple), cons))
    return terms


def eval_dnf_count(terms, bits):
    """Return number of satisfied DNF terms on bit tuple."""
    cnt = 0
    for _, cons in terms:
        ok = True
        for k, v in cons.items():
            if bits[k] != v:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def encode_cell(m_bit, f_bit, pi_tuple, s, ell):
    """Encode a single cell of TL_s into 2 + (s-1)*ell bits."""
    out = [m_bit, f_bit]
    if pi_tuple is None:
        out.extend([0] * ((s - 1) * ell))
    else:
        for target_row in pi_tuple:
            for b_idx in range(ell):
                shift = ell - 1 - b_idx
                out.append((target_row >> shift) & 1)
    return tuple(out)


def encode_matrix(cells, s, ell):
    """Flatten s x s cell dictionary (i, j) -> cell_bits into N_0-bit tuple."""
    bits = []
    for j in range(s):
        for i in range(s):
            bits.extend(cells[(i, j)])
    return tuple(bits)


def suite1_lemma1_tl_dnf():
    """Suite 1: Verify Lemma 1 (exact width, term count, unambiguity, supports)."""
    # Part 1a: s = 2, ell = 1, N_0 = 12 (exhaustive over all 2^12 inputs)
    s, ell = 2, 1
    n0 = s * s * (2 + (s - 1) * ell)
    assert n0 == 12
    terms2 = build_tl_terms(s, ell)
    assert len(terms2) == ipow(s, s + 1)
    w_max2 = (3 + ell) * s - ell - 1
    for (j, i, _), cons in terms2:
        expected_w = (2 + ell) * s + (i + 1) - ell - 1
        assert len(cons) == expected_w and len(cons) <= w_max2

    # Pairwise incompatibility for s = 2
    for a in range(len(terms2)):
        c1 = terms2[a][1]
        for b in range(a + 1, len(terms2)):
            c2 = terms2[b][1]
            assert any(k in c2 and c1[k] != c2[k] for k in c1)

    # Exhaustive check over all 2^12 = 4096 inputs
    ones_count = 0
    for bits in itertools.product((0, 1), repeat=n0):
        cnt = eval_dnf_count(terms2, bits)
        assert cnt in (0, 1)
        ones_count += cnt
    assert ones_count > 0

    # Part 1b: s = 4, ell = 2, N_0 = 128 (all 1024 terms & all 523,776 pairs)
    s4, ell4 = 4, 2
    n0_4 = s4 * s4 * (2 + (s4 - 1) * ell4)
    assert n0_4 == 128
    terms4 = build_tl_terms(s4, ell4)
    assert len(terms4) == ipow(s4, s4 + 1)
    w_max4 = (3 + ell4) * s4 - ell4 - 1
    masks4 = []
    for (j, i, _), cons in terms4:
        expected_w = (2 + ell4) * s4 + (i + 1) - ell4 - 1
        assert len(cons) == expected_w and len(cons) <= w_max4
        pos_m = 0
        neg_m = 0
        for idx, val in cons.items():
            if val == 1:
                pos_m |= 1 << idx
            else:
                neg_m |= 1 << idx
        masks4.append((pos_m, neg_m))
    for a in range(len(masks4)):
        p1, n1 = masks4[a]
        for b in range(a + 1, len(masks4)):
            p2, n2 = masks4[b]
            assert ((p1 & n2) | (p2 & n1)) != 0

    # Verify supports of X, Y_t, Z for s = 4 on representative structured samples
    zero_cell = encode_cell(0, 0, None, s4, ell4)
    one_cell = encode_cell(1, 0, None, s4, ell4)
    for r_vec in [(0, 1, 2, 3), (3, 3, 0, 1), (2, 0, 2, 0)]:
        # X sample
        cells_x = {
            (i, j): zero_cell if i == r_vec[j] else one_cell
            for j in range(s4) for i in range(s4)
        }
        assert eval_dnf_count(terms4, encode_matrix(cells_x, s4, ell4)) == 0
        # Y_t samples for t = 2, 3, 4
        for t in (2, 3, 4):
            for jstar in range(s4):
                cells_y = dict(cells_x)
                for i in range(s4):
                    cells_y[(i, jstar)] = zero_cell if i < t else one_cell
                assert eval_dnf_count(terms4, encode_matrix(cells_y, s4, ell4)) == 0
        # Z samples for all jstar
        for jstar in range(s4):
            cells_z = dict(cells_x)
            pi_tuple = tuple(r_vec[c] for c in range(s4) if c != jstar)
            cells_z[(r_vec[jstar], jstar)] = encode_cell(1, 1, pi_tuple, s4, ell4)
            assert eval_dnf_count(terms4, encode_matrix(cells_z, s4, ell4)) == 1

    print("[OK] Suite 1: Lemma 1 (TL_2 all 4096 inputs, TL_4 all 1024 terms & 523776 pairs, supports)")


def suite2_lemma2_conjunction_bound():
    """Suite 2: Verify Lemma 2 exhaustively on s=2 bit-level and s=4,6 column-level."""
    # Part 2a: s = 2, t = 2 exact bit-level distributions over 12 bits
    s, ell, t = 2, 1, 2
    terms2 = build_tl_terms(s, ell)
    zero_c = encode_cell(0, 0, None, s, ell)
    one_c = encode_cell(1, 0, None, s, ell)

    dist_x = {}
    for r0 in range(s):
        for r1 in range(s):
            cells = {
                (i, j): zero_c if i == (r0 if j == 0 else r1) else one_c
                for j in range(s) for i in range(s)
            }
            b = encode_matrix(cells, s, ell)
            assert eval_dnf_count(terms2, b) == 0
            dist_x[b] = dist_x.get(b, Fraction(0, 1)) + Fraction(1, s * s)

    dist_y = {}
    denom_y = s * comb(s, t) * s
    for jstar in range(s):
        for aset in itertools.combinations(range(s), t):
            for rother in range(s):
                cells = {}
                for j in range(s):
                    for i in range(s):
                        if j == jstar:
                            cells[(i, j)] = zero_c if i in aset else one_c
                        else:
                            cells[(i, j)] = zero_c if i == rother else one_c
                b = encode_matrix(cells, s, ell)
                assert eval_dnf_count(terms2, b) == 0
                dist_y[b] = dist_y.get(b, Fraction(0, 1)) + Fraction(1, denom_y)

    dist_z = {}
    for r0 in range(s):
        for r1 in range(s):
            for jstar in range(s):
                cells = {
                    (i, j): zero_c if i == (r0 if j == 0 else r1) else one_c
                    for j in range(s) for i in range(s)
                }
                rstar = r0 if jstar == 0 else r1
                rother = r1 if jstar == 0 else r0
                cells[(rstar, jstar)] = encode_cell(1, 1, (rother,), s, ell)
                b = encode_matrix(cells, s, ell)
                assert eval_dnf_count(terms2, b) == 1
                dist_z[b] = dist_z.get(b, Fraction(0, 1)) + Fraction(1, s * s * s)

    assert sum(dist_x.values(), Fraction(0, 1)) == Fraction(1, 1)
    assert sum(dist_y.values(), Fraction(0, 1)) == Fraction(1, 1)
    assert sum(dist_z.values(), Fraction(0, 1)) == Fraction(1, 1)

    # Exhaustive check over ALL bit-level conjunctions of width 0..4 (9969 conjunctions)
    checked = 0
    for w in range(5):
        factor = Fraction(1, 1) - Fraction((t - 1) * w, s * (s - 1))
        for idxs in itertools.combinations(range(12), w):
            for vals in itertools.product((0, 1), repeat=w):
                px = sum(
                    (p for b, p in dist_x.items() if all(b[k] == v for k, v in zip(idxs, vals))),
                    Fraction(0, 1),
                )
                py = sum(
                    (p for b, p in dist_y.items() if all(b[k] == v for k, v in zip(idxs, vals))),
                    Fraction(0, 1),
                )
                pz = sum(
                    (p for b, p in dist_z.items() if all(b[k] == v for k, v in zip(idxs, vals))),
                    Fraction(0, 1),
                )
                pw = Fraction(1, t) * py + Fraction(t - 1, t) * pz
                assert pw >= factor * px
                checked += 1
    assert checked == 9969

    # Part 2b: Exhaustive combinatorial identities & column-type check for s = 4, 6 and all t = 2..s
    col_checks = 0
    for s_val in (4, 6):
        for t_val in range(2, s_val + 1):
            denom = comb(s_val - 1, t_val - 1)
            # Check exact binomial identity and union bound for all 0 <= b_j <= s_val - 1
            for bj in range(s_val):
                lhs_0 = Fraction(comb(s_val - bj, t_val), comb(s_val, t_val))
                num_inner = comb(s_val - 1 - bj, t_val - 1) if (s_val - 1 - bj) >= (t_val - 1) else 0
                rhs_0 = Fraction(s_val - bj, s_val) * Fraction(num_inner, denom)
                assert lhs_0 == rhs_0
                assert Fraction(num_inner, denom) >= Fraction(1, 1) - Fraction((t_val - 1) * bj, s_val - 1)

            valid_cols = [
                (aj, bj)
                for aj in (0, 1)
                for bj in range(s_val)
                if aj + bj <= s_val
            ]
            for col_types in itertools.combinations_with_replacement(valid_cols, s_val):
                a_tot = sum(x[0] for x in col_types)
                b_tot = sum(x[1] for x in col_types)
                ratio_y = Fraction(0, 1)
                for aj, bj in col_types:
                    num = comb(s_val - 1 - bj, t_val - 1) if (s_val - 1 - bj) >= (t_val - 1) else 0
                    ratio_y += Fraction((1 + (t_val - 1) * aj) * num, s_val * denom)
                ratio_z = Fraction(s_val - a_tot, s_val)
                ratio_w = Fraction(1, t_val) * ratio_y + Fraction(t_val - 1, t_val) * ratio_z
                bound = Fraction(1, 1) - Fraction((t_val - 1) * b_tot, s_val * (s_val - 1))
                assert ratio_w >= bound
                col_checks += 1

    print(f"[OK] Suite 2: Lemma 2 (9969 bit-level conjunctions at s=2, {col_checks} column multisets at s=4,6)")


def suite3_lemma3_ring_identity():
    """Suite 3: Verify Lemma 3 multilinear ring identity and sign condition."""
    for r in range(2, 8):
        test_cases = [
            [(Fraction(0, 1), Fraction(0, 1))] * r,
            [(Fraction(0, 1), Fraction(1, 1))] * r,
            [(Fraction(1, 1), Fraction(1, 1))] * r,
            [(Fraction(i, r + 2), Fraction(i + 1, r + 2)) for i in range(r)],
            [
                (Fraction(0, 1), Fraction(3, 5)) if i % 2 == 0 else (Fraction(2, 7), Fraction(5, 7))
                for i in range(r)
            ],
            # Unordered/negative entries to verify algebraic polynomial identity universally
            [(Fraction(i - 2, 3), Fraction(1 - i, 5)) for i in range(r)],
        ]
        for idx, pairs in enumerate(test_cases):
            alphas = [p[0] for p in pairs]
            omegas = [p[1] for p in pairs]
            prod_a = Fraction(1, 1)
            prod_w = Fraction(1, 1)
            for a, w in pairs:
                prod_a *= a
                prod_w *= w
            sum_term = Fraction(0, 1)
            for i in range(r):
                term = omegas[i]
                for j in range(r):
                    if j != i:
                        term *= alphas[j]
                sum_term += term
            lhs = prod_w - sum_term + (r - 1) * prod_a
            rhs = Fraction(0, 1)
            for sz in range(2, r + 1):
                for subset in itertools.combinations(range(r), sz):
                    sset = set(subset)
                    term = Fraction(1, 1)
                    for i in range(r):
                        term *= (omegas[i] - alphas[i]) if i in sset else alphas[i]
                    rhs += term
            assert lhs == rhs
            if idx < 5:
                assert lhs >= Fraction(0, 1)
    print("[OK] Suite 3: Lemma 3 exact multilinear ring identity verified for r=2..7")


def suite4_theorems4_5_dual_slacks():
    """Suite 4: Exact rational verification of Theorem 4 and Theorem 5 inequalities."""
    # Theorem 4 verification for k = 1..6
    for k in range(1, 7):
        r = k + 1
        t = 2 * r
        c = Fraction(1, 1) - Fraction(1, 4 * r * r)
        eps = Fraction(1, 8 * r)
        # Pick smallest power of 2 s with d = floor(s(s-1)/(8 r^3)) >= 1 and s >= t
        s = 2
        while s < t or (s * (s - 1)) // (8 * r * r * r) < 1:
            s *= 2
        d = (s * (s - 1)) // (8 * r * r * r)
        assert Fraction(1, 1) - Fraction((t - 1) * d, s * (s - 1)) >= c
        c_rm1 = fpow(c, r - 1)
        c_r = c_rm1 * c
        assert c_rm1 >= Fraction(1, 1) - Fraction(r - 1, 4 * r * r)
        assert r * c_rm1 * Fraction(t - 1, t) > Fraction(r, 1) - Fraction(3, 4)
        eps_coeff = (r - 1) * c_r + r * c_rm1 * Fraction(t - 1, t) + Fraction(1, 1)
        assert eps_coeff < Fraction(2 * r, 1)
        # Exact lower bound on <Psi_0, h> must be strictly positive (contradicting <= 0)
        exact_lb = (
            r * c_rm1 * Fraction(t - 1, t) * (Fraction(1, 1) - eps)
            - (r - 1) * c_r * eps
            - Fraction(r - 1, 1)
            - eps
        )
        assert exact_lb > Fraction(0, 1)

    # Theorem 5 verification for k = 1..5 and rational gamma'
    for k in range(1, 6):
        r = k + 1
        thresh = Fraction(k, 2 * r)
        for gp in (Fraction(1, 10), Fraction(1, 20), Fraction(1, 100)):
            theta = thresh - gp
            assert theta > Fraction(0, 1)
            t = ceil_frac(fdiv(Fraction(2 * r, 1), gp))
            s = 2
            while s < t or floor_frac(fdiv(gp * s * (s - 1), Fraction(2 * r * r * t, 1))) < 1:
                s *= 2
            d = floor_frac(fdiv(gp * s * (s - 1), Fraction(2 * r * r * t, 1)))
            c = Fraction(1, 1) - fdiv(gp, Fraction(2 * r * r, 1))
            assert Fraction(1, 1) - Fraction((t - 1) * d, s * (s - 1)) >= c
            c_rm1 = fpow(c, r - 1)
            c_r = c_rm1 * c
            assert r * c_rm1 * Fraction(t - 1, t) > Fraction(r, 1) - gp
            exact_lb = (
                r * c_rm1 * Fraction(t - 1, t) * (Fraction(1, 1) - theta)
                - (r - 1) * c_r * theta
                - (Fraction(1, 1) + theta)
            )
            assert exact_lb > Fraction(0, 1)

    print("[OK] Suite 4: Theorems 4 & 5 exact dual-certificate inequalities & margins verified")


def build_lifted_nfa(dnf_terms, n0, b, r):
    """Build the exact single-initial epsilon-free r-ambiguous NFA of Lemma 6."""
    big_n = r * n0
    half_len = b * big_n
    total_len = 2 * half_len
    q0 = ("START",)
    transitions = {}  # (state, bit) -> set of next states
    accepting = set()
    states = {q0}

    def add_edge(u, bit, v):
        states.add(u)
        states.add(v)
        transitions.setdefault((u, bit), set()).add(v)

    for p in range(r):
        for term_id, cons in enumerate(dnf_terms):
            beta = (p, term_id)
            rel_vars = sorted(cons.keys())
            w = len(rel_vars)
            # Map x-positions (1..half_len) to (rel_idx, bit_in_block)
            x_pos_map = {}
            y_pos_map = {}
            for q_idx, var_u in enumerate(rel_vars):
                for m in range(b):
                    pos_x = (p * n0 + var_u) * b + m + 1
                    pos_y = half_len + pos_x
                    x_pos_map[pos_x] = (q_idx, m)
                    y_pos_map[pos_y] = (q_idx, m, cons[var_u])

            # Build layer by layer from t = 0..total_len-1
            curr_layer = {("BRANCH_START", beta): (0, ())}
            for t_step in range(total_len):
                pos = t_step + 1
                next_layer = {}
                for st_key, info in curr_layer.items():
                    src = q0 if t_step == 0 else st_key
                    if pos <= half_len:
                        # X-half
                        _, sigma = info
                        for bit in (0, 1):
                            if pos in x_pos_map:
                                nsigma = sigma + (bit,)
                            else:
                                nsigma = sigma
                            dst = (beta, pos, nsigma)
                            add_edge(src, bit, dst)
                            next_layer[dst] = (0, nsigma)
                    else:
                        # Y-half
                        acc, sigma = info
                        for bit in (0, 1):
                            if pos in y_pos_map:
                                q_idx, m, target_c = y_pos_map[pos]
                                x_bit = sigma[q_idx * b + m]
                                nacc = acc ^ (x_bit & bit)
                                if m == b - 1:
                                    if nacc != target_c:
                                        continue
                                    dst = (beta, pos, sigma, 0)
                                    add_edge(src, bit, dst)
                                    next_layer[dst] = (0, sigma)
                                else:
                                    dst = (beta, pos, sigma, nacc)
                                    add_edge(src, bit, dst)
                                    next_layer[dst] = (nacc, sigma)
                            else:
                                dst = (beta, pos, sigma, 0)
                                add_edge(src, bit, dst)
                                next_layer[dst] = (0, sigma)
                curr_layer = next_layer
            for st_key in curr_layer:
                accepting.add(st_key)

    return q0, states, transitions, accepting, half_len, total_len


def count_accepting_runs(q0, transitions, accepting, word):
    """Exact DP counting accepting runs of NFA on word."""
    counts = {q0: 1}
    for bit in word:
        nxt = {}
        for st, c in counts.items():
            for dst in transitions.get((st, bit), ()):
                nxt[dst] = nxt.get(dst, 0) + c
        counts = nxt
        if not counts:
            return 0
    return sum(c for st, c in counts.items() if st in accepting)


def eval_ip_gadget(x_bits, y_bits, b, total_vars):
    """Evaluate inner-product gadget g^N(X, Y) mod 2."""
    out = []
    for u in range(total_vars):
        acc = 0
        base = u * b
        for m in range(b):
            acc ^= x_bits[base + m] & y_bits[base + m]
        out.append(acc)
    return tuple(out)


def suite5_lemmas6_7_nfa_and_rectangles():
    """Suite 5: End-to-end exact NFA construction (Lemma 6) and middle-state cover (Lemma 7)."""
    # Part 5a: Exhaustive check on 2-variable unambiguous XOR DNF, b = 1, r = 2 and r = 3
    xor_terms = [{0: 1, 1: 0}, {0: 0, 1: 1}]
    for r in (2, 3):
        n0 = 2
        b = 1
        q0, states, trans, acc, half_len, total_len = build_lifted_nfa(xor_terms, n0, b, r)
        # Check exact Lemma 6 upper bound on state count
        m_bound = 1 + r * len(xor_terms) * (3 * b * r * n0) * ipow(2, 2 * b)
        assert len(states) <= m_bound

        # Check ALL 2^total_len strings of length total_len!
        max_runs = 0
        for word in itertools.product((0, 1), repeat=total_len):
            x_part = word[:half_len]
            y_part = word[half_len:]
            z = eval_ip_gadget(x_part, y_part, b, r * n0)
            expected_blocks = sum(
                1 for p in range(r) if (z[2 * p] ^ z[2 * p + 1]) == 1
            )
            runs = count_accepting_runs(q0, trans, acc, word)
            assert runs == expected_blocks
            assert runs <= r
            if runs > max_runs:
                max_runs = runs
        assert max_runs == r

        # Check wrong-length strings have 0 accepting runs
        assert count_accepting_runs(q0, trans, acc, ()) == 0
        for bad_len in (1, half_len, total_len - 1, total_len + 1):
            assert count_accepting_runs(q0, trans, acc, (0,) * bad_len) == 0
            assert count_accepting_runs(q0, trans, acc, (1,) * bad_len) == 0

        # Verify Lemma 7 middle-state rectangle cover {R_q : q in states}
        # Compute A_q = {X : q0 -X-> q} and B_q = {Y : q -Y-> acc}
        a_sets = {}
        for x_part in itertools.product((0, 1), repeat=half_len):
            cur = {q0}
            for bit in x_part:
                nxt = set()
                for st in cur:
                    nxt.update(trans.get((st, bit), ()))
                cur = nxt
            for st in cur:
                a_sets.setdefault(st, set()).add(x_part)

        # Reverse transitions for B_q
        rev_trans = {}
        for (u, bit), dsts in trans.items():
            for v in dsts:
                rev_trans.setdefault((v, bit), set()).add(u)
        b_sets = {}
        for y_part in itertools.product((0, 1), repeat=half_len):
            cur = set(acc)
            for bit in reversed(y_part):
                nxt = set()
                for st in cur:
                    nxt.update(rev_trans.get((st, bit), ()))
                cur = nxt
            for st in cur:
                b_sets.setdefault(st, set()).add(y_part)

        # Check sum_{q in states} 1_{R_q}(X, Y) in {0} on 0-inputs and [1, r] on 1-inputs
        nonempty_rects = [(a_sets[q], b_sets[q]) for q in states if q in a_sets and q in b_sets]
        assert len(nonempty_rects) <= len(states)
        for x_part in itertools.product((0, 1), repeat=half_len):
            for y_part in itertools.product((0, 1), repeat=half_len):
                z = eval_ip_gadget(x_part, y_part, b, r * n0)
                f_val = 1 if any((z[2 * p] ^ z[2 * p + 1]) == 1 for p in range(r)) else 0
                cover_mult = sum(1 for aq, bq in nonempty_rects if x_part in aq and y_part in bq)
                if f_val == 0:
                    assert cover_mult == 0
                else:
                    assert 1 <= cover_mult <= r

    # Part 5b: Build actual TL_2 single-initial (k+1)-ambiguous NFA (b=1, r=2) & test words + L*0*
    terms2 = [cons for _, cons in build_tl_terms(2, 1)]
    q0_tl, st_tl, tr_tl, acc_tl, half_tl, tot_tl = build_lifted_nfa(terms2, 12, 1, 2)
    w_max2 = 6
    m_bound_tl = 1 + 2 * ipow(2, 3) * (3 * 1 * 24) * ipow(2, w_max2)
    assert len(st_tl) <= m_bound_tl

    # Encode 0-input x_mat and 1-input z_mat of TL_2; lift via g(a, 1) = a (b=1)
    zero_c = encode_cell(0, 0, None, 2, 1)
    one_c = encode_cell(1, 0, None, 2, 1)
    x_mat = encode_matrix({(0, 0): zero_c, (1, 0): one_c, (0, 1): one_c, (1, 1): zero_c}, 2, 1)
    z_mat = encode_matrix(
        {(0, 0): encode_cell(1, 1, (1,), 2, 1), (1, 0): one_c, (0, 1): one_c, (1, 1): zero_c},
        2,
        1,
    )
    ones12 = (1,) * 12
    assert count_accepting_runs(q0_tl, tr_tl, acc_tl, x_mat + x_mat + ones12 + ones12) == 0
    assert count_accepting_runs(q0_tl, tr_tl, acc_tl, z_mat + x_mat + ones12 + ones12) == 1
    assert count_accepting_runs(q0_tl, tr_tl, acc_tl, x_mat + z_mat + ones12 + ones12) == 1
    assert count_accepting_runs(q0_tl, tr_tl, acc_tl, z_mat + z_mat + ones12 + ones12) == 2
    assert count_accepting_runs(q0_tl, tr_tl, acc_tl, z_mat + z_mat + ones12) == 0

    # Test L * 0* infinite-language construction (merge accepting states into q_acc with 0-self-loop)
    q_acc = ("Q_ACC",)
    tr_inf = {}
    for (u, bit), dsts in tr_tl.items():
        new_dsts = set()
        for v in dsts:
            new_dsts.add(q_acc if v in acc_tl else v)
        tr_inf[(u, bit)] = new_dsts
    tr_inf.setdefault((q_acc, 0), set()).add(q_acc)
    acc_inf = {q_acc}
    for pad in (0, 1, 3):
        assert count_accepting_runs(q0_tl, tr_inf, acc_inf, x_mat + x_mat + ones12 + ones12 + (0,) * pad) == 0
        assert count_accepting_runs(q0_tl, tr_inf, acc_inf, z_mat + x_mat + ones12 + ones12 + (0,) * pad) == 1
        assert count_accepting_runs(q0_tl, tr_inf, acc_inf, z_mat + z_mat + ones12 + ones12 + (0,) * pad) == 2
    assert count_accepting_runs(q0_tl, tr_inf, acc_inf, z_mat + z_mat + ones12 + ones12 + (1,)) == 0

    print("[OK] Suite 5: Lemmas 6 & 7 exact single-initial NFA, rectangle covers, TL_2 NFA & L*0* verified")


def suite6_lifting_and_nonnegative_rank():
    """Suite 6: Verify Lemma 8, Lemma 9, and Theorem 3 exact error & quantization arithmetic."""
    # Part 6a: Lemma 8 lifting error arithmetic for k = 1..8
    for k in range(1, 9):
        r = k + 1
        delta1 = Fraction(1, 32 * r * r)
        s_delta2 = Fraction(1, 32 * r)
        eps = Fraction(1, 8 * r)
        # 0-input upper bound on h(z)
        h0_max = fdiv(s_delta2, Fraction(1, 1) - delta1)
        assert h0_max < eps
        # 1-input lower bound on h(z)
        h1_min = fdiv(Fraction(1, 1) - s_delta2, Fraction(1, 1) + delta1)
        assert h1_min > Fraction(1, 1) - eps
        # 1-input upper bound on h(z)
        h1_max = fdiv(Fraction(k, 1) + s_delta2, Fraction(1, 1) - delta1)
        assert h1_max < Fraction(k, 1) + eps

    # Part 6b: Theorem 3 upper-bound matrix N' = (k/(2(k+1))) J + (1/(k+1)) sum F_p
    for k in range(1, 11):
        r = k + 1
        thresh = Fraction(k, 2 * r)
        max_err = Fraction(0, 1)
        for a in range(r + 1):
            target = Fraction(0, 1) if a == 0 else Fraction(1, 1)
            val = thresh + Fraction(a, r)
            err = val - target if val >= target else target - val
            assert err <= thresh
            if err > max_err:
                max_err = err
        assert max_err == thresh

    # Part 6c: Lemma 9 quantization & lifting error arithmetic
    for k in range(1, 7):
        r = k + 1
        thresh = Fraction(k, 2 * r)
        for gamma in (Fraction(1, 10), Fraction(1, 20), Fraction(1, 100)):
            if gamma >= thresh:
                continue
            eps = thresh - gamma
            theta = thresh - fdiv(gamma, Fraction(2, 1))
            delta1 = fdiv(gamma, Fraction(32, 1))
            two_s_delta2 = fdiv(gamma, Fraction(16, 1))
            # 0-input upper bound
            h0_max = fdiv(eps + two_s_delta2, Fraction(1, 1) - delta1)
            assert h0_max < theta
            # 1-input lower bound (with quantization drop <= gamma/4)
            h1_min = fdiv(
                Fraction(1, 1) - eps - fdiv(gamma, Fraction(4, 1)) - two_s_delta2,
                Fraction(1, 1) + delta1,
            )
            assert h1_min > Fraction(1, 1) - theta
            # 1-input upper bound
            h1_max = fdiv(Fraction(1, 1) + eps + two_s_delta2, Fraction(1, 1) - delta1)
            assert h1_max < Fraction(1, 1) + theta

    # Part 6d: Concrete exact quantization test on a rank-2 nonnegative rational matrix
    # Use rational upper bound B = Fraction(3, 2) (B^2 = 9/4 > 2, so Grid Delta = B / L)
    # and check the exact rectangle sum identity and quantization error bound!
    u_vecs = [
        [Fraction(1, 5), Fraction(7, 10), Fraction(13, 10)],
        [Fraction(0, 1), Fraction(11, 10), Fraction(3, 5)],
    ]
    v_vecs = [
        [Fraction(1, 2), Fraction(11, 10), Fraction(3, 10)],
        [Fraction(9, 10), Fraction(2, 5), Fraction(1, 1)],
    ]
    s_rank = 2
    gamma_test = Fraction(1, 10)
    # Using sqrt(2) < Fraction(3, 2), choose L = ceil(2 * 3 * 3 * S / (gamma_test)) so 2*(3/2)*Delta <= gamma/4S
    big_l = 180
    delta = Fraction(3, 2 * big_l)
    m_orig = [[Fraction(0, 1)] * 3 for _ in range(3)]
    m_quant = [[Fraction(0, 1)] * 3 for _ in range(3)]
    m_rect = [[Fraction(0, 1)] * 3 for _ in range(3)]
    w_tot = Fraction(0, 1)
    for j in range(s_rank):
        u_q = [delta * floor_frac(fdiv(val, delta)) for val in u_vecs[j]]
        v_q = [delta * floor_frac(fdiv(val, delta)) for val in v_vecs[j]]
        for x_i in range(3):
            for y_i in range(3):
                m_orig[x_i][y_i] += u_vecs[j][x_i] * v_vecs[j][y_i]
                m_quant[x_i][y_i] += u_q[x_i] * v_q[y_i]
        # Expand into threshold rectangles
        for a in range(1, big_l):
            a_set = {x_i for x_i in range(3) if u_q[x_i] >= a * delta}
            for b_idx in range(1, big_l):
                b_set = {y_i for y_i in range(3) if v_q[y_i] >= b_idx * delta}
                w_tot += delta * delta
                for x_i in a_set:
                    for y_i in b_set:
                        m_rect[x_i][y_i] += delta * delta
    assert m_quant == m_rect
    assert w_tot == s_rank * (big_l - 1) * (big_l - 1) * delta * delta
    assert w_tot < s_rank * Fraction(9, 4)
    for x_i in range(3):
        for y_i in range(3):
            diff = m_orig[x_i][y_i] - m_quant[x_i][y_i]
            assert Fraction(0, 1) <= diff <= fdiv(gamma_test, Fraction(4, 1))

    print("[OK] Suite 6: Lemmas 8-9 & Theorem 3 lifting, threshold, and quantization arithmetic verified")


def main():
    suite1_lemma1_tl_dnf()
    suite2_lemma2_conjunction_bound()
    suite3_lemma3_ring_identity()
    suite4_theorems4_5_dual_slacks()
    suite5_lemmas6_7_nfa_and_rectangles()
    suite6_lifting_and_nonnegative_rank()
    print("PASS: All 6 exact verification suites succeeded.")


if __name__ == "__main__":
    main()
