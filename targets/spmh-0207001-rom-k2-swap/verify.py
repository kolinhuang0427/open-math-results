"""Exact zero-float verification of the SWAP-elimination theorem for SPMH (2002, quant-ph/0207001).

Theorem (k+2 ROM-based CNT vs CNTS):
Let k >= 0, and let G_ROM be any gate library on k read-only wires x = (x_0, ..., x_{k-1})
and 2 writable wires (a, b) such that:
  1. Every gate leaves all k ROM wires unchanged.
  2. G_ROM contains both C(a; b) and C(b; a).
  3. G_ROM is closed under wire swap bar(g) = S o g o S (where S swaps a <-> b), preserving gate cost.
  4. Every gate in G_ROM other than C(b; a) either leaves wire a unchanged on x = 0^k
     or flips wire a unconditionally on x = 0^k (i.e., depends only on a, not on b, when x = 0^k).
(Both unrestricted CNT and 1-ROM-control restricted CNT satisfy (1)-(4), as does multi-control
MCT with positive ROM controls!)

Let tau : {0,1}^{k+2} -> {0,1}^{k+2} be any permutation fixing x and returning wire a to its
initial value (so tau(x, a, b) = (x, a, b ^ h(x, a)), including pi_f(x, a, b) = (x, a, b ^ f(x))),
OR fixing x and returning wire b to its initial value,
OR mapping (x, 0, b) -> (x, 0, b ^ f(x)) (clean ancilla a=0),
OR mapping (x, a, 0) -> (x, a, f(x)) (clean target b=0),
OR mapping (x, 0, 0) -> (x, 0, f(x)) (both clean).

Then for any additive cost function with w(g) = w(bar(g)) and w(S) >= w(C(a; b)) = w(C(b; a)),
every (G_ROM U {S})-circuit computing tau can be constructively converted into a G_ROM-circuit
computing tau with cost <= original cost (and strictly fewer gates if it contains >= 2 S gates).
"""
import random
from itertools import product

# Represent a gate as a tuple: (kind, args)
# Kinds: ("N", t), ("C", c, t), ("T", c1, c2, t), ("S", 0, 1)
# Wires: 0..k-1 are ROM, k is 'a', k+1 is 'b'.
def apply_gate(g, state, k):
    a_idx, b_idx = k, k + 1
    kind = g[0]
    s = list(state)
    if kind == "N":
        t = g[1]
        s[t] ^= 1
    elif kind == "C":
        c, t = g[1], g[2]
        if s[c]:
            s[t] ^= 1
    elif kind == "T":
        c1, c2, t = g[1], g[2], g[3]
        if s[c1] and s[c2]:
            s[t] ^= 1
    elif kind == "MCT":
        ctrls, t = g[1], g[2]
        if all(s[c] for c in ctrls):
            s[t] ^= 1
    elif kind == "S":
        s[a_idx], s[b_idx] = s[b_idx], s[a_idx]
    else:
        raise ValueError(kind)
    return tuple(s)

def swap_wire(w, k):
    if w == k:
        return k + 1
    if w == k + 1:
        return k
    return w

def conj_gate(g, k):
    kind = g[0]
    if kind == "N":
        return ("N", swap_wire(g[1], k))
    if kind == "C":
        return ("C", swap_wire(g[1], k), swap_wire(g[2], k))
    if kind == "T":
        return ("T", swap_wire(g[1], k), swap_wire(g[2], k), swap_wire(g[3], k))
    if kind == "MCT":
        return ("MCT", tuple(swap_wire(c, k) for c in g[1]), swap_wire(g[2], k))
    if kind == "S":
        return g
    raise ValueError(kind)

def run_circuit(circ, state, k):
    # Execution order: circ[0], circ[1], ..., circ[-1]
    s = state
    for g in circ:
        s = apply_gate(g, s, k)
    return s

def truth_table(circ, k):
    return {st: run_circuit(circ, st, k) for st in product((0, 1), repeat=k + 2)}

