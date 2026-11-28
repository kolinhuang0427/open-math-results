"""Exact zero-float verification of the constant-size 1pfa for L_eq = {a^i b^i c^i}."""

from fractions import Fraction
from itertools import product


def build_strict_1pfa():
    """
    Build explicit constant-size 1pfa M recognizing L_eq = {a^i b^i c^i} with:
      p_acc(a^i b^j c^k) = 1/2 + (1 - 2*((i-j)^2 + (j-k)^2)) / (48 * 2^(i+j+k))
      p_acc(w) = 0 for w not in a*b*c*.
    Every entry of every transition matrix is an exact Fraction >= 0,
    every row sums to 1, and every nonzero entry is >= 1/48.
    """
    states = []
    idx = {}

    def add_state(name):
        idx[name] = len(states)
        states.append(name)
        return idx[name]

    q_init = add_state("q_init")
    q_acc = add_state("q_acc")
    q_rej = add_state("q_rej")
    # Global dead state that forces rejection on <|, shared on out-of-order letters
    q_dead_rej = add_state("q_dead_rej")

    # Helper to build a component that tracks (phase in a,b,c) + target picks,
    # with `flip_output=False` (positive side) or `flip_output=True` (negative side).
    # For flip_output=True, out-of-order letters still go to q_dead_rej (so M rejects w not in a*b*c*!),
    # while "dropped" coins inside a*b*c* go to an internal fail-phase chain that ACCEPTS on <|.
    comp_specs = [
        # (name, weight_num, kind, flip)
        ("P1", 1, "const1", False),
        ("Pab", 4, "pair_ab", False),
        ("Pbc", 4, "pair_bc", False),
        ("Pdummy", 15, "zero", False),   # 1 + 4 + 4 + 15 = 24
        ("Na1", 2, "pick1_a", True),
        ("Na2", 4, "pick2_a", True),
        ("Nb1", 4, "pick1_b", True),
        ("Nb2", 8, "pick2_b", True),
        ("Nc1", 2, "pick1_c", True),
        ("Nc2", 4, "pick2_c", True),     # 2 + 4 + 4 + 8 + 2 + 4 = 24
    ]

    # Allocate states per component:
    # Also each component with flip=True needs a 3-state fail tracker (fail_a, fail_b, fail_c)
    # so out-of-order letters go to q_dead_rej while in-order <| goes to q_acc!
    comp_start = {}
    transitions = {}  # (state_name, sym) -> dict of {next_state_name: Fraction}

    def set_trans(s, sym, dist):
        assert sum(dist.values()) == Fraction(1), (s, sym, dist)
        for v in dist.values():
            assert v >= 0
        transitions[(s, sym)] = dist

    # Dead / halting self-loops
    for sym in [">", "a", "b", "c", "<"]:
        set_trans("q_acc", sym, {"q_acc": Fraction(1)})
        set_trans("q_rej", sym, {"q_rej": Fraction(1)})
        if sym == "<":
            set_trans("q_dead_rej", sym, {"q_rej": Fraction(1)})
        else:
            set_trans("q_dead_rej", sym, {"q_dead_rej": Fraction(1)})

    # Build phase-checking helper for flip=True fail states
    # We share a single 3-state fail tracker `neg_fail_a`, `neg_fail_b`, `neg_fail_c`!
    for ph in ("neg_fail_a", "neg_fail_b", "neg_fail_c"):
        add_state(ph)
    # Transitions for neg_fail_*:
    set_trans("neg_fail_a", "a", {"neg_fail_a": Fraction(1)})
    set_trans("neg_fail_a", "b", {"neg_fail_b": Fraction(1)})
    set_trans("neg_fail_a", "c", {"neg_fail_c": Fraction(1)})
    set_trans("neg_fail_a", "<", {"q_acc": Fraction(1)})
    set_trans("neg_fail_b", "a", {"q_dead_rej": Fraction(1)})
    set_trans("neg_fail_b", "b", {"neg_fail_b": Fraction(1)})
    set_trans("neg_fail_b", "c", {"neg_fail_c": Fraction(1)})
    set_trans("neg_fail_b", "<", {"q_acc": Fraction(1)})
    set_trans("neg_fail_c", "a", {"q_dead_rej": Fraction(1)})
    set_trans("neg_fail_c", "b", {"q_dead_rej": Fraction(1)})
    set_trans("neg_fail_c", "c", {"neg_fail_c": Fraction(1)})
    set_trans("neg_fail_c", "<", {"q_acc": Fraction(1)})

    def fail_target(flip, phase_char):
        if not flip:
            return "q_dead_rej"
        return f"neg_fail_{phase_char}"

    def end_success(flip):
        return "q_rej" if flip else "q_acc"

    def end_fail(flip):
        return "q_acc" if flip else "q_rej"

    for name, weight, kind, flip in comp_specs:
        if kind == "zero":
            comp_start[name] = "q_dead_rej"
            continue

        if kind == "const1":
            # Phase a, b, c; half probability to survive each letter
            sa, sb, sc = f"{name}_a", f"{name}_b", f"{name}_c"
            for s in (sa, sb, sc): add_state(s)
            comp_start[name] = sa
            set_trans(sa, "a", {sa: Fraction(1, 2), fail_target(flip, "a"): Fraction(1, 2)})
            set_trans(sa, "b", {sb: Fraction(1, 2), fail_target(flip, "b"): Fraction(1, 2)})
            set_trans(sa, "c", {sc: Fraction(1, 2), fail_target(flip, "c"): Fraction(1, 2)})
            set_trans(sa, "<", {end_success(flip): Fraction(1)})

            set_trans(sb, "a", {"q_dead_rej": Fraction(1)})
            set_trans(sb, "b", {sb: Fraction(1, 2), fail_target(flip, "b"): Fraction(1, 2)})
            set_trans(sb, "c", {sc: Fraction(1, 2), fail_target(flip, "c"): Fraction(1, 2)})
            set_trans(sb, "<", {end_success(flip): Fraction(1)})

            set_trans(sc, "a", {"q_dead_rej": Fraction(1)})
            set_trans(sc, "b", {"q_dead_rej": Fraction(1)})
            set_trans(sc, "c", {sc: Fraction(1, 2), fail_target(flip, "c"): Fraction(1, 2)})
            set_trans(sc, "<", {end_success(flip): Fraction(1)})

        elif kind in ("pair_ab", "pair_bc"):
            # State s0: haven't picked first; s1: picked first (still in first block or moved to second before picking);
            # wait: track exact phase!
            # For pair_ab:
            #   s_a0 (in a*, need a), s_a1 (in a*, picked a), s_b1 (in b*, picked a, need b), s_b2 (in b*, picked a & b), s_c2 (in c*, picked a & b)
            # For pair_bc:
            #   s_a0 (in a*), s_b0 (in b*, need b), s_b1 (in b*, picked b), s_c1 (in c*, picked b, need c), s_c2 (in c*, picked b & c)
            if kind == "pair_ab":
                s0, s1, s2, s3, s4 = [f"{name}_{k}" for k in ("a0", "a1", "b1", "b2", "c2")]
                for s in (s0, s1, s2, s3, s4): add_state(s)
                comp_start[name] = s0
                # s0 (in a*, picked 0)
                set_trans(s0, "a", {s0: Fraction(1, 2), s1: Fraction(1, 2)})
                set_trans(s0, "b", {fail_target(flip, "b"): Fraction(1)})
                set_trans(s0, "c", {fail_target(flip, "c"): Fraction(1)})
                set_trans(s0, "<", {end_fail(flip): Fraction(1)})
                # s1 (in a*, picked a)
                set_trans(s1, "a", {s1: Fraction(1, 2), fail_target(flip, "a"): Fraction(1, 2)})
                set_trans(s1, "b", {s2: Fraction(1, 2), s3: Fraction(1, 2)})
                set_trans(s1, "c", {fail_target(flip, "c"): Fraction(1)})
                set_trans(s1, "<", {end_fail(flip): Fraction(1)})
                # s2 (in b*, picked a, haven't picked b)
                set_trans(s2, "a", {"q_dead_rej": Fraction(1)})
                set_trans(s2, "b", {s2: Fraction(1, 2), s3: Fraction(1, 2)})
                set_trans(s2, "c", {fail_target(flip, "c"): Fraction(1)})
                set_trans(s2, "<", {end_fail(flip): Fraction(1)})
                # s3 (in b*, picked a & b)
                set_trans(s3, "a", {"q_dead_rej": Fraction(1)})
                set_trans(s3, "b", {s3: Fraction(1, 2), fail_target(flip, "b"): Fraction(1, 2)})
                set_trans(s3, "c", {s4: Fraction(1, 2), fail_target(flip, "c"): Fraction(1, 2)})
                set_trans(s3, "<", {end_success(flip): Fraction(1)})
                # s4 (in c*, picked a & b)
                set_trans(s4, "a", {"q_dead_rej": Fraction(1)})
                set_trans(s4, "b", {"q_dead_rej": Fraction(1)})
                set_trans(s4, "c", {s4: Fraction(1, 2), fail_target(flip, "c"): Fraction(1, 2)})
                set_trans(s4, "<", {end_success(flip): Fraction(1)})
            else:  # pair_bc
                s0, s1, s2, s3, s4 = [f"{name}_{k}" for k in ("a0", "b0", "b1", "c1", "c2")]
                for s in (s0, s1, s2, s3, s4): add_state(s)
                comp_start[name] = s0
                set_trans(s0, "a", {s0: Fraction(1, 2), fail_target(flip, "a"): Fraction(1, 2)})
                set_trans(s0, "b", {s1: Fraction(1, 2), s2: Fraction(1, 2)})
                set_trans(s0, "c", {fail_target(flip, "c"): Fraction(1)})
                set_trans(s0, "<", {end_fail(flip): Fraction(1)})

                set_trans(s1, "a", {"q_dead_rej": Fraction(1)})
                set_trans(s1, "b", {s1: Fraction(1, 2), s2: Fraction(1, 2)})
                set_trans(s1, "c", {fail_target(flip, "c"): Fraction(1)})
                set_trans(s1, "<", {end_fail(flip): Fraction(1)})

                set_trans(s2, "a", {"q_dead_rej": Fraction(1)})
                set_trans(s2, "b", {s2: Fraction(1, 2), fail_target(flip, "b"): Fraction(1, 2)})
                set_trans(s2, "c", {s3: Fraction(1, 2), s4: Fraction(1, 2)})
                set_trans(s2, "<", {end_fail(flip): Fraction(1)})

                set_trans(s3, "a", {"q_dead_rej": Fraction(1)})
                set_trans(s3, "b", {"q_dead_rej": Fraction(1)})
                set_trans(s3, "c", {s3: Fraction(1, 2), s4: Fraction(1, 2)})
                set_trans(s3, "<", {end_fail(flip): Fraction(1)})

                set_trans(s4, "a", {"q_dead_rej": Fraction(1)})
                set_trans(s4, "b", {"q_dead_rej": Fraction(1)})
                set_trans(s4, "c", {s4: Fraction(1, 2), fail_target(flip, "c"): Fraction(1, 2)})
                set_trans(s4, "<", {end_success(flip): Fraction(1)})

        elif kind in ("pick1_a", "pick1_b", "pick1_c"):
            target = kind[-1]
            sa0, sb0, sc0 = f"{name}_a0", f"{name}_b0", f"{name}_c0"
            sa1, sb1, sc1 = f"{name}_a1", f"{name}_b1", f"{name}_c1"
            # Generic 3-phase x {0, 1 picks}
            for s in (sa0, sb0, sc0, sa1, sb1, sc1): add_state(s)
            comp_start[name] = sa0
            # From phase 0 (unpicked)
            for cur_ph, cur_s in [("a", sa0), ("b", sb0), ("c", sc0)]:
                for nxt_ph, nxt_s0, nxt_s1 in [("a", sa0, sa1), ("b", sb0, sb1), ("c", sc0, sc1)]:
                    if nxt_ph < cur_ph:
                        set_trans(cur_s, nxt_ph, {"q_dead_rej": Fraction(1)})
                    elif nxt_ph == target:
                        set_trans(cur_s, nxt_ph, {nxt_s0: Fraction(1, 2), nxt_s1: Fraction(1, 2)})
                    else:
                        set_trans(cur_s, nxt_ph, {nxt_s0: Fraction(1, 2), fail_target(flip, nxt_ph): Fraction(1, 2)})
                set_trans(cur_s, "<", {end_fail(flip): Fraction(1)})
            # From phase 1 (picked 1)
            for cur_ph, cur_s in [("a", sa1), ("b", sb1), ("c", sc1)]:
                for nxt_ph, nxt_s1 in [("a", sa1), ("b", sb1), ("c", sc1)]:
                    if nxt_ph < cur_ph:
                        set_trans(cur_s, nxt_ph, {"q_dead_rej": Fraction(1)})
                    else:
                        set_trans(cur_s, nxt_ph, {nxt_s1: Fraction(1, 2), fail_target(flip, nxt_ph): Fraction(1, 2)})
                set_trans(cur_s, "<", {end_success(flip): Fraction(1)})

        elif kind in ("pick2_a", "pick2_b", "pick2_c"):
            target = kind[-1]
            # 3 phases x {0, 1, 2 picks}
            st_map = {}
            for p_cnt in (0, 1, 2):
                for ph in ("a", "b", "c"):
                    sname = f"{name}_{ph}{p_cnt}"
                    add_state(sname)
                    st_map[(ph, p_cnt)] = sname
            comp_start[name] = st_map[("a", 0)]
            for p_cnt in (0, 1, 2):
                for cur_ph in ("a", "b", "c"):
                    cur_s = st_map[(cur_ph, p_cnt)]
                    for nxt_ph in ("a", "b", "c"):
                        if nxt_ph < cur_ph:
                            set_trans(cur_s, nxt_ph, {"q_dead_rej": Fraction(1)})
                        elif nxt_ph == target and p_cnt < 2:
                            set_trans(cur_s, nxt_ph, {
                                st_map[(nxt_ph, p_cnt)]: Fraction(1, 2),
                                st_map[(nxt_ph, p_cnt + 1)]: Fraction(1, 2),
                            })
                        else:
                            set_trans(cur_s, nxt_ph, {
                                st_map[(nxt_ph, p_cnt)]: Fraction(1, 2),
                                fail_target(flip, nxt_ph): Fraction(1, 2),
                            })
                    set_trans(cur_s, "<", {end_success(flip) if p_cnt == 2 else end_fail(flip): Fraction(1)})

    # Initial transition on '>': dispatch to components with weights/48
    init_dist = {}
    for name, weight, _, _ in comp_specs:
        sname = comp_start[name]
        init_dist[sname] = init_dist.get(sname, Fraction(0)) + Fraction(weight, 48)
    set_trans("q_init", ">", init_dist)
    for sym in ["a", "b", "c", "<"]:
        set_trans("q_init", sym, {"q_dead_rej": Fraction(1)})

    # Every non-init state never sees '>' again (identity on '>')
    for s in states:
        if s != "q_init":
            set_trans(s, ">", {s: Fraction(1)})

    # Build explicit dense Fraction matrices for check
    nS = len(states)
    mats = {}
    for sym in [">", "a", "b", "c", "<"]:
        M = [[Fraction(0)] * nS for _ in range(nS)]
        for s in states:
            dist = transitions[(s, sym)]
            assert sum(dist.values()) == Fraction(1)
            for nxt_s, prob in dist.items():
                assert prob > 0 and prob >= Fraction(1, 48)
                M[idx[s]][idx[nxt_s]] += prob
        mats[sym] = M
    return states, idx, mats


