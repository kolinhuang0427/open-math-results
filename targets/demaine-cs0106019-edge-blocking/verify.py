"""Exact zero-float verification suite for EXPTIME-completeness of Edge Blocking.

Verifies every component of the proof in PROOF.md:
  1. Graph hygiene & structural invariants (Lemma 1):
       - simple loopless directed graph, E_L cap E_R = empty,
       - max out-degree <= 4,
       - exact out-neighborhood constraints on V_life, V_dead, V_mem, V_ctrl.
  2. Token-count invariant & four-regime partition (Lemmas 2 & 3):
       - checks EVERY reachable configuration in every tested instance,
       - confirms Right has 0 legal moves in Plugged-Life,
       - confirms Left has >= 1 legal move in every reachable state when S >= 2,
       - confirms every reachable Dead-Control and Absorbed-Control state (S >= 2)
         has exact retrograde outcome 'D' (for both turns).
  3. Cross-check of reachable-graph retrograde solver against the full C(n, k)
     retrograde solver on small instances (exact state-by-state agreement).
  4. Completeness & Soundness of ABRM -> Edge Blocking (Lemmas 4 & 5):
       - targeted adversarial anti-cheat tests (2-bit unauthorized flip attempts,
         pre-satisfied SET1/SET0, cyclic 2-bit counter, alternating cyclic game),
       - 200 randomized cyclic well-formed ABRMs (S in {2, 3}), checking exact
         outcome 'W' iff ABRM accepts and 'D' iff ABRM rejects.
  5. Second-Player Win corollary (color-swapped + init_L gadget):
       - verifies exact outcome 'L' (Right wins) iff ABRM accepts and 'D' iff
         ABRM rejects across targeted + 50 randomized ABRMs.
  6. End-to-end Alternating Turing Machine (ATM) -> ABRM -> Edge Blocking:
       - concrete multi-symbol (Gamma = {0, 1, '_'}, k = 2 bits/cell) single-tape
         ATMs with existential/universal branching, head movement, tape writes,
         and cycles; compares exact ATM least-fixed-point acceptance against both
         First-Player and Second-Player Edge Blocking retrograde outcomes.

Strict exact arithmetic only: zero float(), zero true division '/'.
"""

from __future__ import annotations

from collections import deque
import itertools
import random
from typing import Any


# ---------------------------------------------------------------------------
# 1. Exact Retrograde Solvers for Edge Blocking
# ---------------------------------------------------------------------------


def solve_edge_blocking_full(
    n: int,
    eL: set[tuple[int, int]],
    eR: set[tuple[int, int]],
    k: int,
) -> dict[tuple[int, int], str]:
    """Exhaustive retrograde W/L/D solver over ALL C(n, k) * 2 states.
    State encoding: (bitmask, turn_bit) with turn_bit 0 = Left, 1 = Right.
    """
    adjL: list[list[int]] = [[] for _ in range(n)]
    adjR: list[list[int]] = [[] for _ in range(n)]
    for u, v in eL:
        adjL[u].append(v)
    for u, v in eR:
        adjR[u].append(v)

    states: list[tuple[int, int]] = []
    for comb in itertools.combinations(range(n), k):
        mask = 0
        for u in comb:
            mask |= 1 << u
        states.append((mask, 0))
        states.append((mask, 1))

    succ: dict[tuple[int, int], list[tuple[int, int]]] = {}
    pred: dict[tuple[int, int], list[tuple[int, int]]] = {st: [] for st in states}

    for st in states:
        mask, t = st
        adj = adjL if t == 0 else adjR
        nt = 1 - t
        moves: list[tuple[int, int]] = []
        m = mask
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            m ^= lsb
            for v in adj[u]:
                if not ((mask >> v) & 1):
                    nmask = (mask ^ (1 << u)) | (1 << v)
                    nst = (nmask, nt)
                    moves.append(nst)
                    pred[nst].append(st)
        succ[st] = moves

    outcome: dict[tuple[int, int], str] = {}
    rem: dict[tuple[int, int], int] = {st: len(succ[st]) for st in states}
    q: deque[tuple[int, int]] = deque()
    for st in states:
        if rem[st] == 0:
            outcome[st] = "L"
            q.append(st)
    while q:
        st = q.popleft()
        out = outcome[st]
        for p in pred[st]:
            if p in outcome:
                continue
            if out == "L":
                outcome[p] = "W"
                q.append(p)
            else:
                rem[p] -= 1
                if rem[p] == 0:
                    outcome[p] = "L"
                    q.append(p)
    for st in states:
        if st not in outcome:
            outcome[st] = "D"
    return outcome


