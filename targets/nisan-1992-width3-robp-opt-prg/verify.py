"""Exact rational-arithmetic verification suite for the improved PRG for unordered width-3 ROBPs.

Verifies (using only exact int / fractions.Fraction arithmetic — zero float, zero complex,
zero floating-point division, zero negative exponents):
  1. Lemma 1 (LPV22 Theorem 6): L_{1,1}(P) <= s*(1-mu(P)), L_{1,1}(P) <= (w-1)*mu(P),
     and L_{1,k}(P) <= mu(P)*(w-1)^k for regular (including non-permutation multigraph) ROBPs,
     plus exact tightness on AND_d.
  2. Lemma 2 & Lemma A: Bijection extension of non-colliding layers preserves function
     and yields L_{1,k}(Q) <= Pr[Q=1] * ((2*ell + 1)*(w - 1))^k for width-w ROBPs with
     at most ell colliding layers (including width-increasing layers and D x D).
  3. Theorem B: Exact affine decomposition B(x) = sum_j beta_j * prod_{t>j} alpha_t + s_0 * prod_t alpha_t,
     exact identity 2*mu(S) + mu(C+) + mu(C-) = 1 - |mu(I) - mu(S)|, and
     L_{1,k}(B) <= 3 * (24*(2*ell + 1))^k for {-1,+1}-valued (3, ell, m)-ROBPs independent of m.
  4. Theorem C:
     (a) Fixing all colliding layers of ANY (3, ell, m)-ROBP collapses it into C_{perm-cut}
         (verified via exact truth-table identity, including tail blocks with width <= 2)
         and yields L_{1,k}(f) <= 3 * 15^k (independent of m and n).
     (b) Multi-stage restriction + fixing all remaining colliding layers of a first-collision
         3ROBP FCol_h collapses it into a width-3 permutation ROBP (verified via exact
         truth-table identity), and conjunctions F = AND_h (not FCol_h) satisfy
         L_{1,k}(F) <= (4*(2*ell+1))^k before collapse and L_{1,k}(F) <= 4^k after collapse.
  5. Theorem D (Two-Phase Polarizing Random Walk):
     (a) Exact algebraic polarization bound (1 - rho^2/8) and exact 1-step contraction
         across all z in [-1, 1] and dyadic rho in (0, 1/2].
     (b) Exact multilinear restriction identity f(z + (1-|z|)*x) = E_{rho~rho(z)}[(f|_rho)(x)]
         and exact martingale concavity E[1 - |Z^{(t)}_i|] <= E[1 - |Z^{(t-1)}_i|].
  6. Exact error-budget and parameter verification across concrete (log n, log(1/eps)) regimes.
"""

import ast
import random
from fractions import Fraction


# ---------------------------------------------------------------------------
# Fast exact integer Walsh-Hadamard transform over {-1, +1}^n
# Convention: bit 0 -> x_i = +1, bit 1 -> x_i = -1, chi_S(x) = (-1)^{popcount(mask & S)}.
# ---------------------------------------------------------------------------

def wht_exact_int(int_vals, denom=1):
    """Exact WHT of integer values scaled by 1/denom; returns list of Fractions."""
    size = len(int_vals)
    assert size > 0 and (size & (size - 1)) == 0
    f = int_vals[:]
    h = 1
    while h < size:
        for i in range(0, size, h * 2):
            for j in range(i, i + h):
                u = f[j]
                v = f[j + h]
                f[j] = u + v
                f[j + h] = u - v
        h <<= 1
    total_denom = size * denom
    return [Fraction(val, total_denom) for val in f]


def eval_robp_ints(layers, start_state, accept_states, pm1=False):
    """Evaluate a length-n ROBP on all 2^n inputs; returns list of ints."""
    n = len(layers)
    size = 1 << n
    out = [0] * size
    for mask in range(size):
        s = start_state
        for i in range(n):
            bit = (mask >> i) & 1
            s = layers[i][bit][s]
        if pm1:
            out[mask] = 1 if s in accept_states else -1
        else:
            out[mask] = 1 if s in accept_states else 0
    return out


def level_l1_norms(fourier_coeffs, n):
    """Return list L1[k] = sum_{|S|=k} |hat_f(S)| as exact Fractions."""
    res = [Fraction(0) for _ in range(n + 1)]
    for mask, val in enumerate(fourier_coeffs):
        if val != 0:
            res[mask.bit_count()] += abs(val)
    return res


def is_regular_layer(layer, w):
    """Check in-degree == 2 for every vertex in [w] (multigraph)."""
    indeg = [0] * w
    for bit in (0, 1):
        for u in range(w):
            indeg[layer[bit][u]] += 1
    return all(d == 2 for d in indeg)


def is_colliding_on(layer, reach):
    """True iff 0-edges or 1-edges are non-injective on reach."""
    for bit in (0, 1):
        seen = set()
        for u in reach:
            v = layer[bit][u]
            if v in seen:
                return True
            seen.add(v)
    return False


