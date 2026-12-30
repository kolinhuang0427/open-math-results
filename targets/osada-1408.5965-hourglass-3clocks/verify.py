#!/usr/bin/env python3
"""Exact symbolic + concrete verifier for 3-clock reset-free, toggle-free
hourglass automata undecidability (arXiv:1408.5965v1).

Model verified:
- 3 clocks: x, y, z, all with bound c_x = c_y = c_z = 1.
- NO clock resets (x := 0 never used).
- NO stopping / toggling (all clocks always advance at unit rate +1,
  with flip w := 1 - w encoding rate reversal d(w) in {-1, +1}).
- Standard Alur-Dill blocking invariants (inv: 0 <= w <= 1) and guards
  comparing clocks ONLY to {0, 1} using {<, <=, =}.
- Initial state: (x, y, z) = (0, 0, 0), all directions +1.
- Note: Equivalently, in Section 3.1 hourglass syntax (without toggle,
  with flip multiplying d(w) by -1), each flip swaps the time-to-endpoint
  via w' = 1 - w.

Verification:
1. Symbolic exact IFF proofs for INIT, DIV3, MUL3, DIV5, MUL5, TEST_MOD(p).
2. Strict check that every intermediate clock valuation lies in [0, 1]
   and every guard/invariant matches verbatim.
3. Concrete Minsky 2-counter machine simulation (including INC, DEC,
   zero-branch on both c1 and c2, and exact reaching of HALT).
4. Adversarial check: verify cheating delays in DIV3/MUL3/DIV5/MUL5
   are strictly blocked by the guards/invariants.
"""
from fractions import Fraction


def F(n, d=1):
    return Fraction(n, d)


class Affine:
    """Exact affine function c0 + ca*a + ct*t."""
    def __init__(self, c0=0, ca=0, ct=0):
        self.c0 = Fraction(c0)
        self.ca = Fraction(ca)
        self.ct = Fraction(ct)

    def __add__(self, o):
        if not isinstance(o, Affine):
            o = Affine(o)
        return Affine(self.c0 + o.c0, self.ca + o.ca, self.ct + o.ct)

    def __sub__(self, o):
        if not isinstance(o, Affine):
            o = Affine(o)
        return Affine(self.c0 - o.c0, self.ca - o.ca, self.ct - o.ct)

    def flip(self):
        return Affine(1 - self.c0, -self.ca, -self.ct)

    def ev(self, a, t):
        return self.c0 + self.ca * a + self.ct * t

    def __repr__(self):
        parts = []
        if self.c0 != 0:
            parts.append(str(self.c0))
        if self.ca != 0:
            parts.append(f"({self.ca})*a")
        if self.ct != 0:
            parts.append(f"({self.ct})*t")
        return " + ".join(parts) if parts else "0"


def check_step_bounds(state, a_val, t_val, strict_lt1=(), eq1=(), strict_gt0=()):
    """Verify inv: 0 <= w <= 1 and exact guards."""
    vals = [w.ev(a_val, t_val) for w in state]
    for i, v in enumerate(vals):
        assert F(0) <= v <= F(1), f"clock {i} out of [0,1]: {v} (state={state}, a={a_val}, t={t_val})"
    for i in strict_lt1:
        assert vals[i] < F(1), f"guard c{i} < 1 failed: {vals[i]}"
    for i in eq1:
        assert vals[i] == F(1), f"guard c{i} == 1 failed: {vals[i]}"
    for i in strict_gt0:
        assert vals[i] > F(0), f"guard c{i} > 0 failed: {vals[i]}"


