"""Build the HARDEST possible adversarial planar monotone DAG for Pure-P_f + Step-2 (x2) + NO-OP collapse:
  - Test a tree/chain of mixed gates of depth L where each gate gets a source from a DIFFERENT face!
  - Specifically: a grid of alternating AND/OR where every cell (r, c) gets a chain of 3 gates
    from a private source inside its face (killed at depth 3 -> still a source after 2 passes of Step 2!).
  - Wait: also test Pure-P_f vs Yang C_f(0)/C_f(1) + same-type merge!
"""

import networkx as nx
import sys
sys.path.insert(0, "targets/ghr95-b17-rlfmis-planar-bipartite/notes")
from test_pure_pf_rounds import run_pure_pf


def build_ladder_adversary(L, prop_steps=2):
    """Build a planar ladder of L levels, 2 columns (0, 1):
      - Level 0: u(0,0) = 1 (face f0), u(0,1) = 0 (face f1)
      - Level r (r >= 1):
          u(r,0) = AND(u(r-1,0), u(r-1,1))  [wait: 0 kills it -> propagate!]
          u(r,1) = OR(u(r-1,0), u(r-1,1))   [1 kills it -> propagate!]
      - Wait: u(0,0)=1 and u(0,1)=0 are on the SAME outer face unless separated by a ring!
      So enclose level 0 inside a ring of level 1..L, where level 1 feeds inward to level 2 ... to L:
      Better: a 2-track ladder inside a planar graph where EVERY level r has a fresh source s(r)
      placed inside the face between (r-1, 0), (r-1, 1), (r, 0), (r, 1), feeding u(r, 0) and u(r, 1)
      with NON-KILLING value — NO, killing value!
      Try a **mixed-AND/OR cascade**:
        m_r = AND(m_{r-1}, b_r) if r odd else OR(m_{r-1}, b_r)
        where b_r = OR(m_{r-1}, c_r) ... wait, b_r gets a constant from face f_r that ONLY kills after
        m_{r-1} is evaluated!
        Specifically:
          s_r (in face f_r) = 1 (if r odd) or 0 (if r even)  [non-killing to m_r, wait:]
          Put m_r = AND(x_r, y_r) where:
            x_r = OR(m_{r-1}, p_r)  with p_r = 0 (from f_r)
            y_r = OR(m_{r-1}, q_r)  with q_r = 0 (from f_{r+1})
          No, Step 2 kills p_r, q_r -> leaves x_r = m_{r-1}, y_r = m_{r-1} -> m_r = m_{r-1} (1 round!).
        Now try **UNSIMPLIFIABLE** mixed chain with **alternating 2-input gates** fed by `d`-step delayed sources:
          Create a **3-color** ring of `W=4` tracks, depth `L`, where:
            track 0 starts with `1` (at r=0)
            track 1 starts with `0` (at r=0)
            track 2 starts with `1` (at r=0)
            track 3 starts with `0` (at r=0)
          At layer r (odd): v(r,c) = AND(v(r-1,c), v(r-1,(c+1)%4))
          At layer r (even): v(r,c) = OR(v(r-1,c), v(r-1,(c+1)%4))
          AND put a **FRESH** `s(r,c)` inside face `(r-1, c)`:
            Wait: if `v(r-1, c)` is `0` and `v(r-1, c+1)` is `1`:
              In `AND(0, 1)`, output is `0` (`v(r, c)` = `0`, `s` = `1`? Still `0` propagates!).
            So set **BOTH** inputs of `AND` to `1` (`1 ∧ 1 = 1`), and **BOTH** inputs of `OR` to `0` (`0 ∨ 0 = 0`)!
              - At layer 1 (`AND`): `v(1,c) = AND(1, 1) = 1`
              - At layer 2 (`OR`): `v(2,c) = OR(1, 1) = 1`
              - No, make `v(0, 0)=1, v(0, 1)=1, v(0, 2)=0, v(0, 3)=0` — and make a **delay gadget** at EVERY face!
    """
    DG = nx.DiGraph()
    gt = {}
    cv = {}
    # Test the "slow wave" planar circuit:
    # A chain of L gates m_0 -> m_1 -> ... -> m_L where m_r = AND(m_{r-1}, z_r),
    # and z_r = OR(m_{r-1}, 1) — wait, z_r = 1 gets killed in Step 2 pass 1!
    # Instead: m_r = AND(a_r, b_r) where a_r = m_{r-1}, b_r = AND(z_r, m_{r-1}) ...
    # Actually just test a **random** k-ring planar circuit where source values are **ALL** 1 for AND, 0 for OR
    # EXCEPT one single "trigger" source s_0 = 0 at ring 0 (so the wave of 0s propagates inward 1 ring per Step-2 pass!)!
    W = 6
    for r in range(L):
        for c in range(W):
            u = (r, c)
            DG.add_node(u)
            gt[u] = "AND" if r % 2 == 0 else "OR"
            if r == 0:
                cv[u] = 0 if (c == 0 and gt[u] == "AND") else (1 if gt[u] == "AND" else 0)
            else:
                DG.add_edge((r - 1, c), u)
                DG.add_edge((r - 1, (c + 1) % W), u)
    # Wait: add a **fake** source in face (r, c) feeding u(r+1, c) with NON-killing value (so face counts stay HUGE!)
    # AND put a SECOND **real** wave using a planar bipartite LFMIS on a concentric grid with ordered rings!
    t = "t"
    DG.add_node(t); gt[t] = "AND"
    for c in range(W):
        DG.add_edge((L - 1, c), t)
    # Add non-killing sources inside faces:
    for r in range(1, L):
        for c in range(W):
            s = ("nk", r, c)
            DG.add_node(s)
            gt[s] = gt[(r, c)]
            cv[s] = 1 if gt[(r, c)] == "AND" else 0
            DG.add_edge(s, (r, c))
    return DG, gt, cv, t


