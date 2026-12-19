"""Independent pure-stdlib zero-float verifier for targets/cm-1412.4646-lroot-density-conj2.

Written directly from PROOF.md and arXiv:1412.4646v3 BEFORE reading finder's
verify.py. Pure int/str, AST-verified zero float and zero ast.Div.
"""

import ast


def smallest_period(s):
    m = len(s)
    for p in range(1, m + 1):
        if all(s[k] == s[k + p] for k in range(m - p)):
            return p
    return m


def is_lyndon(u):
    m = len(u)
    if m == 0:
        return False
    for r in range(1, m):
        rot = u[r:] + u[:r]
        if not (u < rot):
            return False
    return True


def find_all_runs_bruteforce(w):
    n = len(w)
    runs = []
    for l in range(n):
        for r in range(l + 1, n):
            length = r - l + 1
            p = smallest_period(w[l : r + 1])
            if length < 2 * p:
                continue
            if l > 0 and w[l - 1] == w[l - 1 + p]:
                continue
            if r + 1 < n and w[r + 1] == w[r + 1 - p]:
                continue
            # Find leftmost Lyndon word of length p in [l..r]
            lr = None
            for a in range(l, l + p):
                if is_lyndon(w[a : a + p]):
                    lr = (a, a + p - 1)
                    break
            assert lr is not None, f"No Lyndon root for run {(l, r, p)}"
            runs.append((l, r, p, lr))
    return runs


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    w = "01011010010110101101011"
    w_ab = "ababbabaababbababbababb"
    assert len(w) == 23 and len(w_ab) == 23
    assert w.replace("0", "a").replace("1", "b") == w_ab
    assert w[7:15] == "00101101"
    assert is_lyndon(w[7:15])

    runs = find_all_runs_bruteforce(w)
    expected_8 = [
        (7, 8, 1, (7, 7), "0"),
        (11, 12, 1, (11, 11), "1"),
        (8, 11, 2, (8, 9), "01"),
        (12, 16, 2, (13, 14), "01"),
        (5, 10, 3, (7, 9), "001"),
        (9, 14, 3, (10, 12), "011"),
        (8, 22, 5, (8, 12), "01011"),
        (0, 15, 8, (7, 14), "00101101"),
    ]
    run_map = {(l, r): (p, lr) for l, r, p, lr in runs}
    for l, r, p, lr, text in expected_8:
        assert (l, r) in run_map, f"Missing run {(l, r)}"
        assert run_map[(l, r)] == (p, lr), f"Run {(l, r)} got {run_map[(l, r)]}"
        assert w[lr[0] : lr[1] + 1] == text
        assert 7 <= lr[0] <= lr[1] <= 14

    # Count ALL runs of w whose Lroot lies in [7..14]
    in_interval = [r for r in runs if 7 <= r[3][0] <= r[3][1] <= 14]
    assert len(in_interval) == 8
    # Verify distinct Lroot intervals
    assert len({r[3] for r in in_interval}) == 8

    # Check non-canonical form: c(cd)^3 d for any c, d in {'0', '1'}
    factor = w[7:15]
    for c in ("0", "1"):
        for d in ("0", "1"):
            assert factor != c + (c + d) * 3 + d

    # Check Conjecture 1 (<= length) on EVERY interval [i..j] of w
    for i in range(len(w)):
        for j in range(i, len(w)):
            cnt = sum(1 for _, _, _, (a, b) in runs if i <= a and b <= j)
            assert cnt <= j - i + 1, f"Conj 1 violated at {(i, j)}: {cnt} > {j-i+1}"

    print(f"OK total runs of w={len(runs)}, Lroots in [7..14]={len(in_interval)} (exact 8), factor={factor} (Lyndon, non-canonical), Conj 1 holds on all intervals of w")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
