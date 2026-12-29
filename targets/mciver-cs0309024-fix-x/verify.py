"""Exact zero-float, zero-import verifier for targets/mciver-cs0309024-fix-x/.

Checks:
1. Validity of all transition functions in R.S (sums in [0, 1], exact payoffs).
2. Theorem 1 (purely demonic 3-state, exact rational arithmetic) for x = p = 1/2
   and for a grid of rational pairs 0 < x <= p < 1, over n = 0..20 iterations.
3. Theorem 2 (purely angelic 3-state, exact rational arithmetic) for x = q = 1/2
   and for a grid of rational pairs 0 < q <= x < 1, over n = 0..20 iterations.
4. Duality t_ang(e) = 1 - t_dem(1 - e) with p = 1 - q.
5. Corollary 1 (single fixed 6-state transformer failing for rational x in (0, 1)).
6. Corollary 2 (payoff-free 3-state demonic formula with constant A = (0, 0, 1)).
7. Corollary 3 (Cesaro averages strictly disagree with fixed-point game values).
8. Remark 2 sanity check on payoff-free constant-free nu-free monotone decay.
"""


def rat_norm_check(n, d):
    assert isinstance(n, int) and isinstance(d, int) and d > 0


def rat_add(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return (a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return (a[0] * b[0], a[1] * b[1])


def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_min(a, b):
    return a if rat_le(a, b) else b


def rat_max(a, b):
    return a if rat_le(b, a) else b


def rat_canon(r, pool):
    for c in pool:
        if rat_eq(r, c):
            return c
    return r


ZERO = (0, 1)
ONE = (1, 1)
HALF = (1, 2)


def check_valid_transition(k, num_states):
    """Verify k in R.S: each entry in [0, 1] and sum over S U {$} <= 1."""
    assert len(k) == num_states
    for s in range(num_states):
        probs, pay = k[s]
        assert len(probs) == num_states
        total = ZERO
        for sp in range(num_states):
            assert rat_le(ZERO, probs[sp]) and rat_le(probs[sp], ONE)
            total = rat_add(total, probs[sp])
        assert rat_le(ZERO, pay) and rat_le(pay, ONE)
        assert rat_le(total, ONE)
        # Expected payoff plus proper-state probabilities must be <= 1.
        assert rat_le(rat_add(total, pay), ONE)


def apply_next(k, e):
    out = []
    num_states = len(k)
    for s in range(num_states):
        probs, pay = k[s]
        acc = pay
        for sp in range(num_states):
            acc = rat_add(acc, rat_mul(probs[sp], e[sp]))
        out.append(acc)
    return tuple(out)


def vec_min(u, v):
    return tuple(rat_min(a, b) for a, b in zip(u, v))


def vec_max(u, v):
    return tuple(rat_max(a, b) for a, b in zip(u, v))


def vec_eq(u, v):
    return len(u) == len(v) and all(rat_eq(a, b) for a, b in zip(u, v))


def vec_le(u, v):
    return len(u) == len(v) and all(rat_le(a, b) for a, b in zip(u, v))


def vec_canon(u, pool):
    return tuple(rat_canon(a, pool) for a in u)


def make_dem(p):
    # k1: 0->1, 1->0, 2->$(1)
    k1 = (
        ((ZERO, ONE, ZERO), ZERO),
        ((ONE, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, ZERO), ONE),
    )
    # k2: 0->1, 1->(p to 2, deficit 1-p payoff 0), 2->$(1)
    k2 = (
        ((ZERO, ONE, ZERO), ZERO),
        ((ZERO, ZERO, p), ZERO),
        ((ZERO, ZERO, ZERO), ONE),
    )
    check_valid_transition(k1, 3)
    check_valid_transition(k2, 3)
    return k1, k2


def make_ang(q):
    one_minus_q = rat_sub(ONE, q)
    # k1': 0->1, 1->0, 2->$(0)
    k1 = (
        ((ZERO, ONE, ZERO), ZERO),
        ((ONE, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, ZERO), ZERO),
    )
    # k2': 0->1, 1->(1-q to 2, q expected payoff), 2->$(0)
    k2 = (
        ((ZERO, ONE, ZERO), ZERO),
        ((ZERO, ZERO, one_minus_q), q),
        ((ZERO, ZERO, ZERO), ZERO),
    )
    check_valid_transition(k1, 3)
    check_valid_transition(k2, 3)
    return k1, k2


def test_theorem1_demonic():
    pairs = [
        ((1, 2), (1, 2)),
        ((1, 3), (1, 2)),
        ((1, 5), (4, 5)),
        ((2, 7), (2, 7)),
        ((3, 10), (7, 10)),
        ((9, 10), (9, 10)),
    ]
    for x, p in pairs:
        assert rat_lt(ZERO, x) and rat_le(x, p) and rat_lt(p, ONE)
        k1, k2 = make_dem(p)
        px = rat_mul(p, x)
        odd = (x, px, ONE)
        even = (px, x, ONE)
        pool = (ZERO, ONE, x, p, px)
        e = (x, x, x)
        for step in range(1, 21):
            e = vec_canon(vec_min(apply_next(k1, e), apply_next(k2, e)), pool)
            expected = odd if (step & 1) == 1 else even
            assert vec_eq(e, expected), (x, p, step, e, expected)
        assert not vec_eq(odd, even)
        assert rat_lt(px, x)
        # Fixed point / game value check: t_dem(x, x, 1) == (x, x, 1)
        fp = (x, x, ONE)
        assert vec_eq(vec_min(apply_next(k1, fp), apply_next(k2, fp)), fp)
    return f"test_theorem1_demonic(pairs={len(pairs)},steps=20)=OK"


def test_theorem2_angelic():
    pairs = [
        ((1, 2), (1, 2)),
        ((1, 2), (2, 3)),
        ((1, 5), (1, 5)),
        ((1, 5), (4, 5)),
        ((3, 7), (5, 7)),
        ((1, 10), (9, 10)),
    ]
    for q, x in pairs:
        assert rat_lt(ZERO, q) and rat_le(q, x) and rat_lt(x, ONE)
        k1, k2 = make_ang(q)
        y = rat_add(q, rat_mul(rat_sub(ONE, q), x))
        odd = (x, y, ZERO)
        even = (y, x, ZERO)
        pool = (ZERO, ONE, q, x, y)
        e = (x, x, x)
        for step in range(1, 21):
            e = vec_canon(vec_max(apply_next(k1, e), apply_next(k2, e)), pool)
            expected = odd if (step & 1) == 1 else even
            assert vec_eq(e, expected), (q, x, step, e, expected)
        assert not vec_eq(odd, even)
        assert rat_lt(x, y)
        # Fixed point / game value check: t_ang(x, x, 0) == (x, x, 0)
        fp = (x, x, ZERO)
        assert vec_eq(vec_max(apply_next(k1, fp), apply_next(k2, fp)), fp)
    return f"test_theorem2_angelic(pairs={len(pairs)},steps=20)=OK"


def test_duality():
    qs = [(1, 2), (1, 3), (2, 5), (4, 7)]
    es = [
        ((0, 1), (1, 2), (1, 1)),
        ((1, 3), (2, 5), (3, 7)),
        ((1, 1), (1, 4), (0, 1)),
    ]
    for q in qs:
        p = rat_sub(ONE, q)
        dk1, dk2 = make_dem(p)
        ak1, ak2 = make_ang(q)
        for e in es:
            lhs = vec_max(apply_next(ak1, e), apply_next(ak2, e))
            inv_e = tuple(rat_sub(ONE, v) for v in e)
            d_val = vec_min(apply_next(dk1, inv_e), apply_next(dk2, inv_e))
            rhs = tuple(rat_sub(ONE, v) for v in d_val)
            assert vec_eq(lhs, rhs), (q, e, lhs, rhs)
    return f"test_duality(checks={len(qs) * len(es)})=OK"


def make_six_state_all():
    # States 0,1,2: demonic p = 1/2; states 3,4,5: angelic q = 1/2.
    def row_self(s):
        return (tuple(ONE if i == s else ZERO for i in range(6)), ZERO)

    k1 = (
        ((ZERO, ONE, ZERO, ZERO, ZERO, ZERO), ZERO),
        ((ONE, ZERO, ZERO, ZERO, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, ZERO, ZERO, ZERO, ZERO), ONE),
        row_self(3),
        row_self(4),
        row_self(5),
    )
    k2 = (
        ((ZERO, ONE, ZERO, ZERO, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, HALF, ZERO, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, ZERO, ZERO, ZERO, ZERO), ONE),
        row_self(3),
        row_self(4),
        row_self(5),
    )
    kp1 = (
        row_self(0),
        row_self(1),
        row_self(2),
        ((ZERO, ZERO, ZERO, ZERO, ONE, ZERO), ZERO),
        ((ZERO, ZERO, ZERO, ONE, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, ZERO, ZERO, ZERO, ZERO), ZERO),
    )
    kp2 = (
        row_self(0),
        row_self(1),
        row_self(2),
        ((ZERO, ZERO, ZERO, ZERO, ONE, ZERO), ZERO),
        ((ZERO, ZERO, ZERO, ZERO, ZERO, HALF), HALF),
        ((ZERO, ZERO, ZERO, ZERO, ZERO, ZERO), ZERO),
    )
    for k in (k1, k2, kp1, kp2):
        check_valid_transition(k, 6)
    return k1, k2, kp1, kp2


def apply_all(trans, e):
    k1, k2, kp1, kp2 = trans
    d = vec_min(apply_next(k1, e), apply_next(k2, e))
    a = vec_max(apply_next(kp1, e), apply_next(kp2, e))
    # Guard G = {0, 1, 2}
    return (d[0], d[1], d[2], a[3], a[4], a[5])


def test_corollary1_all_x():
    trans = make_six_state_all()
    xs = [(1, 10), (1, 4), (1, 3), (1, 2), (2, 3), (3, 4), (9, 10)]
    for x in xs:
        px = rat_mul(HALF, x)
        yx = rat_add(HALF, rat_mul(HALF, x))
        pool = (ZERO, ONE, HALF, x, px, yx)
        e = (x, x, x, x, x, x)
        for _ in range(10):
            e = vec_canon(apply_all(trans, e), pool)
        e_odd = vec_canon(apply_all(trans, e), pool)
        e_even = vec_canon(apply_all(trans, e_odd), pool)
        assert not vec_eq(e_odd, e_even), (x, e_odd, e_even)
        # Verify exact region witness
        if rat_le(x, HALF):
            assert rat_eq(e_odd[0], x) and rat_eq(e_odd[1], px)
            assert rat_eq(e_even[0], px) and rat_eq(e_even[1], x)
        if rat_le(HALF, x):
            assert rat_eq(e_odd[3], x) and rat_eq(e_odd[4], yx)
            assert rat_eq(e_even[3], yx) and rat_eq(e_even[4], x)
    return f"test_corollary1_all_x(xs={len(xs)})=OK"


def test_corollary2_payoff_free():
    # k^0_1, k^0_2 have pay == 0 at every state; constant A = (0, 0, 1).
    p = HALF
    x = HALF
    k1 = (
        ((ZERO, ONE, ZERO), ZERO),
        ((ONE, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, ONE), ZERO),
    )
    k2 = (
        ((ZERO, ONE, ZERO), ZERO),
        ((ZERO, ZERO, p), ZERO),
        ((ZERO, ZERO, ONE), ZERO),
    )
    check_valid_transition(k1, 3)
    check_valid_transition(k2, 3)
    for k in (k1, k2):
        for s in range(3):
            assert rat_eq(k[s][1], ZERO)
    const_a = (ZERO, ZERO, ONE)
    px = rat_mul(p, x)
    pool = (ZERO, ONE, x, p, px)
    e = (x, x, x)
    for step in range(1, 21):
        e = vec_canon(vec_max(vec_min(apply_next(k1, e), apply_next(k2, e)), const_a), pool)
        expected = (x, px, ONE) if (step & 1) == 1 else (px, x, ONE)
        assert vec_eq(e, expected), (step, e, expected)
    return "test_corollary2_payoff_free(steps=20)=OK"


def test_corollary3_cesaro():
    # For x = p = 1/2: Cesaro average of (1/2, 1/4, 1) and (1/4, 1/2, 1) is (3/8, 3/8, 1) != (1/2, 1/2, 1)
    d_odd = (HALF, (1, 4), ONE)
    d_even = ((1, 4), HALF, ONE)
    d_avg = tuple(rat_mul(HALF, rat_add(a, b)) for a, b in zip(d_odd, d_even))
    assert vec_eq(d_avg, ((3, 8), (3, 8), ONE))
    assert rat_lt(d_avg[0], HALF) and rat_lt(d_avg[1], HALF)
    # For angelic x = q = 1/2: Cesaro average of (1/2, 3/4, 0) and (3/4, 1/2, 0) is (5/8, 5/8, 0) != (1/2, 1/2, 0)
    a_odd = (HALF, (3, 4), ZERO)
    a_even = ((3, 4), HALF, ZERO)
    a_avg = tuple(rat_mul(HALF, rat_add(a, b)) for a, b in zip(a_odd, a_even))
    assert vec_eq(a_avg, ((5, 8), (5, 8), ZERO))
    assert rat_lt(HALF, a_avg[0]) and rat_lt(HALF, a_avg[1])
    # Symbolic check over pairs: (x + px)/2 < x and (x + q + (1-q)x)/2 > x
    for x, p in [((1, 3), (2, 3)), ((1, 5), (4, 5))]:
        avg0 = rat_mul(HALF, rat_add(x, rat_mul(p, x)))
        assert rat_lt(avg0, x)
    for q, x in [((1, 3), (2, 3)), ((1, 5), (4, 5))]:
        y = rat_add(q, rat_mul(rat_sub(ONE, q), x))
        avg0 = rat_mul(HALF, rat_add(x, y))
        assert rat_lt(x, avg0)
    return "test_corollary3_cesaro=OK"


def test_remark2_payoff_free_no_const():
    # Sanity check: payoff-free, constant-free, mixed min/max transformer decays monotonically from Const{x}.
    k1 = (
        ((ZERO, ONE, ZERO), ZERO),
        ((ONE, ZERO, ZERO), ZERO),
        ((ZERO, ZERO, HALF), ZERO),
    )
    k2 = (
        ((HALF, HALF, ZERO), ZERO),
        ((ZERO, ZERO, ONE), ZERO),
        ((ONE, ZERO, ZERO), ZERO),
    )
    check_valid_transition(k1, 3)
    check_valid_transition(k2, 3)
    e = (HALF, HALF, HALF)
    for _ in range(10):
        d = vec_min(apply_next(k1, e), apply_next(k2, e))
        a = vec_max(apply_next(k1, e), apply_next(k2, e))
        nxt = (d[0], a[1], d[2])
        assert vec_le(nxt, e), (nxt, e)
        e = nxt
    return "test_remark2_payoff_free_no_const(steps=10)=OK"


def main():
    msgs = [
        test_theorem1_demonic(),
        test_theorem2_angelic(),
        test_duality(),
        test_corollary1_all_x(),
        test_corollary2_payoff_free(),
        test_corollary3_cesaro(),
        test_remark2_payoff_free_no_const(),
    ]
    print(" ".join(msgs))
    print("PASS")


if __name__ == "__main__":
    main()
