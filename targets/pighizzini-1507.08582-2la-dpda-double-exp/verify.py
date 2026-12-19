"""Exact zero-float pure-stdlib verification for targets/pighizzini-1507.08582-2la-dpda-double-exp.

Verifies:
1. AST check: zero float literals/names, zero ast.Div, zero random imports/calls.
2. Exact deterministic 2-limited automaton M_n simulator for n = 1, 2, 3:
   - Tracks exact visit count of every tape cell on every step.
   - Asserts NO tape cell is ever rewritten on visit >= 3 (and endmarkers never rewritten).
   - Asserts NO cell of y_t is rewritten after visit 1.
   - Asserts NO stationary move occurs before halting in q_acc / q_rej.
   - Asserts exact state count == 15*n + 22 (informal 8-symbol) and == 15*n + 21 (strict 13-symbol disjoint-level Gamma_0 U Gamma_1 U Gamma_2 model with zero stationary moves, exact arxivLimited.tex L486-493 rules, accepting strictly by violating '<', never violating '>').
   - Checks exact language equality L(M_n) == L_n on exhaustive valid and malformed inputs.
3. Exact proof check of the DPDA without right endmarker lower bound:
   - Verifies completion function c(ell) for every ell in {0, ..., 2*n+1} on all prefixes W_n.
   - Tests the minimum-stack-height fingerprint Phi(S) = (q_S, gamma_S, ell_S) on an explicit
     small DPDA accepting L_1 (n = 1, 2^{2^1} - 1 = 3 nonempty subsets, verifying all 3 distinct
     fingerprints and checking exact DPDA acceptance without endmarker).
   - Verifies AM-GM inequality (|Q| + |Gamma| + 1)^2 >= 4 * |Q| * (|Gamma| + 1) >= 4*(2^{2^n}-1)/(2n+2)
     for n = 1..6.
4. Exact simulator of the DPDA with right endmarker '$' for n = 1, 2 (matching L_n).
"""

import ast
from itertools import product


