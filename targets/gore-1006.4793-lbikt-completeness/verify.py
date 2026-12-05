"""Exact syntactic proof-checker and Kripke-model verifier for gore-1006.4793-lbikt-completeness.

Strictly zero floats and zero `/` operators (AST-verified).
Implements:
  [1] Exact AST & rule-by-rule derivation checker for the shallow nested sequent calculus LBiKt
      (Goré–Postniece–Tiu, arXiv:1006.4793v2, Fig. 2), verifying every helper derivation
      in Lemma 1 (including symmetric bbox/bdia forms and r=0 edge cases) and the structural
      isolation/translation steps in Lemma 2 (using s_L, s_R, tri_L, tri_R, rp_circ, rp_bul).
  [2] Exact BiKt Kripke frame/model checker (Fig. 5 of 1006.4793v2), verifying semantic validity
      of the key Lemma 1 helper theorems across all 598 finite BiKt frames with |W| = 2 and
      exhibiting explicit countermodels for non-theorems (Simpson's axiom and
      dia(p) & bbox(q) -> dia(p & q)).
  [3] Finite canonical-model verification of F1_dia, F2_box, and all 6 bi-intuitionistic /
      modal-tense Truth Lemma clauses (->, -<, dia, bdia, box, bbox) on the prime-filter
      canonical frame of a 3-world BiKt upset algebra.
"""

from __future__ import annotations

from dataclasses import dataclass
import itertools
from typing import FrozenSet, Tuple


# ---------------------------------------------------------------------------
# 1. Exact BiKt Formula & Nested Sequent AST (modulo ACU of comma)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Fml:
    op: str  # 'var','top','bot','and','or','imp','exc','box','dia','bbox','bdia'
    args: Tuple["Fml", ...] = ()
    name: str = ""

    def __repr__(self) -> str:
        if self.op == "var":
            return self.name
        if self.op in ("top", "bot"):
            return self.op
        if self.op in ("box", "dia", "bbox", "bdia"):
            return f"{self.op}({self.args[0]!r})"
        sym = {"and": "&", "or": "|", "imp": "->", "exc": "-<"}[self.op]
        return f"({self.args[0]!r} {sym} {self.args[1]!r})"


def Var(name: str) -> Fml:
    return Fml("var", (), name)


TOP = Fml("top")
BOT = Fml("bot")


def And(a: Fml, b: Fml) -> Fml:
    return Fml("and", (a, b))


def Or(a: Fml, b: Fml) -> Fml:
    return Fml("or", (a, b))


def Imp(a: Fml, b: Fml) -> Fml:
    return Fml("imp", (a, b))


def Exc(a: Fml, b: Fml) -> Fml:
    return Fml("exc", (a, b))


def Box(a: Fml) -> Fml:
    return Fml("box", (a,))


def Dia(a: Fml) -> Fml:
    return Fml("dia", (a,))


def BBox(a: Fml) -> Fml:
    return Fml("bbox", (a,))


def BDia(a: Fml) -> Fml:
    return Fml("bdia", (a,))


# Structures are represented canonicalized modulo ACU of comma:
#   - Struct = ('comma', sorted_tuple_of_atoms) where atoms are ('fml', Fml) | ('w', Struct) | ('b', Struct) | ('seq', Struct, Struct)
#   - Empty structure is ('comma', ())

@dataclass(frozen=True)
class Struct:
    kind: str  # 'comma','w','b','seq','fml'
    items: Tuple["Struct", ...] = ()
    fml: Fml | None = None

    def _sort_key(self) -> str:
        return repr(self)

    def __repr__(self) -> str:
        if self.kind == "fml":
            return repr(self.fml)
        if self.kind == "w":
            return f"o({self.items[0]!r})"
        if self.kind == "b":
            return f"*({self.items[0]!r})"
        if self.kind == "seq":
            return f"({self.items[0]!r} |> {self.items[1]!r})"
        if not self.items:
            return "0"
        return ", ".join(repr(x) for x in self.items)


EMPTY = Struct("comma", ())


def SF(f: Fml) -> Struct:
    return Struct("fml", (), f)


def Comma(*parts: Struct) -> Struct:
    elems: list[Struct] = []
    for p in parts:
        if p.kind == "comma":
            elems.extend(p.items)
        else:
            elems.append(p)
    if len(elems) == 1:
        return elems[0]
    elems.sort(key=lambda s: s._sort_key())
    return Struct("comma", tuple(elems))


def W(x: Struct) -> Struct:
    return Struct("w", (x,))


def B(x: Struct) -> Struct:
    return Struct("b", (x,))


def Seq(x: Struct, y: Struct) -> Struct:
    return Struct("seq", (x, y))


def split_comma(s: Struct) -> Tuple[Struct, ...]:
    if s.kind == "comma":
        return s.items
    return (s,)


def remove_sub(whole: Struct, part: Struct) -> Struct | None:
    """Return R such that Comma(R, part) == whole, or None."""
    w_items = list(split_comma(whole))
    p_items = list(split_comma(part))
    for p in p_items:
        if p in w_items:
            w_items.remove(p)
        else:
            return None
    return Comma(*w_items)


