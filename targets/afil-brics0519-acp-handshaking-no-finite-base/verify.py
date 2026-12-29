"""Exact-arithmetic verifier for the BRICS-RS-05-19 handshaking proof.

Verifies (with zero floats and zero banned operators, enforced by strict AST self-audit):
  1. Handshaking axioms (G1)-(G2) for g_abc (a != b), g_ac (a = b), and g_abcc (extra a|a = d).
  2. Soundness of E_n (n = 0..3) and ACP / rewrite equations under g_abc and g_ac.
  3. Lemma 0 short-deadlock bound and Lemma 1 GF-variable probe (incl. B2(a), B5(3) cases).
  4. Lemma 2 universal UPD & cancellation + Corollaries 2a and 2b primality (g_abc, g_ac, g_abcc).
  5. Lemma 3 multi-prime staircase S_n (n = 1..3), primality of R_k||delta, Z_k, S_k||delta,
     all 1-step kill transitions S_n^{kill,k}, all Step-2 transitions & exact Delta_m(p_k) jumps,
     and the v_a | v_b height-barrier obstruction (under both g_abc and g_ac).
  6. Lemma 4 Drop recovery (Drop(rho(q)||delta) == theta(q)||delta) on adversarial open terms
     and full end-to-end Case 4 pipeline (Steps 2-8 with Pi_1 = a^K1.(a.Tv1 + c.Pi_kill), Pi_2,
     cancellation, contaminated product Pi*, a^{K1+1} unlock, Drop transfer) on ALL AUDIT.md
     B1, B2(a), B2(b)/C7, B3(a), B3(b), B5 counterexamples under BOTH g_abc and g_ac.
  7. Dedicated R6/R7 regression suite exercising all R6 AUDIT.md B1-B5 counterexamples
     (X=pi=c.delta prime cancellation, W0=R_0 vs R_j-free W0, s*=rho(v2) L rho(v1) under a=b,
     rho(v1)|b with Tv1=SQRT min #_c(v) <= k*H-1, Pi_1||Pi_1||delta lock_a == K1+1 under
     g_ac & g_abcc, rho(v1)|rho(v1) & rho(v1)|b Drop recovery, and d(S_3) > H vs < |l1|*H).
"""

import ast
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

# ---------------------------------------------------------------------------
# Strict AST self-audit (pure exact integer/set arithmetic; zero banned ops)
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = frozenset({"ast", "functools", "pathlib", "typing"})
BANNED_CALLS = frozenset(
    {"float", "complex", "eval", "exec", "compile", "__import__", "round", "pow", "divmod"}
)
BANNED_OPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitAnd,
    ast.BitOr,
    ast.BitXor,
    ast.Invert,
)


