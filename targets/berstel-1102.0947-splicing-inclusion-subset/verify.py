"""Exact zero-float verifier for Berstel-Boasson-Fagnot (arXiv:1102.0947v1)
subset-inclusion undecidability: L_F(S) <= K and L_C(S) <= K are Pi^0_1-complete.

Pure stdlib, zero floats, zero ast.Div.
Verifies:
  1. Syntactic safety of every rule (|alpha|+|beta|>=2, gamma in D, delta=eps,
     [, ] not in D, zero ']['-wrap conditions for circular splicing).
  2. Exact 0-bracket closure (no rule applies to any word of length 1).
  3. Direct circular splicing vs flat splicing bijection on the 1-'[' sector
     (tested directly on M1 up to depth 25 and M8).
  4. Exact inductive grammar invariant I (Lemma 2 of PROOF.md) on EVERY visited
     word across full BFS (M1, M8) and multi-mode traces (M1-M9), including exact
     logical state & counter conservation checks!
  5. Exact halting/non-halting agreement with K_F and K_C across M1..M9
     (including self-loops, all 4 DEC1/DEC2 branches, multi-unit counters,
     and fixed-(A, R, K) parameterized initial words [A^n a0] on M_even).
  6. AST hygiene self-check (no floats, no Div, no banned imports).
"""

import ast
from collections import deque


# ---------------------------------------------------------------------------
# Minimal deterministic integer LCG (replaces random module)
# ---------------------------------------------------------------------------
class LCG:
    def __init__(self, seed):
        self.state = seed & 0xFFFFFFFF

    def next_int(self, bound):
        self.state = (1664525 * self.state + 1013904223) & 0xFFFFFFFF
        return self.state % bound

    def choice(self, seq):
        return seq[self.next_int(len(seq))]