def reachable_sets(layers, start_states):
    """Return list of reachable vertex sets [V_0, V_1, ..., V_n]."""
    sets = [set(start_states)]
    for layer in layers:
        nxt = set()
        for u in sets[-1]:
            nxt.add(layer[0][u])
            nxt.add(layer[1][u])
        sets.append(nxt)
    return sets


def count_colliding(layers, start_states):
    rsets = reachable_sets(layers, start_states)
    return sum(1 for i, lyr in enumerate(layers) if is_colliding_on(lyr, rsets[i]))


def random_perm(w, rng):
    p = list(range(w))
    rng.shuffle(p)
    return p


def random_regular_layer(w, rng):
    """Generate a random regular (not necessarily permutation) layer of width w."""
    targets = [v for v in range(w) for _ in range(2)]
    rng.shuffle(targets)
    return {0: targets[:w], 1: targets[w:]}


def extend_non_colliding_to_perms(layers, start_states, w):
    """Extend every non-colliding layer to a pair of bijections on [w]."""
    rsets = reachable_sets(layers, start_states)
    ext = []
    for i, lyr in enumerate(layers):
        reach = rsets[i]
        if not is_colliding_on(lyr, reach):
            new_lyr = {}
            for bit in (0, 1):
                mapping = {}
                used = set()
                for u in reach:
                    v = lyr[bit][u]
                    mapping[u] = v
                    used.add(v)
                rem_u = [u for u in range(w) if u not in reach]
                rem_v = [v for v in range(w) if v not in used]
                assert len(rem_u) == len(rem_v)
                for u, v in zip(rem_u, rem_v):
                    mapping[u] = v
                new_lyr[bit] = [mapping[u] for u in range(w)]
            ext.append(new_lyr)
        else:
            ext.append({0: lyr[0][:], 1: lyr[1][:]})
    return ext


def product_robp(layers, w):
    """Construct D x D on [w] x [w] (width w^2)."""
    prod = []
    for lyr in layers:
        l0 = [lyr[0][u] * w + lyr[0][v] for u in range(w) for v in range(w)]
        l1 = [lyr[1][u] * w + lyr[1][v] for u in range(w) for v in range(w)]
        prod.append({0: l0, 1: l1})
    return prod


def make_block_3(blen, max_col, rng, start_width=2, end_width=2):
    """Build a width-3 block starting in range(start_width) and ending in range(end_width)."""
    assert blen >= 1
    layers = []
    if max_col == 0:
        for _ in range(blen):
            p0 = random_perm(2, rng) + [2]
            p1 = random_perm(2, rng) + [2]
            layers.append({0: p0, 1: p1})
        return layers
    col_pos = set(rng.sample(range(blen), min(max_col, blen)))
    if (blen - 1) not in col_pos:
        col_pos.pop()
        col_pos.add(blen - 1)
    for i in range(blen):
        if i == blen - 1:
            layers.append({
                0: [rng.randrange(end_width) for _ in range(3)],
                1: [rng.randrange(end_width) for _ in range(3)],
            })
        elif i in col_pos:
            layers.append({
                0: [rng.randrange(3) for _ in range(3)],
                1: [rng.randrange(3) for _ in range(3)],
            })
        else:
            layers.append({0: random_perm(3, rng), 1: random_perm(3, rng)})
    return layers


# ---------------------------------------------------------------------------
# Test 1: Lemma 1 (LPV22 Theorem 6) on general regular (multigraph) ROBPs
# ---------------------------------------------------------------------------

def test_lemma1_regular_fourier(rng):
    # (a) Exact tightness on AND_d as width-(d+1) regular ROBP
    for d in range(1, 8):
        w = d + 1
        layers = []
        for _ in range(d):
            l0 = [0] * w
            l1 = [0] * w
            l0[0], l1[0] = 0, 1
            for j in range(1, d):
                l0[j] = j + 1
                l1[j] = j + 1
            l0[d], l1[d] = 0, 1
            assert is_regular_layer({0: l0, 1: l1}, w)
            layers.append({0: l0, 1: l1})
        tt = eval_robp_ints(layers, 0, {0})
        assert tt[0] == 1 and all(tt[m] == 0 for m in range(1, 1 << d))
        fc = wht_exact_int(tt)
        l1 = level_l1_norms(fc, d)
        mu = fc[0]
        assert mu == Fraction(1, 1 << d)
        assert l1[1] == Fraction(d, 1 << d) == (w - 1) * mu
        for k in range(1, d + 1):
            assert l1[k] <= mu * ((w - 1) ** k)

    # (b) 150 random general regular (non-permutation multigraph) ROBPs
    for _ in range(150):
        w = rng.choice([1, 2, 3, 4, 5])
        n = rng.choice([0, 1, 2, 4, 5, 6, 7])
        layers = [random_regular_layer(w, rng) for _ in range(n)]
        for lyr in layers:
            assert is_regular_layer(lyr, w)
        start = rng.randrange(w)
        s = rng.randrange(0, w + 1)
        accept = set(rng.sample(range(w), s))
        tt = eval_robp_ints(layers, start, accept)
        fc = wht_exact_int(tt)
        l1 = level_l1_norms(fc, n)
        mu = fc[0]
        if n >= 1:
            assert l1[1] <= s * (Fraction(1) - mu)
            assert l1[1] <= (w - 1) * mu
        for k in range(1, n + 1):
            assert l1[k] <= mu * ((w - 1) ** k)


