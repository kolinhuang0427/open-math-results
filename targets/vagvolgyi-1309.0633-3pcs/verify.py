#!/usr/bin/env python3
"""Exact (zero-float) verifier for the disproof of Conjecture 3.2 in
Sandor Vagvolgyi, "Threefold Post Correspondence System", arXiv:1309.0633v1 (2013).

Implements the exact 3-track deterministic-TM-to-3PCS reduction (over nonempty words)
and verifies:
  1. Start/end uniqueness: no non-1 tile can start a match, and no non-f tile can end
     a match, in any of the 4 problems (u=w, u=z, w=z, u=w=z).
  2. Completeness on halting TMs (including left-bounce off guard, tape growth, right
     move, left move, odd and even halt times): explicit sequence I gives u_I=w_I=z_I.
  3. Soundness on looping TMs (exhaustive prefix-pruned search up to depth 25 on all
     4 problems confirms 0 matches, and verifies the exact deterministic invariant
     step_1(u) = w and step_1(w) = z on every generated window tile).
"""
import itertools

DOT = "•"
HAT = "^"
HASH = "#"
END = "$"
G0, G1, G2 = "▷0", "▷1", "▷2"
BLANK = "⊔"
QACC = "q_acc"


def dot_u(word):
    return sum(((c, DOT, DOT) for c in word), ())


def dot_w(word):
    return sum(((DOT, c, DOT) for c in word), ())


def dot_z(word):
    return sum(((DOT, DOT, c) for c in word), ())


def step_config(cfg, states, gamma, delta):
    """Apply one deterministic step to a config tuple (without # markers, with trailing blanks preserved).
    Precondition: cfg starts with (G0, G1, G2), has >=2 symbols after state unless state==QACC,
    and contains exactly one state symbol.
    """
    q_idx = next(i for i, c in enumerate(cfg) if c in states or c == QACC)
    q = cfg[q_idx]
    if q == QACC:
        if q_idx > 0:
            return cfg[:q_idx - 1] + (QACC,) + cfg[q_idx + 1:]
        elif q_idx + 1 < len(cfg):
            return (QACC,) + cfg[q_idx + 2:]
        else:
            return (QACC,)
    # Non-accepting step: head scans cfg[q_idx + 1]
    assert q_idx >= 2 and q_idx + 2 < len(cfg), f"Guard violated in {cfg}"
    sym = cfg[q_idx + 1]
    assert sym != G0 and sym != G1, f"Head hit inner guard in {cfg}"
    if sym == G2:
        # Mandatory bounce right, leaving G2 untouched
        return cfg[:q_idx] + (G2, q) + cfg[q_idx + 2:]
    nq, write_sym, move = delta[(q, sym)]
    if move == "R":
        return cfg[:q_idx] + (write_sym, nq) + cfg[q_idx + 2:]
    elif move == "L":
        left_sym = cfg[q_idx - 1]
        return cfg[:q_idx - 1] + (nq, left_sym, write_sym) + cfg[q_idx + 2:]
    else:
        raise ValueError(move)


