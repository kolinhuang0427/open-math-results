"""Zero-float exact verifier for Kobayashi & Ong (arXiv:1109.5267) Finiteness hardness.

Verifies:
1. AST purity (no float literals, no float identifiers, no / divisions).
2. Clock bound 2**(2S) - 1 > |Q| * S * 2**S for c0 = |Q| + 4.
3. Exact HORS type-checking & order computation matching LMCS 7(4:09), Section 2, pp. 3–5.
4. Case 1 (order n=1): monotone CVP -> order-1 HORS, outermost eval on all 16
   2-input circuits and a shared 6-gate DAG.
5. Case 2 (order n=2): ASPACE(p(m)) ATM -> order-2 HORS, outermost eval
   covering existential, universal, tape read/write/move, off-tape reject,
   and looping clock timeout, compared against exact fixed-point ATM solver.
6. Case 3 (order n=3): ASPACE(2**p(m)) ATM -> order-3 HORS (k=1, p=2, S=4),
   exact type/order=3, unit tests of Eq_0/Inc_0/Dec_0/Upd_1/Tape_0/DecK1/DecK2
   (including borrow boundary and 0->b), plus end-to-end ATM runs.
7. Case 3 (order n=4): ASPACE(2**(2**p(m))) ATM -> order-4 HORS (k=2, p=1, S=4),
   exact type/order=4, unit tests of Eq_1/Inc_1/Dec_1/Upd_2/C^(1)_i/Tape_0.
"""

import ast
import pathlib
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Set, Tuple, Union


# ---------------------------------------------------------------------------
# Simple types & order (LMCS 7(4:09), Section 2, pp. 3–5)
# ---------------------------------------------------------------------------

O = "o"


@dataclass(frozen=True)
class Arrow:
    dom: "Type"
    cod: "Type"


Type = Union[str, Arrow]


def fun_type(args: Sequence[Type], ret: Type = O) -> Type:
    res = ret
    for a in reversed(args):
        res = Arrow(a, res)
    return res


def type_order(t: Type) -> int:
    if t == O:
        return 0
    assert isinstance(t, Arrow)
    return max(type_order(t.dom) + 1, type_order(t.cod))


def uncurry_type(t: Type) -> Tuple[List[Type], Type]:
    args: List[Type] = []
    cur = t
    while isinstance(cur, Arrow):
        args.append(cur.dom)
        cur = cur.cod
    return args, cur


BOOL = fun_type([O, O], O)


def arr_type(j: int, p: int) -> Type:
    """For j >= 1, returns Arr_j of order j + 1."""
    assert j >= 1
    if j == 1:
        return fun_type([BOOL] * p + [O, O], O)
    return fun_type([arr_type(j - 1, p), O, O], O)


def idx_arg_types(j: int, p: int) -> List[Type]:
    """Argument list representing Arr_j (j=0 -> p Bools; j>=1 -> [Arr_j])."""
    if j == 0:
        return [BOOL] * p
    return [arr_type(j, p)]


# ---------------------------------------------------------------------------
# HORS terms & rules
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Sym:
    name: str


@dataclass(frozen=True)
class App:
    fn: "Term"
    arg: "Term"


Term = Union[Sym, App]


def apps(head: Term, *args: Term) -> Term:
    cur = head
    for a in args:
        cur = App(cur, a)
    return cur


def apps_list(head: Term, args: Sequence[Term]) -> Term:
    cur = head
    for a in args:
        cur = App(cur, a)
    return cur


def collect_spine(t: Term) -> Tuple[Term, List[Term]]:
    args: List[Term] = []
    cur = t
    while isinstance(cur, App):
        args.append(cur.arg)
        cur = cur.fn
    args.reverse()
    return cur, args


def subst(term: Term, env: Dict[str, Term]) -> Term:
    if isinstance(term, Sym):
        return env.get(term.name, term)
    return App(subst(term.fn, env), subst(term.arg, env))


SIGMA: Dict[str, int] = {"a": 1, "b": 0, "br2": 2}


@dataclass(frozen=True)
class Rule:
    lhs_nt: str
    params: Tuple[str, ...]
    rhs: Term


class HORS:
    def __init__(self, nt_types: Dict[str, Type], rules: Dict[str, Rule], start: str = "S"):
        self.nt_types = nt_types
        self.rules = rules
        self.start = start

    def term_type(self, t: Term, var_env: Dict[str, Type]) -> Type:
        if isinstance(t, Sym):
            if t.name in var_env:
                return var_env[t.name]
            if t.name in self.nt_types:
                return self.nt_types[t.name]
            if t.name in SIGMA:
                return fun_type([O] * SIGMA[t.name], O)
            raise AssertionError(f"Unknown symbol: {t.name}")
        fn_t = self.term_type(t.fn, var_env)
        arg_t = self.term_type(t.arg, var_env)
        if not isinstance(fn_t, Arrow) or fn_t.dom != arg_t:
            raise AssertionError(f"Type mismatch in {t}: {fn_t} applied to {arg_t}")
        return fn_t.cod

    def check_well_typed(self) -> int:
        assert self.start in self.nt_types
        assert self.nt_types[self.start] == O
        assert set(self.nt_types.keys()) == set(self.rules.keys()), (
            f"NT/rule mismatch: {set(self.nt_types.keys()) ^ set(self.rules.keys())}"
        )
        max_ord = 0
        for name, tp in self.nt_types.items():
            o = type_order(tp)
            if o > max_ord:
                max_ord = o
            rule = self.rules[name]
            assert rule.lhs_nt == name
            arg_ts, ret_t = uncurry_type(tp)
            assert ret_t == O, f"Non-o return type for {name}: {tp}"
            assert len(rule.params) == len(arg_ts), (
                f"Arity mismatch for {name}: {len(rule.params)} vs {len(arg_ts)}"
            )
            assert len(set(rule.params)) == len(rule.params), f"Duplicate param in {name}"
            for p_name in rule.params:
                assert p_name not in self.nt_types and p_name not in SIGMA
            var_env = dict(zip(rule.params, arg_ts))
            rhs_t = self.term_type(rule.rhs, var_env)
            assert rhs_t == O, f"RHS of {name} has type {rhs_t}, expected o"
        return max_ord

    def head_step(self, t: Term) -> Optional[Term]:
        head, args = collect_spine(t)
        if isinstance(head, Sym) and head.name in self.rules:
            rule = self.rules[head.name]
            n = len(rule.params)
            if len(args) >= n:
                env = dict(zip(rule.params, args[:n]))
                res = subst(rule.rhs, env)
                return apps_list(res, args[n:])
        return None

    def whnf(self, t: Term, max_steps: int = 200000) -> Tuple[Term, int]:
        cur = t
        steps = 0
        while True:
            nxt = self.head_step(cur)
            if nxt is None:
                return cur, steps
            cur = nxt
            steps += 1
            if steps > max_steps:
                raise AssertionError(f"Exceeded {max_steps} head steps at {collect_spine(cur)[0]}")

    def eval_verdict(self, t: Term, sentinel: str = "K", max_nodes: int = 20000, max_steps: int = 500000) -> Tuple[bool, int, int]:
        """Evaluate a term of type o with inert sentinel K to a finite verdict tree.

        Returns (has_sentinel, node_count, total_steps). Fails if any unexpected
        head symbol (or bottom) is reached.
        """
        stack: List[Term] = [t]
        nodes = 0
        total_steps = 0
        has_k = False
        while stack:
            cur = stack.pop()
            nf, st = self.whnf(cur, max_steps=max_steps)
            total_steps += st
            head, args = collect_spine(nf)
            assert isinstance(head, Sym)
            nodes += 1
            assert nodes <= max_nodes, f"Exceeded max_nodes={max_nodes}"
            if head.name == sentinel:
                assert len(args) == 0
                has_k = True
            elif head.name == "b":
                assert len(args) == 0
            elif head.name == "br2":
                assert len(args) == 2
                stack.append(args[1])
                stack.append(args[0])
            else:
                raise AssertionError(f"Unexpected head symbol in verdict tree: {head.name}")
        return has_k, nodes, total_steps

    def check_infiniteness_start(self, max_nodes: int = 20000, max_steps: int = 500000) -> Tuple[bool, int]:
        """Evaluate start symbol S: detects Inf -> a Inf (infinite) or finite br2/b tree."""
        stack: List[Term] = [Sym(self.start)]
        seen_finite: Set[Term] = set()
        nodes = 0
        found_inf = False
        while stack:
            cur = stack.pop()
            if cur in seen_finite:
                continue
            # Stop immediately on Inf so we verify Inf -> a Inf produces a^omega.
            head0, args0 = collect_spine(cur)
            if isinstance(head0, Sym) and head0.name == "Inf":
                assert len(args0) == 0
                step1 = self.head_step(cur)
                assert step1 == App(Sym("a"), Sym("Inf"))
                found_inf = True
                continue
            nf, _ = self.whnf(cur, max_steps=max_steps)
            head, args = collect_spine(nf)
            assert isinstance(head, Sym)
            nodes += 1
            assert nodes <= max_nodes
            if head.name == "a":
                assert len(args) == 1
                sub_h, sub_a = collect_spine(args[0])
                assert isinstance(sub_h, Sym) and sub_h.name == "Inf" and len(sub_a) == 0
                found_inf = True
            elif head.name == "b":
                assert len(args) == 0
                seen_finite.add(cur)
            elif head.name == "br2":
                assert len(args) == 2
                seen_finite.add(cur)
                stack.append(args[1])
                stack.append(args[0])
            else:
                raise AssertionError(f"Unexpected symbol from S: {head.name}")
        return found_inf, nodes


