#!/usr/bin/env python3
r"""Exact zero-float verifier for Moser & Schnabl (2011), arXiv:0904.0570 Section 5 conjecture.

Verifies our proof improving Theorem thm:elemwall from triple exponential
2^(2^(n * 2^(D * (f(n) + 2)))) to double exponential 2^(n * 2^(D * (f(n) + 2))):
1. Exact arithmetic checks of Lemma 2(2) (geometric sum) and Lemma 2(3)
   (A_b <= 2^(2^(D*(b+1))) and (2*A_b)^n <= 2^(n * 2^(D*(b+2)))).
2. Exact computation of DP(R), b(t) = dh(t#, ->_{DP(R)/R}), and w(t) on:
   - RSde (Example ex:dplowerbound, n=0,1,2) including exact 2^(2^n) + 2^n - 2 lower bound
   - 7 adversarial TRSs (subterm-of-LHS excluded from DP, non-linear LHS, collapsing,
     duplicating, nullary defined symbols, b=0 with defined proper subterm, K=1 unary,
     non-ground initial terms)
   - 250 randomly generated terminating TRSs (checking every reachable rewrite edge
     and initial weight bound w(s) <= (2*A_m)^|s| <= 2^(|s| * 2^(D*(m+2)))).
"""

import itertools
import random
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

# Term representation: ("var", name) or (fn_symbol, (arg_tuples...))
Term = Tuple[str, object]

def is_var(t: Term) -> bool:
    return t[0] == "var"

def vars_of(t: Term) -> FrozenSet[str]:
    if is_var(t):
        return frozenset({str(t[1])})
    acc: FrozenSet[str] = frozenset()
    for a in t[1]:  # type: ignore[attr-defined]
        acc = acc | vars_of(a)
    return acc

def size_t(t: Term) -> int:
    if is_var(t):
        return 1
    return 1 + sum(size_t(a) for a in t[1])  # type: ignore[attr-defined]

def subterms_t(t: Term) -> List[Term]:
    res = [t]
    if not is_var(t):
        for a in t[1]:  # type: ignore[attr-defined]
            res.extend(subterms_t(a))
    return res

def proper_subterms_t(t: Term) -> List[Term]:
    if is_var(t):
        return []
    res: List[Term] = []
    for a in t[1]:  # type: ignore[attr-defined]
        res.extend(subterms_t(a))
    return res

def match_pat(pat: Term, term: Term, env: Dict[str, Term]) -> Optional[Dict[str, Term]]:
    if is_var(pat):
        name = str(pat[1])
        if name in env:
            return env if env[name] == term else None
        ne = dict(env)
        ne[name] = term
        return ne
    if is_var(term):
        return None
    pargs = pat[1]  # type: ignore[assignment]
    targs = term[1]  # type: ignore[assignment]
    if pat[0] != term[0] or len(pargs) != len(targs):  # type: ignore[arg-type]
        return None
    cur: Optional[Dict[str, Term]] = env
    for p, a in zip(pargs, targs):  # type: ignore[arg-type]
        assert cur is not None
        cur = match_pat(p, a, cur)
        if cur is None:
            return None
    return cur

def apply_subst(pat: Term, env: Dict[str, Term]) -> Term:
    if is_var(pat):
        return env[str(pat[1])]
    return (pat[0], tuple(apply_subst(a, env) for a in pat[1]))  # type: ignore[attr-defined]

def V(name: str) -> Term:
    return ("var", name)

def T(fn: str, *args: Term) -> Term:
    return (fn, args)

def make_A_table(K: int, max_b: int) -> List[int]:
    assert K >= 1
    table = [1 << K]
    for _ in range(max_b):
        prev = table[-1]
        table.append((2 * prev) ** K)
    return table

def get_A(K: int, b: int) -> int:
    assert K >= 1 and b >= 0
    v = 1 << K
    for _ in range(b):
        v = (2 * v) ** K
    return v

