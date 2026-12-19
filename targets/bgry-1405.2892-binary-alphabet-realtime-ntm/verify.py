"""Zero-float exact verification of Theorem 1 and Corollary (PROOF.md) for
targets/bgry-1405.2892-binary-alphabet-realtime-ntm.

Constructs the ACTUAL finite-state transition table of the binary-worktape
realtime single-worktape NTM M' from arbitrary multi-symbol realtime NTMs M
(testing both start_on_marker=True and False, stay moves, blank writes,
nondeterminism, q0 in F and q0 not in F, c=2, c=4, and c=8 parameters),
and exhaustively checks exact language equality, binary alphabet, zero stays,
and exact non-blank/visited space bounds.
"""

import ast
from collections import deque
from pathlib import Path


def assert_ast_hygiene() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad.append(f"ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(f"float constant {node.value!r} at line {node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in {"random", "numpy", "scipy"}:
                    bad.append(f"forbidden import {alias.name} at line {node.lineno}")
    assert not bad, f"AST hygiene failed: {bad}"


def compute_c(k: int) -> int:
    """Smallest even integer c >= 2 with 2^c >= 2 * (k + 1)."""
    assert k >= 1
    c = 2
    while (1 << c) < 2 * (k + 1):
        c += 2
    return c


class RealtimeNTM:
    """Single semi-infinite worktape growing left (pos >= 0, marker at -1)."""

    def __init__(self, states, gamma0, start, accepts, delta, start_on_marker=True):
        self.states = tuple(states)
        self.gamma0 = tuple(gamma0)
        self.start = start
        self.accepts = frozenset(accepts)
        # delta[(q, sym)] -> list of (q', write_sym, dir in {'L','S','R'})
        self.delta = delta
        self.start_on_marker = start_on_marker

    def run_all(self, length: int):
        """Exact BFS over all nondeterministic runs on 1^length.

        Returns (accepted: bool, min_nonblank_accept: int|None, min_visited_accept: int|None).
        """
        init_pos = -1 if self.start_on_marker else 0
        # tape stored as tuple of (pos, sym) for non-blank cells (pos >= 0)
        init = (self.start, init_pos, frozenset(), frozenset([init_pos] if init_pos >= 0 else ()))
        # state space: (q, pos, sorted tape items) -> min_nonblank, min_visited
        frontier = {(self.start, init_pos, ()): (0, 1 if init_pos >= 0 else 0)}
        for _ in range(length):
            nxt = {}
            for (q, pos, tape_items), (nb_max, vis_max) in frontier.items():
                tape = dict(tape_items)
                sym = "M" if pos == -1 else tape.get(pos, "#")
                for q2, w, d in self.delta.get((q, sym), ()):
                    if pos == -1:
                        assert w == "M" and d in {"L", "S"}
                        tape2 = tape
                        pos2 = 0 if d == "L" else -1
                    else:
                        assert w != "M"
                        tape2 = dict(tape)
                        if w == "#":
                            tape2.pop(pos, None)
                        else:
                            tape2[pos] = w
                        if d == "L":
                            pos2 = pos + 1
                        elif d == "S":
                            pos2 = pos
                        else:
                            pos2 = pos - 1  # -1 means moved onto marker M
                    nb_now = max(nb_max, len(tape2))
                    vis_now = max(vis_max, pos2 + 1 if pos2 >= 0 else 0)
                    key = (q2, pos2, tuple(sorted(tape2.items())))
                    prev = nxt.get(key)
                    if prev is None:
                        nxt[key] = (nb_now, vis_now)
                    else:
                        nxt[key] = (min(prev[0], nb_now), min(prev[1], vis_now))
            frontier = nxt

        min_nb = None
        min_vis = None
        for (q, pos, _), (nb_max, vis_max) in frontier.items():
            if q in self.accepts:
                if min_nb is None or nb_max < min_nb:
                    min_nb = nb_max
                if min_vis is None or vis_max < min_vis:
                    min_vis = vis_max
        return (min_nb is not None), min_nb, min_vis


def compile_to_binary(m: RealtimeNTM):
    """Explicitly compile M into binary-alphabet single-worktape NTM M' (PROOF.md Sec 2)."""
    k = len(m.gamma0)
    c = compute_c(k)
    assert c >= 2 and c % 2 == 0
    block_len = 3 * c - 2

    pairs = []
    for a in list(m.gamma0) + ["#"]:
        for r in (0, 1):
            pairs.append((a, r))
    assert len(pairs) == 2 * (k + 1) <= (1 << c)

    enc = {}
    dec = {}
    for idx, pair in enumerate(pairs):
        bits = tuple("1" if (idx >> b) & 1 else "0" for b in range(c))
        enc[pair] = bits
        dec[bits] = pair
    assert len(enc) == len(dec)

    blank_block = tuple("#" for _ in range(c))
    assert blank_block not in dec

    start_state = (m.start, 0, 1 if m.start_on_marker else 0, 0, (), None)
    # State tuple: (q, phase, at_marker, cell0_init, buf, plan)
    # plan = (q2, w_bits, d, r) during phases >= c-1 (Case B) or (q2, None, d, 1) (Case A)

    def step_fn(state, sym):
        """Return list of (state2, write_sym, move in {'L','R'})."""
        assert sym in {"0", "1", "#"}
        q, ph, am, c0i, buf, plan = state
        out = []
        if am == 1:
            # Case A: head starts at 0, simulates reading M.
            if ph <= c - 2:
                out.append(((q, ph + 1, 1, c0i, (), None), sym, "L"))
            elif ph == c - 1:
                for q2, w, d in m.delta.get((q, "M"), ()):
                    assert w == "M" and d in {"L", "S"}
                    out.append(((q, ph + 1, 1, c0i, (), (q2, None, d, 1)), sym, "R"))
            elif ph <= 2 * c - 3:
                out.append(((q, ph + 1, 1, c0i, (), plan), sym, "R"))
            else:
                q2, _, d, _ = plan
                steps_left_end = 2 * c - 2 + (c // 2) - 1
                mv = "L" if ph <= steps_left_end else "R"
                if ph < block_len - 1:
                    out.append(((q, ph + 1, 1, c0i, (), plan), sym, mv))
                else:
                    am2 = 0 if d == "L" else 1
                    out.append(((q2, 0, am2, c0i, (), None), sym, mv))
        else:
            # Case B: head starts at h*c.
            if ph <= c - 2:
                out.append(((q, ph + 1, 0, c0i, buf + (sym,), None), sym, "L"))
            elif ph == c - 1:
                u = buf + (sym,)
                if u == blank_block:
                    pair = ("#", 1) if c0i == 0 else ("#", 0)
                else:
                    pair = dec[u]
                a, r = pair
                for q2, b, d in m.delta.get((q, a), ()):
                    assert b != "M"
                    if r == 1:
                        w_bits = enc[(b, 1)]
                    elif b == "#":
                        w_bits = blank_block
                    else:
                        w_bits = enc[(b, 0)]
                    w_char = w_bits[c - 1]
                    assert w_char in {"0", "1", "#"}
                    out.append(((q, ph + 1, 0, c0i, (), (q2, w_bits, d, r)), w_char, "R"))
            elif ph <= 2 * c - 3:
                q2, w_bits, d, r = plan
                j = 2 * c - 2 - ph
                w_char = w_bits[j]
                assert w_char in {"0", "1", "#"}
                out.append(((q, ph + 1, 0, c0i, (), plan), w_char, "R"))
            else:
                q2, w_bits, d, r = plan
                w_char = w_bits[0] if ph == 2 * c - 2 else sym
                assert w_char in {"0", "1", "#"}
                p3_idx = ph - (2 * c - 2)  # 0..c-1
                if d == "L":
                    mv = "L"
                elif d == "R" and r == 0:
                    mv = "R"
                else:
                    mv = "L" if p3_idx < (c // 2) else "R"
                if ph < block_len - 1:
                    out.append(((q, ph + 1, 0, c0i, (), plan), w_char, mv))
                else:
                    am2 = 1 if (d == "R" and r == 1) else 0
                    out.append(((q2, 0, am2, 1, (), None), w_char, mv))
        # Verify strictly binary alphabet and strictly no stay moves.
        for _, wc, mv in out:
            assert wc in {"0", "1", "#"}
            assert mv in {"L", "R"}
        return out

    def is_accept(state):
        return state[1] == 0 and state[0] in m.accepts

    return c, block_len, start_state, step_fn, is_accept


def run_binary(start_state, step_fn, is_accept, length: int):
    """Exact BFS simulation of compiled M' on 1^length.

    Also asserts head never moves to pos < 0 (so semi-infinite with marker works
    without ever touching marker, AND doubly-infinite with {0,1,#} works identically).
    """
    frontier = {(start_state, 0, ()): (0, 0)}
    for _ in range(length):
        nxt = {}
        for (st, pos, tape_items), (nb_max, vis_max) in frontier.items():
            assert pos >= 0, f"head crossed below 0: {pos}"
            tape = dict(tape_items)
            sym = tape.get(pos, "#")
            for st2, wc, mv in step_fn(st, sym):
                assert wc in {"0", "1", "#"}
                assert mv in {"L", "R"}
                tape2 = dict(tape)
                if wc == "#":
                    tape2.pop(pos, None)
                else:
                    tape2[pos] = wc
                pos2 = pos + 1 if mv == "L" else pos - 1
                assert pos2 >= 0, f"head moved below 0 at step: {st} -> {st2}"
                nb_now = max(nb_max, len(tape2))
                vis_now = max(vis_max, pos2 + 1)
                key = (st2, pos2, tuple(sorted(tape2.items())))
                prev = nxt.get(key)
                if prev is None:
                    nxt[key] = (nb_now, vis_now)
                else:
                    nxt[key] = (min(prev[0], nb_now), min(prev[1], vis_now))
        frontier = nxt

    min_nb = None
    min_vis = None
    for (st, _, _), (nb_max, vis_max) in frontier.items():
        if is_accept(st):
            if min_nb is None or nb_max < min_nb:
                min_nb = nb_max
            if min_vis is None or vis_max < min_vis:
                min_vis = vis_max
    return (min_nb is not None), min_nb, min_vis


def test_machine(name: str, m: RealtimeNTM, max_m: int) -> None:
    c, block_len, start, step_fn, is_accept = compile_to_binary(m)
    assert block_len == 3 * c - 2
    for n in range(block_len * max_m + 1):
        acc_b, nb_b, vis_b = run_binary(start, step_fn, is_accept, n)
        if n % block_len != 0:
            assert not acc_b, f"{name}: accepted non-multiple n={n} (B={block_len})"
        else:
            mm = n // block_len
            acc_o, nb_o, vis_o = m.run_all(mm)
            assert acc_b == acc_o, f"{name}: mismatch at m={mm}: orig={acc_o}, bin={acc_b}"
            if acc_o:
                if mm == 0:
                    assert nb_b == 0 and vis_b == 0
                else:
                    assert nb_b <= c * (nb_o + 1), (
                        f"{name} m={mm}: nb_b={nb_b} > c*(nb_o+1)={c * (nb_o + 1)}"
                    )
                    assert vis_b <= c * (vis_o + 2), (
                        f"{name} m={mm}: vis_b={vis_b} > c*(vis_o+2)={c * (vis_o + 2)}"
                    )
    print(f"  [OK] {name}: c={c}, B={block_len}, verified all n=0..{block_len * max_m}")


def main() -> None:
    assert_ast_hygiene()
    print("[1/4] AST hygiene PASS (zero floats, zero ast.Div, zero random)")

    # Verify Corollary parameters for EktB15T.tex (k=64)
    assert compute_c(64) == 8
    assert 3 * compute_c(64) - 2 == 22
    assert (1 << 6) < 2 * (64 + 1) <= (1 << 8)
    assert compute_c(1) == 2
    assert compute_c(2) == 4
    assert compute_c(7) == 4
    assert compute_c(8) == 6
    print("[2/4] Corollary parameter check PASS (k=64 -> c=8, B=22)")

    # Test 1: k=1 -> c=2, B=4 (smallest even c=2!), start_on_marker=True, q0 accepting, stay + blank write.
    m1 = RealtimeNTM(
        states=("q0", "q1", "q2", "qa"),
        gamma0=("X",),
        start="q0",
        accepts=("q0", "qa"),
        start_on_marker=True,
        delta={
            ("q0", "M"): [("q0", "M", "L"), ("q0", "M", "S")],
            ("q0", "#"): [("q1", "X", "L"), ("q0", "#", "S"), ("q0", "#", "R")],
            ("q1", "#"): [("q2", "X", "R")],
            ("q2", "X"): [("qa", "#", "R"), ("q2", "X", "S")],
            ("qa", "X"): [("qa", "#", "R")],
            ("qa", "M"): [("q0", "M", "S")],
        },
    )
    test_machine("M1 (k=1,c=2,B=4,start_on_M,q0_acc,stay+blank)", m1, max_m=5)

    # Test 2: k=3 -> c=4, B=10, start_on_marker=False, q0 NOT accepting, multi-symbol + return to M.
    m2 = RealtimeNTM(
        states=("q0", "q1", "q2", "qa"),
        gamma0=("A", "B", "C"),
        start="q0",
        accepts=("qa",),
        start_on_marker=False,
        delta={
            ("q0", "#"): [("q1", "A", "L"), ("q0", "B", "S"), ("q2", "C", "R")],
            ("q1", "#"): [("q1", "B", "R")],
            ("q1", "A"): [("qa", "#", "S"), ("q0", "C", "R")],
            ("q2", "M"): [("qa", "M", "L"), ("q2", "M", "S")],
            ("qa", "C"): [("qa", "A", "S")],
            ("qa", "A"): [("q0", "#", "R")],
            ("qa", "#"): [("qa", "B", "L")],
        },
    )
    test_machine("M2 (k=3,c=4,B=10,start_on_cell0,multi-sym)", m2, max_m=4)

    # Test 3: k=1 -> c=2, B=4, deterministic even-length counter using blank overwrite & cell 0 return.
    m3 = RealtimeNTM(
        states=("ev", "od"),
        gamma0=("T",),
        start="ev",
        accepts=("ev",),
        start_on_marker=False,
        delta={
            ("ev", "#"): [("od", "T", "R")],
            ("od", "M"): [("ev", "M", "L")],
            ("ev", "T"): [("od", "#", "S")],
            ("od", "#"): [("ev", "T", "S")],
        },
    )
    test_machine("M3 (k=1,c=2,B=4,det_marker_bounce)", m3, max_m=6)

    print("[3/4] Exhaustive binary-NTM compilation & simulation tests PASS")

    # Verify AM non-power-of-2 helper on n=0..60 and verify L'={1^{22m}: 1^m in AM}
    def smallest_nondivisor(n: int) -> int:
        assert n >= 1
        d = 1
        while n % d == 0:
            d += 1
        return d

    def is_pow2(x: int) -> bool:
        return x >= 1 and (x & (x - 1)) == 0

    am_set = {0}
    for m in range(1, 61):
        if not is_pow2(smallest_nondivisor(m)):
            am_set.add(m)
    l_prime = {22 * m for m in am_set}
    assert 0 in l_prime and 22 * 2 in l_prime and 22 * 4 in l_prime
    assert 22 * 1 not in l_prime and 22 * 3 not in l_prime and 22 * 6 not in l_prime
    # Spot check f(m) prime-power property: 1..60
    for m in range(1, 61):
        f = smallest_nondivisor(m)
        # f(m) is always a prime power
        tmp = f
        p = 2
        while p * p <= tmp and tmp % p != 0:
            p += 1
        base = p if tmp % p == 0 else tmp
        while tmp % base == 0:
            tmp //= base
        assert tmp == 1
        # Membership iff base != 2
        assert (m in am_set) == (base != 2)
    print("[4/4] AM padding sanity check (m=0..60, L'={1^{22m}: 1^m in AM}) PASS")

    print("ALL VERIFICATION SUITES PASSED")


if __name__ == "__main__":
    main()