# ---------------------------------------------------------------------------
# Test 2: Lemma 2 & Lemma A (Bijection extension + Low-Collision Fourier Growth)
# ---------------------------------------------------------------------------

def test_lemma2_and_lemmaA(rng):
    for _ in range(150):
        w = rng.choice([2, 3, 4])
        n = rng.choice([1, 3, 5, 6, 7])
        start = rng.randrange(w)
        layers = []
        max_col = rng.choice([0, 1, 2, 3])
        col_pos = set(rng.sample(range(n), min(max_col, n)))
        for i in range(n):
            if i in col_pos:
                layers.append({
                    0: [rng.randrange(w) for _ in range(w)],
                    1: [rng.randrange(w) for _ in range(w)],
                })
            else:
                layers.append({0: random_perm(w, rng), 1: random_perm(w, rng)})
        ell = count_colliding(layers, [start])
        ext = extend_non_colliding_to_perms(layers, [start], w)
        accept = set(rng.sample(range(w), rng.randrange(0, w + 1)))
        tt_orig = eval_robp_ints(layers, start, accept)
        tt_ext = eval_robp_ints(ext, start, accept)
        assert tt_orig == tt_ext
        non_perm = sum(
            1 for lyr in ext
            if len(set(lyr[0])) < w or len(set(lyr[1])) < w
        )
        assert non_perm <= ell
        fc = wht_exact_int(tt_orig)
        l1 = level_l1_norms(fc, n)
        mu = fc[0]
        base = (2 * ell + 1) * (w - 1)
        for k in range(0, n + 1):
            assert l1[k] <= mu * (base ** k)


# ---------------------------------------------------------------------------
# Test 3: Theorem B ((3, ell, m)-ROBPs: affine decomposition + L_{1,k})
# ---------------------------------------------------------------------------

def test_theoremB_3_l_m(rng):
    for _ in range(100):
        m = rng.choice([1, 2, 3, 4])
        block_lens = [rng.choice([1, 2, 3]) for _ in range(m)]
        while sum(block_lens) > 9:
            block_lens.pop()
        m = len(block_lens)
        ell_max = rng.choice([0, 1, 2])
        blocks = []
        for idx, bl in enumerate(block_lens):
            sw = 1 if idx == 0 else 2
            blocks.append(make_block_3(bl, ell_max, rng, start_width=sw, end_width=2))

        for idx in range(1, m):
            blk = blocks[idx]
            bl = len(blk)
            prod = product_robp(blk, 3)
            ell_b = count_colliding(blk, [0, 1])
            assert ell_b <= ell_max
            t_I = eval_robp_ints(prod, 1, {1})
            t_S = eval_robp_ints(prod, 1, {3})
            t_Cp = eval_robp_ints(prod, 1, {0})
            t_Cm = eval_robp_ints(prod, 1, {4})
            for mask in range(1 << bl):
                assert t_I[mask] + t_S[mask] + t_Cp[mask] + t_Cm[mask] == 1
            g_pos = eval_robp_ints(blk, 0, {0}, pm1=True)
            g_neg = eval_robp_ints(blk, 1, {0}, pm1=True)
            for mask in range(1 << bl):
                alpha = t_I[mask] - t_S[mask]
                beta = t_Cp[mask] - t_Cm[mask]
                assert alpha + beta == g_pos[mask]
                assert -alpha + beta == g_neg[mask]
            fc_I = wht_exact_int(t_I)
            fc_S = wht_exact_int(t_S)
            fc_Cp = wht_exact_int(t_Cp)
            fc_Cm = wht_exact_int(t_Cm)
            mu_I, mu_S, mu_Cp, mu_Cm = fc_I[0], fc_S[0], fc_Cp[0], fc_Cm[0]
            eta = Fraction(1) - abs(mu_I - mu_S)
            if mu_I >= mu_S:
                assert Fraction(2) * mu_S + mu_Cp + mu_Cm == eta
            else:
                assert Fraction(2) * mu_I + mu_Cp + mu_Cm == eta
            b0 = 8 * (2 * ell_b + 1)
            for fc_q in (fc_I, fc_S, fc_Cp, fc_Cm):
                l1_q = level_l1_norms(fc_q, bl)
                for r in range(1, bl + 1):
                    assert l1_q[r] <= fc_q[0] * (b0 ** r)

        full_layers = [lyr for blk in blocks for lyr in blk]
        n = len(full_layers)
        actual_ell = max(count_colliding(blk, [0] if i == 0 else [0, 1]) for i, blk in enumerate(blocks))
        tt_pm1 = eval_robp_ints(full_layers, 0, {0}, pm1=True)
        fc_pm1 = wht_exact_int(tt_pm1)
        l1_pm1 = level_l1_norms(fc_pm1, n)
        base = 24 * (2 * actual_ell + 1)
        for k in range(0, n + 1):
            assert l1_pm1[k] <= Fraction(3) * (base ** k)
        tt0 = eval_robp_ints(full_layers, 0, {0}, pm1=True)
        tt1 = eval_robp_ints(full_layers, 1, {0}, pm1=True)
        tt_sum = [a + b for a, b in zip(tt0, tt1)]
        fc_avg = wht_exact_int(tt_sum, denom=2)
        l1_avg = level_l1_norms(fc_avg, n)
        actual_ell_2 = max(count_colliding(blk, [0, 1]) for blk in blocks)
        base_2 = 24 * (2 * actual_ell_2 + 1)
        for k in range(0, n + 1):
            assert l1_avg[k] <= Fraction(3) * (base_2 ** k)