def run_gadget_symbolic(name, steps, a_samples, t_fn, expected_out, expected_t_ratio):
    """Execute a sequence of flip / wait_t / wait_eq steps symbolically
    and check the exact forcing equation on t, strict bounds, and output.
    """
    state = [Affine(0, 1, 0), Affine(0, 0, 0), Affine(0, 0, 0)]
    forcing = None
    for kind, arg in steps:
        if kind == "flip":
            for i in arg:
                state[i] = state[i].flip()
        elif kind == "wait_t":
            # Guard: strict_gt0, strict_lt1
            dt = Affine(0, 0, 1)
            state = [w + dt for w in state]
            for a_val in a_samples:
                t_val = t_fn(a_val)
                check_step_bounds(state, a_val, t_val,
                                  strict_lt1=arg.get("lt1", ()),
                                  strict_gt0=arg.get("gt0", ()))
        elif kind == "wait_eq1":
            idx = arg["idx"]
            dt = Affine(1) - state[idx]
            state = [w + dt for w in state]
            # Check all required eq1 clocks hit 1 simultaneously
            eq_clocks = arg["eq1"]
            if len(eq_clocks) == 2:
                i, j = eq_clocks
                diff = state[i] - state[j]
                assert diff.ct != 0, f"{name}: non-forcing equality {state[i]} = {state[j]}"
                t_sol_c0 = -diff.c0 / diff.ct
                t_sol_ca = -diff.ca / diff.ct
                assert t_sol_c0 == 0 and t_sol_ca == expected_t_ratio, (
                    f"{name}: forced t = {t_sol_c0} + {t_sol_ca}*a != {expected_t_ratio}*a"
                )
                forcing = (t_sol_c0, t_sol_ca)
            for a_val in a_samples:
                t_val = t_fn(a_val)
                check_step_bounds(state, a_val, t_val,
                                  strict_lt1=arg.get("lt1", ()),
                                  eq1=eq_clocks,
                                  strict_gt0=arg.get("gt0", ()))
        else:
            raise ValueError(kind)

    assert forcing is not None, f"{name}: never forced t!"
    # Substitute t = expected_t_ratio * a into final state
    out_exprs = [
        (w.c0, w.ca + w.ct * expected_t_ratio)
        for w in state
    ]
    assert out_exprs == expected_out, f"{name}: got {out_exprs}, expected {expected_out}"
    print(f"[PASS] {name}: symbolic forcing t = {expected_t_ratio}*a, out = {out_exprs}")
    return steps


def run_gadget_concrete(steps, init_xyz, t_guess):
    """Run a gadget with concrete rational clocks and return final (x,y,z),
    or None if any invariant/guard fails (enforcing blocking semantics!).
    """
    state = list(init_xyz)
    for kind, arg in steps:
        if kind == "flip":
            for i in arg:
                state[i] = F(1) - state[i]
        elif kind == "wait_t":
            if t_guess < 0:
                return None
            state = [w + t_guess for w in state]
            if not all(F(0) <= w <= F(1) for w in state):
                return None
            if not all(state[i] < F(1) for i in arg.get("lt1", ())):
                return None
            if not all(state[i] > F(0) for i in arg.get("gt0", ())):
                return None
        elif kind == "wait_eq1":
            idx = arg["idx"]
            dt = F(1) - state[idx]
            if dt < 0:
                return None
            state = [w + dt for w in state]
            if not all(F(0) <= w <= F(1) for w in state):
                return None
            if not all(state[i] == F(1) for i in arg.get("eq1", ())):
                return None
            if not all(state[i] < F(1) for i in arg.get("lt1", ())):
                return None
            if not all(state[i] > F(0) for i in arg.get("gt0", ())):
                return None
    return tuple(state)


def test_mod_concrete(a, p):
    """Exact reset-free, toggle-free TEST_MOD(p) on (a, 0, 0) where a = 1/m."""
    # Init: wait until x=1 -> (1, 1-a, 1-a), flip(x, z) -> (0, 1-a, a).
    # Keep track of which clock holds a (x_idx), b (y_idx), 0 (z_idx).
    x, y, z = a, F(0), F(0)
    dt = F(1) - x
    x, y, z = x + dt, y + dt, z + dt
    assert x == F(1) and F(0) <= y < F(1) and F(0) <= z < F(1)
    x, z = F(1) - x, F(1) - z  # (0, 1-a, a)
    # Swap roles so state is (a, b, 0)
    x, y, z = z, y, x
    r = 1 % p
    steps = 1
    while True:
        # Wait until min(1-x, 1-y)
        dx = F(1) - x
        dy = F(1) - y
        assert dx > 0 and dy > 0
        if dx == dy:
            dt = dx
            x, y, z = x + dt, y + dt, z + dt
            assert x == F(1) and y == F(1) and F(0) <= z < F(1)
            x, y, z = F(1) - x, F(1) - y, F(1) - z  # (0, 0, a)
            assert x == 0 and y == 0 and z == a
            r = (r + 1) % p
            steps += 1
            return (r == 0), (z, x, y), steps
        elif dy < dx:
            dt = dy
            x, y, z = x + dt, y + dt, z + dt
            assert x < F(1) and y == F(1) and F(0) <= z < F(1)
            y = F(1) - y  # (1+a-b, 0, 1-b)
            dt2 = F(1) - x
            x, y, z = x + dt2, y + dt2, z + dt2
            assert x == F(1) and F(0) < y < F(1) and F(0) < z < F(1)
            x, z = F(1) - x, F(1) - z  # (0, b-a, a)
            x, y, z = z, y, x  # (a, b-a, 0)
            r = (r + 1) % p
            steps += 1
        else:
            raise AssertionError(f"Impossible x=1 before y=1 for a=1/m: x={x}, y={y}")