def solve_edge_blocking_reachable(
    n: int,
    eL: set[tuple[int, int]],
    eR: set[tuple[int, int]],
    init_S: frozenset[int],
    init_turn: int = 0,
) -> tuple[str, dict[tuple[int, int], str], dict[tuple[int, int], list[tuple[int, int]]]]:
    """Exact retrograde W/L/D solver on the full reachable configuration graph
    from (init_S, init_turn). Returns (outcome_at_init, outcome_map, succ_map).
    """
    adjL: list[list[int]] = [[] for _ in range(n)]
    adjR: list[list[int]] = [[] for _ in range(n)]
    for u, v in eL:
        adjL[u].append(v)
    for u, v in eR:
        adjR[u].append(v)

    init_mask = 0
    for u in init_S:
        init_mask |= 1 << u
    start_st = (init_mask, init_turn)

    visited: set[tuple[int, int]] = {start_st}
    order: deque[tuple[int, int]] = deque([start_st])
    succ: dict[tuple[int, int], list[tuple[int, int]]] = {}
    pred: dict[tuple[int, int], list[tuple[int, int]]] = {start_st: []}

    while order:
        st = order.popleft()
        mask, t = st
        adj = adjL if t == 0 else adjR
        nt = 1 - t
        moves: list[tuple[int, int]] = []
        m = mask
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            m ^= lsb
            for v in adj[u]:
                if not ((mask >> v) & 1):
                    nmask = (mask ^ (1 << u)) | (1 << v)
                    nst = (nmask, nt)
                    moves.append(nst)
                    if nst not in visited:
                        visited.add(nst)
                        pred[nst] = []
                        order.append(nst)
                    pred[nst].append(st)
        succ[st] = moves

    outcome: dict[tuple[int, int], str] = {}
    rem: dict[tuple[int, int], int] = {st: len(succ[st]) for st in visited}
    q: deque[tuple[int, int]] = deque()
    for st in visited:
        if rem[st] == 0:
            outcome[st] = "L"
            q.append(st)
    while q:
        st = q.popleft()
        out = outcome[st]
        for p in pred[st]:
            if p in outcome:
                continue
            if out == "L":
                outcome[p] = "W"
                q.append(p)
            else:
                rem[p] -= 1
                if rem[p] == 0:
                    outcome[p] = "L"
                    q.append(p)
    for st in visited:
        if st not in outcome:
            outcome[st] = "D"

    return outcome[start_st], outcome, succ


# ---------------------------------------------------------------------------
# 2. Well-Formed ABRM Model, Compiler, and Exact Solver
# ---------------------------------------------------------------------------


def compile_abrm(
    num_bits: int,
    high_level_prog: dict[str, tuple[Any, ...]],
    start: str,
) -> tuple[dict[str, tuple[Any, ...]], str]:
    """Compile high-level ABRM ops (ACCEPT, REJECT, EXISTS, FORALL, BRANCH,
    FLIP, SET0, SET1) into a well-formed primitive ABRM."""
    prog: dict[str, tuple[Any, ...]] = {}
    for q, instr in high_level_prog.items():
        op = instr[0]
        if op in ("ACCEPT", "REJECT", "EXISTS", "FORALL", "BRANCH"):
            prog[q] = instr
        elif op == "FLIP":
            _, i, nxt = instr
            q01 = f"{q}__f01"
            q10 = f"{q}__f10"
            prog[q] = ("BRANCH", i, q01, q10)
            prog[q01] = ("FLIP01", i, nxt)
            prog[q10] = ("FLIP10", i, nxt)
        elif op == "SET1":
            _, i, nxt = instr
            q01 = f"{q}__s1"
            prog[q] = ("BRANCH", i, q01, nxt)
            prog[q01] = ("FLIP01", i, nxt)
        elif op == "SET0":
            _, i, nxt = instr
            q10 = f"{q}__s0"
            prog[q] = ("BRANCH", i, nxt, q10)
            prog[q10] = ("FLIP10", i, nxt)
        else:
            raise ValueError(f"Unknown high-level op: {op}")
    assert_well_formed_abrm(num_bits, prog, start)
    return prog, start


def assert_well_formed_abrm(
    num_bits: int,
    prog: dict[str, tuple[Any, ...]],
    start: str,
) -> None:
    """Verify syntactic well-formedness (precondition guard property)."""
    assert num_bits >= 1
    assert start in prog
    assert prog[start][0] not in ("FLIP01", "FLIP10")
    for q, instr in prog.items():
        op = instr[0]
        if op in ("ACCEPT", "REJECT"):
            continue
        elif op in ("EXISTS", "FORALL"):
            _, qa, qb = instr
            assert qa in prog and qb in prog
            assert prog[qa][0] not in ("FLIP01", "FLIP10")
            assert prog[qb][0] not in ("FLIP01", "FLIP10")
        elif op == "BRANCH":
            _, i, qa, qb = instr
            assert 0 <= i < num_bits
            assert qa in prog and qb in prog
            if prog[qa][0] == "FLIP01":
                assert prog[qa][1] == i
            else:
                assert prog[qa][0] != "FLIP10"
            if prog[qb][0] == "FLIP10":
                assert prog[qb][1] == i
            else:
                assert prog[qb][0] != "FLIP01"
        elif op in ("FLIP01", "FLIP10"):
            _, i, qn = instr
            assert 0 <= i < num_bits
            assert qn in prog
            assert prog[qn][0] not in ("FLIP01", "FLIP10")
        else:
            raise ValueError(f"Unknown primitive op: {op}")


