#!/usr/bin/env python3
"""Independent zero-float exact verifier for zcj-0811.1885-binary-submod-fans.

Written from scratch directly from arXiv:0811.1885v1 (main.tex def:upperfan &
Conj. 20) and COUNTEREXAMPLE.md without reading the author's verify.py.

Pure Python stdlib (zero floating point, exact int arithmetic).
Run with:
    .venv/bin/python -B -W error -u targets/zcj-0811.1885-binary-submod-fans/notes/check-2-verify.py
"""

from math import comb
import sys


def enumerate_all_upper_fans(k: int) -> set[tuple[int, ...]]:
    """Generate EVERY upper fan phi_F on {0,1}^k directly from Definition def:upperfan.

    An upper fan is defined by an antichain F subset {0,1}^k such that all distinct
    pairs a, b in F share the same join v = a | b.
    """
    n_pts = 1 << k
    all_pts = list(range(n_pts))
    fans: set[tuple[int, ...]] = set()

    # Case |F| = 0: constant -2
    fans.add(tuple([-2] * n_pts))

    # Case |F| = 1: F = {a} -> -2 if x >= a else 0
    for a in all_pts:
        fans.add(tuple(-2 if (x & a) == a else 0 for x in all_pts))

    # Case |F| >= 2: fix the common pairwise join v in {0..2^k-1}
    # For each a in F, a is a proper subset of v (since F is an antichain of size >= 2).
    # Equivalently, let c_i = v \ a_i (nonempty subsets of v).
    # Condition a_i | a_j == v <=> (v \ a_i) & (v \ a_j) == 0 (PAIRWISE DISJOINT nonempty subsets of v!)
    # Check: a_i incomparable to a_j <=> c_i not subset c_j and c_j not subset c_i — automatic
    # for pairwise disjoint nonempty sets!
    for v in all_pts:
        v_bits = [b for b in range(k) if (v >> b) & 1]
        if len(v_bits) < 2:
            continue
        # Enumerate ALL collections of >= 2 pairwise disjoint nonempty subsets of v_bits!
        # Since |v_bits| <= 6, recursive partitioning is tiny!
        def gen_disjoint(rem_mask: int, chosen: list[int]) -> None:
            if len(chosen) >= 2:
                # Build phi_F where F = [v ^ cm for cm in chosen]
                f_elts = [v ^ cm for cm in chosen]
                vec = []
                for x in all_pts:
                    if (x & v) == v:
                        vec.append(-2)
                    elif any((x & a) == a for a in f_elts):
                        vec.append(-1)
                    else:
                        vec.append(0)
                fans.add(tuple(vec))
            # Pick next disjoint nonempty subset with lowest bit == lowest bit of some remaining subset
            # To avoid duplicate orderings, iterate submasks of rem_mask containing a chosen min bit,
            # or simply enforce last_mask < nxt_mask using canonical ordering by LSB!
            if rem_mask == 0:
                return
            # Choose whether to skip or include the LSB of rem_mask
            lsb = rem_mask & -rem_mask
            rest = rem_mask ^ lsb
            # Option 1: skip lsb (not used in any subset)
            gen_disjoint(rest, chosen)
            # Option 2: start a new subset containing lsb plus any submask of rest
            sub = rest
            while True:
                cm = lsb | sub
                gen_disjoint(rest ^ sub, chosen + [cm])
                if sub == 0:
                    break
                sub = (sub - 1) & rest

        gen_disjoint(v, [])

    return fans


def dual_fan(phi: tuple[int, ...], k: int) -> tuple[int, ...]:
    full = (1 << k) - 1
    return tuple(phi[full ^ x] for x in range(1 << k))


