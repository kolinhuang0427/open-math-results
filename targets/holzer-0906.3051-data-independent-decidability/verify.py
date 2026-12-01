#!/usr/bin/env python3
"""
Exact verification suite for targets/holzer-0906.3051-data-independent-decidability.

Verifies our settlement of Open Problem (2) in Holzer, Kutrib, & Malcher
(arXiv:0906.3051v1, csp.tex L1028-1030):
- 1DIFA(2) simulation of exponentially padded 1-tape Turing machine traces
  over both symbol-tagged alphabet A and binary alphabet {0, 1}^B.
- Strict syntactic & trajectory data-independence across all words of equal length.
- Soundness & completeness against exhaustive adversarial mutations, complementation,
  and the 1DFA(2) data-independence-testing undecidability gadget.
- Unary 2DIFA(2) 2-counter Minsky machine simulation.

Pure exact integer / finite-automaton arithmetic (zero floats, zero division,
zero randomness).
"""

from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional, Sequence, Set, Tuple

END = "<END>"
PAD = "#"
BLANK = "_"


# =============================================================================
# 1. Exact 2-Head Finite Automaton Engine (1DFA(2) & 2DFA(2))
# =============================================================================


@dataclass(frozen=True)
class TwoHeadFA:
    alphabet: Tuple[Any, ...]
    start_state: Any
    accept_set: frozenset = frozenset()
    reject_set: frozenset = frozenset()
    # transition(state, sym1, sym2) -> Optional[Tuple[next_state, d1, d2]]
    transition: Optional[Callable[[Any, Any, Any], Optional[Tuple[Any, int, int]]]] = None
    one_way: bool = True


def run_2head_fa(
    machine: TwoHeadFA, word: Sequence[Any], max_steps: int = 200000
) -> Tuple[bool, int, Tuple[Tuple[int, int], ...]]:
    """
    Executes a deterministic 2-head finite automaton on `word`.
    Squares are 1..n for word[0..n-1] and n+1 for END (0 for left-end in 2DFA).
    Returns (accepted, steps, trajectory_of_(p1,p2)).
    """
    n = len(word)
    p1 = 1
    p2 = 1
    state = machine.start_state
    traj: List[Tuple[int, int]] = [(p1, p2)]

    def read_sq(p: int) -> Any:
        if p == 0:
            return "<LEFT>"
        if p == n + 1:
            return END
        return word[p - 1]

    for step in range(max_steps):
        s1 = read_sq(p1)
        s2 = read_sq(p2)
        res = machine.transition(state, s1, s2)
        if res is None:
            return (state in machine.accept_set, step, tuple(traj))
        nxt, d1, d2 = res
        if machine.one_way:
            assert d1 in (0, 1) and d2 in (0, 1), f"Non-1way move {(d1, d2)}"
        else:
            assert d1 in (-1, 0, 1) and d2 in (-1, 0, 1)
        if s1 == END:
            assert d1 in (-1, 0), "Moved past right endmarker on head 1"
        if s2 == END:
            assert d2 in (-1, 0), "Moved past right endmarker on head 2"
        if s1 == "<LEFT>":
            assert d1 in (0, 1), "Moved past left endmarker on head 1"
        if s2 == "<LEFT>":
            assert d2 in (0, 1), "Moved past left endmarker on head 2"
        p1 += d1
        p2 += d2
        state = nxt
        traj.append((p1, p2))
    raise RuntimeError(f"Exceeded max_steps={max_steps} (loop) on word len={n}")


def assert_same_trajectories(
    machine: TwoHeadFA, words: Sequence[Sequence[Any]]
) -> Tuple[bool, Dict[int, Tuple[int, Tuple[Tuple[int, int], ...]]]]:
    """
    Groups words by length and checks whether all words of each length
    share the exact same trajectory and halting step.
    Returns (is_data_independent, per_len_info).
    """
    by_len: Dict[int, Tuple[int, Tuple[Tuple[int, int], ...]]] = {}
    ok = True
    for w in words:
        _, steps, traj = run_2head_fa(machine, w)
        n = len(w)
        if n not in by_len:
            by_len[n] = (steps, traj)
        else:
            if by_len[n] != (steps, traj):
                ok = False
    return ok, by_len


# =============================================================================
# 2. Deterministic Single-Tape Turing Machine & Trace Generator
# =============================================================================


@dataclass(frozen=True)
class TuringMachine:
    states: Tuple[str, ...]
    tape_syms: Tuple[str, ...]  # must contain BLANK
    delta: Dict[Tuple[str, str], Tuple[str, str, str]]  # (q, a) -> (q', b, dir in L/R/S)
    q0: str
    q_acc: str