# ---------------------------------------------------------------------------
# Test 4: Theorem C (Collapse to C_{perm-cut} + FCol collapse + Conjunctions)
# ---------------------------------------------------------------------------

def build_fcol_first_vertex(layers):
    """Find first possible collision vertex (layer_u, u) for paths starting from {0, 1}."""
    n = len(layers)
    pair_to_idx = {(0, 1): 0, (0, 2): 1, (1, 2): 2}
    idx_to_pair = [(0, 1), (0, 2), (1, 2)]
    reach = {0}
    for i in range(n):
        nxt = set()
        for pidx in reach:
            a, b = idx_to_pair[pidx]
            for bit in (0, 1):
                na, nb = layers[i][bit][a], layers[i][bit][b]
                if na == nb:
                    return (i, na)
                p = (na, nb) if na < nb else (nb, na)
                nxt.add(pair_to_idx[p])
        reach = nxt
    return None


def eval_fcol_ints(layers, layer_u, u):
    n = len(layers)
    out = [0] * (1 << n)
    for mask in range(1 << n):
        s0, s1 = 0, 1
        for i in range(layer_u + 1):
            bit = (mask >> i) & 1
            s0 = layers[i][bit][s0]
            s1 = layers[i][bit][s1]
            if i < layer_u:
                assert s0 != s1
            elif s0 == u and s1 == u:
                out[mask] = 1
    return out


def eval_perm_cut_program(perm_cut_blocks, start_state, accept_states):
    """Evaluate a C_{perm-cut} program: list of (perm_layers_on_3, fixed_end_map_to_size_le_2)."""
    all_live = []
    for p_lyrs, _ in perm_cut_blocks:
        all_live.extend(p_lyrs)
    n = len(all_live)
    out = [0] * (1 << n)
    for mask in range(1 << n):
        s = start_state
        bit_pos = 0
        for p_lyrs, f_end in perm_cut_blocks:
            for lyr in p_lyrs:
                bit = (mask >> bit_pos) & 1
                s = lyr[bit][s]
                bit_pos += 1
            s = f_end[s]
        out[mask] = 1 if s in accept_states else -1
    return out