def main() -> int:
    # 1. Verify Step 1 & Step 2 on k=5
    k = 5
    n_pts = 1 << k
    f_star = []
    for x in range(n_pts):
        w = (x & 0b01111).bit_count()
        x5 = (x >> 4) & 1
        fx = -x5 * max(0, w - 1)
        # Verify Step 1 formula: min_{y in {0,1}} [y*(5 - w - 4*x5)]
        g_min = min(y * (5 - w - 4 * x5) for y in (0, 1))
        assert fx == g_min
        f_star.append(fx)
    f_star_t = tuple(f_star)

    # Check submodularity of g(x, y) on all 64^2 pairs (x, y) in {0,1}^6
    g_vals = []
    for z in range(64):
        w = (z & 0b01111).bit_count()
        x5 = (z >> 4) & 1
        y = (z >> 5) & 1
        g_vals.append(y * (5 - w - 4 * x5))
    for a in range(64):
        for b in range(64):
            assert g_vals[a & b] + g_vals[a | b] <= g_vals[a] + g_vals[b]

    # Check submodularity of f* on all 32^2 = 1024 pairs
    for a in range(n_pts):
        for b in range(n_pts):
            assert f_star_t[a & b] + f_star_t[a | b] <= f_star_t[a] + f_star_t[b]

    # 2. Construct exact integer Farkas certificate lambda_tilde from COUNTEREXAMPLE.md L53-61
    w_table = {
        0: (-1, -1, 4, -1, -1),
        1: (1, -4, 4, 0, -1),
    }
    expected_per_pt = {
        0: (-12, -3, 8, -3, -12),
        1: (12, -12, 8, 0, -12),
    }
    lam = []
    for x in range(n_pts):
        w = (x & 0b01111).bit_count()
        x5 = (x >> 4) & 1
        c4w = comb(4, w)
        assert 12 % c4w == 0
        val = (12 * w_table[x5][w]) // c4w
        assert val == expected_per_pt[x5][w]
        lam.append(val)

    # Check vanishing on all modular functions (1, x_1..x_5)
    assert sum(lam) == 0
    for i in range(5):
        assert sum(lam[x] * ((x >> i) & 1) for x in range(n_pts)) == 0

    # Check strictly negative on f*
    ip_f = sum(lam[x] * f_star_t[x] for x in range(n_pts))
    assert ip_f == -12

    # 3. Enumerate ALL upper and lower fans on {0,1}^5 directly from def:upperfan!
    upper5 = enumerate_all_upper_fans(5)
    lower5 = {dual_fan(phi, 5) for phi in upper5}
    all_fans5 = upper5 | lower5
    assert len(upper5) == 463, f"Expected 463 upper fans, got {len(upper5)}"
    assert len(lower5) == 463
    assert len(all_fans5) == 925, f"Expected 925 total fans, got {len(all_fans5)}"

    # Confirm every single fan is submodular AND satisfies <lam, phi> >= 0!
    tight_count = 0
    for phi in all_fans5:
        for a in range(n_pts):
            for b in range(n_pts):
                assert phi[a & b] + phi[a | b] <= phi[a] + phi[b]
        ip = sum(lam[x] * phi[x] for x in range(n_pts))
        assert ip >= 0, f"Farkas violated: ip={ip} on fan={phi}"
        if ip == 0:
            tight_count += 1

    # 4. Also verify Step 4 extension directly on ALL fans of {0,1}^6 restricted to x_6 = 0!
    upper6 = enumerate_all_upper_fans(6)
    lower6 = {dual_fan(phi, 6) for phi in upper6}
    all_fans6 = upper6 | lower6
    for phi6 in all_fans6:
        # Restrict x_6 = 0 (indices 0..31)
        r_phi = phi6[:32]
        # Verify <lam, r_phi> >= 0 directly (even stronger: holds if r_phi in Cone(Gamma_fans,5) U {0}!)
        assert sum(lam[x] * r_phi[x] for x in range(32)) >= 0

    print(
        f"CHECK PASS: f* in Gamma_sub,5 cap <Gamma_sub,2> (1 aux var, finite weights); "
        f"<lam, Mod_5>=0, <lam, f*>=-12, <lam, phi>>=0 on all {len(all_fans5)} fans (k=5, "
        f"{len(upper5)} upper + {len(lower5)} lower, {tight_count} tight) and all {len(all_fans6)} "
        f"restricted fans (k=6)"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
