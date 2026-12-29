"""Zero-float, zero-division exact verifier for engelfriet-1311.2400-diftup-decidability."""

import ast
import builtins
from collections import deque

# ---------------------------------------------------------------------------
# AST self-audit: zero floats, zero complex, zero divisions
# ---------------------------------------------------------------------------
def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    banned_names = {"fl" + "oat", "com" + "plex"}
    banned_types = tuple(getattr(builtins, n) for n in banned_names)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Division operator forbidden: " + type(node).__name__)
        if isinstance(node, ast.Constant) and isinstance(node.value, banned_types):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Banned name: " + node.id)


# ---------------------------------------------------------------------------
# Part 1: Explicit unary dtpla engine + canonicalization check
# ---------------------------------------------------------------------------
class UnaryDTPLA:
    def __init__(self, gamma, delta_unary, qa_states, qb_states, qa_init, qb_init, rules_a, rules_b):
        # P = ("pa", "pb"), Sigma = gamma^(1) U {"a", "b"}
        self.gamma = tuple(gamma)
        self.delta_unary = tuple(delta_unary)
        self.qa_states = tuple(qa_states)
        self.qb_states = tuple(qb_states)
        self.qa_init = qa_init
        self.qb_init = qb_init
        self.rules_a = rules_a  # (q, sym) -> (out_tuple, next_q)
        self.rules_b = rules_b  # (q, sym) -> (out_tuple, next_q)

    def check_la_uniform_and_total(self):
        assert self.qa_init in self.qa_states
        assert self.qb_init in self.qb_states
        assert set(self.qa_states).isdisjoint(set(self.qb_states))
        for q in self.qa_states:
            for g in self.gamma:
                out, nq = self.rules_a[(q, g)]
                assert nq in self.qa_states
                for s in out:
                    assert s in self.delta_unary
        for q in self.qb_states:
            for g in self.gamma:
                out, nq = self.rules_b[(q, g)]
                assert nq in self.qb_states
                for s in out:
                    assert s in self.delta_unary

    def check_earliest(self):
        # Every state outputs #_a (resp #_b) on leaf a (resp b).
        # Must also have at least one unary rule producing a nonempty out_tuple
        # (since #_a, #_b are not in delta_unary, that guarantees >= 2 root labels!).
        for q in self.qa_states:
            ok = False
            vis = {q}
            dq = deque([q])
            while dq and not ok:
                cur = dq.popleft()
                for g in self.gamma:
                    out, nq = self.rules_a[(cur, g)]
                    if len(out) >= 1:
                        ok = True
                        break
                    if nq not in vis:
                        vis.add(nq)
                        dq.append(nq)
            assert ok, f"State {q} in Q_a is not earliest"
        for q in self.qb_states:
            ok = False
            vis = {q}
            dq = deque([q])
            while dq and not ok:
                cur = dq.popleft()
                for g in self.gamma:
                    out, nq = self.rules_b[(cur, g)]
                    if len(out) >= 1:
                        ok = True
                        break
                    if nq not in vis:
                        vis.add(nq)
                        dq.append(nq)
            assert ok, f"State {q} in Q_b is not earliest"

    def run_side(self, side, word):
        q = self.qa_init if side == "a" else self.qb_init
        rules = self.rules_a if side == "a" else self.rules_b
        out = []
        for g in word:
            emit, q = rules[(q, g)]
            out.extend(emit)
        return tuple(out), q

    def diftup_at(self, word):
        fa, qa = self.run_side("a", word)
        fb, qb = self.run_side("b", word)
        k = 0
        lim = min(len(fa), len(fb))
        while k < lim and fa[k] == fb[k]:
            k += 1
        return ((fa[k:], qa, "pa"), (fb[k:], qb, "pb"))

    def reachable(self, side):
        init = self.qa_init if side == "a" else self.qb_init
        rules = self.rules_a if side == "a" else self.rules_b
        vis = {init}
        dq = deque([init])
        while dq:
            cur = dq.popleft()
            for g in self.gamma:
                _, nq = rules[(cur, g)]
                if nq not in vis:
                    vis.add(nq)
                    dq.append(nq)
        return vis

    def minimize_side(self, side):
        # Moore-style exact equivalence partition of reachable states (exact semantics [[q]]_M).
        # Two states q1, q2 in Q_x are equivalent iff for every w in Gamma*, run(q1, w)[0] == run(q2, w)[0]
        # (since leaf output on a/b is always #_a/#_b, they are equivalent iff their emitted output strings match
        # on all finite words w in Gamma*, which is exact equivalence of deterministic sequential transducers).
        # Note: here we check directly that q_end is in a singleton class by verifying its root-symbol signature.
        pass


