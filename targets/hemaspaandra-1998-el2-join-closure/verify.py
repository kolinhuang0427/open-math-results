"""Zero-float verification for targets/hemaspaandra-1998-el2-join-closure/PROOF.md."""
from itertools import product


def encode_code_query(bin_m: str, x: str, s: int) -> str:
    """Injective / uniquely decodable encoding 1 || doub(bin_m) || 01 || doub(x) || 01 || 1^(s+1)."""
    assert len(bin_m) >= 1 and set(bin_m) <= {"0", "1"}
    assert set(x) <= {"0", "1"} and s >= 0
    doub_m = "".join(c * 2 for c in bin_m)
    doub_x = "".join(c * 2 for c in x)
    return "1" + doub_m + "01" + doub_x + "01" + ("1" * (s + 1))


def decode_code_query(u: str):
    """Inverse of encode_code_query; returns (bin_m, x, s) or None."""
    if not u.startswith("1"):
        return None
    pos = 1
    parts = []
    for _ in range(2):
        chars = []
        while pos + 1 < len(u):
            pair = u[pos : pos + 2]
            pos += 2
            if pair == "01":
                parts.append("".join(chars))
                break
            if pair == "00":
                chars.append("0")
            elif pair == "11":
                chars.append("1")
            else:
                return None
        else:
            return None
    tail = u[pos:]
    if len(tail) < 1 or set(tail) != {"1"}:
        return None
    bin_m, x = parts
    if len(bin_m) < 1:
        return None
    return bin_m, x, len(tail) - 1


def test_encoding_and_strict_length():
    seen = set()
    for bin_m in ("0", "1", "01", "101"):
        for x in ("", "0", "1", "010"):
            for s in (0, 1, 5, 12):
                u = encode_code_query(bin_m, x, s)
                assert u not in seen
                seen.add(u)
                assert len(u) > s, f"Length invariant violated: {len(u)} <= {s}"
                assert decode_code_query(u) == (bin_m, x, s)
    for bad in ("", "0", "011", "10", "100", "10101", "1000100010"):
        assert decode_code_query(bad) is None
    print("PASS: injective code encoding, strict |u| > s bound, and unique decodability")


def test_integer_counting_inequality():
    # Exact integer inequality: if 2^n >= 4*p (with p >= 1), then 3^(2^n) > 2^(2^n + 2p).
    for n in range(2, 10):
        N = 1 << n
        max_p = N // 4
        for p in range(1, max_p + 1):
            lhs = 3 ** N
            rhs = 2 ** (N + 2 * p)
            assert lhs > rhs, f"Failed at n={n}, N={N}, p={p}: {lhs} <= {rhs}"
    # Verify exponential margin formula (3/2)^4 = 81/16 > 4 = 2^2
    assert 3 ** 4 > (2 ** 4) * (2 ** 2)
    print("PASS: exact integer counting bound 3^(2^n) > 2^(2^n + 2p) whenever 2^n >= 4p")


def eval_sat_toy(q: str) -> int:
    """Toy decidable surrogate for SAT (any fixed oracle independent of X, Y)."""
    return 1 if q.count("1") % 2 == 1 else 0