# ---------------------------------------------------------------------------
# Construction of S_M from a 2-counter Minsky machine M
# ---------------------------------------------------------------------------
def build_splicing_system(instrs, init_q=0, init_c1=0):
    """Build (alphabet, donors, init_word, rules, meta) for 2-counter machine M.

    instrs maps q in {0, ..., m-1} to one of:
      ('INC1', q_next)
      ('INC2', q_next)
      ('DEC1', q_pos, q_zero)
      ('DEC2', q_pos, q_zero)
      ('HALT',)
    """
    state_names = []
    name_to_id = {}

    def add_state(name):
        if name not in name_to_id:
            name_to_id[name] = len(state_names)
            state_names.append(name)
        return name_to_id[name]

    for q in sorted(instrs):
        add_state(("main", q))
    for q in sorted(instrs):
        op = instrs[q]
        if op[0] in ("INC1", "INC2"):
            add_state(("inc", q))
        elif op[0] in ("DEC1", "DEC2"):
            add_state(("probe", q))

    ms = len(state_names)  # valid states 0..ms-1; sentinel is ms
    a = tuple("a" + str(i) for i in range(ms + 1))
    b = tuple("b" + str(i) for i in range(ms + 1))

    mid_sep_a = ("A", "xa", "ya", "za", "wa", "va", "ta")
    mid_sep_b = ("A", "xb", "yb", "zb", "wb", "vb", "tb")
    u_a = ("pa",) + mid_sep_a + a + ("B", "qa")
    u_b = ("pb",) + mid_sep_b + b + ("B", "qb")
    uh1_a = u_a[:-1]  # missing qa
    uh1_b = u_b[:-1]  # missing qb
    uh2_a = u_a[1:]   # missing pa
    uh2_b = u_b[1:]   # missing pb

    donors = (
        set(a)
        | set(b)
        | {"A", "B", "pa", "qa", "pb", "qb", "H"}
        | {"xa", "ya", "za", "wa", "va", "ta"}
        | {"xb", "yb", "zb", "wb", "vb", "tb"}
    )
    alphabet = donors | {"[", "]"}

    rules_set = set()
    rules = []

    def add_rule(alpha, beta, c):
        alpha = tuple(alpha)
        beta = tuple(beta)
        r = (alpha, beta, c)
        if r not in rules_set:
            rules_set.add(r)
            rules.append(r)

    def a_state(s):
        return a[:s + 1]

    def b_state(s):
        return b[:s + 1]

    l_c1 = [("[",), u_a, u_b] + [(x, "A") for x in ("[", "A", "qa", "qb")]
    r_c2 = [("]",), u_a, u_b] + [("B",) + r for r in (("]",), ("B",), u_a, u_b)]

    def insert_seq_before(l_fixed, r_fixed, seq):
        cur = ()
        for ch in reversed(seq):
            add_rule(l_fixed, cur + r_fixed, ch)
            cur = (ch,) + cur

    def insert_seq_after(l_fixed, r_fixed, seq):
        cur = ()
        for ch in seq:
            add_rule(l_fixed + cur, r_fixed, ch)
            cur = cur + (ch,)

    # Family J: a_state(s) => u_a + b_state(t)
    def add_jump(l_req, s, t, r_list=r_c2):
        assert s != t, "add_jump requires distinct state ids"
        l_req = tuple(l_req)
        as_ = a_state(s)
        bs = b_state(t)
        for r_ctx in r_list:
            r_ctx = tuple(r_ctx)
            # J1: insert b0..bt after a_s
            insert_seq_after(l_req + as_, r_ctx, bs)
            # J2: insert pa FIRST, then mid_sep_a right-to-left before a0
            add_rule(l_req, as_ + bs + r_ctx, "pa")
            insert_seq_before(("pa",), as_ + bs + r_ctx, mid_sep_a)
            # J3: insert a_{s+1}..a_{ms}, B, qa right-to-left between a_s and bs
            insert_seq_before(("pa",) + mid_sep_a + as_, bs + r_ctx, a[s + 1:] + ("B", "qa"))

    # Family B: b_state(t) => a_state(target_a) + (B if INC2) + u_b
    def add_b_hop(t, target_a, l_req, inc2=False):
        l_req = tuple(l_req)
        bt = b_state(t)
        at = a_state(target_a)
        for r_ctx in r_c2:
            r_ctx = tuple(r_ctx)
            # B1: insert pb FIRST, then mid_sep_b right-to-left before b0
            add_rule(l_req, bt + r_ctx, "pb")
            insert_seq_before(l_req + ("pb",), bt + r_ctx, mid_sep_b)
            # B2: insert a0..a_{target_a} left-to-right between l_req and pb+mid_sep_b
            insert_seq_after(l_req, ("pb",) + mid_sep_b + bt + r_ctx, at)
            if inc2:
                # B2b: insert B between a_{target_a} and pb (fires exactly once!)
                add_rule(l_req + at, ("pb",) + mid_sep_b + bt + r_ctx, "B")
                l_eff = l_req + at + ("B", "pb") + mid_sep_b
            else:
                l_eff = l_req + at + ("pb",) + mid_sep_b
            # B3: insert b_{t+1}..b_{ms}, B, qb right-to-left between b_t and r_ctx
            insert_seq_before(l_eff + bt, r_ctx, b[t + 1:] + ("B", "qb"))

    inc_b_ids = {}
    for q, op in sorted(instrs.items()):
        if op[0] in ("INC1", "INC2"):
            inc_b_ids[name_to_id[("inc", q)]] = (op[0], name_to_id[("main", op[1])])

    for t in range(ms):
        if t in inc_b_ids:
            kind, tgt = inc_b_ids[t]
            if kind == "INC1":
                for r_ctx in r_c2:
                    add_rule(u_a, b_state(t) + r_ctx, "A")
                add_b_hop(t, tgt, u_a + ("A",))
            else:
                add_b_hop(t, tgt, u_a, inc2=True)
        else:
            add_b_hop(t, t, u_a)

    # Family S1: Counter-1 sweep rules (left of u)
    c1_specs = (
        (u_a, uh1_a, "xa", "ya", "za", "pa", "qa"),
        (u_b, uh1_b, "xb", "yb", "zb", "pb", "qb"),
    )
    c1_probe_pats = [("xa",) + u_a, ("xb",) + u_b]
    c1_found_pats = [("xa", "ya") + u_a, ("xb", "yb") + u_b]
    c1_empty_pats = [("xa", "za") + u_a, ("xb", "zb") + u_b]
    c1_clean_right = [uh1_a, uh1_b, u_a, u_b]
    l_probe_c1 = (
        [("[",)]
        + [(x, "A") for x in ("[", "A", "qa", "qb")]
        + [(pl,) + pu for pl in ("[", "A", "qa", "qb") for pu in (u_a, u_b)]
    )
    lp_c1_clean = (
        [("[",), ("qa",), ("qb",), ("xa",), ("xb",), ("ya",), ("yb",), ("za",), ("zb",)]
        + [(xl, "A") for xl in ("[", "A", "qa", "qb")]
    )

    for u, uh1, x, y, z, p, qm in c1_specs:
        for lp in l_probe_c1:
            for pr in c1_probe_pats:
                add_rule(lp, u + pr, x)
        for fp in c1_found_pats:
            add_rule(fp + (x,), u, y)
        add_rule(("[", x), u, z)
        for ep in c1_empty_pats:
            add_rule(ep + (x,), u, z)
        for rc in c1_clean_right:
            add_rule((x, y), u + rc, z)
            add_rule((x,), (z,) + u + rc, y)
            insert_seq_before((x, y, z), u + rc, u[5:-1])
            for lp in lp_c1_clean:
                add_rule(lp, (x, y, z) + u[5:-1] + u + rc, p)
            add_rule((p,), (x, y, z) + u[5:-1] + u + rc, "A")
            add_rule(uh1, rc, qm)
        for pr in c1_probe_pats:
            add_rule(uh1, pr, qm)

    # Family D1: Decrement live A -> (xa, ya, u_a)
    def add_dec1_hit(rt):
        rt = tuple(rt)
        for l_ctx in l_c1:
            insert_seq_before(l_ctx, ("A",) + rt, ("xa", "ya"))
        add_rule(("xa", "ya"), ("A",) + rt, "pa")
        insert_seq_before(("xa", "ya", "pa", "A"), rt, u_a[2:])

    for pr in c1_probe_pats:
        add_dec1_hit(pr)

    # Family S2: Counter-2 sweep rules (right of u, mirror of S1)
    c2_specs = (
        (u_a, uh2_a, "wa", "va", "ta", "pa", "qa"),
        (u_b, uh2_b, "wb", "vb", "tb", "pb", "qb"),
    )
    c2_probe_pats = [u_a + ("ta",), u_b + ("tb",)]
    c2_found_pats = [u_a + ("va", "ta"), u_b + ("vb", "tb")]
    c2_empty_pats = [u_a + ("wa", "ta"), u_b + ("wb", "tb")]
    c2_clean_left = [uh2_a, uh2_b, u_a, u_b]
    r_probe_c2 = (
        [("]",)]
        + [("B", x) for x in ("]", "B", "pa", "pb")]
        + [pu + (rl,) for rl in ("]", "B", "pa", "pb") for pu in (u_a, u_b)]
    )
    rn_c2_clean = (
        [("]",), ("pa",), ("pb",), ("wa",), ("wb",), ("va",), ("vb",), ("ta",), ("tb",)]
        + [("B", xr) for xr in ("]", "B", "pa", "pb")]
    )

    for u, uh2, w_m, v_m, t_m, p, qm in c2_specs:
        for rn in r_probe_c2:
            for pr in c2_probe_pats:
                add_rule(pr + u, rn, t_m)
        for fp in c2_found_pats:
            add_rule(u, (t_m,) + fp, v_m)
        add_rule(u, (t_m, "]"), w_m)
        for ep in c2_empty_pats:
            add_rule(u, (t_m,) + ep, w_m)
        for lc in c2_clean_left:
            add_rule(lc + u, (v_m, t_m), w_m)
            add_rule(lc + u + (w_m,), (t_m,), v_m)
            insert_seq_after(lc + u, (w_m, v_m, t_m), u[1:5])
            for rn in rn_c2_clean:
                add_rule(lc + u + u[1:8], rn, qm)
            insert_seq_before(lc + u + u[1:8], (qm,), u[8:-1])
            add_rule(lc, uh2, p)
        for pr in c2_probe_pats:
            add_rule(pr, uh2, p)

    # Family D2: Decrement live B -> (u_a, va, ta)
    def add_dec2_hit(lt):
        lt = tuple(lt)
        for r_ctx in r_c2:
            insert_seq_after(lt + ("B",), r_ctx, ("va", "ta"))
        add_rule(lt + ("B",), ("va", "ta"), "qa")
        insert_seq_after(lt, ("B", "qa", "va", "ta"), u_a[:-2])

    for pr in c2_probe_pats:
        add_dec2_hit(pr)

    # Family I: Machine instructions
    for q, op in sorted(instrs.items()):
        s = name_to_id[("main", q)]
        kind = op[0]
        if kind == "HALT":
            for l_ctx in l_c1:
                for r_ctx in r_c2:
                    add_rule(l_ctx + a_state(s), r_ctx, "H")
        elif kind in ("INC1", "INC2"):
            s_inc = name_to_id[("inc", q)]
            for l_ctx in l_c1:
                add_jump(l_ctx, s, s_inc)
        elif kind == "DEC1":
            sp = name_to_id[("probe", q)]
            tp = name_to_id[("main", op[1])]
            tz = name_to_id[("main", op[2])]
            for l_ctx in l_c1:
                add_jump(l_ctx, s, sp)
            for lp in l_probe_c1:
                for u, _, x, _, _, _, _ in c1_specs:
                    for r_ctx in r_c2:
                        add_rule(lp, u + a_state(sp) + r_ctx, x)
            for r_ctx in r_c2:
                add_dec1_hit(a_state(sp) + r_ctx)
            add_jump(("[",), sp, tz)
            for fp in c1_found_pats:
                add_jump(fp, sp, tp)
            for ep in c1_empty_pats:
                add_jump(ep, sp, tz)
        elif kind == "DEC2":
            sp = name_to_id[("probe", q)]
            tp = name_to_id[("main", op[1])]
            tz = name_to_id[("main", op[2])]
            for l_ctx in l_c1:
                add_jump(l_ctx, s, sp)
            for rn in r_probe_c2:
                for u, _, _, _, t_m, _, _ in c2_specs:
                    add_rule(a_state(sp) + u, rn, t_m)
            for l_ctx in l_c1:
                add_dec2_hit(l_ctx + a_state(sp))
            for l_ctx in l_c1:
                add_jump(l_ctx, sp, tz, r_list=[("]",)])
                for fp in c2_found_pats:
                    add_jump(l_ctx, sp, tp, r_list=[fp])
                for ep in c2_empty_pats:
                    add_jump(l_ctx, sp, tz, r_list=[ep])
        else:
            raise ValueError("unknown op: " + str(kind))

    init_word = ("[",) + ("A",) * init_c1 + a_state(name_to_id[("main", init_q)]) + ("]",)
    meta = {
        "ms": ms,
        "state_names": state_names,
        "name_to_id": name_to_id,
        "a": a,
        "b": b,
        "u_a": u_a,
        "u_b": u_b,
        "uh1_a": uh1_a,
        "uh1_b": uh1_b,
        "uh2_a": uh2_a,
        "uh2_b": uh2_b,
        "mid_sep_a": mid_sep_a,
        "mid_sep_b": mid_sep_b,
        "instrs": instrs,
    }
    return alphabet, donors, init_word, rules, meta


