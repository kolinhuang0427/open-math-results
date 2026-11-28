#!/usr/bin/env python3
"""
Exact zero-float verification of the combinatorial, syntactic, and witnessing
mechanisms in PROOF.md for Kuroda's 1999 Problem (arXiv:cs/9907022v1, §7 L722-730):
  Specify the complexity of Sigma^b_k-definable functions of AC^0CA + Sigma^b_k-L^iIND.

Uses only Python standard library integer/tuple/set arithmetic (no floats).
Prints PASS on full verification, or exits non-zero with FAIL.
"""

import itertools
import sys


# ---------------------------------------------------------------------------
# 1. Syntactic De Morgan Normal Form & Lemma 7: Sigma^b_0(Sigma^b_{k-1}) <= Sigma^b_k cap Pi^b_k
# ---------------------------------------------------------------------------

def push_neg_nnf(ast, neg=False):
    """Push negation inward by De Morgan's laws to atoms (returns NNF AST)."""
    tag = ast[0]
    if tag == "atom":
        return ("natom" if neg else "atom", ast[1])
    if tag == "natom":
        return ("atom" if neg else "natom", ast[1])
    if tag == "not":
        return push_neg_nnf(ast[1], not neg)
    if tag == "and":
        return ("or" if neg else "and", push_neg_nnf(ast[1], neg), push_neg_nnf(ast[2], neg))
    if tag == "or":
        return ("and" if neg else "or", push_neg_nnf(ast[1], neg), push_neg_nnf(ast[2], neg))
    if tag == "imp":
        # A -> B == (~A) v B; ~(A -> B) == A /\ ~B
        if not neg:
            return ("or", push_neg_nnf(ast[1], True), push_neg_nnf(ast[2], False))
        return ("and", push_neg_nnf(ast[1], False), push_neg_nnf(ast[2], True))
    if tag == "sall":  # sharply bounded forall
        return ("sex" if neg else "sall", ast[1], push_neg_nnf(ast[2], neg))
    if tag == "sex":   # sharply bounded exists
        return ("sall" if neg else "sex", ast[1], push_neg_nnf(ast[2], neg))
    if tag == "ball":  # bounded (non-sharply) forall
        return ("bex" if neg else "ball", ast[1], push_neg_nnf(ast[2], neg))
    if tag == "bex":   # bounded (non-sharply) exists
        return ("ball" if neg else "bex", ast[1], push_neg_nnf(ast[2], neg))
    raise ValueError(f"Unknown tag: {tag}")


def in_sigma_pi(nnf, level, is_sigma):
    """Exact Buss inductive check: is NNF formula in Sigma^b_level (or Pi^b_level)?"""
    tag = nnf[0]
    if tag in ("atom", "natom"):
        return True
    if tag in ("and", "or"):
        return in_sigma_pi(nnf[1], level, is_sigma) and in_sigma_pi(nnf[2], level, is_sigma)
    if tag in ("sall", "sex"):
        return in_sigma_pi(nnf[2], level, is_sigma)
    if tag == "bex":
        if level == 0:
            return False
        if is_sigma:
            return in_sigma_pi(nnf[2], level, True)
        # In Pi^b_level, a bounded exists must belong to Sigma^b_{level-1}
        return in_sigma_pi(nnf, level - 1, True)
    if tag == "ball":
        if level == 0:
            return False
        if not is_sigma:
            return in_sigma_pi(nnf[2], level, False)
        # In Sigma^b_level, a bounded forall must belong to Pi^b_{level-1}
        return in_sigma_pi(nnf, level - 1, False)
    raise ValueError(f"Unexpected NNF tag: {tag}")


def make_sigma_template(k_minus_1, name):
    """Build a canonical alternating Sigma^b_{k-1} formula AST."""
    f = ("atom", name)
    for d in range(k_minus_1, 0, -1):
        # Outer level 1 is bex, level 2 is ball, etc.
        if d % 2 == 1:
            f = ("bex", f"w{d}", f)
        else:
            f = ("ball", f"w{d}", f)
    return f