def solve_abrm_left_wins(
    num_bits: int,
    prog: dict[str, tuple[Any, ...]],
    start: str,
    init_bits: tuple[int, ...],
) -> bool:
    """Exact least-fixed-point acceptance solver for a well-formed ABRM."""
    assert len(init_bits) == num_bits
    all_states: list[tuple[str, tuple[int, ...]]] = []
    for q in prog:
        for mask in range(1 << num_bits):
            bits = tuple((mask >> i) & 1 for i in range(num_bits))
            all_states.append((q, bits))

    succ: dict[tuple[str, tuple[int, ...]], list[tuple[str, tuple[int, ...]]]] = {}
    pred: dict[tuple[str, tuple[int, ...]], list[tuple[str, tuple[int, ...]]]] = {
        st: [] for st in all_states
    }
    is_forall: dict[tuple[str, tuple[int, ...]], bool] = {}

    for q, bits in all_states:
        instr = prog[q]
        op = instr[0]
        nxt_list: list[tuple[str, tuple[int, ...]]] = []
        fa = False
        if op == "ACCEPT":
            pass
        elif op == "REJECT":
            fa = True
        elif op == "EXISTS":
            _, qa, qb = instr
            nxt_list = [(qa, bits), (qb, bits)]
        elif op == "FORALL":
            _, qa, qb = instr
            nxt_list = [(qa, bits), (qb, bits)]
            fa = True
        elif op == "BRANCH":
            _, i, qa, qb = instr
            nxt_list = [(qa if bits[i] == 0 else qb, bits)]
        elif op == "FLIP01":
            _, i, qn = instr
            nb = list(bits)
            nb[i] = 1
            nxt_list = [(qn, tuple(nb))]
        elif op == "FLIP10":
            _, i, qn = instr
            nb = list(bits)
            nb[i] = 0
            nxt_list = [(qn, tuple(nb))]
        uniq_nxt = list(dict.fromkeys(nxt_list))
        succ[(q, bits)] = uniq_nxt
        is_forall[(q, bits)] = fa
        for ns in uniq_nxt:
            pred[ns].append((q, bits))

    win: set[tuple[str, tuple[int, ...]]] = set()
    rem: dict[tuple[str, tuple[int, ...]], int] = {}
    q_bfs: deque[tuple[str, tuple[int, ...]]] = deque()

    for st in all_states:
        q, _ = st
        if prog[q][0] == "ACCEPT":
            win.add(st)
            q_bfs.append(st)
        elif is_forall[st]:
            rem[st] = -1 if prog[q][0] == "REJECT" else len(succ[st])
        else:
            rem[st] = 1

    while q_bfs:
        st = q_bfs.popleft()
        for p in pred[st]:
            if p in win or rem[p] < 0:
                continue
            rem[p] -= 1
            if rem[p] == 0:
                win.add(p)
                q_bfs.append(p)

    return (start, init_bits) in win


# ---------------------------------------------------------------------------
# 3. Reductions: ABRM -> Edge Blocking (First-Player & Second-Player)
# ---------------------------------------------------------------------------


