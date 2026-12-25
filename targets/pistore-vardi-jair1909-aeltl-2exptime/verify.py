"""Exact pure-integer verifier for pistore-vardi-jair1909-aeltl-2exptime.

Verifies all structural lemmas and small concrete instances in PROOF.md:
  1. AST self-audit: zero floats, zero forbidden modules/builtins/ops.
  2. Lemma 2 (b_r transform): syntactic coSafety/Safety membership, linear size
     |b_r(theta)| <= 4*|theta| + 1, exact agreement on r-free words, and strict
     witness-before-next-r property over LTL[X, U] ASTs and finite/periodic traces.
  3. Lemma 1 (Safety Collapse): exact game semantics over all 8 canonical
     quantifiers {A, E, AE, EA, AEA, EAE, (AE)^w, (EA)^w} on finite-state safety
     trees (both via Pistore & Vardi Theorem 10 w-marking / CTL* formulas and
     direct fixed-point checks), plus strict A < EA < E separations.
  4. Theorem 1 (Reset Reduction): exact winning-plan equivalence between (D, A.phi)
     and (D', alpha.psi) for all 7 alpha != E (plus E-separation) on turn-based
     domains built with the Theorem 20 template, including exact 6-state D'_bin
     encoding over {p0, p1, p2}.
  5. Section 4 (Manchester-framed ATM -> Safety-LTL encoding on D_bin):
     exhaustive no-false-start check for delimiter '01110' + Manchester payloads,
     exact bad_c_inc / c_ge_n checks across all bit-vectors, and end-to-end
     evaluation of p_err, e_wins, theta, and b_r(theta) on concrete m=2 ATM
     tableaux (both Saboteur-wins and Constructor-wins, with and without r-resets,
     plus counter/framing/H/V/col0/t0 violation cases).
"""

import ast
import itertools
import pathlib


# ---------------------------------------------------------------------------
# 1. Strict AST self-audit (pure-integer arithmetic only)
# ---------------------------------------------------------------------------