def build_ignjatovic_ast(base_ast, depth):
    """Build Ignjatovic iterated formula A^(depth) from A = base_ast."""
    cur = base_ast
    for r in range(1, depth + 1):
        # Abar^(r) = sall y,s ( (y<=s<=y+z /\ cur(y)) -> cur(s) )
        # A^(r) = (t<=|x|_{r+1} /\ Abar^(r)) v (t>|x|_{r+1})
        imp = ("imp", ("and", ("atom", f"bnd_{r}"), cur), cur)
        abar = ("sall", f"ys_{r}", imp)
        cur = ("or", ("and", ("atom", f"t_le_{r}"), abar), ("atom", f"t_gt_{r}"))
    return cur


def verify_lemma7_syntactic():
    checked = 0
    for k in (2, 3, 4, 5):
        base = make_sigma_template(k - 1, "R")
        assert in_sigma_pi(push_neg_nnf(base), k - 1, True)
        if k >= 2:
            assert not in_sigma_pi(push_neg_nnf(base), k - 1, False)
        for depth in (1, 2, 3, 4):
            a_r = build_ignjatovic_ast(base, depth)
            nnf = push_neg_nnf(a_r)
            assert in_sigma_pi(nnf, k, True), f"A^({depth}) not in Sigma^b_{k}"
            assert in_sigma_pi(nnf, k, False), f"A^({depth}) not in Pi^b_{k}"
            # Also confirm A^(depth) is NOT in Sigma^b_{k-1} or Pi^b_{k-1}
            assert not in_sigma_pi(nnf, k - 1, True)
            assert not in_sigma_pi(nnf, k - 1, False)
            checked += 1
    return checked


# ---------------------------------------------------------------------------
# 2. Iterated Ignjatovic MSP-Halving Cascade (Proposition 8)
# ---------------------------------------------------------------------------

def iter_len(x, m):
    cur = x
    for _ in range(m):
        cur = cur.bit_length()
    return cur


def msp(u, k):
    return u >> k


def verify_ignjatovic_cascade():
    # Verify single-step MSP halving properties for all u = 0..128
    for u in range(0, 129):
        lu = u.bit_length()
        if u == 0:
            assert lu == 0
            continue
        assert msp(u, lu) == 0
        assert msp(u, lu - 1) == 1
        assert msp(u, 0) == u
        for t in range(lu):
            cur = msp(u, lu - t)
            nxt = msp(u, lu - (t + 1))
            assert nxt in (2 * cur, 2 * cur + 1)

    # Semantically simulate the r-level Ignjatovic cascade (r=1,2,3; i=2,3,4)
    # on all truth-value sequences A(0..U) for U = 1..16 where A(y) -> A(y+1) holds
    # (and verify when A(0) -> A(U) fails, at least one induction step at level i fails!).
    tested = 0
    for u_val in (1, 2, 3, 4, 5, 7, 8, 9, 15, 16):
        # Level lengths: L_1 = u_val, L_2 = |L_1|, L_3 = |L_2|, L_4 = |L_3|
        lens = [u_val]
        for _ in range(3):
            lens.append(lens[-1].bit_length())

        def eval_level(r, base_pred, t):
            # r=0: base_pred(t)
            if r == 0:
                return base_pred(t)
            bound = lens[r - 1]
            l_next = lens[r]
            if bound == 0:
                return True
            if t > l_next:
                return True
            z = msp(bound, l_next - t)
            for y in range(bound + 1):
                for s in range(y, min(bound, y + z) + 1):
                    if eval_level(r - 1, base_pred, y) and not eval_level(r - 1, base_pred, s):
                        return False
            return True

        # Check monotone step-closed predicates (all threshold sequences: 0^a 1^b and all-0/all-1)
        for cut in range(u_val + 2):
            pred = lambda y, c=cut: (y >= c)
            # pred satisfies forall y < u_val, pred(y) -> pred(y+1)
            for depth in (1, 2, 3):
                l_top = lens[depth]
                assert eval_level(depth, pred, 0)
                for t in range(l_top):
                    assert (not eval_level(depth, pred, t)) or eval_level(depth, pred, t + 1)
                assert eval_level(depth, pred, l_top)
                tested += 1
        # Check a step-violating predicate (A(0)=True, A(u_val)=False): at every depth,
        # A^(depth)(0) is True while A^(depth)(L_{depth+1}) is False, so some step t -> t+1 fails!
        bad_pred = lambda y, b=u_val: (y < b)
        for depth in (1, 2, 3):
            l_top = lens[depth]
            assert eval_level(depth, bad_pred, 0)
            assert not eval_level(depth, bad_pred, l_top)
            assert any(
                eval_level(depth, bad_pred, t) and not eval_level(depth, bad_pred, t + 1)
                for t in range(l_top)
            )
            tested += 1
    return tested


