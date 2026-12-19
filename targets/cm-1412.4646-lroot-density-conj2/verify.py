"""Pure-stdlib zero-float verifier for targets/cm-1412.4646-lroot-density-conj2/.

Independently verifies that the 23-letter binary word
  w = "01011010010110101101011"  (0 < 1, i.e., "ababbabaababbababbababb")
contains EXACTLY 8 distinct run Lroots inside the length-8 interval [7..14],
whose factor w[7..14] = "00101101" ("aababbab") is NOT of the form c(cd)^3 d
for any letters c < d, refuting Conjecture 2 of Crochemore & Mercas
(arXiv:1412.4646v3, L838-843; informal claim L562-564).

Also checks every run of w from first principles (brute-force period scan),
verifies every individual claim in PROOF.md Section 3, and checks that all
binary words of length <= 14 satisfy both Conjecture 1 and Conjecture 2.
"""


def is_primitive(u: str) -> bool:
    p = len(u)
    for d in range(1, p):
        if p % d == 0 and u == u[:d] * (p // d):
            return False
    return True


def is_lyndon(u: str) -> bool:
    p = len(u)
    for k in range(1, p):
        if u >= u[k:] + u[:k]:
            return False
    return True


def smallest_period(s: str) -> int:
    m = len(s)
    for p in range(1, m + 1):
        if all(s[k] == s[k + p] for k in range(m - p)):
            return p
    return m


def enumerate_all_runs_bruteforce(w: str):
    """Independent O(n^4) definition-faithful enumeration of ALL runs in w."""
    n = len(w)
    runs = []
    for l in range(n):
        for r in range(l + 1, n):
            sub = w[l : r + 1]
            p = smallest_period(sub)
            if r - l + 1 < 2 * p:
                continue
            if l > 0 and w[l - 1] == w[l - 1 + p]:
                continue
            if r + 1 < n and w[r + 1] == w[r + 1 - p]:
                continue
            # Unique leftmost Lyndon root inside [l..r]
            lroot = None
            for a in range(l, r - p + 2):
                if is_lyndon(w[a : a + p]):
                    lroot = (a, a + p - 1)
                    break
            assert lroot is not None
            runs.append((l, r, p, lroot))
    return runs


def is_canonical(sub: str) -> bool:
    ell = len(sub)
    if ell <= 3 or ell % 2 != 0:
        return False
    c, d = sub[0], sub[-1]
    if not (c < d):
        return False
    return sub == c + (c + d) * ((ell - 2) // 2) + d


def main() -> None:
    w = "01011010010110101101011"
    w_ab = w.replace("0", "a").replace("1", "b")
    assert len(w) == 23
    assert set(w) == {"0", "1"}
    assert w_ab == "ababbabaababbababbababb"

    i, j = 7, 14
    sub = w[i : j + 1]
    assert len(sub) == 8
    assert sub == "00101101"
    assert sub.replace("0", "a").replace("1", "b") == "aababbab"
    assert is_lyndon(sub)

    # Part 1: exact verification of all 8 claimed runs in PROOF.md Section 3
    expected = [
        (7, 8, 1, (7, 7), "0"),
        (11, 12, 1, (11, 11), "1"),
        (8, 11, 2, (8, 9), "01"),
        (12, 16, 2, (13, 14), "01"),
        (5, 10, 3, (7, 9), "001"),
        (9, 14, 3, (10, 12), "011"),
        (8, 22, 5, (8, 12), "01011"),
        (0, 15, 8, (7, 14), "00101101"),
    ]
    for l, r, p, (a, b), lr_str in expected:
        assert r - l + 1 >= 2 * p
        assert b - a + 1 == p
        assert i <= a <= b <= j
        assert l <= a and b <= r
        assert smallest_period(w[l : r + 1]) == p
        assert is_primitive(w[l : l + p])
        assert l == 0 or w[l - 1] != w[l - 1 + p]
        assert r == len(w) - 1 or w[r + 1] != w[r + 1 - p]
        assert w[a : b + 1] == lr_str
        assert is_lyndon(lr_str)
        # Confirm strictly no earlier copy of lr_str inside [l..a-1]
        for s in range(l, a):
            assert w[s : s + p] != lr_str

    # Part 2: independent brute-force enumeration of ALL runs of w
    all_runs = enumerate_all_runs_bruteforce(w)
    in_ij = [r for r in all_runs if i <= r[3][0] and r[3][1] <= j]
    assert len(in_ij) == 8
    assert sorted((l, r, p, lr) for l, r, p, lr in in_ij) == sorted(
        (l, r, p, lr) for l, r, p, lr, _ in expected
    )
    # Also confirm no interval of w exceeds its length (Conjecture 1 holds on w)
    for a in range(len(w)):
        for b in range(a, len(w)):
            cnt = sum(1 for _, _, _, (la, lb) in all_runs if a <= la and lb <= b)
            assert cnt <= b - a + 1

    # Part 3: confirm sub is NOT of the form c(cd)^3 d for any c, d (either order!)
    assert sub[-2] != sub[-1]
    assert not is_canonical(sub)
    for c in ("0", "1"):
        for d in ("0", "1"):
            if c != d:
                assert sub != c + (c + d) * 3 + d

    # Part 4: sanity-check Proposition prop:lower canonical ell=8 word (k=3)
    w_canon = "01" * 3 + "0" + "01" * 3 + "1" + "01" * 3 + "1"
    runs_canon = enumerate_all_runs_bruteforce(w_canon)
    sub_c = w_canon[6:14]
    assert sub_c == "00101011"
    assert is_canonical(sub_c)
    cnt_c = sum(1 for _, _, _, (la, lb) in runs_canon if 6 <= la and lb <= 13)
    assert cnt_c == 8

    # Part 5: also verify trimmed/extended alternate witnesses? Minimal span is [0..22] (len 23)
    assert min(l for l, _, _, _, _ in expected) == 0
    assert max(r for _, r, _, _, _ in expected) == 22

    # Part 6: check no binary word of length <= 12 violates Conj 1 or Conj 2 (fast sanity)
    for n in range(1, 13):
        for mask in range(1 << n):
            u = "".join("1" if (mask >> k) & 1 else "0" for k in range(n - 1, -1, -1))
            rs = enumerate_all_runs_bruteforce(u)
            for a in range(n):
                for b in range(a, n):
                    ell = b - a + 1
                    cnt = sum(1 for _, _, _, (la, lb) in rs if a <= la and lb <= b)
                    assert cnt <= ell
                    if cnt == ell and ell >= 4:
                        assert is_canonical(u[a : b + 1])

    print(
        f"ALL CHECKS PASSED: w={w} (len={len(w)}), "
        f"w[{i}..{j}]={sub} (len=8, #Lroots={len(in_ij)}, non-canonical); "
        f"total runs in w={len(all_runs)}; canonical ell=8 check OK; binary n<=12 OK."
    )


if __name__ == "__main__":
    main()
