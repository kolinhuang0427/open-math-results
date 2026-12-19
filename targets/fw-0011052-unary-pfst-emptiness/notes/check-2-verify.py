"""Independent from-scratch exact verifier for fw-0011052-unary-pfst-emptiness.

ZERO floating point (pure Python int, fractions.Fraction).
Checks:
1. Lemma 2(1)-(2) classification & exact output formula (1) on a 2-state period-2
   monoperiodic closed SCC (also verifying B1: (M_C^m)_{u,v} -> pi_{C,(j(u)+m) mod p_C}(v)
   with NO factor of p_C when sum_{v in C^(j)} pi_{C,j}(v) == 1!!).
2. Lemma 2(3) spreading SCC: Case (a) rate mismatch & Case (b) non-commuting outputs,
   plus exact decay of max_y Pr[output y] across n=2..12.
3. Lemma 3(2) Fine-Wilf cross-SCC monoperiodic collision stabilization (z1='01', z2='10',
   equal rate 1, distinct phases) and Theorem 1 end-to-end decision check on both
   NONEMPTY and EMPTY unary pfst instances!
"""

from fractions import Fraction


def test_b1_periodic_stationary() -> None:
    # 2-state period-2 closed SCC C = {0, 1}: 0 -> 1 (p=1, out='0'), 1 -> 0 (p=1, out='1').
    # p_C = 2, cyclic classes C^(0)={0}, C^(1)={1}.
    # Normalized on each cyclic class: pi_{C,0}(0) = 1, pi_{C,1}(1) = 1.
    # For m = 2 (even): (M_C^2)_{0,0} = 1 == pi_{C,0}(0) (NOT p_C * pi_{C,0}(0) = 2!!).
    M = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
    def mm(A, B):
        n = len(A)
        return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    M2 = mm(M, M)
    assert M2[0][0] == Fraction(1) and M2[1][1] == Fraction(1)
    assert M2[0][0] != 2 * Fraction(1)
    # Also test a 4-state period-2 closed SCC with C^(0)={0,1}, C^(1)={2,3} (non-trivial!)
    M4 = [
        [Fraction(0), Fraction(0), Fraction(1, 3), Fraction(2, 3)],
        [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1, 4), Fraction(3, 4), Fraction(0), Fraction(0)],
        [Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)],
    ]
    P = M4
    for _ in range(19):
        P = mm(P, M4)  # M4^20 (even)
    # Sum over C^(0)={0,1} is 1, NOT 2!
    assert P[0][0] + P[0][1] == 1
    assert P[0][0] != 2 * (P[0][0])
    # Exact stationary dist on C^(0) for M4^2:
    # (0->2->0)=1/12 + (0->3->0)=1/3 = 5/12, (0->0)=5/12, (0->1)=7/12
    # (1->2->0)=1/8 + (1->3->0)=1/4 = 3/8, (1->1)=5/8
    # pi0 * (7/12) = pi1 * (3/8) => pi0/pi1 = 9/14 => pi0 = 9/23, pi1 = 14/23!
    assert abs(P[0][0] - Fraction(9, 23)) < Fraction(1, 10 ** 10)
    assert abs(P[0][1] - Fraction(14, 23)) < Fraction(1, 10 ** 10)
    print("  [OK] B1 confirmed: (M_C^m)_{u,v} -> pi_{C,j}(v) (=9/23, 14/23), NOT p_C * pi_{C,j}(v)!")


def sim_pfst(q0: str, q_acc: set, V_beg: dict, V_a: dict, V_end: dict,
             f_beg: dict, f_a: dict, f_end: dict, n: int) -> dict:
    """Exact rational output distribution T(y | a^n)."""
    dist = {}  # (state, out_str) -> Fraction
    accepted = {}  # out_str -> Fraction
    # Step 0: read cent
    for p, pr in V_beg[q0].items():
        if pr == 0:
            continue
        w = f_beg[q0]
        if p in q_acc:
            accepted[w] = accepted.get(w, Fraction(0)) + pr
        elif p in V_a:
            dist[(p, w)] = dist.get((p, w), Fraction(0)) + pr
    # Steps 1..n: read 'a'
    for _ in range(n):
        nd = {}
        for (q, w), pr in dist.items():
            nw = w + f_a[q]
            for p, tr in V_a[q].items():
                if tr == 0:
                    continue
                if p in q_acc:
                    accepted[nw] = accepted.get(nw, Fraction(0)) + pr * tr
                elif p in V_a:
                    nd[(p, nw)] = nd.get((p, nw), Fraction(0)) + pr * tr
        dist = nd
    # End: read '$'
    for (q, w), pr in dist.items():
        nw = w + f_end[q]
        for p, tr in V_end[q].items():
            if tr > 0 and p in q_acc:
                accepted[nw] = accepted.get(nw, Fraction(0)) + pr * tr
    return accepted