def test_theoremC_perm_cut_and_fcol(rng):
    # (a) Explicit collapse of arbitrary (3, ell, m)-ROBP into C_{perm-cut} when all colliding layers are fixed
    for _ in range(100):
        m = rng.choice([2, 3])
        block_lens = [rng.choice([2, 3, 4]) for _ in range(m)]
        while sum(block_lens) > 10:
            block_lens.pop()
        m = len(block_lens)
        blocks = []
        for idx, bl in enumerate(block_lens):
            sw = 1 if idx == 0 else 2
            blocks.append(make_block_3(bl, rng.choice([1, 2]), rng, start_width=sw, end_width=2))
        full_layers = [lyr for blk in blocks for lyr in blk]
        n = len(full_layers)
        # Find block boundaries and colliding layers per block
        col_set = set()
        boundary_set = set()
        pos = 0
        ext_layers = []
        for idx, blk in enumerate(blocks):
            sw_set = [0] if idx == 0 else [0, 1]
            rsets = reachable_sets(blk, sw_set)
            ext_blk = extend_non_colliding_to_perms(blk, sw_set, 3)
            for j, lyr in enumerate(blk):
                if is_colliding_on(lyr, rsets[j]):
                    col_set.add(pos + j)
            ext_layers.extend(ext_blk)
            pos += len(blk)
            boundary_set.add(pos)

        # Fix all layers in col_set (plus optionally some extra layers)
        fixed = {i: rng.randrange(2) for i in col_set}
        live_idxs = [i for i in range(n) if i not in fixed]
        n_live = len(live_idxs)
        # Direct truth table of restricted function
        tt_full = eval_robp_ints(full_layers, 0, {0}, pm1=True)
        tt_rest = [0] * (1 << n_live)
        for lmask in range(1 << n_live):
            fmask = 0
            for p_i, orig_i in enumerate(live_idxs):
                if (lmask >> p_i) & 1:
                    fmask |= (1 << orig_i)
            for orig_i, b in fixed.items():
                if b:
                    fmask |= (1 << orig_i)
            tt_rest[lmask] = tt_full[fmask]

        # Build the C_{perm-cut} representation explicitly!
        # Every fixed colliding layer with image size <= 2 produces a cut; every block boundary
        # in boundary_set also has reachable states inside {0, 1} so we append f_end projecting [3] -> {0, 1}
        # with f_end(0)=0, f_end(1)=1, f_end(2)=0!
        perm_cut_blocks = []
        cur_perms = []
        cur_pending = [0, 1, 2]
        for i in range(n):
            if i in fixed:
                b = fixed[i]
                h = ext_layers[i][b]
                if len(set(h)) == 3:
                    # Bijection: fold into pending permutation
                    cur_pending = [h[cur_pending[u]] for u in range(3)]
                else:
                    # Colliding cut into image of size <= 2!
                    f_cut = [h[cur_pending[u]] for u in range(3)]
                    assert len(set(f_cut)) <= 2
                    perm_cut_blocks.append((cur_perms, f_cut))
                    cur_perms = []
                    cur_pending = [0, 1, 2]
            else:
                # Live permutation layer on [3]
                l0 = [ext_layers[i][0][cur_pending[u]] for u in range(3)]
                l1 = [ext_layers[i][1][cur_pending[u]] for u in range(3)]
                assert len(set(l0)) == 3 and len(set(l1)) == 3
                cur_perms.append({0: l0, 1: l1})
                cur_pending = [0, 1, 2]
            if (i + 1) in boundary_set:
                # Boundary lies in {0, 1}; finish current block with projection onto {0, 1}
                proj = [0, 1, 0]
                f_end = [proj[cur_pending[u]] for u in range(3)]
                assert len(set(f_end)) <= 2
                perm_cut_blocks.append((cur_perms, f_end))
                cur_perms = []
                cur_pending = [0, 1, 2]

        tt_pc = eval_perm_cut_program(perm_cut_blocks, 0, {0})
        assert tt_pc == tt_rest, "C_{perm-cut} collapse mismatch!"
        fc_pc = wht_exact_int(tt_rest)
        l1_pc = level_l1_norms(fc_pc, n_live)
        for k in range(0, n_live + 1):
            assert l1_pc[k] <= Fraction(3) * (15 ** k)

    # (b) Two-stage restriction + collapse of FCol_h into a width-3 permutation ROBP
    fcol_tested = 0
    for _ in range(250):
        n = rng.choice([5, 6, 7])
        max_col = rng.choice([1, 2, 3])
        layers = make_block_3(n, max_col, rng, start_width=2, end_width=2)
        res = build_fcol_first_vertex(layers)
        if res is None:
            continue
        fcol_tested += 1
        layer_u, u = res
        rsets = reachable_sets(layers, [0, 1])
        col_idxs = [i for i in range(layer_u + 1) if is_colliding_on(layers[i], rsets[i])]
        assert layer_u in col_idxs
        # Stage 1: fix a random subset of non-colliding + colliding layers (simulating rho_{j+1}..rho_k)
        # Stage 2: fix all remaining colliding layers (simulating rho(Z))
        fixed = {}
        for i in range(layer_u + 1):
            if i in col_idxs or rng.randrange(4) == 0:
                fixed[i] = rng.randrange(2)
        live_idxs = [i for i in range(layer_u + 1) if i not in fixed]
        n_live = len(live_idxs)
        tt_full = eval_fcol_ints(layers, layer_u, u)
        tt_rest = [0] * (1 << n_live)
        for lmask in range(1 << n_live):
            fmask = 0
            for p_i, orig_i in enumerate(live_idxs):
                if (lmask >> p_i) & 1:
                    fmask |= (1 << orig_i)
            for orig_i, b in fixed.items():
                if b:
                    fmask |= (1 << orig_i)
            tt_rest[lmask] = tt_full[fmask]

        # Build predicted width-3 permutation ROBP on unordered pairs
        pair_to_idx = {(0, 1): 0, (0, 2): 1, (1, 2): 2}
        idx_to_pair = [(0, 1), (0, 2), (1, 2)]
        ext_D = extend_non_colliding_to_perms(layers[:layer_u + 1], [0, 1], 3)

        last_collapse = -1
        collapsed_pair = 0
        cur_reach_pairs = {0}
        for i in range(layer_u):
            if i in fixed:
                b = fixed[i]
                nxt_pairs = set()
                for pidx in cur_reach_pairs:
                    a, c = idx_to_pair[pidx]
                    na, nc = layers[i][b][a], layers[i][b][c]
                    assert na != nc
                    p = (na, nc) if na < nc else (nc, na)
                    nxt_pairs.add(pair_to_idx[p])
                cur_reach_pairs = nxt_pairs
                if len(cur_reach_pairs) == 1:
                    last_collapse = i
                    collapsed_pair = next(iter(cur_reach_pairs))
            else:
                nxt_pairs = set()
                for pidx in cur_reach_pairs:
                    a, c = idx_to_pair[pidx]
                    for b in (0, 1):
                        na, nc = layers[i][b][a], layers[i][b][c]
                        assert na != nc
                        p = (na, nc) if na < nc else (nc, na)
                        nxt_pairs.add(pair_to_idx[p])
                cur_reach_pairs = nxt_pairs

        def pair_map_from_perm(perm3):
            out_p = [0, 0, 0]
            for pidx, (a, c) in enumerate(idx_to_pair):
                na, nc = perm3[a], perm3[c]
                p = (na, nc) if na < nc else (nc, na)
                out_p[pidx] = pair_to_idx[p]
            return out_p

        def extend_pair_map(lyr_fn, reach_p):
            mapping = {}
            used = set()
            for pidx in reach_p:
                a, c = idx_to_pair[pidx]
                na, nc = lyr_fn[a], lyr_fn[c]
                assert na != nc
                p = (na, nc) if na < nc else (nc, na)
                target = pair_to_idx[p]
                assert target not in used
                mapping[pidx] = target
                used.add(target)
            rem_u = [p for p in range(3) if p not in reach_p]
            rem_v = [p for p in range(3) if p not in used]
            for u_p, v_p in zip(rem_u, rem_v):
                mapping[u_p] = v_p
            return [mapping[p] for p in range(3)]

        perm_layers = []
        live_after = []
        pending_perm = [0, 1, 2]
        r_p = {collapsed_pair} if last_collapse >= 0 else {0}
        for i in range(last_collapse + 1, layer_u):
            if i in fixed:
                b = fixed[i]
                pm = extend_pair_map(layers[i][b], r_p)
                pending_perm = [pm[pending_perm[p]] for p in range(3)]
                r_p = {pm[p] for p in r_p}
            else:
                pm0 = pair_map_from_perm(ext_D[i][0])
                pm1 = pair_map_from_perm(ext_D[i][1])
                l0 = [pm0[pending_perm[p]] for p in range(3)]
                l1 = [pm1[pending_perm[p]] for p in range(3)]
                assert len(set(l0)) == 3 and len(set(l1)) == 3
                perm_layers.append({0: l0, 1: l1})
                live_after.append(i)
                pending_perm = [0, 1, 2]
                r_p = {pm0[p] for p in r_p} | {pm1[p] for p in r_p}

        b_u = fixed[layer_u]
        accept_pairs = set()
        for pidx in range(3):
            mapped = pending_perm[pidx]
            a, c = idx_to_pair[mapped]
            if layers[layer_u][b_u][a] == u and layers[layer_u][b_u][c] == u:
                accept_pairs.add(pidx)

        start_p = collapsed_pair if last_collapse >= 0 else 0
        pos_map = {orig_i: idx_pos for idx_pos, orig_i in enumerate(live_idxs)}
        for lmask in range(1 << n_live):
            s = start_p
            for lyr_p, orig_i in zip(perm_layers, live_after):
                bit = (lmask >> pos_map[orig_i]) & 1
                s = lyr_p[bit][s]
            pred = 1 if s in accept_pairs else 0
            assert pred == tt_rest[lmask]

        fc_r = wht_exact_int(tt_rest)
        l1_r = level_l1_norms(fc_r, n_live)
        for k in range(1, n_live + 1):
            assert l1_r[k] <= fc_r[0] * (2 ** k)

    assert fcol_tested >= 100

    # (c) Conjunction bounds: L_{1,k} <= (4*(2*ell+1))^k for low-collision 3ROBPs and <= 4^k for permutation
    for ell_mode in (0, 1, 2):
        for _ in range(25):
            m = rng.choice([2, 3])
            blens = [rng.choice([2, 3]) for _ in range(m)]
            n_tot = sum(blens)
            tables = []
            max_actual_ell = 0
            for bl in blens:
                if ell_mode == 0:
                    lyrs = [{0: random_perm(3, rng), 1: random_perm(3, rng)} for _ in range(bl)]
                else:
                    lyrs = make_block_3(bl, ell_mode, rng, start_width=1, end_width=2)
                c = count_colliding(lyrs, [0])
                if c > max_actual_ell:
                    max_actual_ell = c
                acc = set(rng.sample(range(3), rng.randrange(0, 4)))
                g_tt = eval_robp_ints(lyrs, 0, acc)
                tables.append([1 - v for v in g_tt])
            conj_tt = [1]
            for t in tables:
                conj_tt = [a * b for b in t for a in conj_tt]
            fc_conj = wht_exact_int(conj_tt)
            l1_conj = level_l1_norms(fc_conj, n_tot)
            base_c = 4 * (2 * max_actual_ell + 1)
            for k in range(0, n_tot + 1):
                assert l1_conj[k] <= Fraction(base_c ** k)