def reduce_abrm_to_edge_blocking(
    num_bits: int,
    prog: dict[str, tuple[Any, ...]],
    start: str,
    init_bits: tuple[int, ...],
) -> tuple[
    list[str],
    dict[str, int],
    set[tuple[int, int]],
    set[tuple[int, int]],
    frozenset[int],
    dict[str, set[int]],
]:
    """Construct G_M = (V, E_L disjoint E_R) and S_0 per PROOF.md §3."""
    assert_well_formed_abrm(num_bits, prog, start)
    v2id: dict[str, int] = {}
    id2v: list[str] = []

    def vid(name: str) -> int:
        if name not in v2id:
            v2id[name] = len(id2v)
            id2v.append(name)
        return v2id[name]

    eL: set[tuple[int, int]] = set()
    eR: set[tuple[int, int]] = set()

    def addL(u: str, v: str) -> None:
        a, b = vid(u), vid(v)
        assert a != b, f"Self-loop L: {u}"
        eL.add((a, b))

    def addR(u: str, v: str) -> None:
        a, b = vid(u), vid(v)
        assert a != b, f"Self-loop R: {u}"
        eR.add((a, b))

    # Global V_life and V_dead
    addR("life_1", "life_2")
    addR("life_2", "life_1")
    vid("dead")
    v_life = {vid("life_1"), vid("life_2")}
    v_dead = {vid("dead")}

    # Memory cells V_mem
    v_mem: set[int] = set()
    for i in range(num_bits):
        addL(f"z_{i}", f"o_{i}")
        addL(f"o_{i}", f"z_{i}")
        v_mem.add(vid(f"z_{i}"))
        v_mem.add(vid(f"o_{i}"))

    def entry(q: str) -> str:
        return f"q:{q}"

    v_ctrl_L: set[int] = set()
    v_ctrl_R: set[int] = set()

    for q, instr in prog.items():
        op = instr[0]
        eq = entry(q)
        v_ctrl_L.add(vid(eq))
        if op == "ACCEPT":
            addL(eq, "life_1")
            addL(eq, "life_2")
            addR(eq, "dead")
        elif op == "REJECT":
            addR(eq, "dead")
        elif op == "EXISTS":
            _, qa, qb = instr
            m0 = f"q:{q}:ex0"
            m1 = f"q:{q}:ex1"
            v_ctrl_R.update({vid(m0), vid(m1)})
            addR(eq, "dead")
            addL(eq, m0)
            addL(eq, m1)
            addL(m0, "life_1")
            addL(m0, "life_2")
            addR(m0, entry(qa))
            addL(m1, "life_1")
            addL(m1, "life_2")
            addR(m1, entry(qb))
        elif op == "FORALL":
            _, qa, qb = instr
            mid = f"q:{q}:fa"
            v_ctrl_R.add(vid(mid))
            addR(eq, "dead")
            addL(eq, mid)
            addL(mid, "life_1")
            addL(mid, "life_2")
            addR(mid, entry(qa))
            addR(mid, entry(qb))
        elif op == "BRANCH":
            _, i, qa, qb = instr
            c0 = f"q:{q}:c0"
            c1 = f"q:{q}:c1"
            v_ctrl_R.update({vid(c0), vid(c1)})
            addR(eq, "dead")
            addL(eq, c0)
            addL(eq, c1)
            addL(c0, "life_1")
            addL(c0, "life_2")
            addR(c0, f"z_{i}")
            addR(c0, entry(qa))
            addL(c1, "life_1")
            addL(c1, "life_2")
            addR(c1, f"o_{i}")
            addR(c1, entry(qb))
        elif op == "FLIP01":
            _, i, qn = instr
            ds = f"q:{q}:d"
            fp = f"q:{q}:fp"
            v_ctrl_L.add(vid(ds))
            v_ctrl_R.add(vid(fp))
            addL(eq, fp)
            addR(eq, ds)
            addL(ds, fp)
            addR(ds, "dead")
            addL(fp, "life_1")
            addL(fp, "life_2")
            addR(fp, f"o_{i}")
            addR(fp, entry(qn))
        elif op == "FLIP10":
            _, i, qn = instr
            ds = f"q:{q}:d"
            fp = f"q:{q}:fp"
            v_ctrl_L.add(vid(ds))
            v_ctrl_R.add(vid(fp))
            addL(eq, fp)
            addR(eq, ds)
            addL(ds, fp)
            addR(ds, "dead")
            addL(fp, "life_1")
            addL(fp, "life_2")
            addR(fp, f"z_{i}")
            addR(fp, entry(qn))
        else:
            raise ValueError(op)

    # Lemma 1 checks: disjointness, looplessness, max out-degree <= 4
    assert eL.isdisjoint(eR), "E_L and E_R must be disjoint!"
    for u, v in eL | eR:
        assert u != v, "Self-loop detected!"
    out_deg = [0] * len(id2v)
    for u, _ in eL | eR:
        out_deg[u] += 1
    assert max(out_deg) <= 4, f"Max out-degree {max(out_deg)} > 4!"

    # Check exact partition and out-neighborhood hygiene
    v_ctrl = v_ctrl_L | v_ctrl_R
    assert v_ctrl_L.isdisjoint(v_ctrl_R)
    assert len(v_life) + len(v_dead) + len(v_mem) + len(v_ctrl) == len(id2v)
    for u, v in eL | eR:
        if u not in v_ctrl:
            assert v not in v_ctrl, "Edge enters V_ctrl from outside!"
        if u in v_life:
            assert v in v_life and (u, v) in eR
        if u in v_dead:
            raise AssertionError("Outgoing edge from dead!")
        if u in v_mem:
            assert v in v_mem and (u, v) in eL

    init_tokens: set[int] = {vid("life_1"), vid(entry(start))}
    for i, b in enumerate(init_bits):
        init_tokens.add(vid(f"o_{i}" if b == 1 else f"z_{i}"))
    assert len(init_tokens) == num_bits + 2

    parts = {
        "life": v_life,
        "dead": v_dead,
        "mem": v_mem,
        "ctrl": v_ctrl,
        "ctrl_L": v_ctrl_L,
        "ctrl_R": v_ctrl_R,
    }
    return id2v, v2id, eL, eR, frozenset(init_tokens), parts


def reduce_abrm_to_second_player_win(
    num_bits: int,
    prog: dict[str, tuple[Any, ...]],
    start: str,
    init_bits: tuple[int, ...],
) -> tuple[list[str], set[tuple[int, int]], set[tuple[int, int]], frozenset[int]]:
    """Color-swapped + init_L construction (Corollary in PROOF.md §5):
    Left moves first; Right wins ('L' for Left) iff ABRM accepts, else Draw ('D')
    when num_bits >= 2."""
    id2v, v2id, eL, eR, S0, _ = reduce_abrm_to_edge_blocking(
        num_bits, prog, start, init_bits
    )
    # Swap E_L <-> E_R
    eL2 = set(eR)
    eR2 = set(eL)
    init_id = len(id2v)
    id2v = list(id2v) + ["init_L"]
    q0_id = v2id[f"q:{start}"]
    l1_id = v2id["life_1"]
    l2_id = v2id["life_2"]

    eL2.add((init_id, q0_id))
    eR2.add((init_id, l1_id))
    eR2.add((init_id, l2_id))

    assert eL2.isdisjoint(eR2)
    out_deg = [0] * len(id2v)
    for u, v in eL2 | eR2:
        assert u != v
        out_deg[u] += 1
    assert max(out_deg) <= 4

    S0_new = (set(S0) - {q0_id}) | {init_id}
    return id2v, eL2, eR2, frozenset(S0_new)