def D_of(K: int) -> int:
    assert K >= 1
    d = (2 * K - 1).bit_length()
    assert d >= 1 and (1 << d) >= 2 * K
    if d > 1:
        assert (1 << (d - 1)) < 2 * K
    return d

# ---------------------------------------------------------------------------
# 1. Exact arithmetic checks of Lemma 2(2) and Lemma 2(3)
# ---------------------------------------------------------------------------

def check_lemma2() -> None:
    # Lemma 2(2): sum_{i=1}^j M^{s_i} <= M^{sum s_i} for M >= 2, j >= 1, s_i >= 1
    sum_cases = 0
    for M in (2, 3, 4, 8, 16):
        for j in range(1, 5):
            for tup in itertools.product((1, 2, 3), repeat=j):
                assert sum(M ** s for s in tup) <= M ** sum(tup)
                sum_cases += 1

    # Lemma 2(3): A_b <= 2^(2^(D*(b+1))) and (2*A_b)^n <= 2^(n * 2^(D*(b+2)))
    exp_cases = 0
    for K in range(1, 15):
        D = D_of(K)
        L = K  # exact log2(A_0)
        for b in range(0, 6):
            assert L <= (1 << (D * (b + 1)))
            assert 1 + L <= 2 * L <= (1 << (D * (b + 1) + 1)) <= (1 << (D * (b + 2)))
            for n in range(0, 6):
                # Check exact inequality on exponents: n*(1+L) <= n * 2^(D*(b+2))
                assert n * (1 + L) <= n * (1 << (D * (b + 2)))
                exp_cases += 1
            L = K * (L + 1)
        # Also verify exact integer equality A_b == 2^{L_b} for small b
        L_small = K
        for b in range(0, 3):
            assert get_A(K, b) == (1 << L_small)
            L_small = K * (L_small + 1)
    print(f"LEMMA2_OK sum_cases={sum_cases} exp_cases={exp_cases}")

# ---------------------------------------------------------------------------
# 2. Exact TRS engine verifying Prop 4, Lemma 3, Lemma 5, and Theorem
# ---------------------------------------------------------------------------

Rule = Tuple[Term, Term]

def build_dp(rules: List[Rule], defined: Set[str], strict_require: bool = True) -> Optional[List[Rule]]:
    # Exact definition arxiv.tex:476-479:
    # { l# -> u# | l -> r in R, u subterm r, root(u) in D, u not proper subterm l }
    dps: List[Rule] = []
    for l, r in rules:
        assert not is_var(l) and vars_of(r).issubset(vars_of(l))
        psub_l = set(proper_subterms_t(l))
        for u in subterms_t(r):
            if not is_var(u) and u[0] in defined and u not in psub_l:
                if u == l:
                    if strict_require:
                        raise AssertionError("non-terminating rule l -> C[l]")
                    return None
                dps.append((l, u))
    return dps

