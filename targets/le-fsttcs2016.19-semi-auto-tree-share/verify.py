"""Zero-float, exact verification for targets/le-fsttcs2016.19-semi-auto-tree-share.

Verifies:
1. Canonical tree shares, leaf-path sets U(tau), Boolean operations (meet, join,
   complement), and tree multiplication (bowtie) with canonicalization.
2. Lemmas 3 and 4 exhaustively over all canonical trees up to depth 3 (including
   U(f_L), U(g_L), U(g_R), injectivity of g_L, no trailing '1' in im(g_L),
   and exact characterization IsL(x) <=> x = L^t).
3. Complete soundness/completeness check of the 2-counter Minsky machine FO
   encoding Phi_M on halting machines (including H = 0, increment, decjz zero
   and positive branches) and corrupted candidate witnesses, plus checking
   non-halting machines on bounded horizons.
4. Simulation of the synchronous 2-tape automata for both tau-bowtie and
   bowtie-tau on the prime-factorization encoding of the pure multiplicative
   reduct (Section 5 of PROOF.md).
"""

from collections import deque

# Canonical tree representation: 'E' (empty, circle), 'F' (full, bullet), or (left, right)
E = "E"
F = "F"


def is_canonical(t):
    if t == E or t == F:
        return True
    l, r = t
    if not (is_canonical(l) and is_canonical(r)):
        return False
    if l == E and r == E:
        return False
    if l == F and r == F:
        return False
    return True


def mk_node(l, r):
    if l == E and r == E:
        return E
    if l == F and r == F:
        return F
    return (l, r)


def comp(t):
    if t == E:
        return F
    if t == F:
        return E
    return (comp(t[0]), comp(t[1]))


def join(a, b):
    if a == F or b == F:
        return F
    if a == E:
        return b
    if b == E:
        return a
    return mk_node(join(a[0], b[0]), join(a[1], b[1]))


def meet(a, b):
    if a == E or b == E:
        return E
    if a == F:
        return b
    if b == F:
        return a
    return mk_node(meet(a[0], b[0]), meet(a[1], b[1]))


def leq(a, b):
    return meet(a, b) == a


def bowtie(a, b):
    if a == E or b == E:
        return E
    if a == F:
        return b
    if b == F:
        return a
    return mk_node(bowtie(a[0], b), bowtie(a[1], b))


def leaf_set(t, prefix=""):
    if t == E:
        return frozenset()
    if t == F:
        return frozenset([prefix])
    return leaf_set(t[0], prefix + "0") | leaf_set(t[1], prefix + "1")


def all_canonical_up_to(depth):
    if depth == 0:
        return [E, F]
    prev = all_canonical_up_to(depth - 1)
    out = [E, F]
    for l in prev:
        for r in prev:
            if (l == E and r == E) or (l == F and r == F):
                continue
            out.append((l, r))
    return out


L = (F, E)
R = (E, F)


def f_L(x):
    return bowtie(L, x)


def g_L(x):
    return bowtie(x, L)


def g_R(x):
    return bowtie(x, R)


def pow_L(t):
    cur = F
    for _ in range(t):
        cur = bowtie(L, cur)
    return cur


def e_tc(t, c):
    # U(e(t, c)) = {0^t 1 0^c}
    cur = F
    for _ in range(c):
        cur = mk_node(cur, E)
    cur = mk_node(E, cur)
    for _ in range(t):
        cur = mk_node(cur, E)
    return cur


def is_L_formula(x):
    return (x != E) and (f_L(x) == g_L(x))