def verify_regimes_and_lemmas(
    num_bits: int,
    v2id: dict[str, int],
    parts: dict[str, set[int]],
    outcome: dict[tuple[int, int], str],
    succ: dict[tuple[int, int], list[tuple[int, int]]],
) -> dict[str, int]:
    """Exhaustively check Lemmas 2 & 3 on EVERY reachable configuration."""
    life_mask = 0
    for u in parts["life"]:
        life_mask |= 1 << u
    dead_mask = 0
    for u in parts["dead"]:
        dead_mask |= 1 << u
    ctrl_mask = 0
    for u in parts["ctrl"]:
        ctrl_mask |= 1 << u
    cell_masks = [
        (1 << v2id[f"z_{i}"]) | (1 << v2id[f"o_{i}"]) for i in range(num_bits)
    ]

    counts = {"active": 0, "plugged": 0, "dead": 0, "absorbed": 0}
    for (mask, turn), out in outcome.items():
        c_life = (mask & life_mask).bit_count()
        c_dead = (mask & dead_mask).bit_count()
        c_ctrl = (mask & ctrl_mask).bit_count()
        c_cells = [(mask & cm).bit_count() for cm in cell_masks]

        # Must be in exactly one of the four regimes (Lemma 2)
        if c_ctrl == 1:
            assert c_life == 1 and c_dead == 0 and all(c == 1 for c in c_cells)
            counts["active"] += 1
        elif c_life == 2:
            assert c_ctrl == 0 and c_dead == 0 and all(c == 1 for c in c_cells)
            counts["plugged"] += 1
            if turn == 1:
                # Right has ZERO legal moves in Plugged-Life
                assert len(succ[(mask, turn)]) == 0
                assert out == "L"
        elif c_dead == 1:
            assert c_ctrl == 0 and c_life == 1 and all(c == 1 for c in c_cells)
            counts["dead"] += 1
            if num_bits >= 2:
                assert out == "D", f"Dead-Control must be D, got {out}"
            else:
                # For num_bits == 1, still not a Left win
                assert (out == "D") if turn == 0 else (out in ("W", "D"))
        else:
            assert c_ctrl == 0 and c_life == 1 and c_dead == 0
            assert sum(1 for c in c_cells if c == 2) == 1
            assert sum(1 for c in c_cells if c == 1) == num_bits - 1
            counts["absorbed"] += 1
            if num_bits >= 2:
                assert out == "D", f"Absorbed-Control (S>=2) must be D, got {out}"

        # When S >= 2, Left ALWAYS has >= 1 legal move in every reachable state
        if num_bits >= 2 and turn == 0:
            assert len(succ[(mask, turn)]) >= 1
            assert out in ("W", "D")

    return counts


# ---------------------------------------------------------------------------
# 4. End-to-End Single-Tape ATM -> Well-Formed ABRM Compiler & Exact Solver
# ---------------------------------------------------------------------------


def solve_atm_accepts(
    states: dict[str, str],  # q -> 'E' | 'A' | 'ACC' | 'REJ'
    alphabet: list[str],
    transitions: dict[tuple[str, str], list[tuple[str, str, int]]],
    space: int,
    q_init: str,
    init_tape: tuple[str, ...],
) -> bool:
    """Exact least-fixed-point acceptance solver over reachable configurations
    of a space-bounded single-tape ATM."""
    assert len(init_tape) == space
    start_conf = (q_init, 0, init_tape)
    visited: set[tuple[str, int, tuple[str, ...]]] = {start_conf}
    bfs: deque[tuple[str, int, tuple[str, ...]]] = deque([start_conf])
    succ: dict[tuple[str, int, tuple[str, ...]], list[tuple[str, int, tuple[str, ...]]]] = {}
    pred: dict[tuple[str, int, tuple[str, ...]], list[tuple[str, int, tuple[str, ...]]]] = {
        start_conf: []
    }

    while bfs:
        c = bfs.popleft()
        q, h, tape = c
        kind = states[q]
        nxts: list[tuple[str, int, tuple[str, ...]]] = []
        if kind in ("E", "A"):
            for q2, sym2, delta in transitions.get((q, tape[h]), []):
                h2 = h + delta
                assert 0 <= h2 < space, f"Reachable ATM step out of space bounds: {c} -> {h2}"
                t2 = list(tape)
                t2[h] = sym2
                nxts.append((q2, h2, tuple(t2)))
        uniq = list(dict.fromkeys(nxts))
        succ[c] = uniq
        for nc in uniq:
            if nc not in visited:
                visited.add(nc)
                pred[nc] = []
                bfs.append(nc)
            pred[nc].append(c)

    win: set[tuple[str, int, tuple[str, ...]]] = set()
    rem: dict[tuple[str, int, tuple[str, ...]], int] = {}
    q_bfs: deque[tuple[str, int, tuple[str, ...]]] = deque()

    for c in visited:
        kind = states[c[0]]
        if kind == "ACC" or (kind == "A" and len(succ[c]) == 0):
            win.add(c)
            q_bfs.append(c)
        elif kind == "REJ" or (kind == "E" and len(succ[c]) == 0):
            rem[c] = -1
        elif kind == "A":
            rem[c] = len(succ[c])
        else:
            rem[c] = 1

    while q_bfs:
        c = q_bfs.popleft()
        for p in pred[c]:
            if p in win or rem[p] < 0:
                continue
            rem[p] -= 1
            if rem[p] == 0:
                win.add(p)
                q_bfs.append(p)

    return start_conf in win