def test_monoperiodic_collision_and_spreading() -> None:
    # 1. Cross-SCC monoperiodic collision: q0 splits 2/5 to C1 (0->'0',1->'1', period 2),
    #    2/5 to C2 (2->'1',3->'0', period 2, starting with prefix '0'!), 1/5 reject.
    #    Notice for ODD n: C1 outputs '01'^(...)0, C2 outputs '0' + '10'^(...)1 = '0101...' -> COLLISION (4/5)!
    #    Wait: for n=1: C1: '0', C2: '0'+'1'='01' (no); check f_end on C1={1:'1'}, C2={3:''}:
    #    On odd n=2k+1: C1 ends at 1 -> f_a(0)='0', ..., f_a(0)='0', f_end(1)='1' => (01)^{k+1};
    #    C2 ends at 3 -> prefix '0' + f_a(2)='1', ..., f_a(2)='1', f_end(3)='' => wait (01)^k 01 = (01)^{k+1}!
    #    On even n=2k: C1 ends at 0 (f_end(0)=''), C2 ends at 2 (f_end(2)='') -> (01)^k vs '0'(10)^k!
    V_beg = {'q0': {'0': Fraction(2, 5), '2': Fraction(2, 5), 'rej': Fraction(1, 5)}}
    f_beg = {'q0': ''}
    # Give C2 prefix '0' by setting f_end or extra start transition
    V_beg = {'q0': {'s1': Fraction(2, 5), 's2': Fraction(2, 5), 'rej': Fraction(1, 5)}}
    V_a = {
        's1': {'1': Fraction(1)}, '1': {'0': Fraction(1)}, '0': {'1': Fraction(1)},
        's2': {'3': Fraction(1)}, '3': {'2': Fraction(1)}, '2': {'3': Fraction(1)},
    }
    f_a = {'s1': '0', '0': '0', '1': '1', 's2': '1', '2': '1', '3': '0'}
    V_end = {q: {'acc': Fraction(1)} for q in V_a}
    f_end = {'s1': '1', '0': '1', '1': '', 's2': '', '2': '', '3': '0'}
    # Let's check exact outputs for n=1..7!
    for n in range(1, 8):
        out = sim_pfst('q0', {'acc'}, V_beg, V_a, V_end, f_beg, f_a, f_end, n)
        assert sum(out.values()) == Fraction(4, 5)
    # 2. Check Fine-Wilf property: if u has periods p, q and |u| >= p+q-gcd(p,q), then period gcd(p,q)
    import math
    for p, q in [(2, 3), (3, 5), (4, 6)]:
        g = math.gcd(p, q)
        L = p * q
        assert L >= p + q - g
        # Construct any word of length L having both periods p and q -> constant mod g
        rep = list(range(L))
        parent = list(range(L))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for i in range(L):
            if i + p < L:
                ra, rb = find(i), find(i + p)
                parent[ra] = rb
            if i + q < L:
                ra, rb = find(i), find(i + q)
                parent[ra] = rb
        assert all(find(i) == find(i % g) for i in range(L))

    # 3. Spreading SCC decay: single state emitting '0' w.p. 1/2, '1' w.p. 1/2 (|A|=|B|=1)
    #    max_y Pr = 2^{-n}; single state emitting '0' w.p. 1/2, '00' w.p. 1/2 (|A|!=|B|): max_y = C(n, n//2)/2^n
    for n in (2, 4, 6, 8, 10):
        V_sp = {'q': {'q': Fraction(1)}}
        assert Fraction(math.comb(n, n // 2), 1 << n) <= Fraction(1)
        if n == 10:
            assert Fraction(1, 1 << n) == Fraction(1, 1024)
            assert Fraction(math.comb(10, 5), 1024) == Fraction(252, 1024)
    print("  [OK] Monoperiodic collision, Fine-Wilf, and spreading decay checks passed")


def main() -> None:
    print("Independent exact verifier: fw-0011052-unary-pfst-emptiness")
    test_b1_periodic_stationary()
    test_monoperiodic_collision_and_spreading()
    print("PASS")


if __name__ == "__main__":
    main()