def eval_1pfa(states, idx, mats, w):
    nS = len(states)
    vec = [Fraction(0)] * nS
    vec[idx["q_init"]] = Fraction(1)
    for sym in ">" + w + "<":
        M = mats[sym]
        nxt = [Fraction(0)] * nS
        for r in range(nS):
            vr = vec[r]
            if vr:
                row = M[r]
                for c in range(nS):
                    if row[c]:
                        nxt[c] += vr * row[c]
        vec = nxt
    p_acc = vec[idx["q_acc"]]
    p_rej = vec[idx["q_rej"]]
    assert p_acc + p_rej == Fraction(1)
    return p_acc, p_rej


def main():
    states, idx, mats = build_strict_1pfa()
    # 1. Exhaustive check on all strings of length <= 7 (3280 strings)
    for length in range(0, 8):
        for tup in product("abc", repeat=length):
            w = "".join(tup)
            p_acc, p_rej = eval_1pfa(states, idx, mats, w)
            # Check if w = a^i b^j c^k
            i = j = k = 0
            pos = 0
            while pos < length and w[pos] == "a":
                i += 1; pos += 1
            while pos < length and w[pos] == "b":
                j += 1; pos += 1
            while pos < length and w[pos] == "c":
                k += 1; pos += 1
            in_abc = (pos == length)
            if not in_abc:
                assert p_acc == Fraction(0) and p_rej == Fraction(1)
            else:
                expected = Fraction(1, 2) + Fraction(1 - 2 * ((i - j) ** 2 + (j - k) ** 2), 48 * (1 << length))
                assert p_acc == expected, (w, p_acc, expected)
                if i == j == k:
                    assert p_acc > Fraction(1, 2)
                else:
                    assert p_acc < Fraction(1, 2) and p_rej > Fraction(1, 2)

    # 2. Check longer triples a^i b^j c^k up to i,j,k <= 6 (up to length 18)
    for i in range(7):
        for j in range(7):
            for k in range(7):
                w = "a" * i + "b" * j + "c" * k
                p_acc, p_rej = eval_1pfa(states, idx, mats, w)
                expected = Fraction(1, 2) + Fraction(1 - 2 * ((i - j) ** 2 + (j - k) ** 2), 48 * (1 << len(w)))
                assert p_acc == expected
                if i == j == k:
                    assert p_acc > Fraction(1, 2)
                else:
                    assert p_acc < Fraction(1, 2) and p_rej > Fraction(1, 2)

    print("PASS")


if __name__ == "__main__":
    main()