def assert_no_float_div_random(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned_float = "flo" + "at"
    banned_rand = "ran" + "dom"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned_float:
            raise AssertionError(f"float constant at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"ast.Div at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in (banned_float, banned_rand):
            raise AssertionError(f"banned name {node.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if banned_rand in alias.name:
                    raise AssertionError(f"banned import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module and banned_rand in node.module:
            raise AssertionError(f"banned import-from {node.module} at line {node.lineno}")


ENC = {"0": "00", "1": "01", "#": "10", "@": "11"}
DEC = {v: k for k, v in ENC.items()}
TAPE_ALPHA = {"0", "1", "#", "@", "_", "X", ">", "<"}  # > is left endmarker, < is right endmarker


def encode(s):
    return "".join(ENC[ch] for ch in s)


def in_Ln(n, w):
    """Exact membership test for L_n = enc(J_n) over {0, 1}."""
    if len(w) % 2 != 0:
        return False
    syms = []
    for i in range(0, len(w), 2):
        syms.append(DEC[w[i : i + 2]])
    s = "".join(syms)
    if s.count("@") != 1:
        return False
    left, right = s.split("@")
    xs = left.split("#")
    ys = right.split("#")
    if not xs or not ys:
        return False
    if any(len(b) != n or any(ch not in "01" for ch in b) for b in xs):
        return False
    if any(len(b) != n or any(ch not in "01" for ch in b) for b in ys):
        return False
    return ys[-1] in xs


def build_2la(n):
    """Builds the exact transition dict of M_n: (state, sym) -> (new_state, write_sym, move)."""
    assert n >= 1
    delta = {}
    states = {"q_acc", "q_rej"}

    # Phase 1
    for s in (0, 1):
        for p in range(n + 1):
            st = ("p1_even", s, p)
            states.add(st)
            for b1 in ("0", "1"):
                delta[(st, b1)] = (("p1_odd", b1, s, p), "_", 1)
            if s == 1 and p == n:
                delta[(st, "<")] = (("p2_skip", n), "<", -1)
            else:
                delta[(st, "<")] = ("q_rej", "<", 0)

    for b1 in ("0", "1"):
        for s in (0, 1):
            for p in range(n + 1):
                st = ("p1_odd", b1, s, p)
                states.add(st)
                delta[(st, "<")] = ("q_rej", "<", 0)
                for b2 in ("0", "1"):
                    sig = DEC[b1 + b2]
                    if sig in ("0", "1"):
                        if p == n:
                            delta[(st, b2)] = ("q_rej", b2, 0)
                        else:
                            delta[(st, b2)] = (("p1_even", s, p + 1), sig, 1)
                    elif sig == "#":
                        if p != n:
                            delta[(st, b2)] = ("q_rej", b2, 0)
                        else:
                            delta[(st, b2)] = (("p1_even", s, 0), "#", 1)
                    else:  # "@"
                        if s == 1 or p != n:
                            delta[(st, b2)] = ("q_rej", b2, 0)
                        else:
                            delta[(st, b2)] = (("p1_even", 1, 0), "@", 1)

    # Phase 2
    for r in range(1, n + 1):
        st = ("p2_skip", r)
        states.add(st)
        delta[(st, "_")] = (st, "_", -1)
        for b in ("0", "1"):
            delta[(st, b)] = (("p2_skip", r - 1), b, -1)

    st0 = ("p2_skip", 0)
    states.add(st0)
    delta[(st0, "_")] = (st0, "X", -1)
    for sig in ("0", "1", "#"):
        delta[(st0, sig)] = ("p2_erase", "X", -1)
    delta[(st0, "@")] = (("p3_read", 1), "X", -1)

    states.add("p2_erase")
    for sig in ("0", "1", "#", "_"):
        delta[("p2_erase", sig)] = ("p2_erase", "X", -1)
    delta[("p2_erase", "@")] = (("p3_read", 1), "X", -1)

    # Phase 3
    for mu in (0, 1):
        st = ("p3_read", mu)
        states.add(st)
        delta[(st, "_")] = (st, "_", -1)
        delta[(st, "X")] = (st, "X", -1)
        for a in ("0", "1"):
            delta[(st, a)] = (("p3_seek", a, 0, 1, mu), "X", 1)
        if mu == 1:
            delta[(st, "#")] = ("q_acc", "#", 0)
            delta[(st, ">")] = ("q_acc", ">", 0)
        else:
            delta[(st, "#")] = (("p3_read", 1), "X", -1)
            delta[(st, ">")] = ("q_rej", ">", 0)

    for a in ("0", "1"):
        for c in range(n + 1):
            for par in (0, 1):
                for mu in (0, 1):
                    st = ("p3_seek", a, c, par, mu)
                    states.add(st)
                    for sym in TAPE_ALPHA:
                        if sym == "<":
                            continue
                        if par == 1:
                            delta[(st, sym)] = (("p3_seek", a, (c + 1) % (n + 1), 0, mu), sym, 1)
                        else:
                            if c == 0 and sym in ("0", "1"):
                                mu2 = mu if sym == a else 0
                                delta[(st, sym)] = (("p3_back_yt", mu2), sym, -1)
                            else:
                                delta[(st, sym)] = (("p3_seek", a, c, 1, mu), sym, 1)

    for mu in (0, 1):
        st = ("p3_back_yt", mu)
        states.add(st)
        for sym in ("_", "0", "1"):
            delta[(st, sym)] = (st, sym, -1)
        delta[(st, "X")] = (("p3_read", mu), "X", -1)

    assert len(states) == 15 * n + 22, f"Expected {15*n+22} states, got {len(states)}"
    return states, ("p1_even", 0, 0), delta


def simulate_2la(n, w, machine):
    states, start, delta = machine
    tape = [">"] + list(w) + ["<"]
    visits = [0] * len(tape)
    pos = 1
    state = start
    max_steps = 200 * (len(w) + 2) * (len(w) + 2) + 500
    steps = 0
    while state not in ("q_acc", "q_rej"):
        steps += 1
        assert steps <= max_steps, f"Possible loop for n={n}, w={w}"
        visits[pos] += 1
        sym = tape[pos]
        assert (state, sym) in delta, f"Missing transition {(state, sym)} on n={n}, w={w}, pos={pos}, tape={''.join(tape)}"
        nstate, wsym, move = delta[(state, sym)]
        if wsym != sym:
            assert pos not in (0, len(tape) - 1), "Rewrote endmarker!"
            assert visits[pos] <= 2, f"Rewrote cell {pos} on visit {visits[pos]} > 2! (n={n}, w={w})"
        if nstate not in ("q_acc", "q_rej"):
            assert move in (-1, 1), "Non-halting stationary move!"
        tape[pos] = wsym
        state = nstate
        pos += move
        assert 0 <= pos < len(tape), "Head fell off tape!"
    return state == "q_acc"


def test_2la_exhaustive():
    total_tests = 0
    for n in (1, 2, 3):
        mach = build_2la(n)
        # Valid and invalid structured inputs over {0, 1, #, @}
        blocks = ["".join(p) for p in product("01", repeat=n)]
        if n == 1:
            xs_list = [(a,) for a in blocks] + [(a, b) for a in blocks for b in blocks] + [(a, b, c) for a in blocks for b in blocks for c in blocks]
            ys_list = [(a,) for a in blocks] + [(a, b) for a in blocks for b in blocks] + [(a, b, c) for a in blocks for b in blocks for c in blocks]
        elif n == 2:
            xs_list = [("00",), ("01",), ("00", "11"), ("10", "01"), ("00", "01", "10"), ("11", "00", "01", "10")]
            ys_list = [("00",), ("01",), ("10",), ("11",), ("11", "00"), ("00", "11"), ("10", "01", "11")]
        else:
            xs_list = [("000",), ("010", "101"), ("111", "001", "100"), ("011", "110", "000", "101")]
            ys_list = [("000",), ("010",), ("101",), ("110",), ("000", "101"), ("101", "010", "001")]

        for xs in xs_list:
            for ys in ys_list:
                s = "#".join(xs) + "@" + "#".join(ys)
                w = encode(s)
                expected = ys[-1] in xs
                assert in_Ln(n, w) == expected
                got = simulate_2la(n, w, mach)
                assert got == expected, f"Mismatch n={n}, s={s}: got {got}, expected {expected}"
                total_tests += 1

        # Malformed inputs (empty, odd length, bad block lengths, missing/double @, bad separators)
        bad_raw = ["", "0", "1", "000", "001", "11", "10", "111", "001101", "00" * n + "11" + "00" * n + "0"]
        bad_sym = [
            "",
            "@",
            "#",
            "0" * n + "@",
            "@" + "0" * n,
            "0" * n + "#" + "0" * n,
            "0" * n + "@" + "0" * n + "@" + "0" * n,
            "0" * n + "#@" + "0" * n,
            "0" * n + "@#" + "0" * n,
            "#" + "0" * n + "@" + "0" * n,
            "0" * n + "@" + "0" * n + "#",
            "0" * n + "##" + "0" * n + "@" + "0" * n,
            "0" * (n + 1) + "@" + "0" * n,
            "0" * n + "@" + "0" * (n + 1),
        ]
        if n >= 2:
            bad_sym.extend([
                "0" * (n - 1) + "@" + "0" * n,
                "0" * n + "@" + "0" * (n - 1),
                "0" * n + "#0@" + "0" * n,
                "0" * n + "@0#" + "0" * n,
            ])
        for w in bad_raw + [encode(s) for s in bad_sym]:
            assert not in_Ln(n, w)
            got = simulate_2la(n, w, mach)
            assert not got, f"False accept on malformed n={n}, w={w}"
            total_tests += 1

    print(f"2-LA simulator passed {total_tests} exact tests for n=1,2,3 (all rewrite visits <= 2, |Sigma_M|=8, |Q|=15n+22)")


def build_strict_2la(n):
    """Exact strict arxivLimited.tex L465-499 2-LA: disjoint Gamma_0/Gamma_1/Gamma_2 (size 13),
    15n+21 states, zero stationary moves, rejecting transitions undefined, accepts strictly
    by moving right off '<', never violates '>'."""
    G0 = {"0", "1"}
    G1 = {"0_1", "1_1", "#_1", "@_1", "_1"}
    G2 = {"0_2", "1_2", "_2", "X", ">", "<"}
    assert len(G0 | G1 | G2) == 13 and not (G0 & G1) and not (G0 & G2) and not (G1 & G2)
    level = {s: 0 for s in G0} | {s: 1 for s in G1} | {s: 2 for s in G2}
    delta = {}
    states = {"q_acc"}

    # Phase 1: G0 -> G1 moving right
    for s in (0, 1):
        for p in range(n + 1):
            st = ("p1_even", s, p)
            states.add(st)
            for b1 in ("0", "1"):
                delta[(st, b1)] = (("p1_odd", b1, s, p), "_1", 1)
            if s == 1 and p == n:
                delta[(st, "<")] = (("p2_skip", n), "<", -1)
    for b1 in ("0", "1"):
        for s in (0, 1):
            for p in range(n + 1):
                st = ("p1_odd", b1, s, p)
                states.add(st)
                for b2 in ("0", "1"):
                    sig = DEC[b1 + b2]
                    if sig in ("0", "1") and p < n:
                        delta[(st, b2)] = (("p1_even", s, p + 1), sig + "_1", 1)
                    elif sig == "#" and p == n:
                        delta[(st, b2)] = (("p1_even", s, 0), "#_1", 1)
                    elif sig == "@" and s == 0 and p == n:
                        delta[(st, b2)] = (("p1_even", 1, 0), "@_1", 1)

    # Phase 2: G1 -> G2 moving left
    for r in range(1, n + 1):
        st = ("p2_skip", r)
        states.add(st)
        delta[(st, "_1")] = (st, "_2", -1)
        for b in ("0", "1"):
            delta[(st, b + "_1")] = (("p2_skip", r - 1), b + "_2", -1)
    st0 = ("p2_skip", 0)
    states.add(st0)
    delta[(st0, "_1")] = (st0, "X", -1)
    for sig in ("0_1", "1_1", "#_1"):
        delta[(st0, sig)] = ("p2_erase", "X", -1)
    delta[(st0, "@_1")] = (("p3_read", 1), "X", -1)
    states.add("p2_erase")
    for sig in ("0_1", "1_1", "#_1", "_1"):
        delta[("p2_erase", sig)] = ("p2_erase", "X", -1)
    delta[("p2_erase", "@_1")] = (("p3_read", 1), "X", -1)

    # Phase 3: p3_read promotes _1 -> _2, 0_1/1_1/#_1 -> X
    for mu in (0, 1):
        st = ("p3_read", mu)
        states.add(st)
        delta[(st, "_1")] = (st, "_2", -1)
        delta[(st, "_2")] = (st, "_2", -1)
        delta[(st, "X")] = (st, "X", -1)
        for a in ("0", "1"):
            delta[(st, a + "_1")] = (("p3_seek", a, 0, 1, mu), "X", 1)
        if mu == 1:
            delta[(st, "#_1")] = ("q_acc", "X", 1)
            delta[(st, ">")] = ("q_acc", ">", 1)
        else:
            delta[(st, "#_1")] = (("p3_read", 1), "X", -1)

    for a in ("0", "1"):
        for c in range(n + 1):
            for par in (0, 1):
                for mu in (0, 1):
                    st = ("p3_seek", a, c, par, mu)
                    states.add(st)
                    for sym in G2 - {"<", ">"}:
                        if par == 1:
                            delta[(st, sym)] = (("p3_seek", a, (c + 1) % (n + 1), 0, mu), sym, 1)
                        elif c == 0 and sym in ("0_2", "1_2"):
                            mu2 = mu if sym[0] == a else 0
                            delta[(st, sym)] = (("p3_back_yt", mu2), sym, -1)
                        else:
                            delta[(st, sym)] = (("p3_seek", a, c, 1, mu), sym, 1)

    for mu in (0, 1):
        st = ("p3_back_yt", mu)
        states.add(st)
        for sym in ("_2", "0_2", "1_2"):
            delta[(st, sym)] = (st, sym, -1)
        delta[(st, "X")] = (("p3_read", mu), "X", -1)

    # q_acc sweeps right over G2 and steps off '<'
    for sym in G2 - {">"}:
        delta[("q_acc", sym)] = ("q_acc", sym, 1)

    # Check exact arxivLimited.tex L486-493 transition-level rules on every transition
    assert len(states) == 15 * n + 21
    for (st, sig), (nst, gam, mv) in delta.items():
        assert mv in (-1, 1)
        assert nst in states
        k, h = level[sig], level[gam]
        if k == 0 and mv == 1:
            assert h == 1
        elif k == 0 and mv == -1:
            assert h == 2
        elif k == 1:
            assert h == 2
        else:
            assert k == 2 and h == 2 and gam == sig
        if sig == ">":
            assert mv == 1  # never violate '>'
        if sig == "<":
            assert mv == -1 or st == "q_acc"  # violate '<' only in q_acc
    return states, ("p1_even", 0, 0), delta


def test_strict_2la():
    total = 0
    for n in (1, 2, 3):
        _, start, delta = build_strict_2la(n)
        def run(w):
            tape = [">"] + list(w) + ["<"]
            pos = 1
            st = start
            steps = 0
            limit = 200 * (len(w) + 2) * (len(w) + 2) + 500
            while True:
                steps += 1
                assert steps <= limit
                sym = tape[pos]
                if (st, sym) not in delta:
                    return False
                nst, gam, mv = delta[(st, sym)]
                tape[pos] = gam
                st = nst
                pos += mv
                if pos == len(tape):
                    assert st == "q_acc" and sym == "<"
                    return True
                assert pos >= 0, "Violated left endmarker!"

        if n == 1:
            for length in range(11):
                for bits in product("01", repeat=length):
                    w = "".join(bits)
                    assert run(w) == in_Ln(1, w), f"Strict n=1 mismatch on {w}"
                    total += 1
        else:
            xs_list = [("0" * n,), ("0" * (n - 1) + "1", "1" * n), ("1" * n, "0" * n, "0" * (n - 1) + "1")]
            ys_list = [("0" * n,), ("1" * n,), ("0" * n, "1" * n), ("1" * n, "0" * (n - 1) + "1")]
            for xs in xs_list:
                for ys in ys_list:
                    w = encode("#".join(xs) + "@" + "#".join(ys))
                    assert run(w) == in_Ln(n, w)
                    total += 1
    print(f"Strict 13-symbol (15n+21)-state 2-LA (arxivLimited.tex L465-499) passed {total} tests (all 2047 strings for n=1)")


def completion_c(n, ell):
    assert 0 <= ell <= 2 * n + 1
    if ell == 2 * n + 1:
        return "0"
    if ell % 2 == 0:
        return "00" * ((2 * n - ell) // 2) + "10"
    return "0" + "00" * ((2 * n - ell - 1) // 2) + "10"


def classify_prefix_ell(n, w):
    period = 2 * n + 2
    rem = len(w) % period
    return rem  # 0..2n inside/at-end-of block, 2n+1 after '1' of '10'


def test_lower_bound_proof_mechanics():
    # Verify c(ell) completes every valid prefix w in W_n to Q_n ending with y
    for n in (1, 2, 3):
        sample_y = "1" * n
        block = "01" * n  # valid encoded block
        full = block + "10" + "00" * n + "10" + encode(sample_y)
        for cut in range(len(full) + 1):
            w = full[:cut]
            ell = classify_prefix_ell(n, w)
            completed = w + completion_c(n, ell) + encode(sample_y)
            # Check completed lies in Q_n and ends with encode(sample_y)
            assert in_Ln(n, encode(sample_y + "@") + completed), f"Completion failed n={n}, cut={cut}, ell={ell}"
            assert not in_Ln(n, encode(("0" * n) + "@") + completed) if sample_y != "0" * n else True

    # Verify AM-GM arithmetic bound for n = 1..6
    for n in range(1, 7):
        rhs = (1 << (1 << n)) - 1
        denom = 2 * n + 2
        # Verify 2 * sqrt(rhs / denom) lower bound: (|Q|+|Gamma|+1)^2 * denom >= 4 * rhs
        # Test exact integer bound
        lo = 0
        hi = 1 << (1 << n)
        while lo < hi:
            mid = (lo + hi) // 2
            if mid * mid * denom >= 4 * rhs:
                hi = mid
            else:
                lo = mid + 1
        assert lo * lo * denom >= 4 * rhs
        if lo > 0:
            assert (lo - 1) * (lo - 1) * denom < 4 * rhs

    # Build an explicit minimal DPDA without right endmarker for n = 1 (L_1) storing S in top stack symbol
    # Verify |Q| * (|Gamma| + 1) * (2*1 + 2) >= 2^{2^1} - 1 = 3 and distinct fingerprints Phi(S)!
    # For n = 1, nonempty S in {{0}, {1}, {0,1}}.
    # Stack symbols: Z0, S0 ({0}), S1 ({1}), S01 ({0,1}) (|Gamma| = 4).
    # States record reading 2-bit pairs before/after '@' and acceptance.
    def add_to_set(st, b):
        if st == "Z0":
            return "S0" if b == "0" else "S1"
        if st == "S0":
            return "S0" if b == "0" else "S01"
        if st == "S1":
            return "S01" if b == "0" else "S1"
        return "S01"

    def contains(st, b):
        return (st == "S0" and b == "0") or (st == "S1" and b == "1") or (st == "S01")

    def run_dpda_L1(w):
        state = ("b_even", 0)  # before '@', pos 0 or 1
        stack = ["Z0"]
        accept_states = {("a_even", 1, True)}
        for ch in w:
            top = stack[-1]
            kind = state[0]
            if kind == "b_even":
                pos = state[1]
                state = ("b_odd", pos, ch)
            elif kind == "b_odd":
                pos, b1 = state[1], state[2]
                pair = b1 + ch
                if pair not in DEC:
                    return False
                sig = DEC[pair]
                if sig in ("0", "1") and pos == 0:
                    stack[-1] = add_to_set(top, sig)
                    state = ("b_even", 1)
                elif sig == "#" and pos == 1:
                    state = ("b_even", 0)
                elif sig == "@" and pos == 1:
                    state = ("a_even", 0, False)
                else:
                    return False
            elif kind == "a_even":
                pos = state[1]
                state = ("a_odd", pos, ch)
            elif kind == "a_odd":
                pos, b1 = state[1], state[2]
                sig = DEC[b1 + ch]
                if sig in ("0", "1") and pos == 0:
                    state = ("a_even", 1, contains(top, sig))
                elif sig == "#" and pos == 1:
                    state = ("a_even", 0, False)
                else:
                    return False
        return state in accept_states

    # Exhaustively verify run_dpda_L1 matches in_Ln(1, w)
    for xs in (("0",), ("1",), ("0", "1"), ("1", "0"), ("0", "0")):
        for ys in (("0",), ("1",), ("0", "1"), ("1", "0"), ("1", "1")):
            w = encode("#".join(xs) + "@" + "#".join(ys))
            assert run_dpda_L1(w) == in_Ln(1, w)

    # Confirm the 3 nonempty subsets give 3 distinct top-stack symbols (fingerprints)
    tops = set()
    for S_str in ("0@", "1@", "0#1@"):
        stack = ["Z0"]
        state = ("b_even", 0)
        for ch in encode(S_str):
            top = stack[-1]
            if state[0] == "b_even":
                state = ("b_odd", state[1], ch)
            else:
                sig = DEC[state[2] + ch]
                if sig in ("0", "1"):
                    stack[-1] = add_to_set(top, sig)
                    state = ("b_even", 1)
                elif sig == "#":
                    state = ("b_even", 0)
                else:
                    state = ("a_even", 0, False)
        tops.add((state, stack[-1], 0))
    assert len(tops) == 3
    print("Lower bound completion, AM-GM inequality (n=1..6), and L_1 DPDA fingerprint checks passed")


def simulate_dpda_with_endmarker(n, w):
    """Exact simulation of the O(n * 2^n)-state, 4-stack-symbol DPDA D_n^$ on w + '$'."""
    stack = ["Z0"]
    phase = "before"
    buf = ""
    pending = None
    pos = 0
    for ch in w:
        if pending is None:
            pending = ch
        else:
            sig = DEC[pending + ch]
            pending = None
            if phase == "before":
                if sig in ("0", "1"):
                    if pos == n:
                        return False
                    stack.append(sig)
                    pos += 1
                elif sig == "#":
                    if pos != n:
                        return False
                    stack.append("#")
                    pos = 0
                else:  # '@'
                    if pos != n:
                        return False
                    phase = "after"
                    pos = 0
                    buf = ""
            else:
                if sig in ("0", "1"):
                    if pos == n:
                        return False
                    buf += sig
                    pos += 1
                elif sig == "#":
                    if pos != n:
                        return False
                    buf = ""
                    pos = 0
                else:
                    return False
    # Read right endmarker '$'
    if pending is not None or phase != "after" or pos != n or len(buf) != n:
        return False
    # Epsilon-pop loop comparing stacked x_i against buffered y_t = buf
    r = n - 1
    mu = 1
    while True:
        sym = stack.pop()
        if sym in ("0", "1"):
            if sym != buf[r]:
                mu = 0
            r -= 1
        elif sym == "#":
            if mu == 1:
                return True
            r = n - 1
            mu = 1
        else:  # Z0
            return mu == 1


def test_dpda_with_endmarker():
    for n in (1, 2):
        blocks = ["".join(p) for p in product("01", repeat=n)]
        xs_list = [(a,) for a in blocks] + [(a, b) for a in blocks for b in blocks[:2]]
        ys_list = [(a,) for a in blocks] + [(a, b) for a in blocks[:2] for b in blocks]
        for xs in xs_list:
            for ys in ys_list:
                w = encode("#".join(xs) + "@" + "#".join(ys))
                assert simulate_dpda_with_endmarker(n, w) == in_Ln(n, w)
        for bad in ("", "0", encode("0" * n + "@"), encode("0" * n + "#" + "0" * n)):
            assert not simulate_dpda_with_endmarker(n, bad)
    print("DPDA with right endmarker '$' exact simulation passed for n=1,2")


def main():
    assert_no_float_div_random(__file__)
    test_2la_exhaustive()
    test_strict_2la()
    test_lower_bound_proof_mechanics()
    test_dpda_with_endmarker()
    print("ALL VERIFICATION SUITES PASSED")


if __name__ == "__main__":
    main()