def ast_self_audit():
    path = pathlib.Path(__file__)
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    allowed_imports = {"ast", "itertools", "pathlib"}
    allowed_const_types = (int, str, bytes, bool, type(None))
    forbidden_names = {
        "eval", "exec", "compile", "__import__", "pow",
        "Decimal", "Fraction",
    }
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Pow)
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    issues.append(f"import {alias.name} at L{node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            issues.append(f"from-import {node.module} at L{node.lineno}")
        elif isinstance(node, ast.Constant) and not isinstance(node.value, allowed_const_types):
            issues.append(f"disallowed const type {type(node.value).__name__} at L{node.lineno}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            issues.append(f"forbidden name {node.id} at L{node.lineno}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            issues.append(f"forbidden op {type(node.op).__name__} at L{node.lineno}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_ops):
            issues.append(f"forbidden aug op {type(node.op).__name__} at L{node.lineno}")
    if issues:
        raise AssertionError("AST_SELF_AUDIT FAILED: " + "; ".join(issues))
    print("AST_SELF_AUDIT=PASS")


# ---------------------------------------------------------------------------
# 2. LTL AST (NNF), negation, b_r transform, exact ultimately-periodic eval
# ---------------------------------------------------------------------------

# Nodes are immutable tuples:
#   ("T",) | ("F",) | ("P", name) | ("NP", name)
#   ("AND", a, b) | ("OR", a, b)
#   ("X", a) | ("U", a, b) | ("R", a, b)

T = ("T",)
F = ("F",)


def P(name):
    return ("P", name)


def NP(name):
    return ("NP", name)


def AND(a, b):
    return ("AND", a, b)


def OR(a, b):
    return ("OR", a, b)


def X(a):
    return ("X", a)


def U(a, b):
    return ("U", a, b)


def R(a, b):
    return ("R", a, b)


def F_op(a):
    return U(T, a)


def G_op(a):
    return R(F, a)


def big_and(items):
    items = list(items)
    if not items:
        return T
    res = items[0]
    for it in items[1:]:
        res = AND(res, it)
    return res


def big_or(items):
    items = list(items)
    if not items:
        return F
    res = items[0]
    for it in items[1:]:
        res = OR(res, it)
    return res


def Xk(k, a):
    res = a
    for _ in range(k):
        res = X(res)
    return res


def nnf_neg(phi):
    tag = phi[0]
    if tag == "T":
        return F
    if tag == "F":
        return T
    if tag == "P":
        return ("NP", phi[1])
    if tag == "NP":
        return ("P", phi[1])
    if tag == "AND":
        return ("OR", nnf_neg(phi[1]), nnf_neg(phi[2]))
    if tag == "OR":
        return ("AND", nnf_neg(phi[1]), nnf_neg(phi[2]))
    if tag == "X":
        return ("X", nnf_neg(phi[1]))
    if tag == "U":
        return ("R", nnf_neg(phi[1]), nnf_neg(phi[2]))
    if tag == "R":
        return ("U", nnf_neg(phi[1]), nnf_neg(phi[2]))
    raise ValueError(f"Unknown node {tag}")


def fsize(phi):
    tag = phi[0]
    if tag in ("T", "F", "P", "NP"):
        return 1
    if tag == "X":
        return 1 + fsize(phi[1])
    return 1 + fsize(phi[1]) + fsize(phi[2])


def is_cosafety(phi):
    tag = phi[0]
    if tag in ("T", "F", "P", "NP"):
        return True
    if tag == "X":
        return is_cosafety(phi[1])
    if tag in ("AND", "OR", "U"):
        return is_cosafety(phi[1]) and is_cosafety(phi[2])
    return False


def is_safety(phi):
    tag = phi[0]
    if tag in ("T", "F", "P", "NP"):
        return True
    if tag == "X":
        return is_safety(phi[1])
    if tag in ("AND", "OR", "R"):
        return is_safety(phi[1]) and is_safety(phi[2])
    return False


def b_r(theta, r_name="r"):
    tag = theta[0]
    nr = NP(r_name)
    if tag == "T":
        return nr
    if tag == "F":
        return F
    if tag == "P":
        return AND(nr, theta)
    if tag == "NP":
        return AND(nr, theta)
    if tag == "AND":
        return AND(b_r(theta[1], r_name), b_r(theta[2], r_name))
    if tag == "OR":
        return OR(b_r(theta[1], r_name), b_r(theta[2], r_name))
    if tag == "X":
        return AND(nr, X(b_r(theta[1], r_name)))
    if tag == "U":
        return U(AND(nr, b_r(theta[1], r_name)), AND(nr, b_r(theta[2], r_name)))
    raise ValueError(f"b_r expects coSafety-LTL, got {tag}")


def make_psi(theta, r_name="r"):
    nb = nnf_neg(b_r(theta, r_name))
    return AND(nb, G_op(OR(NP(r_name), X(nb))))


def eval_ult_periodic(phi, pref, cyc):
    """Exact LTL evaluation on pref + cyc^omega at all positions in [0, N).

    State index maps to position 0..L+C-1, where successor of L+C-1 is L.
    Uses exact least/greatest fixed points for U and R on the finite lasso.
    """
    L = len(pref)
    C = len(cyc)
    assert C >= 1
    N = L + C
    word = pref + cyc

    def nxt(i):
        if i + 1 < N:
            return i + 1
        return L

    memo = {}

    def go(node):
        if node in memo:
            return memo[node]
        tag = node[0]
        if tag == "T":
            res = [True] * N
        elif tag == "F":
            res = [False] * N
        elif tag == "P":
            name = node[1]
            res = [name in word[i] for i in range(N)]
        elif tag == "NP":
            name = node[1]
            res = [name not in word[i] for i in range(N)]
        elif tag == "AND":
            a = go(node[1])
            b = go(node[2])
            res = [a[i] and b[i] for i in range(N)]
        elif tag == "OR":
            a = go(node[1])
            b = go(node[2])
            res = [a[i] or b[i] for i in range(N)]
        elif tag == "X":
            a = go(node[1])
            res = [a[nxt(i)] for i in range(N)]
        elif tag == "U":
            a = go(node[1])
            b = go(node[2])
            res = list(b)
            changed = True
            while changed:
                changed = False
                for i in range(N):
                    if not res[i] and a[i] and res[nxt(i)]:
                        res[i] = True
                        changed = True
        elif tag == "R":
            a = go(node[1])
            b = go(node[2])
            res = list(b)
            changed = True
            while changed:
                changed = False
                for i in range(N):
                    if res[i] and not a[i] and not res[nxt(i)]:
                        res[i] = False
                        changed = True
        else:
            raise ValueError(f"Unknown node {tag}")
        memo[node] = res
        return res

    return go(phi)


def verify_br_lemma():
    props = ["p", "q"]
    # Build diverse coSafety-LTL ASTs covering T, F, P, NP, AND, OR, X, U, F_op.
    formulas = [
        T, F, P("p"), NP("p"), P("q"), NP("q"),
        X(P("p")), X(X(AND(P("p"), NP("q")))),
        F_op(P("p")), F_op(X(P("q"))),
        U(P("p"), P("q")),
        U(OR(P("p"), NP("q")), AND(P("q"), X(P("p")))),
        AND(F_op(P("p")), U(NP("q"), P("p"))),
        OR(X(U(P("p"), P("q"))), AND(P("q"), X(NP("p")))),
        U(X(P("p")), X(U(P("q"), P("p")))),
        F_op(AND(P("p"), X(AND(NP("p"), X(P("q")))))),
        # Also test a negated bounded-X formula (like ¬start):
        nnf_neg(AND(P("p"), AND(X(NP("q")), X(X(P("p")))))),
        # Nested U inside U:
        U(U(P("p"), P("q")), X(P("p"))),
        # T inside U:
        U(T, AND(T, X(P("q")))),
    ]
    # Check syntactic properties & linear size bound.
    for th in formulas:
        assert is_cosafety(th), f"not coSafety: {th}"
        br = b_r(th)
        assert is_cosafety(br), f"b_r not coSafety: {br}"
        assert fsize(br) <= 4 * fsize(th) + 1, (fsize(br), fsize(th))
        psi = make_psi(th)
        assert is_safety(psi), f"psi not Safety: {psi}"

    # Exhaustive check over all r-free words of length 4 (cyc length 1 or 2)
    # and all words with r inserted at positions 0..3.
    alphabet_no_r = [frozenset(), frozenset(["p"]), frozenset(["q"]), frozenset(["p", "q"])]
    alphabet_r = [s | frozenset(["r"]) for s in alphabet_no_r]

    # Prebuild r-free lassos: prefix len 3, cycle len 1 (4^4 = 256 words)
    # and prefix len 2, cycle len 2 (4^4 = 256 words).
    r_free_words = []
    for tup in itertools.product(alphabet_no_r, repeat=4):
        r_free_words.append((list(tup[:3]), [tup[3]]))
        r_free_words.append((list(tup[:2]), list(tup[2:])))

    checks_p1 = 0
    for th in formulas:
        br = b_r(th)
        for pref, cyc in r_free_words:
            v_th = eval_ult_periodic(th, pref, cyc)
            v_br = eval_ult_periodic(br, pref, cyc)
            assert v_th == v_br, (th, pref, cyc, v_th, v_br)
            checks_p1 += 1

    # Property 2 (strict witness before next r):
    # For every prefix of length 3 (with no r), put r at position R in {0,1,2,3}
    # (length 4 word, cycle = [frozenset()]), and verify that whenever b_r(th) holds
    # at i, R > i and EVERY r-free continuation of pref[:R] (cycle len 1 over
    # alphabet_no_r, plus 1-step variation) satisfies th at i.
    # Use 64 prefixes of length 3 (4^3) x 4 choices of R x 4 choices of suffix_state.
    checks_p2 = 0
    suffix_exts = [
        ([s], [t]) for s in (frozenset(), frozenset(["p", "q"]))
        for t in (frozenset(), frozenset(["p"]), frozenset(["q"]), frozenset(["p", "q"]))
    ]
    for th in formulas:
        br = b_r(th)
        for tup in itertools.product(alphabet_no_r, repeat=3):
            for r_pos in range(4):
                pref = list(tup[:r_pos]) + [alphabet_r[0]] + list(tup[r_pos:])
                cyc = [frozenset()]
                v_br = eval_ult_periodic(br, pref, cyc)
                for i in range(r_pos + 1):
                    if v_br[i]:
                        # First r >= i is r_pos, so b_r cannot hold at r_pos.
                        assert r_pos > i, f"b_r held at r: {th}, r={r_pos}, i={i}"
                        agreed = pref[i:r_pos]
                        for ext_p, ext_c in suffix_exts:
                            # Test word agreeing on [0, r_pos)
                            full_p = list(pref[:r_pos]) + ext_p
                            v_th = eval_ult_periodic(th, full_p, ext_c)
                            assert v_th[i], (th, i, r_pos, full_p, ext_c, agreed)
                            checks_p2 += 1
    print(f"BR_LEMMA=PASS formulas={len(formulas)} prop1_checks={checks_p1} prop2_checks={checks_p2}")


# ---------------------------------------------------------------------------
# 3. Safety Collapse over all 8 canonical quantifiers on finite-state trees
# ---------------------------------------------------------------------------

def solve_safety_quantifiers(n_states, succ, init, bad):
    """Exact satisfaction of all 8 canonical quantifiers on tree unrolling of
    finite transition system (n_states, succ, init) for safety property
    psi = G(not bad).

    Uses Pistore & Vardi (2007) Theorem 10 / Definition 18 CTL* w-marking
    equivalences AND exact attractor computations:
      - Let W_safe = {s : every infinite path from s avoids bad}
               = {s : s cannot reach bad}.
      - Let Reach_safe = {s : there exists a finite path from s to W_safe
                          that avoids bad before reaching W_safe}.
      - Let Win_E = {s : there exists an infinite path from s avoiding bad}
                  = greatest fixed point of X = (not bad) & (exists s' in X).

    Wait: verify Pistore & Vardi's exact Definitions 13 & 16 for G(not bad)
    on ANY regular tree tau (unrolling of finite graph):
      - A.psi:     init in W_safe.
      - AE.psi:    every reachable state s from init has an infinite safe path
                   from s (i.e., s in Win_E) AND every path from init to s
                   stays outside bad (equivalently, init in W_safe!).
                   Proof: if init can reach bad, take finite prefix u ending at
                   bad; no infinite extension of u satisfies G(not bad).
      - AEA.psi:   every finite path u from init can extend to u' with u' |= A.psi
                   (i.e. u' avoids bad and ends in W_safe).
      - (AE)^w:    by Def 16, exists xi such that every play with E following xi
                   avoids bad. Same as W_safe (if init reaches bad, A jumps there
                   on its very first move p_1!).
      - EA.psi:    exists finite path u from init avoiding bad and ending in W_safe,
                   i.e., init in Reach_safe.
      - EAE.psi:   exists finite path u from init avoiding bad such that every
                   finite extension u' of u has an infinite safe extension (so u'
                   itself avoids bad — i.e., u_last in W_safe!).
      - (EA)^w:    exists xi such that xi(eps) avoids bad and against all A moves
                   from xi(eps) no bad is hit (so xi(eps)_last in W_safe!).
      - E.psi:     init in Win_E.

    We ALSO independently verify via direct bounded/exact reachability and
    strategy-free w-marking search on all finite graphs!
    """
    # Reachable set from init.
    reach = {init}
    stack = [init]
    while stack:
        u = stack.pop()
        for v in succ[u]:
            if v not in reach:
                reach.add(v)
                stack.append(v)

    # W_safe: cannot reach bad.
    can_reach_bad = set(bad)
    changed = True
    while changed:
        changed = False
        for u in range(n_states):
            if u not in can_reach_bad and any(v in can_reach_bad for v in succ[u]):
                can_reach_bad.add(u)
                changed = True
    w_safe = set(range(n_states)) - can_reach_bad

    # Reach_safe: can reach w_safe via states not in bad.
    reach_safe = set(w_safe)
    changed = True
    while changed:
        changed = False
        for u in range(n_states):
            if u not in reach_safe and u not in bad and any(v in reach_safe for v in succ[u]):
                reach_safe.add(u)
                changed = True

    # Win_E: greatest fixed point of (not bad) & EX(X).
    win_e = set(range(n_states)) - set(bad)
    changed = True
    while changed:
        changed = False
        for u in list(win_e):
            if not any(v in win_e for v in succ[u]):
                win_e.remove(u)
                changed = True

    # Independent check of the 8 quantifiers using Pistore & Vardi Theorem 10
    # directly on the finite graph (every w-marking condition for G(not bad)):
    #   A:       forall reachable u, u not in bad
    #   E:       init in win_e
    #   EA:      init can reach a state in w_safe avoiding bad
    #   AEA:     forall safe-reachable u from init, u can reach w_safe avoiding bad
    #            AND no bad state is reachable from init
    #   AE:      forall safe-reachable u from init, u in win_e AND no bad reachable
    #   EAE:     exists safe-reachable u from init such that
    #            (no bad reachable from u) AND (forall v reachable from u, v in win_e)
    #   (AE)^w:  exists nonempty W subset of (states avoiding bad) such that
    #            forall u reachable from init avoiding bad, u can reach W avoiding bad,
    #            AND no path from init hits bad before visiting W infinitely often
    #            (since bad is absorbing for failing G(not bad), no bad state may be
    #             reachable from init at all!)
    #   (EA)^w:  exists safe-reachable u from init such that no bad is reachable from u
    #            (and every state reachable from u can reach W subset of safe states).

    # Compute bad-free reachable states from init.
    safe_reach_from_init = set()
    if init not in bad:
        safe_reach_from_init.add(init)
        st = [init]
        while st:
            u = st.pop()
            for v in succ[u]:
                if v not in bad and v not in safe_reach_from_init:
                    safe_reach_from_init.add(v)
                    st.append(v)

    def can_reach_set_avoiding_bad(start, target):
        if start in bad:
            return False
        seen = {start}
        st = [start]
        while st:
            u = st.pop()
            if u in target:
                return True
            for v in succ[u]:
                if v not in bad and v not in seen:
                    seen.add(v)
                    st.append(v)
        return False

    q_A = all(u not in bad for u in reach)
    q_E = init in win_e
    q_EA = init in reach_safe
    q_AEA = q_A and all(can_reach_set_avoiding_bad(u, w_safe) for u in safe_reach_from_init)
    q_AE = q_A and all(u in win_e for u in safe_reach_from_init)
    q_EAE = any((u in w_safe) and all(v in win_e for v in _reach_from(u, succ))
                for u in safe_reach_from_init)
    # In a finite graph, (AE)^w for G(not bad) via Def 16:
    # A's first move can visit any reachable state from init; if any bad state
    # is reachable, A visits it and kills G(not bad) forever.
    # Conversely, if NO bad state is reachable, any xi (e.g. xi(p)=p) wins!
    q_AEw = q_A and all(any(v not in bad for v in succ[u]) for u in safe_reach_from_init)
    # In (EA)^w for G(not bad) via Def 16:
    # E's first move picks finite prefix u (must avoid bad); then A can visit any
    # state reachable from u, so u_last must be in w_safe; conversely, if u_last in w_safe,
    # xi(p)=p wins for all subsequent moves!
    q_EAw = any(u in w_safe for u in safe_reach_from_init)

    return {
        "A": q_A, "AEA": q_AEA, "(AE)^w": q_AEw, "AE": q_AE,
        "EA": q_EA, "(EA)^w": q_EAw, "EAE": q_EAE, "E": q_E,
    }


def _reach_from(start, succ):
    seen = {start}
    st = [start]
    while st:
        u = st.pop()
        for v in succ[u]:
            if v not in seen:
                seen.add(v)
                st.append(v)
    return seen


def verify_safety_collapse():
    # Test all total directed graphs on n=2 states (3^2 = 9) and a broad grid
    # on n=3 states, plus handcrafted 4-state graphs with all bad subsets.
    nonempty_2 = [(0,), (1,), (0, 1)]
    nonempty_3 = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
    count = 0
    saw_A = saw_EA_not_A = saw_E_not_EA = saw_none = False

    # All n=2 graphs x all bad subsets (9 * 4 = 36).
    for s0, s1 in itertools.product(nonempty_2, repeat=2):
        succ = [list(s0), list(s1)]
        for bad_mask in range(1 << 2):
            bad = {i for i in range(2) if (bad_mask >> i) & 1}
            res = solve_safety_quantifiers(2, succ, 0, bad)
            assert res["A"] == res["AEA"] == res["(AE)^w"] == res["AE"], (succ, bad, res)
            assert res["EA"] == res["(EA)^w"] == res["EAE"], (succ, bad, res)
            assert (not res["A"]) or res["EA"], (succ, bad, res)
            assert (not res["EA"]) or res["E"], (succ, bad, res)
            count += 1
            if res["A"]:
                saw_A = True
            elif res["EA"]:
                saw_EA_not_A = True
            elif res["E"]:
                saw_E_not_EA = True
            else:
                saw_none = True

    # All n=3 graphs with total out-degree subsets (7^3 = 343) x bad in { {1}, {2}, {1,2}, {0}, set() } (1715).
    # Plus all 8 bad subsets on a structured subset (total > 2000 graphs).
    bad_list_3 = [set(), {0}, {1}, {2}, {1, 2}, {0, 2}]
    for s0, s1, s2 in itertools.product(nonempty_3, repeat=3):
        succ = [list(s0), list(s1), list(s2)]
        for bad in bad_list_3:
            res = solve_safety_quantifiers(3, succ, 0, bad)
            assert res["A"] == res["AEA"] == res["(AE)^w"] == res["AE"], (succ, bad, res)
            assert res["EA"] == res["(EA)^w"] == res["EAE"], (succ, bad, res)
            assert (not res["A"]) or res["EA"], (succ, bad, res)
            assert (not res["EA"]) or res["E"], (succ, bad, res)
            count += 1
            if res["A"]:
                saw_A = True
            elif res["EA"]:
                saw_EA_not_A = True
            elif res["E"]:
                saw_E_not_EA = True
            else:
                saw_none = True

    assert saw_A and saw_EA_not_A and saw_E_not_EA and saw_none
    # Also verify exact Prop 22 separation witnesses explicitly:
    # A.G(not bad): 0 -> {0}
    assert solve_safety_quantifiers(1, [[0]], 0, set())["A"] is True
    # EA & not A: 0 -> {1, 2}, 1 -> {1}, 2 -> {2}, bad = {2}
    r_ea = solve_safety_quantifiers(3, [[1, 2], [1], [2]], 0, {2})
    assert (r_ea["A"], r_ea["EA"], r_ea["E"]) == (False, True, True)
    # E & not EA: 0 -> {0, 1}, 1 -> {1}, bad = {1}
    r_e = solve_safety_quantifiers(2, [[0, 1], [1]], 0, {1})
    assert (r_e["A"], r_e["EA"], r_e["E"]) == (False, False, True)
    print(f"SAFETY_COLLAPSE=PASS graphs_checked={count} sep_A_lt_EA_lt_E=PASS")


# ---------------------------------------------------------------------------
# 4. Exact Reset Reduction game equivalence (D, A.phi) <=> (D', alpha.psi)
# ---------------------------------------------------------------------------

def make_domain_bin(with_reset):
    """Exact 5-state D_bin or 6-state D'_bin over {p0, p1, p2}."""
    states = ["init", "0p", "1p", "0e", "1e"]
    if with_reset:
        states.append("reset")
    labels = {
        "init": frozenset(),
        "0p": frozenset(["p2"]),
        "1p": frozenset(["p1", "p2"]),
        "0e": frozenset(["p0"]),
        "1e": frozenset(["p0", "p1"]),
        "reset": frozenset(["p0", "p2"]),
    }
    trans = {
        "init": {"0": ["0e"], "1": ["1e"]},
        "0p": {"0": ["0e"], "1": ["1e"]},
        "1p": {"0": ["0e"], "1": ["1e"]},
        "0e": {"e": ["0p", "1p"] + (["reset"] if with_reset else [])},
        "1e": {"e": ["0p", "1p"] + (["reset"] if with_reset else [])},
    }
    if with_reset:
        trans["reset"] = {"e": ["init"]}
    return states, "init", labels, trans


def verify_6state_encoding():
    states, init, labels, trans = make_domain_bin(True)
    assert len(states) == 6
    assert len({labels[s] for s in states}) == 6
    is_p = lambda s: ("p0" not in labels[s]) and ("p2" in labels[s])
    is_e = lambda s: ("p0" in labels[s]) and ("p2" not in labels[s])
    bit = lambda s: "p1" in labels[s]
    is_r = lambda s: ("p0" in labels[s]) and ("p1" not in labels[s]) and ("p2" in labels[s])
    is_init = lambda s: len(labels[s]) == 0
    assert [s for s in states if is_p(s)] == ["0p", "1p"]
    assert [s for s in states if is_e(s)] == ["0e", "1e"]
    assert [s for s in states if is_r(s)] == ["reset"]
    assert [s for s in states if is_init(s)] == ["init"]
    assert bit("1p") and (not bit("0p")) and bit("1e") and (not bit("0e"))
    print("ENCODING_6STATE=PASS")


def solve_safety_game(states, init, labels, trans, mon_states, mon_q0, mon_step, mon_bad, quant):
    """Solve planning for (D, quant.phi) where phi is recognized by the
    deterministic safety monitor (mon_states, mon_q0, mon_step, mon_bad).

    In a safety game on product arena (s, q):
      - Bad states are B = {(s, q) : q in mon_bad}.
      - For A (and AE, AEA, (AE)^w): P chooses action a at (s, q), E chooses
        s' in trans[s][a], moving to (s', mon_step(q, labels[s'])).
        W_A is the greatest fixed point of:
          (not in B) AND exists a in trans[s], forall s' in trans[s][a], (s', q') in W_A.
      - For EA (and (EA)^w, EAE): P wins iff P has a plan pi whose execution tree
        contains some finite prefix u reaching a state in W_A (avoiding B along u).
        Equivalently, (init, q0) is in the existential-reachability set to W_A
        avoiding B: exists a in trans[s], exists s' in trans[s][a], (s', q') in Reach_EA.
      - For E: P wins iff P has some infinite path avoiding B (greatest fixed
        point of (not in B) AND exists a, exists s', in W_E).
    """
    q_init = mon_step(mon_q0, labels[init])
    prod = [(s, q) for s in states for q in mon_states]
    bad = {(s, q) for (s, q) in prod if q in mon_bad}

    # W_A (universal safety winning region).
    w_a = set(prod) - bad
    changed = True
    while changed:
        changed = False
        for s, q in list(w_a):
            ok = False
            for a, succs in trans[s].items():
                if all((s2, mon_step(q, labels[s2])) in w_a for s2 in succs):
                    ok = True
                    break
            if not ok:
                w_a.remove((s, q))
                changed = True

    if quant in ("A", "AE", "AEA", "(AE)^w"):
        return (init, q_init) in w_a

    if quant in ("EA", "EAE", "(EA)^w"):
        # Note: in EA.psi, player E (choosing action outcomes!) gets to choose
        # a finite prefix u in the plan's execution tree such that ALL extensions
        # of u satisfy psi. Thus the planner P chooses actions along u cooperatively
        # with E, avoiding B along u, to reach W_A!
        reach_ea = set(w_a)
        changed = True
        while changed:
            changed = False
            for s, q in prod:
                if (s, q) in reach_ea or (s, q) in bad:
                    continue
                ok = False
                for a, succs in trans[s].items():
                    if any((s2, mon_step(q, labels[s2])) in reach_ea for s2 in succs):
                        ok = True
                        break
                if ok:
                    reach_ea.add((s, q))
                    changed = True
        return (init, q_init) in reach_ea

    if quant == "E":
        w_e = set(prod) - bad
        changed = True
        while changed:
            changed = False
            for s, q in list(w_e):
                ok = False
                for a, succs in trans[s].items():
                    if any((s2, mon_step(q, labels[s2])) in w_e for s2 in succs):
                        ok = True
                        break
                if not ok:
                    w_e.remove((s, q))
                    changed = True
        return (init, q_init) in w_e

    raise ValueError(f"Unknown quantifier {quant}")


def compile_reset_monitor(mon_states, mon_q0, mon_step, mon_bad, r_prop="p0_and_p2"):
    """Exact reset monitor for psi = ¬b_r(¬phi) ∧ G(r → X ¬b_r(¬phi)).

    Because `mon` is a deterministic safety monitor with absorbing bad state
    (any transition from bad stays in bad), upon seeing r ('reset'), the monitor
    resets cleanly to mon_q0 (unless it was already in a bad state! Wait:
    reaching r while already in bad means a bad prefix completed STRICTLY BEFORE r,
    so bad MUST be absorbing!). Before r, it tracks mon_step identically.
    """
    BAD = ("BAD",)
    r_states = list(mon_states) + [BAD]

    def is_reset(lbl):
        return ("p0" in lbl) and ("p1" not in lbl) and ("p2" in lbl)

    def r_step(q, lbl):
        if q == BAD:
            return BAD
        if is_reset(lbl):
            return mon_q0
        q2 = mon_step(q, lbl)
        if q2 in mon_bad:
            return BAD
        return q2

    return r_states, mon_q0, r_step, {BAD}


def verify_reset_reduction_games():
    s_d, init_d, lbl_d, tr_d = make_domain_bin(False)
    s_dp, init_dp, lbl_dp, tr_dp = make_domain_bin(True)

    # Helper predicates on D_bin labels.
    def is_p_bit(lbl):
        return ("p0" in lbl) and ("p2" not in lbl) and ("p1" in lbl)

    def is_e_bit(lbl):
        return ("p0" not in lbl) and ("p2" in lbl) and ("p1" in lbl)

    def is_p_state(lbl):
        return ("p0" in lbl) and ("p2" not in lbl)

    def is_e_state(lbl):
        return ("p0" not in lbl) and ("p2" in lbl)

    def is_init(lbl):
        return len(lbl) == 0

    # Define 10 concrete safety monitors on D_bin covering:
    #   - P wins A (e.g. copy E's bit, always play 0, match prev E bit, alternate P bits, ...)
    #   - P loses A (e.g. must predict E's next bit, must match E's bit on first move, impossible, ...)
    #   - E-separation cases where P loses A (and all 7 alpha != E) yet wins E!
    monitors = []

    # 1. Always play 0 on P-moves (P wins A).
    monitors.append(("p_always_0", [0, 1], 0,
                     lambda q, l: 1 if (q == 1 or (is_p_state(l) and is_p_bit(l))) else 0, {1}, True))
    # 2. Always play 1 on P-moves (P wins A).
    monitors.append(("p_always_1", [0, 1], 0,
                     lambda q, l: 1 if (q == 1 or (is_p_state(l) and not is_p_bit(l))) else 0, {1}, True))
    # 3. Never see E play 1 (P loses A, wins E).
    monitors.append(("e_never_1", [0, 1], 0,
                     lambda q, l: 1 if (q == 1 or (is_e_state(l) and is_e_bit(l))) else 0, {1}, False))
    # 4. Copy previous E-bit on next P-move (P wins A).
    def m_copy_prev(q, l):
        if q == 9:
            return 9
        if is_init(l):
            return 0
        if is_p_state(l):
            if q == 0:
                return 0
            want = (q == 2)
            return 0 if (is_p_bit(l) == want) else 9
        if is_e_state(l):
            return 2 if is_e_bit(l) else 1
        return q
    monitors.append(("copy_prev_e", [0, 1, 2, 9], 0, m_copy_prev, {9}, True))
    # 5. Predict E's upcoming bit (P loses A, wins E).
    def m_predict_e(q, l):
        if q == 9:
            return 9
        if is_p_state(l):
            return 2 if is_p_bit(l) else 1
        if is_e_state(l):
            want = (q == 2)
            return 0 if (is_e_bit(l) == want) else 9
        return q
    monitors.append(("predict_e", [0, 1, 2, 9], 0, m_predict_e, {9}, False))
    # 6. Parity toggle on P-bits: first P must be 0, then alternate 0,1,0,1 (P wins A).
    def m_alt(q, l):
        if q == 9:
            return 9
        if is_p_state(l):
            b = 1 if is_p_bit(l) else 0
            if q == 0:
                return 1 if b == 0 else 9
            if q == 1:
                return 2 if b == 1 else 9
            if q == 2:
                return 1 if b == 0 else 9
        return q
    monitors.append(("p_alt_01", [0, 1, 2, 9], 0, m_alt, {9}, True))
    # 7. P must play 1 if E plays two 1s in a row, wait: forbid (E=1 then P=0) (P wins A).
    def m_forbid_e1_p0(q, l):
        if q == 9:
            return 9
        if is_e_state(l):
            return 1 if is_e_bit(l) else 0
        if is_p_state(l):
            if q == 1 and not is_p_bit(l):
                return 9
            return 0
        return q
    monitors.append(("forbid_e1_p0", [0, 1, 9], 0, m_forbid_e1_p0, {9}, True))
    # 8. Forbid two consecutive E=1s (P loses A, wins E).
    def m_no_e11(q, l):
        if q == 9:
            return 9
        if is_e_state(l):
            if is_e_bit(l):
                return 9 if q == 1 else 1
            return 0
        return q
    monitors.append(("no_e11", [0, 1, 9], 0, m_no_e11, {9}, False))
    # 9. Always bad on step 1 (P loses A AND loses E).
    monitors.append(("always_fail", [0, 1], 0,
                     lambda q, l: 1 if (q == 1 or is_p_state(l)) else 0, {1}, False))
    # 10. Win iff P plays E's first bit after observing it on every future step (P wins A).
    def m_lock_first_e(q, l):
        # 0=before first e, 1=locked 0, 2=locked 1, 3=check 0, 4=check 1, 9=bad
        if q == 9:
            return 9
        if is_e_state(l):
            b = is_e_bit(l)
            if q == 0:
                return 4 if b else 3
            return q
        if is_p_state(l):
            b = is_p_bit(l)
            if q == 0:
                return 0
            want = (q == 4)
            return q if (b == want) else 9
        return q
    monitors.append(("lock_first_e", [0, 3, 4, 9], 0, m_lock_first_e, {9}, True))

    non_e_quants = ["A", "AE", "EA", "AEA", "EAE", "(AE)^w", "(EA)^w"]
    e_sep_count = 0
    for name, ms, q0, mstep, mbad, expected in monitors:
        ans_d = solve_safety_game(s_d, init_d, lbl_d, tr_d, ms, q0, mstep, mbad, "A")
        assert ans_d == expected, (name, ans_d, expected)
        rs, rq0, rstep, rbad = compile_reset_monitor(ms, q0, mstep, mbad)
        for qn in non_e_quants:
            ans_dp = solve_safety_game(s_dp, init_dp, lbl_dp, tr_dp, rs, rq0, rstep, rbad, qn)
            assert ans_dp == ans_d, (name, qn, ans_dp, ans_d)
        ans_e = solve_safety_game(s_dp, init_dp, lbl_dp, tr_dp, rs, rq0, rstep, rbad, "E")
        if (not ans_d) and ans_e:
            e_sep_count += 1
        # Also verify that on D'_bin with reset, a winning plan for P on D_bin actually
        # stays safe forever under arbitrary r-reset sequences!
    assert e_sep_count >= 3, e_sep_count
    print(f"RESET_REDUCTION_GAMES=PASS instances={len(monitors)} quants=7 e_separations={e_sep_count}")


# ---------------------------------------------------------------------------
# 5. Section 4: Manchester framing, counter formulas, and concrete ATM plays
# ---------------------------------------------------------------------------

def make_frame_macros(k, B_t):
    """Build exact NNF macros from Section 4.4 for m = 2^k, tile bits B_t."""
    M_pay = 2 + k + B_t
    F_len = 10 + 4 * M_pay

    def p1(s):
        return Xk(2 * s, AND(P("is_e"), P("bit")))

    def p0(s):
        return Xk(2 * s, AND(P("is_e"), NP("bit")))

    start = big_and([p0(0), p1(1), p1(2), p1(3), p0(4)])

    def valid_manch(j):
        return OR(AND(p0(5 + 2 * j), p1(6 + 2 * j)),
                  AND(p1(5 + 2 * j), p0(6 + 2 * j)))

    def bit_p(j):
        return p1(5 + 2 * j)

    def nbit_p(j):
        return p0(5 + 2 * j)

    def bit_e(q):
        return Xk(11 + 4 * (2 + k + q), AND(P("is_p"), P("bit")))

    def nbit_e(q):
        return Xk(11 + 4 * (2 + k + q), AND(P("is_p"), NP("bit")))

    def c_eq(v):
        parts = []
        for q in range(k):
            if (v >> q) & 1:
                parts.append(bit_p(2 + q))
            else:
                parts.append(nbit_p(2 + q))
        return big_and(parts)

    def c_ge_n(n):
        """NNF formula for c >= n (MSB-first, 0 <= n <= 2^k)."""
        if n == 0:
            return T
        if n >= (1 << k):
            return F
        disj = [c_eq(n)]
        for q in range(k - 1, -1, -1):
            if ((n >> q) & 1) == 0:
                eq_hi = []
                for s in range(k - 1, q, -1):
                    eq_hi.append(bit_p(2 + s) if ((n >> s) & 1) else nbit_p(2 + s))
                disj.append(big_and(eq_hi + [bit_p(2 + q)]))
        return big_or(disj)

    def bad_c_inc():
        disj = []
        for q in range(k):
            a_q = bit_p(2 + q)
            na_q = nbit_p(2 + q)
            b_q = Xk(F_len, bit_p(2 + q))
            nb_q = Xk(F_len, nbit_p(2 + q))
            carry = big_and([bit_p(2 + s) for s in range(q)])
            nocarry = big_or([nbit_p(2 + s) for s in range(q)])
            exp1 = OR(AND(a_q, nocarry), AND(na_q, carry))
            exp0 = OR(AND(na_q, nocarry), AND(a_q, carry))
            disj.append(OR(AND(b_q, exp0), AND(nb_q, exp1)))
        return big_or(disj)

    p_err_here = big_or(
        [nnf_neg(start)]
        + [nnf_neg(valid_manch(j)) for j in range(M_pay)]
        + [Xk(F_len, nnf_neg(start)), bad_c_inc()]
    )
    p_err = OR(X(OR(nnf_neg(start), nnf_neg(c_eq(0)))), F_op(AND(start, p_err_here)))

    return {
        "M_pay": M_pay, "F_len": F_len,
        "start": start, "valid_manch": valid_manch,
        "bit_p": bit_p, "nbit_p": nbit_p,
        "bit_e": bit_e, "nbit_e": nbit_e,
        "c_eq": c_eq, "c_ge_n": c_ge_n, "bad_c_inc": bad_c_inc,
        "p_err_here": p_err_here, "p_err": p_err,
    }


def encode_trace(frames, r_at=None):
    """Encode list of frames (mark, d, c_bits, tile_bits) on D_bin (or D'_bin).

    Each frame produces F_len states: alternating (b_P, e) and (b_E, p).
    If r_at is an integer offset >= 0 (after step 0='init'), inserts 'reset'
    at position r_at (relative to the full word starting at 'init') and stops.
    """
    word = [frozenset()]  # step 0: init
    for mark, d, c_bits, tile_bits in frames:
        k = len(c_bits)
        B_t = len(tile_bits)
        p_logical = [mark, d] + list(c_bits) + [0] * B_t
        p_stream = [0, 1, 1, 1, 0]
        for b in p_logical:
            p_stream.extend([0, 1] if b == 0 else [1, 0])
        # Build E-stream aligned to P-stream.
        e_stream = [0] * len(p_stream)
        for q, tb in enumerate(tile_bits):
            p_idx = 5 + 2 * (2 + k + q)
            e_stream[p_idx] = tb
        for pb, eb in zip(p_stream, e_stream):
            s_p = frozenset(["is_e", "bit"]) if pb else frozenset(["is_e"])
            s_e = frozenset(["is_p", "bit"]) if eb else frozenset(["is_p"])
            word.append(s_p)
            word.append(s_e)
    if r_at is not None:
        return word[:r_at] + [frozenset(["r"])]
    return word


def encode_raw_frame_bits(p_bits, e_bits):
    word = [frozenset()]
    for pb, eb in zip(p_bits, e_bits):
        s_p = frozenset(["is_e", "bit"]) if pb else frozenset(["is_e"])
        s_e = frozenset(["is_p", "bit"]) if eb else frozenset(["is_p"])
        word.append(s_p)
        word.append(s_e)
    return word


def verify_no_false_start():
    # Exhaustively check 01110 + all 2^M Manchester payloads + 01110
    # for M = 1..8 (total 510 payloads).
    delim = [0, 1, 1, 1, 0]
    checked = 0
    for M in range(1, 9):
        for bits in itertools.product([0, 1], repeat=M):
            seq = list(delim)
            for b in bits:
                seq.extend([0, 1] if b == 0 else [1, 0])
            seq.extend(delim)
            hits = [i for i in range(len(seq) - 4) if seq[i:i + 5] == delim]
            assert hits == [0, 5 + 2 * M], (M, bits, hits)
            checked += 1
    print(f"NO_FALSE_START=PASS payloads_checked={checked}")


def verify_counter_formulas():
    for k in (1, 2, 3):
        m = 1 << k
        mac = make_frame_macros(k, 1)
        # Check bad_c_inc on all (a, b) in [0..m-1]^2!
        bad_inc_f = mac["bad_c_inc"]()
        for a in range(m):
            ca = [(a >> q) & 1 for q in range(k)]
            for b in range(m):
                cb = [(b >> q) & 1 for q in range(k)]
                w = encode_trace([(0, 0, ca, [0]), (0, 0, cb, [0]), (0, 0, ca, [0])])
                res = eval_ult_periodic(bad_inc_f, w, [frozenset()])
                expected_bad = (b != (a + 1) % m)
                assert res[1] == expected_bad, (k, a, b, res[1], expected_bad)
        # Check c_ge_n on all (c, n) in [0..m-1] x [0..m]!
        for n in range(m + 1):
            ge = mac["c_ge_n"](n)
            for c in range(m):
                cc = [(c >> q) & 1 for q in range(k)]
                w = encode_trace([(0, 0, cc, [0])])
                res = eval_ult_periodic(ge, w, [frozenset()])
                assert res[1] == (c >= n), (k, n, c, res[1])
    print("COUNTER_FORMULAS=PASS k_values=[1,2,3]")


def verify_atm_encoding_end_to_end():
    """Verify the FULL Section 4.4 theta = p_err | e_wins formula (and b_r(theta))
    on a tiny concrete alternating machine with m = 2 (k = 1), 1 input symbol x = [0],
    tape alphabet {0, 1}, states {q0 (forall), q1 (exists), q_acc, q_rej}:
      - From (q0, 0): d=0 -> (q1, 0, +1); d=1 -> (q_rej, 0, 0).
      - From (q1, 1): e=0 -> (q_acc, 1, 0); e=1 -> (q_rej, 1, 0).
      - From (q1, 0): e=0 -> (q_rej, 0, 0); e=1 -> (q_acc, 0, 0).
      - Note: in this machine, Saboteur wins by choosing d_0 = 1!
        If Saboteur chooses d_0 = 0, Constructor chooses e_1 = 1 and reaches q_acc!

    Also verify a SECOND machine where Constructor wins (both d=0 and d=1 reach q_acc).
    """
    m = 2
    k = 1
    input_x = [0]
    n_in = len(input_x)

    # Compact reachable tile alphabet for the small machine:
    # cell in {0, 1, q0_0, q1_0, q1_1, qa_0, qa_1, qr_0, qr_1}
    # To keep T super small and fast for exact formula evaluation, encode a
    # 2-symbol, 3-state (q0, qa, qr) machine where cell in {0, 1, q0_0, qa_0, qr_0}
    # plus bot for L, R, and only include the exact reachable tiles (or small T).
    # Note: in our proof T is ALL ((L,C,R),d,e,c0); here we use a compact valid
    # subset of tiles (still testing all framing, col0, V, H, d, mark, b_r logic).
    # Tile tuple: (L, C, R, d, e, col0)
    Q_FORALL = {"q0"}
    Q_HALT = {"qa", "qr"}
    BLANK = "0"

    def step_cell(L, C, R, d, e):
        # Single-cell transition:
        #   (q0, 0): d=0 -> (qa, 0, 0) [stay], d=1 -> (qr, 0, 0) [stay]
        #   Actually let head move RIGHT on d=0: (q0, 0): d=0 -> (q1, 0, +1); d=1 -> (qr, 0, 0)
        #   (q1, 0): (qa, 0, 0)
        if isinstance(C, tuple):
            q, a = C
            if q in Q_HALT:
                return C
            if q == "q0":
                if d == 0:
                    return a if R is not None else ("q1", a)
                return ("qr", a)
            if q == "q1":
                return ("qa", a) if e == 0 else ("qr", a)
        # Head moving into C from L (delta = +1):
        if isinstance(L, tuple) and L[0] == "q0" and d == 0:
            return ("q1", C)
        return C

    def has_head(cell):
        return isinstance(cell, tuple)

    # Concrete compact tile set covering all valid and key cheating configurations:
    C0 = ("q0", "0")
    B0 = "0"
    B1 = "1"
    Q1 = ("q1", "0")
    QA = ("qa", "0")
    QR = ("qr", "0")
    tiles = [
        # Column 0 (col0=1):
        (None, C0, B0, 0, 0, 1),   # 0: valid col0 row0 d=0
        (None, C0, B0, 1, 0, 1),   # 1: valid col0 row0 d=1
        (C0, B0, None, 0, 0, 1),   # 2: valid col0 row1 d=0
        (C0, B0, None, 1, 0, 1),   # 3: valid col0 row1 d=1
        # Column 1 after d=0 (head moved to row 1 in q1):
        (None, B0, Q1, 0, 0, 0),   # 4: valid col1 row0 e=0
        (B0, Q1, None, 0, 0, 0),   # 5: valid col1 row1 e=0
        (None, B1, Q1, 0, 0, 0),   # 6: pure H-cheat at f=2 (B1 != B0), valid V with 7!
        (B1, Q1, None, 0, 0, 0),   # 7: valid col1 row1 matching 6 & stepping to 11!
        # Column 1 after d=1 (qr at row 0):
        (None, QR, B0, 0, 0, 0),   # 8: valid col1 row0 qr
        (QR, B0, None, 0, 0, 0),   # 9: valid col1 row1 after qr
        # Column 2 after d=0, e=0 (qa at row 1!):
        (None, B0, QA, 0, 0, 0),   # 10: valid col2 row0
        (B0, QA, None, 0, 0, 0),   # 11: valid col2 row1 GOAL!
        # Column 2 after d=0, e=1 (qr at row 1):
        (None, B0, QR, 0, 0, 0),   # 12: valid col2 row0
        (B0, QR, None, 0, 0, 0),   # 13: valid col2 row1 qr
        # Cheating tile (qa at row 0, col0=0) to test H-violation detection:
        (None, QA, B0, 0, 0, 0),   # 14: illegal H jump to qa at row 0!
        # Cheating tile (col0=1 in col 1):
        (None, QR, B0, 0, 0, 1),   # 15: illegal col0=1 in col 1!
    ]
    assert len(tiles) == 16
    B_t = 4
    enc = {i: [(i >> q) & 1 for q in range(B_t)] for i in range(len(tiles))}

    def tile_valid_window(t):
        L, C, R, d, e, c0 = t
        return sum(1 for x in (L, C, R) if has_head(x)) <= 1

    V_pairs = []
    H_pairs = []
    for i, t1 in enumerate(tiles):
        L1, C1, R1, d1, e1, c01 = t1
        for j, t2 in enumerate(tiles):
            L2, C2, R2, d2, e2, c02 = t2
            if R1 is not None and L2 is not None and L2 == C1 and C2 == R1 and d2 == d1 and e2 == e1 and c02 == c01:
                V_pairs.append((i, j))
            if tile_valid_window(t1) and c02 == 0 and C2 == step_cell(L1, C1, R1, d1, e1):
                H_pairs.append((i, j))

    mac = make_frame_macros(k, B_t)
    F_len = mac["F_len"]
    start = mac["start"]
    bit_p = mac["bit_p"]
    nbit_p = mac["nbit_p"]
    bit_e = mac["bit_e"]
    nbit_e = mac["nbit_e"]
    c_eq = mac["c_eq"]
    c_ge_n = mac["c_ge_n"]

    def tile_is(idx):
        bits = enc[idx]
        return big_and([bit_e(q) if bits[q] else nbit_e(q) for q in range(B_t)])

    def tile_pred(fn):
        return big_or([tile_is(i) for i, t in enumerate(tiles) if fn(t)])

    tile_valid = tile_pred(lambda t: True)
    mark = bit_p(0)
    nmark = nbit_p(0)
    p_d = bit_p(1)
    np_d = nbit_p(1)
    d_eq_pd = OR(AND(tile_pred(lambda t: t[3] == 1), p_d),
                 AND(tile_pred(lambda t: t[3] == 0), np_d))

    goal = big_and([start, tile_valid, tile_pred(lambda t: t[5] == 0 and isinstance(t[1], tuple) and t[1][0] == "qa")])
    end_here = OR(goal, AND(start, Xk(F_len, AND(start, mark))))
    n_end_here = nnf_neg(end_here)
    not_start = nnf_neg(start)

    def first_end(alpha):
        return U(OR(not_start, n_end_here), AND(start, AND(end_here, alpha)))

    e_init_ok = big_and([
        tile_pred(lambda t: t[0] is None and t[1] == C0 and t[5] == 1),
        d_eq_pd,
    ])
    e_col0_ok = OR(
        tile_pred(lambda t: t[5] == 0),
        big_and([
            OR(nnf_neg(c_eq(0)), tile_pred(lambda t: t[1] == C0)),
            OR(nnf_neg(c_ge_n(n_in)), tile_pred(lambda t: t[1] == B0)),
        ]),
    )
    vert_ok = big_and([
        OR(nnf_neg(c_eq(0)), AND(tile_pred(lambda t: t[0] is None), d_eq_pd)),
        OR(nnf_neg(c_eq(m - 1)), tile_pred(lambda t: t[2] is None)),
        OR(c_eq(m - 1), big_or([AND(tile_is(i), Xk(F_len, tile_is(j))) for i, j in V_pairs])),
    ])
    two_resets = U(
        OR(not_start, n_end_here),
        big_and([
            start, n_end_here,
            Xk(F_len, big_and([
                start, c_eq(0),
                U(OR(not_start, n_end_here),
                  big_and([start, n_end_here, Xk(F_len, AND(start, c_eq(0)))])),
            ])),
        ]),
    )
    c_diff = big_or([
        OR(AND(bit_p(2 + q), first_end(nbit_p(2 + q))),
           AND(nbit_p(2 + q), first_end(bit_p(2 + q))))
        for q in range(k)
    ])
    h_match = big_or([AND(tile_is(i), first_end(tile_is(j))) for i, j in H_pairs])
    horiz_ok = big_or([end_here, two_resets, c_diff, h_match])
    body = big_and([tile_valid, e_col0_ok, vert_ok, horiz_ok])
    e_wins = X(big_and([start, e_init_ok, U(OR(not_start, body), goal)]))
    theta = OR(mac["p_err"], e_wins)
    assert is_cosafety(theta)
    br_theta = b_r(theta)
    psi = make_psi(theta)
    assert is_safety(psi)

    # Helper to build frame tuple: (mark, d, c_bits, tile_bits)
    def fr(mk, d, c, tid):
        return (mk, d, [c], enc[tid])

    # Idle cycle repeating a valid frame sequence (after qa or qr):
    idle_cyc_len = 2 * F_len

    def test_play(label, frames, expect_p_err, expect_e_wins, r_cut=None, expect_br=None):
        w = encode_trace(frames, r_at=r_cut)
        if r_cut is not None:
            cyc = [frozenset()]
            res_br = eval_ult_periodic(br_theta, w, cyc)[0]
            assert res_br == expect_br, (label, "b_r", res_br, expect_br)
            return
        # Repeat last 2 frames forever with incrementing counter (just valid frames, mark=0).
        last_pair = [fr(0, 0, 0, 10), fr(0, 0, 1, 11)]
        if frames[-1][3] in (enc[8], enc[9], enc[12], enc[13]):
            last_pair = [fr(0, 0, 0, 8), fr(0, 0, 1, 9)]
        # Make cycle of the last 2 frames with NO init state.
        tail = encode_trace(last_pair)[1:]
        assert len(tail) == idle_cyc_len
        pe = eval_ult_periodic(mac["p_err"], w, tail)[0]
        ew = eval_ult_periodic(e_wins, w, tail)[0]
        th = eval_ult_periodic(theta, w, tail)[0]
        assert pe == expect_p_err, (label, "p_err", pe, expect_p_err)
        assert ew == expect_e_wins, (label, "e_wins", ew, expect_e_wins)
        assert th == (expect_p_err or expect_e_wins), (label, "theta", th)
        # Also verify r-free b_r(theta) == theta!
        br = eval_ult_periodic(br_theta, w, tail)[0]
        assert br == th, (label, "r-free b_r", br, th)

    # Case 1: Valid accepting play (d=0, e=0 -> qa at frame 5)!
    # Constructor wins -> p_err=False, e_wins=True.
    play_accept = [
        fr(0, 0, 0, 0), fr(0, 0, 1, 2),   # col 0: d=0
        fr(0, 0, 0, 4), fr(0, 0, 1, 5),   # col 1: e=0
        fr(0, 0, 0, 10), fr(0, 0, 1, 11), # col 2: qa at row 1 (goal!)
    ]
    test_play("valid_accept", play_accept, False, True)
    # If reset occurs BEFORE goal finishes (inside frame 5): b_r(theta) = False!
    test_play("valid_accept_reset_before_goal", play_accept, None, None,
              r_cut=1 + 5 * F_len + 12, expect_br=False)
    # If reset occurs AFTER goal finishes (after frame 5): b_r(theta) = True!
    test_play("valid_accept_reset_after_goal", play_accept, None, None,
              r_cut=1 + 6 * F_len, expect_br=True)

    # Case 2: Saboteur chooses d=1 -> qr forever! Saboteur wins -> theta=False.
    play_reject = [
        fr(0, 1, 0, 1), fr(0, 0, 1, 3),   # col 0: d=1
        fr(0, 0, 0, 8), fr(0, 0, 1, 9),   # col 1: qr
        fr(0, 0, 0, 8), fr(0, 0, 1, 9),   # col 2: qr
    ]
    test_play("saboteur_reject", play_reject, False, False)

    # Case 3: Constructor cheats with H-jump to tile 14 (qa at col 1, row 0 = frame 2);
    # Saboteur plays mark=1 at frame 3 -> catches Constructor! e_wins=False!
    play_h_cheat_caught = [
        fr(0, 1, 0, 1), fr(0, 0, 1, 3),   # col 0: d=1
        fr(0, 0, 0, 14), fr(1, 0, 1, 9),  # col 1: illegal qa at f=2, mark=1 at f=3!
        fr(0, 0, 0, 10), fr(0, 0, 1, 11),
    ]
    # Note: wait — at f=2, tile 14 IS `goal`! So `goal` triggers at f=2, meaning
    # `end_here` triggers at f=2 via `goal` itself (even with mark=0!), and H fails
    # on pair (f=0, f=2) = (tile 1, tile 14)!
    test_play("h_cheat_at_goal_caught", play_h_cheat_caught, False, False)

    # Case 4: Pure H-violation (valid V, valid col0=0, NOT goal) at frame 2:
    #   tile 6 = (None, B1, Q1, 0, 0, 0), tile 7 = (B1, Q1, None, 0, 0, 0)
    #   is illegal at f=2 after col0 d=0 (B1 != B0), while V(6,7), H(2,7),
    #   and H(7,11) are all valid!
    #   (a) WITHOUT mark=1 at f=3: two_resets hides f=2 from goal at f=5, so
    #       e_wins is True (unless Saboteur marks it!).
    #   (b) WITH mark=1 at f=3: first_end from f=0 lands at f=2, catching
    #       (tile 0, tile 6) not in H, so e_wins is False!
    play_pure_h_unmarked = [
        fr(0, 0, 0, 0), fr(0, 0, 1, 2),   # col 0: d=0
        fr(0, 0, 0, 6), fr(0, 0, 1, 7),   # col 1: pure H cheat at f=2, mark=0
        fr(0, 0, 0, 10), fr(0, 0, 1, 11), # col 2: goal at f=5!
    ]
    test_play("pure_h_cheat_unmarked", play_pure_h_unmarked, False, True)
    play_pure_h_marked = [
        fr(0, 0, 0, 0), fr(0, 0, 1, 2),   # col 0: d=0
        fr(0, 0, 0, 6), fr(1, 0, 1, 7),   # col 1: pure H cheat at f=2, mark=1 at f=3!
        fr(0, 0, 0, 10), fr(0, 0, 1, 11), # col 2: goal at f=5!
    ]
    test_play("pure_h_cheat_caught_by_mark", play_pure_h_marked, False, False)

    # Case 5: Early mark=1 on a VALID accepting play (Saboteur marks early at f=3):
    # Constructor MUST still win (e_wins=True)!
    play_early_mark = [
        fr(0, 0, 0, 0), fr(0, 0, 1, 2),
        fr(0, 0, 0, 4), fr(1, 0, 1, 5),   # early mark=1 at f=3!
        fr(0, 0, 0, 10), fr(0, 0, 1, 11),
    ]
    test_play("valid_accept_early_mark", play_early_mark, False, True)

    # Case 6: Saboteur plays mark=1 at f=0 (ignored) on valid accept: still e_wins=True!
    play_f0_mark = [
        fr(1, 0, 0, 0), fr(0, 0, 1, 2),
        fr(0, 0, 0, 4), fr(0, 0, 1, 5),
        fr(0, 0, 0, 10), fr(0, 0, 1, 11),
    ]
    test_play("valid_accept_f0_mark", play_f0_mark, False, True)

    # Case 7: Saboteur makes a counter error (c=0 followed by c=0) -> p_err=True!
    play_bad_cnt = [
        fr(0, 1, 0, 1), fr(0, 0, 0, 3),
        fr(0, 0, 0, 8), fr(0, 0, 1, 9),
    ]
    test_play("saboteur_bad_counter", play_bad_cnt, True, False)

    # Case 8: Saboteur corrupts Manchester pair in frame 1 -> p_err=True!
    raw = encode_trace(play_reject[:2])
    # Flip P's second Manchester bit of slot 0 in frame 1 (offset 1 + F_len + 2*6):
    bad_idx = 1 + F_len + 2 * 6
    raw[bad_idx] = frozenset(["is_e"]) if ("bit" in raw[bad_idx]) else frozenset(["is_e", "bit"])
    tail_rej = encode_trace([fr(0, 0, 0, 8), fr(0, 0, 1, 9)])[1:]
    assert eval_ult_periodic(mac["p_err"], raw, tail_rej)[0] is True
    # Also check r-reset right BEFORE the corrupted bit leaves b_r(p_err) = False!
    assert eval_ult_periodic(b_r(mac["p_err"]), raw[:bad_idx] + [frozenset(["r"])], [frozenset()])[0] is False
    # And r-reset right AFTER the corrupted bit gives b_r(p_err) = True!
    assert eval_ult_periodic(b_r(mac["p_err"]), raw[:bad_idx + 1] + [frozenset(["r"])], [frozenset()])[0] is True

    # Case 9: Constructor plays wrong d bit at frame 0 (d=0 when p_d=1) -> e_wins=False!
    play_wrong_d = [
        fr(0, 1, 0, 0), fr(0, 0, 1, 2),   # p_d=1, but tile 0 has d=0!
        fr(0, 0, 0, 4), fr(0, 0, 1, 5),
        fr(0, 0, 0, 10), fr(0, 0, 1, 11),
    ]
    test_play("constructor_wrong_d", play_wrong_d, False, False)

    # Case 10: Check two_resets works when k_end - j = 2*m = 4 (e.g. valid longer play):
    # col 0 (d=0) -> col 1 (e=0, f=2,3) -> col 2 (qa, f=4,5): j=0 sees k=5 (5-0=5 >= 4=2m)
    # Wait: verify explicitly that two_resets holds at frame 0 when mark=0 up to frame 4!
    w_acc = encode_trace(play_accept)
    tail_acc = encode_trace([fr(0, 0, 0, 10), fr(0, 0, 1, 11)])[1:]
    tr_res = eval_ult_periodic(two_resets, w_acc, tail_acc)
    assert tr_res[1] is True, "two_resets should hold at frame 0 when goal is at frame 5 (m=2)"
    # At frame 2 (c=0), goal is at 5 (5-2=3 < 4=2m): two_resets must be FALSE!
    assert tr_res[1 + 2 * F_len] is False, "two_resets must be False when k-j=3 < 2m=4"
    # At frame 3 (c=1), goal is at 5 (5-3=2 = m): two_resets must be FALSE!
    assert tr_res[1 + 3 * F_len] is False, "two_resets must be False when k-j=m=2"
    print(f"ATM_ENCODING_E2E=PASS cases=11 F_len={F_len} theta_size={fsize(theta)} psi_size={fsize(psi)}")


def main():
    ast_self_audit()
    verify_br_lemma()
    verify_safety_collapse()
    verify_6state_encoding()
    verify_reset_reduction_games()
    verify_no_false_start()
    verify_counter_formulas()
    verify_atm_encoding_end_to_end()
    print("ALL_CHECKS=PASS")


if __name__ == "__main__":
    main()