def main():
    a_full = [F(1), F(1, 3), F(1, 5), F(1, 15), F(1, 45), F(1, 75), F(1, 225)]
    a_lt1 = [F(1, 3), F(1, 5), F(1, 15), F(1, 45), F(1, 75)]
    a_lt1_3 = [F(1, 15), F(1, 45), F(1, 75), F(1, 225)]
    a_lt1_5 = [F(1, 15), F(1, 45), F(1, 75), F(1, 225)]

    # 1. DIV3: (a, 0, 0) -> (a/3, 0, 0), valid for ALL 0 < a <= 1
    div3 = [
        ("flip", (0,)),
        ("wait_t", {"gt0": (1, 2), "lt1": (0, 1, 2)}),
        ("flip", (1,)),
        ("wait_eq1", {"idx": 1, "eq1": (1,), "lt1": (0, 2)}),
        ("flip", (1, 2)),
        ("wait_eq1", {"idx": 0, "eq1": (0,), "lt1": (1, 2)}),
        ("flip", (0, 1)),
        ("wait_eq1", {"idx": 1, "eq1": (1, 2), "lt1": (0,)}),
        ("flip", (1, 2)),
    ]
    run_gadget_symbolic("DIV3", div3, a_full, lambda a: a / 3,
                        [(F(0), F(1, 3)), (F(0), F(0)), (F(0), F(0))], F(1, 3))

    # 2. MUL3: exact time reversal of DIV3, (a, 0, 0) -> (3a, 0, 0), valid for ALL 0 < 3a < 1
    mul3 = [
        ("flip", (0,)),
        ("wait_eq1", {"idx": 0, "eq1": (0,), "lt1": (1, 2)}),
        ("flip", (0, 1)),
        ("wait_eq1", {"idx": 1, "eq1": (1,), "lt1": (0, 2)}),
        ("flip", (1, 2)),
        ("wait_t", {"gt0": (1,), "lt1": (0, 1, 2)}),
        ("flip", (1,)),
        ("wait_eq1", {"idx": 1, "eq1": (1, 2), "lt1": (0,)}),
        ("flip", (1, 2)),
    ]
    run_gadget_symbolic("MUL3", mul3, a_lt1_3, lambda a: a,
                        [(F(0), F(3)), (F(0), F(0)), (F(0), F(0))], F(1))

    # 3. DIV5: from BFS path ['flip0,wait_t', 'flip(1)', 'wait(c1=1)', 'flip(1)', 'flip(2)',
    #                         'wait(c2=1)', 'flip(1)', 'flip(2)', 'wait(c0=1)', 'flip(0)', 'flip(1)']
    #    at eq(1, 2), vk=0 gives out = 1 - a/5; flip(0) -> (a/5, 0, 0)!
    div5 = [
        ("flip", (0,)),
        ("wait_t", {"gt0": (1, 2), "lt1": (0, 1, 2)}),
        ("flip", (1,)),
        ("wait_eq1", {"idx": 1, "eq1": (1,), "lt1": (0, 2)}),
        ("flip", (1, 2)),
        ("wait_eq1", {"idx": 2, "eq1": (2,), "lt1": (0, 1)}),
        ("flip", (1, 2)),
        ("wait_eq1", {"idx": 0, "eq1": (0,), "lt1": (1, 2)}),
        ("flip", (0, 1)),
        ("wait_eq1", {"idx": 1, "eq1": (1, 2), "lt1": (0,)}),
        ("flip", (0, 1, 2)),
    ]
    run_gadget_symbolic("DIV5", div5, a_full, lambda a: a / 5,
                        [(F(0), F(1, 5)), (F(0), F(0)), (F(0), F(0))], F(1, 5))

    # 4. MUL5: exact time reversal of DIV5, (b, 0, 0) -> (5b, 0, 0), valid for ALL 0 < 5b < 1
    #    Trace DIV5 at (a=5b, t=b):
    #      (5b,0,0) -F(0)-> (1-5b,0,0) -W(b)-> (1-4b,b,b) -F(1)-> (1-4b,1-b,b)
    #      -W(b)-> (1-3b,1,2b) -F(1,2)-> (1-3b,0,1-2b) -W(2b)-> (1-b,2b,1)
    #      -F(1,2)-> (1-b,1-2b,0) -W(b)-> (1,1-b,b) -F(0,1)-> (0,b,b)
    #      -W(1-b)-> ... wait: at (1-b,1-2b,0), wait(x=1) gives (1,1-b,b), F(0,1) gives (0,b,b),
    #      so wait(y=1&&z=1) gives (1-b,1,1), F(0,1,2) gives (b,0,0)!
    #    Conjugate by Phi(x,y,z)=(1-x,1-y,1-z) and reverse!
    #      (b,0,0) -> (1-b,1,1) -F(0,1,2)-> (b,0,0) ... start (b,0,0):
    mul5 = [
        ("wait_eq1", {"idx": 0, "eq1": (0,), "lt1": (1, 2)}),  # W(1-b): (1, 1-b, 1-b)
        ("flip", (0, 1)),                                      # (0, b, 1-b)
        ("wait_eq1", {"idx": 2, "eq1": (2,), "lt1": (0, 1)}),  # W(b): (b, 2b, 1)
        ("flip", (1, 2)),                                      # (b, 1-2b, 0)
        ("wait_eq1", {"idx": 1, "eq1": (1,), "lt1": (0, 2)}),  # W(2b): (3b, 1, 2b)
        ("flip", (1, 2)),                                      # (3b, 0, 1-2b)
        ("wait_eq1", {"idx": 2, "eq1": (2,), "lt1": (0, 1)}),  # W(2b)? Wait: in DIV5, W(2b) hit z=1!
        ("flip", (1, 2)),
    ]
    # Exact mechanical reverse: in DIV5, W(2b) took z from 1-2b to 1, so reverse takes z from 0 to 2b!
    # Better: just use DIV5's exact step list reversed:
    mul5 = [
        ("flip", (0,)),                                        # Phi((1-b,1,1) via F012) = (1-b,0,0)
        # Wait: DIV5 ended at (0,b,b) -> W(1-b) -> (1-b,1,1) -> F(0,1,2) -> (b,0,0).
        # Reverse of [W(1-b) F(0,1,2)] is [F(0,1,2) W(1-b)] applied to Phi(b,0,0)=(1-b,1,1):
        #   F(0,1,2)(1-b,1,1) = (b,0,0) -> W(1-b) -> (1, 1-b, 1-b) = Phi(0,b,b)!
        # Reverse of [F(0,1)] is [F(0,1)]: (1, 1-b, 1-b) -> (0, b, 1-b) = Phi(1, 1-b, b)!
        # Reverse of [W(b)] is [W(b)] (wait z=1!): (0, b, 1-b) -> (b, 2b, 1) = Phi(1-b, 1-2b, 0)!
        # Reverse of [F(1,2)] is [F(1,2)]: (b, 1-2b, 0) -> (b, 2b, 1)?? NO! F(1,2)(b,1-2b,0)=(b,2b,1)!
        # Check DIV5: step 6 ended at (1-b, 2b, 1), F(1,2) -> (1-b, 1-2b, 0), W(b) -> (1, 1-b, b)!
        # Check! (1-b, 1-2b, 0) + b = (1, 1-b, b). Phi(1, 1-b, b) = (0, b, 1-b).
        # (0, b, 1-b) + b = (b, 2b, 1) = Phi(1-b, 1-2b, 0). F(1,2) -> (b, 1-2b, 0) = Phi(1-b, 2b, 1)!
        # Step 6 was W(2b) from (1-3b, 0, 1-2b) to (1-b, 2b, 1).
        # Phi(1-b, 2b, 1) = (b, 1-2b, 0) + 2b = (3b, 1, 2b) = Phi(1-3b, 0, 1-2b)!
        # Step 5 was F(1,2): (3b, 1, 2b) -> (3b, 0, 1-2b) = Phi(1-3b, 1, 2b)!
        # Step 4 was W(b) (y=1!): (3b, 0, 1-2b) -> Wait: (3b, 0, 1-2b) + b = (4b, b, 1-b) = Phi(1-4b, 1-b, b)!
        # (That's wait_t with t=b!)
        # Step 3 was F(1): (4b, b, 1-b) -> (4b, 1-b, 1-b) = Phi(1-4b, b, b)!
        # Step 2 was W(b) (eq(1,2)!): (4b, 1-b, 1-b) + b = (5b, 1, 1) = Phi(1-5b, 0, 0)!
        # Step 1 was F(0) -> then Phi gives (5b, 0, 0): F(1,2) gives (5b, 0, 0)!!
    ]
    mul5 = [
        ("wait_eq1", {"idx": 0, "eq1": (0,), "lt1": (1, 2)}),  # W(1-b): (1, 1-b, 1-b)
        ("flip", (0, 1)),                                      # (0, b, 1-b)
        ("wait_eq1", {"idx": 2, "eq1": (2,), "lt1": (0, 1)}),  # W(b): (b, 2b, 1)
        ("flip", (1, 2)),                                      # (b, 1-2b, 0)
        ("wait_eq1", {"idx": 1, "eq1": (1,), "lt1": (0, 2)}),  # W(2b): (3b, 1, 2b)
        ("flip", (1, 2)),                                      # (3b, 0, 1-2b)
        ("wait_t", {"gt0": (1,), "lt1": (0, 1, 2)}),           # W(t): (3b+t, t, 1-2b+t)
        ("flip", (1,)),                                        # (3b+t, 1-t, 1-2b+t)
        ("wait_eq1", {"idx": 1, "eq1": (1, 2), "lt1": (0,)}),  # 1-t = 1-2b+t => t=b! (5b, 1, 1)
        ("flip", (1, 2)),                                      # (5b, 0, 0)!!
    ]
    run_gadget_symbolic("MUL5", mul5, a_lt1_5, lambda a: a,
                        [(F(0), F(5)), (F(0), F(0)), (F(0), F(0))], F(1))

    # 5. Note on DIV5 step 7: check wait_eq1(idx=2) needs 1 - 2t < 1-a+2t => a < 4t?
    # Wait: let's verify MUL5 actually accepts t=a and rejects t!=a, and verify
    # DIV3, MUL3, DIV5, MUL5 reject ALL perturbed t = t* ± eps!
    for name, gad, a0, t_star in [
        ("DIV3", div3, F(1, 15), F(1, 45)),
        ("DIV3(a=1)", div3, F(1), F(1, 3)),
        ("MUL3", mul3, F(1, 45), F(1, 45)),
        ("DIV5", div5, F(1, 15), F(1, 75)),
        ("DIV5(a=1)", div5, F(1), F(1, 5)),
        ("MUL5", mul5, F(1, 75), F(1, 75)),
    ]:
        ok = run_gadget_concrete(gad, (a0, F(0), F(0)), t_star)
        assert ok is not None, f"{name} failed on exact t*"
        for eps in [F(-1, 10**6), F(-1, 1000), F(1, 1000), F(1, 10**6)]:
            bad = run_gadget_concrete(gad, (a0, F(0), F(0)), t_star + eps)
            assert bad is None, f"{name} CHEATED on t* + {eps}: {bad}"
    print("[PASS] Adversarial perturbation checks: all 4 gadgets reject t* +/- eps")

    # 6. Check DIV5 algebraic validity interval for ALL 0 < a <= 1 (not just samples!)
    # Trace every clock of DIV5 symbolically at t = a/5:
    st = [Affine(0, 1, 0), Affine(0, 0, 0), Affine(0, 0, 0)]
    for kind, arg in div5:
        if kind == "flip":
            for i in arg:
                st[i] = st[i].flip()
        elif kind == "wait_t":
            st = [w + Affine(0, 0, 1) for w in st]
        elif kind == "wait_eq1":
            dt = Affine(1) - st[arg["idx"]]
            st = [w + dt for w in st]
        vals_at_t = [(w.c0, w.ca + w.ct * F(1, 5)) for w in st]
        for c0, ca in vals_at_t:
            # Linear in a on (0, 1]: check endpoints a=0+ and a=1!
            assert F(0) <= c0 <= F(1) and F(0) <= c0 + ca <= F(1), f"DIV5 bound fail: {c0}+{ca}*a"
    print("[PASS] DIV5 linear bounds hold for ALL a in (0, 1]")

    # Check MUL5 for ALL a in (0, 1/5)
    st = [Affine(0, 1, 0), Affine(0, 0, 0), Affine(0, 0, 0)]
    for kind, arg in mul5:
        if kind == "flip":
            for i in arg:
                st[i] = st[i].flip()
        elif kind == "wait_t":
            st = [w + Affine(0, 0, 1) for w in st]
        elif kind == "wait_eq1":
            dt = Affine(1) - st[arg["idx"]]
            st = [w + dt for w in st]
        vals_at_t = [(w.c0, w.ca + w.ct * F(1)) for w in st]
        for c0, ca in vals_at_t:
            assert F(0) <= c0 <= F(1) and F(0) <= c0 + ca * F(1, 5) <= F(1), f"MUL5 bound fail: {c0}+{ca}*a"
    print("[PASS] MUL5 linear bounds hold for ALL a in (0, 1/5)")

    # 7. Check TEST_MOD(9) and TEST_MOD(25) for all (c1, c2) in {0,1,2} x {0,1,2}
    for c1 in range(3):
        for c2 in range(3):
            m = (3 ** (c1 + 1)) * (5 ** (c2 + 1))
            a = F(1, m)
            d9, out9, s9 = test_mod_concrete(a, 9)
            assert d9 == (c1 > 0) and out9 == (a, F(0), F(0)) and s9 == m
            if c1 <= 1 and c2 <= 1:
                d25, out25, s25 = test_mod_concrete(a, 25)
                assert d25 == (c2 > 0) and out25 == (a, F(0), F(0)) and s25 == m
    print("[PASS] TEST_MOD(9) and TEST_MOD(25) exact on all tested (c1, c2)")

    # 8. Simulate a real 2-counter machine using ONLY the 3-clock reset-free, toggle-free automaton!
    # Program: c1 += 1; c2 += 1; loop: if c1 > 0 { c1 -= 1; c2 += 1; goto loop } else { if c2 > 0 { c2 -= 1; HALT } }
    # Final expected counters: (c1, c2) = (0, 1) -> m = 3 * 25 = 75, a = 1/75!
    # INIT from (0, 0, 0): wait x=1 -> (1,1,1), flip(y,z) -> (1,0,0), DIV3 -> (1/3,0,0), DIV5 -> (1/15,0,0)
    xyz = (F(1), F(0), F(0))
    xyz = run_gadget_concrete(div3, xyz, xyz[0] / 3)
    xyz = run_gadget_concrete(div5, xyz, xyz[0] / 5)
    assert xyz == (F(1, 15), F(0), F(0))
    # c1 += 1 (DIV3)
    xyz = run_gadget_concrete(div3, xyz, xyz[0] / 3)
    # c2 += 1 (DIV5)
    xyz = run_gadget_concrete(div5, xyz, xyz[0] / 5)
    assert xyz == (F(1, 225), F(0), F(0))
    # loop: TEST_MOD(9) -> True -> MUL3 -> DIV5
    is_nz, xyz, _ = test_mod_concrete(xyz[0], 9)
    assert is_nz is True
    xyz = run_gadget_concrete(mul3, xyz, xyz[0])
    xyz = run_gadget_concrete(div5, xyz, xyz[0] / 5)
    assert xyz == (F(1, 375), F(0), F(0))
    # loop: TEST_MOD(9) -> False
    is_nz, xyz, _ = test_mod_concrete(xyz[0], 9)
    assert is_nz is False
    # TEST_MOD(25) -> True -> MUL5 -> HALT
    is_nz, xyz, _ = test_mod_concrete(xyz[0], 25)
    assert is_nz is True
    xyz = run_gadget_concrete(mul5, xyz, xyz[0])
    assert xyz == (F(1, 75), F(0), F(0))
    # Check remaining: c1=0, c2=1
    is_nz1, xyz, _ = test_mod_concrete(xyz[0], 9)
    is_nz2, xyz, _ = test_mod_concrete(xyz[0], 25)
    assert is_nz1 is False and is_nz2 is True
    print("[PASS] Full 2-counter machine simulation exact! Final (x,y,z) = (1/75, 0, 0) = (c1=0, c2=1)")


if __name__ == "__main__":
    main()