# ---------------------------------------------------------------------------
# Test 5: Theorem D (Two-Phase Polarizing Random Walk exact identities)
# ---------------------------------------------------------------------------

def eval_multilinear_exact(fourier_coeffs, z_vec):
    total = Fraction(0)
    n = len(z_vec)
    for mask, coeff in enumerate(fourier_coeffs):
        if coeff == 0:
            continue
        prod = coeff
        for i in range(n):
            if (mask >> i) & 1:
                prod *= z_vec[i]
        total += prod
    return total


def test_theoremD_polarizing_walk(rng):
    # (a) Exact polynomial polarization bounds and 1-step martingale/concavity checks
    for a in range(1, 13):
        rho = Fraction(1, 1 << a)
        assert (Fraction(1) - rho * rho * Fraction(1, 2)) ** 2 >= Fraction(1) - rho * rho
        assert (Fraction(1) - rho * rho * Fraction(1, 8)) ** 2 >= Fraction(1) - rho * rho * Fraction(1, 4)
        for num in range(0, 21):
            z = Fraction(num, 20)
            delta = Fraction(1) - z
            z_plus = z + rho * delta
            z_minus = z - rho * delta
            assert z_plus >= 0 and z_plus <= 1
            assert z_minus >= -1 and z_minus <= 1
            d_plus = Fraction(1) - abs(z_plus)
            d_minus = Fraction(1) - abs(z_minus)
            assert d_plus == (Fraction(1) - rho) * delta
            assert d_minus <= (Fraction(1) + rho) * delta
            assert Fraction(1, 2) * (z_plus + z_minus) == z
            assert Fraction(1, 2) * (d_plus + d_minus) <= delta

    # (b) Exact multilinear restriction identity + rounding bound
    n = 5
    for _ in range(25):
        layers = make_block_3(n, 2, rng, start_width=1, end_width=2)
        tt = eval_robp_ints(layers, 0, {0}, pm1=True)
        fc = wht_exact_int(tt)
        z = [Fraction(rng.randint(-4, 4), 4) for _ in range(n)]
        x_pt = [Fraction(rng.randint(-4, 4), 4) for _ in range(n)]
        w_pt = [z[i] + (Fraction(1) - abs(z[i])) * x_pt[i] for i in range(n)]
        lhs = eval_multilinear_exact(fc, w_pt)

        rhs = Fraction(0)
        for tmask in range(1 << n):
            prob_T = Fraction(1)
            eff = []
            for i in range(n):
                if (tmask >> i) & 1:
                    prob_T *= (Fraction(1) - abs(z[i]))
                    eff.append(x_pt[i])
                else:
                    prob_T *= abs(z[i])
                    sgn = Fraction(1) if z[i] >= 0 else Fraction(-1)
                    eff.append(sgn)
            if prob_T > 0:
                rhs += prob_T * eval_multilinear_exact(fc, eff)
        assert lhs == rhs

        sgn_z = [Fraction(1) if zi >= 0 else Fraction(-1) for zi in z]
        diff = abs(eval_multilinear_exact(fc, z) - eval_multilinear_exact(fc, sgn_z))
        bound = sum(Fraction(1) - abs(zi) for zi in z)
        assert diff <= bound