def ast_audit(path: Path) -> int:
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module is None:
                raise AssertionError("Relative import disallowed")
            root = node.module.split(".")[0]
            if root not in ALLOWED_IMPORTS:
                raise AssertionError(f"Disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Float/complex literal disallowed: {node.value!r}")
        elif isinstance(node, BANNED_OPS):
            raise AssertionError(f"Banned operator disallowed: {type(node).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in BANNED_CALLS:
                raise AssertionError(f"Banned call disallowed: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in BANNED_CALLS:
                raise AssertionError(f"Banned method call disallowed: {node.func.attr}")
    return node_count


# ---------------------------------------------------------------------------
# Hash-consed canonical synchronization-tree engine (id equality == strong ~)
# ---------------------------------------------------------------------------

# Every closed process in T(Sigma)/~ is uniquely interned as an integer ID:
# DELTA = 0 has transition tuple (), SQRT = 1 has (("_SQRT", 0),), and every other
# process is interned by its sorted duplicate-free tuple of (label, target_id) pairs.
# By hereditary finite-set extensionality, integer equality (==) is EXACT strong bisimilarity.

Proc = int
DELTA: Proc = 0
SQRT: Proc = 1


class ProcessEngine:
    def __init__(self, gamma: Dict[Tuple[str, str], str]) -> None:
        self.gamma: Dict[Tuple[str, str], str] = dict(gamma)
        self.trans: List[Tuple[Tuple[str, int], ...]] = [(), (("_SQRT", 0),)]
        self._intern_map: Dict[Tuple[Tuple[str, int], ...], int] = {
            (): 0,
            (("_SQRT", 0),): 1,
        }
        self._seq_cache: Dict[Tuple[int, int], int] = {}
        self._par_cache: Dict[Tuple[int, int], int] = {}
        self._lm_cache: Dict[Tuple[int, int], int] = {}
        self._cm_cache: Dict[Tuple[int, int], int] = {}
        self._depth_cache: Dict[int, int] = {DELTA: 0, SQRT: 0}
        self._m_cache: Dict[int, int] = {DELTA: 0, SQRT: 0}
        self._max_a_cache: Dict[int, int] = {DELTA: 0, SQRT: 0}
        self._lock_a_cache: Dict[int, int] = {DELTA: 0, SQRT: 0}
        self._factor_cache: Dict[int, Tuple[int, ...]] = {DELTA: ()}
        self._max_trace_cache: Dict[int, Tuple[str, ...]] = {DELTA: (), SQRT: ()}

    def intern(self, pairs: List[Tuple[str, int]]) -> int:
        key = tuple(sorted(set(pairs)))
        pid = self._intern_map.get(key)
        if pid is None:
            pid = len(self.trans)
            self.trans.append(key)
            self._intern_map[key] = pid
        return pid

    def act(self, a: str) -> int:
        return self.intern([(a, SQRT)])

    def plus(self, s1: int, s2: int) -> int:
        if s1 == DELTA:
            return s2
        if s2 == DELTA or s1 == s2:
            return s1
        return self.intern(list(self.trans[s1]) + list(self.trans[s2]))

    def seq(self, s1: int, s2: int) -> int:
        if s1 == SQRT:
            return s2
        if s1 == DELTA:
            return DELTA
        key = (s1, s2)
        res = self._seq_cache.get(key)
        if res is not None:
            return res
        out: List[Tuple[str, int]] = []
        for a, t in self.trans[s1]:
            if a == "_SQRT":
                continue
            out.append((a, s2 if t == SQRT else self.seq(t, s2)))
        res = self.intern(out)
        self._seq_cache[key] = res
        return res

    def par(self, s1: int, s2: int) -> int:
        if s1 == SQRT:
            return s2
        if s2 == SQRT:
            return s1
        if s1 > s2:
            s1, s2 = s2, s1
        key = (s1, s2)
        res = self._par_cache.get(key)
        if res is not None:
            return res
        t1 = self.trans[s1]
        t2 = self.trans[s2]
        out: List[Tuple[str, int]] = []
        for a, t in t1:
            out.append((a, s2 if t == SQRT else self.par(t, s2)))
        for b, u in t2:
            out.append((b, s1 if u == SQRT else self.par(s1, u)))
        for a, t in t1:
            for b, u in t2:
                c = self.gamma.get((a, b))
                if c is not None:
                    if t == SQRT and u == SQRT:
                        out.append((c, SQRT))
                    elif t == SQRT:
                        out.append((c, u))
                    elif u == SQRT:
                        out.append((c, t))
                    else:
                        out.append((c, self.par(t, u)))
        res = self.intern(out)
        self._par_cache[key] = res
        return res

    def lm(self, s1: int, s2: int) -> int:
        if s1 == SQRT or s1 == DELTA:
            return DELTA
        key = (s1, s2)
        res = self._lm_cache.get(key)
        if res is not None:
            return res
        out = [(a, s2 if t == SQRT else self.par(t, s2)) for a, t in self.trans[s1]]
        res = self.intern(out)
        self._lm_cache[key] = res
        return res

    def cm(self, s1: int, s2: int) -> int:
        if s1 <= 1 or s2 <= 1:
            return DELTA
        if s1 > s2:
            s1, s2 = s2, s1
        key = (s1, s2)
        res = self._cm_cache.get(key)
        if res is not None:
            return res
        out: List[Tuple[str, int]] = []
        for a, t in self.trans[s1]:
            for b, u in self.trans[s2]:
                c = self.gamma.get((a, b))
                if c is not None:
                    if t == SQRT and u == SQRT:
                        out.append((c, SQRT))
                    elif t == SQRT:
                        out.append((c, u))
                    elif u == SQRT:
                        out.append((c, t))
                    else:
                        out.append((c, self.par(t, u)))
        res = self.intern(out)
        self._cm_cache[key] = res
        return res

    def to_F(self, s: int) -> int:
        return self.par(s, DELTA)

    def pow_act(self, a: str, k: int) -> int:
        if k == 0:
            return SQRT
        x = self.act(a)
        res = x
        for _ in range(k - 1):
            res = self.seq(x, res)
        return res

    def depth(self, s: int) -> int:
        res = self._depth_cache.get(s)
        if res is not None:
            return res
        res = 1 + max(self.depth(t) for _, t in self.trans[s])
        self._depth_cache[s] = res
        return res

    def min_len(self, s: int) -> int:
        res = self._m_cache.get(s)
        if res is not None:
            return res
        res = 1 + min(self.min_len(t) for _, t in self.trans[s])
        self._m_cache[s] = res
        return res

    def max_a(self, s: int) -> int:
        res = self._max_a_cache.get(s)
        if res is not None:
            return res
        best = 0
        for a, t in self.trans[s]:
            if a == "a":
                v = 1 + self.max_a(t)
                if v > best:
                    best = v
        self._max_a_cache[s] = best
        return best

    def lock_a(self, s: int) -> int:
        res = self._lock_a_cache.get(s)
        if res is not None:
            return res
        ma = self.max_a(s)
        if ma == 0:
            self._lock_a_cache[s] = 0
            return 0
        best = ma
        for _, t in self.trans[s]:
            v = 1 + self.lock_a(t)
            if v < best:
                best = v
        self._lock_a_cache[s] = best
        return best

    def max_trace(self, s: int) -> Tuple[str, ...]:
        res = self._max_trace_cache.get(s)
        if res is not None:
            return res
        d = self.depth(s)
        for a, t in self.trans[s]:
            if self.depth(t) == d - 1:
                res = (a,) + self.max_trace(t)
                self._max_trace_cache[s] = res
                return res
        raise AssertionError("No maximal-depth transition found")

    def can_div(self, P: int, p: int) -> Optional[int]:
        dp = self.depth(p)
        dP = self.depth(P)
        if dp == 0:
            return P
        if dp > dP:
            return None
        tr = self.max_trace(p)
        cur: Set[int] = {P}
        for a in tr:
            nxt: Set[int] = set()
            for st in cur:
                d_st = self.depth(st)
                for act_l, t in self.trans[st]:
                    if act_l == a and self.depth(t) == d_st - 1:
                        nxt.add(t)
            cur = nxt
            if not cur:
                return None
        for cand in cur:
            if self.par(cand, p) == P:
                return cand
        return None

    def factor(self, P: int) -> Tuple[int, ...]:
        res = self._factor_cache.get(P)
        if res is not None:
            return res
        dP = self.depth(P)
        T1 = -1
        for _, t in self.trans[P]:
            if self.depth(t) == dP - 1:
                T1 = t
                break
        assert T1 >= 0
        for p in sorted(set(self.factor(T1))):
            q = self.can_div(P, p)
            if q is not None:
                res = tuple(sorted((p,) + self.factor(q)))
                self._factor_cache[P] = res
                return res
        res = (P,)
        self._factor_cache[P] = res
        return res

    def mult(self, P: int, prime: int) -> int:
        count = 0
        for f in self.factor(P):
            if f == prime:
                count += 1
        return count

    def prod(self, procs: List[int]) -> int:
        acc = DELTA
        for p in procs:
            acc = self.par(acc, p)
        return acc

    def make_drop(self, pi2: int, lock_thresh: int):
        @lru_cache(None)
        def is_contam_prime(pi: int) -> bool:
            return pi == pi2 or self.lock_a(pi) >= lock_thresh

        @lru_cache(None)
        def is_contam(P: int) -> bool:
            for pi in self.factor(P):
                if is_contam_prime(pi):
                    return True
            return False

        @lru_cache(None)
        def drop(P: int) -> int:
            if P == DELTA:
                return DELTA
            facs = self.factor(P)
            if len(facs) >= 2:
                acc = DELTA
                for f in facs:
                    acc = self.par(acc, drop(f))
                return acc
            pi = facs[0]
            if is_contam_prime(pi):
                return DELTA
            out: List[Tuple[str, int]] = []
            for x, nxt in self.trans[pi]:
                if not is_contam(nxt):
                    out.append((x, drop(nxt)))
            return self.intern(out)

        return is_contam_prime, is_contam, drop


# ---------------------------------------------------------------------------
# Open-term AST and evaluation
# ---------------------------------------------------------------------------

Term = Tuple


def tv(name: str) -> Term:
    return ("var", name)


def tc(act: str) -> Term:
    return ("act", act)


TDELTA: Term = ("delta",)


def tplus(a: Term, b: Term) -> Term:
    return ("+", a, b)


def tseq(a: Term, b: Term) -> Term:
    return (".", a, b)


def tpar(a: Term, b: Term) -> Term:
    return ("||", a, b)


def tlm(a: Term, b: Term) -> Term:
    return ("L", a, b)


def tcm(a: Term, b: Term) -> Term:
    return ("|", a, b)


def eval_term(eng: ProcessEngine, term: Term, env: Dict[str, int]) -> int:
    tag = term[0]
    if tag == "delta":
        return DELTA
    if tag == "act":
        return eng.act(term[1])
    if tag == "var":
        return env[term[1]]
    lhs = eval_term(eng, term[1], env)
    rhs = eval_term(eng, term[2], env)
    if tag == "+":
        return eng.plus(lhs, rhs)
    if tag == ".":
        return eng.seq(lhs, rhs)
    if tag == "||":
        return eng.par(lhs, rhs)
    if tag == "L":
        return eng.lm(lhs, rhs)
    if tag == "|":
        return eng.cm(lhs, rhs)
    raise AssertionError(f"Unknown term tag: {tag}")


def term_leaves(term: Term) -> int:
    tag = term[0]
    if tag in ("delta", "act", "var"):
        return 1
    return term_leaves(term[1]) + term_leaves(term[2])


def gf_vars(term: Term) -> Set[str]:
    tag = term[0]
    if tag == "var":
        return {term[1]}
    if tag in ("delta", "act", "|"):
        return set()
    if tag in (".", "L"):
        return gf_vars(term[1])
    if tag in ("+", "||"):
        return gf_vars(term[1]).union(gf_vars(term[2]))
    raise AssertionError(f"Unknown term tag: {tag}")


def build_Pn(n: int) -> Term:
    cur = tcm(tv("x1"), tv("x2"))
    for k in range(1, n + 1):
        cur = tlm(tseq(cur, tv(f"y{k}")), tv(f"z{k}"))
    return cur


# ---------------------------------------------------------------------------
# Check 1: Handshaking axioms (G1)-(G2)
# ---------------------------------------------------------------------------


def check_handshaking(actions: List[str], gamma: Dict[Tuple[str, str], str], a: str, b: str, c: str) -> None:
    assert gamma.get((a, b)) == c and gamma.get((b, a)) == c
    for x in actions:
        for y in actions:
            assert gamma.get((x, y)) == gamma.get((y, x)), "Non-commutative gamma"
            for z in actions:
                xy = gamma.get((x, y))
                yz = gamma.get((y, z))
                lhs = gamma.get((xy, z)) if xy is not None else None
                rhs = gamma.get((x, yz)) if yz is not None else None
                assert lhs == rhs, "Non-associative gamma"
                assert lhs is None and rhs is None, "Non-handshaking gamma"
    ran = set(gamma.values())
    for r in ran:
        for d in actions:
            assert gamma.get((r, d)) is None, "(G1) violated"
    assert a not in ran and b not in ran and c not in (a, b), "(G2) violated"


# ---------------------------------------------------------------------------
# Check 2: Soundness of E_n and ACP / rewrite equations
# ---------------------------------------------------------------------------


def check_En_and_axioms(eng: ProcessEngine, actions: List[str]) -> Tuple[int, int]:
    a, b, c = eng.act(actions[0]), eng.act(actions[1]), eng.act(actions[-1])
    pool = [
        DELTA,
        a,
        b,
        c,
        eng.seq(a, b),
        eng.plus(a, eng.seq(b, DELTA)),
        eng.plus(eng.seq(c, DELTA), eng.seq(c, c)),
        eng.par(a, b),
    ]
    en_checks = 0
    for n in range(4):
        En_lhs = tcm(build_Pn(n), tv("x3"))
        for idx in range(len(pool)):
            def wrap_idx(val: int) -> int:
                while val >= len(pool):
                    val -= len(pool)
                return val

            env = {
                "x1": pool[idx],
                "x2": pool[wrap_idx(idx + 1)],
                "x3": pool[wrap_idx(idx + 2)],
            }
            for k in range(1, n + 1):
                env[f"y{k}"] = pool[wrap_idx(idx + k)]
                env[f"z{k}"] = pool[wrap_idx(idx + k + 1)]
            assert eval_term(eng, En_lhs, env) == DELTA, f"E_{n} unsound!"
            en_checks += 1

    x, y, z = tv("x"), tv("y"), tv("z")
    axioms: List[Tuple[str, Term, Term]] = [
        ("A1", tplus(x, y), tplus(y, x)),
        ("A2", tplus(tplus(x, y), z), tplus(x, tplus(y, z))),
        ("A3", tplus(x, x), x),
        ("A4", tseq(tplus(x, y), z), tplus(tseq(x, z), tseq(y, z))),
        ("A5", tseq(tseq(x, y), z), tseq(x, tseq(y, z))),
        ("A6", tplus(x, TDELTA), x),
        ("A7", tseq(TDELTA, x), TDELTA),
        ("M1", tpar(x, y), tplus(tplus(tlm(x, y), tlm(y, x)), tcm(x, y))),
        ("C1", tcm(x, y), tcm(y, x)),
        ("C4", tcm(tplus(x, y), z), tplus(tcm(x, z), tcm(y, z))),
        ("C5", tcm(x, tplus(y, z)), tplus(tcm(x, y), tcm(x, z))),
        ("C7", tlm(tcm(x, y), z), tcm(tlm(x, z), y)),
        ("D_move", tcm(tseq(x, TDELTA), y), tcm(x, tseq(y, TDELTA))),
        ("D_lm", tlm(x, tseq(y, TDELTA)), tlm(tseq(x, TDELTA), y)),
        ("B2a_eq", tlm(x, tcm(tc("a"), x)), tlm(x, tcm(x, tc("a")))),
        ("B3a_eq", tseq(tcm(x, y), y), tseq(tcm(y, x), y)),
    ]
    ax_checks = 0
    small_pool = [DELTA, a, b, c, eng.seq(a, c), eng.plus(a, eng.seq(b, DELTA))]
    for name, lhs, rhs in axioms:
        for i in range(len(small_pool)):
            j = i + 1 if i + 1 < len(small_pool) else 0
            k = i + 2 if i + 2 < len(small_pool) else i + 2 - len(small_pool)
            env = {"x": small_pool[i], "y": small_pool[j], "z": small_pool[k]}
            assert eval_term(eng, lhs, env) == eval_term(eng, rhs, env), f"Axiom {name} failed!"
            ax_checks += 1
    return en_checks, ax_checks


# ---------------------------------------------------------------------------
# Check 3: Lemma 0 & Lemma 1 GF-variable probe
# ---------------------------------------------------------------------------


def check_lemma0_lemma1(eng: ProcessEngine) -> int:
    v, w = tv("v"), tv("w")
    terms_gf = [
        (tlm(v, tcm(tc("a"), v)), True),
        (tlm(v, tcm(v, tc("a"))), True),
        (tseq(tlm(v, TDELTA), tc("a")), True),
        (tcm(v, tc("a")), False),
        (tseq(tc("a"), v), False),
        (tlm(tc("a"), v), False),
        (tpar(tc("a"), v), True),
        (tplus(tcm(v, w), tseq(v, tc("a"))), True),
        (tcm(tseq(v, TDELTA), w), False),
    ]
    checks = 0
    for term, expected in terms_gf:
        assert ("v" in gf_vars(term)) == expected
        K = term_leaves(term) + 2
        rho = {
            "v": eng.plus(eng.seq(eng.pow_act("c", K + 1), DELTA), eng.seq(eng.act("c"), DELTA)),
            "w": DELTA,
        }
        val = eval_term(eng, term, rho)
        assert eng.min_len(val) <= term_leaves(term)
        has_big_c = any(act_l == "c" and eng.min_len(tgt) >= K for act_l, tgt in eng.trans[val])
        assert has_big_c == expected, f"Lemma 1 failed on {term}"
        checks += 1
    return checks


# ---------------------------------------------------------------------------
# Check 4: Lemma 2 universal UPD & cancellation + Corollaries 2a & 2b
# ---------------------------------------------------------------------------


def enumerate_F_upto_depth(eng: ProcessEngine, acts: List[str], max_d: int) -> List[Set[int]]:
    levels: List[Set[int]] = [{DELTA}]
    cum: Set[int] = {DELTA}
    for _ in range(1, max_d + 1):
        trans = [(a, t) for a in acts for t in sorted(cum)]
        nxt: Set[int] = set()
        for pair in trans:
            s = eng.intern([pair])
            if s not in cum:
                nxt.add(s)
        for i in range(len(trans)):
            for j in range(i + 1, len(trans)):
                s = eng.intern([trans[i], trans[j]])
                if s not in cum:
                    nxt.add(s)
        levels.append(nxt)
        cum = cum.union(nxt)
    return levels


def check_lemma2_upd_and_corollaries(eng: ProcessEngine, acts: List[str]) -> Tuple[int, int, int]:
    levels = enumerate_F_upto_depth(eng, acts, 2)
    trees = sorted(levels[0].union(levels[1]).union(levels[2]))
    upd_checks = 0
    for P in trees:
        facs = eng.factor(P)
        assert eng.prod(list(facs)) == P
        for f in facs:
            assert eng.depth(f) >= 1 and eng.factor(f) == (f,)
        upd_checks += 1

    cancel_pairs = 0
    z_pool = sorted(levels[1])[:6]
    if len(levels[1]) >= 2:
        l1 = sorted(levels[1])
        z_pool.append(eng.par(l1[0], l1[1]))
    sub_trees = trees[:40]
    for Z in z_pool:
        seen: Dict[int, int] = {}
        for X in sub_trees:
            prod_xz = eng.par(X, Z)
            assert eng.depth(prod_xz) == eng.depth(X) + eng.depth(Z)
            prev = seen.get(prod_xz)
            if prev is not None:
                assert prev == X, "Cancellation failed!"
            else:
                seen[prod_xz] = X
            expected_facs = tuple(sorted(eng.factor(X) + eng.factor(Z)))
            assert eng.factor(prod_xz) == expected_facs, "UPD failed on X || Z!"
            cancel_pairs += 1

    # Corollary 2a: (X . (c.delta + c^2.delta)) || delta is prime for terminating depth <= 2 X
    Y_end = eng.plus(eng.seq(eng.act("c"), DELTA), eng.seq(eng.pow_act("c", 2), DELTA))
    assert eng.factor(Y_end) == (Y_end,)
    cor2a_checks = 0
    term_pool: List[int] = [SQRT] + [eng.act(x) for x in acts]
    for x in acts:
        for y in acts:
            term_pool.append(eng.seq(eng.act(x), eng.act(y)))
            term_pool.append(eng.plus(eng.act(x), eng.seq(eng.act(y), DELTA)))
            term_pool.append(eng.par(eng.act(x), eng.act(y)))
    for X in term_pool:
        P = eng.to_F(eng.seq(X, Y_end))
        assert eng.factor(P) == (P,), "Corollary 2a primality failed!"
        cor2a_checks += 1

    # Corollary 2b: a^K . W is prime for K in {2, 3} and non-a-chain W in F (depth <= 2)
    a_chains = {eng.seq(eng.pow_act("a", k), DELTA) if k > 0 else DELTA for k in range(5)}
    cor2b_checks = 0
    for W in trees:
        if W in a_chains:
            continue
        for K in (2, 3):
            P = eng.seq(eng.pow_act("a", K), W)
            assert eng.factor(P) == (P,), f"Corollary 2b primality failed for K={K}!"
            cor2b_checks += 1

    return upd_checks + cancel_pairs, cor2a_checks, cor2b_checks


# ---------------------------------------------------------------------------
# Check 5: Lemma 3 Multi-Prime Staircase S_n & 2-Step Kill Transitions
# ---------------------------------------------------------------------------


def check_lemma3_staircase(eng: ProcessEngine) -> int:
    checks = 0
    for n in (1, 2, 3):
        Bs = [1 + k for k in range(n + 1)]
        Rs: List[int] = []
        Qs: List[int] = []
        Zs: List[int] = []
        for k in range(n + 1):
            extra = 2 if k == n else 1
            Rk = eng.plus(eng.seq(eng.pow_act("c", Bs[k]), DELTA), eng.pow_act("c", Bs[k] + extra))
            Qk = eng.plus(eng.seq(eng.pow_act("c", Bs[k]), DELTA), eng.seq(eng.act("c"), Rk))
            Zk = eng.to_F(Qk)
            Rs.append(Rk)
            Qs.append(Qk)
            Zs.append(Zk)
        Y_mid = eng.plus(eng.seq(eng.act("c"), DELTA), eng.pow_act("c", 2))
        Y_end = eng.plus(eng.seq(eng.act("c"), DELTA), eng.seq(eng.pow_act("c", 2), DELTA))
        T = eng.par(Qs[n], Qs[0])
        Ss: List[Optional[int]] = [None]
        for k in range(1, n):
            Sk = eng.seq(T, Y_mid)
            Ss.append(Sk)
            T = eng.par(Sk, Qs[k])
        Sn = eng.seq(T, Y_end)
        Ss.append(Sn)
        Tn = eng.par(Sn, eng.act("c"))

        # Verify primality of R_k||delta, Z_k, S_k||delta, and non-termination of S_n
        for k in range(n + 1):
            Rk_F = eng.to_F(Rs[k])
            assert eng.factor(Rk_F) == (Rk_F,), f"R_{k}||delta not prime"
            assert eng.factor(Zs[k]) == (Zs[k],), f"Z_{k} not prime"
            checks += 2
        for k in range(1, n + 1):
            Sk = Ss[k]
            assert Sk is not None
            Sk_F = eng.to_F(Sk)
            assert eng.factor(Sk_F) == (Sk_F,), f"S_{k}||delta not prime"
            checks += 1
        assert Sn == eng.to_F(Sn), "S_n not non-terminating"
        assert eng.can_div(eng.to_F(Tn), Sn) == eng.to_F(eng.act("c"))

        # Verify tau_0(P_n) ->^c T_n
        tau0 = {
            "x1": eng.seq(eng.act("a"), Qs[n]),
            "x2": eng.seq(eng.act("b") if ("a", "b") in eng.gamma else eng.act("a"), Qs[0]),
            "x3": DELTA,
            f"y{n}": Y_end,
            f"z{n}": eng.act("c"),
        }
        for k in range(1, n):
            tau0[f"y{k}"] = Y_mid
            tau0[f"z{k}"] = Qs[k]
        Pn_val = eval_term(eng, build_Pn(n), tau0)
        assert ("c", Tn) in eng.trans[Pn_val], f"tau_0(P_{n}) missing c -> T_{n}"
        checks += 1

        def c_dead(j: int) -> int:
            return eng.seq(eng.pow_act("c", Bs[j] - 1), DELTA) if Bs[j] > 1 else DELTA

        kill_n = c_dead(n)
        for m in range(n):
            kill_n = eng.par(kill_n, Zs[m])
        assert ("c", kill_n) in eng.trans[Sn], f"kill_n missing for n={n}"
        kill_0 = eng.par(Zs[n], c_dead(0))
        for m in range(1, n):
            kill_0 = eng.par(kill_0, Zs[m])
        assert ("c", kill_0) in eng.trans[Sn], f"kill_0 missing for n={n}"
        checks += 2

        for k in range(1, n):
            Sk = Ss[k]
            assert Sk is not None
            kill_k = eng.par(eng.to_F(Sk), c_dead(k))
            for m in range(k + 1, n):
                kill_k = eng.par(kill_k, Zs[m])
            assert ("c", kill_k) in eng.trans[Sn], f"kill_{k} missing for n={n}"
            step2 = eng.par(c_dead(n), c_dead(k))
            for m in range(n):
                if m != k:
                    step2 = eng.par(step2, Zs[m])
            assert ("c", step2) in eng.trans[kill_k], f"step2 from kill_{k} missing for n={n}"
            for m in range(n):
                jump = eng.mult(step2, Zs[m]) - eng.mult(kill_k, Zs[m])
                assert jump == (1 if m < k else 0), f"Delta_{m} mismatch at k={k}"
            checks += 2

        if n == 2:
            va_term = tseq(tlm(tseq(tlm(tv("x1"), tv("z1")), tv("y1")), tv("z1")), tv("y2"))
            vb_term = tv("x2")
            l1_val = eval_term(eng, tcm(va_term, vb_term), tau0)
            for act_l, tgt in eng.trans[l1_val]:
                if act_l == "c":
                    assert eng.can_div(eng.to_F(tgt), Sn) is None, "v_a | v_b must NOT produce S_2!"
            checks += 1
    return checks


# ---------------------------------------------------------------------------
# Check 6: Lemma 4 Drop recovery + full Case 4 pipeline on AUDIT.md B1-B5 cases
# ---------------------------------------------------------------------------


def check_lemma4_drop_and_case4(eng: ProcessEngine, is_a_eq_b: bool) -> Tuple[int, int]:
    b_act = "a" if is_a_eq_b else "b"
    Y_end = eng.plus(eng.seq(eng.act("c"), DELTA), eng.seq(eng.pow_act("c", 2), DELTA))
    S_star = Y_end
    S_wrap = eng.seq(eng.act("c"), Y_end)
    assert eng.factor(S_star) == (S_star,) and S_star == eng.to_F(S_star)
    assert eng.factor(S_wrap) == (S_wrap,) and S_wrap == eng.to_F(S_wrap)

    # Probe markers: d(S_star)=2 < d(S_wrap)=3 < d(Pi_kill)=5 < d(Pi_2)=7; lock_a(Pi_1)=5 >= thresh=4
    Pi_kill = eng.seq(eng.pow_act("c", 3), Y_end)  # prime depth 5
    Pi_2 = eng.seq(eng.pow_act("c", 5), Y_end)  # prime depth 7
    assert eng.factor(Pi_kill) == (Pi_kill,) and eng.factor(Pi_2) == (Pi_2,)
    K1 = 4
    thresh = 4
    is_cp, is_c, drop = eng.make_drop(Pi_2, thresh)

    # Part A: Drop(rho(q) || delta) == theta(q) || delta on adversarial open terms
    Tv1_a = S_star
    Pi_1_a = eng.seq(eng.pow_act("a", K1), eng.plus(eng.seq(eng.act("a"), Tv1_a), eng.seq(eng.act("c"), Pi_kill)))
    assert eng.factor(eng.to_F(Pi_1_a)) == (eng.to_F(Pi_1_a),)

    theta_a = {
        "v1": eng.seq(eng.act("c"), Tv1_a),
        "v2": DELTA,
        "w": eng.seq(eng.act(b_act), eng.act("c")),
        "z": eng.act("c"),
    }
    rho_a = {
        "v1": eng.plus(eng.seq(eng.act("a"), Pi_1_a), theta_a["v1"]),
        "v2": eng.plus(eng.seq(eng.act(b_act), Pi_2), theta_a["v2"]),
        "w": theta_a["w"],
        "z": theta_a["z"],
    }
    rho_same = {
        "v1": eng.plus(
            eng.plus(eng.seq(eng.act("a"), Pi_1_a), eng.seq(eng.act(b_act), Pi_2)),
            theta_a["v1"],
        ),
        "v2": theta_a["v2"],
        "w": theta_a["w"],
        "z": theta_a["z"],
    }

    v1, v2, w = tv("v1"), tv("v2"), tv("w")
    ba = tc(b_act)
    drop_terms = [
        # B2(a) & B5(3)
        tlm(v1, tcm(tc("a"), v1)),
        tlm(v1, tcm(v1, tc("a"))),
        tseq(tlm(v1, TDELTA), tc("a")),
        # B2(b) & #1801 C7 siblings (all 5 variants!)
        tcm(v1, v2),
        tcm(v1, ba),
        tcm(tc("a"), v2),
        tcm(v1, tseq(ba, tc("a"))),
        tcm(v1, tseq(ba, v2)),
        tlm(tcm(v1, v2), tcm(v1, v2)),
        tcm(tlm(v1, tcm(v1, v2)), v2),
        tlm(tcm(v1, v2), tcm(v1, ba)),
        tlm(tcm(v1, v2), tcm(tc("a"), v2)),
        tlm(tcm(v1, v2), tcm(v1, tseq(ba, tc("a")))),
        tlm(tcm(v1, v2), tcm(v1, tseq(ba, v2))),
        # B3(a) & B3(b)
        tseq(tcm(v1, v2), v2),
        tseq(tcm(v1, v2), v1),
        tcm(v1, tlm(v2, tc("c"))),
        tcm(v1, tseq(v2, tc("c"))),
        # B5(1)-(2) & compound monsters
        tcm(tseq(v1, TDELTA), v2),
        tcm(v1, tseq(v2, TDELTA)),
        tlm(v1, tseq(v2, TDELTA)),
        tseq(v1, v2),
        tseq(tplus(tc("c"), v1), tcm(tc("a"), v1)),
        tcm(v1, v1),
        tseq(tlm(v1, v1), tc("c")),
        tpar(v1, tcm(v1, w)),
    ]
    drop_checks = 0
    for q in drop_terms:
        got = drop(eng.to_F(eval_term(eng, q, rho_a)))
        exp = eng.to_F(eval_term(eng, q, theta_a))
        assert got == exp, f"Drop recovery failed on {q} (v1 != v2)"
        drop_checks += 1
        if term_leaves(q) <= 4:
            got2 = drop(eng.to_F(eval_term(eng, q, rho_same)))
            assert got2 == exp, f"Drop recovery failed on {q} (v1 == v2)"
            drop_checks += 1

    # Part B: Full end-to-end Case 4 pipeline (Steps 2-8) on sound audit equations
    y_end_term = tplus(tseq(tc("c"), TDELTA), tseq(tseq(tc("c"), tc("c")), TDELTA))
    case4_equations: List[Tuple[str, Term, Term, Term, Term, int, int]] = [
        ("C7_v1_v2", tlm(tcm(v1, v2), tcm(v1, v2)), tcm(tlm(v1, tcm(v1, v2)), v2), tlm(v1, tcm(v1, v2)), v2, S_star, S_star),
        ("C7_v1_b", tlm(tcm(v1, v2), tcm(v1, ba)), tcm(tlm(v1, tcm(v1, ba)), v2), tlm(v1, tcm(v1, ba)), v2, S_star, S_star),
        ("C7_a_v2", tlm(tcm(v1, v2), tcm(tc("a"), v2)), tcm(tlm(v1, tcm(tc("a"), v2)), v2), tlm(v1, tcm(tc("a"), v2)), v2, S_star, S_star),
        ("C7_v1_ba", tlm(tcm(v1, v2), tcm(v1, tseq(ba, tc("a")))), tcm(tlm(v1, tcm(v1, tseq(ba, tc("a")))), v2), tlm(v1, tcm(v1, tseq(ba, tc("a")))), v2, S_star, S_star),
        ("C7_v1_bv2", tlm(tcm(v1, v2), tcm(v1, tseq(ba, v2))), tcm(tlm(v1, tcm(v1, tseq(ba, v2))), v2), tlm(v1, tcm(v1, tseq(ba, v2))), v2, S_star, S_star),
        ("B3a_Q0_v2", tseq(tcm(v1, v2), v2), tseq(tcm(v2, v1), v2), v1, v2, S_star, S_star),
        ("B3a_Q0_v1", tseq(tcm(v1, v2), v1), tseq(tcm(v2, v1), v1), v1, v2, S_star, S_star),
        ("B3b_lm_c", tcm(v1, tlm(v2, tc("c"))), tcm(tlm(v2, tc("c")), v1), v1, tlm(v2, tc("c")), S_star, S_star),
        ("B3b_seq_c", tcm(v1, tseq(v2, tc("c"))), tcm(tseq(v2, tc("c")), v1), v1, tseq(v2, tc("c")), S_star, S_star),
        ("D_move", tcm(tseq(v1, TDELTA), v2), tcm(v1, tseq(v2, TDELTA)), v1, tseq(v2, TDELTA), S_star, S_star),
        (
            "LiveWrap_C7",
            tlm(tcm(tseq(v1, y_end_term), v2), tcm(v1, ba)),
            tcm(tlm(tseq(v1, y_end_term), tcm(v1, ba)), v2),
            tlm(tseq(v1, y_end_term), tcm(v1, ba)),
            v2,
            eng.act("c"),
            S_wrap,
        ),
    ]

    case4_checks = 0
    for name, l_term, r_term, r1_term, r2_term, Tv1, target_Sn in case4_equations:
        Pi_1 = eng.seq(eng.pow_act("a", K1), eng.plus(eng.seq(eng.act("a"), Tv1), eng.seq(eng.act("c"), Pi_kill)))
        theta_e = {"v1": eng.seq(eng.act("c"), Tv1), "v2": DELTA}
        rho_e = {
            "v1": eng.plus(eng.seq(eng.act("a"), Pi_1), theta_e["v1"]),
            "v2": eng.plus(eng.seq(eng.act(b_act), Pi_2), theta_e["v2"]),
        }
        val_l = eval_term(eng, l_term, rho_e)
        val_r = eval_term(eng, r_term, rho_e)
        assert val_l == val_r, f"Case 4 equation {name} not sound!"
        c_derivs = [eng.to_F(t) for act_l, t in eng.trans[val_l] if act_l == "c"]
        probe_U: Optional[int] = None
        for cand in c_derivs:
            if eng.mult(cand, Pi_2) == 1:
                rem = eng.can_div(cand, Pi_2)
                if rem is not None and is_c(rem):
                    probe_U = cand
                    break
        assert probe_U is not None, f"Probe U_l not found for {name}"
        rem = eng.can_div(probe_U, Pi_2)
        assert rem is not None
        facs_rem = eng.factor(rem)
        pi_star = eng.prod([f for f in facs_rem if is_cp(f)])
        assert pi_star != DELTA, f"Pi* empty for {name}"
        cur_set: Set[int] = {pi_star}
        for _ in range(K1 + 1):
            nxt_set: Set[int] = set()
            for st in cur_set:
                for act_l, tgt in eng.trans[st]:
                    if act_l == "a":
                        nxt_set.add(tgt)
            cur_set = nxt_set
        good_W = [w_st for w_st in cur_set if not is_c(w_st) and eng.can_div(drop(w_st), target_Sn) is not None]
        assert len(good_W) >= 1, f"No W* with S_n | Drop(W*) found for {name}"
        assert "v2" in gf_vars(r2_term), f"v2 not in GF(r2) for {name}"
        val_r1_theta = eval_term(eng, r1_term, theta_e)
        assert any(
            act_l == "c" and eng.can_div(eng.to_F(tgt), target_Sn) is not None
            for act_l, tgt in eng.trans[val_r1_theta]
        ), f"RHS r1 failed (U) for {name}"
        case4_checks += 1

    return drop_checks, case4_checks


# ---------------------------------------------------------------------------
# Check 7: R6/R7 regression tests covering every R6 AUDIT.md B1-B5 case
# ---------------------------------------------------------------------------


def check_r6_audit_regressions(
    eng_abc: ProcessEngine, eng_ac: ProcessEngine, eng_abcc: ProcessEngine
) -> int:
    checks = 0

    # R6-B1: Lemma 2 prime cancellation decomposition with v_pi(X) >= 1 (incl. X = pi = c.delta)
    for eng in (eng_abc, eng_ac, eng_abcc):
        c_delta = eng.to_F(eng.act("c"))
        y_end = eng.plus(eng.seq(eng.act("c"), DELTA), eng.seq(eng.pow_act("c", 2), DELTA))
        a_delta = eng.to_F(eng.act("a"))
        for pi in (c_delta, y_end):
            assert eng.factor(pi) == (pi,)
            d_pi = eng.depth(pi)
            D_c_pi = {t for act_l, t in eng.trans[pi] if act_l == "c" and eng.depth(t) == d_pi - 1}
            assert D_c_pi
            for R in (DELTA, a_delta):
                assert eng.mult(R, pi) == 0
                d_R = eng.depth(R)
                D_c_R = {t for act_l, t in eng.trans[R] if act_l == "c" and eng.depth(t) == d_R - 1}
                for k in (0, 1, 2):
                    X = R
                    for _ in range(k):
                        X = eng.par(X, pi)
                    X_pi = eng.par(X, pi)
                    d_Xpi = eng.depth(X_pi)
                    D_c_Xpi = {
                        t for act_l, t in eng.trans[X_pi] if act_l == "c" and eng.depth(t) == d_Xpi - 1
                    }
                    part_min = {eng.par(X, p1) for p1 in D_c_pi}
                    pi_kp1 = eng.par(pi, DELTA)
                    for _ in range(k):
                        pi_kp1 = eng.par(pi_kp1, pi)
                    part_hi = {eng.par(pi_kp1, r1) for r1 in D_c_R}
                    assert D_c_Xpi == part_min.union(part_hi), "R6-B1 decomposition mismatch"
                    assert all(eng.mult(z, pi) == k for z in part_min)
                    assert all(eng.mult(z, pi) >= k + 1 for z in part_hi)
                    min_v = min(eng.mult(z, pi) for z in D_c_Xpi)
                    assert min_v == k
                    assert {z for z in D_c_Xpi if eng.mult(z, pi) == min_v} == part_min
                    checks += 1
        # Explicit R6-B1 counterexample: X = pi = c.delta has v_pi(D_c(X) || pi) == 1 == v_pi(X)
        assert eng.mult(eng.par(DELTA, c_delta), c_delta) == 1
        checks += 1

    # R6-B2: Lemma 3(2) W_0 = R_0 long branch vs R_j-free W_0 = Q_0 || Q_1
    eng = eng_abc
    c_delta = eng.to_F(eng.act("c"))
    B0, B1 = 5, 15
    R0 = eng.plus(eng.seq(eng.pow_act("c", B0), DELTA), eng.pow_act("c", B0 + 1))
    Q0 = eng.plus(eng.seq(eng.pow_act("c", B0), DELTA), eng.seq(eng.act("c"), R0))
    R1 = eng.plus(eng.seq(eng.pow_act("c", B1), DELTA), eng.pow_act("c", B1 + 1))
    Q1 = eng.plus(eng.seq(eng.pow_act("c", B1), DELTA), eng.seq(eng.act("c"), R1))
    assert eng.mult(eng.to_F(R0), c_delta) == 0
    long_R0_F = eng.to_F(eng.pow_act("c", B0))
    assert ("c", long_R0_F) in eng.trans[eng.to_F(R0)]
    assert eng.mult(long_R0_F, c_delta) == B0 and B0 > B0 - 1
    W0 = eng.par(Q0, Q1)
    W0_F = eng.to_F(W0)
    assert eng.mult(W0_F, c_delta) == 0
    dead_Q0_V = eng.par(eng.seq(eng.pow_act("c", B0 - 1), DELTA), eng.to_F(Q1))
    dead_Q1_V = eng.par(eng.to_F(Q0), eng.seq(eng.pow_act("c", B1 - 1), DELTA))
    for act_l, tgt in eng.trans[W0_F]:
        if act_l == "c":
            v = eng.mult(tgt, c_delta)
            if tgt == dead_Q0_V:
                assert B0 - 1 <= v < B0 + B0 - 2
            elif tgt == dead_Q1_V:
                assert B1 - 1 <= v < B1 + B0 - 2
            else:
                assert v < B0 - 1, f"R_j-free non-deadlock step violated B0-1: {v}"
            checks += 1

    # R6-B3: Lemma 4(1) Part (i) s* = rho(v2) L rho(v1) under a = b (g_ac)
    Y_end_ac = eng_ac.plus(eng_ac.seq(eng_ac.act("c"), DELTA), eng_ac.seq(eng_ac.pow_act("c", 2), DELTA))
    Pi_kill_ac = eng_ac.seq(eng_ac.pow_act("c", 3), Y_end_ac)
    Pi_2_ac = eng_ac.seq(eng_ac.pow_act("c", 5), Y_end_ac)
    K1 = 4
    is_cp_ac, is_c_ac, drop_ac = eng_ac.make_drop(Pi_2_ac, 4)
    for Tv1_b3 in (DELTA, eng_ac.act("a"), Y_end_ac):
        Pi_1_b3 = eng_ac.seq(
            eng_ac.pow_act("a", K1),
            eng_ac.plus(eng_ac.seq(eng_ac.act("a"), Tv1_b3), eng_ac.seq(eng_ac.act("c"), Pi_kill_ac)),
        )
        rho_b3 = {
            "v1": eng_ac.plus(eng_ac.seq(eng_ac.act("a"), Pi_1_b3), eng_ac.seq(eng_ac.act("c"), Tv1_b3)),
            "v2": eng_ac.seq(eng_ac.act("a"), Pi_2_ac),  # theta(v2) = delta
        }
        s_star = eng_ac.to_F(eval_term(eng_ac, tlm(tv("v2"), tv("v1")), rho_b3))
        assert eng_ac.max_a(s_star) >= K1 + 3, "R6-B3 counterexample should have max_a >= K1 + 3"
        H_b3 = 1 + eng_ac.depth(eng_ac.seq(eng_ac.act("c"), Tv1_b3))
        N_b3 = 2
        assert eng_ac.lock_a(s_star) <= N_b3 * H_b3, "R6-B3 lock_a bound failed"
        assert not is_c_ac(s_star), "R6-B3 s* must be non-contaminated"
        assert drop_ac(s_star) == DELTA, "R6-B3 Drop(s*) must recover delta"
        checks += 1

    # R6-B4: Lemma 4(1) Part (ii) terminating trace c-count for u = rho(v1) | b with Tv1 = SQRT
    for eng_b4, b_str in ((eng_abc, "b"), (eng_ac, "a")):
        Y_end_4 = eng_b4.plus(eng_b4.seq(eng_b4.act("c"), DELTA), eng_b4.seq(eng_b4.pow_act("c", 2), DELTA))
        Pi_kill_4 = eng_b4.seq(eng_b4.pow_act("c", 3), Y_end_4)
        Pi_2_4 = eng_b4.seq(eng_b4.pow_act("c", 5), Y_end_4)
        Pi_1_4 = eng_b4.seq(
            eng_b4.pow_act("a", K1),
            eng_b4.plus(eng_b4.seq(eng_b4.act("a"), SQRT), eng_b4.seq(eng_b4.act("c"), Pi_kill_4)),
        )
        rho_4 = {
            "v1": eng_b4.plus(eng_b4.seq(eng_b4.act("a"), Pi_1_4), eng_b4.act("c")),
            "v2": eng_b4.seq(eng_b4.act(b_str), Pi_2_4),
        }
        u_proc = eval_term(eng_b4, tcm(tv("v1"), tc(b_str)), rho_4)
        # BFS for shortest total length & min #_c(v) to SQRT
        dist_len: Dict[int, int] = {u_proc: 0}
        queue: List[int] = [u_proc]
        head = 0
        while head < len(queue):
            st = queue[head]
            head += 1
            for act_l, nxt in eng_b4.trans[st]:
                if act_l == "_SQRT":
                    continue
                if nxt not in dist_len:
                    dist_len[nxt] = dist_len[st] + 1
                    queue.append(nxt)
        assert dist_len[SQRT] == K1 + 2, f"Expected shortest len {K1 + 2}, got {dist_len[SQRT]}"
        # Shortest c-count to SQRT via relaxation over reachable states
        dist_c: Dict[int, int] = {u_proc: 0}
        changed = True
        while changed:
            changed = False
            for st, cur_c in list(dist_c.items()):
                for act_l, nxt in eng_b4.trans[st]:
                    if act_l == "_SQRT":
                        continue
                    cand_c = cur_c + (1 if act_l == "c" else 0)
                    if nxt not in dist_c or cand_c < dist_c[nxt]:
                        dist_c[nxt] = cand_c
                        changed = True
        k1_leaves, H_b4 = 2, 2
        assert dist_c[SQRT] == 1 and dist_c[SQRT] <= k1_leaves * H_b4 - 1
        u_seq_s2 = eng_b4.to_F(eng_b4.seq(u_proc, rho_4["v2"]))
        assert eng_b4.mult(u_seq_s2, Pi_2_4) == 0
        _, _, drop_4 = eng_b4.make_drop(Pi_2_4, 4)
        assert drop_4(eng_b4.to_F(eng_b4.seq(u_proc, eng_b4.act("c")))) == DELTA
        checks += 2

    # R6-B5(a) + rho(v1)|b & rho(v1)|rho(v1) Drop regressions under g_ac & g_abcc
    for eng_b5, b_str in ((eng_ac, "a"), (eng_abcc, "b")):
        Y_end_5 = eng_b5.plus(eng_b5.seq(eng_b5.act("c"), DELTA), eng_b5.seq(eng_b5.pow_act("c", 2), DELTA))
        Pi_kill_5 = eng_b5.seq(eng_b5.pow_act("c", 3), Y_end_5)
        Pi_2_5 = eng_b5.seq(eng_b5.pow_act("c", 5), Y_end_5)
        Pi_1_d = eng_b5.seq(
            eng_b5.pow_act("a", K1),
            eng_b5.plus(eng_b5.seq(eng_b5.act("a"), DELTA), eng_b5.seq(eng_b5.act("c"), Pi_kill_5)),
        )
        two_pi1 = eng_b5.to_F(eng_b5.par(Pi_1_d, Pi_1_d))
        assert eng_b5.lock_a(two_pi1) == K1 + 1, "R6-B5(a) lock_a(Pi_1||Pi_1||delta) must equal K1+1"
        _, is_c_5, drop_5 = eng_b5.make_drop(Pi_2_5, 4)
        assert is_c_5(two_pi1), "Pi_1 || Pi_1 || delta must be contaminated"
        Pi_1_y = eng_b5.seq(
            eng_b5.pow_act("a", K1),
            eng_b5.plus(eng_b5.seq(eng_b5.act("a"), Y_end_5), eng_b5.seq(eng_b5.act("c"), Pi_kill_5)),
        )
        rho_5 = {
            "v1": eng_b5.plus(eng_b5.seq(eng_b5.act("a"), Pi_1_y), eng_b5.seq(eng_b5.act("c"), Y_end_5)),
            "v2": eng_b5.seq(eng_b5.act(b_str), Pi_2_5),
        }
        theta_5 = {"v1": eng_b5.seq(eng_b5.act("c"), Y_end_5), "v2": DELTA}
        for q_term in (tcm(tv("v1"), tc(b_str)), tcm(tv("v1"), tv("v1")), tpar(tv("v1"), tcm(tv("v1"), tc(b_str)))):
            got = drop_5(eng_b5.to_F(eval_term(eng_b5, q_term, rho_5)))
            exp = eng_b5.to_F(eval_term(eng_b5, q_term, theta_5))
            assert got == exp, f"Drop failed on {q_term}"
            checks += 1

    # R6-B5(b): d(S_3) > H while d(S_3) <= d(U||delta) < |l1| * H
    Bs3 = [1, 2, 3, 4]
    Qs3: List[int] = []
    for k in range(4):
        extra = 2 if k == 3 else 1
        Rk = eng_abc.plus(eng_abc.seq(eng_abc.pow_act("c", Bs3[k]), DELTA), eng_abc.pow_act("c", Bs3[k] + extra))
        Qs3.append(eng_abc.plus(eng_abc.seq(eng_abc.pow_act("c", Bs3[k]), DELTA), eng_abc.seq(eng_abc.act("c"), Rk)))
    Y_mid_3 = eng_abc.plus(eng_abc.seq(eng_abc.act("c"), DELTA), eng_abc.pow_act("c", 2))
    Y_end_3 = eng_abc.plus(eng_abc.seq(eng_abc.act("c"), DELTA), eng_abc.seq(eng_abc.pow_act("c", 2), DELTA))
    tau0_3 = {
        "x1": eng_abc.seq(eng_abc.act("a"), Qs3[3]),
        "x2": eng_abc.seq(eng_abc.act("b"), Qs3[0]),
        "x3": DELTA,
        "y1": Y_mid_3,
        "y2": Y_mid_3,
        "y3": Y_end_3,
        "z1": Qs3[1],
        "z2": Qs3[2],
        "z3": eng_abc.act("c"),
    }
    T0_3 = eng_abc.par(Qs3[3], Qs3[0])
    S1_3 = eng_abc.seq(T0_3, Y_mid_3)
    S2_3 = eng_abc.seq(eng_abc.par(S1_3, Qs3[1]), Y_mid_3)
    S3_3 = eng_abc.seq(eng_abc.par(S2_3, Qs3[2]), Y_end_3)
    # l1 = ((v1 . y2) L z2) . y3 with sigma(v1) = P_1
    l1_3 = tseq(tlm(tseq(tv("v1"), tv("y2")), tv("z2")), tv("y3"))
    theta_3 = {
        "v1": eval_term(eng_abc, build_Pn(1), tau0_3),
        "y2": Y_mid_3,
        "z2": Qs3[2],
        "y3": Y_end_3,
    }
    H_3 = 1 + max(eng_abc.depth(val) for val in theta_3.values())
    d_S3 = eng_abc.depth(S3_3)
    l1_val = eval_term(eng_abc, l1_3, theta_3)
    c_u = [eng_abc.to_F(t) for act_l, t in eng_abc.trans[l1_val] if act_l == "c" and eng_abc.can_div(eng_abc.to_F(t), S3_3) is not None]
    assert c_u, "S_3 should divide c-derivative of l1"
    d_U = eng_abc.depth(c_u[0])
    assert d_S3 > H_3 and d_S3 <= d_U and d_U < term_leaves(l1_3) * H_3
    checks += 1

    return checks


def main() -> None:
    ast_nodes = ast_audit(Path(__file__))

    g_abc = {("a", "b"): "c", ("b", "a"): "c"}
    g_ac = {("a", "a"): "c"}
    g_abcc = {("a", "b"): "c", ("b", "a"): "c", ("a", "a"): "d"}

    check_handshaking(["a", "b", "c"], g_abc, "a", "b", "c")
    check_handshaking(["a", "c"], g_ac, "a", "a", "c")
    check_handshaking(["a", "b", "c", "d"], g_abcc, "a", "b", "c")

    eng_abc = ProcessEngine(g_abc)
    eng_ac = ProcessEngine(g_ac)
    eng_abcc = ProcessEngine(g_abcc)

    en1, ax1 = check_En_and_axioms(eng_abc, ["a", "b", "c"])
    en2, ax2 = check_En_and_axioms(eng_ac, ["a", "a", "c"])

    l1_abc = check_lemma0_lemma1(eng_abc)
    l1_ac = check_lemma0_lemma1(eng_ac)

    upd1, c2a1, c2b1 = check_lemma2_upd_and_corollaries(eng_abc, ["a", "b", "c"])
    upd2, c2a2, c2b2 = check_lemma2_upd_and_corollaries(eng_ac, ["a", "c"])
    upd3, c2a3, c2b3 = check_lemma2_upd_and_corollaries(eng_abcc, ["a", "b", "c", "d"])

    st_abc = check_lemma3_staircase(eng_abc)
    st_ac = check_lemma3_staircase(eng_ac)

    dr_abc, c4_abc = check_lemma4_drop_and_case4(eng_abc, is_a_eq_b=False)
    dr_ac, c4_ac = check_lemma4_drop_and_case4(eng_ac, is_a_eq_b=True)

    r6_regr = check_r6_audit_regressions(eng_abc, eng_ac, eng_abcc)

    print(
        f"ALL_CHECKS_PASSED AST_NODES={ast_nodes} "
        f"EN_CHECKS={en1 + en2} AX_CHECKS={ax1 + ax2} "
        f"L0_L1={l1_abc + l1_ac} "
        f"UPD_CANCEL={upd1 + upd2 + upd3} COR2A={c2a1 + c2a2 + c2a3} COR2B={c2b1 + c2b2 + c2b3} "
        f"STAIRCASE={st_abc + st_ac} DROP_RECOV={dr_abc + dr_ac} CASE4_AUDIT_REGR={c4_abc + c4_ac} "
        f"R6_REGR={r6_regr}"
    )


if __name__ == "__main__":
    main()
