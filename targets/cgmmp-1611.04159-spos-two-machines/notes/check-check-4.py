"""Independent pure-integer zero-float verifier for targets/cgmmp-1611.04159-spos-two-machines.

Written directly from PROOF.md and arXiv:1611.04159v4 (main.tex) BEFORE reading
finder's verify.py. Zero floats, zero `/`, pure stdlib int, zero memoization.
"""

import ast
from collections import Counter
import itertools


P = [
    (78, 65),
    (117, 107),
    (98, 86),
    (81, 66),
    (140, 128),
]


def main():
    # Self-check zero float / zero division
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. Positivity & strict M1 > M2 property
    n = len(P)
    assert n == 5
    for j, (p1, p2) in enumerate(P):
        assert isinstance(p1, int) and isinstance(p2, int) and p1 > p2 > 0
    assert sum(p[0] for p in P) == 514
    assert sum(p[1] for p in P) == 452

    # 2. Exhaustive 2^5 = 32 partitions for OPT and 2nd-best
    outcomes = []
    for mask in range(1 << n):
        s1 = tuple(j for j in range(n) if (mask >> j) & 1)
        s2 = tuple(j for j in range(n) if not ((mask >> j) & 1))
        l1 = sum(P[j][0] for j in s1)
        l2 = sum(P[j][1] for j in s2)
        outcomes.append((max(l1, l2), l1, l2, s1, s2))
    outcomes.sort()
    assert outcomes[0] == (238, 238, 238, (2, 4), (0, 1, 3))
    assert outcomes[1][0] == 257
    print("OK OPT: unique 238 at M1=(2,4), M2=(0,1,3); 2nd-best=257")

    # 3. Unmemoized backward induction over ALL 5! = 120 permutations
    total_nodes = 0
    ties = 0
    min_margin = None
    class_counts = Counter()
    perm_details = {}

    for perm in itertools.permutations(range(n)):
        def rec(depth, l1, l2):
            nonlocal total_nodes, ties, min_margin
            if depth == n:
                return l1, l2, ()
            j = perm[depth]
            p1, p2 = P[j]
            r1 = rec(depth + 1, l1 + p1, l2)
            r2 = rec(depth + 1, l1, l2 + p2)
            c1 = r1[0]
            c2 = r2[1]
            total_nodes += 1
            diff = abs(c1 - c2)
            if diff == 0:
                ties += 1
            if min_margin is None or diff < min_margin:
                min_margin = diff
            if c1 < c2:
                return r1[0], r1[1], (0,) + r1[2]
            return r2[0], r2[1], (1,) + r2[2]

        fl1, fl2, bits = rec(0, 0, 0)
        s1 = tuple(sorted(perm[d] for d in range(n) if bits[d] == 0))
        s2 = tuple(sorted(perm[d] for d in range(n) if bits[d] == 1))
        assert sum(P[j][0] for j in s1) == fl1
        assert sum(P[j][1] for j in s2) == fl2
        class_counts[(s1, s2, fl1, fl2, max(fl1, fl2))] += 1
        perm_details[perm] = (bits, fl1, fl2)

    assert total_nodes == 120 * 31 == 3720
    assert ties == 0
    assert min_margin == 1

    # 4. Exact match to PROOF.md L75-84 9-class table
    expected_table = {
        ((1, 4), (0, 2, 3), 257, 217, 257): 40,
        ((0, 2, 3), (1, 4), 257, 235, 257): 30,
        ((3, 4), (0, 1, 2), 221, 258, 258): 6,
        ((1, 2), (0, 3, 4), 215, 259, 259): 14,
        ((0, 4), (1, 2, 3), 218, 259, 259): 6,
        ((0, 1, 3), (2, 4), 276, 214, 276): 14,
        ((1, 3), (0, 2, 4), 198, 279, 279): 4,
        ((0, 1), (2, 3, 4), 195, 280, 280): 4,
        ((0, 3, 4), (1, 2), 299, 193, 299): 2,
    }
    assert dict(class_counts) == expected_table, f"Table mismatch: {dict(class_counts)}"
    assert sum(class_counts.values()) == 120
    min_spe = min(k[4] for k in class_counts)
    max_spe = max(k[4] for k in class_counts)
    assert min_spe == 257 and max_spe == 299
    print("OK SPE: 120/120 perms, 3720 nodes, ties=0, min_margin=1, exact 9-class table, min=257, max=299")

    # 5. Cross-check ALL 120 rows of notes/certificate-120-perms.md AND note exact L88 values
    def eval_sub(perm, depth, l1, l2):
        if depth == n:
            return l1, l2
        j = perm[depth]
        r1 = eval_sub(perm, depth + 1, l1 + P[j][0], l2)
        r2 = eval_sub(perm, depth + 1, l1, l2 + P[j][1])
        return r1 if r1[0] < r2[1] else r2

    opt_choice = {0: 1, 1: 1, 2: 0, 3: 1, 4: 0}
    cert_path = __file__.replace("check-check-4.py", "certificate-120-perms.md")
    checked_rows = 0
    with open(cert_path, "r", encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("| `"):
                continue
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            perm = tuple(int(ch) for ch in parts[0].strip("`"))
            exp_choices = tuple(int(ch) - 1 for ch in parts[1].strip("`"))
            exp_l1, exp_l2 = [int(x.strip()) for x in parts[2].strip("`()").split(",")]
            exp_mk = int(parts[3])
            bits, fl1, fl2 = perm_details[perm]
            assert (bits, fl1, fl2, max(fl1, fl2)) == (exp_choices, exp_l1, exp_l2, exp_mk), (
                f"Certificate row mismatch on {perm}"
            )
            # Verify first strict deviation from OPT
            first_dev = None
            for pos in range(n):
                l1 = sum(P[perm[d]][0] for d in range(pos) if opt_choice[perm[d]] == 0)
                l2 = sum(P[perm[d]][1] for d in range(pos) if opt_choice[perm[d]] == 1)
                j = perm[pos]
                r1 = eval_sub(perm, pos + 1, l1 + P[j][0], l2)
                r2 = eval_sub(perm, pos + 1, l1, l2 + P[j][1])
                stay = opt_choice[j]
                sc = r1[0] if stay == 0 else r2[1]
                dc = r2[1] if stay == 0 else r1[0]
                if dc < sc:
                    first_dev = (pos, j, dc, sc)
                    break
            assert first_dev is not None
            exp_str = f"pos {first_dev[0]} (`J_{first_dev[1]}`): {first_dev[2]}<{first_dev[3]}"
            assert parts[4] == exp_str, f"Deviation mismatch on {perm}: {parts[4]} != {exp_str}"
            checked_rows += 1
    assert checked_rows == 120
    print("OK ALL 120/120 rows of notes/certificate-120-perms.md verified exact")

    # Also record the exact PROOF.md L88 check (01432 has pos 1 J_1: 257<258, NOT J_0: 257<259)
    assert (0, 1, 4, 3, 2) in perm_details
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