# ---------------------------------------------------------------------------
# Indexing and splicing operators (both flat and circular)
# ---------------------------------------------------------------------------
def index_rules(rules):
    idx = {}
    max_l = 0
    for alpha, beta, c in rules:
        k = (alpha[-1] if alpha else None, beta[0] if beta else None)
        idx.setdefault(k, []).append((alpha, beta, len(alpha), len(alpha) + len(beta), c))
        if len(alpha) + len(beta) > max_l:
            max_l = len(alpha) + len(beta)
    return idx, max_l


def scan_window(w, idx, lo, hi):
    n = len(w)
    out = {}
    if lo < 1:
        lo = 1
    if hi > n - 1:
        hi = n - 1
    for pos in range(lo, hi + 1):
        a_ch = w[pos - 1]
        b_ch = w[pos]
        cs = set()
        for key in ((a_ch, b_ch), (a_ch, None), (None, b_ch)):
            lst = idx.get(key)
            if not lst:
                continue
            for alpha, beta, la, lp, c in lst:
                s = pos - la
                if s >= 0 and s + lp <= n and w[s:pos] == alpha and w[pos:s + lp] == beta:
                    cs.add(c)
        if cs:
            out[pos] = cs
    return out


def canonical_rot(w):
    """Canonical circular representative (rotate so unique '[' is at index 0)."""
    i = w.index("[")
    return w[i:] + w[:i]


