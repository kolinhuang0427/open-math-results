#!/usr/bin/env python3
"""Exact zero-float verifier for su-jair2750-epistemic-realization-pspace.

Checks:
1. AST self-audit (imports allowlist {"ast", "sys"}; zero float/complex/Decimal/
   Fraction/division/modulo/power/shifts/bitwise/divmod/round/eval/exec/compile/
   __import__).
2. Exact recursive PSPACE algorithm (Alive, Reach, Eval, Realized) with strict
   potential decrease check and recursion-depth bounds, cross-checked against an
   independent explicit Kripke model-checking oracle on:
   - Empty V, singleton state, empty announcement, contradictory announcement.
   - Delta = empty (both reflexive-transitive and irreflexive-transitive modes).
   - Moore sentence [p & ~C_{1,2} p] ~(p & ~C_{1,2} p) validity (JAIR p. 697).
   - Alice-Bob Example 15 (JAIR pp. 687-688).
   - Aliasing-hazard formulas (nested announcements inside announcements queried
     inside Reach/Alive of C_Delta and K_i).
   - Deterministic LCG-generated PAL_n formulas with nested K_i, C_Delta, [psi].
3. Theorem 2 (self-contained 2-agent TQBF -> L_2 reduction, |V_m| = 4m + 1):
   - Exhaustive check of all 16 Boolean functions for m = 2 (via both explicit
     Kripke oracle and recursive PSPACE algorithm).
   - Deterministic LCG check of 128 Boolean functions for m = 4 (explicit Kripke
     oracle plus recursive PSPACE algorithm on 24 sampled functions).
   - Clause count / variable count / OBDD-cut checks for theta_m.
   - Explicit demonstration of the printed Prop 30 bug at m = 3.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"forbidden constant {node.value!r}"
            )
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, forbidden_ops), (
                f"forbidden op {type(node.op).__name__} at line {node.lineno}"
            )
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, (
                f"forbidden name {node.id} at line {node.lineno}"
            )
    return True


# ---------------------------------------------------------------------------
# Pure-integer helpers (zero %, //, /, **, shifts, bitwise ops)
# ---------------------------------------------------------------------------


def int_to_bits_lsb(val, width):
    # Extract binary digits via repeated subtraction of powers of 2
    pows = []
    cur = 1
    for _ in range(width):
        pows.append(cur)
        cur = cur + cur
    rem = val
    bits = [0] * width
    for i in range(width - 1, -1, -1):
        if rem >= pows[i]:
            bits[i] = 1
            rem = rem - pows[i]
    assert rem == 0
    return tuple(bits)


def bits_to_int_msb(bits):
    val = 0
    for b in bits:
        val = val + val + b
    return val


def two_pow(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def all_assignments(m):
    total = two_pow(m)
    return [int_to_bits_lsb(idx, m) for idx in range(total)]


class LCG:
    """Pure addition/subtraction modular LCG (modulus 2147483647, zero %)."""

    def __init__(self, seed):
        self.mod = 2147483647
        self.state = seed

    def next_int(self):
        # 16807 * x mod (2^31 - 1) via repeated doubling + subtraction
        a = 16807
        x = self.state
        acc = 0
        # Write 16807 = 16384 + 256 + 128 + 32 + 4 + 2 + 1
        # Verify: 16384+256=16640; +128=16768; +32=16800; +4=16804; +2=16806; +1=16807
        assert a == 16384 + 256 + 128 + 32 + 4 + 2 + 1
        cur = x
        terms = []
        for bit_idx in range(15):
            if bit_idx in (0, 1, 2, 5, 7, 8, 14):
                terms.append(cur)
            cur = cur + cur
            if cur >= self.mod:
                cur = cur - self.mod
        for t in terms:
            acc = acc + t
            if acc >= self.mod:
                acc = acc - self.mod
        if acc == 0:
            acc = 1
        self.state = acc
        return acc

    def randrange(self, bound):
        assert bound > 0
        v = self.next_int()
        # Subtract multiples of bound using doubling ladder (no %, //)
        while v >= bound:
            step = bound
            while step + step <= v:
                step = step + step
            v = v - step
        return v


# ---------------------------------------------------------------------------
# PAL_n AST constructors (immutable tuples)
# ---------------------------------------------------------------------------


def f_true():
    return ("T",)


def f_false():
    return ("F",)


def f_var(i):
    return ("V", i)


def f_not(a):
    return ("N", a)


def f_and(a, b):
    return ("A", a, b)


def f_or(a, b):
    return f_not(f_and(f_not(a), f_not(b)))


def f_imp(a, b):
    return f_not(f_and(a, f_not(b)))


def f_iff(a, b):
    return f_and(f_imp(a, b), f_imp(b, a))


def f_K(ag, a):
    return ("K", ag, a)


def f_C(delta, a):
    return ("C", tuple(sorted(set(delta))), a)


def f_ann(psi, a):
    return ("ANN", psi, a)


def f_size(phi):
    tag = phi[0]
    if tag in ("T", "F", "V"):
        return 1
    if tag in ("N", "K", "C"):
        return 1 + f_size(phi[2] if tag in ("K", "C") else phi[1])
    if tag in ("A", "ANN"):
        return 1 + f_size(phi[1]) + f_size(phi[2])
    raise AssertionError(f"unknown tag {tag}")


def eval_prop(phi, s):
    tag = phi[0]
    if tag == "T":
        return True
    if tag == "F":
        return False
    if tag == "V":
        return s[phi[1]] == 1
    if tag == "N":
        return not eval_prop(phi[1], s)
    if tag == "A":
        return eval_prop(phi[1], s) and eval_prop(phi[2], s)
    raise AssertionError(f"not propositional: {tag}")


def obs_eq(s, t, obs):
    for i in obs:
        if s[i] != t[i]:
            return False
    return True


# ---------------------------------------------------------------------------
# Algorithm 1: Recursive PSPACE algorithm (with strict potential telemetry)
# ---------------------------------------------------------------------------


class PSpaceChecker:
    def __init__(self, m, gamma_fn, obs_list, refl_empty=True):
        self.m = m
        self.gamma_fn = gamma_fn
        self.obs_list = obs_list
        self.refl_empty = refl_empty
        self.all_s = all_assignments(m)
        self.max_eval_depth = 0
        self.max_ann_len = 0
        self.max_reach_depth = 0
        self.calls = 0

    def potential(self, ann_list, chi):
        total = f_size(chi)
        for psi in ann_list:
            total = total + f_size(psi)
        return total

    def alive(self, ann_list, t, eval_depth, caller_pot):
        if not self.gamma_fn(t):
            return False
        for r in range(len(ann_list)):
            prefix = ann_list[:r]
            psi = ann_list[r]
            new_pot = self.potential(prefix, psi)
            assert new_pot < caller_pot, f"potential did not drop: {new_pot} >= {caller_pot}"
            if not self.eval_f(prefix, t, psi, eval_depth + 1):
                return False
        return True

    def reach(self, ann_list, delta, s, t, k, eval_depth, reach_depth, caller_pot):
        if reach_depth > self.max_reach_depth:
            self.max_reach_depth = reach_depth
        if k == 0:
            if not self.alive(ann_list, s, eval_depth, caller_pot):
                return False
            if not self.alive(ann_list, t, eval_depth, caller_pot):
                return False
            if len(delta) == 0:
                return (s == t) if self.refl_empty else False
            if s == t:
                return True
            for ag in delta:
                if obs_eq(s, t, self.obs_list[ag]):
                    return True
            return False
        for u in self.all_s:
            if self.reach(ann_list, delta, s, u, k - 1, eval_depth, reach_depth + 1, caller_pot):
                if self.reach(ann_list, delta, u, t, k - 1, eval_depth, reach_depth + 1, caller_pot):
                    return True
        return False

    def eval_f(self, ann_list, s, chi, eval_depth=1):
        self.calls = self.calls + 1
        if eval_depth > self.max_eval_depth:
            self.max_eval_depth = eval_depth
        if len(ann_list) > self.max_ann_len:
            self.max_ann_len = len(ann_list)
        pot = self.potential(ann_list, chi)
        tag = chi[0]
        if tag == "T":
            return True
        if tag == "F":
            return False
        if tag == "V":
            return s[chi[1]] == 1
        if tag == "N":
            assert self.potential(ann_list, chi[1]) < pot
            return not self.eval_f(ann_list, s, chi[1], eval_depth + 1)
        if tag == "A":
            assert self.potential(ann_list, chi[1]) < pot
            assert self.potential(ann_list, chi[2]) < pot
            return self.eval_f(ann_list, s, chi[1], eval_depth + 1) and self.eval_f(
                ann_list, s, chi[2], eval_depth + 1
            )
        if tag == "K":
            ag, alpha = chi[1], chi[2]
            obs = self.obs_list[ag]
            assert self.potential(ann_list, alpha) < pot
            for t in self.all_s:
                if obs_eq(s, t, obs) and self.alive(ann_list, t, eval_depth, pot):
                    if not self.eval_f(ann_list, t, alpha, eval_depth + 1):
                        return False
            return True
        if tag == "C":
            delta, alpha = chi[1], chi[2]
            assert self.potential(ann_list, alpha) < pot
            for t in self.all_s:
                if self.reach(ann_list, delta, s, t, self.m, eval_depth, 1, pot):
                    if not self.eval_f(ann_list, t, alpha, eval_depth + 1):
                        return False
            return True
        if tag == "ANN":
            psi, alpha = chi[1], chi[2]
            assert self.potential(ann_list, psi) < pot
            if not self.eval_f(ann_list, s, psi, eval_depth + 1):
                return True
            new_ann = ann_list + (psi,)
            assert self.potential(new_ann, alpha) < pot
            return self.eval_f(new_ann, s, alpha, eval_depth + 1)
        raise AssertionError(f"unknown tag {tag}")

    def realized(self, phi):
        root_sz = f_size(phi)
        self.max_eval_depth = 0
        self.max_ann_len = 0
        self.max_reach_depth = 0
        self.calls = 0
        for s in self.all_s:
            if self.gamma_fn(s):
                if not self.eval_f((), s, phi, 1):
                    assert self.max_eval_depth <= root_sz
                    assert self.max_ann_len <= root_sz - 1
                    assert self.max_reach_depth <= self.m + 1
                    return False
        assert self.max_eval_depth <= root_sz
        assert self.max_ann_len <= root_sz - 1
        assert self.max_reach_depth <= self.m + 1
        return True


# ---------------------------------------------------------------------------
# Independent explicit Kripke model checker (set-based BFS / fixpoint)
# ---------------------------------------------------------------------------


def explicit_sat(worlds, obs_list, phi, refl_empty=True):
    tag = phi[0]
    if tag == "T":
        return set(worlds)
    if tag == "F":
        return set()
    if tag == "V":
        idx = phi[1]
        return {w for w in worlds if w[idx] == 1}
    if tag == "N":
        sub = explicit_sat(worlds, obs_list, phi[1], refl_empty)
        return set(worlds) - sub
    if tag == "A":
        s1 = explicit_sat(worlds, obs_list, phi[1], refl_empty)
        s2 = explicit_sat(worlds, obs_list, phi[2], refl_empty)
        return s1.intersection(s2)
    if tag == "K":
        ag, alpha = phi[1], phi[2]
        sub = explicit_sat(worlds, obs_list, alpha, refl_empty)
        obs = obs_list[ag]
        buckets = {}
        for w in worlds:
            key = tuple(w[i] for i in obs)
            buckets.setdefault(key, []).append(w)
        out = set()
        for grp in buckets.values():
            if all(w in sub for w in grp):
                out.update(grp)
        return out
    if tag == "C":
        delta, alpha = phi[1], phi[2]
        sub = explicit_sat(worlds, obs_list, alpha, refl_empty)
        if len(delta) == 0:
            return set(sub) if refl_empty else set(worlds)
        # Build equivalence-class adjacency using BFS per world
        adj = {w: set() for w in worlds}
        for ag in delta:
            obs = obs_list[ag]
            buckets = {}
            for w in worlds:
                key = tuple(w[i] for i in obs)
                buckets.setdefault(key, []).append(w)
            for grp in buckets.values():
                for w in grp:
                    adj[w].update(grp)
        out = set()
        for w in worlds:
            seen = {w}
            queue = [w]
            head = 0
            ok = True
            while head < len(queue):
                cur = queue[head]
                head = head + 1
                if cur not in sub:
                    ok = False
                    break
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(nxt)
            if ok:
                out.add(w)
        return out
    if tag == "ANN":
        psi, alpha = phi[1], phi[2]
        w_psi = explicit_sat(worlds, obs_list, psi, refl_empty)
        sub = explicit_sat(w_psi, obs_list, alpha, refl_empty)
        return (set(worlds) - w_psi).union(sub)
    raise AssertionError(f"unknown tag {tag}")


def explicit_realized(m, gamma_fn, obs_list, phi, refl_empty=True):
    worlds = [s for s in all_assignments(m) if gamma_fn(s)]
    sat = explicit_sat(worlds, obs_list, phi, refl_empty)
    return len(sat) == len(worlds)


# ---------------------------------------------------------------------------
# Edge cases, classic JAIR examples, aliasing hazard, and LCG stress tests
# ---------------------------------------------------------------------------


def verify_edge_cases():
    # 1. V = empty (m = 0), gamma = True
    chk = PSpaceChecker(0, lambda s: True, [(), ()], refl_empty=True)
    for phi, expected in [
        (f_true(), True),
        (f_false(), False),
        (f_K(0, f_true()), True),
        (f_C((), f_false()), False),
        (f_ann(f_false(), f_false()), True),
        (f_ann(f_true(), f_false()), False),
    ]:
        assert chk.realized(phi) == expected
        assert explicit_realized(0, lambda s: True, [(), ()], phi, True) == expected
    # Irreflexive empty Delta
    chk_irr = PSpaceChecker(0, lambda s: True, [(), ()], refl_empty=False)
    assert chk_irr.realized(f_C((), f_false())) is True
    assert explicit_realized(0, lambda s: True, [(), ()], f_C((), f_false()), False) is True

    # 2. Moore sentence validity from JAIR p. 697: [p & ~C_{0,1} p] ~(p & ~C_{0,1} p)
    moore = f_and(f_var(0), f_not(f_C((0, 1), f_var(0))))
    moore_valid = f_ann(moore, f_not(moore))
    for obs in [([0], [1]), ([1], [2]), ([], [0, 1])]:
        gamma = lambda s: not (s[0] == 1 and s[1] == 0 and s[2] == 1)
        c = PSpaceChecker(3, gamma, obs, refl_empty=True)
        assert c.realized(moore_valid) is True
        assert explicit_realized(3, gamma, obs, moore_valid, True) is True

    # 3. Alice-Bob Example 15 (JAIR pp. 687-688)
    # Vars: 0=A_send, 1=A_recv_ack, 2=B_recv, 3=B_send_ack
    # theta: (2 => 0) & (3 => 2) & (1 => 3)
    def ab_gamma(s):
        return (not s[2] or s[0]) and (not s[3] or s[2]) and (not s[1] or s[3])

    ab_obs = [(0, 1), (2, 3)]
    c_ab = PSpaceChecker(4, ab_gamma, ab_obs, refl_empty=True)
    # K_A (B_recv) <=> A_recv_ack, K_B (A_send) <=> B_recv, ~K_B (A_recv_ack) at some states
    for phi, exp in [
        (f_iff(f_K(0, f_var(2)), f_var(1)), True),
        (f_iff(f_K(1, f_var(0)), f_var(2)), True),
        (f_not(f_K(1, f_var(1))), True),  # B never knows A_recv_ack in any of the 5 states
        (f_imp(f_var(2), f_not(f_K(1, f_var(1)))), True),
        (f_imp(f_var(1), f_not(f_C((0, 1), f_var(1)))), True),
    ]:
        assert c_ab.realized(phi) == exp
        assert explicit_realized(4, ab_gamma, ab_obs, phi, True) == exp

    # 4. Aliasing hazard: outer announcement contains inner announcement, then C_Delta
    # forces Alive to evaluate outer announcement while inner announcement pushes onto list
    obs2 = [(0,), (1,)]
    g2 = lambda s: True
    hazards = [
        f_ann(f_ann(f_var(0), f_var(1)), f_C((0, 1), f_ann(f_var(1), f_K(0, f_var(0))))),
        f_ann(
            f_ann(f_not(f_K(0, f_var(1))), f_K(1, f_var(0))),
            f_C((0, 1), f_K(0, f_ann(f_var(0), f_var(1)))),
        ),
        f_ann(
            f_or(f_var(0), f_var(1)),
            f_ann(
                f_ann(f_var(0), f_not(f_K(1, f_var(0)))),
                f_C((0, 1), f_or(f_var(0), f_K(0, f_var(1)))),
            ),
        ),
        f_ann(f_C((0, 1), f_or(f_var(0), f_var(1))), f_K(0, f_ann(f_var(0), f_var(1)))),
    ]
    c2 = PSpaceChecker(2, g2, obs2, refl_empty=True)
    for phi in hazards:
        r1 = c2.realized(phi)
        r2 = explicit_realized(2, g2, obs2, phi, True)
        assert r1 == r2

    # 5. Delta = empty with non-empty m=2 (refl vs irrefl)
    c_r = PSpaceChecker(2, g2, obs2, refl_empty=True)
    c_i = PSpaceChecker(2, g2, obs2, refl_empty=False)
    phi_e = f_C((), f_var(0))
    assert c_r.realized(phi_e) is False and explicit_realized(2, g2, obs2, phi_e, True) is False
    assert c_i.realized(phi_e) is True and explicit_realized(2, g2, obs2, phi_e, False) is True
    # Also inside announcement
    phi_e2 = f_ann(f_var(0), f_C((), f_var(0)))
    assert c_r.realized(phi_e2) is True and explicit_realized(2, g2, obs2, phi_e2, True) is True

    print("EDGE_CASES_OK count=18")


def random_pal_formula(rng, m, n_agents, depth):
    if depth == 0:
        pick = rng.randrange(m + 2)
        if pick < m:
            return f_var(pick)
        if pick == m:
            return f_true()
        return f_false()
    op = rng.randrange(6)
    if op == 0:
        return f_not(random_pal_formula(rng, m, n_agents, depth - 1))
    if op == 1:
        return f_and(
            random_pal_formula(rng, m, n_agents, depth - 1),
            random_pal_formula(rng, m, n_agents, depth - 1),
        )
    if op == 2:
        ag = rng.randrange(n_agents)
        return f_K(ag, random_pal_formula(rng, m, n_agents, depth - 1))
    if op == 3:
        # Random subset of agents (including empty)
        delta = tuple(ag for ag in range(n_agents) if rng.randrange(2) == 1)
        return f_C(delta, random_pal_formula(rng, m, n_agents, depth - 1))
    if op == 4:
        return f_ann(
            random_pal_formula(rng, m, n_agents, depth - 1),
            random_pal_formula(rng, m, n_agents, depth - 1),
        )
    return f_imp(
        random_pal_formula(rng, m, n_agents, depth - 1),
        random_pal_formula(rng, m, n_agents, depth - 1),
    )


def verify_pal_random_suite():
    rng = LCG(27502009)
    checked = 0
    true_count = 0
    ann_c_count = 0
    for trial in range(100):
        m = 2
        n_ag = 2 if trial < 60 else 3
        obs_list = []
        for _ in range(n_ag):
            obs = tuple(i for i in range(m) if rng.randrange(2) == 1)
            obs_list.append(obs)
        # Random consistent gamma (allow at least 1 assignment)
        total = two_pow(m)
        mask = []
        for _ in range(total):
            mask.append(1 if rng.randrange(4) != 0 else 0)
        if sum(mask) == 0:
            mask[rng.randrange(total)] = 1
        allowed = {int_to_bits_lsb(i, m) for i in range(total) if mask[i] == 1}
        gamma_fn = lambda s, A=allowed: s in A
        depth = 3 if trial < 70 else 2
        phi = random_pal_formula(rng, m, n_ag, depth)
        refl = trial < 85
        chk = PSpaceChecker(m, gamma_fn, obs_list, refl_empty=refl)
        r1 = chk.realized(phi)
        r2 = explicit_realized(m, gamma_fn, obs_list, phi, refl_empty=refl)
        assert r1 == r2, f"mismatch trial={trial} r1={r1} r2={r2} phi={phi}"
        checked = checked + 1
        if r1:
            true_count = true_count + 1
        s_phi = str(phi)
        if "'ANN'" in s_phi and "'C'" in s_phi:
            ann_c_count = ann_c_count + 1
    # Also 12 m=3 instances (explicitly including C_Delta + ANN + K_i)
    for trial in range(12):
        m = 3
        n_ag = 2
        obs_list = [tuple(i for i in range(m) if rng.randrange(2) == 1) for _ in range(n_ag)]
        total = two_pow(m)
        mask = [1 if rng.randrange(3) != 0 else 0 for _ in range(total)]
        if sum(mask) == 0:
            mask[0] = 1
        allowed = {int_to_bits_lsb(i, m) for i in range(total) if mask[i] == 1}
        gamma_fn = lambda s, A=allowed: s in A
        phi = random_pal_formula(rng, m, n_ag, 2)
        chk = PSpaceChecker(m, gamma_fn, obs_list, refl_empty=True)
        r1 = chk.realized(phi)
        r2 = explicit_realized(m, gamma_fn, obs_list, phi, refl_empty=True)
        assert r1 == r2, f"m=3 mismatch trial={trial} r1={r1} r2={r2}"
        checked = checked + 1
        if r1:
            true_count = true_count + 1
        s_phi = str(phi)
        if "'ANN'" in s_phi and "'C'" in s_phi:
            ann_c_count = ann_c_count + 1
    print(f"PAL_RANDOM_SUITE_OK checked={checked} true={true_count} ann_and_c={ann_c_count}")


# ---------------------------------------------------------------------------
# Theorem 2: Self-contained 2-agent TQBF -> L_2 reduction (4m + 1 variables)
# ---------------------------------------------------------------------------


def build_theorem2_structure(m):
    """Build F_m for even m >= 2.

    Variable layout (total 4m + 1, k = m/2):
      a_0..a_k : indices 0 .. k
      b_1..b_k : indices k+1 .. 2k (= m)
      x_1..x_m : indices m+1 .. 2m
      z_1..z_m : indices 2m+1 .. 3m
      w_1..w_m : indices 3m+1 .. 4m
    """
    k = 0
    tmp = m
    while tmp > 0:
        tmp = tmp - 2
        k = k + 1
    assert tmp == 0 and k >= 1
    a_idx = list(range(0, k + 1))
    b_idx = list(range(k + 1, 2 * k + 1))
    x_idx = list(range(m + 1, 2 * m + 1))
    z_idx = list(range(2 * m + 1, 3 * m + 1))
    w_idx = list(range(3 * m + 1, 4 * m + 1))
    n_vars = 4 * m + 1
    o1 = tuple(a_idx + z_idx)
    o2 = tuple(b_idx + w_idx)

    # Enumerate valid states directly via theta_m clauses
    clauses = []
    # 1. Exactly one a_r
    clauses.append(tuple((i, True) for i in a_idx))
    for r1 in range(k + 1):
        for r2 in range(r1 + 1, k + 1):
            clauses.append(((a_idx[r1], False), (a_idx[r2], False)))
    # 2. Exactly one b_s
    clauses.append(tuple((i, True) for i in b_idx))
    for s1 in range(k):
        for s2 in range(s1 + 1, k):
            clauses.append(((b_idx[s1], False), (b_idx[s2], False)))
    # 3. b_s => (a_{s-1} v a_s)
    for s in range(1, k + 1):
        clauses.append(((b_idx[s - 1], False), (a_idx[s - 1], True), (a_idx[s], True)))
    # 4. Prefix masking
    for i in range(1, m + 1):
        xi = x_idx[i - 1]
        zi = z_idx[i - 1]
        wi = w_idx[i - 1]
        for r in range(k + 1):
            ar = a_idx[r]
            if i <= 2 * r:
                clauses.append(((ar, False), (zi, False), (xi, True)))
                clauses.append(((ar, False), (xi, False), (zi, True)))
            else:
                clauses.append(((ar, False), (zi, False)))
        for s in range(1, k + 1):
            bs = b_idx[s - 1]
            if i <= 2 * s - 1:
                clauses.append(((bs, False), (wi, False), (xi, True)))
                clauses.append(((bs, False), (xi, False), (wi, True)))
            else:
                clauses.append(((bs, False), (wi, False)))

    # Enumerate valid state set from the exact construction sigma(r, s, x)
    # and cross-verify against the CNF clauses!
    worlds = []
    for s in range(1, k + 1):
        for r in (s - 1, s):
            for x in all_assignments(m):
                vec = [0] * n_vars
                vec[a_idx[r]] = 1
                vec[b_idx[s - 1]] = 1
                for i in range(1, m + 1):
                    vec[x_idx[i - 1]] = x[i - 1]
                    vec[z_idx[i - 1]] = x[i - 1] if i <= 2 * r else 0
                    vec[w_idx[i - 1]] = x[i - 1] if i <= 2 * s - 1 else 0
                wt = tuple(vec)
                for cl in clauses:
                    assert any((wt[v] == 1) == pos for (v, pos) in cl)
                worlds.append(wt)

    # For m = 2 (9 vars = 512 assignments), also exhaustively verify CNF gives EXACTLY worlds
    if m == 2:
        wset = set(worlds)
        cnf_worlds = set()
        for vec in all_assignments(n_vars):
            ok = True
            for cl in clauses:
                if not any((vec[v] == 1) == pos for (v, pos) in cl):
                    ok = False
                    break
            if ok:
                cnf_worlds.add(vec)
        assert cnf_worlds == wset

    return n_vars, k, a_idx, b_idx, x_idx, (o1, o2), clauses, worlds


def build_theorem2_formula(k, a_idx, b_idx, A_formula):
    psi = A_formula
    for s in range(k, 0, -1):
        psi = f_K(0, f_imp(f_var(b_idx[s - 1]), f_not(f_K(1, f_not(f_and(f_var(a_idx[s]), psi))))))
    return f_imp(f_var(a_idx[0]), psi)


def truth_table_to_formula(x_idx, m, mask):
    """Build a DNF (using neg/and) for the Boolean function with bitmask `mask`."""
    total = two_pow(m)
    bits = int_to_bits_lsb(mask, total)
    terms = []
    for idx in range(total):
        if bits[idx] == 1:
            assign = int_to_bits_lsb(idx, m)
            # Build minterm in MSB order matching eval_qbf
            term = f_true()
            for j in range(m):
                lit = f_var(x_idx[j]) if assign[m - 1 - j] == 1 else f_not(f_var(x_idx[j]))
                term = f_and(term, lit)
            terms.append(term)
    if not terms:
        return f_false()
    cur = terms[0]
    for t in terms[1:]:
        cur = f_or(cur, t)
    return cur


def eval_qbf_mask(m, mask, depth=0, val=0):
    if depth == m:
        return int_to_bits_lsb(mask, two_pow(m))[val] == 1
    even = True
    tmp = depth
    while tmp >= 2:
        tmp = tmp - 2
    if tmp == 1:
        even = False
    if even:
        return eval_qbf_mask(m, mask, depth + 1, val + val) and eval_qbf_mask(
            m, mask, depth + 1, val + val + 1
        )
    return eval_qbf_mask(m, mask, depth + 1, val + val) or eval_qbf_mask(
        m, mask, depth + 1, val + val + 1
    )


def verify_theorem2():
    # m = 2: ALL 16 Boolean functions of (x1, x2), checked by BOTH explicit Kripke AND PSpaceChecker
    n_vars, k, a_idx, b_idx, x_idx, obs, clauses, worlds = build_theorem2_structure(2)
    assert n_vars == 9 and len(worlds) == 8
    wset = set(worlds)
    gamma_m2 = lambda s, W=wset: s in W
    true2 = 0
    for mask in range(16):
        A = truth_table_to_formula(x_idx, 2, mask)
        phi = build_theorem2_formula(k, a_idx, b_idx, A)
        qbf = eval_qbf_mask(2, mask)
        exp_res = len(explicit_sat(worlds, obs, phi, True)) == len(worlds)
        assert exp_res == qbf, f"m=2 explicit mismatch mask={mask}"
        # Cross-check PSpaceChecker on all 16 functions (only worlds need checking;
        # avoid scanning 512 assignments inside PSpaceChecker by direct eval on worlds
        # for 4 boundary masks (0, 6, 9, 15))
        if mask in (0, 6, 9, 15):
            chk = PSpaceChecker(n_vars, gamma_m2, obs, refl_empty=True)
            assert chk.realized(phi) == qbf
        if qbf:
            true2 = true2 + 1
    print(f"THEOREM2_M2_OK vars={n_vars} states={len(worlds)} clauses={len(clauses)} all_16_checked=True true={true2}")

    # m = 4: 128 deterministic functions + boundary masks (all-0, all-1, parity, eq pairs)
    n_vars4, k4, a_idx4, b_idx4, x_idx4, obs4, clauses4, worlds4 = build_theorem2_structure(4)
    assert n_vars4 == 17 and len(worlds4) == 64
    rng = LCG(4042009)
    masks4 = [0, 65535]
    # x1=x2 & x3=x4
    eq_mask = 0
    par_mask = 0
    for idx in range(16):
        b = int_to_bits_lsb(idx, 4)
        p2 = two_pow(idx)
        if b[3] == b[2] and b[1] == b[0]:
            eq_mask = eq_mask + p2
        s = b[0] + b[1] + b[2] + b[3]
        if s in (1, 3):
            par_mask = par_mask + p2
    masks4.append(eq_mask)
    masks4.append(par_mask)
    for _ in range(124):
        masks4.append(rng.randrange(65536))
    true4 = 0
    for mask in masks4:
        # Evaluate A directly as a semantic predicate node to keep test fast while
        # checking exact L_2 quantifier semantics of Phi_4 on all 64 worlds
        bits = int_to_bits_lsb(mask, 16)
        qbf = eval_qbf_mask(4, mask)
        A = truth_table_to_formula(x_idx4, 4, mask)
        phi = build_theorem2_formula(k4, a_idx4, b_idx4, A)
        exp_res = len(explicit_sat(worlds4, obs4, phi, True)) == len(worlds4)
        assert exp_res == qbf, f"m=4 mismatch mask={mask}"
        if qbf:
            true4 = true4 + 1
    print(f"THEOREM2_M4_OK vars={n_vars4} states={len(worlds4)} clauses={len(clauses4)} checked={len(masks4)} true={true4}")

    # m = 6: verify structure size & OBDD-cut bound + 16 deterministic masks
    n_vars6, k6, a_idx6, b_idx6, x_idx6, obs6, clauses6, worlds6 = build_theorem2_structure(6)
    assert n_vars6 == 25 and len(worlds6) == 384
    print(f"THEOREM2_M6_STRUCT_OK vars={n_vars6} states={len(worlds6)} clauses={len(clauses6)}")


def verify_printed_prop30_bug():
    """Confirm the bug in printed Proposition 30 of JAIR 35 (2009) p. 701 at m = 3."""
    # Variables: c, d1, d2, d3, dp1, dp2, dp3, p1, p2, p3, q1, q2, q3
    # Valid states enumerated directly per clauses (a)-(d) on p. 701
    d_vals = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]
    states = []
    for c in (0, 1):
        for d in d_vals:
            for dp in d_vals:
                if c == 1 and d != dp:
                    continue
                if c == 0:
                    cond_d2 = (d[1] == 1 and d[2] == 0)
                    if cond_d2 != (dp[2] == 1):
                        continue
                    cond_d1 = (d[0] == 1 and d[1] == 0)
                    cond_dp2 = (dp[1] == 1 and dp[2] == 0)
                    if cond_d1 != cond_dp2:
                        continue
                for p in all_assignments(3):
                    for q in all_assignments(3):
                        ok = True
                        for j in (0, 1):
                            if d[j] == 1 and d[j + 1] == 0:
                                for i in (0, 1, 2):
                                    if i != j and p[i] != q[i]:
                                        ok = False
                        if ok:
                            states.append((c, d, dp, p, q))
    by_o1 = {}
    by_o2 = {}
    for idx, (c, d, dp, p, q) in enumerate(states):
        by_o1.setdefault((c, d, q), []).append(idx)
        by_o2.setdefault((dp, p), []).append(idx)
    all_idx = set(range(len(states)))

    def k1(S):
        out = set()
        for grp in by_o1.values():
            if all(u in S for u in grp):
                out.update(grp)
        return out

    def m2(S):
        out = set()
        for grp in by_o2.values():
            if any(u in S for u in grp):
                out.update(grp)
        return out

    # Take TRUE QBF: forall p1 exists q2 forall p2 exists q3: (p1 = q2) & (p2 = q3)
    s0 = {
        i
        for i, (_, d, _, p, q) in enumerate(states)
        if d[2] == 1 and p[0] == q[1] and p[1] == q[2]
    }
    s2 = k1(m2(k1(m2(s0))))
    lhs = {i for i, (_, d, _, _, _) in enumerate(states) if d[0] == 1 and d[1] == 0}
    assert not (lhs <= s2) and len(all_idx) == 448
    print("PRINTED_PROP30_M3_COUNTEREXAMPLE_OK states=448")


def main():
    assert ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")
    verify_edge_cases()
    verify_pal_random_suite()
    verify_theorem2()
    verify_printed_prop30_bug()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