def compile_atm_to_abrm(
    states: dict[str, str],
    alphabet: list[str],
    transitions: dict[tuple[str, str], list[tuple[str, str, int]]],
    space: int,
    q_init: str,
    init_tape: tuple[str, ...],
) -> tuple[int, dict[str, tuple[Any, ...]], str, tuple[int, ...]]:
    """Compile a single-tape space-bounded ATM directly into a well-formed ABRM
    following PROOF.md §2 verbatim."""
    assert len(alphabet) >= 2
    k = (len(alphabet) - 1).bit_length()
    enc: dict[str, tuple[int, ...]] = {
        sym: tuple((idx >> r) & 1 for r in range(k)) for idx, sym in enumerate(alphabet)
    }
    dec: dict[tuple[int, ...], str] = {bits: sym for sym, bits in enc.items()}

    num_bits = max(2, k * space)
    init_bits_list = [0] * num_bits
    for h, sym in enumerate(init_tape):
        for r, bit in enumerate(enc[sym]):
            init_bits_list[h * k + r] = bit
    init_bits = tuple(init_bits_list)

    prog: dict[str, tuple[Any, ...]] = {"GLOBAL_ACC": ("ACCEPT",), "GLOBAL_REJ": ("REJECT",)}

    def entry_name(q: str, h: int) -> str:
        return f"E:{q}:{h}"

    for q, kind in states.items():
        for h in range(space):
            en = entry_name(q, h)
            if kind == "ACC":
                prog[en] = ("ACCEPT",)
                continue
            if kind == "REJ":
                prog[en] = ("REJECT",)
                continue

            # Build depth-k binary BRANCH tree reading cell h (bits h*k .. h*k + k - 1)
            def build_read_tree(depth: int, prefix: tuple[int, ...]) -> str:
                if depth == k:
                    if prefix not in dec:
                        return "GLOBAL_REJ"
                    sym = dec[prefix]
                    trans_list = transitions.get((q, sym), [])
                    if not trans_list:
                        return "GLOBAL_REJ" if kind == "E" else "GLOBAL_ACC"
                    # Build write chains for each transition
                    write_entries: list[str] = []
                    for t_idx, (q2, sym2, delta) in enumerate(trans_list):
                        h2 = h + delta
                        if not (0 <= h2 < space):
                            # Unreachable out-of-bounds head move
                            write_entries.append("GLOBAL_REJ")
                            continue
                        target_bits = enc[sym2]
                        nxt_state = entry_name(q2, h2)
                        for r in range(k - 1, -1, -1):
                            wname = f"W:{q}:{h}:{sym}:{t_idx}:{r}"
                            bit_idx = h * k + r
                            if target_bits[r] == 1:
                                fname = f"F01:{q}:{h}:{sym}:{t_idx}:{r}"
                                prog[wname] = ("BRANCH", bit_idx, fname, nxt_state)
                                prog[fname] = ("FLIP01", bit_idx, nxt_state)
                            else:
                                fname = f"F10:{q}:{h}:{sym}:{t_idx}:{r}"
                                prog[wname] = ("BRANCH", bit_idx, nxt_state, fname)
                                prog[fname] = ("FLIP10", bit_idx, nxt_state)
                            nxt_state = wname
                        write_entries.append(nxt_state)

                    # Build binary choice tree of EXISTS / FORALL over write_entries
                    op_choice = "EXISTS" if kind == "E" else "FORALL"
                    layer = write_entries
                    lvl = 0
                    while len(layer) > 1:
                        nxt_layer: list[str] = []
                        for j in range(0, len(layer), 2):
                            if j + 1 < len(layer):
                                cname = f"C:{q}:{h}:{sym}:{lvl}:{j}"
                                prog[cname] = (op_choice, layer[j], layer[j + 1])
                                nxt_layer.append(cname)
                            else:
                                nxt_layer.append(layer[j])
                        layer = nxt_layer
                        lvl += 1
                    return layer[0]

                node_name = (
                    en
                    if depth == 0
                    else f"R:{q}:{h}:{''.join(str(b) for b in prefix)}"
                )
                left_child = build_read_tree(depth + 1, prefix + (0,))
                right_child = build_read_tree(depth + 1, prefix + (1,))
                prog[node_name] = ("BRANCH", h * k + depth, left_child, right_child)
                return node_name

            build_read_tree(0, ())

    start = entry_name(q_init, 0)
    assert_well_formed_abrm(num_bits, prog, start)
    return num_bits, prog, start, init_bits


# ---------------------------------------------------------------------------
# 5. Main Verification Suite
# ---------------------------------------------------------------------------