def verify_trs_on_starts(
    name: str,
    rules: List[Rule],
    starts: List[Term],
    max_reach: int = 80,
    max_size: int = 30,
    strict_require: bool = True,
) -> Optional[Tuple[int, int]]:
    defined = {l[0] for l, _ in rules}
    K = max([1] + [size_t(r) for _, r in rules])
    D = D_of(K)
    dps = build_dp(rules, defined, strict_require=strict_require)
    if dps is None:
        return None

    def root_steps(t: Term) -> List[Term]:
        out: List[Term] = []
        for l, r in rules:
            env = match_pat(l, t, {})
            if env is not None:
                out.append(apply_subst(r, env))
        return out

    def steps(t: Term) -> List[Term]:
        if is_var(t):
            return []
        out = root_steps(t)
        op = t[0]
        args = t[1]  # type: ignore[assignment]
        for i, a in enumerate(args):  # type: ignore[arg-type]
            for a2 in steps(a):
                out.append((op, args[:i] + (a2,) + args[i + 1:]))  # type: ignore[index]
        return out

    def dp_root_steps(t: Term) -> List[Term]:
        out: List[Term] = []
        for l, u in dps:
            env = match_pat(l, t, {})
            if env is not None:
                out.append(apply_subst(u, env))
        return out

    reach_cache: Dict[Term, FrozenSet[Term]] = {}

    def get_reach(t: Term) -> Optional[FrozenSet[Term]]:
        if t in reach_cache:
            return reach_cache[t]
        seen: Set[Term] = {t}
        stack = [t]
        while stack:
            cur = stack.pop()
            for nxt in steps(cur):
                if nxt not in seen:
                    if len(seen) >= max_reach or size_t(nxt) > max_size:
                        return None
                    seen.add(nxt)
                    stack.append(nxt)
        res = frozenset(seen)
        reach_cache[t] = res
        return res

    def has_cycle(rset: FrozenSet[Term]) -> bool:
        color: Dict[Term, int] = {}
        for st in rset:
            if color.get(st, 0) != 0:
                continue
            stack = [(st, iter(steps(st)))]
            color[st] = 1
            while stack:
                node, it = stack[-1]
                try:
                    nxt = next(it)
                    if color.get(nxt, 0) == 1:
                        return True
                    if color.get(nxt, 0) == 0:
                        color[nxt] = 1
                        stack.append((nxt, iter(steps(nxt))))
                except StopIteration:
                    color[node] = 2
                    stack.pop()
        return False

    b_cache: Dict[Term, int] = {}
    b_active: Set[Term] = set()

    def b_val(t: Term) -> Optional[int]:
        if is_var(t) or t[0] not in defined:
            return 0
        if t in b_cache:
            return b_cache[t]
        if t in b_active:
            return None
        rset = get_reach(t)
        if rset is None:
            return None
        if has_cycle(rset):
            return None
        b_active.add(t)
        best = 0
        for u in rset:
            for v in dp_root_steps(u):
                bv = b_val(v)
                if bv is None:
                    b_active.remove(t)
                    return None
                if 1 + bv > best:
                    best = 1 + bv
        b_active.remove(t)
        b_cache[t] = best
        return best

    # Pre-check termination & finite b_val on all starts and reachable subterms
    all_rsets: List[FrozenSet[Term]] = []
    for s in starts:
        rset = get_reach(s)
        if rset is None or has_cycle(rset):
            if strict_require:
                raise AssertionError(f"{name}: reach limit or cycle on {s}")
            return None
        for u in rset:
            for sub in subterms_t(u):
                if not is_var(sub) and sub[0] in defined:
                    if b_val(sub) is None:
                        if strict_require:
                            raise AssertionError(f"{name}: non-finite b on {sub}")
                        return None
        all_rsets.append(rset)

    # Exact weight comparison via symbolic/integer evaluation
    max_b = max([0] + list(b_cache.values()))
    A_tab = make_A_table(K, max_b)

    w_cache: Dict[Term, int] = {}

    def weight(t: Term) -> int:
        if t in w_cache:
            return w_cache[t]
        if is_var(t):
            w_cache[t] = 1
            return 1
        op = t[0]
        args = t[1]  # type: ignore[assignment]
        S = sum(weight(a) for a in args)  # type: ignore[arg-type]
        if op not in defined:
            val = 1 + S
        else:
            val = A_tab[b_cache[t]] * (1 + S)
        w_cache[t] = val
        return val

    # Check Lemma 3 (root RHS bound), Lemma 5 (initial bound), and Prop 4 (strict decrease)
    edges = 0
    nodes = 0
    for s, rset in zip(starts, all_rsets):
        n = size_t(s)
        m = max([0] + [b_cache[sub] for sub in subterms_t(s) if not is_var(sub) and sub[0] in defined])
        ws = weight(s)
        assert ws + 1 <= (2 * A_tab[m]) ** n
        assert ws.bit_length() <= n * (1 << (D * (m + 2)))
        for u in rset:
            nodes += 1
            wu = weight(u)
            # Check Lemma 3 directly for every matching rule at root of u
            for l, r in rules:
                env = match_pat(l, u, {})
                if env is not None:
                    bu = b_cache[u]
                    S = sum(weight(a) for a in u[1])  # type: ignore[attr-defined]
                    M = 2 if bu == 0 else 2 * A_tab[bu - 1]
                    assert M ** K == A_tab[bu]
                    for r0 in subterms_t(r):
                        assert weight(apply_subst(r0, env)) + 1 <= (M ** size_t(r0)) * (S + 1)
            # Check Prop 4 on every single outgoing rewrite step u -> v
            for v in steps(u):
                wv = weight(v)
                assert wv < wu, f"{name}: {u} ({wu}) -> {v} ({wv})"
                edges += 1
    return nodes, edges