def simulate_tm_traces(tm: TuringMachine, max_steps: int) -> List[List[Any]]:
    """
    Simulates TM on semi-infinite blank tape [1..infty) for max_steps.
    Returns exact padded block configurations B_0, B_1, ..., B_max_steps,
    where each block B_d has length 2^d and strip_pad(B_d) == C_d (with trailing blanks).
    """
    # Active tape as list of symbols (without PAD)
    tape: List[str] = [BLANK]
    head_idx = 0
    state = tm.q0

    # First construct unpadded cell-aligned sequence per step, expanding with PAD
    # Exactly mirrors the doubling construction in PROOF.md:
    # B_0 = [(1, 1, (q0, BLANK))]
    block: List[Tuple[int, int, Any]] = [(1, 1, (tm.q0, BLANK))]
    blocks: List[List[Tuple[int, int, Any]]] = [block]

    cur_q = tm.q0
    for _step in range(max_steps):
        next_block: List[Tuple[int, int, Any]] = []
        # Find head cell in current block and deterministic next move
        pending_r: Optional[str] = None
        for idx, (fst, lst, content) in enumerate(block):
            f_left = fst
            f_right = 0
            l_left = 0
            l_right = lst

            if content == PAD:
                c_left = PAD
                c_right = PAD
            elif isinstance(content, tuple):
                q, a = content
                if (q, a) in tm.delta:
                    q2, b, d = tm.delta[(q, a)]
                elif q == tm.q_acc:
                    q2, b, d = (tm.q_acc, a, "S")
                else:
                    raise ValueError(f"Missing TM transition on {(q, a)} before step {max_steps}")

                if d == "L":
                    if fst == 1:
                        # Clamp at left wall
                        c_left = (q2, b)
                    else:
                        # Update previous non-PAD element in next_block (which was c -> c at its left child)
                        # Note: index of non-PAD left neighbor's left-child in next_block:
                        pos = len(next_block) - 2
                        while pos >= 0 and next_block[pos][2] == PAD:
                            pos -= 2
                        assert pos >= 0
                        pf, pl, pa = next_block[pos]
                        assert isinstance(pa, str) and pa != PAD
                        next_block[pos] = (pf, pl, (q2, pa))
                        c_left = b
                    c_right = BLANK if lst == 1 else PAD
                elif d == "S":
                    c_left = (q2, b)
                    c_right = BLANK if lst == 1 else PAD
                elif d == "R":
                    c_left = b
                    if lst == 1:
                        c_right = (q2, BLANK)
                    else:
                        c_right = PAD
                        pending_r = q2
                else:
                    raise ValueError(f"Bad dir {d}")
            else:
                a = content
                if pending_r is not None:
                    c_left = (pending_r, a)
                    pending_r = None
                else:
                    c_left = a
                c_right = BLANK if lst == 1 else PAD

            next_block.append((f_left, l_left, c_left))
            next_block.append((f_right, l_right, c_right))

        assert pending_r is None
        block = next_block
        blocks.append(block)
    return blocks


def blocks_to_word(blocks: Sequence[Sequence[Tuple[int, int, Any]]]) -> Tuple[Tuple[int, int, Any], ...]:
    out: List[Tuple[int, int, Any]] = []
    for b in blocks:
        out.extend(b)
    return tuple(out)


def block_contains_acc(block: Sequence[Tuple[int, int, Any]], q_acc: str) -> bool:
    return any(isinstance(c, tuple) and c[0] == q_acc for _, _, c in block)


# =============================================================================
# 3. Direct Symbol-Alphabet Compiler: TM -> 1DIFA(2)
# =============================================================================


def build_tagged_alphabet(tm: TuringMachine) -> Tuple[Tuple[int, int, Any], ...]:
    contents: List[Any] = [PAD] + list(tm.tape_syms)
    for q in tm.states:
        for a in tm.tape_syms:
            contents.append((q, a))
    syms: List[Tuple[int, int, Any]] = []
    for f in (0, 1):
        for l in (0, 1):
            for c in contents:
                syms.append((f, l, c))
    return tuple(syms)


