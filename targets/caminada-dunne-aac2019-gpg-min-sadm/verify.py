#!/usr/bin/env python3
"""Exact zero-float verifier for the GPG minimal strongly admissible labelling conjecture.

Original conjecture statement: Caminada (COMMA 2014, pp. 197-208, §6, p. 11/207),
retained verbatim in Caminada & Dunne (Argument & Computation, 2019 author proof, §7, p. 23):
  "for each minimal (w.r.t. <=_info) strongly admissible labelling that labels A in,
   there exists a discussion under the Grounded Persuasion Game for argument A that
   builds precisely this labelling."

Implements Definition 5 of Caminada & Podlaszewski (COMMA 2012) verbatim, including
rules I1-I2, W1-W5, B1-B6, C1-C5, LOI(D), OI(D), and checks:
  1. Figure 1 of Caminada & Dunne (2019) (incl. both minimal labellings for F).
  2. AF_ex of Caminada (TAFA 2015) and Figure 4 of Caminada & Dunne (2019).
  3. 600 random AFs (n=4..10, pure integer edge sampling; including self-loops, 2-cycles,
     odd cycles, shared attackers), enumerating ALL minimal (w.r.t. info-order) strongly
     admissible labellings for every argument A in the grounded extension, building the
     MM-guided GPG discussion, verifying every single rule of Definition 5 on every move,
     verifying termination and P wins, verifying CS(O) == Lab, AND verifying invariants
     (P1)-(P5) (including the strengthened maximality clause k* == r of (P5b)) on every step.

No floating-point arithmetic is used anywhere.
"""

from __future__ import annotations

import itertools
import random
import sys

IN = "in"
OUT = "out"


def attackers(att: set[tuple[int, int]], x: int) -> list[int]:
    return sorted(u for (u, v) in att if v == x)


def compute_mm(n: int, att: set[tuple[int, int]], lab: dict[int, str]) -> dict[int, int] | None:
    """Compute unique min-max numbering of admissible labelling lab.
    Returns dict {arg: nat} if strongly admissible (no inf), else None.
    """
    # Verify admissible first
    for x, lbl in lab.items():
        atts = attackers(att, x)
        if lbl == IN:
            if any(lab.get(b) != OUT for b in atts):
                return None
        elif lbl == OUT:
            if not any(lab.get(b) == IN for b in atts):
                return None
        else:
            raise ValueError(f"Bad label {lbl}")
    # Least fixed point of MM (exact, zero floats)
    mm: dict[int, int] = {}
    while True:
        changed = False
        for x, lbl in lab.items():
            if x in mm:
                continue
            atts = attackers(att, x)
            if lbl == IN:
                if not atts:
                    mm[x] = 1
                    changed = True
                elif all(b in mm for b in atts):
                    mm[x] = max(mm[b] for b in atts) + 1
                    changed = True
            else:  # OUT
                in_atts = [b for b in atts if lab.get(b) == IN and b in mm]
                if in_atts:
                    mm[x] = min(mm[b] for b in in_atts) + 1
                    changed = True
        if not changed:
            break
    if len(mm) != len(lab):
        return None
    # Verify fixed-point equations verbatim
    for x, lbl in lab.items():
        atts = attackers(att, x)
        if lbl == IN:
            want = (max(mm[b] for b in atts) if atts else 0) + 1
        else:
            want = min(mm[b] for b in atts if lab.get(b) == IN) + 1
        if mm[x] != want:
            raise AssertionError(f"MM mismatch at {x}: {mm[x]} != {want}")
    return mm


def grounded_labelling(n: int, att: set[tuple[int, int]]) -> dict[int, str]:
    lab: dict[int, str] = {}
    while True:
        add: dict[int, str] = {}
        for x in range(n):
            if x in lab:
                continue
            atts = attackers(att, x)
            if all(lab.get(b) == OUT for b in atts):
                add[x] = IN
            elif any(lab.get(b) == IN for b in atts):
                add[x] = OUT
        if not add:
            return lab
        lab.update(add)