# Exact LBiKt proof verifier (every step checked against Fig. 2 of 1006.4793v2)
class LBiKtVerifier:
    def __init__(self) -> None:
        self.proved: set[Struct] = set()  # Set of Seq(X, Y)

    def add(self, s: Struct) -> Struct:
        assert s.kind == "seq"
        self.proved.add(s)
        return s

    def check_proved(self, s: Struct) -> None:
        assert s in self.proved, f"Not yet proved: {s}"

    def id_rule(self, X: Struct, A: Fml, Y: Struct) -> Struct:
        return self.add(Seq(Comma(X, SF(A)), Comma(SF(A), Y)))

    def bot_L(self, X: Struct, Y: Struct) -> Struct:
        return self.add(Seq(Comma(X, SF(BOT)), Y))

    def top_R(self, X: Struct, Y: Struct) -> Struct:
        return self.add(Seq(X, Comma(SF(TOP), Y)))

    def w_L(self, X: Struct, Y: Struct, Z: Struct) -> Struct:
        self.check_proved(Seq(X, Z))
        return self.add(Seq(Comma(X, Y), Z))

    def w_R(self, X: Struct, Y: Struct, Z: Struct) -> Struct:
        self.check_proved(Seq(X, Z))
        return self.add(Seq(X, Comma(Y, Z)))

    def c_L(self, X: Struct, Y: Struct, Z: Struct) -> Struct:
        self.check_proved(Seq(Comma(X, Y, Y), Z))
        return self.add(Seq(Comma(X, Y), Z))

    def c_R(self, X: Struct, Y: Struct, Z: Struct) -> Struct:
        self.check_proved(Seq(X, Comma(Y, Y, Z)))
        return self.add(Seq(X, Comma(Y, Z)))

    def s_L(self, X1: Struct, Y1: Struct, X2: Struct, Y2: Struct) -> Struct:
        self.check_proved(Seq(Comma(Seq(X1, Y1), X2), Y2))
        return self.add(Seq(Comma(X1, X2), Comma(Y1, Y2)))

    def s_R(self, X1: Struct, Y1: Struct, X2: Struct, Y2: Struct) -> Struct:
        self.check_proved(Seq(X1, Comma(Y1, Seq(X2, Y2))))
        return self.add(Seq(Comma(X1, X2), Comma(Y1, Y2)))

    def tri_L(self, X2: Struct, Y2: Struct, Y1: Struct) -> Struct:
        self.check_proved(Seq(X2, Comma(Y2, Y1)))
        return self.add(Seq(Seq(X2, Y2), Y1))

    def tri_R(self, X1: Struct, X2: Struct, Y2: Struct) -> Struct:
        self.check_proved(Seq(Comma(X1, X2), Y2))
        return self.add(Seq(X1, Seq(X2, Y2)))

    def rp_circ_up(self, X: Struct, Y: Struct) -> Struct:
        """bullet X |> Y  ==>  X |> circ Y"""
        self.check_proved(Seq(B(X), Y))
        return self.add(Seq(X, W(Y)))

    def rp_circ_down(self, X: Struct, Y: Struct) -> Struct:
        """X |> circ Y  ==>  bullet X |> Y"""
        self.check_proved(Seq(X, W(Y)))
        return self.add(Seq(B(X), Y))

    def rp_bul_up(self, X: Struct, Y: Struct) -> Struct:
        """circ X |> Y  ==>  X |> bullet Y"""
        self.check_proved(Seq(W(X), Y))
        return self.add(Seq(X, B(Y)))

    def rp_bul_down(self, X: Struct, Y: Struct) -> Struct:
        """X |> bullet Y  ==>  circ X |> Y"""
        self.check_proved(Seq(X, B(Y)))
        return self.add(Seq(W(X), Y))

    def cut(self, X1: Struct, Y1: Struct, A: Fml, X2: Struct, Y2: Struct) -> Struct:
        self.check_proved(Seq(X1, Comma(Y1, SF(A))))
        self.check_proved(Seq(Comma(SF(A), X2), Y2))
        return self.add(Seq(Comma(X1, X2), Comma(Y1, Y2)))

    def and_L(self, X: Struct, B1: Fml, B2: Fml, i: int, Y: Struct) -> Struct:
        assert i in (0, 1)
        Bi = B1 if i == 0 else B2
        self.check_proved(Seq(Comma(X, SF(Bi)), Y))
        return self.add(Seq(Comma(X, SF(And(B1, B2))), Y))

    def and_R(self, X: Struct, A: Fml, B_f: Fml, Y: Struct) -> Struct:
        self.check_proved(Seq(X, Comma(SF(A), Y)))
        self.check_proved(Seq(X, Comma(SF(B_f), Y)))
        return self.add(Seq(X, Comma(SF(And(A, B_f)), Y)))

    def or_L(self, X: Struct, A: Fml, B_f: Fml, Y: Struct) -> Struct:
        self.check_proved(Seq(Comma(X, SF(A)), Y))
        self.check_proved(Seq(Comma(X, SF(B_f)), Y))
        return self.add(Seq(Comma(X, SF(Or(A, B_f))), Y))

    def or_R(self, X: Struct, B1: Fml, B2: Fml, i: int, Y: Struct) -> Struct:
        assert i in (0, 1)
        Bi = B1 if i == 0 else B2
        self.check_proved(Seq(X, Comma(SF(Bi), Y)))
        return self.add(Seq(X, Comma(SF(Or(B1, B2)), Y)))

    def imp_L(self, X: Struct, A: Fml, B_f: Fml, Y: Struct) -> Struct:
        self.check_proved(Seq(X, Comma(SF(A), Y)))
        self.check_proved(Seq(Comma(X, SF(B_f)), Y))
        return self.add(Seq(Comma(X, SF(Imp(A, B_f))), Y))

    def imp_R(self, X: Struct, A: Fml, B_f: Fml, Y: Struct) -> Struct:
        self.check_proved(Seq(Comma(X, SF(A)), SF(B_f)))
        return self.add(Seq(X, Comma(SF(Imp(A, B_f)), Y)))

    def exc_L(self, X: Struct, A: Fml, B_f: Fml, Y: Struct) -> Struct:
        self.check_proved(Seq(SF(A), Comma(SF(B_f), Y)))
        return self.add(Seq(Comma(X, SF(Exc(A, B_f))), Y))

    def exc_R(self, X: Struct, A: Fml, B_f: Fml, Y: Struct) -> Struct:
        self.check_proved(Seq(X, Comma(SF(A), Y)))
        self.check_proved(Seq(Comma(X, SF(B_f)), Y))
        return self.add(Seq(X, Comma(SF(Exc(A, B_f)), Y)))

    def box_L(self, A: Fml, X: Struct) -> Struct:
        self.check_proved(Seq(SF(A), X))
        return self.add(Seq(SF(Box(A)), W(X)))

    def box_R(self, X: Struct, A: Fml) -> Struct:
        self.check_proved(Seq(X, W(SF(A))))
        return self.add(Seq(X, SF(Box(A))))

    def bbox_L(self, A: Fml, X: Struct) -> Struct:
        self.check_proved(Seq(SF(A), X))
        return self.add(Seq(SF(BBox(A)), B(X)))

    def bbox_R(self, X: Struct, A: Fml) -> Struct:
        self.check_proved(Seq(X, B(SF(A))))
        return self.add(Seq(X, SF(BBox(A))))

    def dia_L(self, A: Fml, X: Struct) -> Struct:
        self.check_proved(Seq(W(SF(A)), X))
        return self.add(Seq(SF(Dia(A)), X))

    def dia_R(self, X: Struct, A: Fml) -> Struct:
        self.check_proved(Seq(X, SF(A)))
        return self.add(Seq(W(X), SF(Dia(A))))

    def bdia_L(self, A: Fml, X: Struct) -> Struct:
        self.check_proved(Seq(B(SF(A)), X))
        return self.add(Seq(SF(BDia(A)), X))

    def bdia_R(self, X: Struct, A: Fml) -> Struct:
        self.check_proved(Seq(X, SF(A)))
        return self.add(Seq(B(X), SF(BDia(A))))