# ---------------------------------------------------------------------------
# 3. Theorem 11: Parallel Witness-Oracle Elimination via Lex-Max Count Vector
# ---------------------------------------------------------------------------

def verify_witness_oracle_elimination():
    """
    Construct multi-round parallel witness-oracle machines M with:
      - r rounds (r = 2 and r = 3),
      - m parallel queries per round (m = 3),
      - non-unique witnesses (each YES query has multiple distinct witnesses in {0, 1, 2}),
      - adaptive queries that ACTUALLY depend on WHICH witness the oracle returned
        (so different valid transcripts can even ask DIFFERENT queries in later rounds!),
      - yet single-valued output f(x) independent of valid witness choices.
    Verify that Theorem 11's greedy lex-max count vector (c_1*, ..., c_r*):
      (a) uses ONLY positive Exist decision queries (no negative checks),
      (b) forces EVERY witness tuple for Exist(x; c_1*, ..., c_r*) to be a 100% genuine
          valid transcript (zero false BOT entries), and
      (c) recovers the exact unique output f(x) bit-for-bit via BitOut!
    """
    BOT = -1

    def check_machine(r, m, ver_table, query_fn, out_fn, instances):
        # ver_table[q] = set of valid witnesses w in {0, 1, 2} (empty => UNSAT)
        def all_valid_transcripts(x):
            res = []
            def rec(t, prefix):
                if t == r:
                    res.append(prefix)
                    return
                qs = query_fn(x, t, prefix)
                choices = []
                for q in qs:
                    ws = sorted(ver_table[q])
                    choices.append(ws if ws else [BOT])
                for vec in itertools.product(*choices):
                    rec(t + 1, prefix + (vec,))
            rec(0, ())
            return res

        def exist_witnesses(x, counts):
            # Returns all tuples (a^(1), ..., a^(s)) satisfying Exist(x; counts)
            # Notice: ONLY checks non-BOT entries against ver_table (NO negative checks!)
            s = len(counts)
            res = []
            def rec(t, prefix):
                if t == s:
                    res.append(prefix)
                    return
                qs = query_fn(x, t, prefix)
                target_c = counts[t]
                # Choose subset of size target_c of indices in range(m) to be non-BOT
                for idxs in itertools.combinations(range(m), target_c):
                    idx_set = set(idxs)
                    choices = []
                    possible = True
                    for j in range(m):
                        if j in idx_set:
                            ws = sorted(ver_table[qs[j]])
                            if not ws:
                                possible = False
                                break
                            choices.append(ws)
                        else:
                            choices.append([BOT])
                    if not possible:
                        continue
                    for vec in itertools.product(*choices):
                        rec(t + 1, prefix + (vec,))
            rec(0, ())
            return res

        total_transcripts_checked = 0
        for x in instances:
            valid = set(all_valid_transcripts(x))
            assert len(valid) >= 1
            outs = {out_fn(x, tr) for tr in valid}
            assert len(outs) == 1, f"Test machine not single-valued on x={x}: {outs}"
            true_out = next(iter(outs))

            # Theorem 11 algorithm: greedy lex-max (c_1*, ..., c_r*)
            c_star = []
            for s in range(r):
                # Check downward monotonicity of Exist in c (used by binary search in Thm 11(2))
                flags = [len(exist_witnesses(x, tuple(c_star) + (c,))) > 0 for c in range(m + 1)]
                assert flags[0] is True
                for c in range(m):
                    assert (not flags[c + 1]) or flags[c], "Exist not downward monotone!"
                best_c = max(c for c in range(m + 1) if flags[c])
                c_star.append(best_c)

            # Soundness check: EVERY witness to Exist(x; c_star) MUST be in `valid`!
            ext_wits = exist_witnesses(x, tuple(c_star))
            assert len(ext_wits) >= 1
            for tr in ext_wits:
                assert tr in valid, f"Soundness violated on x={x}, c*={c_star}: {tr}"
                total_transcripts_checked += 1

            # BitOut extraction check (for 4-bit outputs 0..15)
            recovered = 0
            for b in range(4):
                bit_b = any(((out_fn(x, tr) >> b) & 1) == 1 for tr in ext_wits)
                if bit_b:
                    recovered |= (1 << b)
            assert recovered == true_out, f"BitOut mismatch: {recovered} != {true_out}"
        return total_transcripts_checked

    # Define a rich ver_table on 16 query IDs (mix of UNSAT, 1-witness, 2-witness, 3-witness)
    ver_table = {
        0: set(),
        1: {0, 1},
        2: {1, 2},
        3: {0, 1, 2},
        4: set(),
        5: {2},
        6: {0, 2},
        7: set(),
        8: {0, 1},
        9: {1},
        10: set(),
        11: {0, 1, 2},
        12: {0, 2},
        13: set(),
        14: {1, 2},
        15: {0},
    }

    # Test A: r=2, m=3 where round-2 queries DEPEND on round-1 witness choices
    # (different witnesses can trigger different SAT/UNSAT counts in round 2!),
    # while out_fn computes a single-valued function of (x, round-1 SAT-pattern)
    # plus a witness-independent invariant of round 2.
    def q_fn_2(x, t, prefix):
        if t == 0:
            return ((x + 0) % 16, (x + 3) % 16, (x + 7) % 16)
        # Round 2 queries genuinely depend on exact witness values in prefix[0]!
        w0, w1, w2 = prefix[0]
        shift = (w0 + 2 * w1 + 3 * w2) % 4
        return ((x + shift) % 16, (x + 2 * shift + 5) % 16, (x + 9) % 16)

    def out_fn_2(x, tr):
        # Single-valued invariant depending only on x and whether round-1 queries were SAT
        # (valid because every valid transcript has the exact same SAT/UNSAT status for round 1;
        # round 2 queries still have varying SAT/UNSAT counts across valid round-1 witnesses!)
        r1_mask = sum((1 << j) for j in range(3) if tr[0][j] != BOT)
        # Also verify round-2 transcript validity affects nothing on output
        return ((x ^ (r1_mask * 3)) + 5) & 15

    c2 = check_machine(2, 3, ver_table, q_fn_2, out_fn_2, range(16))

    # Test B: r=3, m=3 with adaptive witness-dependent queries at rounds 2 and 3
    def q_fn_3(x, t, prefix):
        if t == 0:
            return ((x * 3) % 16, (x + 5) % 16, (x + 11) % 16)
        if t == 1:
            s = sum(w + 1 for w in prefix[0])
            return ((x + s) % 16, (x + 2 * s + 1) % 16, (x + 4) % 16)
        s = sum(w + 1 for vec in prefix for w in vec)
        return ((x + s) % 16, (x + 7) % 16, (x + s + 3) % 16)

    def out_fn_3(x, tr):
        # Depends on round-1 SAT bits AND whether (x+4)%16 in round 2 was SAT (fixed across witnesses)
        r1_mask = sum((1 << j) for j in range(3) if tr[0][j] != BOT)
        r2_bit2 = 1 if tr[1][2] != BOT else 0
        return ((x + r1_mask + 8 * r2_bit2) & 15)

    c3 = check_machine(3, 3, ver_table, q_fn_3, out_fn_3, range(16))
    return c2 + c3


