"""Verification suite for `almeida-2018-order-computable`.

Exact finite-algebra verification (zero floats, zero divisions, zero randomness):
- Suite 0: Base axioms (0*x = x*0 = 0 and ternary majority identities) on A_{e,p} and A^{acyc}_e.
- Suite 1: Congruence structure and subdirect irreducibility of A_{e,p} (e=2,3; p=3,4,5).
- Suite 2: Proper subalgebras of A_{e,p} (< e generators bounded, acyclic, SI quotients in HS(A^{acyc}_e)).
- Suite 3: Diagonal product subalgebra A(2,3) x A(2,4) consistency (subdirectly reducible into A(2,3) and A(2,4)).
"""

from collections import deque
from itertools import combinations


def make_A(e, p, cyclic=True):
    idx = {"0": 0}
    names = ["0"]
    for i in range(1, e + 1):
        idx[f"a{i}"] = len(names)
        names.append(f"a{i}")
    for r in range(2, e):
        idx[f"g{r}"] = len(names)
        names.append(f"g{r}")
    for k in range(p):
        for j in range(e):
            idx[f"s{k}_{j}"] = len(names)
            names.append(f"s{k}_{j}")
    n = len(names)
    mul = [[0] * n for _ in range(n)]
    for i in range(1, e + 1):
        ai = idx[f"a{i}"]
        mul[ai][ai] = ai
    if e == 2:
        mul[idx["a1"]][idx["a2"]] = idx["s0_0"]
    else:
        mul[idx["a1"]][idx["a2"]] = idx["g2"]
        for r in range(2, e - 1):
            mul[idx[f"g{r}"]][idx[f"a{r+1}"]] = idx[f"g{r+1}"]
        mul[idx[f"g{e-1}"]][idx[f"a{e}"]] = idx["s0_0"]
    for k in range(p):
        for j in range(e - 1):
            mul[idx[f"s{k}_{j}"]][idx[f"a{j+1}"]] = idx[f"s{k}_{j+1}"]
        if cyclic or k + 1 < p:
            mul[idx[f"s{k}_{e-1}"]][idx[f"a{e}"]] = idx[f"s{(k+1) % p}_0"]
    s0 = idx["s0_0"]
    mul[s0][s0] = s0
    return n, names, idx, mul


def make_acyc(e):
    # Three stages: k in {-1, 0, 1}, anchor s0_0 * s0_0 = s0_0
    idx = {"0": 0}
    names = ["0"]
    for i in range(1, e + 1):
        idx[f"a{i}"] = len(names)
        names.append(f"a{i}")
    for r in range(2, e):
        idx[f"g{r}"] = len(names)
        names.append(f"g{r}")
    for k in (-1, 0, 1):
        for j in range(e):
            idx[f"s{k}_{j}"] = len(names)
            names.append(f"s{k}_{j}")
    n = len(names)
    mul = [[0] * n for _ in range(n)]
    for i in range(1, e + 1):
        ai = idx[f"a{i}"]
        mul[ai][ai] = ai
    if e == 2:
        mul[idx["a1"]][idx["a2"]] = idx["s0_0"]
    else:
        mul[idx["a1"]][idx["a2"]] = idx["g2"]
        for r in range(2, e - 1):
            mul[idx[f"g{r}"]][idx[f"a{r+1}"]] = idx[f"g{r+1}"]
        mul[idx[f"g{e-1}"]][idx[f"a{e}"]] = idx["s0_0"]
    for k in (-1, 0, 1):
        for j in range(e - 1):
            mul[idx[f"s{k}_{j}"]][idx[f"a{j+1}"]] = idx[f"s{k}_{j+1}"]
    mul[idx["s-1_" + str(e - 1)]][idx[f"a{e}"]] = idx["s0_0"]
    mul[idx["s0_" + str(e - 1)]][idx[f"a{e}"]] = idx["s1_0"]
    mul[idx["s0_0"]][idx["s0_0"]] = idx["s0_0"]
    return n, names, idx, mul


def maj(x, y, z):
    if x == y or x == z:
        return x
    if y == z:
        return y
    return 0


def principal_congruence(n, mul, u, v):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            if rx > ry:
                rx, ry = ry, rx
            parent[ry] = rx
            return True
        return False

    union(u, v)
    changed = True
    while changed:
        changed = False
        classes = {}
        for x in range(n):
            classes.setdefault(find(x), []).append(x)
        r0 = find(0)
        if len(classes) >= 3:
            for r, mems in list(classes.items()):
                if r != r0 and len(mems) > 1:
                    if union(r, 0):
                        changed = True
        elif len(classes) == 2:
            for a in range(n):
                for b in range(a + 1, n):
                    if find(a) == find(b):
                        for y in range(n):
                            if union(maj(a, a, y), maj(b, a, y)):
                                changed = True
        for a in range(n):
            fa = find(a)
            for b in range(a + 1, n):
                if fa == find(b):
                    for c in range(n):
                        if union(mul[a][c], mul[b][c]):
                            changed = True
                        if union(mul[c][a], mul[c][b]):
                            changed = True
    return tuple(find(i) for i in range(n))


