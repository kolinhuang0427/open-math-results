"""Exact zero-float verifier for dangeli-1410.6097-transitive-dual-free.

Checks:
1. Transducer A (Q={0,1}, A={0,1}) is minimal, complete, deterministic.
2. q_0^2 == id on A^* (product automaton bisimulation).
3. Homomorphism phi(0)=1, phi(1)=101 satisfies phi(g)(0v) = 0 g(v) for g in {0,1}
   (exact product-automaton check on 0-prefixed words).
4. Exhaustive transitivity of S(A) on A^n for n=1..6 (every x reaches every y).
5. Dual transducer dA matches p --a|b--> q <=> a --p|q--> b.
6. In S(dA): generators 0 and 1 are distinct (0(q1)=q0 != q1=1(q1)),
   0*1 == 1*0 identically on Q^* (exact product-automaton bisimulation),
   and 0^k(q1)=q0, 1^k(q1)=q1 for all k>=1 (ruling out common-power relation 0^j = 1^i).
7. Re-check of both left-to-right and right-to-left composition orders.
"""

from collections import deque
from itertools import product

# A: trans[q][a] = q', out[q][a] = b
TRANS = ((0, 0), (0, 1))
OUT = ((1, 0), (0, 0))

# Dual dA: D_TRANS[a][q] = b, D_OUT[a][q] = q'
D_TRANS = tuple(tuple(OUT[q][a] for q in (0, 1)) for a in (0, 1))
D_OUT = tuple(tuple(TRANS[q][a] for q in (0, 1)) for a in (0, 1))


def step_prod(next_st, emit, states, letter):
    """Product automaton transition (L142): q1 --a|c--> q1', q2 --c|b--> q2'."""
    nxt = []
    cur = letter
    for q in states:
        out_sym = emit[q][cur]
        nxt.append(next_st[q][cur])
        cur = out_sym
    return tuple(nxt), cur


def step_prod_right(next_st, emit, states, letter):
    """Right-acts-first product transition: (q1 q2)(a) = q1(q2(a)) (matching L143)."""
    nxt_rev = []
    cur = letter
    for q in reversed(states):
        out_sym = emit[q][cur]
        nxt_rev.append(next_st[q][cur])
        cur = out_sym
    return tuple(reversed(nxt_rev)), cur


def apply_seq(next_st, emit, q_word, word):
    """Apply product transducer q_word (left-acts-first, L142) to word."""
    cur_st = tuple(q_word)
    res = []
    for ch in word:
        cur_st, ch_out = step_prod(next_st, emit, cur_st, ch)
        res.append(ch_out)
    return tuple(res)


def apply_seq_right(next_st, emit, q_word, word):
    """Apply product transducer q_word (right-acts-first, L143) to word."""
    cur_st = tuple(q_word)
    res = []
    for ch in word:
        cur_st, ch_out = step_prod_right(next_st, emit, cur_st, ch)
        res.append(ch_out)
    return tuple(res)


def equiv_transducers(next_st, emit, alpha, w1, w2, step_fn=step_prod):
    """Exact BFS equivalence check of product states w1 and w2 over all words in alpha^*."""
    init = (tuple(w1), tuple(w2))
    seen = {init}
    dq = deque([init])
    while dq:
        s1, s2 = dq.popleft()
        for a in alpha:
            ns1, o1 = step_fn(next_st, emit, s1, a)
            ns2, o2 = step_fn(next_st, emit, s2, a)
            if o1 != o2:
                return False
            pair = (ns1, ns2)
            if pair not in seen:
                seen.add(pair)
                dq.append(pair)
    return True