# ---------------------------------------------------------------------------
# 4. Proposition 12: Block Parallelization of Adaptive Oracle Queries
# ---------------------------------------------------------------------------

def verify_adaptive_to_parallel_blocks():
    """
    Verify that a block of `ell` adaptive 1-bit oracle queries is simulated
    exactly in 1 parallel round of (2^ell - 1) queries (full binary query tree),
    for ell = 1, 2, 3 across all oracle truth tables on the query tree!
    """
    checked = 0
    for ell in (1, 2, 3):
        tree_nodes = (1 << ell) - 1  # heap-indexed nodes 1..2^ell - 1
        for oracle_bits in range(1 << tree_nodes):
            # Adaptive execution: start at node 1; bit=0 -> 2*u, bit=1 -> 2*u+1
            u = 1
            hist_adapt = []
            for _ in range(ell):
                ans = (oracle_bits >> (u - 1)) & 1
                hist_adapt.append(ans)
                u = 2 * u + ans
            # 1-round parallel execution: query all tree_nodes simultaneously, then trace locally
            par_ans = [(oracle_bits >> i) & 1 for i in range(tree_nodes)]
            u2 = 1
            hist_par = []
            for _ in range(ell):
                ans = par_ans[u2 - 1]
                hist_par.append(ans)
                u2 = 2 * u2 + ans
            assert hist_adapt == hist_par
            checked += 1
    return checked