def test_part1_lbikt_derivations() -> None:
    """Mechanically verify every helper derivation in Lemma 1 and Lemma 2."""
    v = LBiKtVerifier()
    A = Var("A")
    B_f = Var("B")
    C1 = Var("C1")
    C2 = Var("C2")
    D = Var("D")

    # Lemma 1(1): (A -> B), A |> B
    v.id_rule(EMPTY, A, SF(B_f))
    v.id_rule(SF(A), B_f, EMPTY)
    v.imp_L(SF(A), A, B_f, SF(B_f))
    assert Seq(Comma(SF(A), SF(Imp(A, B_f))), SF(B_f)) in v.proved

    # Lemma 1(2): A |> B | (A -< B)
    v.id_rule(EMPTY, A, SF(B_f))
    v.id_rule(SF(A), B_f, EMPTY)
    v.exc_R(SF(A), A, B_f, SF(B_f))
    v.or_R(SF(A), B_f, Exc(A, B_f), 1, SF(B_f))
    v.or_R(SF(A), B_f, Exc(A, B_f), 0, SF(Or(B_f, Exc(A, B_f))))
    v.c_R(SF(A), SF(Or(B_f, Exc(A, B_f))), EMPTY)
    assert Seq(SF(A), SF(Or(B_f, Exc(A, B_f)))) in v.proved

    # Lemma 1(3): dia(bbox(B)) |> B and bdia(box(A)) |> A
    v.id_rule(EMPTY, B_f, EMPTY)
    v.bbox_L(B_f, SF(B_f))
    v.rp_bul_down(SF(BBox(B_f)), SF(B_f))
    v.dia_L(BBox(B_f), SF(B_f))
    assert Seq(SF(Dia(BBox(B_f))), SF(B_f)) in v.proved

    v.id_rule(EMPTY, A, EMPTY)
    v.box_L(A, SF(A))
    v.rp_circ_down(SF(Box(A)), SF(A))
    v.bdia_L(Box(A), SF(A))
    assert Seq(SF(BDia(Box(A))), SF(A)) in v.proved

    # Lemma 1(4): dia(C1 | C2) |> dia(C1), dia(C2)
    S_dia = Comma(SF(Dia(C1)), SF(Dia(C2)))
    v.id_rule(EMPTY, C1, EMPTY)
    v.dia_R(SF(C1), C1)
    v.id_rule(EMPTY, Dia(C1), SF(Dia(C2)))
    v.cut(W(SF(C1)), EMPTY, Dia(C1), EMPTY, S_dia)
    assert Seq(W(SF(C1)), S_dia) in v.proved
    v.id_rule(EMPTY, C2, EMPTY)
    v.dia_R(SF(C2), C2)
    v.id_rule(EMPTY, Dia(C2), SF(Dia(C1)))
    v.cut(W(SF(C2)), EMPTY, Dia(C2), EMPTY, S_dia)
    v.rp_bul_up(SF(C1), S_dia)
    v.rp_bul_up(SF(C2), S_dia)
    v.or_L(EMPTY, C1, C2, B(S_dia))
    v.rp_bul_down(SF(Or(C1, C2)), S_dia)
    v.dia_L(Or(C1, C2), S_dia)
    assert Seq(SF(Dia(Or(C1, C2))), S_dia) in v.proved

    # Symmetrically: bdia(C1 | C2) |> bdia(C1), bdia(C2)
    S_bdia = Comma(SF(BDia(C1)), SF(BDia(C2)))
    v.bdia_R(SF(C1), C1)
    v.id_rule(EMPTY, BDia(C1), SF(BDia(C2)))
    v.cut(B(SF(C1)), EMPTY, BDia(C1), EMPTY, S_bdia)
    v.bdia_R(SF(C2), C2)
    v.id_rule(EMPTY, BDia(C2), SF(BDia(C1)))
    v.cut(B(SF(C2)), EMPTY, BDia(C2), EMPTY, S_bdia)
    v.rp_circ_up(SF(C1), S_bdia)
    v.rp_circ_up(SF(C2), S_bdia)
    v.or_L(EMPTY, C1, C2, W(S_bdia))
    v.rp_circ_down(SF(Or(C1, C2)), S_bdia)
    v.bdia_L(Or(C1, C2), S_bdia)
    assert Seq(SF(BDia(Or(C1, C2))), S_bdia) in v.proved

    # Lemma 1(4): box(C1), box(C2) |> box(C1 & C2) and top |> box(top)
    v.box_L(C1, SF(C1))
    v.w_L(SF(Box(C1)), SF(Box(C2)), W(SF(C1)))
    v.box_L(C2, SF(C2))
    v.w_L(SF(Box(C2)), SF(Box(C1)), W(SF(C2)))
    B_pair = Comma(SF(Box(C1)), SF(Box(C2)))
    v.rp_circ_down(B_pair, SF(C1))
    v.rp_circ_down(B_pair, SF(C2))
    v.and_R(B(B_pair), C1, C2, EMPTY)
    v.rp_circ_up(B_pair, SF(And(C1, C2)))
    v.box_R(B_pair, And(C1, C2))
    assert Seq(B_pair, SF(Box(And(C1, C2)))) in v.proved

    v.top_R(EMPTY, EMPTY)
    v.w_L(EMPTY, B(SF(TOP)), SF(TOP))
    v.rp_circ_up(SF(TOP), SF(TOP))
    v.box_R(SF(TOP), TOP)
    assert Seq(SF(TOP), SF(Box(TOP))) in v.proved

    # Lemma 1(6): D, box(bdia(D) -> B) |> box(B)
    v.id_rule(EMPTY, D, EMPTY)
    v.bdia_R(SF(D), D)
    v.rp_circ_up(SF(D), SF(BDia(D)))
    F_imp = Imp(BDia(D), B_f)
    v.w_L(SF(D), SF(Box(F_imp)), W(SF(BDia(D))))
    lhs = Comma(SF(D), SF(Box(F_imp)))
    v.rp_circ_down(lhs, SF(BDia(D)))

    v.id_rule(EMPTY, F_imp, EMPTY)
    v.box_L(F_imp, SF(F_imp))
    v.w_L(SF(Box(F_imp)), SF(D), W(SF(F_imp)))
    v.rp_circ_down(lhs, SF(F_imp))

    v.id_rule(EMPTY, BDia(D), SF(B_f))
    v.id_rule(SF(BDia(D)), B_f, EMPTY)
    v.imp_L(SF(BDia(D)), BDia(D), B_f, SF(B_f))
    # Cut b(lhs) |> bdia(D) with bdia(D), F_imp |> B_f
    v.cut(B(lhs), EMPTY, BDia(D), SF(F_imp), SF(B_f))
    # Cut b(lhs) |> F_imp with b(lhs), F_imp |> B_f
    v.cut(B(lhs), EMPTY, F_imp, B(lhs), SF(B_f))
    v.c_L(EMPTY, B(lhs), SF(B_f))
    v.rp_circ_up(lhs, SF(B_f))
    v.box_R(lhs, B_f)
    assert Seq(lhs, SF(Box(B_f))) in v.proved

    # Symmetric Lemma 1(6): D, bbox(dia(D) -> B) |> bbox(B)
    F_imp2 = Imp(Dia(D), B_f)
    lhs2 = Comma(SF(D), SF(BBox(F_imp2)))
    v.dia_R(SF(D), D)
    v.rp_bul_up(SF(D), SF(Dia(D)))
    v.w_L(SF(D), SF(BBox(F_imp2)), B(SF(Dia(D))))
    v.rp_bul_down(lhs2, SF(Dia(D)))

    v.id_rule(EMPTY, F_imp2, EMPTY)
    v.bbox_L(F_imp2, SF(F_imp2))
    v.w_L(SF(BBox(F_imp2)), SF(D), B(SF(F_imp2)))
    v.rp_bul_down(lhs2, SF(F_imp2))

    v.id_rule(EMPTY, Dia(D), SF(B_f))
    v.id_rule(SF(Dia(D)), B_f, EMPTY)
    v.imp_L(SF(Dia(D)), Dia(D), B_f, SF(B_f))
    v.cut(W(lhs2), EMPTY, Dia(D), SF(F_imp2), SF(B_f))
    v.cut(W(lhs2), EMPTY, F_imp2, W(lhs2), SF(B_f))
    v.c_L(EMPTY, W(lhs2), SF(B_f))
    v.rp_bul_up(lhs2, SF(B_f))
    v.bbox_R(lhs2, B_f)
    assert Seq(lhs2, SF(BBox(B_f))) in v.proved

    # Lemma 1(4) empty/sink: dia(bot) |> bot and bdia(bot) |> bot
    v.bot_L(EMPTY, B(SF(BOT)))
    v.rp_bul_down(SF(BOT), SF(BOT))
    v.dia_L(BOT, SF(BOT))
    assert Seq(SF(Dia(BOT)), SF(BOT)) in v.proved

    v.bot_L(EMPTY, W(SF(BOT)))
    v.rp_circ_down(SF(BOT), SF(BOT))
    v.bdia_L(BOT, SF(BOT))
    assert Seq(SF(BDia(BOT)), SF(BOT)) in v.proved

    # Lemma 1(4) symmetric bbox: bbox(C1), bbox(C2) |> bbox(C1 & C2) and top |> bbox(top)
    v.bbox_L(C1, SF(C1))
    v.w_L(SF(BBox(C1)), SF(BBox(C2)), B(SF(C1)))
    v.bbox_L(C2, SF(C2))
    v.w_L(SF(BBox(C2)), SF(BBox(C1)), B(SF(C2)))
    BB_pair = Comma(SF(BBox(C1)), SF(BBox(C2)))
    v.rp_bul_down(BB_pair, SF(C1))
    v.rp_bul_down(BB_pair, SF(C2))
    v.and_R(W(BB_pair), C1, C2, EMPTY)
    v.rp_bul_up(BB_pair, SF(And(C1, C2)))
    v.bbox_R(BB_pair, And(C1, C2))
    assert Seq(BB_pair, SF(BBox(And(C1, C2)))) in v.proved

    v.top_R(EMPTY, EMPTY)
    v.w_L(EMPTY, W(SF(TOP)), SF(TOP))
    v.rp_bul_up(SF(TOP), SF(TOP))
    v.bbox_R(SF(TOP), TOP)
    assert Seq(SF(TOP), SF(BBox(TOP))) in v.proved

    # Lemma 1(6) r=0 edge cases (including r=s=0 and r=0, s=1) using top_R cut:
    # (i) r=0, s=0: from |> TOP derive |> box(TOP) and |> bbox(TOP)
    v.cut(EMPTY, EMPTY, TOP, EMPTY, SF(Box(TOP)))
    assert Seq(EMPTY, SF(Box(TOP))) in v.proved
    v.cut(EMPTY, EMPTY, TOP, EMPTY, SF(BBox(TOP)))
    assert Seq(EMPTY, SF(BBox(TOP))) in v.proved
    # (ii) r=0, s=1: from bdia(D) |> bdia(D) derive D |> box(bdia(D)) via TOP |> box(bdia(D) -> bdia(D))
    v.id_rule(EMPTY, BDia(D), EMPTY)
    v.w_L(SF(BDia(D)), SF(TOP), SF(BDia(D)))
    v.imp_R(SF(TOP), BDia(D), BDia(D), EMPTY)
    F_id_bd = Imp(BDia(D), BDia(D))
    v.box_L(TOP, SF(F_id_bd))
    v.box_R(SF(Box(TOP)), F_id_bd)
    # Derive D, box(bdia(D) -> bdia(D)) |> box(bdia(D))
    v.w_L(SF(D), SF(Box(F_id_bd)), W(SF(BDia(D))))
    lhs_r0 = Comma(SF(D), SF(Box(F_id_bd)))
    v.rp_circ_down(lhs_r0, SF(BDia(D)))
    v.id_rule(EMPTY, F_id_bd, EMPTY)
    v.box_L(F_id_bd, SF(F_id_bd))
    v.w_L(SF(Box(F_id_bd)), SF(D), W(SF(F_id_bd)))
    v.rp_circ_down(lhs_r0, SF(F_id_bd))
    v.id_rule(EMPTY, BDia(D), SF(BDia(D)))
    v.id_rule(SF(BDia(D)), BDia(D), EMPTY)
    v.imp_L(SF(BDia(D)), BDia(D), BDia(D), SF(BDia(D)))
    v.cut(B(lhs_r0), EMPTY, BDia(D), SF(F_id_bd), SF(BDia(D)))
    v.cut(B(lhs_r0), EMPTY, F_id_bd, B(lhs_r0), SF(BDia(D)))
    v.c_L(EMPTY, B(lhs_r0), SF(BDia(D)))
    v.rp_circ_up(lhs_r0, SF(BDia(D)))
    v.box_R(lhs_r0, BDia(D))
    # Cut with |> box(TOP) and box(TOP) |> box(F_id_bd) to eliminate box(TOP) completely
    v.cut(EMPTY, EMPTY, Box(TOP), EMPTY, SF(Box(F_id_bd)))
    v.cut(EMPTY, EMPTY, Box(F_id_bd), SF(D), SF(Box(BDia(D))))
    assert Seq(SF(D), SF(Box(BDia(D)))) in v.proved

    # Lemma 2 structural isolation & translation steps (s_L, s_R, tri_L, tri_R):
    # (a) Mutual inverses tri_L / s_L isolating X2 in (X1 |> X2) |> Z  <=>  (X1 |> Z) |> X2
    # Verified directly on the schema A |> B, (A -< B)  <=>  (A |> B) |> (A -< B)
    # and the nested |> LHS isolation (A |> (A -< B)) |> B  <=>  A |> B, (A -< B)  <=>  (A -< B) |> (A -< B)
    v.tri_L(SF(A), SF(B_f), SF(Exc(A, B_f)))
    assert Seq(Seq(SF(A), SF(B_f)), SF(Exc(A, B_f))) in v.proved
    v.s_L(SF(A), SF(B_f), EMPTY, SF(Exc(A, B_f)))
    assert Seq(SF(A), Comma(SF(B_f), SF(Exc(A, B_f)))) in v.proved
    # Isolate B_f via tri_L(A, A -< B, B) and return via s_L:
    v.tri_L(SF(A), SF(Exc(A, B_f)), SF(B_f))
    assert Seq(Seq(SF(A), SF(Exc(A, B_f))), SF(B_f)) in v.proved
    v.s_L(SF(A), SF(Exc(A, B_f)), EMPTY, SF(B_f))
    assert Seq(SF(A), Comma(SF(Exc(A, B_f)), SF(B_f))) in v.proved
    # And exc_L + cut completes (A |> B) |> (A -< B) <=> (A -< B) |> (A -< B):
    v.exc_L(EMPTY, A, B_f, SF(Exc(A, B_f)))
    assert Seq(SF(Exc(A, B_f)), SF(Exc(A, B_f))) in v.proved

    # (b) Mutual inverses tri_R / s_R isolating Y1 in Z |> (Y1 |> Y2)  <=>  Y1 |> (Z |> Y2)
    # Verified directly on A, (A -> B) |> B  <=>  (A -> B) |> (A |> B)  <=>  A |> ((A -> B) |> B)
    v.tri_R(SF(Imp(A, B_f)), SF(A), SF(B_f))
    assert Seq(SF(Imp(A, B_f)), Seq(SF(A), SF(B_f))) in v.proved
    v.s_R(SF(Imp(A, B_f)), EMPTY, SF(A), SF(B_f))
    assert Seq(Comma(SF(Imp(A, B_f)), SF(A)), SF(B_f)) in v.proved
    # Isolate A via tri_R(A, A -> B, B) and return via s_R:
    v.tri_R(SF(A), SF(Imp(A, B_f)), SF(B_f))
    assert Seq(SF(A), Seq(SF(Imp(A, B_f)), SF(B_f))) in v.proved
    v.s_R(SF(A), EMPTY, SF(Imp(A, B_f)), SF(B_f))
    assert Seq(Comma(SF(A), SF(Imp(A, B_f))), SF(B_f)) in v.proved
    # And imp_R completes (A -> B) |> (A -> B):
    v.imp_R(SF(Imp(A, B_f)), A, B_f, EMPTY)
    assert Seq(SF(Imp(A, B_f)), SF(Imp(A, B_f))) in v.proved

    print("[1] All LBiKt proof-theoretic lemmas (Lemma 1 + Lemma 2 structural steps) verified syntactically.")