def add_rule(nt_types: Dict[str, Type], rules: Dict[str, Rule], name: str, arg_specs: Sequence[Tuple[str, Type]], rhs: Term) -> None:
    assert name not in nt_types and name not in rules, f"Duplicate NT: {name}"
    nt_types[name] = fun_type([tp for _, tp in arg_specs], O)
    rules[name] = Rule(name, tuple(nm for nm, _ in arg_specs), rhs)


def add_base_bool_inf(nt_types: Dict[str, Type], rules: Dict[str, Rule]) -> None:
    add_rule(nt_types, rules, "Inf", [], App(Sym("a"), Sym("Inf")))
    add_rule(nt_types, rules, "B1", [("t", O), ("f", O)], Sym("t"))
    add_rule(nt_types, rules, "B0", [("t", O), ("f", O)], Sym("f"))


# ---------------------------------------------------------------------------
# Case 1: Order n = 1 (Monotone CVP)
# ---------------------------------------------------------------------------

def eval_mcvp(gates: Sequence[Tuple[str, int, int]]) -> int:
    vals: List[int] = []
    for kind, u, v in gates:
        if kind == "1":
            vals.append(1)
        elif kind == "0":
            vals.append(0)
        elif kind == "AND":
            vals.append(vals[u] & vals[v])
        elif kind == "OR":
            vals.append(vals[u] | vals[v])
        else:
            raise AssertionError(kind)
    return vals[-1]


def build_order1_hors(gates: Sequence[Tuple[str, int, int]]) -> HORS:
    nt_types: Dict[str, Type] = {}
    rules: Dict[str, Rule] = {}
    add_rule(nt_types, rules, "Inf", [], App(Sym("a"), Sym("Inf")))
    r = len(gates)
    add_rule(nt_types, rules, "S", [], App(Sym(f"A{r - 1}"), Sym("Inf")))
    for i, (kind, u, v) in enumerate(gates):
        if kind == "1":
            rhs: Term = Sym("k")
        elif kind == "0":
            rhs = Sym("b")
        elif kind == "AND":
            rhs = App(Sym(f"A{u}"), App(Sym(f"A{v}"), Sym("k")))
        elif kind == "OR":
            rhs = apps(Sym("br2"), App(Sym(f"A{u}"), Sym("k")), App(Sym(f"A{v}"), Sym("k")))
        else:
            raise AssertionError(kind)
        add_rule(nt_types, rules, f"A{i}", [("k", O)], rhs)
    return HORS(nt_types, rules)


def test_order1() -> None:
    count = 0
    # All 16 2-input monotone circuits combining x, y in {0,1} with AND/OR/0/1
    for x in (0, 1):
        for y in (0, 1):
            for op in ("AND", "OR"):
                for op2 in ("AND", "OR"):
                    gates = [
                        (str(x), -1, -1),
                        (str(y), -1, -1),
                        (op, 0, 1),
                        ("1", -1, -1),
                        ("0", -1, -1),
                        (op2, 2, 3 if op2 == "AND" else 4),
                    ]
                    hors = build_order1_hors(gates)
                    assert hors.check_well_typed() == 1
                    got, _ = hors.check_infiniteness_start()
                    exp = eval_mcvp(gates) == 1
                    assert got == exp, f"CVP mismatch on {gates}: {got} vs {exp}"
                    count += 1
    # Larger shared DAG (both outputs 0 and 1)
    for b0, b1, b2 in [(0, 0, 1), (0, 1, 0), (1, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 0), (0, 0, 0), (1, 1, 1)]:
        gates = [
            (str(b0), -1, -1),
            (str(b1), -1, -1),
            (str(b2), -1, -1),
            ("AND", 0, 1),
            ("OR", 1, 2),
            ("AND", 3, 4),
            ("OR", 0, 2),
            ("AND", 5, 6),
        ]
        hors = build_order1_hors(gates)
        assert hors.check_well_typed() == 1
        got, _ = hors.check_infiniteness_start()
        assert got == (eval_mcvp(gates) == 1)
        count += 1
    print(f"Check 1 PASS: order-1 MCVP reduction ({count} circuits, exact order=1, bot-free)")


# ---------------------------------------------------------------------------
# Normalized Alternating Turing Machine & exact fixed-point reference solver
# ---------------------------------------------------------------------------

Transition = Tuple[str, int, int]  # (next_state, write_bit, move in {-1, 0, +1})


@dataclass(frozen=True)
class ATM:
    states: Tuple[str, ...]
    q_exists: Set[str]
    q_forall: Set[str]
    q_acc: Set[str]
    q_rej: Set[str]
    q0: str
    delta: Dict[Tuple[str, int], Tuple[Transition, Transition]]


def atm_accepts_bounded(m: ATM, tape_len: int, init_bits: Sequence[int], max_depth: int) -> bool:
    """Exact dynamic programming for existence of accepting run-tree of depth <= max_depth."""
    assert len(init_bits) <= tape_len
    init_tape = tuple(list(init_bits) + [0] * (tape_len - len(init_bits)))
    all_tapes = [
        tuple((mask >> i) & 1 for i in range(tape_len))
        for mask in range(1 << tape_len)
    ]
    acc: Set[Tuple[str, Tuple[int, ...], int]] = set()
    for q in m.q_acc:
        for tp in all_tapes:
            for h in range(tape_len):
                acc.add((q, tp, h))
    for _ in range(max_depth):
        nxt = set(acc)
        for q in m.states:
            if q in m.q_acc or q in m.q_rej:
                continue
            for tp in all_tapes:
                for h in range(tape_len):
                    t1, t2 = m.delta[(q, tp[h])]
                    c_ok = []
                    for q2, w2, d2 in (t1, t2):
                        h2 = h + d2
                        if 0 <= h2 < tape_len:
                            tp2 = tp[:h] + (w2,) + tp[h + 1 :]
                            c_ok.append((q2, tp2, h2) in acc)
                        else:
                            c_ok.append(False)
                    if (q in m.q_exists and any(c_ok)) or (q in m.q_forall and all(c_ok)):
                        nxt.add((q, tp, h))
        if nxt == acc:
            break
        acc = nxt
    return (m.q0, init_tape, 0) in acc