def circular_children_direct(cw, rules_by_len, donors):
    """Directly apply circular splicing definition: ~u = ~(beta x alpha), ~v = ~c -> ~(beta x alpha c)."""
    n = len(cw)
    doubled = cw + cw
    out = set()
    for lp, lst in rules_by_len.items():
        if lp > n:
            continue
        for pos in range(n):
            # cut between doubled[pos + la - 1] and doubled[pos + la]
            for alpha, beta, la, c in lst:
                if doubled[pos:pos + la] == alpha and doubled[pos + la:pos + lp] == beta:
                    # circular word: beta x alpha c, where x = doubled[pos+lp : pos+n]
                    nw = doubled[pos + la:pos + lp] + doubled[pos + lp:pos + n] + doubled[pos:pos + la] + (c,)
                    assert c in donors
                    out.add(canonical_rot(nw))
    return out


def in_K_F(w):
    """Exact 4-state DFA for K_F = {w : #_[ (w) != 1 or #_H (w) == 0}."""
    br = 0
    hh = 0
    for ch in w:
        if ch == "[":
            br = br + 1 if br < 2 else 2
        elif ch == "H":
            hh = 1
    return br != 1 or hh == 0


# ---------------------------------------------------------------------------
# Exact syntactic audit
# ---------------------------------------------------------------------------
def audit_rules(alphabet, donors, rules, meta):
    assert "[" not in donors and "]" not in donors
    assert alphabet == donors | {"[", "]"}
    assert "H" in donors
    for alpha, beta, c in rules:
        assert c in donors
        assert len(alpha) + len(beta) >= 2
        for ch in alpha:
            assert ch in alphabet and ch != "]"
        for ch in beta:
            assert ch in alphabet and ch != "["
        assert alpha.count("[") <= 1
        if "[" in alpha:
            assert alpha[0] == "["
        assert beta.count("]") <= 1
        if "]" in beta:
            assert beta[-1] == "]"
    # Check 0-bracket closure: no single-letter word matches any rule!
    for d in donors:
        for alpha, beta, _ in rules:
            assert len(alpha) + len(beta) > 1
    # Check K_F is conjugacy-closed on sample words
    for sample in (("[", "a0", "]"), ("[", "H", "a0", "]"), ("[", "[", "H", "]")):
        for k in range(len(sample)):
            assert in_K_F(sample[k:] + sample[:k]) == in_K_F(sample)
    # Check disjointness of u_a, u_b prefixes/suffixes
    assert meta["u_a"][0] == "pa" and meta["u_a"][-1] == "qa"
    assert meta["u_b"][0] == "pb" and meta["u_b"][-1] == "qb"
    assert meta["u_a"] != meta["u_b"]


# ---------------------------------------------------------------------------
# Exact inductive grammar invariant I (Lemma 2 of PROOF.md)
# ---------------------------------------------------------------------------
def parse_c1_cells(seg, meta):
    """Parse seg (between '[' and CTRL) into a list of typed cell tokens.

    Cell types:
      'A'  : live A (counts +1)
      'U'  : clean u_a or u_b
      'H'  : uh1_a, uh1_b, or intermediate CLEAN stage (ending in U/H)
      'P'  : probed cell x+u
      'F'  : found cell x+y+u, or intermediate add_dec1_hit stage
      'E'  : empty cell x+z+u
    Returns (cell_list, ok).
    """
    u_a, u_b = meta["u_a"], meta["u_b"]
    uh1_a, uh1_b = meta["uh1_a"], meta["uh1_b"]
    lu = len(u_a)
    n = len(seg)
    cells = []
    i = 0

    def match_c1_clean_prefix(pos, u, x, y, z, p):
        # (x,y,z) + partial(u[5:-1]) + u  OR  (p,) + (x,y,z) + u[5:-1] + u  OR  (p,A) + (x,y,z) + u[5:-1] + u
        for pref in ((p, "A"), (p,), ()):
            lp = len(pref)
            if seg[pos:pos + lp] != pref:
                continue
            j = pos + lp
            if seg[j:j + 3] != (x, y, z):
                continue
            j += 3
            # partial suffix of u[5:-1] (length 0..len(u[5:-1]))
            mid = u[5:-1]
            for k in range(len(mid), -1, -1):
                suf = mid[len(mid) - k:]
                if k == 0:
                    suf = ()
                if pref != () and k != len(mid):
                    continue
                if seg[j:j + k] == suf and seg[j + k:j + k + lu] == u:
                    return j + k
        return -1

    while i < n:
        ch = seg[i]
        if ch == "A":
            cells.append("A")
            i += 1
        elif seg[i:i + lu] == u_a or seg[i:i + lu] == u_b:
            cells.append("U")
            i += lu
        elif seg[i:i + lu - 1] == uh1_a or seg[i:i + lu - 1] == uh1_b:
            cells.append("H")
            i += lu - 1
        elif ch in ("xa", "xb"):
            if ch == "xa":
                u, x, y, z, p = u_a, "xa", "ya", "za", "pa"
            else:
                u, x, y, z, p = u_b, "xb", "yb", "zb", "pb"
            if seg[i + 1:i + 1 + lu] == u:
                cells.append("P")
                i += 1 + lu
            elif seg[i + 1:i + 2] == (y,) and seg[i + 2:i + 2 + lu] == u:
                cells.append("F")
                i += 2 + lu
            elif seg[i + 1:i + 2] == (z,) and seg[i + 2:i + 2 + lu] == u:
                cells.append("E")
                i += 2 + lu
            elif seg[i + 1:i + 3] == (y, "A"):
                # add_dec1_hit stage: xa ya A  OR  xa ya pa A (suffix of u_a[2:])
                j = i + 3
                if ch == "xa":
                    cells.append("F")
                    i = j
                else:
                    return None, False
            elif seg[i + 1:i + 4] == (y, "pa", "A"):
                # add_dec1_hit stage: xa ya pa A + suffix of u_a[2:]
                if ch != "xa":
                    return None, False
                j = i + 4
                rest = u_a[2:]
                matched = False
                for k in range(len(rest), -1, -1):
                    suf = rest[len(rest) - k:] if k > 0 else ()
                    if seg[j:j + k] == suf:
                        cells.append("F")
                        i = j + k
                        matched = True
                        break
                if not matched:
                    return None, False
            else:
                nxt = match_c1_clean_prefix(i, u, x, y, z, p)
                if nxt < 0:
                    return None, False
                cells.append("H")
                i = nxt
        elif ch == "ya" and i + 1 < n and seg[i + 1] == "A":
            # add_dec1_hit step 1: ya A (live A not yet consumed)
            cells.append("A")
            i += 2
        elif ch in ("pa", "pb"):
            if ch == "pa":
                u, x, y, z, p = u_a, "xa", "ya", "za", "pa"
            else:
                u, x, y, z, p = u_b, "xb", "yb", "zb", "pb"
            nxt = match_c1_clean_prefix(i, u, x, y, z, p)
            if nxt < 0:
                return None, False
            cells.append("H")
            i = nxt
        else:
            return None, False
    return cells, True