def build_wave_no_source_kill(L, W=6):
    """HARDEST TEST: A wave of 1s and 0s where EVERY face has a `1` feeding an `AND`?
    No — a `1` feeding an `AND` is deleted in Step 2!
    How do you keep a source in `C'` AFTER Step 2 (2x)??
    Put a source `s` at `r = 0` (`s = 0`) feeding `AND` (`g_1 = 0`), feeding `AND` (`g_2 = 0`),
    feeding `AND` (`g_3 = 0`), ... — NO, if `g_1, g_2, g_3` are pure-`f`, Step 1 kills ALL of them!
    So `g_1` must receive from `f_1` (`0`) and `f_2` (`1`) — then `Step 2` pass 1 turns `g_1 = 0`, pass 2 turns `g_2 = 0`!
    Now put a **MIXED** chain `g_0 -> g_1 -> ... -> g_L` where `g_0 = 0` (from `f_0`), `g_1 = AND(g_0, w_1)` (`w_1` = `OR(p_1, q_1)` where `p_1` from `f_1`, `q_1` from `f_2` — Wait: `p_1, q_1` are `0, 1` -> `Step 2` kills `w_1` too!)!
    SO put `w_r = AND(x_r, y_r)` where `x_r = 1` (from `f_{2r}`), `y_r = 1` (from `f_{2r+1}`) -> `Step 2` kills `w_r`!
    WAIT A SECOND!! **TRY** `g_{r} = AND(g_{r-1}, h_{r-1})` AND `h_{r} = OR(g_{r-1}, h_{r-1})` (**A `COMPARATOR` CHAIN!!**)
    where `g_0 = 0` (on `f_0`), `h_0 = 1` (on `f_1`), AND we put a **`1`-input `NO-OP` blocker** `b_r` = `OR(g_r, h_r)`? No, `g_0 = 0, h_0 = 1` gets killed by `Step 2` in Round 1!
    """
    # Build a planar DAG with **k = L** nested **4-vertex diamonds**,
    # where EVERY diamond D_r sits in a DIFFERENT face, and has:
    #   a_r = AND(a_{r-1}, b_{r-1})   (value 0 -> 1? Wait: put value 1 AND 1 -> 1!)
    #   b_r = OR(a_{r-1}, b_{r-1})    (value 0 OR 0 -> 0!)
    # Actually test **4-ring checkerboard** with **NO** interior killing sources:
    DG = nx.DiGraph()
    gt = {}
    cv = {}
    for r in range(L):
        for c in range(W):
            u = (r, c)
            DG.add_node(u)
            gt[u] = "AND" if (r + c) % 2 == 0 else "OR"
            if r == 0:
                cv[u] = 1 if gt[u] == "AND" else 0
            else:
                DG.add_edge((r - 1, c), u)
                DG.add_edge((r - 1, (c + 1) % W), u)
                # Put a 1-edge source s in face (r-1, c) that is **KILLING** to u?
                # No, put a 2-gate chain: s(r,c) [const 1] -> p(r,c) [OR] <- (r-1,c); p(r,c) -> u!
                # Wait: check planarity (inside face (r-1, c) bounded by (r-1,c),(r-1,c+1),(r,c),(r,c+1)):
                #   s -> p -> u, and (r-1,c) -> p is planar!
                p = ("p", r, c)
                s = ("s", r, c)
                DG.add_node(p); DG.add_node(s)
                gt[p] = "AND" if gt[u] == "OR" else "OR"
                gt[s] = gt[p]
                cv[s] = 1 if gt[p] == "AND" else 0  # non-killing to p!
                DG.add_edge(s, p)
                DG.add_edge((r - 1, c), p)
                DG.add_edge(p, u)
    t = "t"
    DG.add_node(t); gt[t] = "OR"
    for c in range(W):
        DG.add_edge((L - 1, c), t)
    assert nx.check_planarity(DG.to_undirected())[0]
    return DG, gt, cv, t