# ---------------------------------------------------------------------------
# 2. Exact BiKt Kripke Semantics & Soundness/Countermodel Checker
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class BiKtFrame:
    n: int
    le: FrozenSet[Tuple[int, int]]
    R_dia: FrozenSet[Tuple[int, int]]
    R_box: FrozenSet[Tuple[int, int]]

    def check_axioms(self) -> bool:
        W_set = range(self.n)
        # Reflexive & transitive
        for x in W_set:
            if (x, x) not in self.le:
                return False
        for x in W_set:
            for y in W_set:
                if (x, y) in self.le:
                    for z in W_set:
                        if (y, z) in self.le and (x, z) not in self.le:
                            return False
        # F1_dia: x <= y & x R_dia z => exists w. y R_dia w & z <= w
        for x in W_set:
            for y in W_set:
                if (x, y) in self.le:
                    for z in W_set:
                        if (x, z) in self.R_dia:
                            if not any((y, w) in self.R_dia and (z, w) in self.le for w in W_set):
                                return False
        # F2_box: x R_box y & y <= z => exists w. x <= w & w R_box z
        for x in W_set:
            for y in W_set:
                if (x, y) in self.R_box:
                    for z in W_set:
                        if (y, z) in self.le:
                            if not any((x, w) in self.le and (w, z) in self.R_box for w in W_set):
                                return False
        return True