def check_adversarial_suite() -> None:
    suite: List[Tuple[str, List[Rule], List[Term], int, int]] = [
        # 1. RSde (Example ex:dplowerbound), f(s^n(0)) for n=0,1,2
        ("RSde", [
            (T("f", T("s", V("x"))), T("s", T("f", T("f", V("x"))))),
            (T("f", V("x")), T("c", V("x"), V("x"))),
        ], [
            T("f", T("0")),
            T("f", T("s", T("0"))),
            T("f", T("s", T("s", T("0")))),
        ], 2500, 40),
        # 2. Proper subterm of LHS excluded from DP: F(G(x)) -> H(G(x)), F(G(x)) -> G(x)
        ("subterm_lhs", [
            (T("F", T("G", V("x"))), T("H", T("G", V("x")))),
            (T("F", T("G", V("x"))), T("G", V("x"))),
            (T("G", T("s", V("x"))), T("G", V("x"))),
            (T("H", V("x")), T("c", V("x"), V("x"))),
        ], [T("F", T("G", T("s", T("0")))), T("F", T("G", V("z")))], 80, 30),
        # 3. Non-linear LHS + collapsing + duplicating RHS + non-ground start
        ("nonlinear_collapsing", [
            (T("F", V("x"), V("x")), T("G", V("x"), V("x"))),
            (T("G", T("s", V("x")), V("y")), T("H", T("s", V("x")), V("y"))),
            (T("H", T("s", V("x")), V("y")), T("F", V("x"), V("y"))),
            (T("F", T("0"), V("y")), V("y")),
        ], [T("F", T("s", T("0")), T("s", T("0"))), T("F", T("s", V("z")), T("s", V("z")))], 80, 30),
        # 4. Nullary defined symbols
        ("nullary_def", [
            (T("a"), T("b")),
            (T("b"), T("c", T("0"), T("0"))),
            (T("F", T("c", V("x"), V("y"))), T("c", T("a"), V("x"))),
        ], [T("F", T("a")), T("F", T("b"))], 80, 30),
        # 5. b = 0 with defined proper subterm of LHS copied twice on RHS
        ("subterm_b0", [
            (T("F", T("G", V("x"))), T("c", T("G", V("x")), T("G", V("x")))),
            (T("G", V("x")), T("0")),
        ], [T("F", T("G", T("G", T("0"))))], 80, 30),
        # 6. K = 1 unary rule (edge case for A_b = 2^(b+1))
        ("K1_unary", [
            (T("f", T("s", V("x"))), T("g", V("x"))),
            (T("g", T("s", V("x"))), T("f", V("x"))),
            (T("f", T("0")), T("0")),
        ], [T("f", T("s", T("s", T("s", T("0")))))], 80, 30),
        # 7. Nested DP RHS: F(s(x)) -> G(G(x), G(x)), G(x, y) -> c(x, y)
        ("nested_rhs", [
            (T("F", T("s", V("x"))), T("G", T("G", V("x"), V("x")), T("G", V("x"), V("x")))),
            (T("G", V("x"), V("y")), T("c", V("x"), V("y"))),
        ], [T("F", T("s", T("0"))), T("F", T("s", T("s", T("0"))))], 80, 30),
        # 8. Proper subterm G(x) inside G(G(x))
        ("nested_subterm_lhs", [
            (T("F", T("G", V("x"))), T("G", T("G", V("x")))),
            (T("G", T("0")), T("0")),
        ], [T("F", T("G", T("0"))), T("F", T("G", T("G", T("0"))))], 80, 30),
    ]
    total_nodes = 0
    total_edges = 0
    for name, rules, starts, mr, ms in suite:
        res = verify_trs_on_starts(name, rules, starts, max_reach=mr, max_size=ms, strict_require=True)
        assert res is not None
        total_nodes += res[0]
        total_edges += res[1]

    # Confirm exact RSde derivation length lower bound at n=0,1,2: 2^(2^n) + 2^n - 2
    rsde = suite[0][1]
    for n in (0, 1, 2):
        t = T("0")
        for _ in range(n):
            t = T("s", t)
        t = T("f", t)
        # Compute exact dh(t, ->_RSde)
        memo: Dict[Term, int] = {}
        def dh(u: Term) -> int:
            if u in memo:
                return memo[u]
            best = 0
            def all_st(v: Term) -> List[Term]:
                out = []
                for l, r in rsde:
                    env = match_pat(l, v, {})
                    if env is not None:
                        out.append(apply_subst(r, env))
                if not is_var(v):
                    va = v[1]  # type: ignore[assignment]
                    for i, a in enumerate(va):  # type: ignore[arg-type]
                        for a2 in all_st(a):
                            out.append((v[0], va[:i] + (a2,) + va[i + 1:]))  # type: ignore[index]
                return out
            best = max([0] + [1 + dh(v) for v in all_st(u)])
            memo[u] = best
            return best
        actual = dh(t)
        lb = (1 << (1 << n)) + (1 << n) - 2
        assert actual == lb, (n, actual, lb)
    print(f"ADVERSARIAL_TRS_OK trs={len(suite)} nodes={total_nodes} edges={total_edges} rsde_exact=(1,4,18)")

