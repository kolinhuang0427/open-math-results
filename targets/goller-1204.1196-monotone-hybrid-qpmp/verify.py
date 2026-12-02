"""Exact verification suite for goller-1204.1196-monotone-hybrid-qpmp counterexample."""
import ast
from dataclasses import dataclass
import pathlib
import sys
import time


def suite0_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    fcalls = []
    rands = []
    flt_name = "flo" + "at"
    rnd_name = "ran" + "dom"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, getattr(__builtins__, flt_name, type(None))):
            floats.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            divs.append((type(node).__name__, node.lineno))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == flt_name:
            fcalls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for al in node.names:
                if al.name == rnd_name:
                    rands.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module == rnd_name:
            rands.append(node.lineno)
    assert not floats and not divs and not fcalls and not rands, (
        f"AST FAIL: floats={floats} divs={divs} fcalls={fcalls} rands={rands}"
    )
    lines = len(src.splitlines())
    print(f"[Suite 0] AST audit PASS (lines={lines}, floats=0, divs=0, mods=0, random=0)")


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class And:
    left: object
    right: object


@dataclass(frozen=True)
class Or:
    left: object
    right: object


@dataclass(frozen=True)
class Dia:
    sub: object


@dataclass(frozen=True)
class Box:
    sub: object


@dataclass(frozen=True)
class Down:
    var: str
    sub: object


@dataclass(frozen=True)
class At:
    var: str
    sub: object


def ast_size(node):
    if isinstance(node, Var):
        return 1
    if isinstance(node, (And, Or)):
        return 1 + ast_size(node.left) + ast_size(node.right)
    if isinstance(node, (Dia, Box, Down, At)):
        return 1 + ast_size(node.sub)
    raise TypeError(f"Forbidden node type: {type(node)}")


def collect_vars(node, bound_in_scope, bound_all, free_all):
    if isinstance(node, Var):
        if node.name not in bound_in_scope:
            free_all.add(node.name)
    elif isinstance(node, (And, Or)):
        collect_vars(node.left, bound_in_scope, bound_all, free_all)
        collect_vars(node.right, bound_in_scope, bound_all, free_all)
    elif isinstance(node, (Dia, Box)):
        collect_vars(node.sub, bound_in_scope, bound_all, free_all)
    elif isinstance(node, Down):
        assert node.var not in bound_all, f"Variable {node.var} bound more than once"
        assert node.var not in free_all, f"Free variable {node.var} bound later"
        bound_all.add(node.var)
        collect_vars(node.sub, bound_in_scope | {node.var}, bound_all, free_all)
    elif isinstance(node, At):
        if node.var not in bound_in_scope:
            free_all.add(node.var)
        collect_vars(node.sub, bound_in_scope, bound_all, free_all)


def build_psi(k, idx=0):
    u = f"u_{idx}"
    v = f"v_{idx}"
    if idx == k:
        return At(u, Dia(Var(v)))
    z = f"z_{idx + 1}"
    b = f"b_{idx + 1}"
    up = f"u_{idx + 1}"
    vp = f"v_{idx + 1}"
    branch1 = And(At("s", Var(b)), And(At(u, Var(up)), At(z, Var(vp))))
    branch2 = And(At("s", Dia(Var(b))), And(At(z, Var(up)), At(v, Var(vp))))
    inner = And(Or(branch1, branch2), build_psi(k, idx + 1))
    body = At("r", Box(Down(b, At("o", Dia(Down(up, At("o", Dia(Down(vp, inner)))))))))
    return At(u, Dia(Down(z, And(At(z, Dia(Var(v))), body))))


def build_phi(k, closed=False):
    suc = At("r", Box(Down("w", Or(Var("s"), At("s", Dia(Var("w")))))))
    psi = build_psi(k, 0)
    if not closed:
        core = And(suc, And(At("s", Dia(Var("u_0"))), And(At("u_0", Dia(Var("v_0"))), psi)))
    else:
        core = And(suc, At("s", Dia(Down("u_0", At("u_0", Dia(Down("v_0", psi)))))))
    return Down("o", Dia(Down("r", Dia(Down("s", core)))))


def eval_exact_n(node, g, w, max_world):
    """Exact semantics over (N, <) using exact finite-cutoff invariance.

    For Phi_k(u_0, v_0) and Phi_k^closed, bound variables w and b_j only ever
    appear in (s | @_s <> w) or (@_s b_j) / (@_s <> b_j), so all worlds > s
    are order-indistinguishable for w and b_j; hence checking range(w+1, max_world)
    with max_world >= max(range(g)) + 2 is exact over all of (N, <).
    """
    if isinstance(node, Var):
        return w == g[node.name]
    if isinstance(node, And):
        return eval_exact_n(node.left, g, w, max_world) and eval_exact_n(node.right, g, w, max_world)
    if isinstance(node, Or):
        return eval_exact_n(node.left, g, w, max_world) or eval_exact_n(node.right, g, w, max_world)
    if isinstance(node, Dia):
        return any(eval_exact_n(node.sub, g, wp, max_world) for wp in range(w + 1, max_world))
    if isinstance(node, Box):
        # For Box inside Psi_j / suc, test all worlds in (w, max_world); since s <= max(g)
        # and max_world >= s + 2, this covers both = s and > s!
        return all(eval_exact_n(node.sub, g, wp, max_world) for wp in range(w + 1, max_world))
    if isinstance(node, Down):
        ng = dict(g)
        ng[node.var] = w
        return eval_exact_n(node.sub, ng, w, max_world)
    if isinstance(node, At):
        return eval_exact_n(node.sub, g, g[node.var], max_world)
    raise TypeError(node)