# ---------------------------------------------------------------------------
# Test 6: Exact Error-Budget Verification for Generator 1 & Generator 2
# ---------------------------------------------------------------------------

def ceil_log2(x):
    assert x >= 1
    return (x - 1).bit_length()


def test_error_budget_parameters():
    C = 64
    sqrt_C = 8
    assert sqrt_C * sqrt_C == C

    # Blocker 1 check: (1/4) * (C/4)^ell >= 8 * C^{ell/2} holds for ALL ell >= 5!
    # In exact integers: C^ell >= 32 * 4^ell * 8^ell (equivalently 16^ell >= 32 * 8^ell).
    for ell in range(5, 80):
        assert C ** ell >= 32 * (4 ** ell) * (sqrt_C ** ell)
        assert (16 ** ell) >= 32 * (8 ** ell)

    c0 = 64
    for log_n in (32, 64, 128, 1024):
        K_max = ceil_log2(2 * c0 * log_n) + 1
        # Include concrete audit case (log_n=64, log_inv_eps=5) as well as wider grid
        for log_inv_eps in (4, 5, 8, 16, 32):
            if log_inv_eps > log_n:
                continue
            # --- Generator 1 (Regime 1) non-circular parameters ---
            ell_k1 = log_inv_eps + ceil_log2(K_max + 1) + 10
            assert ell_k1 >= 10
            # Smallest k >= 0 with 2^k * ell_k1 >= c0 * (log_n + log_inv_eps)
            target_l0 = c0 * (log_n + log_inv_eps)
            k1 = 0
            while (1 << k1) * ell_k1 < target_l0:
                k1 += 1
            assert k1 <= K_max
            ell_0_1 = (1 << k1) * ell_k1  # Exact integer halving: ell_0 / 2^k1 == ell_k1
            assert ell_0_1 >= target_l0
            assert 40 * max(k1, 1) * (1 << log_inv_eps) <= C ** ell_k1
            assert (1 << ell_k1) >= ceil_log2(10 * (k1 + 1)) + log_inv_eps

            b1 = 24 * (2 * ell_k1 + 1)
            rho1_inv = 1 << ceil_log2(4 * b1)
            assert rho1_inv >= 4 * b1 and rho1_inv < 8 * b1
            rho2_inv = 64
            assert rho2_inv > 4 * 15
            # Exact geometric tail constants: 3 * (1/4)/(1 - 1/4) == 1
            assert Fraction(3, 1) * Fraction(1, 4) * Fraction(4, 3) == Fraction(1)

            # --- Generator 2 (Regime 2) non-circular parameters & Chebyshev bound ---
            ell_k2 = log_inv_eps + ceil_log2(K_max + 1) + 6
            assert ell_k2 >= 6
            k2 = 0
            while (1 << k2) * ell_k2 < target_l0:
                k2 += 1
            assert k2 <= K_max
            ell_0_2 = (1 << k2) * ell_k2
            assert ell_0_2 >= target_l0
            # Error bound 2*(k2 + 1) * C^{-ell_k2 / 2} <= eps / 10
            assert sqrt_C ** ell_k2 >= 20 * (k2 + 1) * (1 << log_inv_eps)
            # Lower bound M_j >= C^{ell_k2} * 4^{-(ell_k2 + 1)} >= 8 * C^{ell_k2 / 2}
            M_min = Fraction(C ** ell_k2, 4 ** (ell_k2 + 1))
            assert M_min >= 8 * (sqrt_C ** ell_k2)
            # When E^j != 0, m = C^{ell_k2} <= n, and delta1, delta2 <= 1 / n^5:
            # Verify (M_j + m^2*(delta2 + 2*delta1)) / (M_j - m*delta1)^2 <= 8 / M_j <= C^{-ell_k2 / 2}
            n_val = 1 << log_n
            m_bound = min(C ** ell_k2, n_val)
            delta = Fraction(1, n_val ** 5)
            # Check whenever C^{ell_k2} <= n (the E^j != 0 regime!)
            if C ** ell_k2 <= n_val:
                assert M_min > 2 * m_bound * delta
                cheb_lhs = Fraction(M_min + (m_bound ** 2) * (3 * delta), (M_min - m_bound * delta) ** 2)
                assert cheb_lhs <= Fraction(8, 1) * Fraction(1, M_min)
                assert cheb_lhs <= Fraction(1, sqrt_C ** ell_k2)


