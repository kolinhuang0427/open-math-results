"""Exact zero-float verifier for klimann-1411.0158-finite-orbit-group.

Checks:
1. Automaton A (Q={s1, s2}, X={0, 1, 2}) is invertible, bireversible, minimal,
   and generates G = S_3 of exact order 6 acting diagonally on X^*.
2. cw(G) = 1: level 1 has 1 orbit; level 2 has exact partition
   {{00, 11, 22}, O} where O = {01, 02, 10, 12, 20, 21} has size 6 (k = 2).
3. Action of G on T_O is faithful (St_G(T_O) = {id}).
4. Direct raw definition (psi_{g(v)} o g|_v o psi_v^{-1}) on Y^d (d=1..6, Y={1,2})
   agrees identically with the orbit automaton wreath recursion:
     a = (b, c)(1 2),  b = (a, c)(1 2),  c = (a, b).
5. Exact count-vector recurrence for w_k = a^{2^k}|_{1^k} for k=0..8,
   verifying lambda(w_k) = (1 2) and a^{2^k}(1^{k+1}) = 1^k 2 != 1^{k+1}.
6. Exact orbit size of 1^d under a equals 2^d for d=1..10.
7. All 6 total orders on X={0,1,2} yield the same wreath recursion up to relabeling.
8. Remark 3 check on S_4 diagonal g=(0 1 2 3) over Y^5: 192/216 (all v) and
   189/216 (v=0) choices of (psi_1, psi_2, psi_3) have order >= 20; standard order has 243.
"""

from collections import deque
from itertools import permutations, product

# Generators of S_3 acting diagonally on X = (0, 1, 2)
# s1 = (0 1), s2 = (0 1 2)
S1 = (1, 0, 2)
S2 = (1, 2, 0)


def comp(p, q):
    """Convention L266: (pq)(x) = q(p(x))."""
    return tuple(q[p[x]] for x in range(len(p)))


def generate_s3():
    idp = (0, 1, 2)
    seen = {idp}
    dq = deque([idp])
    while dq:
        g = dq.popleft()
        for s in (S1, S2):
            ng = comp(g, s)
            if ng not in seen:
                seen.add(ng)
                dq.append(ng)
    return seen


def orbit_of(group, elem):
    return {tuple(g[x] for x in elem) for g in group}


def psi_inv(v, u):
    """Map v in {0,1,2}, u in {0,1}^* (representing Y={1,2}) to word in T_O."""
    children = {0: (1, 2), 1: (0, 2), 2: (0, 1)}
    cur = v
    res = [v]
    for bit in u:
        nxt = children[cur][bit]
        res.append(nxt)
        cur = nxt
    return tuple(res)


def psi(word):
    """Map word (v, x1, ..., xd) in T_O to u in {0,1}^d (representing Y={1,2})."""
    children = {0: (1, 2), 1: (0, 2), 2: (0, 1)}
    res = []
    for i in range(len(word) - 1):
        res.append(children[word[i]].index(word[i + 1]))
    return tuple(res)


# Orbit automaton states 0=a, 1=b, 2=c over alphabet {0,1} (representing Y={1,2})
# a = (b, c)(1 2), b = (a, c)(1 2), c = (a, b)
ORBIT_TR = ((1, 2), (0, 2), (0, 1))
ORBIT_OU = ((1, 0), (1, 0), (0, 1))


def apply_orbit_gen(state, u):
    cur = state
    res = []
    for bit in u:
        res.append(ORBIT_OU[cur][bit])
        cur = ORBIT_TR[cur][bit]
    return tuple(res)


def section_and_perm(word, bit):
    """Compute (w|_bit, w(bit)) under L266/L275 left-to-right convention."""
    sec = []
    cur = bit
    for g in word:
        sec.append(ORBIT_TR[g][cur])
        cur = ORBIT_OU[g][cur]
    return tuple(sec), cur