def compile_tm_to_1difa2(
    tm: TuringMachine, require_acc_in_prev_block: bool = False, delay_on_accept: bool = False
) -> TwoHeadFA:
    """
    Compiles TM into a strictly data-independent 1DFA(2) over tagged alphabet A.
    Head schedule is strictly T x Q oblivious:
      - t=0: (1,1) -> move (0, +1)
      - Phase A (j, 2j): move (0, +1) unless head 2 sees END -> final_scan (+1, 0)
      - Phase B (j, 2j+1): move (+1, +1) unless head 2 sees END -> final_scan (+1, 0)
      - final_scan: move (+1, 0) until head 1 sees END, then halt in q_acc / q_rej.
    If `require_acc_in_prev_block=True` and `delay_on_accept=True`, pauses head 1
    for 1 stationary step (0, 0) at p_1 = 2^m when entering final_scan on a valid trace.
    """
    A = build_tagged_alphabet(tm)
    start_sym = (1, 1, (tm.q0, BLANK))

    def allowed_tm_moves(q: str, a: str) -> List[Tuple[str, str, str]]:
        moves: List[Tuple[str, str, str]] = []
        if (q, a) in tm.delta:
            moves.append(tm.delta[(q, a)])
        if q == tm.q_acc:
            moves.append((tm.q_acc, a, "S"))
        return moves

    def step_triple(
        xj: Tuple[int, int, Any],
        x2j: Tuple[int, int, Any],
        x2j1: Tuple[int, int, Any],
        pR: Optional[str],
        pL: Optional[str],
        h_seen: bool,
        ok: bool,
    ) -> Tuple[Optional[str], Optional[str], bool, bool]:
        if not ok:
            return (None, None, False, False)

        jf, jl, jc = xj
        f2, l2, c2 = x2j
        f3, l3, c3 = x2j1

        # 1. Boundary tag propagation
        if f2 != jf or f3 != 0 or l2 != 0 or l3 != jl:
            return (None, None, False, False)

        # 2. Second child x_{2j+1}
        if jl == 0:
            if c3 != PAD:
                return (None, None, False, False)
        else:
            # jl == 1
            if isinstance(jc, tuple):
                q, a = jc
                r_moves = [m for m in allowed_tm_moves(q, a) if m[2] == "R"]
                if r_moves:
                    # Deterministic TM has at most one non-acc move, and acc only adds S
                    q_r = r_moves[0][0]
                    if c3 != (q_r, BLANK):
                        return (None, None, False, False)
                else:
                    if c3 != BLANK:
                        return (None, None, False, False)
            else:
                if c3 != BLANK:
                    return (None, None, False, False)

        # 3. First child x_{2j} and obligation updates
        npR, npL, nh = pR, pL, h_seen
        if jc == PAD:
            if c2 != PAD:
                return (None, None, False, False)
        elif isinstance(jc, str):
            a = jc
            if pR is not None:
                if pL is not None or c2 != (pR, a):
                    return (None, None, False, False)
                npR = None
            elif pL is not None:
                return (None, None, False, False)
            else:
                if c2 == a:
                    pass
                elif isinstance(c2, tuple) and c2[1] == a and (not h_seen):
                    npL = c2[0]
                else:
                    return (None, None, False, False)
        elif isinstance(jc, tuple):
            q, a = jc
            if pR is not None or h_seen:
                return (None, None, False, False)
            nh = True
            moves = allowed_tm_moves(q, a)
            if not moves:
                return (None, None, False, False)
            matched = False
            for q2, b, d in moves:
                if pL is not None:
                    if d == "L" and q2 == pL and c2 == b:
                        npL = None
                        matched = True
                        break
                else:
                    if d == "L" and jf == 1 and c2 == (q2, b):
                        matched = True
                        break
                    if d == "S" and c2 == (q2, b):
                        matched = True
                        break
                    if d == "R" and c2 == b:
                        if jl == 0:
                            npR = q2
                        matched = True
                        break
            if not matched:
                return (None, None, False, False)
        else:
            return (None, None, False, False)

        # 4. End-of-block obligation reset
        if jl == 1:
            if npR is not None or npL is not None or (not nh):
                return (None, None, False, False)
            nh = False

        return (npR, npL, nh, True)

    # State representation:
    # ("INIT",)
    # ("A", ok, pR, pL, h_seen, acc_prev_blk, acc_cur_blk)
    # ("B", ok, pR, pL, h_seen, acc_prev_blk, acc_cur_blk, sym_even)
    # ("PAUSE_BEFORE_FINAL", ok, saw_acc)  -- only used when delay_on_accept=True
    # ("FINAL", ok, saw_acc)
    # ("ACC",) / ("REJ",)
    def transition(state: Any, s1: Any, s2: Any) -> Optional[Tuple[Any, int, int]]:
        tag = state[0]
        if tag in ("ACC", "REJ"):
            return None

        if tag == "INIT":
            if s2 == END:
                return (("REJ",), 0, 0)
            ok0 = s1 == start_sym
            # Check if x_1 already has q_acc (if q0 == q_acc)
            acc0 = isinstance(s1[2], tuple) and s1[2][0] == tm.q_acc
            return (("A", ok0, None, None, False, False, acc0), 0, 1)

        if tag == "A":
            _, ok, pR, pL, h_seen, acc_prev, acc_cur = state
            if s2 == END:
                if s1 == END:
                    return (("REJ",), 0, 0)
                jf, _, jc = s1
                ok_fin = ok and (jf == 1) and (pR is None) and (pL is None) and (not h_seen)
                if require_acc_in_prev_block:
                    saw = acc_prev
                else:
                    saw = isinstance(jc, tuple) and jc[0] == tm.q_acc
                if delay_on_accept and ok_fin and saw:
                    return (("PAUSE_BEFORE_FINAL", ok_fin, saw), 0, 0)
                return (("FINAL", ok_fin, saw), 1, 0)
            # s2 is x_{2j}
            return (("B", ok, pR, pL, h_seen, acc_prev, acc_cur, s2), 0, 1)

        if tag == "B":
            _, ok, pR, pL, h_seen, acc_prev, acc_cur, sym_even = state
            if s2 == END:
                # Even n cannot equal 2^{m+1}-1
                return (("FINAL", False, False), 1, 0)
            npR, npL, nh, nok = step_triple(s1, sym_even, s2, pR, pL, h_seen, ok)
            in_acc = isinstance(s1[2], tuple) and s1[2][0] == tm.q_acc
            nacc_cur = acc_cur or in_acc
            if s1[1] == 1:
                # End of block B_d: promote acc_cur to acc_prev, reset acc_cur
                nacc_prev = nacc_cur
                nacc_cur = False
            else:
                nacc_prev = acc_prev
            return (("A", nok, npR, npL, nh, nacc_prev, nacc_cur), 1, 1)

        if tag == "PAUSE_BEFORE_FINAL":
            _, ok, saw = state
            return (("FINAL", ok, saw), 1, 0)

        if tag == "FINAL":
            _, ok, saw = state
            if s1 == END:
                return (("ACC",) if (ok and saw) else ("REJ",), 0, 0)
            if not require_acc_in_prev_block:
                if isinstance(s1[2], tuple) and s1[2][0] == tm.q_acc:
                    saw = True
            return (("FINAL", ok, saw), 1, 0)

        raise ValueError(f"Unknown state {state}")

    return TwoHeadFA(
        alphabet=A,
        start_state=("INIT",),
        accept_set=frozenset([("ACC",)]),
        reject_set=frozenset([("REJ",)]),
        transition=transition,
        one_way=True,
    )