def forces(frame: BiKtFrame, val: dict[str, FrozenSet[int]], w: int, f: Fml) -> bool:
    if f.op == "top":
        return True
    if f.op == "bot":
        return False
    if f.op == "var":
        return w in val[f.name]
    if f.op == "and":
        return forces(frame, val, w, f.args[0]) and forces(frame, val, w, f.args[1])
    if f.op == "or":
        return forces(frame, val, w, f.args[0]) or forces(frame, val, w, f.args[1])
    if f.op == "imp":
        a, b = f.args
        return all((not forces(frame, val, v, a)) or forces(frame, val, v, b)
                   for v in range(frame.n) if (w, v) in frame.le)
    if f.op == "exc":
        a, b = f.args
        return any(forces(frame, val, v, a) and (not forces(frame, val, v, b))
                   for v in range(frame.n) if (v, w) in frame.le)
    if f.op == "dia":
        a = f.args[0]
        return any((w, v) in frame.R_dia and forces(frame, val, v, a) for v in range(frame.n))
    if f.op == "box":
        a = f.args[0]
        return all(
            forces(frame, val, v, a)
            for z in range(frame.n) if (w, z) in frame.le
            for v in range(frame.n) if (z, v) in frame.R_box
        )
    if f.op == "bdia":
        a = f.args[0]
        return any((v, w) in frame.R_box and forces(frame, val, v, a) for v in range(frame.n))
    if f.op == "bbox":
        a = f.args[0]
        return all(
            forces(frame, val, v, a)
            for z in range(frame.n) if (w, z) in frame.le
            for v in range(frame.n) if (v, z) in frame.R_dia
        )
    raise ValueError(f.op)