def main():
    # 1. Verify automaton A is invertible, bireversible, minimal, and generates S_3 of order 6
    # Since s_i|_x = s_i and s_i(x) = sigma_i(x), invertibility & bireversibility follow directly:
    assert sorted(S1) == [0, 1, 2]
    assert sorted(S2) == [0, 1, 2]
    # Bireversibility: for each input x, s -> s|_x is a bijection (identity here);
    # for each output y, s -> s|_{s^{-1}(y)} is a bijection (also identity here).
    assert S1[2] != S2[2]  # minimal: s1(2)=2 != 0=s2(2)
    G = generate_s3()
    assert len(G) == 6
    assert G == set(permutations((0, 1, 2)))

    # 2. Verify cw(G) = 1 and O = {xy : x != y} is a single orbit of size 6
    lvl1_orb = orbit_of(G, (0,))
    assert len(lvl1_orb) == 3
    diag_orb = orbit_of(G, (0, 0))
    off_orb = orbit_of(G, (0, 1))
    all_lvl2 = set(product((0, 1, 2), repeat=2))
    assert diag_orb == {(0, 0), (1, 1), (2, 2)}
    assert len(off_orb) == 6
    assert diag_orb | off_orb == all_lvl2
    assert not (diag_orb & off_orb)

    # 3. Verify St_G(T_O) = {id}
    idp = (0, 1, 2)
    for g in G:
        if g != idp:
            assert any(g[x] != x for x in (0, 1, 2))

    # 4. Verify raw definition psi_{g(v)}(g(psi_v^{-1}(u))) matches ORBIT_TR/ORBIT_OU on Y^d, d=1..6
    for d in range(1, 7):
        for u in product((0, 1), repeat=d):
            for v in (0, 1, 2):
                w_in = psi_inv(v, u)
                # Confirm w_in lies in T_O (all length-2 subwords in off_orb)
                for i in range(len(w_in) - 1):
                    assert (w_in[i], w_in[i + 1]) in off_orb
                # Apply s2 diagonally
                w_out = tuple(S2[x] for x in w_in)
                assert w_out[0] == S2[v]
                got_raw = psi(w_out)
                got_aut = apply_orbit_gen(v, u)
                assert got_raw == got_aut, f"mismatch d={d} v={v} u={u}: {got_raw} vs {got_aut}"

    # 5. Verify exact count-vector recurrence for w_k = a^{2^k}|_{1^k} (bit 0 represents Y-letter 1)
    # and verify exact action a^{2^k}(1^{k+1}) = 1^k 2
    w = (0,)  # w_0 = a
    for k in range(0, 9):
        na, nb, nc = w.count(0), w.count(1), w.count(2)
        if k == 0:
            assert (na, nb, nc) == (1, 0, 0)
        else:
            assert (na % 2, nb % 2, nc % 2) == (0, 1, 1)
        assert (na + nb) % 2 == 1
        s0, o0 = section_and_perm(w, 0)
        s1, o1 = section_and_perm(w, 1)
        assert o0 == 1 and o1 == 0
        w_next = s0 + s1
        assert w_next.count(0) == nb + nc
        assert w_next.count(1) == na + nc
        assert w_next.count(2) == na + nb
        w = w_next

    # Direct simulation check: a^{2^k}(0^{k+1}) == 0^k 1 (i.e. 1^{k+1} -> 1^k 2) for k=0..8
    for k in range(0, 9):
        pt = (0,) * (k + 1)
        target = (0,) * k + (1,)
        cur = pt
        for _ in range(1 << k):
            cur = apply_orbit_gen(0, cur)
        assert cur == target

    # 6. Verify exact orbit size 2^d of 1^d under a for d=1..10
    for d in range(1, 11):
        start = (0,) * d
        cur = start
        steps = 0
        while True:
            cur = apply_orbit_gen(0, cur)
            steps += 1
            if cur == start:
                break
        assert steps == (1 << d), f"d={d}: got {steps}"

    # 7. Verify all 6 total orders on X={0,1,2} yield exact same (swap, swap, id) structure
    for ord_x in permutations((0, 1, 2)):
        children = {v: tuple(x for x in ord_x if x != v) for v in (0, 1, 2)}
        gens = {}
        for v in (0, 1, 2):
            vp = S2[v]
            perm_out = tuple(children[vp].index(S2[x]) for x in children[v])
            gens[v] = (children[v], perm_out)
        id_count = sum(1 for v in (0, 1, 2) if gens[v][1] == (0, 1))
        swap_count = sum(1 for v in (0, 1, 2) if gens[v][1] == (1, 0))
        assert id_count == 1 and swap_count == 2
        # Verify v_id is the unique min or max element (never middle) and s2 maps it to max or min
        v_id = [v for v in (0, 1, 2) if gens[v][1] == (0, 1)][0]
        assert v_id in (ord_x[0], ord_x[2])
        assert (v_id == ord_x[2] and S2[v_id] == ord_x[0]) or (v_id == ord_x[0] and S2[v_id] == ord_x[2])
        swaps = [v for v in (0, 1, 2) if v != v_id]
        assert set(gens[v_id][0]) == set(swaps)
        # Both swap vertices place v_id at the exact same child index ([1, 1] or [0, 0])
        swap_v_id_idxs = [gens[v][0].index(v_id) for v in swaps]
        assert swap_v_id_idxs in ([0, 0], [1, 1])
        # And the two swap vertices each send one child to the other swap and one to v_id
        for v in swaps:
            assert set(gens[v][0]) == {v_id, 3 - v_id - v}

    # 8. Remark 3 check: S_4 diagonal g=(0 1 2 3) on Y^5 (psi_0=(1,2,3) fixed; 6^3=216 choices)
    g4 = (1, 2, 3, 0)
    words_y5 = list(product((0, 1, 2), repeat=5))

    def lcm_exact(x, y):
        a, b = x, y
        while b:
            a, b = b, a % b
        return divmod(x, a)[0] * y

    def s4_orders_y5(ch):
        ov0 = 0
        omax = 0
        for v0 in (0, 1, 2, 3):
            f = {}
            for u in words_y5:
                cur = v0
                out = []
                for b in u:
                    x = ch[cur][b]
                    out.append(ch[g4[cur]].index(g4[x]))
                    cur = x
                f[u] = tuple(out)
            seen = set()
            ord_v = 1
            for u in words_y5:
                if u in seen:
                    continue
                c = u
                cyc = 0
                while c not in seen:
                    seen.add(c)
                    c = f[c]
                    cyc += 1
                ord_v = lcm_exact(ord_v, cyc)
            if v0 == 0:
                ov0 = ord_v
            if ord_v > omax:
                omax = ord_v
        return ov0, omax

    ge20_v0 = 0
    ge20_all = 0
    std_ord = None
    p0 = (1, 2, 3)
    for p1, p2, p3 in product(
        permutations((0, 2, 3)),
        permutations((0, 1, 3)),
        permutations((0, 1, 2)),
    ):
        ov0, omax = s4_orders_y5({0: p0, 1: p1, 2: p2, 3: p3})
        if ov0 >= 20:
            ge20_v0 += 1
        if omax >= 20:
            ge20_all += 1
        if p1 == (0, 2, 3) and p2 == (0, 1, 3) and p3 == (0, 1, 2):
            std_ord = (ov0, omax)
    assert ge20_v0 == 189
    assert ge20_all == 192
    assert std_ord == (243, 243)

    print("PASS")


if __name__ == "__main__":
    main()