def build_alternating_mixed_diamond(L, W=6):
    """Test **TRUE** multi-round graph (NO killing sources in interior, wait:
    two sources s_A=1, s_B=0 at top, plus **1** interior source in face r that gives
    a **non-trivial** 1-step survival: NO, try **random** non-killing AND killing at every face!)."""
    import random
    rng = random.Random(777 + L)
    DG = nx.DiGraph()
    gt = {}
    cv = {}
    for r in range(L):
        for c in range(W):
            u = (r, c)
            DG.add_node(u)
            gt[u] = "AND" if (r + c) % 2 == 0 else "OR"
            if r == 0:
                cv[u] = rng.randint(0, 1)
            else:
                DG.add_edge((r - 1, c), u)
                DG.add_edge((r - 1, (c + 1) % W), u)
                s = ("s", r, c)
                DG.add_node(s)
                gt[s] = "AND"
                cv[s] = rng.randint(0, 1)
                DG.add_edge(s, u)
    t = "t"
    DG.add_node(t); gt[t] = "OR"
    for c in range(W):
        DG.add_edge((L - 1, c), t)
    assert nx.check_planarity(DG.to_undirected())[0]
    return DG, gt, cv, t


if __name__ == "__main__":
    for L in [10, 20, 40]:
        DG, gt, cv, t = build_ladder_adversary(L)
        r, h = run_pure_pf(DG, gt, cv, t, prop_steps=2, verbose=True)
        print(f"Ladder L={L}: rounds={r}")
    for L in [10, 20, 40]:
        DG, gt, cv, t = build_wave_no_source_kill(L)
        r, h = run_pure_pf(DG, gt, cv, t, prop_steps=2, verbose=True)
        print(f"2-gate-per-face checkerboard L={L}: rounds={r}")
    for L in [10, 20, 40]:
        DG, gt, cv, t = build_alternating_mixed_diamond(L)
        r, h = run_pure_pf(DG, gt, cv, t, prop_steps=2, verbose=True)
        print(f"Random-source checkerboard L={L}: rounds={r}")