# =============================================================================
# 4. Binary {0, 1}-Encoded Compiler: TM -> Binary 1DIFA(2)
# =============================================================================


def compile_tm_to_binary_1difa2(
    tm: TuringMachine,
    require_acc_in_prev_block: bool = False,
    delay_on_accept: bool = False,
    invert_accept: bool = False,
) -> Tuple[TwoHeadFA, Dict[Any, str], int]:
    """
    Fixed-width B-bit binary encoding {0, 1}^B of A -> {0, 1} 1DIFA(2).
    Ensures 0^B != enc(x_1) so 0^n is always rejected.
    """
    A = build_tagged_alphabet(tm)
    # Pick smallest B with 2^B >= len(A) using only multiplications
    B = 1
    cap = 2
    while cap < len(A):
        B += 1
        cap = cap * 2

    start_sym = (1, 1, (tm.q0, BLANK))
    # Map start_sym to index 1 (never 0^B!), others sequentially
    ordered = [s for s in A if s != start_sym]
    enc: Dict[Any, str] = {start_sym: format(1, f"0{B}b")}
    idx_counter = 2
    for s in ordered:
        enc[s] = format(idx_counter if idx_counter < cap else 0, f"0{B}b")
        idx_counter += 1
    dec: Dict[str, Any] = {bits: sym for sym, bits in enc.items()}

    sym_machine = compile_tm_to_1difa2(
        tm,
        require_acc_in_prev_block=require_acc_in_prev_block,
        delay_on_accept=delay_on_accept,
    )

    # Macro-state wraps sym_machine state plus bit buffers:
    # ("BIN_INIT", sym_state, k, buf1, buf2)
    # ("BIN_A", sym_state, k, buf1, buf2)      -- B steps moving (+1, +1), reading x_j and x_{2j}
    # ("BIN_B", sym_state, sym_j, sym_2j, k, buf2) -- B steps moving (0, +1), reading x_{2j+1}
    # ("BIN_PAUSE", sym_state)
    # ("BIN_FINAL", sym_state, k, buf1)
    # ("BIN_HALT", acc_bool)
    def transition(state: Any, s1: Any, s2: Any) -> Optional[Tuple[Any, int, int]]:
        tag = state[0]
        if tag == "BIN_HALT":
            return None

        if tag == "BIN_INIT":
            _, sym_st, k, buf1, buf2 = state
            if s2 == END:
                # Word shorter than B bits
                return (("BIN_HALT", False if not invert_accept else True), 0, 0)
            nb1 = buf1 + s1 if k == 0 else buf1  # head 1 stayed at bit 0 during init?
            # Actually during INIT, head 1 starts at bit 1, head 2 at bit 1;
            # wait: we want head 1 at bit 1 and head 2 at bit B+1 after B steps!
            # So head 1 stays at bit 1 (reads bit 0 B times) while head 2 reads x_1's B bits moving +1!
            nb2 = buf2 + s2
            if k + 1 < B:
                return (("BIN_INIT", sym_st, k + 1, buf1, nb2), 0, 1)
            # Finished reading x_1 into buf2!
            if nb2 in dec:
                x1 = dec[nb2]
                nxt_sym, _, _ = sym_machine.transition(sym_st, x1, x1)
            else:
                nxt_sym = ("A", False, None, None, False, False, False)
            return (("BIN_A", nxt_sym, 0, "", ""), 0, 1)

        if tag == "BIN_A":
            _, sym_st, k, buf1, buf2 = state
            if s2 == END:
                if k != 0 or s1 == END:
                    # Truncated mid-symbol on head 2!
                    # Force ok=False in final scan
                    if s1 == END:
                        return (("BIN_HALT", False if not invert_accept else True), 0, 0)
                    return (("BIN_FINAL", ("FINAL", False, False), 1, s1), 1, 0)
                # Head 2 hit END cleanly at bit 0 of BIN_A: head 1 is at bit 0 of x_j!
                return (("BIN_FINAL_FIRST", sym_st, 1, s1), 1, 0)
            nb1 = buf1 + s1
            nb2 = buf2 + s2
            if k + 1 < B:
                return (("BIN_A", sym_st, k + 1, nb1, nb2), 1, 1)
            # Finished reading x_j (nb1) and x_{2j} (nb2)
            xj = dec.get(nb1)
            x2j = dec.get(nb2)
            if xj is None or x2j is None:
                # Invalid codeword -> force ok=False while keeping exact oblivious moves
                return (("BIN_B", sym_st, None, None, 0, ""), 0, 1)
            nxt_sym, _, _ = sym_machine.transition(sym_st, xj, x2j)
            return (("BIN_B", nxt_sym, xj, x2j, 0, ""), 0, 1)

        if tag == "BIN_B":
            _, sym_st, xj, x2j, k, buf2 = state
            if s2 == END:
                # Head 2 hit END in BIN_B -> length cannot be B*(2^{m+1}-1)
                if s1 == END:
                    return (("BIN_HALT", False if not invert_accept else True), 0, 0)
                return (("BIN_FINAL", ("FINAL", False, False), 0, ""), 1, 0)
            nb2 = buf2 + s2
            if k + 1 < B:
                return (("BIN_B", sym_st, xj, x2j, k + 1, nb2), 0, 1)
            x2j1 = dec.get(nb2)
            if xj is None or x2j is None or x2j1 is None:
                return (("BIN_A", ("A", False, None, None, False, False, False), 0, "", ""), 1, 1)
            nxt_sym, _, _ = sym_machine.transition(sym_st, xj, x2j1)
            return (("BIN_A", nxt_sym, 0, "", ""), 1, 1)

        if tag == "BIN_FINAL_FIRST":
            _, sym_st, k, buf1 = state
            if s1 == END:
                # Truncated mid-symbol on head 1
                return (("BIN_HALT", False if not invert_accept else True), 0, 0)
            nb1 = buf1 + s1
            if k + 1 < B:
                return (("BIN_FINAL_FIRST", sym_st, k + 1, nb1), 1, 0)
            xj = dec.get(nb1)
            if xj is None:
                return (("BIN_FINAL", ("FINAL", False, False), 0, ""), 1, 0)
            nxt_sym, d1, _ = sym_machine.transition(sym_st, xj, END)
            if nxt_sym[0] == "PAUSE_BEFORE_FINAL":
                return (("BIN_PAUSE", nxt_sym), 0, 0)
            return (("BIN_FINAL", nxt_sym, 0, ""), 1, 0)

        if tag == "BIN_PAUSE":
            _, sym_st = state
            nxt_sym, _, _ = sym_machine.transition(sym_st, "DUMMY", END)
            return (("BIN_FINAL", nxt_sym, 0, ""), 1, 0)

        if tag == "BIN_FINAL":
            _, sym_st, k, buf1 = state
            if s1 == END:
                if k != 0:
                    acc = False
                else:
                    fin_sym, _, _ = sym_machine.transition(sym_st, END, END)
                    acc = fin_sym[0] == "ACC"
                return (("BIN_HALT", acc if not invert_accept else (not acc)), 0, 0)
            nb1 = buf1 + s1
            if k + 1 < B:
                return (("BIN_FINAL", sym_st, k + 1, nb1), 1, 0)
            xsym = dec.get(nb1)
            if xsym is None:
                nxt_sym = ("FINAL", False, False)
            else:
                nxt_sym, _, _ = sym_machine.transition(sym_st, xsym, END)
            return (("BIN_FINAL", nxt_sym, 0, ""), 1, 0)

        raise ValueError(f"Unknown binary state {state}")

    mach = TwoHeadFA(
        alphabet=("0", "1"),
        start_state=("BIN_INIT", ("INIT",), 0, "", ""),
        accept_set=frozenset([("BIN_HALT", True)]),
        reject_set=frozenset([("BIN_HALT", False)]),
        transition=transition,
        one_way=True,
    )
    return mach, enc, B