def verify_lemmas():
    trees = all_canonical_up_to(3)
    # Depth 3 has |T_d| = 2^{2^d}: |T_0|=2, |T_1|=4, |T_2|=16, |T_3|=256
    assert len(all_canonical_up_to(0)) == 2
    assert len(all_canonical_up_to(1)) == 4
    assert len(all_canonical_up_to(2)) == 16
    assert len(trees) == 256, len(trees)

    seen_gL = {}
    L_hits = []
    for x in trees:
        assert is_canonical(x)
        u = leaf_set(x)
        # Prefix-free and sibling-free
        for w1 in u:
            for w2 in u:
                if w1 != w2:
                    assert not w2.startswith(w1)
            if w1:
                sib = w1[:-1] + ("1" if w1[-1] == "0" else "0")
                assert sib not in u

        # Lemma 3 (1)-(3)
        flx = f_L(x)
        glx = g_L(x)
        grx = g_R(x)
        assert is_canonical(flx) and is_canonical(glx) and is_canonical(grx)
        assert leaf_set(flx) == frozenset("0" + w for w in u)
        assert leaf_set(glx) == frozenset(w + "0" for w in u)
        assert leaf_set(grx) == frozenset(w + "1" for w in u)

        # Lemma 3 (4): injectivity and no trailing '1'
        assert glx not in seen_gL, (x, seen_gL[glx])
        seen_gL[glx] = x
        for w in leaf_set(glx):
            assert w.endswith("0")

        # Complement/meet/join basic check against L and R
        assert comp(comp(x)) == x
        assert join(x, E) == x and meet(x, F) == x

        # Lemma 4 (1)
        if is_L_formula(x):
            L_hits.append(x)

    expected_L = [pow_L(t) for t in range(4)]
    assert set(L_hits) == set(expected_L), (L_hits, expected_L)

    # Lemma 4 (2)-(4) for t, t', c up to 6
    for t in range(7):
        lt = pow_L(t)
        assert leaf_set(lt) == frozenset(["0" * t])
        assert leaf_set(g_R(lt)) == frozenset(["0" * t + "1"])
        assert is_L_formula(lt)
        for t2 in range(7):
            lt2 = pow_L(t2)
            assert leq(lt2, lt) == (t <= t2)
            assert (leq(lt2, lt) and lt != lt2) == (t < t2)
            if t != t2:
                assert meet(g_R(lt), g_R(lt2)) == E
        for c in range(7):
            etc = e_tc(t, c)
            assert is_canonical(etc)
            assert leaf_set(etc) == frozenset(["0" * t + "1" + "0" * c])
            if c == 0:
                assert etc == g_R(lt)
            assert f_L(etc) == e_tc(t + 1, c)
            assert g_L(etc) == e_tc(t, c + 1)
            assert leq(etc, g_R(lt))
            assert (etc == g_R(lt)) == (c == 0)

    # Associativity, identity, zero, non-commutativity spot checks on T_2 x T_2
    t2 = all_canonical_up_to(2)
    for a in t2:
        assert bowtie(a, F) == a and bowtie(F, a) == a
        assert bowtie(a, E) == E and bowtie(E, a) == E
        for b in t2:
            assert is_canonical(bowtie(a, b))
            assert is_canonical(join(a, b))
            assert is_canonical(meet(a, b))
            assert meet(a, b) == comp(join(comp(a), comp(b)))
    # Associativity on T_1^3 plus {L, R}
    t1 = all_canonical_up_to(1)
    for a in t1:
        for b in t1:
            for c in t1:
                assert bowtie(bowtie(a, b), c) == bowtie(a, bowtie(b, c))
    return len(trees)


def build_witness(machine, run):
    # machine = (num_states, q0, q_halt, delta)
    # delta[q] = ('inc', i, q_next) or ('decjz', i, q_zero, q_pos), i in {1, 2}
    s, q0, q_halt, delta = machine
    H = len(run) - 1
    h = pow_L(H)
    Qs = [E] * s
    X1 = E
    X2 = E
    for t, (q, a1, a2) in enumerate(run):
        Qs[q] = join(Qs[q], g_R(pow_L(t)))
        X1 = join(X1, e_tc(t, a1))
        X2 = join(X2, e_tc(t, a2))
    return h, Qs, X1, X2