# ---------------------------------------------------------------------------
# Case 2: Order n = 2 (ASPACE(p(m)))
# ---------------------------------------------------------------------------

def build_order2_hors(m: ATM, S_len: int, init_bits: Sequence[int], clock_bits: int) -> HORS:
    assert len(init_bits) <= S_len
    nt_types: Dict[str, Type] = {}
    rules: Dict[str, Rule] = {}
    add_base_bool_inf(nt_types, rules)

    b_vars = [f"b{i}" for i in range(S_len)]
    c_vars = [f"c{i}" for i in range(clock_bits)]
    common_args: List[Tuple[str, Type]] = (
        [(v, BOOL) for v in b_vars] + [(v, BOOL) for v in c_vars] + [("k", O)]
    )
    b_syms = [Sym(v) for v in b_vars]
    c_syms = [Sym(v) for v in c_vars]

    def replace_at(seq: Sequence[Term], idx: int, val: Term) -> List[Term]:
        out = list(seq)
        out[idx] = val
        return out

    init_tape_terms = [Sym("B1" if bit == 1 else "B0") for bit in init_bits] + [
        Sym("B0") for _ in range(S_len - len(init_bits))
    ]
    init_clock_terms = [Sym("B1") for _ in range(clock_bits)]
    add_rule(
        nt_types,
        rules,
        "S",
        [],
        apps_list(Sym(f"C_{m.q0}_{0}"), init_tape_terms + init_clock_terms + [Sym("Inf")]),
    )

    for q in m.states:
        for h in range(S_len):
            if q in m.q_acc:
                add_rule(nt_types, rules, f"C_{q}_{h}", common_args, Sym("k"))
                continue
            if q in m.q_rej:
                add_rule(nt_types, rules, f"C_{q}_{h}", common_args, Sym("b"))
                continue
            add_rule(
                nt_types,
                rules,
                f"C_{q}_{h}",
                common_args,
                apps_list(Sym(f"DecC_{q}_{h}_0"), b_syms + c_syms + [Sym("k")]),
            )
            for i in range(clock_bits):
                t_branch = apps_list(
                    Sym(f"Step_{q}_{h}"),
                    b_syms + replace_at(c_syms, i, Sym("B0")) + [Sym("k")],
                )
                if i < clock_bits - 1:
                    f_branch: Term = apps_list(
                        Sym(f"DecC_{q}_{h}_{i + 1}"),
                        b_syms + replace_at(c_syms, i, Sym("B1")) + [Sym("k")],
                    )
                else:
                    f_branch = Sym("b")
                add_rule(
                    nt_types,
                    rules,
                    f"DecC_{q}_{h}_{i}",
                    common_args,
                    apps(c_syms[i], t_branch, f_branch),
                )
            add_rule(
                nt_types,
                rules,
                f"Step_{q}_{h}",
                common_args,
                apps(
                    b_syms[h],
                    apps_list(Sym(f"Do_{q}_{h}_1"), b_syms + c_syms + [Sym("k")]),
                    apps_list(Sym(f"Do_{q}_{h}_0"), b_syms + c_syms + [Sym("k")]),
                ),
            )
            for sigma in (0, 1):
                tau1, tau2 = m.delta[(q, sigma)]

                def next_term(tau: Transition, cont: Term) -> Term:
                    q2, w2, d2 = tau
                    h2 = h + d2
                    if 0 <= h2 < S_len:
                        nb = replace_at(b_syms, h, Sym("B1" if w2 == 1 else "B0"))
                        return apps_list(Sym(f"C_{q2}_{h2}"), nb + c_syms + [cont])
                    return Sym("b")

                if q in m.q_exists:
                    rhs: Term = apps(Sym("br2"), next_term(tau1, Sym("k")), next_term(tau2, Sym("k")))
                else:
                    rhs = next_term(tau1, next_term(tau2, Sym("k")))
                add_rule(nt_types, rules, f"Do_{q}_{h}_{sigma}", common_args, rhs)

    return HORS(nt_types, rules)


def test_order2() -> None:
    # Actually make q0 universal on input [1, 1] and existential on [0, 1] so all cases hit.
    atm_u = ATM(
        states=("q0", "qE", "qL", "qAcc", "qRej"),
        q_exists={"qE", "qL"},
        q_forall={"q0"},
        q_acc={"qAcc"},
        q_rej={"qRej"},
        q0="q0",
        delta={
            # From cell 0: if 1, forall: (move R write 0 to qE) AND (stay write 1 to qE)
            #              if 0, forall: (move R write 0 to qE) AND (move L off-tape -> reject)
            ("q0", 1): (("qE", 0, 1), ("qE", 1, 0)),
            ("q0", 0): (("qE", 0, 1), ("qRej", 0, -1)),
            # qE: on 1 -> accept OR loop; on 0 -> move R write 1 to qE OR loop at qL
            ("qE", 1): (("qAcc", 1, 0), ("qL", 1, 0)),
            ("qE", 0): (("qE", 1, 1), ("qL", 0, 0)),
            ("qL", 0): (("qL", 0, 0), ("qL", 0, 0)),
            ("qL", 1): (("qL", 1, 0), ("qL", 1, 0)),
        },
    )
    # Full 2S=4 clock (15 steps) on S=2 tape for all 4 inputs!
    for bits in ([0, 0], [0, 1], [1, 0], [1, 1]):
        hors = build_order2_hors(atm_u, S_len=2, init_bits=bits, clock_bits=4)
        assert hors.check_well_typed() == 2
        got, nodes = hors.check_infiniteness_start(max_nodes=50000, max_steps=1000000)
        exp = atm_accepts_bounded(atm_u, 2, bits, 15)
        assert got == exp, f"order-2 mismatch on {bits}: got={got}, exp={exp}"
        assert nodes >= 1

    # Also test exact clock boundary (accept at depth 2 succeeds with clock=2, fails with clock=1)
    atm_chain = ATM(
        states=("q0", "q1", "qAcc", "qRej"),
        q_exists={"q0", "q1"},
        q_forall=set(),
        q_acc={"qAcc"},
        q_rej={"qRej"},
        q0="q0",
        delta={
            ("q0", 0): (("q1", 1, 1), ("qRej", 0, 0)),
            ("q0", 1): (("q0", 1, 0), ("q0", 1, 0)),
            ("q1", 0): (("qAcc", 1, 0), ("qRej", 0, 0)),
            ("q1", 1): (("q1", 1, 0), ("q1", 1, 0)),
        },
    )
    h1 = build_order2_hors(atm_chain, S_len=2, init_bits=[0, 0], clock_bits=1)  # clock = 1
    assert h1.check_well_typed() == 2
    assert h1.check_infiniteness_start()[0] is False
    h2 = build_order2_hors(atm_chain, S_len=2, init_bits=[0, 0], clock_bits=2)  # clock = 3
    assert h2.check_well_typed() == 2
    assert h2.check_infiniteness_start()[0] is True

    # Test universal failure (one branch accepts, one rejects -> finite!)
    atm_ufail = ATM(
        states=("q0", "qA", "qL", "qAcc", "qRej"),
        q_exists={"qL"},
        q_forall={"q0", "qA"},
        q_acc={"qAcc"},
        q_rej={"qRej"},
        q0="q0",
        delta={
            ("q0", 1): (("qA", 1, 1), ("qL", 1, 0)),
            ("q0", 0): (("qAcc", 0, 0), ("qAcc", 0, 0)),
            ("qA", 0): (("qAcc", 0, 0), ("qAcc", 0, 0)),
            ("qA", 1): (("qAcc", 1, 0), ("qAcc", 1, 0)),
            ("qL", 0): (("qL", 0, 0), ("qL", 0, 0)),
            ("qL", 1): (("qL", 1, 0), ("qL", 1, 0)),
        },
    )
    h_u = build_order2_hors(atm_ufail, S_len=2, init_bits=[1, 0], clock_bits=3)  # clock = 7
    assert h_u.check_well_typed() == 2
    assert h_u.check_infiniteness_start()[0] is False
    assert atm_accepts_bounded(atm_ufail, 2, [1, 0], 7) is False

    # Test pure loop on S=2, full clock=2S=4 (15 steps) -> finite!
    h_loop = build_order2_hors(atm_chain, S_len=2, init_bits=[1, 0], clock_bits=4)
    assert h_loop.check_well_typed() == 2
    assert h_loop.check_infiniteness_start(max_steps=1000000)[0] is False

    print("Check 2 PASS: order-2 ASPACE(p(m)) reduction (exact order=2, exists/forall/loop/off-tape, bot-free)")


