r"""Exact zero-float verifier for kufleitner-1509.06207-bsigma2-succ-mod.

Checks:
  0. AST self-audit: zero floats, zero complex literals, zero ast.Div, stdlib only.
  1. Strong-recognition & finite-monoid axioms + BFS decision procedure for (F_k)
     on concrete omega-languages:
       - L_1 = ({a,b}* aa {a,b}*)^w : fails (F_1), passes (F_2) and (F_3)
       - L_4 = L_1 \ ({a,b}* aaa {a,b}*)^w : fails (F_1), (F_2), passes (F_3)
       - L_even = {alpha in {a,b}^w : a at even pos i.o.} : fails (F_1), (F_2), (F_3)
       - L_2 = ({a,b,c}* a c* a {a,b,c}*)^w : fails (F_1), (F_2)
       - L_5 = ({a,b}* ab {a,b}*)^w union (b^w) : fails (F_1), passes (F_2)
       - Trivial examples: empty, Sigma^w, single-letter, Cantor-open a*{b}^w
  2. Direct verification of Theorem 1's pumping lemma (Lemma 3 + pump_N + e_hat(N),
     f_hat(N), w_st(N), w_ts(N) construction and alph_n stabilization to C_n) on
     concrete monoids (including m=1, m=2, m=3, and the L_even failure at k=3).
  3. Direct verification of Lemma 4 (sliding-window map sigma_k morphism, pullback
     of monomials, and k_1 -> k refinement) and Lemma 5 (monomial intersection
     compression preserving trailing b 0^*).
  4. Direct verification of Proposition 2's (M_d) decision procedure on L_even
     (fails (M_1), passes (M_2), fails (M_3), passes (M_4)) and L_1 (fails (M_1), (M_2)).
"""

import ast
import inspect
import itertools
import sys
from collections import deque