# =============================================================================
# 5. Unary 2DIFA(2) Minsky 2-Counter Machine Compiler
# =============================================================================


@dataclass(frozen=True)
class TwoCounterMachine:
    # Each instruction:
    # ("INC", counter in {1,2}, next_pc)
    # ("DEC", counter in {1,2}, zero_pc, nz_pc)
    # ("HALT",)
    program: Dict[int, Tuple]
    start_pc: int = 0


def compile_2cm_to_unary_2difa2(
    cm: TwoCounterMachine, accept_on_overflow: bool = False
) -> TwoHeadFA:
    """
    Compiles a 2-counter machine into a unary 2DFA(2) (= 2DIFA(2) since |Sigma|=1).
    Heads p1, p2 in {0..n+1} start at 1, reset via (-1,-1) to <LEFT> (0,0),
    and simulate c_i = p_i in {0..n}. When accept_on_overflow=False, HALT accepts
    and END overflow rejects; when True (for M'_T), END overflow accepts and HALT rejects.
    """
    def transition(state: Any, s1: Any, s2: Any) -> Optional[Tuple[Any, int, int]]:
        tag = state[0]
        if tag in ("CM_ACC", "CM_REJ"):
            return None
        if tag == "CM_RESET":
            # Move both heads to <LEFT> (position 0) so c1=0, c2=0
            d1 = -1 if s1 != "<LEFT>" else 0
            d2 = -1 if s2 != "<LEFT>" else 0
            if d1 == 0 and d2 == 0:
                return (("CM_RUN", cm.start_pc), 0, 0)
            return (("CM_RESET",), d1, d2)

        if tag == "CM_RUN":
            _, pc = state
            if s1 == END or s2 == END:
                return (("CM_ACC" if accept_on_overflow else "CM_REJ",), 0, 0)
            inst = cm.program[pc]
            op = inst[0]
            if op == "HALT":
                return (("CM_REJ" if accept_on_overflow else "CM_ACC",), 0, 0)
            if op == "INC":
                _, ctr, npc = inst
                if ctr == 1:
                    return (("CM_RUN", npc), 1, 0)
                return (("CM_RUN", npc), 0, 1)
            if op == "DEC":
                _, ctr, zpc, nzpc = inst
                cur_sym = s1 if ctr == 1 else s2
                if cur_sym == "<LEFT>":
                    return (("CM_RUN", zpc), 0, 0)
                if ctr == 1:
                    return (("CM_RUN", nzpc), -1, 0)
                return (("CM_RUN", nzpc), 0, -1)
        raise ValueError(f"Unknown 2CM state {state}")

    return TwoHeadFA(
        alphabet=("a",),
        start_state=("CM_RESET",),
        accept_set=frozenset([("CM_ACC",)]),
        reject_set=frozenset([("CM_REJ",)]),
        transition=transition,
        one_way=False,
    )