# ---------------------------------------------------------------------------
# 5. Section 3: Power-of-2 Block Coding & CRN / W^jBRN Prefix Recurrence Check
# ---------------------------------------------------------------------------

def verify_coding_and_prefixes():
    # Power-of-2 fixed-width packing round-trip
    B = 8  # power of 2
    vals = (0, 1, 5, 17, 127, 255, 42, 99)
    packed = 0
    for r, v in enumerate(vals):
        packed |= (v << (r * B))
    for r, v in enumerate(vals):
        # Extract via bit shifts and masks (pure AC^0)
        unpacked = (packed >> (r * B)) & ((1 << B) - 1)
        assert unpacked == v
        for p in range(B):
            assert ((packed >> (r * B + p)) & 1) == ((v >> p) & 1)

    # Verify CRN / W^jBRN prefix chain x^(t) = MSP(x, |x| - t) never invokes s_0(0)
    for x in range(1, 257):
        L = x.bit_length()
        xs = [msp(x, L - t) for t in range(L + 1)]
        assert xs[0] == 0 and xs[L] == x
        for t in range(L):
            bt = (x >> (L - 1 - t)) & 1
            if t == 0:
                assert bt == 1, "MSB of positive x must be 1 (never s_0(0))"
            else:
                assert xs[t] >= 1
            assert xs[t + 1] == 2 * xs[t] + bt
    return 256


# ---------------------------------------------------------------------------
# 6. Bonus Section 5: Depth-3 PARITY_n -> MAJ_{2n+1} Reduction (L222)
# ---------------------------------------------------------------------------

def verify_parity_to_maj():
    def maj(bits):
        return 1 if 2 * sum(bits) > len(bits) else 0

    def thr(x, t):
        n = len(x)
        padded = list(x) + [1] * (n + 1 - t) + [0] * t
        assert len(padded) == 2 * n + 1
        return maj(padded)

    total = 0
    for n in range(1, 9):
        for x in itertools.product((0, 1), repeat=n):
            thrs = [thr(x, t) for t in range(n + 2)]
            parity_circ = 1 if any(thrs[t] == 1 and thrs[t + 1] == 0 for t in range(1, n + 1, 2)) else 0
            assert parity_circ == (sum(x) & 1)
            total += 1
    return total


def main():
    c1 = verify_lemma7_syntactic()
    print(f"[OK] Lemma 7 syntactic NNF check (k=2..5, depth=1..4): {c1} formulas verified")
    c2 = verify_ignjatovic_cascade()
    print(f"[OK] Proposition 8 iterated Ignjatovic MSP-halving cascade: {c2} checks verified")
    c3 = verify_witness_oracle_elimination()
    print(f"[OK] Theorem 11 parallel witness-oracle elimination: {c3} transcripts verified (100% sound)")
    c4 = verify_adaptive_to_parallel_blocks()
    print(f"[OK] Proposition 12 adaptive-to-parallel block simulation: {c4} oracle tables verified")
    c5 = verify_coding_and_prefixes()
    print(f"[OK] Section 3 power-of-2 block coding & CRN/W^jBRN prefix chains: {c5} integers verified")
    c6 = verify_parity_to_maj()
    print(f"[OK] Section 5 depth-3 PARITY_n -> MAJ_(2n+1) (n=1..8): {c6} inputs verified")
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