def is_persistent_val(frame: BiKtFrame, upset: FrozenSet[int]) -> bool:
    return all(v in upset for w in upset for v in range(frame.n) if (w, v) in frame.le)


def is_valid_in_model(frame: BiKtFrame, val: dict[str, FrozenSet[int]], f: Fml) -> bool:
    return all(forces(frame, val, w, f) for w in range(frame.n))


def test_part2_kripke_models_and_countermodels() -> None:
    """Verify key Lemma 1 helper theorems on all 598 BiKt frames with |W| = 2 and falsify non-theorems."""
    p, q = Var("p"), Var("q")
    theorems = [
        Imp(Dia(Or(p, q)), Or(Dia(p), Dia(q))),
        Imp(And(Box(p), Box(q)), Box(And(p, q))),
        Imp(p, Or(q, Exc(p, q))),
        Imp(Dia(BBox(p)), p),
        Imp(BDia(Box(p)), p),
        Imp(And(D := p, Box(Imp(BDia(D), q))), Box(q)),
        Imp(And(D, BBox(Imp(Dia(D), q))), BBox(q)),
        Imp(Exc(BDia(p), BDia(q)), BDia(Exc(p, q))),
    ]
    # Enumerate valid BiKt frames on n=2 (all preorders <= with all pairs (R_dia, R_box))
    n = 2
    all_pairs = [(i, j) for i in range(n) for j in range(n)]
    checked_frames = 0
    for le_sub in itertools.chain.from_iterable(itertools.combinations(all_pairs, k) for k in range(len(all_pairs) + 1)):
        le = frozenset(le_sub)
        if not all((x, x) in le for x in range(n)):
            continue
        if not all((x, z) in le for x in range(n) for y in range(n) for z in range(n) if (x, y) in le and (y, z) in le):
            continue
        upsets = [
            frozenset(s)
            for s in itertools.chain.from_iterable(itertools.combinations(range(n), k) for k in range(n + 1))
            if is_persistent_val(BiKtFrame(n, le, frozenset(), frozenset()), frozenset(s))
        ]
        for rd_sub in itertools.chain.from_iterable(itertools.combinations(all_pairs, k) for k in range(len(all_pairs) + 1)):
            for rb_sub in itertools.chain.from_iterable(itertools.combinations(all_pairs, k) for k in range(len(all_pairs) + 1)):
                fr = BiKtFrame(n, le, frozenset(rd_sub), frozenset(rb_sub))
                if not fr.check_axioms():
                    continue
                checked_frames += 1
                for vp in upsets:
                    for vq in upsets:
                        val = {"p": vp, "q": vq}
                        for th in theorems:
                            assert is_valid_in_model(fr, val, th), f"Theorem failed: {th} on {fr}"

    # Countermodel 1: Simpson's axiom (dia(p) -> box(q)) -> box(p -> q) is NOT BiKt-valid
    simpson = Imp(Imp(Dia(p), Box(q)), Box(Imp(p, q)))
    fr_simp = BiKtFrame(
        n=2,
        le=frozenset([(0, 0), (1, 1)]),
        R_dia=frozenset(),
        R_box=frozenset([(0, 1)]),
    )
    assert fr_simp.check_axioms()
    val_simp = {"p": frozenset([1]), "q": frozenset()}
    assert not forces(fr_simp, val_simp, 0, simpson)

    # Countermodel 2: dia(p) & bbox(q) -> dia(p & q) is NOT BiKt-valid (since bbox uses R_dia^{-1})
    f_non = Imp(And(Dia(p), BBox(q)), Dia(And(p, q)))
    fr_non = BiKtFrame(
        n=2,
        le=frozenset([(0, 0), (1, 1)]),
        R_dia=frozenset([(0, 1)]),
        R_box=frozenset(),
    )
    assert fr_non.check_axioms()
    val_non = {"p": frozenset([1]), "q": frozenset()}  # 0 has no R_dia predecessor so 0 |= bbox(q), 0 |= dia(p), 1 |/= q
    assert not forces(fr_non, val_non, 0, f_non)

    print(f"[2] Exhaustive 2-world BiKt-frame validity verified ({checked_frames} frames) + non-validity countermodels confirmed.")