def run_all_tests() -> None:
    print("=== 1. Full-space vs Reachable-graph Cross-Check ===")
    for name, num_bits, hl, init_bits in [
        ("trivial_acc", 1, {"s": ("ACCEPT",)}, (0,)),
        ("trivial_rej", 1, {"s": ("REJECT",)}, (0,)),
        (
            "branch_0",
            1,
            {"s": ("BRANCH", 0, "r", "a"), "a": ("ACCEPT",), "r": ("REJECT",)},
            (0,),
        ),
        (
            "branch_1",
            1,
            {"s": ("BRANCH", 0, "r", "a"), "a": ("ACCEPT",), "r": ("REJECT",)},
            (1,),
        ),
    ]:
        prog, st = compile_abrm(num_bits, hl, "s")
        abrm_win = solve_abrm_left_wins(num_bits, prog, st, init_bits)
        id2v, v2id, eL, eR, S0, parts = reduce_abrm_to_edge_blocking(
            num_bits, prog, st, init_bits
        )
        full_out = solve_edge_blocking_full(len(id2v), eL, eR, len(S0))
        eb_out, reach_out, succ = solve_edge_blocking_reachable(
            len(id2v), eL, eR, S0, 0
        )
        # Verify state-by-state equality across EVERY reachable state!
        for state_key, val in reach_out.items():
            assert full_out[state_key] == val
        verify_regimes_and_lemmas(num_bits, v2id, parts, reach_out, succ)
        assert (eb_out == "W") == abrm_win
        print(
            f"  [OK] {name}: |V|={len(id2v)} k={len(S0)} full_states={len(full_out)} "
            f"reach={len(reach_out)} ABRM={abrm_win} EB={eb_out}"
        )

    print("=== 2. Adversarial Anti-Cheat & Cyclic ABRM Tests (First + Second Player) ===")
    targeted: list[tuple[str, int, dict[str, tuple[Any, ...]], str, tuple[int, ...]]] = [
        (
            "anticheat_cell1_0_must_draw",
            2,
            {
                "s": ("FLIP", 0, "chk1"),
                "chk1": ("BRANCH", 1, "rej", "acc"),
                "acc": ("ACCEPT",),
                "rej": ("REJECT",),
            },
            "s",
            (0, 0),
        ),
        (
            "anticheat_cell1_1_must_win",
            2,
            {
                "s": ("FLIP", 0, "chk1"),
                "chk1": ("BRANCH", 1, "rej", "acc"),
                "acc": ("ACCEPT",),
                "rej": ("REJECT",),
            },
            "s",
            (0, 1),
        ),
        (
            "pre_satisfied_set1_cell1_0",
            2,
            {
                "s": ("SET1", 0, "chk1"),
                "chk1": ("BRANCH", 1, "rej", "acc"),
                "acc": ("ACCEPT",),
                "rej": ("REJECT",),
            },
            "s",
            (1, 0),
        ),
        (
            "cyclic_2bit_counter_win",
            2,
            {
                "s": ("EXISTS", "inc", "check"),
                "inc": ("BRANCH", 0, "f0_01", "f0_10"),
                "f0_01": ("SET1", 0, "s"),
                "f0_10": ("SET0", 0, "f1"),
                "f1": ("FLIP", 1, "s"),
                "check": ("BRANCH", 0, "rej", "chk1"),
                "chk1": ("BRANCH", 1, "rej", "acc"),
                "acc": ("ACCEPT",),
                "rej": ("REJECT",),
            },
            "s",
            (0, 0),
        ),
        (
            "cyclic_forall_exists_battle_00",
            2,
            {
                "s": ("EXISTS", "f0", "f1"),
                "f0": ("FLIP", 0, "r_turn"),
                "f1": ("FLIP", 1, "r_turn"),
                "r_turn": ("FORALL", "r_keep", "r_flip0"),
                "r_keep": ("BRANCH", 0, "s", "chk1"),
                "r_flip0": ("FLIP", 0, "chk_after_r"),
                "chk_after_r": ("BRANCH", 0, "s", "chk1"),
                "chk1": ("BRANCH", 1, "s", "acc"),
                "acc": ("ACCEPT",),
            },
            "s",
            (0, 0),
        ),
        (
            "cyclic_forall_exists_win_target",
            2,
            {
                "s": ("FORALL", "r_set0", "r_set1"),
                "r_set0": ("SET0", 0, "l_turn"),
                "r_set1": ("SET1", 0, "l_turn"),
                "l_turn": ("EXISTS", "l_noop", "l_flip"),
                "l_noop": ("BRANCH", 0, "rej", "acc"),
                "l_flip": ("FLIP", 0, "l_chk"),
                "l_chk": ("BRANCH", 0, "rej", "acc"),
                "acc": ("ACCEPT",),
                "rej": ("REJECT",),
            },
            "s",
            (0, 0),
        ),
    ]
    for name, num_bits, hl, start, init_bits in targeted:
        prog, st = compile_abrm(num_bits, hl, start)
        abrm_win = solve_abrm_left_wins(num_bits, prog, st, init_bits)
        id2v, v2id, eL, eR, S0, parts = reduce_abrm_to_edge_blocking(
            num_bits, prog, st, init_bits
        )
        eb_out, reach_out, succ = solve_edge_blocking_reachable(
            len(id2v), eL, eR, S0, 0
        )
        reg = verify_regimes_and_lemmas(num_bits, v2id, parts, reach_out, succ)
        assert eb_out == ("W" if abrm_win else "D")

        id2v2, eL2, eR2, S02 = reduce_abrm_to_second_player_win(
            num_bits, prog, st, init_bits
        )
        eb2_out, _, _ = solve_edge_blocking_reachable(len(id2v2), eL2, eR2, S02, 0)
        assert eb2_out == ("L" if abrm_win else "D")
        print(
            f"  [OK] {name}: |V|={len(id2v)} reach={len(reach_out)} "
            f"regimes={reg} ABRM={abrm_win} 1st={eb_out} 2nd={eb2_out}"
        )

    print("=== 3. 200 Randomized Cyclic ABRMs (S in {2, 3}) + 50 Second-Player ===")
    rng = random.Random(19872026)
    wins = 0
    draws = 0
    total_reach_checked = 0
    for trial in range(200):
        num_bits = rng.choice([2, 2, 3])
        num_q = rng.randint(3, 6)
        qnames = [f"q{k}" for k in range(num_q)]
        hl = {"acc": ("ACCEPT",), "rej": ("REJECT",)}
        targets = qnames + ["acc", "rej"]
        for q in qnames:
            op = rng.choice(["EXISTS", "FORALL", "BRANCH", "FLIP", "SET0", "SET1"])
            if op in ("EXISTS", "FORALL"):
                hl[q] = (op, rng.choice(targets), rng.choice(targets))
            elif op == "BRANCH":
                hl[q] = (
                    "BRANCH",
                    rng.randrange(num_bits),
                    rng.choice(targets),
                    rng.choice(targets),
                )
            else:
                hl[q] = (op, rng.randrange(num_bits), rng.choice(targets))
        init_bits = tuple(rng.randrange(2) for _ in range(num_bits))
        prog, st = compile_abrm(num_bits, hl, "q0")
        abrm_win = solve_abrm_left_wins(num_bits, prog, st, init_bits)

        id2v, v2id, eL, eR, S0, parts = reduce_abrm_to_edge_blocking(
            num_bits, prog, st, init_bits
        )
        eb_out, reach_out, succ = solve_edge_blocking_reachable(
            len(id2v), eL, eR, S0, 0
        )
        verify_regimes_and_lemmas(num_bits, v2id, parts, reach_out, succ)
        assert eb_out == ("W" if abrm_win else "D"), f"Mismatch on trial {trial}"
        total_reach_checked += len(reach_out)

        if trial < 50:
            id2v2, eL2, eR2, S02 = reduce_abrm_to_second_player_win(
                num_bits, prog, st, init_bits
            )
            eb2_out, _, _ = solve_edge_blocking_reachable(len(id2v2), eL2, eR2, S02, 0)
            assert eb2_out == ("L" if abrm_win else "D"), f"2nd-player mismatch {trial}"

        if abrm_win:
            wins += 1
        else:
            draws += 1
    print(
        f"  [OK] 200/200 first-player & 50/50 second-player matched "
        f"(wins={wins}, draws={draws}, total_reachable_states_checked={total_reach_checked})"
    )

    print("=== 4. End-to-End Multi-Symbol ATM -> ABRM -> Edge Blocking ===")
    # Concrete single-tape ATM over Gamma = {'0', '1', '_'} (k = 2 bits/cell), space = 2 (S = 4 bits).
    # Language / game on 2-cell tape (c0, c1):
    #   q0 (FORALL, head 0):
    #     if reading '0': branch to (write '1', move R -> q1) OR (write '_', move R -> q1)
    #     if reading '1': branch to (write '1', move R -> q1) OR (stay '1', stay -> q0) [cycle!]
    #     if reading '_': write '0', move R -> q_rej
    #   q1 (EXISTS, head 1):
    #     if reading '0': can write '1', move L -> q2 (check cell 0 != '_'), OR write '1', stay -> q_acc
    #     if reading '1': write '0', move L -> q2
    #     if reading '_': write '_', move L -> q0 [cycle back!]
    #   q2 (EXISTS, head 0):
    #     if reading '1': accept!
    #     if reading '_': write '1', stay -> q2 [can repair '_' to '1' and accept!]
    #     if reading '0': reject!
    atm_states = {"q0": "A", "q1": "E", "q2": "E", "acc": "ACC", "rej": "REJ"}
    alphabet = ["0", "1", "_"]
    atm_trans = {
        ("q0", "0"): [("q1", "1", +1), ("q1", "_", +1)],
        ("q0", "1"): [("q1", "1", +1), ("q0", "1", 0)],
        ("q0", "_"): [("rej", "0", +1)],
        ("q1", "0"): [("q2", "1", -1), ("acc", "1", 0)],
        ("q1", "1"): [("q2", "0", -1)],
        ("q1", "_"): [("q0", "_", -1)],
        ("q2", "1"): [("acc", "1", 0)],
        ("q2", "_"): [("q2", "1", 0)],
        ("q2", "0"): [("rej", "0", 0)],
    }
    atm_tested = 0
    atm_wins = 0
    for c0 in alphabet:
        for c1 in alphabet:
            init_tape = (c0, c1)
            atm_acc = solve_atm_accepts(
                atm_states, alphabet, atm_trans, 2, "q0", init_tape
            )
            num_bits, prog, st, init_bits = compile_atm_to_abrm(
                atm_states, alphabet, atm_trans, 2, "q0", init_tape
            )
            abrm_acc = solve_abrm_left_wins(num_bits, prog, st, init_bits)
            assert atm_acc == abrm_acc, f"ATM vs ABRM mismatch on {init_tape}"

            id2v, v2id, eL, eR, S0, parts = reduce_abrm_to_edge_blocking(
                num_bits, prog, st, init_bits
            )
            eb_out, reach_out, succ = solve_edge_blocking_reachable(
                len(id2v), eL, eR, S0, 0
            )
            verify_regimes_and_lemmas(num_bits, v2id, parts, reach_out, succ)
            assert eb_out == ("W" if atm_acc else "D")

            id2v2, eL2, eR2, S02 = reduce_abrm_to_second_player_win(
                num_bits, prog, st, init_bits
            )
            eb2_out, _, _ = solve_edge_blocking_reachable(len(id2v2), eL2, eR2, S02, 0)
            assert eb2_out == ("L" if atm_acc else "D")
            atm_tested += 1
            if atm_acc:
                atm_wins += 1
    print(
        f"  [OK] {atm_tested}/9 multi-symbol ATM inputs matched end-to-end "
        f"(accept={atm_wins}, reject={atm_tested - atm_wins}, |V|={len(id2v)})"
    )
    print("PASS")


if __name__ == "__main__":
    run_all_tests()