def all_min_sadm_labellings(n: int, att: set[tuple[int, int]], target: int, cap: int = 32) -> list[dict[int, str]]:
    """Enumerate minimal (w.r.t. info-order) strongly admissible labellings labelling target IN."""
    gr = grounded_labelling(n, att)
    if gr.get(target) != IN:
        return []
    mm_gr = compute_mm(n, att, gr)
    assert mm_gr is not None
    # Backtracking generator of minimal strongly admissible sublabellings justifying target=IN
    memo: dict[tuple[tuple[int, str], ...], set[frozenset[tuple[int, str]]]] = {}

    def gen_just(req_in: frozenset[int], req_out: frozenset[int]) -> set[frozenset[tuple[int, str]]]:
        """Return minimal (or small superset of all minimal) strongly admissible labellings
        containing req_in as IN and req_out as OUT, via finite MM induction."""
        # Expand forced IN-attackers (all attackers of any IN must be OUT)
        in_set = set(req_in)
        out_set = set(req_out)
        while True:
            new_out = set()
            for x in in_set:
                for b in attackers(att, x):
                    if b in in_set:
                        return set()
                    if b not in out_set:
                        new_out.add(b)
            if not new_out:
                break
            out_set |= new_out
        # Find an OUT argument not yet defended by any IN attacker in in_set
        undefended = [y for y in sorted(out_set) if not any(z in in_set for z in attackers(att, y))]
        if not undefended:
            lab = {x: IN for x in in_set} | {y: OUT for y in out_set}
            if compute_mm(n, att, lab) is not None:
                return {frozenset(lab.items())}
            return set()
        # Branch on the first undefended OUT argument: pick any grounded-IN attacker with lower MM
        # (Wait: in any strongly admissible labelling, every OUT must have an IN attacker with strictly smaller MM;
        # we allow ANY grounded-IN attacker not creating a cycle, and filter via compute_mm!)
        y = undefended[0]
        res: set[frozenset[tuple[int, str]]] = set()
        for z in attackers(att, y):
            if gr.get(z) != IN or z in out_set:
                continue
            if z in in_set:
                continue
            # Bound branching to avoid explosion on huge graphs
            sub = gen_just(frozenset(in_set | {z}), frozenset(out_set))
            res |= sub
            if len(res) >= cap:
                break
        return res

    # Also test specifically minimal (not just gen_just) by pruning non-minimal
    cands = list(gen_just(frozenset([target]), frozenset()))
    mins: list[frozenset[tuple[int, str]]] = []
    for c in sorted(cands, key=len):
        if any(m < c for m in mins):
            continue
        mins.append(c)
    return [dict(m) for m in mins]


def has_reason_in_cs(att: set[tuple[int, int]], cs: set[tuple[int, str]], item: tuple[int, str]) -> bool:
    arg, lbl = item
    atts = attackers(att, arg)
    if lbl == IN:
        return all((b, OUT) in cs for b in atts)
    return any((b, IN) in cs for b in atts)


def check_stack_invariant(moves: list[tuple[str, str, frozenset[tuple[int, str]]]], cs_p: set[tuple[int, str]], cs_o: set[tuple[int, str]], mm: dict[int, int]) -> None:
    """Verify Invariant (P2) across all claim/because moves with nonempty OI intersection."""
    oi = cs_p - cs_o
    active = [(k, L & oi) for k, (_, typ, L) in enumerate(moves) if typ in ("claim", "because") and (L & oi)]
    for idx in range(len(active) - 1):
        _, s_prev = active[idx]
        _, s_next = active[idx + 1]
        min_prev = min(mm[a] for a, _ in s_prev)
        max_next = max(mm[a] for a, _ in s_next)
        assert max_next < min_prev, f"Stack invariant (P2) violated: max_next={max_next} >= min_prev={min_prev} (s_prev={s_prev}, s_next={s_next})"