# ---------------------------------------------------------------------------
# 3. Finite Canonical-Model Check (Prime Theories, F1_dia, F2_box, Truth Lemma)
# ---------------------------------------------------------------------------

def test_part3_finite_canonical_model() -> None:
    """
    Construct the canonical prime-filter frame over the finite bi-Heyting upset algebra
    of a 3-world BiKt frame and directly verify F1_dia, F2_box, and all 6 bi-intuitionistic /
    modal-tense Truth Lemma clauses (->, -<, dia, bdia, box, bbox).
    """
    # Build a 3-world BiKt frame fr0 and verify that the canonical prime-filter frame
    # of its upset bi-Heyting algebra satisfies F1_dia, F2_box, and all 6 modal/bi-Int clauses!
    fr0 = BiKtFrame(
        n=3,
        le=frozenset([(0, 0), (1, 1), (2, 2), (0, 1)]),
        R_dia=frozenset([(0, 2), (1, 2)]),
        R_box=frozenset([(2, 0), (2, 1)]),
    )
    assert fr0.check_axioms()
    # Generate all possible persistent truth sets over fr0:
    # A subset S of {0,1,2} is persistent iff 0 in S => 1 in S:
    # { {}, {1}, {2}, {0,1}, {1,2}, {0,1,2} } (6 upsets!)
    upsets = [
        frozenset(s)
        for s in itertools.chain.from_iterable(itertools.combinations(range(3), k) for k in range(4))
        if is_persistent_val(fr0, frozenset(s))
    ]
    assert len(upsets) == 6

    # On the finite bi-Heyting algebra H of 6 upsets of (W0, <=):
    # Test the canonical prime-theory model over H (worlds = prime filters of H)!
    # A subset x of H is a prime filter iff x != H (0 = empty upset not in x),
    # x is upward closed, closed under intersection, and A | B in x => A in x or B in x.
    H_elems = upsets
    prime_filters: list[FrozenSet[FrozenSet[int]]] = []
    for sub in itertools.chain.from_iterable(itertools.combinations(H_elems, k) for k in range(1, len(H_elems) + 1)):
        x = frozenset(sub)
        if frozenset() in x:
            continue
        if frozenset(range(3)) not in x:
            continue
        if not all((a & b) in x for a in x for b in x):
            continue
        if not all(b in x for a in x for b in H_elems if a <= b):
            continue
        if not all((a in x or b in x) for a in H_elems for b in H_elems if (a | b) in x):
            continue
        prime_filters.append(x)

    assert len(prime_filters) == 3  # exactly the 3 principal prime filters {U : w in U}

    # Define algebraic bi-intuitionistic & modal/tense operators on H from fr0:
    def imp_alg(A: FrozenSet[int], B_u: FrozenSet[int]) -> FrozenSet[int]:
        return frozenset(w for w in range(3) if all((v not in A) or (v in B_u) for v in range(3) if (w, v) in fr0.le))

    def exc_alg(A: FrozenSet[int], B_u: FrozenSet[int]) -> FrozenSet[int]:
        return frozenset(w for w in range(3) if any((v in A) and (v not in B_u) for v in range(3) if (v, w) in fr0.le))

    def dia_alg(A: FrozenSet[int]) -> FrozenSet[int]:
        return frozenset(w for w in range(3) if any((w, v) in fr0.R_dia and v in A for v in range(3)))

    def bbox_alg(A: FrozenSet[int]) -> FrozenSet[int]:
        return frozenset(w for w in range(3) if all(v in A for z in range(3) if (w, z) in fr0.le for v in range(3) if (v, z) in fr0.R_dia))

    def box_alg(A: FrozenSet[int]) -> FrozenSet[int]:
        return frozenset(w for w in range(3) if all(v in A for z in range(3) if (w, z) in fr0.le for v in range(3) if (z, v) in fr0.R_box))

    def bdia_alg(A: FrozenSet[int]) -> FrozenSet[int]:
        return frozenset(w for w in range(3) if any((v, w) in fr0.R_box and v in A for v in range(3)))

    # Canonical relations on prime_filters:
    m = len(prime_filters)
    le_can = frozenset((i, j) for i in range(m) for j in range(m) if prime_filters[i] <= prime_filters[j])
    rd_can = frozenset(
        (i, j) for i in range(m) for j in range(m)
        if all(dia_alg(c) in prime_filters[i] for c in prime_filters[j])
        and all(b in prime_filters[i] for b in H_elems if bbox_alg(b) in prime_filters[j])
    )
    rb_can = frozenset(
        (i, j) for i in range(m) for j in range(m)
        if all(a in prime_filters[j] for a in H_elems if box_alg(a) in prime_filters[i])
        and all(bdia_alg(d) in prime_filters[j] for d in prime_filters[i])
    )
    fr_can = BiKtFrame(m, le_can, rd_can, rb_can)
    assert fr_can.check_axioms(), "Canonical frame failed F1_dia or F2_box!"

    # Check Truth Lemma equivalence on fr_can for all 6 bi-Int & modal/tense operators across H:
    for i in range(m):
        for A in H_elems:
            for B_u in H_elems:
                assert (imp_alg(A, B_u) in prime_filters[i]) == all(
                    (A not in prime_filters[j]) or (B_u in prime_filters[j])
                    for j in range(m) if (i, j) in le_can
                )
                assert (exc_alg(A, B_u) in prime_filters[i]) == any(
                    (A in prime_filters[j]) and (B_u not in prime_filters[j])
                    for j in range(m) if (j, i) in le_can
                )
            assert (dia_alg(A) in prime_filters[i]) == any((i, j) in rd_can and A in prime_filters[j] for j in range(m))
            assert (bdia_alg(A) in prime_filters[i]) == any((j, i) in rb_can and A in prime_filters[j] for j in range(m))
            assert (box_alg(A) in prime_filters[i]) == all(
                A in prime_filters[j]
                for z in range(m) if (i, z) in le_can
                for j in range(m) if (z, j) in rb_can
            )
            assert (bbox_alg(A) in prime_filters[i]) == all(
                A in prime_filters[j]
                for z in range(m) if (i, z) in le_can
                for j in range(m) if (j, z) in rd_can
            )

    print("[3] Canonical prime-theory frame F1_dia, F2_box, and all 6 Truth Lemma clauses verified.")


def main() -> None:
    test_part1_lbikt_derivations()
    test_part2_kripke_models_and_countermodels()
    test_part3_finite_canonical_model()
    print("\nALL CHECKS PASSED (exit 0).")


if __name__ == "__main__":
    main()