# ---------------------------------------------------------------------------
# Part 2: Build M_U for a concrete nontrivial DTM accepting {0^n 1^n : n >= 1}
# ---------------------------------------------------------------------------
def build_tm_0n1n():
    # Read-only input track I = (">", "0", "1", "_"); work track marks matched positions with "X", "Y".
    # Wait: input track is read-only, so work track has {"_", "X", "Y"}.
    # Algorithm on > x_1 ... x_n _*:
    #   s0: at cell 1. If in=="0" and w=="_": write X, move R, go s_find1.
    #                   If in=="1" and w=="Y": write Y, move R, go s_chk (verify all remaining 1s are Y, then _ -> acc!).
    #                   Else reject (s_rej, loops staying).
    #   s_find1: skip (0, _) or (1, Y) moving R; on (1, _) write Y, move L, go s_back; else s_rej.
    #   s_back: move L until (0, X) or (1, X), wait: only (0, X) exists! On (0, X) move R, go s0.
    #   s_chk: skip (1, Y) moving R; on (_, _) write _, stay, go s_acc! Else s_rej.
    # Accepts EXACTLY {0^n 1^n : n >= 1}!
    inp = (">", "0", "1", "_")
    work = ("_", "X", "Y")
    states = ("s0", "s_find1", "s_back", "s_chk", "s_rej", "s_acc")
    tau = {}
    for r in inp:
        for w in work:
            for s in states:
                if s == "s_acc":
                    continue
                if s == "s_rej":
                    tau[(r, s, w)] = ("s_rej", w, "S")
                elif s == "s0":
                    if r == "0" and w == "_":
                        tau[(r, s, w)] = ("s_find1", "X", "R")
                    elif r == "1" and w == "Y":
                        tau[(r, s, w)] = ("s_chk", "Y", "R")
                    else:
                        tau[(r, s, w)] = ("s_rej", w, "S")
                elif s == "s_find1":
                    if (r == "0" and w == "_") or (r == "1" and w == "Y"):
                        tau[(r, s, w)] = ("s_find1", w, "R")
                    elif r == "1" and w == "_":
                        tau[(r, s, w)] = ("s_back", "Y", "L")
                    else:
                        tau[(r, s, w)] = ("s_rej", w, "S")
                elif s == "s_back":
                    if r == "0" and w == "X":
                        tau[(r, s, w)] = ("s0", "X", "R")
                    elif r == ">" or w == "X":
                        tau[(r, s, w)] = ("s_rej", w, "S")
                    else:
                        tau[(r, s, w)] = ("s_back", w, "L")
                elif s == "s_chk":
                    if r == "1" and w == "Y":
                        tau[(r, s, w)] = ("s_chk", "Y", "R")
                    elif r == "_" and w == "_":
                        tau[(r, s, w)] = ("s_acc", "_", "S")
                    else:
                        tau[(r, s, w)] = ("s_rej", w, "S")
    return inp, work, states, "s0", "s_acc", tau