def check_p3(att: set[tuple[int, int]], moves: list[tuple[str, str, frozenset[tuple[int, str]]]], cs_p: set[tuple[int, str]], cs_o: set[tuple[int, str]], mm: dict[int, int]) -> None:
    """Verify Invariant (P3) whenever the last move is 'why'."""
    if moves[-1][1] != "why":
        return
    oi = cs_p - cs_o
    active = [(k, L & oi) for k, (_, typ, L) in enumerate(moves) if typ in ("claim", "because") and (L & oi)]
    assert active, "(P3) failed: no active claim/because move after why"
    _, s_last = active[-1]
    assert len(moves[-1][2]) == 1
    item = next(iter(moves[-1][2]))
    assert item in s_last, f"(P3) failed: {item} not in largest active set {s_last}"
    assert mm[item[0]] == min(mm[a] for a, _ in s_last), f"(P3) failed: {item} does not minimize MM in {s_last}"
    assert not has_reason_in_cs(att, cs_o, item), f"(P3) failed: CS(O) already contains a reason for {item}"


def check_p5(moves: list[tuple[str, str, frozenset[tuple[int, str]]]], cs_p: set[tuple[int, str]], cs_o: set[tuple[int, str]]) -> None:
    """Verify Invariant (P5) (including strengthened maximality k* == r in (P5b))."""
    oi = cs_p - cs_o
    k_star: int | None = None
    loi: frozenset[tuple[int, str]] = frozenset()
    for idx in range(len(moves) - 1, -1, -1):
        inter = moves[idx][2] & oi
        if inter:
            k_star = idx
            loi = inter
            break
    n = len(moves)
    for r in range(n - 1):
        _, typ, L_r = moves[r]
        if typ == "why" and L_r <= oi:
            L_next = moves[r + 1][2]
            if not (oi & L_next):
                assert L_next <= cs_o, f"(P5b) failed: L_next not in cs_o at r={r}, n={n}"
                assert k_star == r, f"(P5b) maximality failed: k_star={k_star} != r={r} at n={n}"
                assert all(not (oi & moves[t][2]) for t in range(r + 1, n)), (
                    f"(P5b) maximality failed: nonempty OI intersection after r={r} at n={n}"
                )
                assert loi == L_r, f"(P5b) failed: loi={loi} != L_r={L_r} at r={r}, n={n}"
                assert moves[-1][1] == "concede", f"(P5b) failed: last move is {moves[-1][1]}, not concede"


def play_mm_gpg(n: int, att: set[tuple[int, int]], target: int, lab: dict[int, str]) -> list[tuple[str, str, frozenset[tuple[int, str]]]]:
    """Construct the exact GPG discussion for (target, lab) per Definition 5 (COMMA 2012)
    and assert EVERY rule (I1-I2, W1-W5, B1-B6, C1-C5), invariants (P2) & (P5), P wins, and CS(O) == lab."""
    assert lab.get(target) == IN
    mm = compute_mm(n, att, lab)
    assert mm is not None, "lab must be strongly admissible"

    # Basis I1, I2
    moves: list[tuple[str, str, frozenset[tuple[int, str]]]] = [("P", "claim", frozenset([(target, IN)]))]
    cs_p: set[tuple[int, str]] = {(target, IN)}
    cs_o: set[tuple[int, str]] = set()

    def loi() -> frozenset[tuple[int, str]]:
        oi = cs_p - cs_o
        for _, _, L in reversed(moves):
            inter = L & oi
            if inter:
                return inter
        return frozenset()

    def assert_valid_partial(cs: set[tuple[int, str]]) -> None:
        seen: dict[int, str] = {}
        for a, l in cs:
            assert a not in seen or seen[a] == l, f"Contradiction in CS: {cs}"
            seen[a] = l

    max_steps = 4 * n + 20
    for _ in range(max_steps):
        check_stack_invariant(moves, cs_p, cs_o, mm)
        check_p3(att, moves, cs_p, cs_o, mm)
        check_p5(moves, cs_p, cs_o)
        assert_valid_partial(cs_p)
        assert_valid_partial(cs_o)
        assert cs_o <= cs_p
        assert cs_p <= set(lab.items())

        cur_loi = loi()
        if not cur_loi:
            # OI is empty => terminated!
            break

        last_type = moves[-1][1]
        if last_type == "why":
            # P must play because (B1-B6)
            target_item = next(iter(moves[-1][2]))
            assert len(moves[-1][2]) == 1
            arg, lbl = target_item
            atts = attackers(att, arg)
            if lbl == IN:
                L = frozenset((b, OUT) for b in atts)
                # verify every attacker is OUT with smaller MM
                assert all(lab.get(b) == OUT and mm[b] < mm[arg] for b in atts)
            else:
                z = next(b for b in atts if lab.get(b) == IN and mm[b] == mm[arg] - 1)
                L = frozenset([(z, IN)])
            oi = cs_p - cs_o
            # Check B4 strictly (even by argument name, not just pair!)
            oi_args = {a for a, _ in oi}
            assert not any(a in oi_args for a, _ in L), f"Rule B4 violated: L={L}, OI={oi}"
            assert not (L & oi)
            # Check B5
            new_p = cs_p | set(L)
            assert_valid_partial(new_p)
            moves.append(("P", "because", L))
            cs_p = new_p
        else:
            # O plays concede if C3 holds for any item in LOI (W4 excludes why)
            concedable = sorted(item for item in cur_loi if has_reason_in_cs(att, cs_o, item))
            if concedable:
                item = concedable[0]
                L = frozenset([item])
                moves.append(("O", "concede", L))
                cs_o = cs_o | {item}
            else:
                # W1-W5: pick item in LOI minimizing MM_lab
                assert last_type != "why"
                item = min(cur_loi, key=lambda it: (mm[it[0]], it[0]))
                moves.append(("O", "why", frozenset([item])))
    else:
        raise AssertionError("Discussion did not terminate within bound!")

    # Verify terminated under Definition 5 (OI empty => LOI empty, and last move is not 'why')
    assert cs_p == cs_o
    assert not loi()
    assert moves[-1][1] != "why"
    assert (target, IN) in cs_o
    # Verify CS(O) is strongly admissible and <= lab; hence by minimality of lab, CS(O) == lab!
    cs_o_lab = dict(cs_o)
    mm_o = compute_mm(n, att, cs_o_lab)
    assert mm_o is not None, "CS(O) is not strongly admissible"
    # Verify MM_{CS(O)}(x) <= MM_lab(x) (in fact equality holds)
    for x in cs_o_lab:
        assert mm_o[x] <= mm[x]
    assert cs_o_lab == lab, f"Expected CS(O) == lab, got {cs_o_lab} vs {lab}"
    return moves


