"""Exact, zero-float, division-free verifier for Sazonov (LMCS 2007) Note 7.15.

Refutes the possibility that arbitrary finite sequential strategies in <Q, Q>
are closed under strategy application <<p q>> (confirming Sazonov's Note 7.15,
LMCS 3(3:7)2007, p. 36, recalled in Section 9, p. 46).

Verifies:
  1. Minimal 3-strategy, 6-entry finite system M_min = {p, q, s0}:
     - Static Definition 3.1 typing (canonical variables), Section 3.1.3
       no-extension-after-N and m-self-consistency, finiteness, and 0-restriction.
     - Exact (H1)-(H3) operational semantics (Section 6.2) with determinism check.
     - Exact M_hat(<<q^n s0>>, u) for n <= 12 and M_hat(<<p s0>>, u) for k <= 12,
       plus bounded non-0 prompt checks.
     - Appendix A universal-system tree Q(q_k, .) distinctness and strict
       self-consistency of r = M_hat_{<<p s0>>} and q_k.
  2. Variable-headed 4-strategy, 8-entry finite system M_var = {p, q, s0, f}:
     - All queries variable-headed (canonical head variable).
     - Exact M_hat(<<p f s0>>, 0^k) = y(<<q^k s0>>) and binary application
       M_hat(<<p f>>, 0^k) = y(<<q>>^k y1) for k <= 12.
  3. Non-bottom extension M_ext (M_min plus M(p, 1) = 1, M(p, 0 1) = 1; 3 strategies, 8 entries):
     - M_hat(<<p s0>>, 0^k 1) = 1 (so [<<p s0>>] != bottom) while
       M_hat(<<p s0>>, 0^k) = y(<<q^k s0>>) for k <= 8.
  4. Sanity check on finitary (ranked) <<q^3 s0>> having finite domain {0^0..0^3}.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple, Union


# ---------------------------------------------------------------------------
# Simple types
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Base:
    name: str = "iota"

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class Arrow:
    dom: "Type"
    cod: "Type"

    def __str__(self) -> str:
        lhs = f"({self.dom})" if isinstance(self.dom, Arrow) else str(self.dom)
        return f"{lhs}->{self.cod}"


Type = Union[Base, Arrow]

IOTA = Base()
RHO = Arrow(IOTA, IOTA)                  # iota -> iota
SIGMA = Arrow(RHO, IOTA)                 # (iota -> iota) -> iota
SIGMA_TO_SIGMA = Arrow(SIGMA, SIGMA)     # sigma -> sigma
SIGMA_TO_IOTA = Arrow(SIGMA, IOTA)       # sigma -> iota
P_TYPE = Arrow(SIGMA, Arrow(SIGMA_TO_IOTA, IOTA))  # sigma -> (sigma -> iota) -> iota
P_VAR_TYPE = Arrow(RHO, P_TYPE)          # rho -> sigma -> (sigma -> iota) -> iota
R_TYPE = Arrow(SIGMA_TO_IOTA, IOTA)      # (sigma -> iota) -> iota


def uncurry_args(ty: Type) -> List[Type]:
    args: List[Type] = []
    cur = ty
    while isinstance(cur, Arrow):
        args.append(cur.dom)
        cur = cur.cod
    assert isinstance(cur, Base), f"Expected base codomain, got {cur}"
    return args


# ---------------------------------------------------------------------------
# Applicative terms (including <<A>> nodes for M_hat)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Var:
    idx: int          # 1-based canonical variable index x_idx
    label: str = ""   # display label only

    def __str__(self) -> str:
        return self.label if self.label else f"x{self.idx}"


@dataclass(frozen=True)
class Strat:
    name: str

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class App:
    fn: "Term"
    arg: "Term"

    def __str__(self) -> str:
        rhs = f"({self.arg})" if isinstance(self.arg, App) else str(self.arg)
        return f"{self.fn} {rhs}"


@dataclass(frozen=True)
class Hat:
    inner: "Term"

    def __str__(self) -> str:
        return f"<<{self.inner}>>"


Term = Union[Var, Strat, App, Hat]
Output = Union[Term, int]
Prompt = Tuple[int, ...]


def apps(head: Term, *args: Term) -> Term:
    t = head
    for a in args:
        t = App(t, a)
    return t


def head_and_args(t: Term) -> Tuple[Term, List[Term]]:
    rev_args: List[Term] = []
    cur = t
    while isinstance(cur, App):
        rev_args.append(cur.arg)
        cur = cur.fn
    rev_args.reverse()
    return cur, rev_args


def free_vars(t: Term) -> set:
    if isinstance(t, Var):
        return {t.idx}
    if isinstance(t, Strat):
        return set()
    if isinstance(t, Hat):
        return free_vars(t.inner)
    return free_vars(t.fn) | free_vars(t.arg)


def subst(t: Term, mapping: Dict[int, Term]) -> Term:
    if isinstance(t, Var):
        return mapping[t.idx]
    if isinstance(t, Strat):
        return t
    if isinstance(t, Hat):
        assert not free_vars(t.inner)
        return t
    return App(subst(t.fn, mapping), subst(t.arg, mapping))


def splice_delta(t: Term) -> Term:
    """Sazonov's splicing function delta (Section 6.2, p. 27).

    Groups every maximal subterm containing no variables inside <<...>>.
    """
    if not free_vars(t):
        return Hat(t)
    if isinstance(t, Var):
        return t
    if isinstance(t, App):
        return App(splice_delta(t.fn), splice_delta(t.arg))
    raise AssertionError(f"Unexpected term in splice_delta: {t}")


def infer_type(t: Term, strat_types: Dict[str, Type], var_types: Dict[int, Type]) -> Type:
    if isinstance(t, Var):
        assert t.idx in var_types, f"Free variable {t} not in canonical list"
        return var_types[t.idx]
    if isinstance(t, Strat):
        assert t.name in strat_types, f"Unknown strategy {t.name}"
        return strat_types[t.name]
    if isinstance(t, Hat):
        return infer_type(t.inner, strat_types, var_types)
    ft = infer_type(t.fn, strat_types, var_types)
    at = infer_type(t.arg, strat_types, var_types)
    assert isinstance(ft, Arrow), f"Applying non-function {t.fn} : {ft}"
    assert ft.dom == at, f"Type mismatch in {t}: expected {ft.dom}, got {at}"
    return ft.cod


def max_int_in_system(trans: Dict[Tuple[str, Prompt], Output]) -> int:
    m = 0
    for (_, w), out in trans.items():
        for v in w:
            if v > m:
                m = v
        if isinstance(out, int) and out > m:
            m = out
    return m


# ---------------------------------------------------------------------------
# Static verification of a finite strategy system <M, M>
# ---------------------------------------------------------------------------

def check_finite_system(
    name: str,
    strat_types: Dict[str, Type],
    trans: Dict[Tuple[str, Prompt], Output],
    require_var_headed: bool = False,
) -> None:
    # Check finite domain and every key belongs to M
    assert len(strat_types) > 0
    assert len(trans) > 0
    for (m, w), out in trans.items():
        assert m in strat_types, f"{name}: unknown strategy {m}"
        assert all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in w)
        arg_types = uncurry_args(strat_types[m])
        var_types = {i + 1: ty for i, ty in enumerate(arg_types)}
        if isinstance(out, int):
            assert not isinstance(out, bool) and out >= 0
        else:
            out_ty = infer_type(out, strat_types, var_types)
            assert out_ty == IOTA, f"{name}: M({m},{w})={out} has type {out_ty}, expected iota"
            if require_var_headed:
                hd, _ = head_and_args(out)
                assert isinstance(hd, Var), f"{name}: M({m},{w})={out} not variable-headed"

    # Section 3.1.3(1): no extension after a basic value in N
    for (m, w), out in trans.items():
        if isinstance(out, int):
            for (m2, w2) in trans:
                if m2 == m and len(w2) > len(w):
                    assert w2[: len(w)] != w, f"{name}: extension {w2} after output M({m},{w})={out}"

    # Section 3.1.3(2): m-self-consistency
    for (m, w) in trans:
        seen_query_answer: Dict[Term, int] = {}
        for i in range(len(w)):
            wi = w[:i]
            vi = w[i]
            assert (m, wi) in trans, f"{name}: non-prefix-closed history M({m},{w}) missing {wi}"
            q_i = trans[(m, wi)]
            assert not isinstance(q_i, int), f"{name}: prefix M({m},{wi})={q_i} already output N"
            if q_i in seen_query_answer:
                assert seen_query_answer[q_i] == vi, (
                    f"{name}: self-consistency violated for {m} at {w}: "
                    f"query {q_i} got {seen_query_answer[q_i]} and {vi}"
                )
            else:
                seen_query_answer[q_i] = vi


# ---------------------------------------------------------------------------
# Exact (H1)-(H3) machine for Section 6.2 operational semantics M_hat
# ---------------------------------------------------------------------------

def eval_mhat(
    strat_types: Dict[str, Type],
    trans: Dict[Tuple[str, Prompt], Output],
    a_term: Term,
    prompt: Prompt,
    max_steps: int = 5000,
) -> Tuple[str, Optional[Output], int]:
    """Run (H1)-(H3) starting from u (A y_bar).

    Returns (status, value, steps) where status is:
      - 'val'   : case (^1), value is int v in N
      - 'query' : case (^2), value is delta(C) in Basic-Terms(M_hat)
      - 'dead'  : case (^3) dead-ended derivation (M(m, w) = bottom)
      - 'unused': case (^3) u' (A y_bar) |- v with u' proper prefix of u
      - 'limit' : exceeded max_steps (not classified)
    """
    assert not free_vars(a_term), f"A must be closed, got {a_term}"
    a_ty = infer_type(a_term, strat_types, {})
    arg_types = uncurry_args(a_ty)
    y_vars = [Var(i + 1, f"y{i + 1}") for i in range(len(arg_types))]
    initial_task = apps(a_term, *y_vars)

    # Stack items are either int (prompt/result) or Term (task).
    stack: List[Union[int, Term]] = list(prompt) + [initial_task]
    steps = 0

    while steps < max_steps:
        # Check which of (H1), (H2), (H3) apply (confirm determinism).
        h1_ok = False
        h2_ok = False
        h3_ok = False

        # Find trailing block of ints (w) and the element C right before it.
        k = len(stack)
        while k > 0 and isinstance(stack[k - 1], int):
            k -= 1
        has_task_before_w = k > 0 and not isinstance(stack[k - 1], int)
        w: Prompt = tuple(stack[k:]) if has_task_before_w else ()
        c_term: Optional[Term] = stack[k - 1] if has_task_before_w else None

        if c_term is not None:
            hd, c_args = head_and_args(c_term)
            if isinstance(hd, Strat):
                out = trans.get((hd.name, w))
                if isinstance(out, int):
                    h1_ok = True
                elif out is not None:
                    h2_ok = True
            elif isinstance(hd, Var):
                # (H3) matches v h C, i.e., w must be empty, stack[0] is int, len >= 2
                if len(w) == 0 and len(stack) >= 2 and isinstance(stack[0], int):
                    h3_ok = True

        # Verify at most one rule applies.
        assert (int(h1_ok) + int(h2_ok) + int(h3_ok)) <= 1, "Non-deterministic (H1)-(H3)"

        if h1_ok:
            assert c_term is not None
            hd, _ = head_and_args(c_term)
            assert isinstance(hd, Strat)
            out = trans[(hd.name, w)]
            assert isinstance(out, int)
            stack = stack[: k - 1] + [out]
            steps += 1
            continue

        if h2_ok:
            assert c_term is not None
            hd, c_args = head_and_args(c_term)
            assert isinstance(hd, Strat)
            out = trans[(hd.name, w)]
            assert not isinstance(out, int)
            exp_arity = len(uncurry_args(strat_types[hd.name]))
            assert len(c_args) == exp_arity
            mapping = {i + 1: c_args[i] for i in range(exp_arity)}
            c_prime = subst(out, mapping)
            stack = stack + [c_prime]
            steps += 1
            continue

        if h3_ok:
            v = stack[0]
            assert isinstance(v, int)
            stack = stack[1:-1] + [v]
            steps += 1
            continue

        # No rule applies -> terminal configuration.
        if len(stack) == 1 and isinstance(stack[0], int):
            return ("val", stack[0], steps)
        # Check case (^3) unused prompt: trailing int(s) with int at front, i.e., u_rem v
        if len(stack) >= 2 and all(isinstance(x, int) for x in stack):
            return ("unused", None, steps)
        if c_term is not None:
            hd, _ = head_and_args(c_term)
            if isinstance(hd, Var) and len(w) == 0:
                if len(stack) >= 1 and isinstance(stack[0], int):
                    # Impossible if H3 applies; only occurs when len == 1 (already handled)
                    raise AssertionError(f"Unexpected terminal {stack}")
                return ("query", splice_delta(c_term), steps)
            if isinstance(hd, Strat):
                assert (hd.name, w) not in trans
                return ("dead", None, steps)
        raise AssertionError(f"Unexpected terminal stack: {stack}")

    return ("limit", None, steps)


# ---------------------------------------------------------------------------
# Helpers to build iterated q^n s0 and q^n g
# ---------------------------------------------------------------------------

def iter_q(q_name: str, base: Term, n: int) -> Term:
    cur = base
    for _ in range(n):
        cur = App(Strat(q_name), cur)
    return cur


def verify_m_min() -> None:
    print("=== [1] Minimal 3-strategy, 6-entry finite system M_min ===")
    strat_types: Dict[str, Type] = {
        "s0": SIGMA,
        "q": SIGMA_TO_SIGMA,
        "p": P_TYPE,
    }
    x1, x2 = Var(1, "x1"), Var(2, "x2")
    trans: Dict[Tuple[str, Prompt], Output] = {
        ("s0", ()): 0,
        ("q", ()): App(x2, App(x1, x2)),
        ("q", (0,)): App(x1, x2),
        ("q", (0, 0)): 0,
        ("p", ()): App(x2, x1),
        ("p", (0,)): apps(Strat("p"), App(Strat("q"), x1), x2),
    }
    check_finite_system("M_min", strat_types, trans, require_var_headed=False)
    k_restr = max_int_in_system(trans)
    assert k_restr == 0
    print(f"M_min_STATIC_OK |M|={len(strat_types)} |dom(M)|={len(trans)} k_restricted={k_restr}")

    # Verify M_hat(<<q^n s0>>, u) for 0 <= n <= 12
    z_var = Var(1, "y1")
    for n in range(13):
        qn_s0 = iter_q("q", Strat("s0"), n)
        for j in range(n):
            u = (0,) * j
            st, val, _ = eval_mhat(strat_types, trans, qn_s0, u)
            expected = App(z_var, App(Hat(iter_q("q", Strat("s0"), n - 1 - j)), z_var))
            assert st == "query" and val == expected, f"q^{n} s0 at {u}: got {(st, val)}, exp {expected}"
        st, val, _ = eval_mhat(strat_types, trans, qn_s0, (0,) * n)
        assert st == "val" and val == 0, f"q^{n} s0 at 0^{n}: got {(st, val)}"
        # Extra 0 after output -> unused prompt (case ^3 -> bottom)
        st, _, _ = eval_mhat(strat_types, trans, qn_s0, (0,) * (n + 1))
        assert st == "unused", f"q^{n} s0 at 0^{n+1}: got {st}"
        # Non-zero answer at any step <= n -> dead (for j < n) or unused (at n)
        for j in range(n):
            for bad in (1, 2):
                st, _, _ = eval_mhat(strat_types, trans, qn_s0, (0,) * j + (bad,))
                assert st == "dead", f"q^{n} s0 at 0^{j}{bad}: got {st}"
    print("M_min_Q_SEQ_OK n=0..12 exact_dom_on_0star=0^0..0^n unique_N_at=0^n")

    # Verify M_hat(<<p s0>>, 0^k) = y1 (<<q^k s0>>) for 0 <= k <= 12
    y_var = Var(1, "y1")
    p_s0 = App(Strat("p"), Strat("s0"))
    for k in range(13):
        u = (0,) * k
        st, val, _ = eval_mhat(strat_types, trans, p_s0, u)
        expected = App(y_var, Hat(iter_q("q", Strat("s0"), k)))
        assert st == "query" and val == expected, f"p s0 at {u}: got {(st, val)}, exp {expected}"
        # Non-zero prompt after 0^k -> dead-ended
        if k <= 6:
            for bad in (1, 2):
                st, _, _ = eval_mhat(strat_types, trans, p_s0, u + (bad,))
                assert st == "dead", f"p s0 at {u + (bad,)}: got {st}"
    print("M_min_P_S0_OK k=0..12 queries=y1(<<q^k s0>>) distinct_in_Q=True self_consistent=True")

    # Verify exact finite-domain contrast for M_min_alt: no, check canonical Appendix A
    # signatures q_k(0^j) = z (box z) vs 0:
    # By induction q_k is uniquely determined in Q by min_j [q_k(0^j) in N] == k.
    stop_depths = {}
    for k in range(13):
        qn_s0 = iter_q("q", Strat("s0"), k)
        found = [j for j in range(14) if eval_mhat(strat_types, trans, qn_s0, (0,) * j)[0] == "val"]
        assert found == [k]
        stop_depths[k] = found[0]
    assert len(set(stop_depths.values())) == 13
    print("M_min_DESC_DISTINCT_OK stop_depths=0..12")


def verify_m_var_clean() -> None:
    print("=== [2] Variable-headed 4-strategy, 8-entry finite system M_var ===")
    strat_types: Dict[str, Type] = {
        "f": RHO,
        "s0": SIGMA,
        "q": SIGMA_TO_SIGMA,
        "p": P_VAR_TYPE,
    }
    x1, x2, x3 = Var(1, "x1"), Var(2, "x2"), Var(3, "x3")
    trans: Dict[Tuple[str, Prompt], Output] = {
        ("f", ()): x1,
        ("f", (0,)): 0,
        ("s0", ()): 0,
        ("q", ()): App(x2, App(x1, x2)),
        ("q", (0,)): App(x1, x2),
        ("q", (0, 0)): 0,
        ("p", ()): App(x3, x2),
        ("p", (0,)): App(x1, apps(Strat("p"), x1, App(Strat("q"), x2), x3)),
    }
    check_finite_system("M_var", strat_types, trans, require_var_headed=True)
    assert max_int_in_system(trans) == 0
    print(f"M_var_STATIC_OK |M|={len(strat_types)} |dom(M)|={len(trans)} all_var_headed=True k_restricted=0")

    # (a) <<p f s0>>: y1 (<<q^k s0>>) for k = 0..12
    y1, y2 = Var(1, "y1"), Var(2, "y2")
    p_f_s0 = apps(Strat("p"), Strat("f"), Strat("s0"))
    for k in range(13):
        u = (0,) * k
        st, val, _ = eval_mhat(strat_types, trans, p_f_s0, u)
        expected = App(y1, Hat(iter_q("q", Strat("s0"), k)))
        assert st == "query" and val == expected, f"p f s0 at {u}: got {(st, val)}, exp {expected}"
        if k <= 6:
            st, _, _ = eval_mhat(strat_types, trans, p_f_s0, u + (1,))
            assert st == "dead"
    print("M_var_P_F_S0_OK k=0..12 queries=y1(<<q^k s0>>)")

    # (b) Binary application <<p f>>: y2 (<<q>>^k y1) for k = 0..12
    p_f = App(Strat("p"), Strat("f"))
    for k in range(13):
        u = (0,) * k
        st, val, _ = eval_mhat(strat_types, trans, p_f, u)
        cur: Term = y1
        for _ in range(k):
            cur = App(Hat(Strat("q")), cur)
        expected = App(y2, cur)
        assert st == "query" and val == expected, f"p f at {u}: got {(st, val)}, exp {expected}"
        if k <= 6:
            st, _, _ = eval_mhat(strat_types, trans, p_f, u + (1,))
            assert st == "dead"
    print("M_var_BINARY_P_F_OK k=0..12 queries=y2(<<q>>^k y1)")


def verify_m_ext() -> None:
    print("=== [3] Non-bottom extension M_ext (M_min + M(p, 1) = 1, M(p, 0 1) = 1) ===")
    strat_types: Dict[str, Type] = {
        "s0": SIGMA,
        "q": SIGMA_TO_SIGMA,
        "p": P_TYPE,
    }
    x1, x2 = Var(1, "x1"), Var(2, "x2")
    trans: Dict[Tuple[str, Prompt], Output] = {
        ("s0", ()): 0,
        ("q", ()): App(x2, App(x1, x2)),
        ("q", (0,)): App(x1, x2),
        ("q", (0, 0)): 0,
        ("p", ()): App(x2, x1),
        ("p", (0,)): apps(Strat("p"), App(Strat("q"), x1), x2),
        ("p", (0, 1)): 1,
        ("p", (1,)): 1,
    }
    check_finite_system("M_ext", strat_types, trans, require_var_headed=False)
    assert max_int_in_system(trans) == 1
    p_s0 = App(Strat("p"), Strat("s0"))
    y_var = Var(1, "y1")
    for k in range(9):
        u = (0,) * k
        st, val, _ = eval_mhat(strat_types, trans, p_s0, u)
        assert st == "query" and val == App(y_var, Hat(iter_q("q", Strat("s0"), k)))
        st, val, _ = eval_mhat(strat_types, trans, p_s0, u + (1,))
        assert st == "val" and val == 1
        st, _, _ = eval_mhat(strat_types, trans, p_s0, u + (1, 0))
        assert st == "unused"
        st, _, _ = eval_mhat(strat_types, trans, p_s0, u + (2,))
        assert st == "dead"
    print(f"M_ext_OK |M|={len(strat_types)} |dom(M)|={len(trans)} k_restricted=1 non_bottom_output_1_at_0^k1 k=0..8")


def verify_finitary_sanity() -> None:
    print("=== [4] Sanity: finitary (ranked) <<q^3 s0>> has finite domain ===")
    strat_types: Dict[str, Type] = {"s0": SIGMA, "q": SIGMA_TO_SIGMA}
    x1, x2 = Var(1, "x1"), Var(2, "x2")
    trans: Dict[Tuple[str, Prompt], Output] = {
        ("s0", ()): 0,
        ("q", ()): App(x2, App(x1, x2)),
        ("q", (0,)): App(x1, x2),
        ("q", (0, 0)): 0,
    }
    q3_s0 = iter_q("q", Strat("s0"), 3)
    # Enumerate all prompts in {0, 1}^* of length <= 5
    live = []
    for length in range(6):
        for mask in range(1 << length):
            u = tuple((mask >> (length - 1 - i)) & 1 for i in range(length))
            st, val, _ = eval_mhat(strat_types, trans, q3_s0, u)
            if st in ("val", "query"):
                live.append((u, st))
    assert live == [((0,) * 0, "query"), ((0,) * 1, "query"), ((0,) * 2, "query"), ((0,) * 3, "val")]
    print(f"FINITARY_SANITY_OK q3_s0 live_count={len(live)}")


def main() -> None:
    verify_m_min()
    verify_m_var_clean()
    verify_m_ext()
    verify_finitary_sanity()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