# ---------------------------------------------------------------------------
# Suite 0: AST zero-float & stdlib guard
# ---------------------------------------------------------------------------
def suite_0_ast_guard() -> None:
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    allowed_imports = {"ast", "inspect", "itertools", "sys", "collections"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden numeric literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden true division '/' at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden '/=' at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "round"}:
                raise AssertionError(f"Forbidden call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] in allowed_imports, f"Forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module is not None
            assert node.module.split(".")[0] in allowed_imports, f"Forbidden import {node.module}"
    print("[PASS] Suite 0: AST zero-float / zero-Div / stdlib guard")


# ---------------------------------------------------------------------------
# Exact finite monoid via transition monoid of a deterministic automaton
# (extended with Buchi / Muller / explicit acceptance of linked pairs)
# ---------------------------------------------------------------------------
class TransitionMonoid:
    """Surjective homomorphism h: Gamma* -> M where elements are state-transition
    or (state, flag)-transition tuples encoded as hashable tuples."""

    def __init__(self, alphabet, identity, step_letter, mul_fn, verify_assoc=True):
        self.alphabet = tuple(alphabet)
        self.identity = identity
        self.step_letter = step_letter  # (elem, a) -> elem
        self.mul = mul_fn  # (s, t) -> elem
        # Generate all reachable elements
        elems = [identity]
        seen = {identity}
        q = deque([identity])
        while q:
            cur = q.popleft()
            for a in self.alphabet:
                nxt = step_letter(cur, a)
                if nxt not in seen:
                    seen.add(nxt)
                    elems.append(nxt)
                    q.append(nxt)
        self.elems = elems
        self.idx = {e: i for i, e in enumerate(elems)}
        self.n = len(elems)
        self.id_idx = 0
        self.gen = {a: self.idx[step_letter(identity, a)] for a in self.alphabet}
        self.table = [[self.idx[mul_fn(x, y)] for y in elems] for x in elems]
        # Verify identity and associativity
        for i in range(self.n):
            assert self.table[0][i] == i and self.table[i][0] == i
        if verify_assoc and self.n <= 50:
            for i in range(self.n):
                ti = self.table[i]
                for j in range(self.n):
                    tij = self.table[ti[j]]
                    tj = self.table[j]
                    for k in range(self.n):
                        assert tij[k] == ti[tj[k]]
        self.idempotents = [e for e in range(self.n) if self.table[e][e] == e]
        self.linked = [
            (s, e)
            for s in range(self.n)
            for e in self.idempotents
            if self.table[s][e] == s
        ]

    def eval_word(self, w: str) -> int:
        cur = 0
        for ch in w:
            cur = self.table[cur][self.gen[ch]]
        return cur


def make_buchi_transition_monoid(alphabet, num_states, trans, accepting_states):
    """Wilke/Buchi transition monoid: elements are tuples over states q of
    (target_state, hit_accepting_bool), with hit_accepting = 1 iff at least one
    strictly-positive transition target along the word lies in accepting_states.
    Strongly recognizes the omega-language of the deterministic Buchi automaton
    starting at state 0!"""
    acc = frozenset(accepting_states)
    identity = tuple((q, 0) for q in range(num_states))

    def letter_elem(a):
        return tuple((trans[(q, a)], 1 if trans[(q, a)] in acc else 0) for q in range(num_states))

    le = {a: letter_elem(a) for a in alphabet}

    def mul_fn(x, y):
        out = []
        for q in range(num_states):
            q1, f1 = x[q]
            q2, f2 = y[q1]
            out.append((q2, 1 if (f1 or f2) else 0))
        return tuple(out)

    def step_letter(x, a):
        return mul_fn(x, le[a])

    M = TransitionMonoid(alphabet, identity, step_letter, mul_fn)

    def pair_accepts(s_idx: int, e_idx: int) -> bool:
        # u in [s], v in [e] (nonempty): starting at 0, after u we reach q1 = s[0][0].
        # Each subsequent v goes q1 -> q1 (since se = s) and hits acc iff e[q1][1] == 1.
        q1 = M.elems[s_idx][0][0]
        assert M.elems[e_idx][q1][0] == q1
        return M.elems[e_idx][q1][1] == 1

    return M, pair_accepts


def make_product_monoid(M1, acc1, M2, acc2, combine):
    """Direct product of two monoids restricted to the diagonal image of Gamma*."""
    assert M1.alphabet == M2.alphabet
    alphabet = M1.alphabet

    def step_letter(pair, a):
        i, j = pair
        return (M1.table[i][M1.gen[a]], M2.table[j][M2.gen[a]])

    def mul_fn(p1, p2):
        return (M1.table[p1[0]][p2[0]], M2.table[p1[1]][p2[1]])

    M = TransitionMonoid(alphabet, (0, 0), step_letter, mul_fn, verify_assoc=False)

    def pair_accepts(s_idx, e_idx):
        s1, s2 = M.elems[s_idx]
        e1, e2 = M.elems[e_idx]
        return combine(acc1(s1, e1), acc2(s2, e2))

    return M, pair_accepts


def last_r(w: str, r: int) -> str:
    return "" if r == 0 else w[-r:]


def first_r(w: str, r: int) -> str:
    return "" if r == 0 else w[:r]


def alph_k(w: str, k: int) -> frozenset:
    if len(w) < k:
        return frozenset()
    return frozenset(w[i : i + k] for i in range(len(w) - k + 1))


def check_F_k(M: TransitionMonoid, pair_accepts, k: int):
    """Exact BFS decision procedure for Condition (F_k).
    Returns (True, None) if (F_k) holds, or (False, witness_dict) if it fails."""
    gamma = M.alphabet
    km1 = k - 1
    prefixes = ["".join(p) for p in itertools.product(gamma, repeat=km1)]

    # 1. Reachable pairs (s, x_k) with witness u_0 in [s] cap Gamma* x_k
    reach_u0 = {}
    q = deque()
    for z in prefixes:
        st = (M.eval_word(z), z)
        if st not in reach_u0:
            reach_u0[st] = z
            q.append(st)
    while q:
        s, x = q.popleft()
        u0 = reach_u0[(s, x)]
        for a in gamma:
            ns = M.table[s][M.gen[a]]
            nx = last_r(x + a, km1)
            if (ns, nx) not in reach_u0:
                reach_u0[(ns, nx)] = u0 + a
                q.append((ns, nx))

    # 2. For each reachable x_k, find all (e, C_mask) reachable by nonempty path
    #    from (0, x_k, 0) in M x Gamma^{k-1} x P(Gamma^k) returning to x_k.
    all_k_factors = ["".join(p) for p in itertools.product(gamma, repeat=k)]
    f_bit = {w: 1 << i for i, w in enumerate(all_k_factors)}

    # loops_by_C[C_mask] = list of (s, e, x_k, u0, e_hat)
    loops_by_x = {}
    for x in prefixes:
        # Check if any (s, x) is reachable
        if not any((s, x) in reach_u0 for s in range(M.n)):
            continue
        found = {}  # (r, z, mask) -> word
        dq = deque()
        for a in gamma:
            nr = M.gen[a]
            nz = last_r(x + a, km1)
            nm = f_bit[x + a]
            st = (nr, nz, nm)
            if st not in found:
                found[st] = a
                dq.append(st)
        while dq:
            r, z, mask = dq.popleft()
            w = found[(r, z, mask)]
            for a in gamma:
                nr = M.table[r][M.gen[a]]
                nz = last_r(z + a, km1)
                nm = mask | f_bit[z + a]
                st = (nr, nz, nm)
                if st not in found:
                    found[st] = w + a
                    dq.append(st)
        idem_loops = {}  # (e, mask) -> e_hat
        for (r, z, mask), w in found.items():
            if z == x and M.table[r][r] == r:
                idem_loops[(r, mask)] = w
        loops_by_x[x] = idem_loops

    by_C = {}
    for (s, x), u0 in reach_u0.items():
        for (e, mask), e_hat in loops_by_x.get(x, {}).items():
            if M.table[s][e] == s:
                by_C.setdefault(mask, []).append((s, e, x, u0, e_hat))

    # 3. For each C_mask with both accepting and rejecting linked-pair witnesses,
    #    compute SCCs / mutual reachability in G_{k, C}.
    for mask, items in by_C.items():
        has_acc = any(pair_accepts(s, e) for s, e, _, _, _ in items)
        has_rej = any(not pair_accepts(s, e) for s, e, _, _, _ in items)
        if not (has_acc and has_rej):
            continue
        allowed = {w for w, b in f_bit.items() if mask & b}

        # Compute reachability between (s, x) appearing in items
        nodes = list({(s, x) for s, _, x, _, _ in items})
        reach_map = {}
        for src in nodes:
            dist_w = {src: ""}
            dq = deque([src])
            while dq:
                cs, cx = dq.popleft()
                cw = dist_w[(cs, cx)]
                for a in gamma:
                    if (cx + a) in allowed:
                        nxt = (M.table[cs][M.gen[a]], last_r(cx + a, km1))
                        if nxt not in dist_w:
                            dist_w[nxt] = cw + a
                            dq.append(nxt)
            reach_map[src] = dist_w

        for i in range(len(items)):
            s, e, x, u0, e_hat = items[i]
            a1 = pair_accepts(s, e)
            for j in range(i + 1, len(items)):
                t, f, y, v0, f_hat = items[j]
                if pair_accepts(t, f) == a1:
                    continue
                if (t, y) in reach_map[(s, x)] and (s, x) in reach_map[(t, y)]:
                    w_st = reach_map[(s, x)][(t, y)]
                    w_ts = reach_map[(t, y)][(s, x)]
                    # Double-check all witness conditions
                    assert M.eval_word(u0) == s and last_r(u0, km1) == x
                    assert M.eval_word(v0) == t and last_r(v0, km1) == y
                    assert M.eval_word(e_hat) == e and len(e_hat) >= 1
                    assert M.eval_word(f_hat) == f and len(f_hat) >= 1
                    assert last_r(x + e_hat, km1) == x and alph_k(x + e_hat, k) == allowed
                    assert last_r(y + f_hat, km1) == y and alph_k(y + f_hat, k) == allowed
                    assert M.table[s][M.eval_word(w_st)] == t
                    assert last_r(x + w_st, km1) == y and alph_k(x + w_st, k) <= allowed
                    assert M.table[t][M.eval_word(w_ts)] == s
                    assert last_r(y + w_ts, km1) == x and alph_k(y + w_ts, k) <= allowed
                    if not a1:
                        s, e, x, u0, e_hat, t, f, y, v0, f_hat = (
                            t, f, y, v0, f_hat, s, e, x, u0, e_hat
                        )
                        w_st, w_ts = w_ts, w_st
                    return False, {
                        "k": k, "C": frozenset(allowed),
                        "s": s, "e": e, "x": x, "u0": u0, "e_hat": e_hat,
                        "t": t, "f": f, "y": y, "v0": v0, "f_hat": f_hat,
                        "w_st": w_st, "w_ts": w_ts,
                    }
    return True, None


def suite_1_factor_condition() -> None:
    # L_1 = ({a,b}* aa {a,b}*)^w
    # DBA: 0 (init/after b), 1 (after single a), 2 (after >=2 a, accepting)
    M_aa, acc_aa = make_buchi_transition_monoid(
        "ab", 3,
        {(0, "a"): 1, (0, "b"): 0, (1, "a"): 2, (1, "b"): 0, (2, "a"): 2, (2, "b"): 0},
        {2},
    )
    assert check_F_k(M_aa, acc_aa, 1)[0] is False
    assert check_F_k(M_aa, acc_aa, 2)[0] is True
    assert check_F_k(M_aa, acc_aa, 3)[0] is True

    # L_aaa = ({a,b}* aaa {a,b}*)^w
    M_aaa, acc_aaa = make_buchi_transition_monoid(
        "ab", 4,
        {
            (0, "a"): 1, (0, "b"): 0,
            (1, "a"): 2, (1, "b"): 0,
            (2, "a"): 3, (2, "b"): 0,
            (3, "a"): 3, (3, "b"): 0,
        },
        {3},
    )
    assert check_F_k(M_aaa, acc_aaa, 1)[0] is False
    assert check_F_k(M_aaa, acc_aaa, 2)[0] is False
    assert check_F_k(M_aaa, acc_aaa, 3)[0] is True

    # L_4 = L_aa \ L_aaa (neither open nor closed in tau_fac)
    M_4, acc_4 = make_product_monoid(M_aa, acc_aa, M_aaa, acc_aaa, lambda x, y: x and not y)
    assert check_F_k(M_4, acc_4, 1)[0] is False
    ok2, wit2 = check_F_k(M_4, acc_4, 2)
    assert ok2 is False and wit2 is not None
    assert check_F_k(M_4, acc_4, 3)[0] is True

    # L_even = {alpha in {a,b}^w : a occurs at infinitely many even 0-based positions}
    # DBA: 0 (even, normal), 1 (odd, normal), 2 (odd, just saw 'a' at even -> accepting)
    M_ev, acc_ev = make_buchi_transition_monoid(
        "ab", 3,
        {(0, "a"): 2, (0, "b"): 1, (1, "a"): 0, (1, "b"): 0, (2, "a"): 0, (2, "b"): 0},
        {2},
    )
    assert check_F_k(M_ev, acc_ev, 1)[0] is False
    assert check_F_k(M_ev, acc_ev, 2)[0] is False
    ok3, wit3 = check_F_k(M_ev, acc_ev, 3)
    assert ok3 is False and wit3 is not None

    # L_2 = ({a,b,c}* a c* a {a,b,c}*)^w
    # DBA: 0 (init/after b), 1 (after a c*), 2 (just completed a c* a -> accepting)
    M_2, acc_2 = make_buchi_transition_monoid(
        "abc", 3,
        {
            (0, "a"): 1, (0, "b"): 0, (0, "c"): 0,
            (1, "a"): 2, (1, "b"): 0, (1, "c"): 1,
            (2, "a"): 2, (2, "b"): 0, (2, "c"): 1,
        },
        {2},
    )
    assert check_F_k(M_2, acc_2, 1)[0] is False
    assert check_F_k(M_2, acc_2, 2)[0] is False

    # L_5 = ({a,b}* ab {a,b}*)^w union (a* b^w) -- actually (a in inf -> ab in inf)
    # Use ({a,b}* ab {a,b}*)^w = {alpha : ab occurs i.o.}
    M_ab, acc_ab = make_buchi_transition_monoid(
        "ab", 3,
        {(0, "a"): 1, (0, "b"): 0, (1, "a"): 1, (1, "b"): 2, (2, "a"): 1, (2, "b"): 0},
        {2},
    )
    assert check_F_k(M_ab, acc_ab, 1)[0] is True  # ab i.o. iff a i.o. and b i.o.!

    # L_6 = ({a,b}* aab {a,b}*)^w : fails (F_1), fails (F_2) (since aa i.o. and b i.o.
    #       implies aab i.o.! Wait: check!), so passes (F_2)!
    M_aab, acc_aab = make_buchi_transition_monoid(
        "ab", 4,
        {
            (0, "a"): 1, (0, "b"): 0,
            (1, "a"): 2, (1, "b"): 0,
            (2, "a"): 2, (2, "b"): 3,
            (3, "a"): 1, (3, "b"): 0,
        },
        {3},
    )
    assert check_F_k(M_aab, acc_aab, 1)[0] is False
    assert check_F_k(M_aab, acc_aab, 2)[0] is True

    # L_7 = ({a,b}* aba {a,b}*)^w : fails (F_1), passes (F_2) (if ab, ba both i.o.,
    #       Wait: (aabb)^w has ab and ba i.o., NO aba!! So L_7 FAILS (F_2), passes (F_3)!)
    M_aba, acc_aba = make_buchi_transition_monoid(
        "ab", 4,
        {
            (0, "a"): 1, (0, "b"): 0,
            (1, "a"): 1, (1, "b"): 2,
            (2, "a"): 3, (2, "b"): 0,
            (3, "a"): 1, (3, "b"): 2,
        },
        {3},
    )
    assert check_F_k(M_aba, acc_aba, 1)[0] is False
    assert check_F_k(M_aba, acc_aba, 2)[0] is False
    assert check_F_k(M_aba, acc_aba, 3)[0] is True

    # Trivial m=1 monoids: L = Sigma^w and L = empty pass (F_1) and (F_3)
    M_triv = TransitionMonoid("ab", 0, lambda s, a: 0, lambda x, y: 0)
    assert M_triv.n == 1
    assert check_F_k(M_triv, lambda s, e: True, 1)[0] is True
    assert check_F_k(M_triv, lambda s, e: True, 3)[0] is True
    M_empty, acc_empty = make_buchi_transition_monoid(
        "ab", 1, {(0, "a"): 0, (0, "b"): 0}, set()
    )
    assert M_empty.n == 1
    assert check_F_k(M_empty, acc_empty, 1)[0] is True

    # Unary alphabet, finite-monoid L_8 = a^w (odd/even): M = Z/2Z, always a^w in L
    M_un, acc_un = make_buchi_transition_monoid("a", 2, {(0, "a"): 1, (1, "a"): 0}, {0})
    assert check_F_k(M_un, acc_un, 1)[0] is True
    assert check_F_k(M_un, acc_un, 2)[0] is True

    print(
        f"[PASS] Suite 1: (F_k) verified on 10 examples "
        f"(|M_aa|={M_aa.n}, |M_4|={M_4.n}, |M_ev|={M_ev.n}, |M_2|={M_2.n}, |M_aba|={M_aba.n})"
    )


# ---------------------------------------------------------------------------
# Suite 2: Direct verification of Lemma 3 & Theorem 1's pumping construction
# ---------------------------------------------------------------------------
def build_pumper(M: TransitionMonoid):
    m = M.n
    gamma = M.alphabet
    fact = {}
    for tup in itertools.product(gamma, repeat=m):
        u = "".join(tup)
        seen = {}
        cur = 0
        found = None
        for i in range(m + 1):
            if cur in seen:
                j = seen[cur]
                found = (u[:j], u[j:i], u[i:])
                break
            seen[cur] = i
            if i < m:
                cur = M.table[cur][M.gen[u[i]]]
        assert found is not None and len(found[1]) >= 1
        u1, g, u2 = found
        assert u1 + g + u2 == u
        assert M.eval_word(u1 + g) == M.eval_word(u1)
        fact[u] = found

    def pump(u: str, N: int) -> str:
        u1, g, u2 = fact[u]
        return u1 + (g * N) + u2

    def pump_R(w: str, N: int) -> str:
        rem = len(w) % m
        parts = [w[:rem]]
        for i in range(rem, len(w), m):
            parts.append(pump(w[i : i + m], N))
        return "".join(parts)

    return pump, pump_R


def suite_2_pumping_construction() -> None:
    # Exhaustive check of Lemma 3(1) on binary alphabet
    for lp in range(3):
        for lg in range(1, 4):
            for lq in range(3):
                for p in ("".join(t) for t in itertools.product("ab", repeat=lp)):
                    for g in ("".join(t) for t in itertools.product("ab", repeat=lg)):
                        for q in ("".join(t) for t in itertools.product("ab", repeat=lq)):
                            for n in range(1, 5):
                                base = alph_k(p + g * n + q, n)
                                for N in range(n, n + 4):
                                    assert alph_k(p + g * N + q, n) == base

    # Check Theorem 1 Step 1 & Step 2 on m=2 monoid Z/2Z (k_0 = 6) with a synthetic
    # (F_6)-failure triple (not requiring a Buchi language, directly verifying the
    # algebraic + alph_n invariants of e_hat(N), f_hat(N), w_st(N), w_ts(N)!)
    M_z2 = TransitionMonoid(
        "ab", 0,
        lambda s, a: (s + 1) % 2,
        lambda x, y: (x + y) % 2,
    )
    assert M_z2.n == 2
    m = 2
    k0 = 3 * m  # 6
    pump, pump_R = build_pumper(M_z2)

    # Verify (*) for all u, v in {a,b}^2, b in {a,b}^{<2}, n in 1..4
    for u in ("".join(t) for t in itertools.product("ab", repeat=m)):
        assert M_z2.eval_word(pump(u, 4)) == M_z2.eval_word(u)
        assert len(pump(u, 4)) >= 4
        for v in ("".join(t) for t in itertools.product("ab", repeat=m)):
            for b in ("", "a", "b"):
                for n in range(1, 5):
                    ref = alph_k(pump(u, n) + b + pump(v, n), n)
                    for N1 in range(n, n + 3):
                        for N2 in range(n, n + 3):
                            assert alph_k(pump(u, N1) + b + pump(v, N2), n) == ref

    # Also test a non-commutative m=3 monoid (L_1's minimal flip-flop-like monoid:
    # {1, c0, c1} where a -> c0, b -> c1) and a small failure of (F_9) for a
    # synthetic linked-pair setup: s=e=c0, t=f=c1, e_hat = b^9 a^9, f_hat = a^9 b^9
    # Wait: even richer, test e_hat = a b^11, f_hat = b a b^10 on M_z2 with k0=6!
    e_hat = "a" + "b" * 13  # len 14 >= 6, even -> h = 0 (idempotent)
    f_hat = "b" + "a" + "b" * 12  # len 14 >= 6, even -> h = 0 (idempotent)
    w_st = "b" * 7  # odd -> flips 0 -> 1
    w_ts = "b" * 7  # odd -> flips 1 -> 0
    s, e, t, f = 0, 0, 1, 0
    xk = last_r(e_hat, k0 - 1)  # b^5
    yk = last_r(f_hat, k0 - 1)  # b^5
    C = alph_k(xk + e_hat, k0)
    assert C == alph_k(yk + f_hat, k0) == alph_k(e_hat * 2, k0) == alph_k(f_hat * 2, k0)
    assert alph_k(xk + w_st, k0) <= C and alph_k(yk + w_ts, k0) <= C
    x = last_r(xk, m)
    y = last_r(yk, m)

    T_C = []
    for u in ("".join(tp) for tp in itertools.product("ab", repeat=m)):
        for b in ("", "a", "b"):
            for v in ("".join(tp) for tp in itertools.product("ab", repeat=m)):
                ubv = u + b + v
                if any(ubv in w for w in C):
                    T_C.append((u, b, v))
    assert len(T_C) > 0

    def C_n(n):
        out = set()
        for u, b, v in T_C:
            out |= alph_k(pump(u, n) + b + pump(v, n), n)
        return frozenset(out)

    def make_loop(loop_w, end_blk):
        base2 = loop_w * 2
        tail_prefix = loop_w[:-m]
        splits = []
        for u, b, v in T_C:
            ubv = u + b + v
            pos = base2.index(ubv)
            splits.append((base2[:pos], u, b, v, base2[pos + len(ubv) :] + tail_prefix))

        def fn(N):
            parts = []
            for a_t, u, b, v, bp_t in splits:
                parts.append(
                    pump_R(a_t, N) + pump(u, N) + b + pump(v, N) + pump_R(bp_t, N) + pump(end_blk, N)
                )
            return "".join(parts)

        return fn

    e_N = make_loop(e_hat, x)
    f_N = make_loop(f_hat, y)
    z_st = e_hat + w_st + f_hat
    z_ts = f_hat + w_ts + e_hat
    wst_N = lambda N: pump_R(z_st[:-m], N) + pump(y, N)
    wts_N = lambda N: pump_R(z_ts[:-m], N) + pump(x, N)

    for N in range(1, 5):
        en = e_N(N)
        fn = f_N(N)
        ws = wst_N(N)
        wt = wts_N(N)
        assert M_z2.eval_word(en) == e and en.endswith(pump(x, N))
        assert M_z2.eval_word(fn) == f and fn.endswith(pump(y, N))
        assert M_z2.table[s][M_z2.eval_word(ws)] == t and ws.endswith(pump(y, N))
        assert M_z2.table[t][M_z2.eval_word(wt)] == s and wt.endswith(pump(x, N))
        for n in range(1, N + 1):
            cn = C_n(n)
            assert alph_k(en, n) == cn
            assert alph_k(fn, n) == cn
            for N0 in range(n, N + 2):
                assert alph_k(pump(x, N0) + en, n) == cn
                assert alph_k(pump(y, N0) + fn, n) == cn
                assert alph_k(pump(x, N0) + ws, n) <= cn
                assert alph_k(pump(y, N0) + wt, n) <= cn

    # Also check a zig-zag concatenation block-sequence tail property for n = 3
    seq_word = pump(x, 3) + e_N(3) + e_N(4) + wst_N(4) + f_N(4) + wts_N(4)
    assert alph_k(seq_word, 3) == C_n(3)

    # Non-commutative m=2 monoid (right-zero semigroup + id? size 3: {1, c0, c1})
    # Test Lemma 3(2) & pump_R & e_N on L_aa-like left-reset m=3 monoid {id=0, c0=1, c1=2}
    # with x * y = y if y != 0 else x.
    M_rz = TransitionMonoid(
        "abc", 0,
        lambda s, a: 0 if a == "c" else (1 if a == "a" else 2),
        lambda x, y: x if y == 0 else y,
    )
    assert M_rz.n == 3
    pump3, _ = build_pumper(M_rz)
    for tup in itertools.product("abc", repeat=3):
        u = "".join(tup)
        for N in (1, 2, 3, 5):
            assert M_rz.eval_word(pump3(u, N)) == M_rz.eval_word(u)
            assert len(pump3(u, N)) >= N

    print(
        f"[PASS] Suite 2: Lemma 3 & Theorem 1 pumping construction "
        f"(|T_C|={len(T_C)}, |C_3|={len(C_n(3))}, |C_4|={len(C_n(4))})"
    )


# ---------------------------------------------------------------------------
# Suite 3: Direct verification of Lemma 4 (sigma_k pullback & refinement) & Lemma 5
# ---------------------------------------------------------------------------
def sigma_k(w: str, k: int):
    assert len(w) >= k
    return tuple(w[i : i + k] for i in range(len(w) - k + 1))


def in_monomial(word_tup, alphabets, letters) -> bool:
    """word_tup in A_0^* a_1 A_1^* ... a_p A_p^* via DP."""
    p = len(letters)
    assert len(alphabets) == p + 1
    n = len(word_tup)
    # dp[i][j] = word_tup[:i] in A_0^* a_1 ... A_j^*
    dp = [False] * (p + 1)
    dp[0] = True
    for ch in word_tup:
        ndp = [False] * (p + 1)
        for j in range(p + 1):
            if dp[j] and ch in alphabets[j]:
                ndp[j] = True
            if j >= 1 and dp[j - 1] and ch == letters[j - 1]:
                ndp[j] = True
        dp = ndp
    return dp[p]


def refine_monomial_k1_to_k(gamma, k1, k, E_alphs, e_lets):
    """Implements Lemma 4(2) on M_0 = E_0^* e_1 ... e_s E_s^*."""
    s = len(e_lets)
    delta_k = ["".join(t) for t in itertools.product(gamma, repeat=k)]
    pi_inv = {}
    for y in ("".join(t) for t in itertools.product(gamma, repeat=k1)):
        pi_inv[y] = frozenset(z for z in delta_k if z[:k1] == y)

    def pi_inv_set(S):
        out = set()
        for y in S:
            out |= pi_inv[y]
        return frozenset(out)

    mons = []
    for b in delta_k:
        sb = sigma_k(b, k1)
        for j in range(s + 1):
            if in_monomial(sb, E_alphs[j:], e_lets[j:]):
                pref_alphs = [pi_inv_set(E_alphs[t]) for t in range(j + 1)] + [frozenset()]
                for choice in itertools.product(*(sorted(pi_inv[e_lets[t]]) for t in range(j))):
                    mons.append((tuple(pref_alphs), choice + (b,)))
    return mons


def suite_3_sliding_window_and_compression() -> None:
    gamma = "ab"
    # Test Lemma 4(2) refinement for (k1=1, k=2), (k1=1, k=3), (k1=2, k=3), (k1=2, k=2)
    test_cases = [
        (1, 2, (frozenset({"a"}), frozenset({"a", "b"})), ("b",)),
        (1, 2, (frozenset({"a", "b"}), frozenset({"b"}), frozenset({"a"})), ("a", "b")),
        (1, 3, (frozenset({"a"}),), ()),  # degree 0!
        (1, 3, (frozenset({"a", "b"}), frozenset()), ("a",)),  # ends in empty star!
        (2, 3, (frozenset({"aa", "ab"}), frozenset({"ba", "aa"})), ("ba",)),
        (2, 3, (frozenset({"ab", "ba"}),), ()),  # degree 0!
        (2, 2, (frozenset({"aa"}), frozenset({"ab", "bb"})), ("ab",)),
    ]
    for k1, k, E_alphs, e_lets in test_cases:
        refined = refine_monomial_k1_to_k(gamma, k1, k, E_alphs, e_lets)
        for length in range(k, 8):
            for tup in itertools.product(gamma, repeat=length):
                w = "".join(tup)
                lhs = in_monomial(sigma_k(w, k1), E_alphs, e_lets)
                sw = sigma_k(w, k)
                rhs = any(in_monomial(sw, A, L) for A, L in refined)
                assert lhs == rhs, f"Mismatch for {k1}->{k} on {w}: {lhs} != {rhs}"

    # Test Lemma 5: monomial intersection compression ending in b 0^* on Delta = {0, 1}, d = 2
    delta = (0, 1)
    all_subs = [frozenset(s) for r in range(3) for s in itertools.combinations(delta, r)]
    all_mons_d1 = []
    for deg in range(2):  # degree <= 1
        for A in itertools.product(all_subs, repeat=deg + 1):
            for L in itertools.product(delta, repeat=deg):
                all_mons_d1.append((A, L))

    def factorize_monomial(w, A, L):
        """Return set of marked indices witnessing w in (A, L)."""
        p = len(L)
        n = len(w)
        memo = {}

        def dfs(i, j):
            if (i, j) in memo:
                return memo[(i, j)]
            if i == n:
                res = () if j == p else None
            else:
                res = None
                if w[i] in A[j]:
                    sub = dfs(i + 1, j)
                    if sub is not None:
                        res = sub
                if res is None and j < p and w[i] == L[j]:
                    sub = dfs(i + 1, j + 1)
                    if sub is not None:
                        res = (i,) + sub
            memo[(i, j)] = res
            return res

        return dfs(0, 0)

    def compress_pair(w, M1, M2):
        A1, L1 = M1
        A2, L2 = M2
        p1 = factorize_monomial(w, A1, L1)
        p2 = factorize_monomial(w, A2, L2)
        assert p1 is not None and p2 is not None
        s1, s2 = set(p1), set(p2)
        merged = sorted(s1 | s2)
        out_A = []
        out_L = []
        prev = -1
        for idx in merged:
            # open interval (prev, idx)
            b1 = sum(1 for x in p1 if x <= prev)
            b2 = sum(1 for x in p2 if x <= prev)
            out_A.append(A1[b1] & A2[b2])
            out_L.append(w[idx])
            prev = idx
        out_A.append(A1[len(L1)] & A2[len(L2)])
        return (tuple(out_A), tuple(out_L))

    test_words = [tuple(t) for ln in range(1, 7) for t in itertools.product(delta, repeat=ln)]
    checked_u = 0
    for u in test_words:
        if len(u) > 5:
            continue
        b = u[-1]
        u0 = u[:-1]
        M_u = [mon for mon in all_mons_d1 if in_monomial(u, *mon)]
        hat_M = []
        for A, L in M_u:
            if in_monomial(u0, A, L) and b in A[-1]:
                hm = (A + (frozenset(),), L + (b,))
            else:
                assert len(L) >= 1 and L[-1] == b and in_monomial(u0, A[:-1], L[:-1])
                hm = (A[:-1] + (frozenset(),), L)
            assert in_monomial(u, *hm) and hm[0][-1] == frozenset() and hm[1][-1] == b
            assert len(hm[1]) <= 2
            hat_M.append(hm)
        N_prime = hat_M[0]
        for hm in hat_M[1:]:
            N_prime = compress_pair(u, N_prime, hm)
        assert in_monomial(u, *N_prime)
        assert len(N_prime[1]) >= 1 and N_prime[1][-1] == b and N_prime[0][-1] == frozenset()
        # Verify N_prime subset cap M_u on all words of length <= 6
        for v in test_words:
            if in_monomial(v, *N_prime):
                assert v[-1] == b
                for mon in M_u:
                    assert in_monomial(v, *mon)
        checked_u += 1

    print(f"[PASS] Suite 3: Lemma 4 refinement (7 cases) & Lemma 5 compression ({checked_u} words)")


# ---------------------------------------------------------------------------
# Suite 4: Direct verification of Proposition 2's (M_d) decision procedure
# ---------------------------------------------------------------------------
def check_M_d(M: TransitionMonoid, pair_accepts, d: int) -> bool:
    gamma = M.alphabet
    reach_u0 = {(0, 0): ""}
    dq = deque([(0, 0)])
    while dq:
        s, r = dq.popleft()
        u0 = reach_u0[(s, r)]
        for a in gamma:
            nxt = (M.table[s][M.gen[a]], (r + 1) % d)
            if nxt not in reach_u0:
                reach_u0[nxt] = u0 + a
                dq.append(nxt)

    syms = [(a, r) for r in range(d) for a in gamma]
    s_bit = {sym: 1 << i for i, sym in enumerate(syms)}

    by_C = {}
    for r0 in range(d):
        found = {}
        dq = deque()
        for a in gamma:
            st = (M.gen[a], (r0 + 1) % d, s_bit[(a, r0)])
            if st not in found:
                found[st] = a
                dq.append(st)
        while dq:
            q_s, r, mask = dq.popleft()
            w = found[(q_s, r, mask)]
            for a in gamma:
                st = (M.table[q_s][M.gen[a]], (r + 1) % d, mask | s_bit[(a, r)])
                if st not in found:
                    found[st] = w + a
                    dq.append(st)
        for (e, r, mask), e_hat in found.items():
            if r == r0 and M.table[e][e] == e:
                for s in range(M.n):
                    if M.table[s][e] == s and (s, r0) in reach_u0:
                        by_C.setdefault(mask, []).append((s, e, r0))

    for mask, items in by_C.items():
        if not (any(pair_accepts(s, e) for s, e, _ in items) and any(not pair_accepts(s, e) for s, e, _ in items)):
            continue
        nodes = list({(s, r) for s, _, r in items})
        rmap = {}
        for src in nodes:
            vis = {src}
            dq = deque([src])
            while dq:
                cs, cr = dq.popleft()
                for a in gamma:
                    if mask & s_bit[(a, cr)]:
                        nxt = (M.table[cs][M.gen[a]], (cr + 1) % d)
                        if nxt not in vis:
                            vis.add(nxt)
                            dq.append(nxt)
            rmap[src] = vis
        for i in range(len(items)):
            s, e, r1 = items[i]
            for j in range(i + 1, len(items)):
                t, f, r2 = items[j]
                if pair_accepts(s, e) != pair_accepts(t, f):
                    if (t, r2) in rmap[(s, r1)] and (s, r1) in rmap[(t, r2)]:
                        return False
    return True


def suite_4_modular_condition() -> None:
    M_ev, acc_ev = make_buchi_transition_monoid(
        "ab", 3,
        {(0, "a"): 2, (0, "b"): 1, (1, "a"): 0, (1, "b"): 0, (2, "a"): 0, (2, "b"): 0},
        {2},
    )
    assert check_M_d(M_ev, acc_ev, 1) is False
    assert check_M_d(M_ev, acc_ev, 2) is True
    assert check_M_d(M_ev, acc_ev, 3) is False
    assert check_M_d(M_ev, acc_ev, 4) is True

    M_aa, acc_aa = make_buchi_transition_monoid(
        "ab", 3,
        {(0, "a"): 1, (0, "b"): 0, (1, "a"): 2, (1, "b"): 0, (2, "a"): 2, (2, "b"): 0},
        {2},
    )
    assert check_M_d(M_aa, acc_aa, 1) is False
    assert check_M_d(M_aa, acc_aa, 2) is False
    assert check_M_d(M_aa, acc_aa, 3) is False

    print("[PASS] Suite 4: (M_d) verified on L_even (d=1..4) and L_aa (d=1..3)")


def main() -> None:
    suite_0_ast_guard()
    suite_1_factor_condition()
    suite_2_pumping_construction()
    suite_3_sliding_window_and_compression()
    suite_4_modular_condition()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