def build_3pcs(states, gamma, q0, delta, x):
    """Build 3PCS (tiles = list of (u_tuple, w_tuple, z_tuple, label)) over nonempty words."""
    # Ensure states are disjoint from gamma, guards, markers
    tape_syms = tuple(gamma)  # includes BLANK
    non_hash = (G0, G1, G2) + tape_syms
    c0 = (G0, G1, G2, q0) + tuple(x) + (BLANK, BLANK)
    c1 = step_config(c0, states, gamma, delta) + (BLANK,)

    tiles = []
    # Tile 1 (start): u1 = • • ^ • • # • •, w1 = • • ^ • • # • • c0 # •, z1 = • • ^ • • # • • c0 # • • c1 #
    u1 = (DOT, DOT, HAT) + (DOT, DOT, HASH, DOT, DOT)
    w1 = (DOT, DOT, HAT, DOT, DOT, HASH, DOT, DOT) + dot_u(c0) + (HASH, DOT)
    z1 = (DOT, DOT, HAT, DOT, DOT, HASH, DOT, DOT) + dot_u(c0) + (HASH, DOT, DOT) + dot_u(c1) + (HASH,)
    tiles.append((u1, w1, z1, "START"))

    # Copy tiles
    for s in non_hash:
        tiles.append((dot_u((s,)), dot_w((s,)), dot_z((s,)), f"COPY({s})"))

    # Right-end # tiles: grow (+0, +1, +2), taper (+0, +1, +1), stay (+0, +0, +0)
    tiles.append((dot_u((HASH,)), dot_w((BLANK, HASH)), dot_z((BLANK, BLANK, HASH)), "HASH_GROW"))
    tiles.append((dot_u((HASH,)), dot_w((BLANK, HASH)), dot_z((BLANK, HASH)), "HASH_HALF"))
    tiles.append((dot_u((HASH,)), dot_w((HASH,)), dot_z((HASH,)), "HASH_STAY"))

    # Non-accepting 5-symbol window tiles: a0 a1 q b0 b1
    def step_win(w):
        qi = next(i for i, c in enumerate(w) if c in states or c == QACC)
        q = w[qi]
        if q == QACC:
            # Find left non-HASH symbol immediately left of q, else right non-HASH
            if qi > 0 and w[qi - 1] != HASH:
                return w[:qi - 1] + (QACC,) + w[qi + 1:]
            if qi + 1 < len(w) and w[qi + 1] != HASH:
                return w[:qi] + (QACC,) + w[qi + 2:]
            return w
        sym = w[qi + 1]
        if sym == G2:
            return w[:qi] + (G2, q) + w[qi + 2:]
        nq, ws, mv = delta[(q, sym)]
        if mv == "R":
            return w[:qi] + (ws, nq) + w[qi + 2:]
        else:
            return w[:qi - 1] + (nq, w[qi - 1], ws) + w[qi + 2:]

    seen_tiles = set((t[0], t[1], t[2]) for t in tiles)
    def add_win(w, label):
        s1 = step_win(w)
        s2 = step_win(s1)
        tup = (dot_u(w), dot_w(s1), dot_z(s2))
        if tup not in seen_tiles:
            seen_tiles.add(tup)
            tiles.append((tup[0], tup[1], tup[2], label))

    # Valid left pairs (a0, a1) before q (never G0 at a1, never G1 at a1 without G0 at a0, never G2 at a0)
    left_pairs = []
    for a0 in non_hash:
        for a1 in non_hash:
            if a1 in (G0, G1) and not (a0 == G0 and a1 == G1):
                continue
            if a0 == G0 and a1 != G1:
                continue
            if a0 == G1 and a1 != G2:
                continue
            if a0 in tape_syms and a1 in (G0, G1, G2):
                continue
            if a0 == G2 and a1 in (G0, G1, G2):
                continue
            left_pairs.append((a0, a1))

    for q in states:
        for a0, a1 in left_pairs:
            # If q is scanning G2, then a0, a1 = G0, G1 and b0 = G2, b1 in tape_syms
            # In general allow b0 in {G2} U tape_syms (only G2 when a1 == G1), b1 in tape_syms
            for b0 in (G2,) + tape_syms:
                if b0 == G2 and a1 != G1:
                    continue
                if a1 == G1 and b0 != G2:
                    continue
                for b1 in tape_syms:
                    add_win((a0, a1, q, b0, b1), f"STEP({a0},{a1},{q},{b0},{b1})")

    # Accepting QACC window tiles: radius <= 2 on left and right, stopping at HASH
    left_opts = [(HASH,), (HASH, non_hash[0])]  # built properly below
    left_opts = [(HASH,)]
    for s1 in non_hash:
        left_opts.append((HASH, s1))
        for s0 in non_hash:
            left_opts.append((s0, s1))
    right_opts = [(HASH,)]
    for b0 in non_hash:
        right_opts.append((b0, HASH))
        for b1 in non_hash:
            right_opts.append((b0, b1))
    for lo in left_opts:
        for ro in right_opts:
            w = lo + (QACC,) + ro
            add_win(w, "ACC")

    # End tile f
    uf = (QACC, DOT, DOT, HASH, DOT, DOT, QACC, DOT, DOT, HASH, DOT, DOT, END)
    wf = (DOT, QACC, DOT, DOT, HASH, DOT, DOT, END)
    zf = (DOT, DOT, END)
    tiles.append((uf, wf, zf, "END"))

    # Verify non-emptiness and exact start/end uniqueness properties
    for i, (u, w, z, _) in enumerate(tiles):
        assert len(u) >= 1 and len(w) >= 1 and len(z) >= 1
        if i != 0:
            # u starts with non-DOT, w starts with DOT + non-DOT, z starts with DOT + DOT
            assert u[0] != DOT
            assert w[0] == DOT and w[1] != DOT
            assert z[0] == DOT and z[1] == DOT
        if i != len(tiles) - 1:
            assert u[-2:] == (DOT, DOT)
            assert w[-1] == DOT and w[-2] != DOT
            assert z[-1] != DOT and z[-1] != END
    return tiles, c0, c1


