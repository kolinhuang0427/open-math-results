#!/usr/bin/env python3
"""Exact (zero-float) verification of the 4-state (and padded n>=4) N-synchronizability
undecidability reduction from FPCP (confirming and strengthening Szabolcs Ivan,
arXiv:1403.5729v3, Section 5).
"""
import itertools


def encode_int(w):
    """Little-endian base-4 value of a word over {1, 2}."""
    val = 0
    mult = 1
    for ch in w:
        assert ch in (1, 2)
        val += ch * mult
        mult *= 4
    return val


def mat_mul(A, B):
    n = len(A)
    return [
        [sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def is_sync(M):
    n = len(M)
    nz_cols = [j for j in range(n) if any(M[i][j] != 0 for i in range(n))]
    if len(nz_cols) != 1:
        return False
    q = nz_cols[0]
    val = M[0][q]
    return val >= 1 and all(M[i][q] == val for i in range(n))


def pad_phi(M):
    n = len(M)
    out = [row + [0] for row in M]
    out.append(M[0] + [0])
    return out


def mat_A(u, v):
    iu, iv = encode_int(u), encode_int(v)
    return [
        [4 ** len(u), 0, iu, 0],
        [0, 4 ** len(v), iv, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ]


def mat_B():
    return [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [1, 0, 0, 0],
        [1, 0, 0, 1],
    ]


def mat_C(u1, v1):
    return [
        [encode_int(u1), 0, 0, 0],
        [encode_int(v1), 0, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 0, 0],
    ]


def main():
    # 1. Verify int properties on all words in {1, 2}* of length <= 5
    seen = {}
    words = []
    for L in range(6):
        for w in itertools.product((1, 2), repeat=L):
            words.append(w)
            val = encode_int(w)
            assert val not in seen, f"collision: {w} vs {seen[val]}"
            seen[val] = w
            assert (val == 0) == (L == 0)
    for w in words[:40]:
        for z in words[:40]:
            assert encode_int(w + z) == encode_int(w) + (4 ** len(w)) * encode_int(z)
    print(f"INT CHECK PASS: {len(words)} distinct words up to length 5, exact concatenation identity")

    # 2. Verify homomorphism A(u,v)A(w,z) = A(uw, vz) and Phi(M)Phi(N) = Phi(MN)
    B = mat_B()
    for u in words[:15]:
        for v in words[:15]:
            Auv = mat_A(u, v)
            for w in [(1,), (2,), (1, 2), (2, 1), ()]:
                for z in [(2,), (1, 1), ()]:
                    assert mat_mul(Auv, mat_A(w, z)) == mat_A(u + w, v + z)
            assert mat_mul(pad_phi(Auv), pad_phi(B)) == pad_phi(mat_mul(Auv, B))
            assert mat_mul(pad_phi(B), pad_phi(Auv)) == pad_phi(mat_mul(B, Auv))
    print("HOMOMORPHISM CHECK PASS: A(u,v)A(w,z)=A(uw,vz) and Phi(M)Phi(N)=Phi(MN)")

    # 3. Verify base case & inductive step of M_r and A(u',v') M_n
    for u1 in [(1,), (2,), (1, 2), (2, 1)]:
        for v1 in [(1,), (2,), (2, 1), (1, 2)]:
            C = mat_C(u1, v1)
            for w1 in [(), (1,), (2,), (1, 2)]:
                for z1 in [(), (1,), (2,), (2, 1)]:
                    M1 = mat_mul(mat_mul(B, mat_A(w1, z1)), C)
                    x1, y1 = encode_int(w1 + u1), encode_int(z1 + v1)
                    assert M1 == [[x1, 0, 0, 0], [y1, 0, 0, 0], [x1, 0, 0, 0], [x1, 0, 0, 0]]
                    assert is_sync(M1) == (w1 + u1 == z1 + v1)
                    assert is_sync(pad_phi(M1)) == is_sync(M1)
                    # Check n=2 step
                    for w2 in [(), (1,), (2, 2)]:
                        for z2 in [(), (2,), (1, 1)]:
                            M2 = mat_mul(mat_mul(B, mat_A(w2, z2)), M1)
                            x2 = (4 ** len(w2) + encode_int(w2)) * x1
                            y2 = (4 ** len(z2)) * y1 + encode_int(z2) * x1
                            d2 = x1
                            assert M2 == [[x2, 0, 0, 0], [y2, 0, 0, 0], [x2, 0, 0, 0], [x2 + d2, 0, 0, 0]]
                            assert not is_sync(M2)
                            # Check non-empty prefix A(u', v') on M1 and M2
                            for up in [(1,), (2,), (1, 1)]:
                                for vp in [(1,), (2,)]:
                                    assert not is_sync(mat_mul(mat_A(up, vp), M1))
                                    assert not is_sync(mat_mul(mat_A(up, vp), M2))
    print("INDUCTION & PREFIX CHECK PASS")

    # 4. Brute-force word search up to length 6 over generators {A_1..A_k, B, C}
    #    on YES-instances and NO-instances (in both 4x4 and 5x5 padded form!)
    def bfs_sync(gens, max_len):
        frontier = [(g, (i,)) for i, g in enumerate(gens)]
        for g, path in frontier:
            if is_sync(g):
                return path
        for _ in range(max_len - 1):
            nxt = []
            for g, path in frontier:
                for i, h in enumerate(gens):
                    p = mat_mul(g, h)
                    if is_sync(p):
                        return path + (i,)
                    nxt.append((p, path + (i,)))
            frontier = nxt
        return None

    # YES instance: tile1=(12, 2), tile2=(2, 21) -> tile2 tile1 gives (212, 212)
    yes_tiles = [((1, 2), (2,)), ((2,), (2, 1))]
    yes_gens4 = [mat_A(u, v) for u, v in yes_tiles] + [mat_B(), mat_C(*yes_tiles[0])]
    yes_gens5 = [pad_phi(m) for m in yes_gens4]
    w4 = bfs_sync(yes_gens4, 4)
    w5 = bfs_sync(yes_gens5, 4)
    assert w4 == (2, 1, 3) and w5 == (2, 1, 3), (w4, w5)  # B A_2 C
    print("YES-INSTANCE CHECK PASS: B*A_2*C synchronizes in both 4x4 and 5x5")

    # YES instance with t=1: tile1=(1, 1) -> B*C synchronizes
    yes1_tiles = [((1,), (1,)), ((1, 2), (2,))]
    yes1_gens4 = [mat_A(u, v) for u, v in yes1_tiles] + [mat_B(), mat_C(*yes1_tiles[0])]
    assert bfs_sync(yes1_gens4, 3) == (2, 3)  # B C
    print("YES-INSTANCE (t=1) CHECK PASS: B*C synchronizes")

    # NO instance 1: tile1=(1, 2), tile2=(11, 21) (first letters differ at every step -> NO)
    no1_tiles = [((1,), (2,)), ((1, 1), (2, 1))]
    no1_gens4 = [mat_A(u, v) for u, v in no1_tiles] + [mat_B(), mat_C(*no1_tiles[0])]
    no1_gens5 = [pad_phi(m) for m in no1_gens4]
    assert bfs_sync(no1_gens4, 6) is None
    assert bfs_sync(no1_gens5, 6) is None
    print("NO-INSTANCE 1 CHECK PASS: all products of length <= 6 non-sync (4x4 & 5x5)")

    # NO instance 2 (equal lengths & tricky prefix!): tile1=(12, 21), tile2=(1, 2), tile3=(2, 1)
    # Note: every suffix ends in tile1=(12, 21) where last letters differ (2 != 1), so NO solution!
    no2_tiles = [((1, 2), (2, 1)), ((1,), (2,)), ((2,), (1,))]
    no2_gens4 = [mat_A(u, v) for u, v in no2_tiles] + [mat_B(), mat_C(*no2_tiles[0])]
    assert bfs_sync(no2_gens4, 5) is None
    print("NO-INSTANCE 2 CHECK PASS: all products of length <= 5 non-sync (4x4)")

    # NO instance 3 (leading-digit trap that breaks naive base-3 {0,1}!):
    # tile1=(1, 11), tile2=(2, 2) -> if 1 were 0, int(0)=int(00)=0 would falsely sync!
    no3_tiles = [((1,), (1, 1)), ((2,), (2,))]
    no3_gens4 = [mat_A(u, v) for u, v in no3_tiles] + [mat_B(), mat_C(*no3_tiles[0])]
    assert bfs_sync(no3_gens4, 6) is None
    print("NO-INSTANCE 3 (leading-digit trap) CHECK PASS: all products of length <= 6 non-sync")

    print("PASS")


if __name__ == "__main__":
    main()