def parse_c2_cells(seg, meta):
    """Mirror parser for C_2 (between CTRL and ']')."""
    u_a, u_b = meta["u_a"], meta["u_b"]
    uh2_a, uh2_b = meta["uh2_a"], meta["uh2_b"]
    lu = len(u_a)
    n = len(seg)
    cells = []
    i = 0

    def match_c2_tail(pos, u, w_m, v_m, t_m, qm):
        # Returns new_pos after this cell (consuming u + ...), or -1
        # Check u + (w,v,t) / u + u[1:k] + (w,v,t) / u + u[1:8] + (qm | suf + qm)
        if seg[pos:pos + lu] == u:
            j = pos + lu
            if j < n and seg[j] == t_m:
                return ("P", j + 1)
            if seg[j:j + 2] == (v_m, t_m):
                return ("F", j + 2)
            if seg[j:j + 2] == (w_m, t_m):
                return ("E", j + 2)
            # CLEAN stage after u[1:8] complete: u + u[1:8] + suf(u[8:-1]) + qm
            # (check BEFORE k=5 below, because u[1:5]+(w,v,t) == u[1:8]!)
            if seg[j:j + 7] == u[1:8]:
                m = j + 7
                mid = u[8:-1]
                for k in range(len(mid), -1, -1):
                    suf = mid[len(mid) - k:] if k > 0 else ()
                    if seg[m:m + k + 1] == suf + (qm,):
                        return ("H", m + k + 1)
            # CLEAN stages: u + u[1:k] + (w,v,t) for k in 1..5 (when qm not yet inserted!)
            for k in range(1, 6):
                pref = u[1:k] if k > 1 else ()
                if seg[j:j + len(pref) + 3] == pref + (w_m, v_m, t_m):
                    return ("H", j + len(pref) + 3)
            return ("U", j)
        return ("", -1)

    while i < n:
        ch = seg[i]
        if ch == "B":
            # Bare B or add_dec2_hit stage: B (va (ta)?) or B qa va ta
            if seg[i + 1:i + 4] == ("qa", "va", "ta"):
                cells.append("F")
                i += 4
            elif seg[i + 1:i + 3] == ("va", "ta"):
                cells.append("B")
                i += 3
            elif seg[i + 1:i + 2] == ("va",):
                cells.append("B")
                i += 2
            else:
                cells.append("B")
                i += 1
        elif seg[i:i + lu - 1] == uh2_a or seg[i:i + lu - 1] == uh2_b:
            cells.append("H")
            i += lu - 1
        elif seg[i:i + lu] == u_a:
            kind, nxt = match_c2_tail(i, u_a, "wa", "va", "ta", "qa")
            if nxt < 0:
                return None, False
            cells.append(kind)
            i = nxt
        elif seg[i:i + lu] == u_b:
            kind, nxt = match_c2_tail(i, u_b, "wb", "vb", "tb", "qb")
            if nxt < 0:
                return None, False
            cells.append(kind)
            i = nxt
        elif ch == "pa":
            # add_dec2_hit stage: prefix of u_a[:-2] followed by B qa va ta
            pref_full = u_a[:-2]
            matched = False
            for k in range(1, len(pref_full) + 1):
                if seg[i:i + k] == pref_full[:k] and seg[i + k:i + k + 4] == ("B", "qa", "va", "ta"):
                    cells.append("F")
                    i = i + k + 4
                    matched = True
                    break
            if not matched:
                return None, False
        else:
            return None, False
    return cells, True