def eliminate_swaps(circ, k, mode="pi_f"):
    """Eliminate all S gates from a (G_ROM U {S}) circuit computing tau.
    Execution order: left-to-right (circ[0] applied first, circ[-1] last).
    """
    a, b = k, k + 1
    # Step 1: Push all S gates to the RIGHT (output side): S then g == conj(g) then S.
    s_count = 0
    pure = []
    for g in circ:
        if g[0] == "S":
            s_count += 1
        else:
            pure.append(conj_gate(g, k) if (s_count % 2 == 1) else g)
    # Now circ == pure followed by (s_count % 2) copies of S.
    if s_count % 2 == 0:
        return pure
    if mode == "clean_both":
        # (x, 0, 0) -> (x, 0, f(x)): conjugating entire circuit by S preserves (x, 0, 0) and swaps output!
        return [conj_gate(g, k) for g in pure]

    # Step 2: Odd s_count, so pure implements S o tau.
    # For mode in {"dirty_a_fix", "dirty_b_fix", "clean_a_dirty_b", "dirty_a_clean_b"}:
    # pure MUST contain C(b; a) (if dirty_a_fix / clean_a_dirty_b / dirty_a_clean_b)
    # or C(a; b) (if dirty_b_fix).
    # Note: let's check which one is forced!
    # In dirty_a_fix: tau(x,a,b)=(x,a,b^h(x,a)) => pure(0,0,0)=(0,h(0,0),0), pure(0,0,1)=(0,1^h(0,0),0) -> wire a depends on b => needs C(b;a)!
    # In dirty_b_fix: tau(x,a,b)=(x,a^h(x,b),b) => pure(0,0,0)=(0,0,h(0,0)), pure(0,1,0)=(0,0,1^h(0,0)) -> wire b depends on a => needs C(a;b)!
    # Wait: in general, replace target_c = C(b;a) by [C(a;b), S, C(a;b)] (left-to-right)!
    # Check: apply C(a;b), then S, then C(a;b):
    #   (a, b) -> (a, b^a) -> (b^a, a) -> (b^a, b) = C(b;a)(a, b).
    # Push inner S right across suffix A:
    #   pure = B + [C(b;a)] + A
    #   pure + [S] = B + [C(a;b), S, C(a;b)] + A + [S]
    #              = B + [C(a;b), C(b;a)] + conj(A) + [S, S]
    #              = B + [C(a;b), C(b;a)] + conj(A).
    if mode == "dirty_b_fix":
        needle = ("C", a, b)
        repl = [("C", b, a), ("C", a, b)]
    else:
        needle = ("C", b, a)
        repl = [("C", a, b), ("C", b, a)]
    idx = None
    for i, g in enumerate(pure):
        if g == needle:
            idx = i
            break
    assert idx is not None, f"Proof invariant violated: {needle} not found in pure={pure}"
    B = pure[:idx]
    A = pure[idx + 1:]
    out = B + repl + [conj_gate(g, k) for g in A]
    return out

def verify_identities():
    for k in range(0, 4):
        a, b = k, k + 1
        # Verify C(b;a) == C(a;b), S, C(a;b)
        lhs = [("C", b, a)]
        rhs = [("C", a, b), ("S", a, b), ("C", a, b)]
        assert truth_table(lhs, k) == truth_table(rhs, k)
        # Verify C(a;b) == C(b;a), S, C(b;a)
        lhs2 = [("C", a, b)]
        rhs2 = [("C", b, a), ("S", a, b), ("C", b, a)]
        assert truth_table(lhs2, k) == truth_table(rhs2, k)
        # Verify S o g == conj(g) o S for all MCT gates with target in {a, b}
        all_gates = [("N", a), ("N", b), ("C", a, b), ("C", b, a)]
        for i in range(k):
            all_gates += [("C", i, a), ("C", i, b), ("T", i, a, b), ("T", i, b, a)]
            for j in range(i + 1, k):
                all_gates += [("T", i, j, a), ("T", i, j, b)]
        for g in all_gates:
            assert truth_table([("S", a, b), g], k) == truth_table([conj_gate(g, k), ("S", a, b)], k)
    print("PASS: All algebraic identities verified exhaustively for k=0..3.")