def main():
    # 1. Verify dual definition matches L167: p --a|b--> q <=> a --p|q--> b
    for p in (0, 1):
        for a in (0, 1):
            q = TRANS[p][a]
            b = OUT[p][a]
            assert D_TRANS[a][p] == b
            assert D_OUT[a][p] == q

    # Check minimality of A: q0(0) = 1 != 0 = q1(0)
    assert OUT[0][0] != OUT[1][0]

    # 2. Check q0^2 == id on A^* (empty word () acts as identity)
    assert equiv_transducers(TRANS, OUT, (0, 1), (0, 0), ())

    # 3. Check phi(q0) = q1 and phi(q1) = q1 q0 q1 on all 0-prefixed inputs 0v:
    # Under L142 product order (left acts first), q1(0v) = 0 q0(v) and (q1 q0 q1)(0v) = 0 q1(v).
    # First output on 0 must be 0, and residual state must equal (0,) and (1,) respectively.
    st_a, out_a = step_prod(TRANS, OUT, (1,), 0)
    assert out_a == 0 and equiv_transducers(TRANS, OUT, (0, 1), st_a, (0,))

    st_b, out_b = step_prod(TRANS, OUT, (1, 0, 1), 0)
    assert out_b == 0 and equiv_transducers(TRANS, OUT, (0, 1), st_b, (1,))

    # Also check q1 maps both 0 and 1 to leading symbol 0
    assert OUT[1][0] == 0 and OUT[1][1] == 0

    # Also check q0 flips first symbol and preserves state q0
    assert OUT[0][0] == 1 and TRANS[0][0] == 0
    assert OUT[0][1] == 0 and TRANS[0][1] == 0

    # Check exact action of left-action composition (uv)(x) = u(v(x)) for phi(q1)=q1 q0 q1
    for L in range(0, 6):
        for v in product((0, 1), repeat=L):
            w = (0,) + v
            # left-action q1(v):
            q1v = apply_seq(TRANS, OUT, (1,), v)
            q0v = apply_seq(TRANS, OUT, (0,), v)
            # q1(0v) == 0 q0(v)
            assert apply_seq(TRANS, OUT, (1,), w) == (0,) + q0v
            # q1(q0(q1(0v))) == 0 q1(v)
            r1 = apply_seq(TRANS, OUT, (1,), w)
            r2 = apply_seq(TRANS, OUT, (0,), r1)
            r3 = apply_seq(TRANS, OUT, (1,), r2)
            assert r3 == (0,) + q1v

    # 4. Exhaustive strong transitivity check on A^n for n=1..6
    for n in range(1, 7):
        all_w = list(product((0, 1), repeat=n))
        adj = {w: (apply_seq(TRANS, OUT, (0,), w), apply_seq(TRANS, OUT, (1,), w)) for w in all_w}
        start = (0,) * n
        # Forward reachability from start
        seen_fwd = {start}
        dq = deque([start])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in seen_fwd:
                    seen_fwd.add(v)
                    dq.append(v)
        assert len(seen_fwd) == len(all_w), f"fwd failed at n={n}"
        # Reverse reachability to start (proves every x reaches every y via start)
        rev = {w: [] for w in all_w}
        for u, vs in adj.items():
            for v in vs:
                rev[v].append(u)
        seen_rev = {start}
        dq = deque([start])
        while dq:
            u = dq.popleft()
            for v in rev[u]:
                if v not in seen_rev:
                    seen_rev.add(v)
                    dq.append(v)
        assert len(seen_rev) == len(all_w), f"rev failed at n={n}"

    # 5. Dual transducer dA checks (states a0=0, a1=1; alphabet q0=0, q1=1)
    assert D_TRANS == ((1, 0), (0, 0))
    assert D_OUT == ((0, 0), (0, 1))

    # Distinct generators: a0(q1) = q0 != q1 = a1(q1)
    assert apply_seq(D_TRANS, D_OUT, (0,), (1,)) == (0,)
    assert apply_seq(D_TRANS, D_OUT, (1,), (1,)) == (1,)

    # Exact bisimulation proving a0 a1 == a1 a0 on ALL of Q^*
    assert equiv_transducers(D_TRANS, D_OUT, (0, 1), (0, 1), (1, 0))

    # Verify exact bisimulation table from COUNTEREXAMPLE.md
    assert step_prod(D_TRANS, D_OUT, (0, 1), 0) == ((1, 0), 0)
    assert step_prod(D_TRANS, D_OUT, (1, 0), 0) == ((0, 1), 0)
    assert step_prod(D_TRANS, D_OUT, (0, 1), 1) == ((0, 0), 0)
    assert step_prod(D_TRANS, D_OUT, (1, 0), 1) == ((0, 0), 0)

    # Verify a0^k(q1) = q0 and a1^k(q1) = q1 for ALL k >= 1 (fixed-point proof):
    # a0(q1) = q0 and a0(q0) = q0; a1(q1) = q1.
    assert D_OUT[0][1] == 0 and D_OUT[0][0] == 0
    assert D_OUT[1][1] == 1
    for k in range(1, 10):
        w0 = (1,)
        w1 = (1,)
        for _ in range(k):
            w0 = apply_seq(D_TRANS, D_OUT, (0,), w0)
            w1 = apply_seq(D_TRANS, D_OUT, (1,), w1)
        assert w0 == (0,) and w1 == (1,)

    # Verify commutation on all words of length <= 8
    for L in range(0, 9):
        for u in product((0, 1), repeat=L):
            lhs = apply_seq(D_TRANS, D_OUT, (0, 1), u)
            rhs = apply_seq(D_TRANS, D_OUT, (1, 0), u)
            assert lhs == rhs

    # 7. Explicit right-acts-first composition checks ((uv)(x) = u(v(x)), matching L143)
    assert equiv_transducers(TRANS, OUT, (0, 1), (0, 0), (), step_fn=step_prod_right)
    rst_a, rout_a = step_prod_right(TRANS, OUT, (1,), 0)
    assert rout_a == 0 and equiv_transducers(TRANS, OUT, (0, 1), rst_a, (0,), step_fn=step_prod_right)
    rst_b, rout_b = step_prod_right(TRANS, OUT, (1, 0, 1), 0)
    assert rout_b == 0 and equiv_transducers(TRANS, OUT, (0, 1), rst_b, (1,), step_fn=step_prod_right)
    for L in range(0, 6):
        for v in product((0, 1), repeat=L):
            w = (0,) + v
            assert apply_seq_right(TRANS, OUT, (1,), w) == (0,) + apply_seq_right(TRANS, OUT, (0,), v)
            phi_q1 = apply_seq_right(TRANS, OUT, (1, 0, 1), w)
            assert phi_q1 == (0,) + apply_seq_right(TRANS, OUT, (1,), v)
            assert phi_q1 == apply_seq_right(
                TRANS, OUT, (1,), apply_seq_right(TRANS, OUT, (0,), apply_seq_right(TRANS, OUT, (1,), w))
            )
    assert equiv_transducers(D_TRANS, D_OUT, (0, 1), (0, 1), (1, 0), step_fn=step_prod_right)
    for k in range(1, 10):
        assert apply_seq_right(D_TRANS, D_OUT, (0,) * k, (1,)) == (0,)
        assert apply_seq_right(D_TRANS, D_OUT, (1,) * k, (1,)) == (1,)
    for L in range(0, 9):
        for u in product((0, 1), repeat=L):
            rlhs = apply_seq_right(D_TRANS, D_OUT, (0, 1), u)
            rrhs = apply_seq_right(D_TRANS, D_OUT, (1, 0), u)
            assert rlhs == rrhs
            assert rlhs == apply_seq_right(D_TRANS, D_OUT, (0,), apply_seq_right(D_TRANS, D_OUT, (1,), u))

    print("PASS")


if __name__ == "__main__":
    main()