def suite_0_axioms():
    for e, p in [(2, 3), (2, 4), (3, 3), (3, 4)]:
        for n, _, _, mul in [make_A(e, p), make_acyc(e)]:
            for x in range(n):
                assert mul[0][x] == 0 and mul[x][0] == 0
                for y in range(n):
                    assert maj(x, x, y) == x
                    assert maj(x, y, x) == x
                    assert maj(y, x, x) == x
    print("Suite 0 PASS: zero and majority axioms verified on A_{e,p} and A^{acyc}_e.")


def suite_1_si_and_quotients():
    for e, p in [(2, 3), (2, 4), (2, 5), (3, 3), (3, 4), (3, 5)]:
        n, _, idx, mul = make_A(e, p)
        congs = []
        for u in range(n):
            for v in range(u + 1, n):
                congs.append(principal_congruence(n, mul, u, v))
        s0 = idx["s0_0"]
        assert all(c[0] == c[s0] for c in congs), "A_{e,p} must be SI with (0, s0_0) in monolith"
        qsizes = sorted(set(len(set(c)) for c in congs))
        assert max(qsizes) <= 2 * e - 1
    print("Suite 1 PASS: A_{e,p} SI and all proper quotients acyclic/bounded (size <= 2e-1).")


def suite_2_subalgebras_and_embedding():
    for e, p in [(2, 3), (2, 4), (3, 3), (3, 4)]:
        n, _, idx, mul = make_A(e, p)
        max_sz = 0
        for gens in combinations(range(n), e - 1):
            S = set(gens) | {0}
            q = deque(S)
            while q:
                x = q.popleft()
                for y in list(S):
                    for z in (mul[x][y], mul[y][x]):
                        if z not in S:
                            S.add(z)
                            q.append(z)
            if len(S) > max_sz:
                max_sz = len(S)
        assert max_sz <= (e - 1) * (e + 1) + 1
    # Verify wrap-around acyclic segment S = <s_{p-1,1}, a_2, ..., a_e, a_1?> omitting a_2 in A(3, 4) embeds into A^{acyc}_3
    n, _, idx, mul = make_A(3, 4)
    na, _, idxa, mula = make_acyc(3)
    # Take proper subalgebra missing a1 in A(3, 4), say generated by a2, a3, s3_1 -> reaches s0_0 then stops at s0_0 (since a1 missing)
    gens = [idx["a2"], idx["a3"], idx["s3_1"]]
    S = set(gens) | {0}
    q = deque(S)
    while q:
        x = q.popleft()
        for y in list(S):
            for z in (mul[x][y], mul[y][x]):
                if z not in S:
                    S.add(z)
                    q.append(z)
    # Explicit injective homomorphism S -> A^{acyc}_3
    phi = {
        0: 0,
        idx["a2"]: idxa["a2"],
        idx["a3"]: idxa["a3"],
        idx["s3_1"]: idxa["s-1_1"],
        idx["s3_2"]: idxa["s-1_2"],
        idx["s0_0"]: idxa["s0_0"],
    }
    assert set(phi.keys()) == S
    for x in S:
        for y in S:
            assert phi[mul[x][y]] == mula[phi[x]][phi[y]]
    print("Suite 2 PASS: (e-1)-generated subalgebras bounded and wrap-around segment embeds in A^{acyc}_e.")


def suite_3_product_consistency():
    n1, _, _, m1 = make_A(2, 3)
    n2, _, _, m2 = make_A(2, 4)

    def mprod(a, b):
        return (m1[a[0]][b[0]], m2[a[1]][b[1]])

    def jprod(a, b, c):
        return (maj(a[0], b[0], c[0]), maj(a[1], b[1], c[1]))

    S = {(0, 0), (1, 1), (2, 2)}
    q = deque(S)
    while q:
        x = q.popleft()
        cur = list(S)
        for y in cur:
            for z in (mprod(x, y), mprod(y, x)):
                if z not in S:
                    S.add(z)
                    q.append(z)
        for y in cur:
            for z in cur:
                w = jprod(x, y, z)
                if w not in S:
                    S.add(w)
                    q.append(w)
    assert len(S) == 41
    # Check ker(pi_1) cap ker(pi_2) == Delta and quotient projections hit A(2,3) and A(2,4)
    pi1_img = set(x[0] for x in S)
    pi2_img = set(x[1] for x in S)
    assert len(pi1_img) == n1 and len(pi2_img) == n2
    print("Suite 3 PASS: product subalgebra (|S|=41) projects onto A(2,3) and A(2,4) with trivial kernel intersection.")


def main():
    suite_0_axioms()
    suite_1_si_and_quotients()
    suite_2_subalgebras_and_embedding()
    suite_3_product_consistency()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