def check_random_fuzz() -> None:
    rng = random.Random(20261224)
    SIG: List[Tuple[str, int]] = [("f", 1), ("g", 2), ("h", 0), ("s", 1), ("c", 2), ("0", 0)]
    ARITY = dict(SIG)

    def rand_term(syms: List[Tuple[str, int]], vs: List[str], max_d: int) -> Term:
        if max_d == 0:
            choices: List[Term] = [V(v) for v in vs] + [(f, ()) for f, a in syms if a == 0]
            return rng.choice(choices)
        f, a = rng.choice(syms)
        return (f, tuple(rand_term(syms, vs, max_d - 1) for _ in range(a)))

    tested = 0
    total_nodes = 0
    total_edges = 0
    while tested < 250:
        nr = rng.randint(1, 4)
        rules: List[Rule] = []
        for _ in range(nr):
            lf = rng.choice(["f", "g", "h"])
            la = ARITY[lf]
            l = (lf, tuple(rand_term(SIG, ["x", "y"], rng.randint(0, 1)) for _ in range(la)))
            lv = sorted(vars_of(l))
            def rt(d: int) -> Term:
                if d == 0:
                    ch: List[Term] = [V(v) for v in lv] + [T("0")]
                    return rng.choice(ch)
                fn, ar = rng.choice(SIG)
                return (fn, tuple(rt(d - 1) for _ in range(ar)))
            r = rt(rng.randint(0, 2))
            rules.append((l, r))
        starts = [rand_term(SIG, ["z"], 2) for _ in range(3)]
        res = verify_trs_on_starts(f"rand_{tested}", rules, starts, max_reach=40, max_size=25, strict_require=False)
        if res is not None:
            tested += 1
            total_nodes += res[0]
            total_edges += res[1]
    print(f"RANDOM_FUZZ_OK trs={tested} nodes={total_nodes} edges={total_edges}")

def main() -> None:
    check_lemma2()
    check_adversarial_suite()
    check_random_fuzz()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