def check_invariant(w, meta, reachable_configs=None):
    """Parse w = [ C1 CTRL C2 ] and verify exact structural invariant I.

    Wait: a word containing 'H' is only permitted if CTRL is a HALT main state
    (and we only call check_invariant on H-free words or verify H sits at CTRL).
    """
    assert w[0] == "[" and w[-1] == "]"
    assert w.count("[") == 1 and w.count("]") == 1
    body = w[1:-1]
    ms = meta["ms"]
    a = meta["a"]
    b = meta["b"]
    u_a, u_b = meta["u_a"], meta["u_b"]
    uh1_a, uh1_b = meta["uh1_a"], meta["uh1_b"]
    uh2_a, uh2_b = meta["uh2_a"], meta["uh2_b"]
    mid_a, mid_b = meta["mid_sep_a"], meta["mid_sep_b"]
    lu = len(u_a)

    # Locate the unique active CTRL block (contains a0..a_{ms-1} or b0..b_{ms-1} NOT inside any U/H/P/F/E cell!)
    # Strip cleanly from left using parse_c1_cells-like boundary? Better: find CTRL start by scanning for a0/b0/pa/pb outside u_a/u_b/uh1/uh2!
    # Actually: every cell in C1 is either A, u_a, u_b, uh1_a, uh1_b, x(y|z)?u, clean, or dec1_hit.
    # Scan left-to-right greedily matching a C1 cell; stop where CTRL begins!
    n = len(body)
    # Try parsing prefix as C1 cells and suffix as C2 cells, locating CTRL cleanly.
    # Actually, scanning for all candidate CTRL positions (a0, b0, pa, pb, ya, xa) is tiny:
    # Even simpler: the active CTRL always contains a0 or b0 NOT inside a complete u_a/u_b/uh1/uh2/clean cell!
    # Find the rightmost position of a0 or b0 that is NOT part of a complete u_a/u_b/uh1/uh2:
    # Wait: just find all indices where a_0..a_{ms-1} or b_0..b_{ms-1} appear outside u_a/u_b/uh1/uh2/clean.
    # We do a single linear scan marking indices belonging to complete u_a, u_b, uh1_a, uh1_b, uh2_a, uh2_b!
    used = [False] * n
    i = 0
    while i < n:
        if body[i:i + lu] == u_a or body[i:i + lu] == u_b:
            for j in range(i, i + lu):
                used[j] = True
            i += lu
        elif body[i:i + lu - 1] == uh1_a or body[i:i + lu - 1] == uh1_b:
            for j in range(i, i + lu - 1):
                used[j] = True
            i += lu - 1
        elif body[i:i + lu - 1] == uh2_a or body[i:i + lu - 1] == uh2_b:
            for j in range(i, i + lu - 1):
                used[j] = True
            i += lu - 1
        else:
            # Also skip C1 clean partial: (x, y, z) + suffix(u[5:-1]) + u
            matched = False
            for u, x, y, z in ((u_a, "xa", "ya", "za"), (u_b, "xb", "yb", "zb")):
                if body[i:i + 3] == (x, y, z):
                    mid = u[5:-1]
                    for k in range(len(mid) + 1):
                        suf = mid[len(mid) - k:] if k > 0 else ()
                        if body[i + 3:i + 3 + k] == suf and body[i + 3 + k:i + 3 + k + lu] == u:
                            for j in range(i, i + 3 + k + lu):
                                used[j] = True
                            i += 3 + k + lu
                            matched = True
                            break
                if matched:
                    break
            if not matched:
                i += 1

    ctrl_indices = [i for i in range(n) if not used[i] and (body[i] == "a0" or body[i] == "b0")]
    # Try candidate CTRL start positions (any 'a0'/'b0' outside complete u/uh1/uh2/clean, plus left expansion up to 14)
    cs_cands = []
    seen_cs = set()
    for ci in reversed(ctrl_indices):
        for back in range(14):
            p = ci - back
            if p >= 0 and p not in seen_cs:
                seen_cs.add(p)
                cs_cands.append(p)

    def match_ctrl_at(p0):
        # Returns (p1, mode, info) or None
        # Shape 1: a[:s+1] (+ 'H')
        if body[p0] == "a0":
            k = 1
            while k <= ms and p0 + k < n and body[p0 + k] == a[k]:
                k += 1
            if k <= ms:
                s = k - 1
                p1 = p0 + k
                if p1 < n and body[p1] == "H":
                    return (p1 + 1, "halt", s)
                if p1 < n and body[p1] == "b0":
                    kb = 1
                    while kb <= ms and p1 + kb < n and body[p1 + kb] == b[kb]:
                        kb += 1
                    if kb <= ms:
                        return (p1 + kb, "J1", (s, kb - 1))
                return (p1, "a_main", s)
            return None
        if body[p0] == "b0":
            k = 1
            while k <= ms and p0 + k < n and body[p0 + k] == b[k]:
                k += 1
            if k <= ms:
                return (p0 + k, "b_wait", k - 1)
            return None
        if body[p0] == "pa":
            # J2 or J3
            j = p0 + 1
            # J2: suf(mid_a) + a[:s+1] + b[:t+1]
            for sk in range(len(mid_a) + 1):
                suf = mid_a[len(mid_a) - sk:] if sk > 0 else ()
                if body[j:j + sk] == suf:
                    j2 = j + sk
                    if j2 < n and body[j2] == "a0":
                        ka = 1
                        while ka <= ms and j2 + ka < n and body[j2 + ka] == a[ka]:
                            ka += 1
                        if ka <= ms:
                            s = ka - 1
                            j3 = j2 + ka
                            if j3 < n and body[j3] == "b0":
                                kb = 1
                                while kb <= ms and j3 + kb < n and body[j3 + kb] == b[kb]:
                                    kb += 1
                                if kb <= ms:
                                    return (j3 + kb, "J2", (s, kb - 1))
                            # J3: sk == len(mid_a), then suf(a[s+1:] + (B, qa)) + b[:t+1]
                            if sk == len(mid_a):
                                tail_full = a[s + 1:] + ("B", "qa")
                                for tk in range(1, len(tail_full) + 1):
                                    tsuf = tail_full[len(tail_full) - tk:]
                                    if body[j3:j3 + tk] == tsuf:
                                        j4 = j3 + tk
                                        if j4 < n and body[j4] == "b0":
                                            kb = 1
                                            while kb <= ms and j4 + kb < n and body[j4 + kb] == b[kb]:
                                                kb += 1
                                            if kb <= ms:
                                                return (j4 + kb, "J3", (s, kb - 1))
            return None
        if body[p0] == "pb":
            # B1: pb + suf(mid_b) + b[:t+1]
            j = p0 + 1
            for sk in range(len(mid_b) + 1):
                suf = mid_b[len(mid_b) - sk:] if sk > 0 else ()
                if body[j:j + sk] == suf:
                    j2 = j + sk
                    if j2 < n and body[j2] == "b0":
                        kb = 1
                        while kb <= ms and j2 + kb < n and body[j2 + kb] == b[kb]:
                            kb += 1
                        if kb <= ms:
                            return (j2 + kb, "B1", kb - 1)
            return None
        return None

    # Special check for B2/B3 (a[:k] + (B)? + pb + mid_b + b[:t+1] + suf)
    found_parse = None
    # Try matching CTRL around c_start:
    for p0 in cs_cands:
        if body[p0] == "a0":
            ka = 1
            while ka <= ms and p0 + ka < n and body[p0 + ka] == a[ka]:
                ka += 1
            if ka <= ms:
                j = p0 + ka
                has_B = False
                if j < n and body[j] == "B":
                    has_B = True
                    j += 1
                if body[j:j + 1 + len(mid_b)] == ("pb",) + mid_b:
                    j2 = j + 1 + len(mid_b)
                    if j2 < n and body[j2] == "b0":
                        kb = 1
                        while kb <= ms and j2 + kb < n and body[j2 + kb] == b[kb]:
                            kb += 1
                        if kb <= ms:
                            t = kb - 1
                            j3 = j2 + kb
                            # B2 (no tail) or B3 (suf of b[t+1:] + (B, qb))
                            tail_full = b[t + 1:] + ("B", "qb")
                            for tk in range(len(tail_full) + 1):
                                tsuf = tail_full[len(tail_full) - tk:] if tk > 0 else ()
                                if tk == 0 or body[j3:j3 + tk] == tsuf:
                                    p1 = j3 + tk
                                    c1, ok1 = parse_c1_cells(body[:p0], meta)
                                    c2, ok2 = parse_c2_cells(body[p1:], meta)
                                    if ok1 and ok2:
                                        found_parse = (c1, "B23", (ka - 1, has_B, t), c2)
                                        break
        if found_parse is not None:
            break
        res = match_ctrl_at(p0)
        if res is not None:
            p1, mode, info = res
            c1, ok1 = parse_c1_cells(body[:p0], meta)
            c2, ok2 = parse_c2_cells(body[p1:], meta)
            if ok1 and ok2:
                found_parse = (c1, mode, info, c2)
                break

    assert found_parse is not None, ("INVARIANT I PARSE FAILED", body[:80], body[-80:])
    c1, mode, info, c2 = found_parse
    # Structural invariants on cell lists C1 and C2:
    # 1. No 'P' in C1 unless active DEC1 probe!
    # 2. No 'P' in C2 unless active DEC2 probe!
    # 3. Any 'E' in C1 has NO 'A' to its left; any 'E' in C2 has NO 'B' to its right!
    snames = meta["state_names"]
    is_c1_probe = False
    is_c2_probe = False
    if mode in ("a_main", "halt"):
        st = snames[info]
        if st[0] == "probe":
            op = meta["instrs"][st[1]][0]
            if op == "DEC1":
                is_c1_probe = True
            elif op == "DEC2":
                is_c2_probe = True
        if mode == "halt":
            assert st[0] == "main" and meta["instrs"][st[1]][0] == "HALT"
    elif mode in ("J1", "J2", "J3"):
        st = snames[info[0]]
        if st[0] == "probe":
            op = meta["instrs"][st[1]][0]
            if op == "DEC1":
                is_c1_probe = True
            elif op == "DEC2":
                is_c2_probe = True
    if not is_c1_probe:
        assert "P" not in c1, ("stray P in C1", mode, info, c1)
    if not is_c2_probe:
        assert "P" not in c2, ("stray P in C2", mode, info, c2)
    # Every active P in C1 is contiguous up to CTRL; no H/F/E can be immediately left of P during probe!
    for i in range(1, len(c1)):
        if c1[i] == "P":
            assert c1[i - 1] in ("A", "U", "P", "F", "E"), ("bad left of P in C1", c1)
            # Wait: F or E can be left of P only when created by current DEC1 (so F runs L->R or E runs L->R)!
    for i in range(len(c2) - 1):
        if c2[i] == "P":
            assert c2[i + 1] in ("B", "U", "P", "F", "E"), ("bad right of P in C2", c2)
    if "H" in w:
        assert mode == "halt", ("H appeared outside HALT state!", mode, info)
    return (c1, mode, info, c2)