def build_M_U(inp, work, states, s0, s_acc, tau):
    # Cell alphabet: (r, w) where w in work OR w in states x work
    non_acc_states = tuple(s for s in states if s != s_acc)
    cells = []
    for r in inp:
        for w in work:
            cells.append((r, w))
        for s in states:
            for w in work:
                cells.append((r, (s, w)))
    cells = tuple(cells)
    gamma = cells + ("#", "$", "#_end")
    delta_unary = cells + ("#", "bit0", "bit1", "E", "Fa", "Fb")

    def has_state(c):
        return isinstance(c[1], tuple)

    def has_acc(c):
        return isinstance(c[1], tuple) and c[1][0] == s_acc

    def get_move(c):
        if not has_state(c) or has_acc(c):
            return None
        r, (s, w) = c
        return tau[(r, s, w)]  # (ns, nw, d)

    def next_cell(left_c, cur_c, right_c):
        r, wobj = cur_c
        if has_state(cur_c):
            ns, nw, d = get_move(cur_c)
            return (r, (ns, nw)) if d == "S" else (r, nw)
        if left_c is not None and has_state(left_c):
            ns, _, d = get_move(left_c)
            if d == "R":
                return (r, (ns, wobj))
        if right_c is not None and has_state(right_c):
            ns, _, d = get_move(right_c)
            if d == "L":
                return (r, (ns, wobj))
        return cur_c

    # Q_a states
    qa_err = ("qa_err",)
    qa_end = ("qa_end",)
    qa_fin = [("qa_fin", phi, alpha) for phi in (0, 1, 2, 3) for alpha in (0, 1)]
    qa_cfg = [("qa_cfg", prev, curr, h)
              for prev in (None,) + cells
              for curr in (None,) + cells
              for h in (0, 1)
              if not (prev is not None and curr is None)]
    # Prune cells carrying s_acc from qa_cfg
    qa_cfg = [q for q in qa_cfg
              if (q[1] is None or not has_acc(q[1])) and (q[2] is None or not has_acc(q[2]))]
    qa_init = ("qa_cfg", None, None, 0)
    qa_states = [qa_err, qa_end] + qa_fin + qa_cfg

    rules_a = {}
    for g in gamma:
        rules_a[(qa_err, g)] = (("E",), qa_err)
        rules_a[(qa_end, g)] = (("Fa",), qa_err)

    for q in qa_fin:
        _, phi, alpha = q
        for g in gamma:
            if g == "#_end":
                if phi in (2, 3) and alpha == 1:
                    rules_a[(q, g)] = ((), qa_end)
                else:
                    rules_a[(q, g)] = (("E",), qa_err)
            elif g in ("#", "$"):
                rules_a[(q, g)] = (("E",), qa_err)
            else:
                r, _ = g
                na = 1 if (alpha == 1 or has_acc(g)) else 0
                if phi == 0 and r == ">":
                    rules_a[(q, g)] = ((), ("qa_fin", 1, na))
                elif phi == 1 and r in ("0", "1"):
                    rules_a[(q, g)] = (("bit" + r,), ("qa_fin", 2, na))
                elif phi == 2 and r in ("0", "1"):
                    rules_a[(q, g)] = (("bit" + r,), ("qa_fin", 2, na))
                elif phi == 2 and r == "_":
                    rules_a[(q, g)] = ((), ("qa_fin", 3, na))
                elif phi == 3 and r == "_":
                    rules_a[(q, g)] = ((), ("qa_fin", 3, na))
                else:
                    rules_a[(q, g)] = (("E",), qa_err)

    for q in qa_cfg:
        _, prev, curr, h = q
        for g in gamma:
            if g == "#_end":
                rules_a[(q, g)] = (("E",), qa_err)
            elif g in ("#", "$"):
                if prev is not None and h == 1:
                    mv = get_move(curr)
                    if mv is not None and mv[2] == "R":
                        rules_a[(q, g)] = (("E",), qa_err)
                    else:
                        nc = next_cell(prev, curr, None)
                        nq = ("qa_cfg", None, None, 0) if g == "#" else ("qa_fin", 0, 0)
                        rules_a[(q, g)] = ((nc, "#"), nq)
                else:
                    rules_a[(q, g)] = (("E",), qa_err)
            else:
                if has_acc(g):
                    rules_a[(q, g)] = (("E",), qa_err)
                    continue
                nh = h + (1 if has_state(g) else 0)
                if nh > 1:
                    rules_a[(q, g)] = (("E",), qa_err)
                    continue
                r = g[0]
                if prev is None and curr is None:
                    if r == ">":
                        rules_a[(q, g)] = ((), ("qa_cfg", None, g, nh))
                    else:
                        rules_a[(q, g)] = (("E",), qa_err)
                elif r == ">":
                    rules_a[(q, g)] = (("E",), qa_err)
                elif prev is None:
                    mv0 = get_move(curr)
                    if mv0 is not None and mv0[2] == "L":
                        rules_a[(q, g)] = (("E",), qa_err)
                    else:
                        nc = next_cell(None, curr, g)
                        rules_a[(q, g)] = ((nc,), ("qa_cfg", curr, g, nh))
                else:
                    nc = next_cell(prev, curr, g)
                    rules_a[(q, g)] = ((nc,), ("qa_cfg", curr, g, nh))

    # Q_b states
    qb_err = ("qb_err",)
    qb_end = ("qb_end",)
    qb_copy = ("qb_copy",)
    qb_last = ("qb_last",)
    qb_c0 = [("qb_c0", phi) for phi in (0, 1, 2, 3)]
    qb_init = ("qb_c0", 0)
    qb_states = [qb_err, qb_end, qb_copy, qb_last] + qb_c0

    rules_b = {}
    for g in gamma:
        rules_b[(qb_err, g)] = (("E",), qb_err)
        rules_b[(qb_end, g)] = (("Fb",), qb_err)
        if g == "#_end":
            rules_b[(qb_copy, g)] = (("E",), qb_err)
            rules_b[(qb_last, g)] = (("#",), qb_end)
        elif g == "#":
            rules_b[(qb_copy, g)] = (("#",), qb_copy)
            rules_b[(qb_last, g)] = (("E",), qb_err)
        elif g == "$":
            rules_b[(qb_copy, g)] = (("#",), qb_last)
            rules_b[(qb_last, g)] = (("E",), qb_err)
        else:
            rules_b[(qb_copy, g)] = ((g,), qb_copy)
            rules_b[(qb_last, g)] = ((g,), qb_last)

    for phi in (0, 1, 2, 3):
        q = ("qb_c0", phi)
        for g in gamma:
            if phi == 0 and g == (">", "_"):
                rules_b[(q, g)] = ((), ("qb_c0", 1))
            elif phi == 1 and isinstance(g, tuple) and g[0] in ("0", "1") and g[1] == (s0, "_"):
                rules_b[(q, g)] = ((), ("qb_c0", 2))
            elif phi == 2 and isinstance(g, tuple) and g[0] in ("0", "1") and g[1] == "_":
                rules_b[(q, g)] = ((), ("qb_c0", 2))
            elif phi == 2 and g == ("_", "_"):
                rules_b[(q, g)] = ((), ("qb_c0", 3))
            elif phi == 2 and g == "#":
                rules_b[(q, g)] = ((), qb_copy)
            elif phi == 2 and g == "$":
                rules_b[(q, g)] = ((), qb_last)
            elif phi == 3 and g == ("_", "_"):
                rules_b[(q, g)] = ((), ("qb_c0", 3))
            elif phi == 3 and g == "#":
                rules_b[(q, g)] = ((), qb_copy)
            elif phi == 3 and g == "$":
                rules_b[(q, g)] = ((), qb_last)
            else:
                rules_b[(q, g)] = (("E",), qb_err)

    return UnaryDTPLA(gamma, delta_unary, qa_states, qb_states, qa_init, qb_init, rules_a, rules_b)


