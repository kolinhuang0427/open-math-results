"""Exact pure-stdlib zero-float verifier for counterexamples to Zan Pan (arXiv:1007.4663v1)
Conjecture conj:mu on Langford pairing mu-sequences.
"""


def verify_langford_and_mu(n, seq):
    assert len(seq) == 2 * n
    thetas = {}
    for k in range(1, n + 1):
        pos = [i + 1 for i, v in enumerate(seq) if v == k]
        assert len(pos) == 2, (k, pos)
        assert pos[1] - pos[0] == k + 1, (k, pos)
        thetas[k] = pos[0]
    mu = []
    for i in range(1, 2 * n + 1):
        cnt = 0
        for k in range(1, n + 1):
            tk = thetas[k]
            if tk <= i <= tk + k + 1:
                cnt += 1
        mu.append(cnt)
    assert 2 * sum(mu) == n * (n + 5)
    return mu


def is_unimodal(mu):
    inc = True
    for i in range(len(mu) - 1):
        if mu[i + 1] < mu[i]:
            inc = False
        elif not inc and mu[i + 1] > mu[i]:
            return False
    return True


def main():
    # Primary counterexample at n=7 (fails BOTH unimodality AND peak == floor((n+3)/2) = 5)
    s7 = (7, 3, 1, 6, 1, 3, 4, 5, 7, 2, 6, 4, 2, 5)
    mu7 = verify_langford_and_mu(7, s7)
    assert mu7 == [1, 2, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3, 2, 1]
    assert not is_unimodal(mu7)
    assert mu7[4] == 4 and mu7[5] == 3 and mu7[7] == 4
    assert max(mu7) == 4 and max(mu7) != (7 + 3) // 2

    # Additional counterexamples at n=8 (peak > 5, and non-unimodal)
    s8_hi = (8, 4, 5, 7, 2, 6, 4, 2, 5, 8, 3, 7, 6, 1, 3, 1)
    mu8_hi = verify_langford_and_mu(8, s8_hi)
    assert mu8_hi == [1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 3, 3, 2, 2, 2, 1]
    assert max(mu8_hi) == 6 and max(mu8_hi) > (8 + 3) // 2

    s8_nu = (8, 3, 7, 2, 6, 3, 2, 4, 5, 8, 7, 6, 4, 1, 5, 1)
    mu8_nu = verify_langford_and_mu(8, s8_nu)
    assert mu8_nu == [1, 2, 3, 4, 5, 5, 4, 4, 5, 5, 4, 3, 2, 2, 2, 1]
    assert not is_unimodal(mu8_nu)

    print(
        f"PASS: n=7 S={s7} mu={mu7} (unimodal=False, max=4!=5); "
        f"n=8 S' mu={mu8_hi} (max=6>5); "
        f"n=8 S'' mu={mu8_nu} (unimodal=False)"
    )


if __name__ == "__main__":
    main()
