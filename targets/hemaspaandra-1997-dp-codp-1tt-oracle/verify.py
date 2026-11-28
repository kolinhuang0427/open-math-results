#!/usr/bin/env python3
"""Exact-arithmetic verifier for targets/hemaspaandra-1997-dp-codp-1tt-oracle.

Verifies:
1. Exhaustively over all 20 monotone Boolean functions on {0,1}^3, no f in DP_mon cap coDP_mon
   agrees with D_h = ~(X_0 XOR Z) on the 4 *-valid inputs {(1,0,0),(0,1,0),(1,0,1),(0,1,1)}.
2. Verifies the explicit NP difference representation U_1 - U_2 = ~(U_3 - U_4) = D_h
   both inside P_h (under invariant X_1 = ~X_0) and outside P_h (X_0=X_1=Z=0, P_h=0).
3. Verifies downward closure of DP cap coDP under 1-tt reductions across all 4 unary truth
   tables {0, 1, id, not} and all 16 truth-table combinations.
"""
from __future__ import annotations


def is_monotone(mask: int) -> bool:
    for x in range(8):
        if (mask >> x) & 1:
            for y in range(8):
                if (x & y) == x and not ((mask >> y) & 1):
                    return False
    return True


def verify_dp_mon_cap_codp_mon() -> bool:
    monos = [m for m in range(256) if is_monotone(m)]
    assert len(monos) == 20, f"Expected 20 monotone 3-var functions, got {len(monos)}"

    dp_mon = {m1 & (~m2 & 255) for m1 in monos for m2 in monos}
    dp_cap_codp = {f for f in dp_mon if (~f & 255) in dp_mon}

    # Check exact 4-line contradiction: every f in dp_cap_codp agreeing on (0,1,0)=1,(0,1,1)=0
    # has f(1,1,1)=0, while agreeing on (1,0,0)=1,(1,0,1)=0 forces f(1,1,1)=1.
    # Assignments: bit0=X0, bit1=X1, bit2=Z
    # (1,0,0)=1 -> 0; (0,1,0)=2 -> 1; (1,0,1)=5 -> 1; (0,1,1)=6 -> 0
    hits = [
        f
        for f in dp_cap_codp
        if ((f >> 1) & 1) == 0
        and ((f >> 2) & 1) == 1
        and ((f >> 5) & 1) == 1
        and ((f >> 6) & 1) == 0
    ]
    print(f"Monotone 3-var functions: {len(monos)}; DP_mon cap coDP_mon: {len(dp_cap_codp)}; D_h hits: {len(hits)}")
    return len(hits) == 0


def verify_dh_representation() -> bool:
    # Check both P_h=0 (where X0=X1=Z=0) and P_h=1 with X1 = 1 - X0
    cases = [(0, 0, 0, 0)] + [(1, x0, 1 - x0, z) for x0 in (0, 1) for z in (0, 1)]
    for ph, x0, x1, z in cases:
        u1 = x1 | (x0 & z)
        u2 = x1 & z
        u3 = (1 - ph) | x0 | (x1 & z)
        u4 = x0 & z
        dp_val = u1 & (1 - u2)
        codp_val = 1 - (u3 & (1 - u4))
        expected = 1 if (ph == 1 and x0 == z) else 0
        if dp_val != expected or codp_val != expected:
            print(f"Mismatch at ph={ph}, x0={x0}, x1={x1}, z={z}: dp={dp_val}, codp={codp_val}, exp={expected}")
            return False
    print("D_h explicit NP-difference representation verified on all P_h/X0/X1/Z cases.")
    return True


def verify_1tt_downward_closure() -> bool:
    # For any B = B1 - B2 = ~(B3 - B4) and any 1-tt evaluator mode in {0, 1, id, not}:
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    dp_b = b1 & (1 - b2)
                    codp_b = 1 - (b3 & (1 - b4))
                    if dp_b != codp_b:
                        continue
                    b_val = dp_b
                    for mode in range(4):
                        p1 = 1 if mode == 1 else 0
                        pid = 1 if mode == 2 else 0
                        pnot = 1 if mode == 3 else 0
                        expected = [0, 1, b_val, 1 - b_val][mode]
                        # DP construction for L:
                        l_u1 = p1 | (pid & b1) | (pnot & b3)
                        l_u2 = (pid & b2) | (pnot & b4)
                        l_dp = l_u1 & (1 - l_u2)
                        # coDP construction for L (via DP for ~L):
                        nl_u1 = (1 - p1 - pid - pnot) | (pid & b3) | (pnot & b1)
                        nl_u2 = (pid & b4) | (pnot & b2)
                        l_codp = 1 - (nl_u1 & (1 - nl_u2))
                        if l_dp != expected or l_codp != expected:
                            return False
    print("DP cap coDP 1-tt downward closure formulas verified on all valid B and modes.")
    return True


if __name__ == "__main__":
    ok = (
        verify_dp_mon_cap_codp_mon()
        and verify_dh_representation()
        and verify_1tt_downward_closure()
    )
    print("PASS" if ok else "FAIL")
    if not ok:
        raise SystemExit(1)