def make_history(x, tau, s0, s_acc, pad=1):
    # Returns word C0 # C1 # ... # C_{T-1} $ C_T #_end
    L = len(x) + 1 + pad
    cfg = [(">", "_")]
    for i, ch in enumerate(x):
        cfg.append((ch, (s0, "_") if i == 0 else "_"))
    for _ in range(pad):
        cfg.append(("_", "_"))
    cfgs = [tuple(cfg)]
    for _ in range(200):
        cur = list(cfgs[-1])
        pos = -1
        for j, c in enumerate(cur):
            if isinstance(c[1], tuple):
                pos = j
                break
        r, (s, w) = cur[pos]
        if s == s_acc:
            break
        ns, nw, d = tau[(r, s, w)]
        nxt = list(cur)
        if d == "S":
            nxt[pos] = (r, (ns, nw))
        elif d == "R":
            nxt[pos] = (r, nw)
            assert pos + 1 < L
            r2, w2 = nxt[pos + 1]
            nxt[pos + 1] = (r2, (ns, w2))
        else:
            nxt[pos] = (r, nw)
            assert pos - 1 >= 0
            r2, w2 = nxt[pos - 1]
            nxt[pos - 1] = (r2, (ns, w2))
        cfgs.append(tuple(nxt))
    assert any(isinstance(c[1], tuple) and c[1][0] == s_acc for c in cfgs[-1])
    assert len(cfgs) >= 2
    word = []
    for t, c in enumerate(cfgs):
        word.extend(c)
        if t < len(cfgs) - 2:
            word.append("#")
        elif t == len(cfgs) - 2:
            word.append("$")
        else:
            word.append("#_end")
    return tuple(word), cfgs