def verify_random_and_witnesses():
    # 1. Verify our discovered witness circuits from C++ BFS!
    # k=2, r=1, tt=1 (NOR): pi_f (7) and S o pi_f (9)
    k = 2
    a, b = 2, 3
    pi_nor2 = [("N", b), ("C", 0, a), ("C", 0, b), ("C", 1, b), ("T", 1, a, b), ("C", 0, a), ("T", 1, a, b)]
    tt_pi = truth_table(pi_nor2, k)
    for (x0, x1, va, vb), (y0, y1, wa, wb) in tt_pi.items():
        assert (x0, x1) == (y0, y1) and va == wa and wb == (vb ^ (1 if (x0 == 0 and x1 == 0) else 0))

    sopi_nor2 = [("N", a), ("C", 0, a), ("C", a, b), ("T", 1, a, b), ("N", a), ("C", 0, a), ("C", b, a), ("C", a, b), ("T", 1, b, a)]
    cnts_nor2 = sopi_nor2 + [("S", a, b)]
    assert truth_table(cnts_nor2, k) == tt_pi
    elim_nor2 = eliminate_swaps(cnts_nor2, k, mode="dirty_a_fix")
    assert all(g[0] != "S" for g in elim_nor2)
    assert len(elim_nor2) == len(cnts_nor2) == 10
    assert truth_table(elim_nor2, k) == tt_pi
    print("PASS: k=2 NOR_2 (r=1) CNTS(10) -> CNT(10) verified.")

    # k=3, r=1, tt=6: (1^x2)(x0^x1), pi_f (8) and S o pi_f (9)
    k = 3
    a, b = 3, 4
    sopi_tt6 = [("C", a, b), ("T", 2, a, b), ("C", 0, a), ("C", 1, a), ("T", 2, a, b), ("C", b, a), ("C", a, b), ("C", 1, b), ("C", 0, b)]
    cnts_tt6 = sopi_tt6 + [("S", a, b)]
    elim_tt6 = eliminate_swaps(cnts_tt6, k, mode="dirty_a_fix")
    assert all(g[0] != "S" for g in elim_tt6)
    assert len(elim_tt6) == len(cnts_tt6) == 10
    assert truth_table(elim_tt6, k) == truth_table(cnts_tt6, k)
    for (x0, x1, x2, va, vb), (y0, y1, y2, wa, wb) in truth_table(elim_tt6, k).items():
        fval = (1 ^ x2) & (x0 ^ x1)
        assert (x0, x1, x2) == (y0, y1, y2) and va == wa and wb == (vb ^ fval)
    print("PASS: k=3 tt=6 (r=1) CNTS(10) -> CNT(10) verified.")

    # k=3, r=0, tt=104: (1^x2)x0x1 ^ x2(x0^x1)
    sopi_104 = [("T", 0, 1, b), ("T", 0, 2, b), ("T", 1, 2, a), ("C", a, b), ("T", 0, a, b), ("T", 1, 2, a), ("T", 0, a, b), ("C", b, a), ("C", a, b)]
    cnts_104 = sopi_104 + [("S", a, b)]
    elim_104 = eliminate_swaps(cnts_104, k, mode="dirty_a_fix")
    assert all(g[0] != "S" for g in elim_104)
    assert len(elim_104) == len(cnts_104) == 10
    assert truth_table(elim_104, k) == truth_table(cnts_104, k)
    print("PASS: k=3 tt=104 (r=0) CNTS(10) -> CNT(10) verified.")

    # 2. Random stress test: construct arbitrary CNT circuits C computing tau (with arbitrary h(x, a))
    #    followed by random S insertions and conjugations! Wait: even stronger, generate random
    #    pure CNT circuits P of length 1..20 for k=0..4, append [C(b;a)] + random Q + [S],
    #    and verify eliminate_swaps yields identical truth table with len <= len(orig) and no S gates!
    rng = random.Random(42)
    tested = 0
    for k in range(0, 5):
        a, b = k, k + 1
        gates = [("N", a), ("N", b), ("C", a, b), ("C", b, a)]
        for i in range(k):
            gates += [("C", i, a), ("C", i, b), ("T", i, a, b), ("T", i, b, a)]
            for j in range(i + 1, k):
                gates += [("T", i, j, a), ("T", i, j, b)]
        # Also include 3-control MCT on ROM wires for k>=3!
        if k >= 3:
            gates += [("MCT", (0, 1, 2), a), ("MCT", (0, 1, 2), b)]
        if k >= 4:
            gates += [("MCT", (0, 1, 2, 3), a), ("MCT", (0, 1, 2, 3), b)]
        for _ in range(200):
            # Build a random pure circuit containing at least one C(b;a), append S,
            # then apply random S-pushing moves (insert S,S anywhere and push one past a prefix)
            # so the resulting CNTS circuit has an odd number of S gates and still represents S o pure.
            length = rng.randint(1, 20)
            pure_src = [rng.choice(gates) for _ in range(length)]
            pure_src.insert(rng.randint(0, len(pure_src)), ("C", b, a))
            circ = list(pure_src) + [("S", a, b)]
            extra_pairs = rng.choice([0, 1, 2])
            for _p in range(extra_pairs):
                pos = rng.randint(0, len(circ))
                # Replace suffix circ[pos:] with [S] + conj(circ[pos:]) + [S] (exact identity!)
                circ = circ[:pos] + [("S", a, b)] + [conj_gate(g, k) for g in circ[pos:]] + [("S", a, b)]
            n_swaps = sum(1 for g in circ if g[0] == "S")
            assert n_swaps % 2 == 1
            elim = eliminate_swaps(circ, k, mode="dirty_a_fix")
            assert all(g[0] != "S" for g in elim)
            assert len(elim) <= len(circ) - (n_swaps - 1)
            assert truth_table(elim, k) == truth_table(circ, k)
            # Check exact gate-count multiset shift: #N, #T, #MCT, #C_rom unchanged; #C_ab_ba increased by 1; #S -> 0
            def stats(cc):
                cnt = {"S": 0, "Cab": 0, "other": 0}
                for g in cc:
                    if g[0] == "S":
                        cnt["S"] += 1
                    elif g in (("C", a, b), ("C", b, a)):
                        cnt["Cab"] += 1
                    else:
                        cnt["other"] += 1
                return cnt
            sc, se = stats(circ), stats(elim)
            assert se["S"] == 0
            assert se["other"] == sc["other"]
            assert se["Cab"] == sc["Cab"] + 1
            tested += 1
    print(f"PASS: {tested} random odd-SWAP CNTS+MCT circuits (k=0..4, up to 5 swaps) eliminated cleanly.")

    # 3. Verify also the forcing lemma exhaustively on k=0..3:
    #    any circuit without C(b;a) leaves wire a independent of b on x = 0^k.
    for k in range(0, 4):
        a, b = k, k + 1
        gates_no_cba = [("N", a), ("N", b), ("C", a, b)]
        for i in range(k):
            gates_no_cba += [("C", i, a), ("C", i, b), ("T", i, a, b), ("T", i, b, a)]
            for j in range(i + 1, k):
                gates_no_cba += [("T", i, j, a), ("T", i, j, b)]
        zero_x = (0,) * k
        for _ in range(500):
            circ = [rng.choice(gates_no_cba) for _ in range(rng.randint(0, 30))]
            for va in (0, 1):
                o0 = run_circuit(circ, zero_x + (va, 0), k)
                o1 = run_circuit(circ, zero_x + (va, 1), k)
                assert o0[a] == o1[a]
            # Also o(0,0)[a] != o(1,0)[a]
            assert run_circuit(circ, zero_x + (0, 0), k)[a] != run_circuit(circ, zero_x + (1, 0), k)[a]
    print("PASS: Forcing lemma verified on 2000 random C(b;a)-free circuits (k=0..3).")

if __name__ == "__main__":
    verify_identities()
    verify_random_and_witnesses()
    print("ALL VERIFICATIONS PASSED.")