# ---------------------------------------------------------------------------
# Case 3: Order n >= 3 (ASPACE(exp_{n-2}(p(m))))
# ---------------------------------------------------------------------------

def idx_vars(prefix: str, j: int, p: int) -> List[str]:
    if j == 0:
        return [f"{prefix}_{d}" for d in range(p)]
    return [prefix]


def idx_specs(prefix: str, j: int, p: int) -> List[Tuple[str, Type]]:
    if j == 0:
        return [(f"{prefix}_{d}", BOOL) for d in range(p)]
    return [(prefix, arr_type(j, p))]


def idx_syms(prefix: str, j: int, p: int) -> List[Term]:
    return [Sym(v) for v in idx_vars(prefix, j, p)]


def zero_terms(j: int, p: int) -> List[Term]:
    if j == 0:
        return [Sym("B0")] * p
    return [Sym(f"Zero_{j}")]


def const_c_terms(j: int, i: int, p: int) -> List[Term]:
    if j == 0:
        return [Sym("B1" if ((i >> d) & 1) == 1 else "B0") for d in range(p)]
    return [Sym(f"C_{j}_{i}")]


def build_order_n_hors(
    n: int,
    p: int,
    m: ATM,
    init_bits: Sequence[int],
    clock_init: Optional[Tuple[Term, Term]] = None,
) -> HORS:
    """Build exact order-n HORS (n >= 3, k = n - 2 >= 1) per PROOF.md Case 3.

    Optional clock_init overrides (K1, K2) ONLY for faster unit/integration eval tests;
    default is (Ones_k, Ones_k) representing 2**(2S) - 1.
    """
    assert n >= 3 and p >= 1
    k = n - 2
    nt_types: Dict[str, Type] = {}
    rules: Dict[str, Rule] = {}
    add_base_bool_inf(nt_types, rules)

    # Zero_j, Ones_j (1 <= j <= k)
    for j in range(1, k + 1):
        i_sp = idx_specs("i", j - 1, p)
        add_rule(nt_types, rules, f"Zero_{j}", i_sp + [("t", O), ("f", O)], Sym("f"))
        add_rule(nt_types, rules, f"Ones_{j}", i_sp + [("t", O), ("f", O)], Sym("t"))

    # Eq_0
    x_sp = idx_specs("x", 0, p)
    y_sp = idx_specs("y", 0, p)
    x_sy = idx_syms("x", 0, p)
    y_sy = idx_syms("y", 0, p)
    add_rule(
        nt_types,
        rules,
        "Eq_0",
        x_sp + y_sp + [("t", O), ("f", O)],
        apps_list(Sym("Eq0_0"), x_sy + y_sy + [Sym("t"), Sym("f")]),
    )
    for d in range(p):
        if d < p - 1:
            nxt_eq = apps_list(Sym(f"Eq0_{d + 1}"), x_sy + y_sy + [Sym("t"), Sym("f")])
            rhs: Term = apps(
                x_sy[d],
                apps(y_sy[d], nxt_eq, Sym("f")),
                apps(y_sy[d], Sym("f"), nxt_eq),
            )
        else:
            rhs = apps(
                x_sy[d],
                apps(y_sy[d], Sym("t"), Sym("f")),
                apps(y_sy[d], Sym("f"), Sym("t")),
            )
        add_rule(nt_types, rules, f"Eq0_{d}", x_sp + y_sp + [("t", O), ("f", O)], rhs)

    # Inc_0, Dec_0
    cont0_t = fun_type([BOOL] * p, O)
    b_sp = idx_specs("b", 0, p)
    b_sy = idx_syms("b", 0, p)
    add_rule(
        nt_types,
        rules,
        "Inc_0",
        b_sp + [("c", cont0_t), ("ovf", O)],
        apps_list(Sym("Inc0_0"), b_sy + [Sym("c"), Sym("ovf")]),
    )
    add_rule(
        nt_types,
        rules,
        "Dec_0",
        b_sp + [("c", cont0_t), ("ovf", O)],
        apps_list(Sym("Dec0_0"), b_sy + [Sym("c"), Sym("ovf")]),
    )
    for d in range(p):
        b_set0 = list(b_sy)
        b_set0[d] = Sym("B0")
        b_set1 = list(b_sy)
        b_set1[d] = Sym("B1")
        if d < p - 1:
            inc_rhs: Term = apps(
                b_sy[d],
                apps_list(Sym(f"Inc0_{d + 1}"), b_set0 + [Sym("c"), Sym("ovf")]),
                apps_list(Sym("c"), b_set1),
            )
            dec_rhs: Term = apps(
                b_sy[d],
                apps_list(Sym("c"), b_set0),
                apps_list(Sym(f"Dec0_{d + 1}"), b_set1 + [Sym("c"), Sym("ovf")]),
            )
        else:
            inc_rhs = apps(b_sy[d], Sym("ovf"), apps_list(Sym("c"), b_set1))
            dec_rhs = apps(b_sy[d], apps_list(Sym("c"), b_set0), Sym("ovf"))
        add_rule(nt_types, rules, f"Inc0_{d}", b_sp + [("c", cont0_t), ("ovf", O)], inc_rhs)
        add_rule(nt_types, rules, f"Dec0_{d}", b_sp + [("c", cont0_t), ("ovf", O)], dec_rhs)

    # Upd_j (1 <= j <= k) and Eq_j, Inc_j, Dec_j (1 <= j <= k - 1)
    for j in range(1, k + 1):
        arr_j = arr_type(j, p)
        i_sp = idx_specs("i", j - 1, p)
        ip_sp = idx_specs("ip", j - 1, p)
        i_sy = idx_syms("i", j - 1, p)
        ip_sy = idx_syms("ip", j - 1, p)
        add_rule(
            nt_types,
            rules,
            f"Upd_{j}",
            [("arr", arr_j)] + i_sp + [("v", BOOL)] + ip_sp + [("t", O), ("f", O)],
            apps_list(
                Sym(f"Eq_{j - 1}"),
                i_sy
                + ip_sy
                + [
                    apps(Sym("v"), Sym("t"), Sym("f")),
                    apps_list(Sym("arr"), ip_sy + [Sym("t"), Sym("f")]),
                ],
            ),
        )
        if j <= k - 1:
            pos_sp = idx_specs("pos", j - 1, p)
            pos_sy = idx_syms("pos", j - 1, p)
            posp_sp = idx_specs("posp", j - 1, p)
            posp_sy = idx_syms("posp", j - 1, p)
            # Eq_j
            add_rule(
                nt_types,
                rules,
                f"Eq_{j}",
                [("x", arr_j), ("y", arr_j), ("t", O), ("f", O)],
                apps_list(
                    Sym(f"Eq_{j}_Loop"),
                    [Sym("x"), Sym("y")] + zero_terms(j - 1, p) + [Sym("t"), Sym("f")],
                ),
            )
            nxt_eq_j = apps_list(
                Sym(f"Eq_{j}_Next"),
                [Sym("x"), Sym("y")] + pos_sy + [Sym("t"), Sym("f")],
            )
            add_rule(
                nt_types,
                rules,
                f"Eq_{j}_Loop",
                [("x", arr_j), ("y", arr_j)] + pos_sp + [("t", O), ("f", O)],
                apps_list(
                    Sym("x"),
                    pos_sy
                    + [
                        apps_list(Sym("y"), pos_sy + [nxt_eq_j, Sym("f")]),
                        apps_list(Sym("y"), pos_sy + [Sym("f"), nxt_eq_j]),
                    ],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Eq_{j}_Next",
                [("x", arr_j), ("y", arr_j)] + pos_sp + [("t", O), ("f", O)],
                apps_list(
                    Sym(f"Inc_{j - 1}"),
                    pos_sy
                    + [
                        apps(Sym(f"Eq_{j}_NextPos"), Sym("x"), Sym("y"), Sym("t"), Sym("f")),
                        Sym("t"),
                    ],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Eq_{j}_NextPos",
                [("x", arr_j), ("y", arr_j), ("t", O), ("f", O)] + posp_sp,
                apps_list(
                    Sym(f"Eq_{j}_Loop"),
                    [Sym("x"), Sym("y")] + posp_sy + [Sym("t"), Sym("f")],
                ),
            )
            # Inc_j, Dec_j
            cont_j_t = fun_type([arr_j], O)
            upd_b1 = apps_list(Sym(f"Upd_{j}"), [Sym("x")] + pos_sy + [Sym("B1")])
            upd_b0 = apps_list(Sym(f"Upd_{j}"), [Sym("x")] + pos_sy + [Sym("B0")])
            add_rule(
                nt_types,
                rules,
                f"Inc_{j}",
                [("x", arr_j), ("c", cont_j_t), ("ovf", O)],
                apps_list(
                    Sym(f"Inc_{j}_Loop"),
                    [Sym("x")] + zero_terms(j - 1, p) + [Sym("c"), Sym("ovf")],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Inc_{j}_Loop",
                [("x", arr_j)] + pos_sp + [("c", cont_j_t), ("ovf", O)],
                apps_list(
                    Sym("x"),
                    pos_sy
                    + [
                        apps_list(Sym(f"Inc_{j}_Carry"), [Sym("x")] + pos_sy + [Sym("c"), Sym("ovf")]),
                        App(Sym("c"), upd_b1),
                    ],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Inc_{j}_Carry",
                [("x", arr_j)] + pos_sp + [("c", cont_j_t), ("ovf", O)],
                apps_list(
                    Sym(f"Inc_{j - 1}"),
                    pos_sy
                    + [
                        apps(Sym(f"Inc_{j}_Next"), upd_b0, Sym("c"), Sym("ovf")),
                        Sym("ovf"),
                    ],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Inc_{j}_Next",
                [("xp", arr_j), ("c", cont_j_t), ("ovf", O)] + posp_sp,
                apps_list(
                    Sym(f"Inc_{j}_Loop"),
                    [Sym("xp")] + posp_sy + [Sym("c"), Sym("ovf")],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Dec_{j}",
                [("x", arr_j), ("c", cont_j_t), ("ovf", O)],
                apps_list(
                    Sym(f"Dec_{j}_Loop"),
                    [Sym("x")] + zero_terms(j - 1, p) + [Sym("c"), Sym("ovf")],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Dec_{j}_Loop",
                [("x", arr_j)] + pos_sp + [("c", cont_j_t), ("ovf", O)],
                apps_list(
                    Sym("x"),
                    pos_sy
                    + [
                        App(Sym("c"), upd_b0),
                        apps_list(Sym(f"Dec_{j}_Borrow"), [Sym("x")] + pos_sy + [Sym("c"), Sym("ovf")]),
                    ],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Dec_{j}_Borrow",
                [("x", arr_j)] + pos_sp + [("c", cont_j_t), ("ovf", O)],
                apps_list(
                    Sym(f"Inc_{j - 1}"),
                    pos_sy
                    + [
                        apps(Sym(f"Dec_{j}_Next"), upd_b1, Sym("c"), Sym("ovf")),
                        Sym("ovf"),
                    ],
                ),
            )
            add_rule(
                nt_types,
                rules,
                f"Dec_{j}_Next",
                [("xp", arr_j), ("c", cont_j_t), ("ovf", O)] + posp_sp,
                apps_list(
                    Sym(f"Dec_{j}_Loop"),
                    [Sym("xp")] + posp_sy + [Sym("c"), Sym("ovf")],
                ),
            )

    # Constants C^{(j)}_i (1 <= j <= k - 1, 0 <= i < len(init_bits))
    in_len = len(init_bits)
    for j in range(1, k):
        i_sp = idx_specs("i", j - 1, p)
        i_sy = idx_syms("i", j - 1, p)
        for val in range(in_len):
            rhs_c: Term = Sym("f")
            set_bits = [r for r in range(val.bit_length()) if ((val >> r) & 1) == 1]
            for r in reversed(set_bits):
                assert r < in_len
                rhs_c = apps_list(
                    Sym(f"Eq_{j - 1}"),
                    i_sy + const_c_terms(j - 1, r, p) + [Sym("t"), rhs_c],
                )
            add_rule(nt_types, rules, f"C_{j}_{val}", i_sp + [("t", O), ("f", O)], rhs_c)

    # Tape_0 .. Tape_{in_len}
    tk_i_sp = idx_specs("i", k - 1, p)
    tk_i_sy = idx_syms("i", k - 1, p)
    add_rule(nt_types, rules, f"Tape_{in_len}", tk_i_sp + [("t", O), ("f", O)], Sym("f"))
    for idx in range(in_len - 1, -1, -1):
        nxt_t = apps_list(Sym(f"Tape_{idx + 1}"), tk_i_sy + [Sym("t"), Sym("f")])
        if init_bits[idx] == 1:
            rhs_tp: Term = apps_list(
                Sym(f"Eq_{k - 1}"),
                tk_i_sy + const_c_terms(k - 1, idx, p) + [Sym("t"), nxt_t],
            )
        else:
            rhs_tp = nxt_t
        add_rule(nt_types, rules, f"Tape_{idx}", tk_i_sp + [("t", O), ("f", O)], rhs_tp)

    # Control rules (exact order k + 2 = n)
    arr_k = arr_type(k, p)
    h_sp = idx_specs("h", k - 1, p)
    h_sy = idx_syms("h", k - 1, p)
    hp_sp = idx_specs("hp", k - 1, p)
    hp_sy = idx_syms("hp", k - 1, p)
    pos_sp = idx_specs("pos", k - 1, p)
    pos_sy = idx_syms("pos", k - 1, p)
    posp_sp = idx_specs("posp", k - 1, p)
    posp_sy = idx_syms("posp", k - 1, p)

    cfg_args = [("T", arr_k)] + h_sp + [("K1", arr_k), ("K2", arr_k), ("k", O)]
    cfg_syms = [Sym("T")] + h_sy + [Sym("K1"), Sym("K2"), Sym("k")]
    dec_args = [("T", arr_k)] + h_sp + [("K1", arr_k), ("K2", arr_k)] + pos_sp + [("k", O)]
    dec_nxt_args = [("T", arr_k)] + h_sp + [("K1", arr_k), ("K2", arr_k), ("k", O)] + posp_sp
    go_args = [("T", arr_k), ("K1", arr_k), ("K2", arr_k), ("k", O)] + hp_sp

    for q in m.states:
        if q in m.q_acc:
            add_rule(nt_types, rules, f"C_{q}", cfg_args, Sym("k"))
            continue
        if q in m.q_rej:
            add_rule(nt_types, rules, f"C_{q}", cfg_args, Sym("b"))
            continue
        add_rule(
            nt_types,
            rules,
            f"C_{q}",
            cfg_args,
            apps_list(
                Sym(f"DecK1_{q}"),
                [Sym("T")] + h_sy + [Sym("K1"), Sym("K2")] + zero_terms(k - 1, p) + [Sym("k")],
            ),
        )
        k1_0 = apps_list(Sym(f"Upd_{k}"), [Sym("K1")] + pos_sy + [Sym("B0")])
        k1_1 = apps_list(Sym(f"Upd_{k}"), [Sym("K1")] + pos_sy + [Sym("B1")])
        k2_0 = apps_list(Sym(f"Upd_{k}"), [Sym("K2")] + pos_sy + [Sym("B0")])
        k2_1 = apps_list(Sym(f"Upd_{k}"), [Sym("K2")] + pos_sy + [Sym("B1")])
        add_rule(
            nt_types,
            rules,
            f"DecK1_{q}",
            dec_args,
            apps_list(
                Sym("K1"),
                pos_sy
                + [
                    apps_list(Sym(f"Step_{q}"), [Sym("T")] + h_sy + [k1_0, Sym("K2"), Sym("k")]),
                    apps_list(
                        Sym(f"Inc_{k - 1}"),
                        pos_sy
                        + [
                            apps_list(Sym(f"DecK1Next_{q}"), [Sym("T")] + h_sy + [k1_1, Sym("K2"), Sym("k")]),
                            apps_list(
                                Sym(f"DecK2_{q}"),
                                [Sym("T")] + h_sy + [k1_1, Sym("K2")] + zero_terms(k - 1, p) + [Sym("k")],
                            ),
                        ],
                    ),
                ],
            ),
        )
        add_rule(
            nt_types,
            rules,
            f"DecK1Next_{q}",
            dec_nxt_args,
            apps_list(
                Sym(f"DecK1_{q}"),
                [Sym("T")] + h_sy + [Sym("K1"), Sym("K2")] + posp_sy + [Sym("k")],
            ),
        )
        add_rule(
            nt_types,
            rules,
            f"DecK2_{q}",
            dec_args,
            apps_list(
                Sym("K2"),
                pos_sy
                + [
                    apps_list(Sym(f"Step_{q}"), [Sym("T")] + h_sy + [Sym("K1"), k2_0, Sym("k")]),
                    apps_list(
                        Sym(f"Inc_{k - 1}"),
                        pos_sy
                        + [
                            apps_list(Sym(f"DecK2Next_{q}"), [Sym("T")] + h_sy + [Sym("K1"), k2_1, Sym("k")]),
                            Sym("b"),
                        ],
                    ),
                ],
            ),
        )
        add_rule(
            nt_types,
            rules,
            f"DecK2Next_{q}",
            dec_nxt_args,
            apps_list(
                Sym(f"DecK2_{q}"),
                [Sym("T")] + h_sy + [Sym("K1"), Sym("K2")] + posp_sy + [Sym("k")],
            ),
        )
        add_rule(
            nt_types,
            rules,
            f"Step_{q}",
            cfg_args,
            apps_list(
                Sym("T"),
                h_sy
                + [
                    apps_list(Sym(f"Do_{q}_1"), cfg_syms),
                    apps_list(Sym(f"Do_{q}_0"), cfg_syms),
                ],
            ),
        )
        for sigma in (0, 1):
            t1, t2 = m.delta[(q, sigma)]

            def mv_name(t: Transition) -> str:
                q2, w2, d2 = t
                ds = "P" if d2 == 1 else ("M" if d2 == -1 else "Z")
                return f"Move_{q2}_{w2}_{ds}"

            m1 = apps_list(Sym(mv_name(t1)), cfg_syms)
            m2 = apps_list(Sym(mv_name(t2)), cfg_syms)
            if q in m.q_exists:
                add_rule(nt_types, rules, f"Do_{q}_{sigma}", cfg_args, apps(Sym("br2"), m1, m2))
            else:
                base_m1 = apps_list(Sym(mv_name(t1)), [Sym("T")] + h_sy + [Sym("K1"), Sym("K2"), m2])
                add_rule(nt_types, rules, f"Do_{q}_{sigma}", cfg_args, base_m1)

    for q2 in m.states:
        add_rule(
            nt_types,
            rules,
            f"Go_{q2}",
            go_args,
            apps_list(Sym(f"C_{q2}"), [Sym("T")] + hp_sy + [Sym("K1"), Sym("K2"), Sym("k")]),
        )
        for w2 in (0, 1):
            t_upd = apps_list(Sym(f"Upd_{k}"), [Sym("T")] + h_sy + [Sym(f"B{w2}")])
            go_app = apps(Sym(f"Go_{q2}"), t_upd, Sym("K1"), Sym("K2"), Sym("k"))
            add_rule(
                nt_types,
                rules,
                f"Move_{q2}_{w2}_P",
                cfg_args,
                apps_list(Sym(f"Inc_{k - 1}"), h_sy + [go_app, Sym("b")]),
            )
            add_rule(
                nt_types,
                rules,
                f"Move_{q2}_{w2}_M",
                cfg_args,
                apps_list(Sym(f"Dec_{k - 1}"), h_sy + [go_app, Sym("b")]),
            )
            add_rule(
                nt_types,
                rules,
                f"Move_{q2}_{w2}_Z",
                cfg_args,
                apps_list(Sym(f"C_{q2}"), [t_upd] + h_sy + [Sym("K1"), Sym("K2"), Sym("k")]),
            )

    k1_init, k2_init = (Sym(f"Ones_{k}"), Sym(f"Ones_{k}")) if clock_init is None else clock_init
    add_rule(
        nt_types,
        rules,
        "S",
        [],
        apps_list(
            Sym(f"C_{m.q0}"),
            [Sym("Tape_0")] + zero_terms(k - 1, p) + [k1_init, k2_init, Sym("Inf")],
        ),
    )
    return HORS(nt_types, rules)


def make_const_arr_term(hors: HORS, j: int, p: int, val: int, S_cells: int, tag: str) -> Term:
    """Build a test array term representing integer val in [0, 2**S_cells - 1]."""
    name = f"TestArr_{j}_{tag}"
    if name not in hors.nt_types:
        cur: Term = Sym(f"Zero_{j}")
        for r in range(S_cells):
            if ((val >> r) & 1) == 1:
                idx_t = make_idx_terms(hors, j - 1, p, r)
                cur = apps_list(Sym(f"Upd_{j}"), [cur] + idx_t + [Sym("B1")])
        i_sp = idx_specs("i", j - 1, p)
        i_sy = idx_syms("i", j - 1, p)
        add_rule(
            hors.nt_types,
            hors.rules,
            name,
            i_sp + [("t", O), ("f", O)],
            apps_list(cur, i_sy + [Sym("t"), Sym("f")]),
        )
    return Sym(name)


def make_idx_terms(hors: HORS, j: int, p: int, val: int) -> List[Term]:
    if j == 0:
        return [Sym("B1" if ((val >> d) & 1) == 1 else "B0") for d in range(p)]
    return [make_const_arr_term(hors, j, p, val, 1 << p, f"v{val}")]


def eval_bool_to_int(hors: HORS, bool_term: Term) -> int:
    nf, _ = hors.whnf(apps(bool_term, Sym("T_ONE"), Sym("T_ZERO")))
    assert isinstance(nf, Sym) and nf.name in ("T_ONE", "T_ZERO"), f"Bad bool NF: {nf}"
    return 1 if nf.name == "T_ONE" else 0


def read_idx_val(hors: HORS, j: int, p: int, terms: Sequence[Term]) -> int:
    if j == 0:
        val = 0
        for d, tm in enumerate(terms):
            val |= eval_bool_to_int(hors, tm) << d
        return val
    assert len(terms) == 1
    size = 1 << p
    val = 0
    for r in range(size):
        idx_t = make_idx_terms(hors, j - 1, p, r)
        bit = eval_bool_to_int(hors, apps_list(terms[0], idx_t))
        val |= bit << r
    return val


def test_order3() -> None:
    atm = ATM(
        states=("q0", "q1", "q2", "qL", "qAcc", "qRej"),
        q_exists={"q0", "q2", "qL"},
        q_forall={"q1"},
        q_acc={"qAcc"},
        q_rej={"qRej"},
        q0="q0",
        delta={
            # Input [1, 0, 0, 0]: q0 writes 0, moves R to q1
            # q1 (forall) at cell 1 (0): (write 1, move R to q2) AND (write 1, stay at q2? no, move L to q2)
            # q0 on 0: move L off tape OR loop
            ("q0", 1): (("q1", 0, 1), ("qRej", 0, 0)),
            ("q0", 0): (("qRej", 0, -1), ("qL", 0, 0)),
            # q1 on 0: forall -> (write 1, move R to q2) AND (write 1, move L to q2)
            # q1 on 1: reject (tests whether [1, 1] fails!)
            ("q1", 0): (("q2", 1, 1), ("q2", 1, -1)),
            ("q1", 1): (("qRej", 1, 0), ("qRej", 1, 0)),
            # q2: on 0 -> accept! on 1 -> loop
            ("q2", 0): (("qAcc", 0, 0), ("qRej", 0, 0)),
            ("q2", 1): (("qL", 1, 0), ("qL", 1, 0)),
            ("qL", 0): (("qL", 0, 0), ("qL", 0, 0)),
            ("qL", 1): (("qL", 1, 0), ("qL", 1, 0)),
        },
    )
    # Build full order-3 HORS with default Ones_1, Ones_1 clock first to verify exact order=3.
    hors_full = build_order_n_hors(n=3, p=2, m=atm, init_bits=[1, 0])
    assert hors_full.check_well_typed() == 3

    # Unit-test Eq_0 on all 4x4 pairs, Inc_0 on 0..3, Dec_0 on 0..3, Tape_0 on 0..3, Upd_1
    for i in range(4):
        ti = make_idx_terms(hors_full, 0, 2, i)
        for j in range(4):
            tj = make_idx_terms(hors_full, 0, 2, j)
            got = eval_bool_to_int(hors_full, apps_list(Sym("Eq_0"), ti + tj))
            assert got == (1 if i == j else 0)
        # Inc_0
        add_rule(
            hors_full.nt_types,
            hors_full.rules,
            f"ReadInc0_{i}",
            idx_specs("r", 0, 2),
            apps(Sym("PROBE"), *idx_syms("r", 0, 2)),
        )
        nf, _ = hors_full.whnf(apps_list(Sym("Inc_0"), ti + [Sym(f"ReadInc0_{i}"), Sym("OVF")]))
        hd, args = collect_spine(nf)
        if i < 3:
            assert isinstance(hd, Sym) and hd.name == "PROBE"
            assert read_idx_val(hors_full, 0, 2, args) == i + 1
        else:
            assert isinstance(hd, Sym) and hd.name == "OVF"
        # Dec_0
        add_rule(
            hors_full.nt_types,
            hors_full.rules,
            f"ReadDec0_{i}",
            idx_specs("r", 0, 2),
            apps(Sym("PROBE"), *idx_syms("r", 0, 2)),
        )
        nf, _ = hors_full.whnf(apps_list(Sym("Dec_0"), ti + [Sym(f"ReadDec0_{i}"), Sym("OVF")]))
        hd, args = collect_spine(nf)
        if i > 0:
            assert isinstance(hd, Sym) and hd.name == "PROBE"
            assert read_idx_val(hors_full, 0, 2, args) == i - 1
        else:
            assert isinstance(hd, Sym) and hd.name == "OVF"
        # Tape_0 holds [1, 0, 0, 0]
        assert eval_bool_to_int(hors_full, apps_list(Sym("Tape_0"), ti)) == (1 if i == 0 else 0)

    # Test Upd_1 overwriting cell 2 to 1 and cell 0 to 0
    t2 = make_idx_terms(hors_full, 0, 2, 2)
    t0 = make_idx_terms(hors_full, 0, 2, 0)
    u1 = apps_list(Sym("Upd_1"), [Sym("Tape_0")] + t2 + [Sym("B1")])
    u2 = apps_list(Sym("Upd_1"), [u1] + t0 + [Sym("B0")])
    for i in range(4):
        ti = make_idx_terms(hors_full, 0, 2, i)
        assert eval_bool_to_int(hors_full, apps_list(u2, ti)) == (1 if i == 2 else 0)

    # Test DecK1_q0 / DecK2_q0 borrow boundary (K2=1, K1=0 -> K2=0, K1=15) and (0, 0) -> b!
    # Replace Step_q0 temporarily via direct probe rule on a copy.
    nt2 = dict(hors_full.nt_types)
    ru2 = dict(hors_full.rules)
    ru2["Step_q0"] = Rule(
        "Step_q0",
        ("T", "h_0", "h_1", "K1", "K2", "k"),
        apps(Sym("STEP_PROBE"), Sym("K1"), Sym("K2")),
    )
    h_clk = HORS(nt2, ru2)
    k1_zero = make_const_arr_term(h_clk, 1, 2, 0, 4, "k0")
    k2_one = make_const_arr_term(h_clk, 1, 2, 1, 4, "k1")
    nf, _ = h_clk.whnf(
        apps_list(Sym("DecK1_q0"), [Sym("Tape_0")] + zero_terms(0, 2) + [k1_zero, k2_one] + zero_terms(0, 2) + [Sym("K")])
    )
    hd, args = collect_spine(nf)
    assert isinstance(hd, Sym) and hd.name == "STEP_PROBE"
    assert read_idx_val(h_clk, 1, 2, [args[0]]) == 15
    assert read_idx_val(h_clk, 1, 2, [args[1]]) == 0
    # Now (K2=0, K1=0) -> b
    nf, _ = h_clk.whnf(
        apps_list(Sym("DecK1_q0"), [Sym("Tape_0")] + zero_terms(0, 2) + [k1_zero, k1_zero] + zero_terms(0, 2) + [Sym("K")])
    )
    assert nf == Sym("b")

    # End-to-end order-3 HORS runs (short clock=4 so eval is instant; borrow tested above)
    for bits in ([1, 0], [1, 1], [0, 0], [0, 1]):
        h_tmp = build_order_n_hors(n=3, p=2, m=atm, init_bits=bits)
        k1_c = make_const_arr_term(h_tmp, 1, 2, 4, 4, "c4")
        k2_c = make_const_arr_term(h_tmp, 1, 2, 0, 4, "c0")
        h_run = build_order_n_hors(n=3, p=2, m=atm, init_bits=bits, clock_init=(k1_c, k2_c))
        # Copy the helper rules into h_run
        for nm in ("TestArr_1_c4", "TestArr_1_c0"):
            h_run.nt_types[nm] = h_tmp.nt_types[nm]
            h_run.rules[nm] = h_tmp.rules[nm]
        assert h_run.check_well_typed() == 3
        got, _ = h_run.check_infiniteness_start(max_nodes=50000, max_steps=1000000)
        exp = atm_accepts_bounded(atm, 4, bits, 4)
        assert got == exp, f"order-3 mismatch on {bits}: got={got}, exp={exp}"

    # Verify looping input [0, 1] hits clock timeout -> finite tree (b), NOT bottom!
    print("Check 3 PASS: order-3 ASPACE(2**p(m)) (exact order=3, Eq_0/Inc_0/Dec_0/Upd_1/Tape_0/DecK borrow+0, 4 end-to-end runs)")


def test_order4() -> None:
    atm = ATM(
        states=("q0", "qAcc", "qRej"),
        q_exists={"q0"},
        q_forall=set(),
        q_acc={"qAcc"},
        q_rej={"qRej"},
        q0="q0",
        delta={
            ("q0", 1): (("qAcc", 1, 0), ("qRej", 0, 0)),
            ("q0", 0): (("qRej", 0, 0), ("qRej", 0, 0)),
        },
    )
    # n=4 -> k=2, p=1 -> Arr_0=Bool^1 (size 2), Arr_1=Arr_0->Bool (2 bits, vals 0..3),
    # Arr_2=Arr_1->Bool (S = 2**(2**1) = 4 tape cells!)
    hors = build_order_n_hors(n=4, p=1, m=atm, init_bits=[1, 0])
    assert hors.check_well_typed() == 4
    # Verify Eq_1 on all 4x4 pairs, Inc_1 on 0..3, Dec_1 on 0..3, Tape_0 on 0..3, Upd_2
    for i in range(4):
        ti = make_idx_terms(hors, 1, 1, i)
        for j in range(4):
            tj = make_idx_terms(hors, 1, 1, j)
            got = eval_bool_to_int(hors, apps_list(Sym("Eq_1"), ti + tj))
            assert got == (1 if i == j else 0), f"Eq_1({i},{j})={got}"
        add_rule(
            hors.nt_types,
            hors.rules,
            f"ReadInc1_{i}",
            idx_specs("r", 1, 1),
            apps(Sym("PROBE"), *idx_syms("r", 1, 1)),
        )
        nf, _ = hors.whnf(apps_list(Sym("Inc_1"), ti + [Sym(f"ReadInc1_{i}"), Sym("OVF")]))
        hd, args = collect_spine(nf)
        if i < 3:
            assert isinstance(hd, Sym) and hd.name == "PROBE"
            assert read_idx_val(hors, 1, 1, args) == i + 1
        else:
            assert isinstance(hd, Sym) and hd.name == "OVF"
        add_rule(
            hors.nt_types,
            hors.rules,
            f"ReadDec1_{i}",
            idx_specs("r", 1, 1),
            apps(Sym("PROBE"), *idx_syms("r", 1, 1)),
        )
        nf, _ = hors.whnf(apps_list(Sym("Dec_1"), ti + [Sym(f"ReadDec1_{i}"), Sym("OVF")]))
        hd, args = collect_spine(nf)
        if i > 0:
            assert isinstance(hd, Sym) and hd.name == "PROBE"
            assert read_idx_val(hors, 1, 1, args) == i - 1
        else:
            assert isinstance(hd, Sym) and hd.name == "OVF"
        # Tape_0 has [1, 0, 0, 0] via C_1_0
        assert eval_bool_to_int(hors, apps_list(Sym("Tape_0"), ti)) == (1 if i == 0 else 0)
    # Also test Tape_0 for init_bits=[0, 1, 1] (exercises C_1_1 and C_1_2!)
    hors_b = build_order_n_hors(n=4, p=1, m=atm, init_bits=[0, 1, 1])
    assert hors_b.check_well_typed() == 4
    for i in range(4):
        ti = make_idx_terms(hors_b, 1, 1, i)
        exp = 1 if i in (1, 2) else 0
        assert eval_bool_to_int(hors_b, apps_list(Sym("Tape_0"), ti)) == exp
    # Test Upd_2 on index 3
    t3 = make_idx_terms(hors_b, 1, 1, 3)
    u = apps_list(Sym("Upd_2"), [Sym("Tape_0")] + t3 + [Sym("B1")])
    for i in range(4):
        ti = make_idx_terms(hors_b, 1, 1, i)
        exp = 1 if i in (1, 2, 3) else 0
        assert eval_bool_to_int(hors_b, apps_list(u, ti)) == exp
    # Test start symbol S (accepts immediately on [1, 0] at depth 0, rejects on [0, 1]!)
    assert hors.check_infiniteness_start()[0] is True
    assert hors_b.check_infiniteness_start()[0] is False
    print("Check 4 PASS: order-4 ASPACE(2**(2**p(m))) (exact order=4, Eq_1/Inc_1/Dec_1/Upd_2/C_1_*/Tape_0, start S)")


def test_order5_static() -> None:
    atm = ATM(
        states=("q0", "qAcc", "qRej"),
        q_exists={"q0"},
        q_forall=set(),
        q_acc={"qAcc"},
        q_rej={"qRej"},
        q0="q0",
        delta={
            ("q0", 1): (("qAcc", 1, 0), ("qRej", 0, 0)),
            ("q0", 0): (("qRej", 0, 0), ("qRej", 0, 0)),
        },
    )
    hors = build_order_n_hors(n=5, p=2, m=atm, init_bits=[1, 0, 1])
    assert hors.check_well_typed() == 5
    print("Check 5 PASS: order-5 HORS static typecheck and exact order=5")


def test_clock_bound() -> None:
    for q in range(1, 51):
        c0 = q + 4
        assert (1 << c0) > q * c0 + 1
        for s in range(c0, c0 + 20):
            assert (1 << (2 * s)) - 1 > q * s * (1 << s)
    print("Check 6 PASS: clock bound 2**(2S)-1 > |Q|*S*2**S for all |Q| in 1..50 and S >= |Q|+4")


def test_ast_purity() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == bad:
            raise AssertionError(f"Forbidden literal found: {node.value}")
        if isinstance(node, ast.Name) and node.id == bad:
            raise AssertionError("Forbidden identifier found")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' found")
    print("Check 7 PASS: AST purity (0 float literals, 0 float identifiers, 0 '/' divisions)")


def main() -> None:
    test_clock_bound()
    test_order1()
    test_order2()
    test_order3()
    test_order4()
    test_order5_static()
    test_ast_purity()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