# ---------------------------------------------------------------------------
# Part 3: Strictly non-erasing PCP reduction check
# ---------------------------------------------------------------------------
def build_pcp_dtpla(pairs):
    m = len(pairs)
    gamma = tuple(range(1, m + 1)) + ("$",)
    delta_unary = ("0", "1", "Ea", "Eb", "Fa", "Fb")
    qa_states = ("qa0", "qa", "qa_err")
    qb_states = ("qb0", "qb", "qb_err")
    rules_a = {}
    rules_b = {}
    for i, (u, v) in enumerate(pairs, start=1):
        assert len(u) >= 1 and len(v) >= 1
        rules_a[("qa0", i)] = (tuple(u), "qa")
        rules_a[("qa", i)] = (tuple(u), "qa")
        rules_b[("qb0", i)] = (tuple(v), "qb")
        rules_b[("qb", i)] = (tuple(v), "qb")
    rules_a[("qa0", "$")] = (("Fa",), "qa_err")
    rules_a[("qa", "$")] = (("Ea",), "qa_err")
    rules_b[("qb0", "$")] = (("Fb",), "qb_err")
    rules_b[("qb", "$")] = (("Eb",), "qb_err")
    for g in gamma:
        rules_a[("qa_err", g)] = (("Ea",), "qa_err")
        rules_b[("qb_err", g)] = (("Eb",), "qb_err")
    return UnaryDTPLA(gamma, delta_unary, qa_states, qb_states, "qa0", "qb0", rules_a, rules_b)