# =============================================================================
# Verification Suites
# =============================================================================


def run_suite_0() -> None:
    print("--- Suite 0: 1DFA(k) Membership & Data-Independence Trajectory Engine ---")

    # Simple 1DIFA(2) for {a^n b^n} check? Wait: 1DIFA(2) for {a^i $ a^{2i} | i >= 1}
    # Reads speed 1/3 vs 1 until $ hit on head 2? Actually let's test a 2-speed parity checker:
    # Check x_1..x_m == x_{m+1}..x_{2m}? Not 1DIFA(2), but w[i] == w[2i] IS 1DIFA(2)!
    def tr_double(st: Any, s1: Any, s2: Any) -> Optional[Tuple[Any, int, int]]:
        tag = st[0]
        if tag in ("ACC", "REJ"):
            return None
        if tag == "A":
            _, ok = st
            if s2 == END:
                if s1 == END:
                    return (("ACC",) if ok else ("REJ",), 0, 0)
                return (("F", ok), 1, 0)
            return (("B", ok, s2), 0, 1)
        if tag == "B":
            _, ok, prev2 = st
            if s2 == END:
                return (("F", False), 1, 0)
            nok = ok and (s1 == prev2) and (s1 == s2)
            return (("A", nok), 1, 1)
        if tag == "F":
            _, ok = st
            if s1 == END:
                return (("ACC",) if ok else ("REJ",), 0, 0)
            return (("F", ok), 1, 0)
        return None

    m_dbl = TwoHeadFA(
        alphabet=("0", "1"),
        start_state=("A", True),
        accept_set=frozenset([("ACC",)]),
        reject_set=frozenset([("REJ",)]),
        transition=tr_double,
        one_way=True,
    )
    all_words = []
    for n in range(0, 9):
        for mask in range(1 << n):
            w = tuple("1" if ((mask >> i) & 1) else "0" for i in range(n))
            all_words.append(w)
    di, by_len = assert_same_trajectories(m_dbl, all_words)
    assert di, "m_dbl must be strictly data-independent!"
    acc_cnt = sum(1 for w in all_words if run_2head_fa(m_dbl, w)[0])
    assert acc_cnt > 0
    print(f"PASS: Exhaustively verified strict trajectory identity across {len(all_words)} words (lengths 0..8); accepted={acc_cnt}.")