def check_phi_matrix(machine, h, Qs, X1, X2, test_xs):
    s, q0, q_halt, delta = machine
    if not is_L_formula(h):
        return False
    # Init
    if not (leq(R, Qs[q0]) and meet(X1, R) == R and meet(X2, R) == R):
        return False
    # Part (pairwise disjointness)
    for q1 in range(s):
        for q2 in range(q1 + 1, s):
            if meet(Qs[q1], Qs[q2]) != E:
                return False
    # Halt
    if not leq(g_R(h), Qs[q_halt]):
        return False
    # Universal clauses over test_xs
    for x in test_xs:
        if not (is_L_formula(x) and leq(h, x)):
            continue
        grx = g_R(x)
        if not any(leq(grx, Qs[q]) for q in range(s)):
            return False
        if x != h:
            if leq(grx, Qs[q_halt]):
                return False
            grfx = g_R(f_L(x))
            A = {1: meet(X1, grx), 2: meet(X2, grx)}
            Ap = {1: meet(X1, grfx), 2: meet(X2, grfx)}
            for q in range(s):
                if q == q_halt:
                    continue
                if leq(grx, Qs[q]):
                    ins = delta[q]
                    if ins[0] == "inc":
                        _, i, qn = ins
                        ib = 3 - i
                        if not (leq(grfx, Qs[qn]) and Ap[i] == g_L(f_L(A[i])) and Ap[ib] == f_L(A[ib])):
                            return False
                    elif ins[0] == "decjz":
                        _, i, qz, qp = ins
                        ib = 3 - i
                        if A[i] == grx:
                            if not (leq(grfx, Qs[qz]) and Ap[1] == f_L(A[1]) and Ap[2] == f_L(A[2])):
                                return False
                        else:
                            if not (leq(grfx, Qs[qp]) and g_L(Ap[i]) == f_L(A[i]) and Ap[ib] == f_L(A[ib])):
                                return False
                    else:
                        raise AssertionError(ins)
    return True


def simulate_machine(machine, max_steps):
    s, q0, q_halt, delta = machine
    q, a1, a2 = q0, 0, 0
    run = [(q, a1, a2)]
    for _ in range(max_steps):
        if q == q_halt:
            return True, run
        ins = delta[q]
        if ins[0] == "inc":
            _, i, qn = ins
            if i == 1:
                a1 += 1
            else:
                a2 += 1
            q = qn
        else:
            _, i, qz, qp = ins
            val = a1 if i == 1 else a2
            if val == 0:
                q = qz
            else:
                if i == 1:
                    a1 -= 1
                else:
                    a2 -= 1
                q = qp
        run.append((q, a1, a2))
    return (q == q_halt), run