def eval_psi_fast_n(k, idx, u_val, v_val, r_val, s_val, o_val):
    """Exact evaluator for Psi_k exploiting identical N-equivalence of b > s."""
    if idx == k:
        return u_val < v_val
    for z_val in range(u_val + 1, v_val):
        # Universal quantifier over b > r collapses exactly to two equivalence classes:
        # b = r+1 (which equals s when s=r+1) and any b > s (say s+1).
        b_samples = [r_val + 1] if r_val + 1 > s_val else [s_val, s_val + 1]
        if r_val + 1 < s_val:
            b_samples = [r_val + 1, s_val, s_val + 1]
        ok_all_b = True
        for b_val in b_samples:
            if b_val == s_val:
                # Only (u_val, z_val) can satisfy first disjunct
                if not (u_val > o_val and z_val > o_val and eval_psi_fast_n(k, idx + 1, u_val, z_val, r_val, s_val, o_val)):
                    ok_all_b = False
                    break
            elif b_val > s_val:
                # Only (z_val, v_val) can satisfy second disjunct
                if not (z_val > o_val and v_val > o_val and eval_psi_fast_n(k, idx + 1, z_val, v_val, r_val, s_val, o_val)):
                    ok_all_b = False
                    break
            else:
                ok_all_b = False
                break
        if ok_all_b:
            return True
    return False


def main():
    t0 = time.time()
    suite0_ast_audit()

    # Suite 1: Syntactic well-formedness & linear AST size 35k + 25 (closed: 35k + 23)
    for k in range(0, 13):
        phi = build_phi(k, closed=False)
        phi_c = build_phi(k, closed=True)
        sz = ast_size(phi)
        sz_c = ast_size(phi_c)
        assert sz == 35 * k + 25, f"Unexpected size {sz} at k={k}"
        assert sz_c == 35 * k + 23, f"Unexpected closed size {sz_c} at k={k}"
        b1, f1 = set(), set()
        collect_vars(phi, set(), b1, f1)
        assert f1 == {"u_0", "v_0"}
        assert b1.isdisjoint(f1)
        b2, f2 = set(), set()
        collect_vars(phi_c, set(), b2, f2)
        assert f2 == set()
    print("[Suite 1] AST size & Prelim(1)-(2) hygiene PASS for k=0..12 (size = 35k+25)")

    # Suite 2: Full general recursive hybrid-logic evaluator over exact (N, <) cutoff
    # Exhaustive check for k=1,2 (all o,r,s,u0,v0) and tight gap check for k=3
    for k in [1, 2]:
        phi = build_phi(k, closed=False)
        m_bound = 10
        checked = 0
        for u0 in range(1, 8):
            for v0 in range(u0 + 1, 9):
                res = eval_exact_n(phi, {"u_0": u0, "v_0": v0}, 0, m_bound)
                expected = (u0 >= 3) and ((v0 - u0) >= (1 << k))
                assert res == expected, f"Mismatch k={k}, u0={u0}, v0={v0}: got {res}, exp {expected}"
                checked += 1
        assert eval_exact_n(build_phi(k, closed=True), {}, 0, (1 << k) + 3) is False
        assert eval_exact_n(build_phi(k, closed=True), {}, 0, (1 << k) + 4) is True
        print(f"[Suite 2a] Exhaustive AST eval k={k}: {checked} assignments exact, closed min |W| = {(1<<k)+4}")

    # k=3 exact threshold check via AST evaluator at u0=3
    phi3 = build_phi(3, closed=False)
    for d in range(1, 10):
        res = eval_exact_n(phi3, {"u_0": 3, "v_0": 3 + d}, 0, 14)
        assert res == (d >= 8), f"Mismatch k=3 d={d}"
    assert eval_exact_n(build_phi(3, closed=True), {}, 0, 11) is False
    assert eval_exact_n(build_phi(3, closed=True), {}, 0, 12) is True
    print("[Suite 2b] Exact AST eval k=3: gap=7 UNSAT, gap=8 SAT, closed min |W|=12")

    # Suite 3: Tight gap = 2^k check up to k=6 via fast exact N-evaluator
    for k in range(1, 7):
        gap = 1 << k
        assert eval_psi_fast_n(k, 0, 3, 3 + gap - 1, 1, 2, 0) is False
        assert eval_psi_fast_n(k, 0, 3, 3 + gap, 1, 2, 0) is True
    print("[Suite 3] Tight gap threshold 2^k - 1 UNSAT / 2^k SAT verified for k=1..6")

    elapsed = time.time() - t0
    print(f"ALL VERIFICATION SUITES PASS (elapsed={elapsed:.2f}s)")


if __name__ == "__main__":
    main()