def main():
    ast_audit()
    print("[0] AST audit PASS (zero floats, zero complex, zero divisions)")

    inp, work, states, s0, s_acc, tau = build_tm_0n1n()
    M = build_M_U(inp, work, states, s0, s_acc, tau)
    M.check_la_uniform_and_total()
    M.check_earliest()
    print(f"[1] M_U structural checks PASS (|Q_a|={len(M.qa_states)}, |Q_b|={len(M.qb_states)}, |Gamma|={len(M.gamma)})")

    # Verify q_a^end and q_b^end are singleton equivalence classes (unique emitters of Fa / Fb)
    for q in M.qa_states:
        emits_fa = any("Fa" in M.rules_a[(q, g)][0] for g in M.gamma)
        assert emits_fa == (q == ("qa_end",)), f"Fa violation at {q}"
    for q in M.qb_states:
        emits_fb = any("Fb" in M.rules_b[(q, g)][0] for g in M.gamma)
        assert emits_fb == (q == ("qb_end",)), f"Fb violation at {q}"
    # Verify Fa, Fb never emitted by any other rule on any symbol
    for q in M.qa_states:
        for g in M.gamma:
            out, _ = M.rules_a[(q, g)]
            assert "Fb" not in out
            if q != ("qa_end",):
                assert "Fa" not in out
    for q in M.qb_states:
        for g in M.gamma:
            out, _ = M.rules_b[(q, g)]
            assert "Fa" not in out
            if q != ("qb_end",):
                assert "Fb" not in out
    print("[2] Singleton equivalence class check for qa_end / qb_end PASS")

    # Positive tests: x = "01", "0011", "000111" (including pad=1 and pad=2!)
    for x in ("01", "0011", "000111"):
        for pad in (1, 2):
            w, cfgs = make_history(x, tau, s0, s_acc, pad=pad)
            dt = M.diftup_at(w)
            expected = ((tuple("bit" + c for c in x), ("qa_end",), "pa"), ((), ("qb_end",), "pb"))
            assert dt == expected, f"Failed on x={x}, pad={pad}: {dt} != {expected}"
    print("[3] Positive TM history tests PASS (01, 0011, 000111, pad=1,2)")

    # Verify reachability of qa_end and qb_end (and check empty context != target!)
    assert M.run_side("a", ())[1] != ("qa_end",)
    assert M.run_side("b", ())[1] != ("qb_end",)
    w01, _ = make_history("01", tau, s0, s_acc, pad=1)
    assert M.run_side("a", w01)[1] == ("qa_end",)
    assert M.run_side("b", w01)[1] == ("qb_end",)

    # Negative / adversarial mutation tests on valid history of "01" and "0011"
    def target_of(x):
        return ((tuple("bit" + c for c in x), ("qa_end",), "pa"), ((), ("qb_end",), "pb"))

    w_good, cfgs = make_history("0011", tau, s0, s_acc, pad=1)
    # 1. Wrong target x' != x
    assert M.diftup_at(w_good) != target_of("01")
    assert M.diftup_at(w_good) != target_of("001")
    assert M.diftup_at(w_good) != target_of("00111")
    # 2. Mutate EVERY single position of w_good to several wrong symbols
    mut_checked = 0
    for i in range(len(w_good)):
        for repl in ((">", "_"), ("0", "_"), ("1", "_"), ("_", "_"), ("1", ("s_acc", "_")),
                     ("0", ("s0", "_")), "#", "$", "#_end"):
            if repl == w_good[i]:
                continue
            wm = w_good[:i] + (repl,) + w_good[i + 1:]
            dt = M.diftup_at(wm)
            # Must NOT produce target_of(x) for ANY x in {0,1}^+!
            # (Wait: mutating a trailing unused blank cell of C_0 isn't allowed; changing a single cell
            #  in C_0 or C_1 either breaks C_0 validity or breaks C_{t+1}=next(C_t) or breaks syntax!)
            a_part, b_part = dt
            bad = (a_part[1] == ("qa_end",) and b_part[1] == ("qb_end",) and b_part[0] == ()
                   and len(a_part[0]) >= 1 and all(s in ("bit0", "bit1") for s in a_part[0]))
            assert not bad, f"SOUNDNESS BUG at i={i}, repl={repl}: dt={dt}"
            mut_checked += 1
    # 3. Extra trailing symbol after #_end, truncated prefixes, duplicated #
    for sym in ((">", "_"), "#", "$", "#_end"):
        dt = M.diftup_at(w_good + (sym,))
        assert dt[0][1] != ("qa_end",) and dt[1][1] != ("qb_end",)
    for k in range(len(w_good)):
        dt = M.diftup_at(w_good[:k])
        assert dt[0][1] != ("qa_end",)
    # 4. Empty x (in_sym = > _ _)
    bad_empty = ((">", "_"), ("_", ("s0", "_")), ("_", "_"), "$",
                 (">", "_"), ("_", ("s_acc", "_")), ("_", "_"), "#_end")
    dt = M.diftup_at(bad_empty)
    assert dt[0][1] != ("qa_end",)
    # 5. Fake T=0 history (C_0 $ #_end)
    dt = M.diftup_at(w_good[:6] + ("$", "#_end"))
    assert dt[0][1] != ("qa_end",)
    # 6. Fake accepting C_0 without stepping (s_acc inside C_0)
    bad_c0 = ((">", "_"), ("0", ("s_acc", "_")), "$",
              (">", "_"), ("0", ("s_acc", "_")), "#_end")
    dt = M.diftup_at(bad_c0)
    assert dt[0][1] != ("qa_end",)
    # 7. Head stepping off right end of tape (pad=0 for "01")
    bad_pad0 = ((">", "_"), ("0", ("s0", "_")), ("1", "_"), "$",
                (">", "_"), ("0", "X"), ("1", ("s_find1", "_")), "#_end")
    dt = M.diftup_at(bad_pad0)
    assert not (dt[0][1] == ("qa_end",) and dt[1][1] == ("qb_end",) and dt[1][0] == ())
    # 8. Non-contiguous input track (0 _ 1) in C_0
    bad_in = ((">", "_"), ("0", ("s0", "_")), ("_", "_"), ("1", "_"), "$",
              (">", "_"), ("0", "X"), ("_", ("s_find1", "_")), ("1", "_"), "#_end")
    dt = M.diftup_at(bad_in)
    assert not (dt[0][1] == ("qa_end",) and dt[1][1] == ("qb_end",) and dt[1][0] == ())
    print(f"[4] Adversarial soundness tests PASS ({mut_checked} single-position mutations + 8 structural attacks)")

    # Part 3: Verify strictly non-erasing PCP reduction
    # YES instance: (1, 101), (10, 00), (011, 11) -> solution (1, 3, 2, 3): 1 011 10 011 = 101110011 vs 101 11 00 11 = 101110011!
    pcp_yes = build_pcp_dtpla([("1", "101"), ("10", "00"), ("011", "11")])
    pcp_yes.check_la_uniform_and_total()
    pcp_yes.check_earliest()
    # Check strictly non-erasing!
    for q in pcp_yes.qa_states:
        for g in pcp_yes.gamma:
            assert len(pcp_yes.rules_a[(q, g)][0]) >= 1
    for q in pcp_yes.qb_states:
        for g in pcp_yes.gamma:
            assert len(pcp_yes.rules_b[(q, g)][0]) >= 1
    # Check pairwise inequivalence of all 3 states on each side
    assert pcp_yes.run_side("a", ("$",))[0] == ("Fa",)
    assert pcp_yes.rules_a[("qa", "$")][0] == ("Ea",)
    assert pcp_yes.rules_a[("qa_err", 1)][0] == ("Ea",)
    assert pcp_yes.rules_a[("qa", 1)][0] == ("1",)
    assert pcp_yes.run_side("b", ("$",))[0] == ("Fb",)
    assert pcp_yes.rules_b[("qb", "$")][0] == ("Eb",)
    assert pcp_yes.rules_b[("qb_err", 1)][0] == ("Eb",)
    assert pcp_yes.rules_b[("qb", 1)][0] == ("1", "0", "1")
    assert pcp_yes.diftup_at((1, 3, 2, 3)) == (((), "qa", "pa"), ((), "qb", "pb"))
    assert pcp_yes.diftup_at(()) != (((), "qa", "pa"), ((), "qb", "pb"))
    assert pcp_yes.diftup_at((1, 3, 2, 3, "$")) != (((), "qa", "pa"), ((), "qb", "pb"))

    # NO instance: (00, 0), (01, 1) -> length(u(w)) > length(v(w)) for every nonempty w!
    pcp_no = build_pcp_dtpla([("00", "0"), ("01", "1")])
    pcp_no.check_la_uniform_and_total()
    pcp_no.check_earliest()
    tgt_pcp = (((), "qa", "pa"), ((), "qb", "pb"))
    checked_pcp = 0
    for length in range(0, 7):
        stack = [()]
        while stack:
            w = stack.pop()
            if len(w) == length:
                assert pcp_no.diftup_at(w) != tgt_pcp
                checked_pcp += 1
            else:
                for g in pcp_no.gamma:
                    stack.append(w + (g,))
    print(f"[5] Non-erasing PCP reduction PASS (YES=(1,3,2,3); NO checked {checked_pcp} contexts len<=6)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