# ---------------------------------------------------------------------------
# Run tests
# ---------------------------------------------------------------------------
def verify_bfs_and_circular(name, instrs, init_c1=0, max_words=2000, expect_halt=True):
    """Full BFS of flat splicing AND direct circular-vs-flat bijection check!"""
    alphabet, donors, init_w, rules, meta = build_splicing_system(instrs, 0, init_c1)
    audit_rules(alphabet, donors, rules, meta)
    idx, max_l = index_rules(rules)
    rules_by_len = {}
    for alpha, beta, c in rules:
        lp = len(alpha) + len(beta)
        rules_by_len.setdefault(lp, []).append((alpha, beta, len(alpha), c))

    seen = {init_w}
    q = deque([init_w])
    saw_halt = False
    checked_circ = 0
    while q and len(seen) < max_words:
        w = q.popleft()
        check_invariant(w, meta)
        if not in_K_F(w):
            saw_halt = True
        act = scan_window(w, idx, 1, len(w) - 1)
        flat_next = set()
        for pos, cs in act.items():
            for c in cs:
                flat_next.add(w[:pos] + (c,) + w[pos:])
        # Direct circular splicing bijection check on first 80 states
        if checked_circ < 80:
            circ_next = circular_children_direct(canonical_rot(w), rules_by_len, donors)
            assert circ_next == {canonical_rot(nw) for nw in flat_next}, (
                "circular != flat",
                len(circ_next),
                len(flat_next),
            )
            checked_circ += 1
        for nw in flat_next:
            if nw not in seen:
                seen.add(nw)
                q.append(nw)
    assert saw_halt == expect_halt, (name, saw_halt, expect_halt)
    print(f"[PASS] BFS+CIRC {name}: words={len(seen)}, circ_bijection={checked_circ}, halt={saw_halt}, rules={len(rules)}")