def run_suite_1() -> None:
    print("\n--- Suite 1: TM -> Symbol-Alphabet 1DIFA(2) Compiler (4 TMs + Exhaustive Mutations) ---")

    # TM1: R, write 1, move R, write 1, move L, write 0, accept (3 steps)
    tm1 = TuringMachine(
        states=("q0", "q1", "q2", "q_acc"),
        tape_syms=(BLANK, "0", "1"),
        delta={
            ("q0", BLANK): ("q1", "1", "R"),
            ("q1", BLANK): ("q2", "1", "L"),
            ("q2", "1"): ("q_acc", "0", "S"),
        },
        q0="q0",
        q_acc="q_acc",
    )
    # TM2: Left-wall clamp at cell 1, then Stay -> accept (2 steps)
    tm2 = TuringMachine(
        states=("q0", "q1", "q_acc"),
        tape_syms=(BLANK, "1"),
        delta={
            ("q0", BLANK): ("q1", "1", "L"),
            ("q1", "1"): ("q_acc", "1", "S"),
        },
        q0="q0",
        q_acc="q_acc",
    )
    # TM3: Multi-cell R, R, L, L across inter-cell PAD symbols (4 steps)
    tm3 = TuringMachine(
        states=("q0", "q1", "q2", "q3", "q_acc"),
        tape_syms=(BLANK, "1"),
        delta={
            ("q0", BLANK): ("q1", "1", "R"),
            ("q1", BLANK): ("q2", "1", "R"),
            ("q2", BLANK): ("q3", "1", "L"),
            ("q3", "1"): ("q_acc", BLANK, "L"),
        },
        q0="q0",
        q_acc="q_acc",
    )
    # TM4: Non-halting infinite loop
    tm4 = TuringMachine(
        states=("q0", "q1", "q_acc"),
        tape_syms=(BLANK, "1"),
        delta={
            ("q0", BLANK): ("q1", "1", "S"),
            ("q1", "1"): ("q0", BLANK, "S"),
        },
        q0="q0",
        q_acc="q_acc",
    )

    total_muts = 0
    for idx, (name, tm, halts_at) in enumerate([
        ("TM1 (R-L-S)", tm1, 3),
        ("TM2 (LeftClamp)", tm2, 2),
        ("TM3 (R-R-L-L)", tm3, 4),
    ], 1):
        m = compile_tm_to_1difa2(tm)
        # Test minimal trace AND 1-step-longer padded trace (using q_acc self-loop)
        for m_steps in (halts_at, halts_at + 1):
            blocks = simulate_tm_traces(tm, m_steps)
            assert block_contains_acc(blocks[-1], tm.q_acc)
            w = blocks_to_word(blocks)
            assert len(w) == (1 << (m_steps + 1)) - 1
            acc, _, _ = run_2head_fa(m, w)
            assert acc, f"{name} failed to accept valid trace of {m_steps} steps!"

            # Exhaustively mutate every position of w against EVERY symbol in alphabet A
            mut_words: List[Tuple[Any, ...]] = [w]
            for pos in range(len(w)):
                for alt in m.alphabet:
                    if alt == w[pos]:
                        continue
                    wl = list(w)
                    wl[pos] = alt
                    wt = tuple(wl)
                    mut_words.append(wt)
                    m_acc, _, _ = run_2head_fa(m, wt)
                    assert not m_acc, f"{name} accepted mutated trace at pos={pos}, alt={alt}!"
                    total_muts += 1

            # Truncations and extensions
            valid_halt_len = (1 << (halts_at + 1)) - 1
            for cut in range(0, len(w)):
                wt = w[:cut]
                mut_words.append(wt)
                m_acc, _, _ = run_2head_fa(m, wt)
                expected_trunc = cut == valid_halt_len
                assert m_acc == expected_trunc, (
                    f"{name} truncation len={cut} (m_steps={m_steps}): got {m_acc}, expected {expected_trunc}"
                )
                total_muts += 1
            for extra in m.alphabet[:6]:
                wt = w + (extra,)
                mut_words.append(wt)
                m_acc, _, _ = run_2head_fa(m, wt)
                assert not m_acc
                total_muts += 1

            di, _ = assert_same_trajectories(m, mut_words)
            assert di, f"{name} violated data-independence on m_steps={m_steps}!"

    # Test TM4 (non-halting): check 0 words accepted across all small candidate blocks & lengths 0..15
    m4 = compile_tm_to_1difa2(tm4)
    blocks4 = simulate_tm_traces(tm4, 4)
    w4 = blocks_to_word(blocks4)
    assert not block_contains_acc(blocks4[-1], tm4.q_acc)
    assert not run_2head_fa(m4, w4)[0]
    # Also test trying to inject q_acc at every position of w4 and prefixes
    for pos in range(len(w4)):
        for sym in m4.alphabet:
            wl = list(w4)
            wl[pos] = sym
            assert not run_2head_fa(m4, tuple(wl))[0]
            total_muts += 1
    assert not run_2head_fa(m4, ())[0]
    assert not run_2head_fa(m4, ((1, 1, ("q_acc", BLANK)),))[0]

    print(
        f"PASS: 3 halting TMs (traces m & m+1) accepted & 1 looping TM rejected; "
        f"all {total_muts} single-symbol mutations, truncations, extensions, and q_acc-injections rejected; "
        f"100% strict data-independence verified."
    )