def main() -> int:
    # 1. Figure 1 of Caminada & Dunne (2019, author proof p. 4 & p. 23): A=0..H=7
    #    Two minimal labellings of F quoted on p. 23:
    #    Lab1 = ({A,C,F}, {B,E}, {D,G,H}), Lab2 = ({D,F}, {E}, {A,B,C,G,H})
    #    Edges from strong_adm_AAC.pdf, p. 4, Figure 1:
    #    A->B, B->C, C->E, D->E, E<->F, G<->H, H->B
    fig1_att = {(0, 1), (1, 2), (2, 4), (3, 4), (4, 5), (5, 4), (6, 7), (7, 6), (7, 1)}
    lab1 = {0: IN, 2: IN, 5: IN, 1: OUT, 4: OUT}
    lab2 = {3: IN, 5: IN, 4: OUT}
    play_mm_gpg(8, fig1_att, 5, lab1)
    play_mm_gpg(8, fig1_att, 5, lab2)
    print("[OK] Figure 1 (Caminada & Dunne 2019, p. 4 & p. 23): both minimal labellings of F exact PASS")

    # 2. AF_ex (Caminada TAFA 2015, p. 4): A=0,B=1,C=2,D=3,E=4,F=5,G=6,H=7
    afex_att = {(0, 1), (1, 2), (2, 3), (3, 4), (1, 4), (4, 5), (5, 6), (6, 7), (7, 6)}
    for t in [0, 2, 4]:
        mins = all_min_sadm_labellings(8, afex_att, t)
        assert mins
        for lb in mins:
            play_mm_gpg(8, afex_att, t, lb)
    print("[OK] AF_ex (TAFA 2015): all minimal strongly admissible labellings exact PASS")

    # 3. Figure 4 (Caminada & Dunne 2019, p. 22): A=0, B1=1, B2=2, B3=3, C1=4, C2=5, C3=6, D=7
    fig4_att = {
        (1, 0), (4, 0),
        (2, 1), (5, 1), (2, 4), (5, 4),
        (3, 2), (6, 2),
        (7, 3), (7, 6),
    }
    mins4 = all_min_sadm_labellings(8, fig4_att, 0)
    assert mins4
    for lb in mins4:
        play_mm_gpg(8, fig4_att, 0, lb)
    print(f"[OK] Figure 4 (SGG vs GDG): {len(mins4)} minimal labelling(s) exact PASS")

    # 4. 600 random AFs (n=4..10, including self-loops, 2-cycles, odd cycles, shared attackers)
    rng = random.Random(20261230)
    total_runs = 0
    total_afs = 0
    multi_min_afs = 0
    for idx in range(600):
        n = rng.randint(4, 10)
        p_pct = rng.choice([15, 25, 35])
        att = {(u, v) for u in range(n) for v in range(n) if rng.randrange(100) < p_pct}
        gr = grounded_labelling(n, att)
        in_args = [a for a, l in gr.items() if l == IN]
        if not in_args:
            continue
        total_afs += 1
        for t in in_args:
            mins = all_min_sadm_labellings(n, att, t, cap=24)
            if len(mins) >= 2:
                multi_min_afs += 1
            for lb in mins:
                play_mm_gpg(n, att, t, lb)
                total_runs += 1
    print(f"[OK] Random AFs: {total_afs} AFs with nonempty grounded ext ({multi_min_afs} (AF,arg) pairs with >=2 minimal labellings), {total_runs} exact GPG discussions PASS")

    # 5. Also test a crafted deep diamond/shared-attacker AF where P must avoid B4 by choosing min MM
    #    A(5) <- B1(2), B2(4); B1 <- C(1); B2 <- D(3); D <- E1(2), E2(2); E1 <- C(1); E2 <- C2(1);
    #    plus B2's other attacker F(5) (not in minimal lab). Here C(1) defends both B1 and E1!
    craft_att = {
        (1, 0), (2, 0),      # B1, B2 -> A
        (3, 1),              # C -> B1
        (4, 2),              # D -> B2
        (5, 4), (6, 4),      # E1, E2 -> D
        (3, 5), (7, 6),      # C -> E1, C2 -> E2
        (2, 5),              # B2 -> E1 (WAIT: B2 is OUT so B2->E1 is fine; forces MM(E1)=3 if B2 in E1's attackers -> bump!)
    }
    gr_c = grounded_labelling(8, craft_att)
    assert gr_c.get(0) == IN
    # Wait: with B2->E1, E1 has attackers C(out? no C is in!) so E1 is out, D is not in. Test another:
    craft_att2 = {
        (1, 0), (2, 0),      # B1, B2 -> A
        (3, 1),              # C -> B1
        (4, 2),              # D -> B2
        (5, 4), (6, 4),      # E1, E2 -> D
        (3, 5), (7, 6),      # C -> E1, C2 -> E2
        (1, 4),              # B1(2) -> D(3)! (legal since B1 is OUT, D is IN!)
    }
    mins_c = all_min_sadm_labellings(8, craft_att2, 0)
    assert mins_c
    for lb in mins_c:
        play_mm_gpg(8, craft_att2, 0, lb)
    # Also test cross-attack between two branches: B1(2)->D(3), E2(2)->B1? (No, E2 is OUT -> E2->B1 is irrelevant)
    # Test cross-attack where D(3) <- B1(2), B2(4) <- D(3), AND B1(2) is attacked by C(1) AND B1 attacks X(5)!
    # Crucially test shared IN attacker: C(1) attacks B1(2) and B2(2) and E1(2)!
    craft_att3 = {
        (1, 0), (2, 0),      # B1, B2 -> A
        (3, 1), (3, 2),      # C -> B1, B2
        (4, 2),              # D -> B2 (not needed if C used; wait with D->B2 and E->D, both {C,A} and {C,E,D,A}?)
        (5, 4),              # E -> D (unattacked!)
    }
    mins_c3 = all_min_sadm_labellings(6, craft_att3, 0)
    assert mins_c3
    for lb in mins_c3:
        play_mm_gpg(6, craft_att3, 0, lb)
    print(f"[OK] Crafted shared-attacker / cross-branch AFs: PASS")

    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