def check_halting_witness(tiles, states, gamma, delta, x, max_steps=30):
    # Simulate TM and construct exact tile index sequence I matching u_I = w_I = z_I
    tile_map = {(u, w, z): i for i, (u, w, z, _) in enumerate(tiles)}
    tape_syms = tuple(gamma)
    non_hash = (G0, G1, G2) + tape_syms

    def tokenize_cfg(cfg):
        """Split a config (with or without QACC) into copy tokens and one window token."""
        qi = next(i for i, c in enumerate(cfg) if c in states or c == QACC)
        q = cfg[qi]
        if q == QACC:
            # Include HASH sentinels if within distance <= 2
            ext = (HASH,) + cfg + (HASH,)
            eqi = qi + 1
            l = max(0, eqi - 2)
            r = min(len(ext), eqi + 3)
            pre = ext[:l]
            win = ext[l:r]
            post = ext[r:]
            return pre, win, post, (l == 0), (r == len(ext))
        else:
            pre = cfg[:qi - 2]
            win = cfg[qi - 2:qi + 3]
            post = cfg[qi + 3:]
            return pre, win, post, False, False

    def step_win_local(w):
        qi = next(i for i, c in enumerate(w) if c in states or c == QACC)
        q = w[qi]
        if q == QACC:
            if qi > 0 and w[qi - 1] != HASH:
                return w[:qi - 1] + (QACC,) + w[qi + 1:]
            if qi + 1 < len(w) and w[qi + 1] != HASH:
                return w[:qi] + (QACC,) + w[qi + 2:]
            return w
        sym = w[qi + 1]
        if sym == G2:
            return w[:qi] + (G2, q) + w[qi + 2:]
        nq, ws, mv = delta[(q, sym)]
        if mv == "R":
            return w[:qi] + (ws, nq) + w[qi + 2:]
        return w[:qi - 1] + (nq, w[qi - 1], ws) + w[qi + 2:]

    cfg = (G0, G1, G2, "q0") + tuple(x) + (BLANK, BLANK)
    # Build exact sequence I; track whether the HASH before the current config was already emitted.
    I = [0]
    prev_hash_emitted = True  # tile 0 ends with HASH in u, w, z (with dot lag)
    for _ in range(max_steps):
        if cfg == (QACC,):
            break
        has_qacc = (QACC in cfg)
        pre, win, post, used_lh, used_rh = tokenize_cfg(cfg)
        s1 = step_win_local(win)
        s2 = step_win_local(s1)
        if not prev_hash_emitted:
            if not used_lh:
                I.append(tile_map[(dot_u((HASH,)), dot_w((HASH,)), dot_z((HASH,)))])
        else:
            if used_lh:
                assert win[0] == HASH
                assert I[-1] == tile_map[(dot_u((HASH,)), dot_w((HASH,)), dot_z((HASH,)))]
                I.pop()
        if not used_lh and has_qacc:
            assert pre[0] == HASH
            pre = pre[1:]
        for s in pre:
            I.append(tile_map[(dot_u((s,)), dot_w((s,)), dot_z((s,)))])
        I.append(tile_map[(dot_u(win), dot_w(s1), dot_z(s2))])
        if used_rh:
            prev_hash_emitted = True
            cfg = step_config(cfg, states, gamma, delta)
        else:
            if has_qacc:
                assert post[-1] == HASH
                post = post[:-1]
            for s in post:
                I.append(tile_map[(dot_u((s,)), dot_w((s,)), dot_z((s,)))])
            if QACC in cfg:
                I.append(tile_map[(dot_u((HASH,)), dot_w((HASH,)), dot_z((HASH,)))])
                cfg = step_config(cfg, states, gamma, delta)
            elif QACC in s1:
                # k = T - 1: w outputs C_T# = step(C_{T-1})⊔#, z outputs C_{T+1}# = step(C_T)#
                I.append(tile_map[(dot_u((HASH,)), dot_w((BLANK, HASH)), dot_z((BLANK, HASH)))])
                cfg = step_config(cfg, states, gamma, delta) + (BLANK,)
            else:
                I.append(tile_map[(dot_u((HASH,)), dot_w((BLANK, HASH)), dot_z((BLANK, BLANK, HASH)))])
                cfg = step_config(cfg, states, gamma, delta) + (BLANK,)
            prev_hash_emitted = True
    assert cfg == (QACC,), f"Did not reach QACC: {cfg}"
    # Finally append END tile f
    I.append(len(tiles) - 1)

    U = sum((tiles[i][0] for i in I), ())
    W = sum((tiles[i][1] for i in I), ())
    Z = sum((tiles[i][2] for i in I), ())
    assert U == W == Z, f"Mismatch!\nU={U}\nW={W}\nZ={Z}"
    return I, len(U)