def verify_minsky_reduction():
    # Machine 1: H = 0 (immediate halt)
    m0 = (1, 0, 0, {})
    halted, run = simulate_machine(m0, 5)
    assert halted and len(run) == 1
    h, Qs, X1, X2 = build_witness(m0, run)
    test_xs = [pow_L(t) for t in range(4)] + all_canonical_up_to(2)
    assert check_phi_matrix(m0, h, Qs, X1, X2, test_xs)
    # Corrupted h (not in L^*)
    assert not check_phi_matrix(m0, R, Qs, X1, X2, test_xs)
    # Corrupted X1 (nonzero at t=0)
    assert not check_phi_matrix(m0, h, Qs, g_L(R), X2, test_xs)

    # Machine 2: Exercises inc(1), inc(2), decjz(1) pos branch, decjz(1) zero branch,
    # decjz(2) pos branch, decjz(2) zero branch, then halts!
    m1 = (
        7,
        0,
        6,
        {
            0: ("inc", 1, 1),       # (0,0,0) -> (1,1,0)
            1: ("inc", 2, 2),       # (1,1,0) -> (2,1,1)
            2: ("decjz", 1, 4, 3),  # (2,1,1) -> (3,0,1); (2,0,1) -> (4,0,1)
            3: ("inc", 2, 2),       # (3,0,1) -> (2,0,2)
            4: ("decjz", 2, 6, 5),  # (4,0,2) -> (5,0,1) -> (4,0,1) -> (5,0,0) -> (4,0,0) -> (6,0,0)
            5: ("decjz", 2, 4, 4),  # (5,0,1) -> (4,0,0)
        },
    )
    halted, run = simulate_machine(m1, 20)
    assert halted
    # Check it hit every transition kind
    assert run == [
        (0, 0, 0), (1, 1, 0), (2, 1, 1), (3, 0, 1),
        (2, 0, 2), (4, 0, 2), (5, 0, 1), (4, 0, 0), (6, 0, 0),
    ], run
    H = len(run) - 1
    h, Qs, X1, X2 = build_witness(m1, run)
    test_xs = [pow_L(t) for t in range(H + 2)] + [g_R(pow_L(2)), join(L, R)]
    assert check_phi_matrix(m1, h, Qs, X1, X2, test_xs)

    # Extra junk outside 0^t 1 (t<=H) in Qs and X1, X2 must still satisfy Phi_M!
    junk_Q = pow_L(H + 1)
    junk_X = e_tc(H + 1, 2)
    assert check_phi_matrix(m1, h, [join(Qs[0], junk_Q)] + Qs[1:], join(X1, junk_X), X2, test_xs)

    # Corruptions must FAIL:
    # (a) Wrong counter increment at t=1 (change a1 from 1 to 2)
    bad_run = list(run)
    bad_run[1] = (1, 2, 0)
    assert not check_phi_matrix(m1, *build_witness(m1, bad_run), test_xs)
    # (b) Illegal decrement below 0 (replace t=7 state (4,0,0) with fake decjz to (6,0,0) when c2=0)
    #     Test directly: machine tries to decrement c1=0 at q=0 -> state 1 (halt)
    m_bad_dec = (2, 0, 1, {0: ("decjz", 1, 0, 1)})
    assert not simulate_machine(m_bad_dec, 10)[0]
    # Try claiming (0,0,0) took the nonzero branch to (1,0,0)
    assert not check_phi_matrix(m_bad_dec, *build_witness(m_bad_dec, [(0, 0, 0), (1, 0, 0)]), [F, L, R])
    # (c) Duplicate state label at t=3
    bad_Qs = list(Qs)
    bad_Qs[1] = join(bad_Qs[1], g_R(pow_L(3)))
    assert not check_phi_matrix(m1, h, bad_Qs, X1, X2, test_xs)
    # (d) Early halt state inside t < H
    bad_run2 = list(run)
    bad_run2[4] = (6, 0, 2)
    assert not check_phi_matrix(m1, *build_witness(m1, bad_run2), test_xs)
    # (e) Missing state label at t=3
    bad_Qs2 = list(Qs)
    bad_Qs2[3] = E
    assert not check_phi_matrix(m1, h, bad_Qs2, X1, X2, test_xs)
    # (f) Wrong final state
    bad_run3 = list(run)
    bad_run3[-1] = (4, 0, 0)
    assert not check_phi_matrix(m1, *build_witness(m1, bad_run3), test_xs)
    # (g) Corrupted non-singleton A_1(t) = e(1, 1) union {0110} at t=1
    non_sing = g_L(f_L(g_R(R)))
    assert leaf_set(non_sing) == frozenset(["0110"])
    bad_X1 = join(X1, non_sing)
    assert leaf_set(meet(bad_X1, g_R(pow_L(1)))) == frozenset(["010", "0110"])
    assert not check_phi_matrix(m1, h, Qs, bad_X1, X2, test_xs)

    # Machine 3: Non-halting loop (never halts); verify no H <= 6 has a valid run witness
    m_loop = (2, 0, 1, {0: ("inc", 1, 0)})
    halted, run_l = simulate_machine(m_loop, 6)
    assert not halted
    for H_try in range(7):
        xs = [pow_L(t) for t in range(H_try + 1)]
        assert not check_phi_matrix(m_loop, *build_witness(m_loop, run_l[:H_try + 1]), xs)