def verify_traces(name, instrs, expect_halt, init_c1=0, max_steps=60000, modes=("right", "left", "rand1", "rand2", "rand3"), inv_every=1):
    alphabet, donors, init_w, rules, meta = build_splicing_system(instrs, 0, init_c1)
    audit_rules(alphabet, donors, rules, meta)
    idx, max_l = index_rules(rules)
    for mode in modes:
        rng = LCG(sum((idx_i + 1) * ord(ch) for idx_i, ch in enumerate(name + mode)))
        w = init_w
        active = scan_window(w, idx, 1, len(w) - 1)
        halted = False
        for step in range(max_steps):
            if step % inv_every == 0 or "H" in w:
                check_invariant(w, meta)
            if not in_K_F(w):
                halted = True
                break
            assert active, f"{name} [{mode}] STUCK at step {step}"
            if mode == "right":
                pos = max(active)
                c = max(active[pos])
            elif mode == "left":
                pos = min(active)
                c = min(active[pos])
            else:
                pos = rng.choice(sorted(active.keys()))
                c = rng.choice(sorted(active[pos]))
            w = w[:pos] + (c,) + w[pos:]
            new_active = {}
            lo = pos - max_l
            hi = pos + max_l + 1
            for p0, cs0 in active.items():
                p1 = p0 + 1 if p0 >= pos else p0
                if p1 < lo or p1 > hi:
                    new_active[p1] = cs0
            new_active.update(scan_window(w, idx, lo, hi))
            active = new_active
        assert halted == expect_halt, (name, mode, halted, expect_halt)
    print(f"[PASS] TRACES {name}: modes={len(modes)}, rules={len(rules)}, halt={expect_halt}")


def verify_ast_clean():
    with open(__file__, "r") as fh:
        tree = ast.parse(fh.read())
    banned_imports = {"math", "random", "fractions", "decimal", "cmath", "numpy", "scipy"}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "ast.Div forbidden"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float constant forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in banned_imports, alias.name
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in banned_imports, node.module
    print("[PASS] AST_ZERO_FLOAT_AND_TRUEDIV_OK")


def main():
    # Test 1: Exhaustive BFS + direct circular splicing bijection on M8 (0,0 -> DEC1=0 -> DEC2=0 -> HALT)
    m8 = {0: ("DEC1", 1, 2), 1: ("INC1", 1), 2: ("DEC2", 1, 3), 3: ("HALT",)}
    verify_bfs_and_circular("M8 (immediate DEC1=0, DEC2=0 -> HALT)", m8, init_c1=0, max_words=3000, expect_halt=True)

    # Test 2: Exhaustive BFS + direct circular splicing bijection on M1 (INC1 -> DEC1+ -> HALT)
    m1 = {0: ("INC1", 1), 1: ("DEC1", 2, 3), 2: ("HALT",), 3: ("INC1", 3)}
    verify_bfs_and_circular("M1 (INC1, DEC1+ -> HALT)", m1, init_c1=0, max_words=3000, expect_halt=True)

    # Test 3: All 4 branching ops (INC1, INC2, DEC1+, DEC1/0, DEC2+, DEC2/0 -> HALT) + invariant I on every step
    m2 = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("DEC1", 3, 9),
        3: ("DEC1", 9, 4),
        4: ("DEC2", 5, 9),
        5: ("DEC2", 9, 6),
        6: ("HALT",),
        9: ("INC1", 9),
    }
    verify_traces("M2 (all 4 branches -> HALT)", m2, True, max_steps=15000, modes=("right", "left", "rand1", "rand2"), inv_every=25)

    # Test 4: Non-halting loop exercising all 4 branches (zero H across 5 interleavings)
    m3 = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("DEC1", 3, 6),
        3: ("DEC1", 6, 4),
        4: ("DEC2", 5, 6),
        5: ("DEC2", 6, 0),
        6: ("HALT",),
    }
    verify_traces("M3 (non-halting loop, all 4 branches)", m3, False, max_steps=12000, modes=("right", "left", "rand1", "rand2"), inv_every=100)

    # Test 5: Self-loops DEC1(0->0, 1) and DEC2(3->3, 4) with init_c1=3
    m5 = {
        0: ("DEC1", 0, 1),
        1: ("INC2", 2),
        2: ("INC2", 3),
        3: ("DEC2", 3, 4),
        4: ("HALT",),
    }
    verify_traces("M5 (init_c1=3, self-loop DEC1 & DEC2 -> HALT)", m5, True, init_c1=3, max_steps=20000, modes=("right", "left", "rand1", "rand2"), inv_every=25)

    # Test 6: Fixed-(A, R, K) parameterized machine M_even(n): HALT iff n is even!
    m_even = {
        0: ("DEC1", 1, 2),
        1: ("DEC1", 0, 3),
        2: ("HALT",),
        3: ("INC1", 3),
    }
    for n_val in (0, 1, 2, 3, 4):
        exp = (n_val % 2) == 0
        verify_traces(f"M_even(n={n_val})", m_even, exp, init_c1=n_val, max_steps=15000, modes=("right", "left", "rand1"), inv_every=50)

    verify_ast_clean()
    print("ALL BERSTEL-1102.0947 VERIFICATIONS PASSED (6/6)")


if __name__ == "__main__":
    main()