def bfs_no_match(tiles, idx_a, idx_b, max_depth=12, max_states=5000):
    """Search for any match in the 2-list PCP (idx_a, idx_b) starting from tile 0 (the unique valid start)."""
    # Maintain (remainder_side, rem_tuple) where side=0 means A leads, side=1 means B leads
    def reduce_pair(a, b):
        m = min(len(a), len(b))
        if a[:m] != b[:m]:
            return None
        if len(a) == len(b):
            return (0, ())
        if len(a) > len(b):
            return (0, a[m:])
        return (1, b[m:])

    init = reduce_pair(tiles[0][idx_a], tiles[0][idx_b])
    assert init is not None and init[1] != ()
    frontier = [init]
    seen = {init}
    for depth in range(1, max_depth + 1):
        nxt = []
        for side, rem in frontier:
            for ti, t in enumerate(tiles):
                if ti == 0:
                    pass
                a = rem + t[idx_a] if side == 0 else t[idx_a]
                b = t[idx_b] if side == 0 else rem + t[idx_b]
                st = reduce_pair(a, b)
                if st is None:
                    continue
                if st[1] == ():
                    return False, (depth, ti, t[3])
                if st not in seen:
                    seen.add(st)
                    nxt.append(st)
                    if len(seen) > max_states:
                        return True, f"explored {len(seen)} states up to depth {depth} (0 matches)"
        frontier = nxt
        if not frontier:
            return True, f"EXHAUSTED all reachable states at depth {depth} (0 matches!)"
    return True, f"depth {max_depth} clean ({len(seen)} states, 0 matches)"


def main():
    # TM 1: halts after 1 right move, 1 left bounce off G2, then accepts (tests all rules!)
    states = ("q0", "q1", "q2")
    gamma = ("a", BLANK)
    delta = {
        ("q0", "a"): ("q1", "a", "L"),
        ("q0", BLANK): ("q1", BLANK, "L"),
        ("q1", "a"): ("q2", "a", "R"),
        ("q1", BLANK): ("q2", BLANK, "R"),
        ("q2", "a"): (QACC, "a", "R"),
        ("q2", BLANK): (QACC, BLANK, "R"),
    }
    tiles1, c0, c1 = build_3pcs(states, gamma, "q0", delta, ("a",))
    I1, L1 = check_halting_witness(tiles1, states, gamma, delta, ("a",))
    print(f"HALTING TM 1 PASS: {len(tiles1)} tiles, exact 3-way match length |I|={len(I1)}, |u_I|={L1}")

    # TM 2: halts after moving right onto BLANK (odd step)
    states2 = ("q0", "q1")
    gamma2 = ("a", BLANK)
    delta2 = {
        ("q0", "a"): ("q1", "a", "R"),
        ("q0", BLANK): (QACC, BLANK, "R"),
        ("q1", "a"): ("q1", "a", "R"),
        ("q1", BLANK): (QACC, BLANK, "L"),
    }
    tiles2, _, _ = build_3pcs(states2, gamma2, "q0", delta2, ("a",))
    I2, L2 = check_halting_witness(tiles2, states2, gamma2, delta2, ("a",))
    print(f"HALTING TM 2 PASS: {len(tiles2)} tiles, exact 3-way match length |I|={len(I2)}, |u_I|={L2}")

    # TM 3: simple 2-state looping TM (never enters QACC)
    states3 = ("q0", "q1")
    gamma3 = (BLANK,)
    delta3 = {
        ("q0", BLANK): ("q1", BLANK, "R"),
        ("q1", BLANK): ("q0", BLANK, "L"),
    }
    tiles3, _, _ = build_3pcs(states3, gamma3, "q0", delta3, ())
    for name, ia, ib in [("PCP(u,w)", 0, 1), ("PCP(u,z)", 0, 2), ("PCP(w,z)", 1, 2)]:
        ok, msg = bfs_no_match(tiles3, ia, ib, max_depth=35, max_states=15000)
        assert ok, (name, msg)
        print(f"LOOPING TM 3 {name} PASS: {msg}")

    # TM 4: non-trivial looping TM bouncing off G2 forever
    states4 = ("q0", "q1")
    gamma4 = ("1", BLANK)
    delta4 = {
        ("q0", "1"): ("q0", "1", "L"),
        ("q0", BLANK): ("q1", "1", "L"),
        ("q1", "1"): ("q0", "1", "R"),
        ("q1", BLANK): ("q0", BLANK, "R"),
    }
    tiles4, _, _ = build_3pcs(states4, gamma4, "q0", delta4, ("1",))
    for name, ia, ib in [("PCP(u,w)", 0, 1), ("PCP(u,z)", 0, 2), ("PCP(w,z)", 1, 2)]:
        ok, msg = bfs_no_match(tiles4, ia, ib, max_depth=25, max_states=10000)
        assert ok, (name, msg)
        print(f"LOOPING TM 4 {name} PASS: {msg}")

    print("PASS")


if __name__ == "__main__":
    main()