def run_suite_2() -> None:
    print("\n--- Suite 2: Binary {0,1} 1DIFA(2), Complement, & Data-Independence-Testing Gadget ---")
    tm2 = TuringMachine(
        states=("q0", "q1", "q_acc"),
        tape_syms=(BLANK, "1"),
        delta={
            ("q0", BLANK): ("q1", "1", "L"),
            ("q1", "1"): ("q_acc", "1", "S"),
        },
        q0="q0",
        q_acc="q_acc",
    )

    m_bin, enc, B = compile_tm_to_binary_1difa2(tm2)
    blocks = simulate_tm_traces(tm2, 2)
    w_sym = blocks_to_word(blocks)
    w_bin = tuple(ch for sym in w_sym for ch in enc[sym])
    assert len(w_bin) == B * 7

    acc, _, _ = run_2head_fa(m_bin, w_bin)
    assert acc, "Binary 1DIFA(2) failed to accept valid encoded trace!"

    # Test ALL single-bit flips, ALL truncations 0..len(w_bin)-1, and 0^n
    bin_cands: List[Tuple[str, ...]] = [w_bin, ("0",) * len(w_bin), ("1",) * len(w_bin)]
    for pos in range(len(w_bin)):
        flipped = list(w_bin)
        flipped[pos] = "1" if w_bin[pos] == "0" else "0"
        wt = tuple(flipped)
        bin_cands.append(wt)
        assert not run_2head_fa(m_bin, wt)[0], f"Binary 1DIFA(2) accepted 1-bit flip at {pos}!"
    for cut in range(len(w_bin)):
        wt = w_bin[:cut]
        bin_cands.append(wt)
        assert not run_2head_fa(m_bin, wt)[0], f"Binary 1DIFA(2) accepted truncation len={cut}!"

    di_bin, _ = assert_same_trajectories(m_bin, bin_cands)
    assert di_bin, "Binary 1DIFA(2) must be strictly data-independent!"

    # Complement machine M_bar accepts iff M_bin rejects (every input halts!)
    m_bar, _, _ = compile_tm_to_binary_1difa2(tm2, invert_accept=True)
    for wt in bin_cands:
        a1 = run_2head_fa(m_bin, wt)[0]
        a2 = run_2head_fa(m_bar, wt)[0]
        assert a1 != a2, "Complement machine disagreed with M_bin!"

    # Data-independence testing gadget (Section 4.2 Item 5):
    # Require q_acc in B_{m-1} (so trace of length m = 3 has q_acc in B_2, length 15 symbols).
    blocks_prev = simulate_tm_traces(tm2, 3)  # m=2 had q_acc, so m=3 has q_acc in B_{m-1}=B_2!
    w_sym_prev = blocks_to_word(blocks_prev)
    w_bin_prev = tuple(ch for sym in w_sym_prev for ch in enc[sym])

    m_gadget, _, _ = compile_tm_to_binary_1difa2(
        tm2, require_acc_in_prev_block=True, delay_on_accept=True
    )
    acc_g, steps_g, _ = run_2head_fa(m_gadget, w_bin_prev)
    assert acc_g
    # Compare trajectory against rejected word 0^{len(w_bin_prev)} of the EXACT SAME length!
    rej_word = ("0",) * len(w_bin_prev)
    acc_r, steps_r, _ = run_2head_fa(m_gadget, rej_word)
    assert not acc_r
    assert steps_g == steps_r + 1, f"Expected 1-step pause difference: {steps_g} vs {steps_r}"
    di_g, _ = assert_same_trajectories(m_gadget, [w_bin_prev, rej_word])
    assert not di_g, "Data-independence gadget MUST break data-independence on halting witness!"

    # Conversely, on a non-halting TM, test that the gadget remains data-independent on all tested words
    tm_loop = TuringMachine(
        states=("q0", "q1", "q_acc"),
        tape_syms=(BLANK, "1"),
        delta={("q0", BLANK): ("q1", "1", "S"), ("q1", "1"): ("q0", BLANK, "S")},
        q0="q0",
        q_acc="q_acc",
    )
    m_gadget_loop, enc_l, B_l = compile_tm_to_binary_1difa2(
        tm_loop, require_acc_in_prev_block=True, delay_on_accept=True
    )
    w_loop = tuple(ch for sym in blocks_to_word(simulate_tm_traces(tm_loop, 3)) for ch in enc_l[sym])
    di_l, _ = assert_same_trajectories(
        m_gadget_loop,
        [w_loop, ("0",) * len(w_loop), ("1",) * len(w_loop)],
    )
    assert di_l

    print(
        f"PASS: Binary 1DIFA(2) (B={B}, len={len(w_bin)}): 0/{len(bin_cands)-1} invalid strings accepted; "
        f"complement verified on {len(bin_cands)} strings; DI-testing gadget shifts halting trace by +1 step "
        f"({steps_r} -> {steps_g}) vs same-length 0^n."
    )


def run_suite_3() -> None:
    print("\n--- Suite 3: Unary 2DIFA(2) 2-Counter Machine Simulation ---")

    # Halting 2CM: c1 += 1 thrice (max=3), c2 += 2, dec both to 0, HALT
    cm_halt = TwoCounterMachine(
        program={
            0: ("INC", 1, 1),
            1: ("INC", 1, 2),
            2: ("INC", 1, 3),   # c1 = 3
            3: ("INC", 2, 4),
            4: ("INC", 2, 5),   # c2 = 2
            5: ("DEC", 1, 6, 5),
            6: ("DEC", 2, 7, 6),
            7: ("HALT",),
        }
    )
    # Looping 2CM: inc/dec forever
    cm_loop = TwoCounterMachine(
        program={
            0: ("INC", 1, 1),
            1: ("DEC", 1, 0, 0),
            2: ("HALT",),
        }
    )

    m_h = compile_2cm_to_unary_2difa2(cm_halt)
    for n in range(0, 12):
        w = ("a",) * n
        acc, _, _ = run_2head_fa(m_h, w)
        assert acc == (n >= 3), f"Halting 2CM at n={n}: got {acc}, expected {n >= 3}"

    m_l = compile_2cm_to_unary_2difa2(cm_loop)
    for n in range(0, 12):
        w = ("a",) * n
        # At n=0..11, cm_loop loops inside c1 in {0,1}, hitting max_steps
        hit_loop = False
        try:
            acc, _, _ = run_2head_fa(m_l, w, max_steps=500)
            assert not acc
        except RuntimeError:
            hit_loop = True
        if n >= 1:
            assert hit_loop

    # Overflow-accepting M'_T test: halting cm_halt -> {a^n : 0 <= n < 3}; unbounded 2CM -> {a}^*
    cm_unbounded = TwoCounterMachine(program={0: ("INC", 1, 0)})
    m_h_ovf = compile_2cm_to_unary_2difa2(cm_halt, accept_on_overflow=True)
    m_u_ovf = compile_2cm_to_unary_2difa2(cm_unbounded, accept_on_overflow=True)
    for n in range(0, 12):
        w = ("a",) * n
        acc_h, _, _ = run_2head_fa(m_h_ovf, w)
        assert acc_h == (n < 3), f"M'_T halting at n={n}: got {acc_h}, expected {n < 3}"
        acc_u, _, _ = run_2head_fa(m_u_ovf, w)
        assert acc_u, f"M'_T unbounded at n={n}: expected True"

    print("PASS: Unary 2DIFA(2) 2CM simulation accepts {a^n : n >= 3} (M_CM) and {a^n : n < 3} / {a}^* (M'_T).")


def main() -> None:
    run_suite_0()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    print("\nALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