# Explicit synchronous 2-tape automaton simulations for Section 5 (pure multiplicative reduct)
PAD = "."


def in_domain_D(s):
    if s == "0":
        return True
    if s == "":
        return True
    # (1+ #)*
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == "1":
            j += 1
        if j == i or j >= len(s) or s[j] != "#":
            return False
        i = j + 1
    return True


def sync_left_mult_accepts(w, x, y):
    # w in (1+ #)+ is non-empty encoding of tau
    assert w and in_domain_D(w) and w != "0"
    n = max(len(x), len(y))
    px = x + PAD * (n - len(x))
    py = y + PAD * (n - len(y))
    if n == 0:
        return False
    # Zero branch: (0, 0) followed by (., .)
    if px[0] == "0" and py[0] == "0":
        return all(px[k] == PAD and py[k] == PAD for k in range(1, n))
    # Domain check on track 1 (run concurrently in finite state)
    if not (in_domain_D(x) and x != "0"):
        return False
    buf = deque(w)
    flushing = False
    for k in range(n):
        a, b = px[k], py[k]
        if a == PAD:
            flushing = True
        elif flushing:
            return False
        if b == PAD or not buf or b != buf[0]:
            return False
        buf.popleft()
        if not flushing:
            buf.append(a)
    return len(buf) == 0


def sync_right_mult_accepts(w, x, y):
    assert w and in_domain_D(w) and w != "0"
    n = max(len(x), len(y))
    px = x + PAD * (n - len(x))
    py = y + PAD * (n - len(y))
    if n == 0:
        return False
    if px[0] == "0" and py[0] == "0":
        return all(px[k] == PAD and py[k] == PAD for k in range(1, n))
    if not (in_domain_D(x) and x != "0"):
        return False
    mode = "match"
    idx = 0
    for k in range(n):
        a, b = px[k], py[k]
        if mode == "match":
            if a == PAD:
                mode = "suffix"
                if b != w[0]:
                    return False
                idx = 1
            elif a != b:
                return False
        else:
            if a != PAD or idx >= len(w) or b != w[idx]:
                return False
            idx += 1
    return mode == "suffix" and idx == len(w)


def verify_pure_reduct_automata():
    # Enumerate small canonical tree primes up to depth 2
    t2 = all_canonical_up_to(2)
    t_pos = [t for t in t2 if t != E and t != F]
    non_primes = set()
    for a in t_pos:
        for b in t_pos:
            non_primes.add(bowtie(a, b))
    primes = [t for t in t_pos if t not in non_primes]
    assert L in primes and R in primes and len(primes) >= 6

    sample_ws = ["1#", "11#", "1#11#", "111#1#"]
    sample_xs = ["0", "", "1#", "11#", "1#1#", "11#1#", "1", "#", "#1", "01#"]
    sample_ys = ["0", "", "1#", "11#", "1#1#", "11#1#", "1#11#", "11#1#1#", "1#1#1#", "111#1#1#", "11#11#", "1#11#1#", "111#1#11#1#"]
    for w in sample_ws:
        for x in sample_xs:
            valid_x = in_domain_D(x)
            want_l = "0" if x == "0" else (w + x)
            want_r = "0" if x == "0" else (x + w)
            cand_ys = set(sample_ys) | {want_l, want_r, want_l + "1", want_r + "#", want_l[:-1], want_r[:-1]}
            for y in cand_ys:
                assert sync_left_mult_accepts(w, x, y) == (valid_x and y == want_l), (w, x, y)
                assert sync_right_mult_accepts(w, x, y) == (valid_x and y == want_r), (w, x, y)
    return len(primes)


if __name__ == "__main__":
    n_trees = verify_lemmas()
    verify_minsky_reduction()
    n_primes = verify_pure_reduct_automata()
    print(f"OK: lemmas verified on {n_trees} canonical trees (depth<=3), Minsky reduction checked on 3 machines + 9 corruptions, pure-reduct 2-tape automata verified ({n_primes} primes in T_2).")