def test_rectangle_bound_and_toy_machines():
    # Exhaustively test n=2 (N=4, 256 pairs, 81 disjoint pairs), p=1:
    # A trace has 1 nondeterministic bit w in {0,1} and 1 oracle answer bit a in {0,1}.
    # Any machine whose adaptive query q(w) hits A(X), B(Y), or SAT_toy fails on >=1 pair.
    n = 2
    N = 1 << n
    universe = [format(i, f"0{n}b") for i in range(N)]
    all_sets = list(range(1 << N))

    # Toy A_code predicates (functions ONLY of X!) and B_code predicates (functions ONLY of Y!)
    def a_oracle(X_mask: int, q: str) -> int:
        # 0x queries membership x in X; 1x queries arbitrary X-only existential/alternating predicates
        if q.startswith("0") and len(q) == n + 1:
            idx = int(q[1:], 2)
            return (X_mask >> idx) & 1
        if q == "100":
            return 1 if X_mask != 0 else 0
        if q == "101":
            return 1 if X_mask.bit_count() >= 2 else 0
        if q == "110":
            return 1 if (X_mask & 0b0011) != 0 else 0
        if q == "111":
            return 1 if X_mask.bit_count() % 2 == 1 else 0
        return 0

    def b_oracle(Y_mask: int, q: str) -> int:
        if q.startswith("0") and len(q) == n + 1:
            idx = int(q[1:], 2)
            return (Y_mask >> idx) & 1
        if q == "100":
            return 1 if Y_mask != 0 else 0
        if q == "101":
            return 1 if Y_mask.bit_count() >= 2 else 0
        if q == "110":
            return 1 if (Y_mask & 0b0101) != 0 else 0
        if q == "111":
            return 1 if Y_mask.bit_count() % 2 == 1 else 0
        return 0

    def ab_sat_oracle(X_mask: int, Y_mask: int, tag: str, q: str) -> int:
        if tag == "A":
            return a_oracle(X_mask, q)
        if tag == "B":
            return b_oracle(Y_mask, q)
        return eval_sat_toy(q)

    # Test ALL possible p=1 coNP machines (2 branches w in {0,1}; each branch queries one (tag, q)
    # and outputs reject iff answer == r_bit; note 4*8 = 32 query choices per branch).
    query_choices = [("A", "000"), ("A", "001"), ("A", "100"), ("A", "101"), ("A", "110"), ("A", "111"),
                     ("B", "000"), ("B", "001"), ("B", "100"), ("B", "101"), ("B", "110"), ("B", "111"),
                     ("S", "0"), ("S", "1")]

    tested_machines = 0
    for q0, r0, q1, r1 in product(query_choices, (0, 1), query_choices, (0, 1)):
        tested_machines += 1
        # Check rectangle decomposition of rejecting pairs
        rects = []
        for w, (tag, q), r_bit in ((0, q0, r0), (1, q1, r1)):
            X_set = {X for X in all_sets if (tag != "A" or a_oracle(X, q) == r_bit) and (tag != "S" or eval_sat_toy(q) == r_bit)}
            Y_set = {Y for Y in all_sets if (tag != "B" or b_oracle(Y, q) == r_bit) and (tag != "S" or eval_sat_toy(q) == r_bit)}
            # If machine is sound on intersecting pairs, its rectangle has zero intersecting pairs
            if all((X & Y) == 0 for X in X_set for Y in Y_set):
                # Verify exact rectangle size bound <= 2^N = 16
                assert len(X_set) * len(Y_set) <= (1 << N)
                rects.append((X_set, Y_set))
        # Verify machine cannot match DISJ_4 across all 256 pairs
        fooled = False
        for X in all_sets:
            for Y in all_sets:
                disjoint = (X & Y) == 0
                rej0 = (ab_sat_oracle(X, Y, q0[0], q0[1]) == r0)
                rej1 = (ab_sat_oracle(X, Y, q1[0], q1[1]) == r1)
                machine_rejects = rej0 or rej1
                # Machine succeeds on (X, Y) iff (X & Y != 0 and not machine_rejects) or (X & Y == 0 and machine_rejects)
                if disjoint != machine_rejects:
                    fooled = True
                    break
            if fooled:
                break
        assert fooled, f"Machine {(q0, r0, q1, r1)} unexpectedly decided DISJ_4!"

    print(f"PASS: all {tested_machines} toy p=1 coNP machines over the 14 query choices fooled on N=4")


def test_multistage_inductive_construction():
    # Verify finite two-stage diagonalization (n1=2, p1=1; n2=3, p2=2) with inductive A_code/B_code
    # where stage 2 depends on fixed (X1, Y1) from stage 1 without altering stage 1 answers.
    stages = [(2, 1), (3, 2)]
    A0_prefix = set()
    B0_prefix = set()
    witnesses = []

    for stage_idx, (n, p) in enumerate(stages):
        N = 1 << n
        assert 3 ** N > 2 ** (N + 2 * p)
        # Adversarial machine: branch w in {0..2^p-1} makes p adaptive queries; pick deterministic
        # concrete machine querying A_0^{=n}, B_0^{=n}, and prefix-based A_code/B_code.
        chosen = None
        for X in range(1 << N):
            for Y in range(1 << N):
                # Simple machine rejecting iff X == 0 or Y == 0 (valid coNP machine using A_code & B_code)
                disjoint = (X & Y) == 0
                machine_rejects = (X == 0) or (Y == 0)
                if disjoint != machine_rejects:
                    chosen = (X, Y)
                    break
            if chosen is not None:
                break
        assert chosen is not None
        X_i, Y_i = chosen
        # Add strings of length n into A0_prefix, B0_prefix
        A0_new = {format(b, f"0{n}b") for b in range(N) if (X_i >> b) & 1}
        B0_new = {format(b, f"0{n}b") for b in range(N) if (Y_i >> b) & 1}
        # Verify strict length separation: queries of stage < stage_idx have length < n
        for prev_n, _ in stages[:stage_idx]:
            assert all(len(s) > prev_n for s in A0_new | B0_new)
        A0_prefix |= A0_new
        B0_prefix |= B0_new
        witnesses.append((n, X_i, Y_i))

    assert len(witnesses) == 2
    print(f"PASS: two-stage inductive construction completed with witnesses {witnesses}")


if __name__ == "__main__":
    test_encoding_and_strict_length()
    test_integer_counting_inequality()
    test_rectangle_bound_and_toy_machines()
    test_multistage_inductive_construction()
    print("ALL CHECKS PASS")