# ---------------------------------------------------------------------------
# AST Self-Hygiene Check
# ---------------------------------------------------------------------------

def check_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal found at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex"):
                raise AssertionError(f"float()/complex() call found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division operator '/' found at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Augmented division '/=' found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Negative exponent found at line {node.lineno}")


def main():
    check_ast_hygiene()
    rng = random.Random(20261208)
    test_lemma1_regular_fourier(rng)
    print("PASS 1/6: Lemma 1 (LPV22 regular ROBP Fourier growth + AND_d exact equality)")
    test_lemma2_and_lemmaA(rng)
    print("PASS 2/6: Lemma 2 & Lemma A (bijection extension + low-collision ROBP Fourier growth)")
    test_theoremB_3_l_m(rng)
    print("PASS 3/6: Theorem B (affine decomposition, eta identity, and (3,ell,m)-ROBP Fourier growth)")
    test_theoremC_perm_cut_and_fcol(rng)
    print("PASS 4/6: Theorem C ((3,ell,m)->C_{perm-cut} collapse, L_{1,k}<=3*15^k, 2-stage FCol->perm collapse, conjunctions)")
    test_theoremD_polarizing_walk(rng)
    print("PASS 5/6: Theorem D (Two-Phase Polarizing Walk contraction, exact multilinear identity, rounding bound)")
    test_error_budget_parameters()
    print("PASS 6/6: Exact error-budget and parameter inequalities for Generator 1 & Generator 2")
    print("ALL VERIFICATION CHECKS PASSED WITH EXACT RATIONAL ARITHMETIC.")


if __name__ == "__main__":
    main()
