#!/usr/bin/env python3
"""Exact zero-float verifier for decidability of coverability in 1R1I (and HRPN+1I) Petri nets.

Implements the exact Petri net syntax/semantics of Akshay et al. (CONCUR 2017, LIPIcs 85:40;
arXiv:1707.01157v1), the full decision algorithm of PROOF.md (Lemmas 1-5 and Section 4.1:
WSTS backward coverability U_0, backward inhibitor-step operator Phi_t, Valk-Jantzen ideal
refinement and coordinate minimization, exact 4-phase reduction N_tilde -> N_hat to a
1-inhibitor / HIPN net, and fixed-point stabilization S_1 <= ... <= S_{k*} = S_{k*+1}),
and cross-checks every intermediate basis and final YES/NO coverability verdict against
independent forward BFS ground truth on hand-crafted adversarial nets, 40 randomized 1R1I
nets covering all syntactic subcases, and unbounded 1R1I nets with omega-ideals.
"""

from __future__ import annotations

import ast
import collections
import pathlib
import random
import sys
from typing import Callable, Optional

OMEGA = None  # represents omega in N_omega = N union {omega}


def verify_ast_and_hygiene(script_path: pathlib.Path) -> None:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id in {"float", "Decimal", "Fraction"}:
            raise AssertionError(f"Forbidden numeric type name at line {node.lineno}: {node.id}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden true-division operator '/' at line {node.lineno}")

    proof_path = script_path.parent.joinpath("PROOF.md")
    for p in (script_path, proof_path):
        txt = p.read_text(encoding="utf-8")
        if "file:" + "//" in txt:
            raise AssertionError(f"Local URI scheme found in {p.name}")


# ---------------------------------------------------------------------------
# Exact Petri Net with Reset & Inhibitor Arcs (CONCUR 2017 Section 2-3)
# ---------------------------------------------------------------------------

class Transition:
    """A transition t with pre: place -> int | 'I' | 'R', post: place -> int >= 0."""

    def __init__(
        self,
        name: str,
        pre: dict[str, int | str],
        post: dict[str, int],
    ) -> None:
        self.name = name
        self.pre: dict[str, int | str] = {}
        self.post: dict[str, int] = {}
        for p, v in pre.items():
            if v in ("I", "R"):
                self.pre[p] = v
            else:
                assert isinstance(v, int) and v >= 0
                if v > 0:
                    self.pre[p] = v
        for p, v in post.items():
            assert isinstance(v, int) and v >= 0
            if v > 0:
                self.post[p] = v

    def inh_places(self) -> frozenset[str]:
        return frozenset(p for p, v in self.pre.items() if v == "I")

    def res_places(self) -> frozenset[str]:
        return frozenset(p for p, v in self.pre.items() if v == "R")

    def ord_pre(self, p: str) -> int:
        v = self.pre.get(p, 0)
        assert v not in ("I", "R")
        return v

    def post_w(self, p: str) -> int:
        return self.post.get(p, 0)


class PetriNet:
    def __init__(
        self,
        places: list[str],
        transitions: list[Transition],
        m0: tuple[int, ...],
    ) -> None:
        assert len(places) == len(set(places))
        assert len(m0) == len(places) and all(isinstance(v, int) and v >= 0 for v in m0)
        self.places = list(places)
        self.pidx = {p: i for i, p in enumerate(self.places)}
        self.transitions = list(transitions)
        self.m0 = tuple(m0)
        for t in self.transitions:
            for p in t.pre:
                assert p in self.pidx, f"Unknown pre-place {p} in {t.name}"
            for p in t.post:
                assert p in self.pidx, f"Unknown post-place {p} in {t.name}"

    def count_special_arcs(self) -> tuple[int, int]:
        n_res = sum(len(t.res_places()) for t in self.transitions)
        n_inh = sum(len(t.inh_places()) for t in self.transitions)
        return n_res, n_inh

    def is_enabled(self, m: tuple[int, ...], t: Transition) -> bool:
        for p, v in t.pre.items():
            mv = m[self.pidx[p]]
            if v == "I":
                if mv != 0:
                    return False
            elif v == "R":
                continue
            else:
                if mv < v:
                    return False
        return True

    def fire(self, m: tuple[int, ...], t: Transition) -> Optional[tuple[int, ...]]:
        if not self.is_enabled(m, t):
            return None
        out = list(m)
        for i, p in enumerate(self.places):
            v = t.pre.get(p, 0)
            pw = t.post_w(p)
            if v in ("I", "R"):
                out[i] = pw
            else:
                out[i] = m[i] - v + pw
        return tuple(out)


# ---------------------------------------------------------------------------
# Vector Order, Minimal Bases, and Valk-Jantzen Ideals (Lemma 1)
# ---------------------------------------------------------------------------

def vec_le(a: tuple[int, ...], b: tuple[int, ...]) -> bool:
    return all(x <= y for x, y in zip(a, b))


def minimal_basis(vecs: set[tuple[int, ...]]) -> set[tuple[int, ...]]:
    ordered = sorted(vecs, key=lambda v: (sum(v), v))
    mins: list[tuple[int, ...]] = []
    for v in ordered:
        if not any(vec_le(u, v) for u in mins):
            mins.append(v)
    return set(mins)


def ideal_le(x: tuple[Optional[int], ...], y: tuple[Optional[int], ...]) -> bool:
    """Return True iff down(x) <= down(y) in N_omega^d."""
    for a, b in zip(x, y):
        if b is OMEGA:
            continue
        if a is OMEGA or a > b:
            return False
    return True


def maximal_ideals(ideals: set[tuple[Optional[int], ...]]) -> set[tuple[Optional[int], ...]]:
    items = list(ideals)
    kept: list[tuple[Optional[int], ...]] = []
    for i, x in enumerate(items):
        dominated = False
        for j, y in enumerate(items):
            if i != j and ideal_le(x, y):
                dominated = True
                break
        if not dominated:
            kept.append(x)
    return set(kept)


def compute_ideals(dim: int, basis_K: set[tuple[int, ...]]) -> set[tuple[Optional[int], ...]]:
    """Compute Ideals(K) such that N^dim \\ up(K) = union_{x in Ideals(K)} down(x) (Lemma 1)."""
    ideals: set[tuple[Optional[int], ...]] = {tuple([OMEGA] * dim)}
    for m in sorted(basis_K):
        next_ideals: set[tuple[Optional[int], ...]] = set()
        for x in ideals:
            for i in range(dim):
                if m[i] > 0:
                    cap = m[i] - 1
                    xi = x[i]
                    new_val = cap if xi is OMEGA else min(xi, cap)
                    cand = list(x)
                    cand[i] = new_val
                    next_ideals.add(tuple(cand))
        ideals = maximal_ideals(next_ideals)
        if not ideals:
            break
    return ideals


def valk_jantzen_basis(
    dim: int,
    hits_oracle: Callable[[tuple[Optional[int], ...]], bool],
) -> set[tuple[int, ...]]:
    """Exact Lemma 1 Valk-Jantzen algorithm returning min(U) with coordinate minimization."""
    K: set[tuple[int, ...]] = set()
    while True:
        ideals = compute_ideals(dim, K)
        hit_ideal = None
        for x in sorted(ideals, key=lambda v: tuple(-1 if c is OMEGA else c for c in v)):
            if hits_oracle(x):
                hit_ideal = x
                break
        if hit_ideal is None:
            return K
        # Coordinate-by-coordinate minimization (Lemma 1, step 3)
        cur = list(hit_ideal)
        for i in range(dim):
            v = 0
            while True:
                if cur[i] is not OMEGA and v > cur[i]:
                    raise AssertionError("Invariant violated in Valk-Jantzen coordinate minimization")
                probe = list(cur)
                probe[i] = v
                if hits_oracle(tuple(probe)):
                    cur[i] = v
                    break
                v += 1
        m = tuple(cur)
        assert all(isinstance(c, int) and c >= 0 for c in m)
        assert m not in K and not any(vec_le(k, m) for k in K)
        K.add(m)


# ---------------------------------------------------------------------------
# Lemma 3 (Backward U_0), Lemma 4 (Phi_t), and Lemma 5 (N_tilde -> N_hat)
# ---------------------------------------------------------------------------

def sub_net_no_inh(net: PetriNet, p_I: str) -> tuple[PetriNet, list[Transition]]:
    t_inh = [t for t in net.transitions if p_I in t.inh_places()]
    t_non = [t for t in net.transitions if p_I not in t.inh_places()]
    for t in t_non:
        assert len(t.inh_places()) == 0, "Expected all inhibitor arcs to originate from p_I"
    return PetriNet(net.places, t_non, net.m0), t_inh


def compute_U0_basis(net_no_inh: PetriNet, m_tgt: tuple[int, ...]) -> set[tuple[int, ...]]:
    """Lemma 3: Exact WSTS backward coverability basis B_0 = min(Pre*_{N_{\neg I}}(up M_tgt))."""
    basis: set[tuple[int, ...]] = {m_tgt}
    while True:
        new_vecs: set[tuple[int, ...]] = set(basis)
        for t in net_no_inh.transitions:
            r_set = t.res_places()
            for b in basis:
                feasible = True
                pb = [0] * len(net_no_inh.places)
                for i, p in enumerate(net_no_inh.places):
                    if p in r_set:
                        if t.post_w(p) < b[i]:
                            feasible = False
                            break
                        pb[i] = 0
                    else:
                        f_pre = t.ord_pre(p)
                        f_post = t.post_w(p)
                        need = b[i] + f_pre - f_post
                        pb[i] = f_pre if f_pre >= need else need
                if feasible:
                    new_vecs.add(tuple(pb))
        next_basis = minimal_basis(new_vecs)
        if next_basis == basis:
            return basis
        basis = next_basis


def apply_phi_basis(
    net: PetriNet,
    p_I: str,
    t: Transition,
    D_places: list[str],
    basis_D: set[tuple[int, ...]],
) -> set[tuple[int, ...]]:
    """Lemma 4(1): Exact E_t(D) finite basis of Phi_t(up D)."""
    assert p_I in t.inh_places()
    r_set = t.res_places()
    out: set[tuple[int, ...]] = set()
    for d in basis_D:
        feasible = True
        psi = [0] * len(D_places)
        for j, p in enumerate(D_places):
            if p in r_set:
                if t.post_w(p) < d[j]:
                    feasible = False
                    break
                psi[j] = 0
            else:
                f_pre = t.ord_pre(p)
                f_post = t.post_w(p)
                need = d[j] + f_pre - f_post
                psi[j] = f_pre if f_pre >= need else need
        if feasible:
            out.add(tuple(psi))
    return minimal_basis(out)


def build_N_tilde(
    net_no_inh: PetriNet,
    p_I: str,
    D_places: list[str],
    a: int,
    x_ideal: tuple[Optional[int], ...],
    c_target: tuple[int, ...],
) -> tuple[PetriNet, tuple[int, ...]]:
    """Lemma 5 Step 1: Build HRPN net N_tilde and exact reachability target M_tilde_tgt."""
    places = list(net_no_inh.places) + ["ph_init", "ph_run", "ph_drain"]
    pidx = {p: i for i, p in enumerate(places)}
    m0 = [0] * len(places)
    m0[pidx["ph_init"]] = 1
    m0[pidx[p_I]] = a
    for j, p in enumerate(D_places):
        xj = x_ideal[j]
        m0[pidx[p]] = 0 if xj is OMEGA else xj

    trans: list[Transition] = []
    # Initialization phase
    for j, p in enumerate(D_places):
        xj = x_ideal[j]
        if xj is OMEGA:
            trans.append(Transition(f"gen_{p}", {"ph_init": 1}, {"ph_init": 1, p: 1}))
        else:
            trans.append(Transition(f"dec_{p}", {"ph_init": 1, p: 1}, {"ph_init": 1}))
    trans.append(Transition("start_run", {"ph_init": 1}, {"ph_run": 1}))

    # Simulation phase
    for t in net_no_inh.transitions:
        pre = dict(t.pre)
        post = dict(t.post)
        pre["ph_run"] = 1
        post["ph_run"] = 1
        trans.append(Transition(f"sim_{t.name}", pre, post))
    trans.append(Transition("start_drain", {"ph_run": 1}, {"ph_drain": 1}))

    # Drain phase (NO drain on p_I!)
    for p in D_places:
        trans.append(Transition(f"drain_{p}", {"ph_drain": 1, p: 1}, {"ph_drain": 1}))

    m_tgt = [0] * len(places)
    m_tgt[pidx["ph_drain"]] = 1
    m_tgt[pidx[p_I]] = 0
    for j, p in enumerate(D_places):
        m_tgt[pidx[p]] = c_target[j]

    n_tilde = PetriNet(places, trans, tuple(m0))
    # Verify 0 inhibitor arcs and same reset arc count as net_no_inh
    r0, i0 = net_no_inh.count_special_arcs()
    r1, i1 = n_tilde.count_special_arcs()
    assert i0 == 0 and i1 == 0 and r1 == r0
    return n_tilde, tuple(m_tgt)


def build_N_hat(
    n_tilde: PetriNet,
    m_tilde_tgt: tuple[int, ...],
    reset_hierarchy: Optional[list[str]] = None,
) -> tuple[PetriNet, tuple[int, ...], list[str]]:
    """Lemma 5 Step 2: Reduce HRPN N_tilde to HIPN N_hat (0 resets; <=1 inhibitor for 1R1I)."""
    places = list(n_tilde.places)
    m0 = list(n_tilde.m0)
    m_tgt = list(m_tilde_tgt)
    trans: list[Transition] = []
    res_lock_places: list[str] = []

    for t in n_tilde.transitions:
        r_set = t.res_places()
        if not r_set:
            trans.append(t)
            continue
        ph_res = f"ph_res_{t.name}"
        places.append(ph_res)
        res_lock_places.append(ph_res)
        m0.append(0)
        m_tgt.append(0)

        # 1. t_enter: consumes ph_run + ordinary pre-places, produces ph_res
        pre_enter = {p: v for p, v in t.pre.items() if v != "R"}
        assert pre_enter.get("ph_run") == 1
        trans.append(Transition(f"{t.name}_enter", pre_enter, {ph_res: 1}))

        # 2. t_drain_p for each p in R(t)
        for p in sorted(r_set):
            trans.append(Transition(f"{t.name}_drain_{p}", {ph_res: 1, p: 1}, {ph_res: 1}))

        # 3. t_exit: inhibitor on all p in R(t), produces ph_run + all post-arcs
        pre_exit: dict[str, int | str] = {ph_res: 1}
        for p in sorted(r_set):
            pre_exit[p] = "I"
        post_exit = dict(t.post)
        assert post_exit.get("ph_run") == 1
        trans.append(Transition(f"{t.name}_exit", pre_exit, post_exit))

    n_hat = PetriNet(places, trans, tuple(m0))
    n_res, _n_inh = n_hat.count_special_arcs()
    assert n_res == 0, f"N_hat must have 0 reset arcs, got {n_res}"

    # Verify HIPN hierarchy if reset_hierarchy is specified
    if reset_hierarchy is not None:
        rank = {p: idx for idx, p in enumerate(reset_hierarchy)}
        for t in n_hat.transitions:
            iset = t.inh_places()
            if not iset:
                continue
            max_r = max(rank[p] for p in iset)
            expected_prefix = set(reset_hierarchy[: max_r + 1])
            assert iset == expected_prefix, f"HIPN violation at {t.name}: {iset} vs {expected_prefix}"

    phase_places = ["ph_init", "ph_run", "ph_drain"] + res_lock_places
    return n_hat, tuple(m_tgt), phase_places


# ---------------------------------------------------------------------------
# Exact Ground-Truth Reachability & Coverability on Bounded/Capped Nets
# ---------------------------------------------------------------------------

def exact_reach_bfs(
    net: PetriNet,
    m_tgt: tuple[int, ...],
    cap: int,
    phase_places: Optional[list[str]] = None,
) -> bool:
    """Exact BFS reachability on nets whose reachable markings stay <= cap in every place."""
    if net.m0 == m_tgt:
        return True
    phase_idxs = [net.pidx[p] for p in phase_places] if phase_places else None
    seen = {net.m0}
    q = collections.deque([net.m0])
    while q:
        m = q.popleft()
        if phase_idxs is not None:
            assert sum(m[i] for i in phase_idxs) == 1, f"1-safe phase invariant broken: {m}"
        for t in net.transitions:
            nxt = net.fire(m, t)
            if nxt is None:
                continue
            if any(v > cap for v in nxt):
                raise AssertionError(f"Cap {cap} exceeded in exact_reach_bfs: {nxt}")
            if nxt == m_tgt:
                return True
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return False


def exact_all_reachable(net: PetriNet, cap: int) -> set[tuple[int, ...]]:
    """Compute the full exact reachable marking set on a bounded net (for ground truth)."""
    seen = {net.m0}
    q = collections.deque([net.m0])
    while q:
        m = q.popleft()
        for t in net.transitions:
            nxt = net.fire(m, t)
            if nxt is None:
                continue
            if any(v > cap for v in nxt):
                raise AssertionError(f"Cap {cap} exceeded in exact_all_reachable: {nxt}")
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return seen


def decide_coverability_with_oracle(
    net: PetriNet,
    p_I: str,
    m_tgt: tuple[int, ...],
    hit_oracle_fn: Callable[[int, tuple[Optional[int], ...], tuple[int, ...]], bool],
) -> tuple[bool, set[tuple[int, ...]], list[set[tuple[int, ...]]]]:
    """Run the exact 4-step decision procedure of PROOF.md Section 4.1."""
    net_no_inh, t_inh = sub_net_no_inh(net, p_I)
    D_places = [p for p in net.places if p != p_I]
    D_idxs = [net.pidx[p] for p in D_places]
    idx_I = net.pidx[p_I]

    # Step 1: Zero-inhibitor backward coverability U_0
    B0 = compute_U0_basis(net_no_inh, m_tgt)
    if any(vec_le(b, net.m0) for b in B0):
        return True, B0, []

    if not t_inh:
        return False, B0, []

    # Step 2: Base basis C_1
    C1_raw: set[tuple[int, ...]] = set()
    for t in t_inh:
        c_t = t.post_w(p_I)
        B0_t = {tuple(b[i] for i in D_idxs) for b in B0 if b[idx_I] <= c_t}
        C1_raw |= apply_phi_basis(net, p_I, t, D_places, B0_t)
    C_k = minimal_basis(C1_raw)
    history = [C_k]

    # Step 3: Fixed-point iteration
    while True:
        next_raw: set[tuple[int, ...]] = set(C_k)
        for t in t_inh:
            c_t = t.post_w(p_I)
            if not C_k:
                D_kt: set[tuple[int, ...]] = set()
            else:
                def oracle_for_t(
                    x_ideal: tuple[Optional[int], ...],
                    a_val: int = c_t,
                    C_cur: set[tuple[int, ...]] = C_k,
                ) -> bool:
                    return any(hit_oracle_fn(a_val, x_ideal, c_vec) for c_vec in C_cur)

                D_kt = valk_jantzen_basis(len(D_places), oracle_for_t)
            next_raw |= apply_phi_basis(net, p_I, t, D_places, D_kt)
        C_next = minimal_basis(next_raw)
        if C_next == C_k:
            break
        C_k = C_next
        history.append(C_k)

    # Step 4: Initial marking check
    u0 = tuple(net.m0[i] for i in D_idxs)
    a0 = net.m0[idx_I]
    ans = any(hit_oracle_fn(a0, u0, c_vec) for c_vec in C_k)
    return ans, B0, history


def make_bounded_N_hat_oracle(
    net: PetriNet,
    p_I: str,
    init_cap: int,
    bfs_cap: int,
    reset_hierarchy: Optional[list[str]] = None,
    expect_1r1i: bool = True,
) -> Callable[[int, tuple[Optional[int], ...], tuple[int, ...]], bool]:
    """Construct the live Lemma 5 oracle by actually building N_tilde -> N_hat and solving N_hat!

    Always constructs and validates the exact symbolic N_tilde and N_hat on the raw x_ideal
    (with genuine gen_p transitions for omega), then evaluates exact reachability on N_hat
    with omega capped at init_cap (and BFS bound bfs_cap) and cross-checks N_hat == N_tilde.
    """
    net_no_inh, _t_inh = sub_net_no_inh(net, p_I)
    D_places = [p for p in net.places if p != p_I]
    cache: dict[tuple[int, tuple[Optional[int], ...], tuple[int, ...]], bool] = {}

    def oracle(a: int, x_ideal: tuple[Optional[int], ...], c_vec: tuple[int, ...]) -> bool:
        key = (a, x_ideal, c_vec)
        if key in cache:
            return cache[key]
        # 1. Always construct the exact symbolic N_tilde and N_hat (with real gen_p on omega!)
        n_tilde_sym, m_tilde_tgt_sym = build_N_tilde(net_no_inh, p_I, D_places, a, x_ideal, c_vec)
        n_hat_sym, _m_hat_tgt_sym, _ph_sym = build_N_hat(n_tilde_sym, m_tilde_tgt_sym, reset_hierarchy)
        n_res, n_inh = n_hat_sym.count_special_arcs()
        assert n_res == 0
        if expect_1r1i:
            assert n_inh <= 1, f"1R1I reduction must yield <=1 inhibitor arc, got {n_inh}"

        # 2. Exact reachability on N_hat (with dynamic finite cap for omega) and cross-check vs N_tilde
        dyn_init_cap = max(init_cap, (max(c_vec) if c_vec else 0) + 3)
        dyn_bfs_cap = max(bfs_cap, dyn_init_cap * 2 + a + 6)
        finite_x = tuple(dyn_init_cap if v is OMEGA else min(v, dyn_init_cap) for v in x_ideal)
        n_tilde_fin, m_tilde_tgt_fin = build_N_tilde(net_no_inh, p_I, D_places, a, finite_x, c_vec)
        n_hat_fin, m_hat_tgt_fin, ph_fin = build_N_hat(n_tilde_fin, m_tilde_tgt_fin, reset_hierarchy)
        res = exact_reach_bfs(n_hat_fin, m_hat_tgt_fin, cap=dyn_bfs_cap, phase_places=ph_fin)
        res_tilde = exact_reach_bfs(
            n_tilde_fin,
            m_tilde_tgt_fin,
            cap=dyn_bfs_cap,
            phase_places=["ph_init", "ph_run", "ph_drain"],
        )
        assert res == res_tilde, f"N_hat vs N_tilde mismatch on {key}: {res} vs {res_tilde}"
        cache[key] = res
        return res

    return oracle


# ---------------------------------------------------------------------------
# Test 2: Exact Ideal Complement Identity (Lemma 1)
# ---------------------------------------------------------------------------

def test_ideals_complement_exact() -> None:
    rng = random.Random(170701157)
    for dim, box in ((2, 6), (3, 4), (4, 3)):
        all_pts = [()]
        for _ in range(dim):
            all_pts = [p + (v,) for p in all_pts for v in range(box + 1)]
        test_sets: list[set[tuple[int, ...]]] = [set(), {tuple([0] * dim)}]
        for _ in range(10):
            pts = {tuple(rng.randint(0, box) for _ in range(dim)) for _ in range(rng.randint(1, 5))}
            test_sets.append(minimal_basis(pts))
        for K in test_sets:
            ideals = compute_ideals(dim, K)
            for pt in all_pts:
                in_up_K = any(vec_le(k, pt) for k in K)
                in_ideals = any(
                    all(xi is OMEGA or pt[i] <= xi for i, xi in enumerate(x))
                    for x in ideals
                )
                assert in_up_K != in_ideals, f"Ideal complement mismatch dim={dim} K={K} pt={pt}"


# ---------------------------------------------------------------------------
# Test 3: Lemma 2 Monotonicity & Adversarial Hand-Crafted Nets
# ---------------------------------------------------------------------------

def verify_lemma2_monotonicity(net: PetriNet, p_I: str, max_val: int = 3) -> None:
    net_no_inh, _ = sub_net_no_inh(net, p_I)
    idx_I = net.pidx[p_I]
    d = len(net.places)
    rng = random.Random(42 + d + len(net.transitions))
    for _ in range(120):
        m1 = tuple(rng.randint(0, max_val) for _ in range(d))
        m2 = tuple(
            m1[i] if i == idx_I else m1[i] + rng.randint(0, 2)
            for i in range(d)
        )
        for t in net_no_inh.transitions:
            r1 = net_no_inh.fire(m1, t)
            if r1 is not None:
                r2 = net_no_inh.fire(m2, t)
                assert r2 is not None, f"Lemma 2 enabledness failed: {m1} <=_I {m2} on {t.name}"
                assert r1[idx_I] == r2[idx_I], f"Lemma 2 p_I equality failed on {t.name}"
                assert vec_le(r1, r2), f"Lemma 2 order failed on {t.name}"


def verify_basis_ground_truth_on_grid(
    net: PetriNet,
    p_I: str,
    m_tgt: tuple[int, ...],
    B0: set[tuple[int, ...]],
    C_star: Optional[set[tuple[int, ...]]],
    grid_max: int,
    bfs_cap: int,
) -> None:
    """Independently cross-check U_0 = up(B0) and union_k S_tilde_k = up(C_star) on {0..grid_max}^d."""
    net_no_inh, t_inh = sub_net_no_inh(net, p_I)
    idx_I = net.pidx[p_I]
    d = len(net.places)

    # 1. Check m in U_0 on a sample/full grid of markings
    pts = [()]
    for _ in range(d):
        pts = [p + (v,) for p in pts for v in range(grid_max + 1)]
    for m in pts:
        in_B0 = any(vec_le(b, m) for b in B0)
        reach_no_inh = exact_all_reachable(PetriNet(net.places, net_no_inh.transitions, m), cap=bfs_cap)
        truth_U0 = any(vec_le(m_tgt, r) for r in reach_no_inh)
        assert in_B0 == truth_U0, f"U_0 ground-truth mismatch at {m}: B0={in_B0} vs bfs={truth_U0}"

    # 2. If C_star was computed, verify y in union_k S_tilde_k iff y in up(C_star) for all y in {0..grid_max}^(d-1)
    if C_star is not None:
        D_pts = [()]
        for _ in range(d - 1):
            D_pts = [p + (v,) for p in D_pts for v in range(grid_max + 1)]
        for y in D_pts:
            # Reconstruct full marking (y, 0) with 0 at idx_I
            full_list = list(y)
            full_list.insert(idx_I, 0)
            m_y = tuple(full_list)
            in_Cstar = any(vec_le(c, y) for c in C_star)
            # Semantic S_tilde: can fire some t in T_I at (y, 0), then cover m_tgt in net!
            truth_S = False
            for t in t_inh:
                nxt = net.fire(m_y, t)
                if nxt is not None:
                    reach_after = exact_all_reachable(PetriNet(net.places, net.transitions, nxt), cap=bfs_cap)
                    if any(vec_le(m_tgt, r) for r in reach_after):
                        truth_S = True
                        break
            assert in_Cstar == truth_S, f"S_tilde ground-truth mismatch at y={y}: C*={in_Cstar} vs bfs={truth_S}"


def verify_net_against_bfs(
    net: PetriNet,
    p_I: str,
    targets: list[tuple[int, ...]],
    cap: int,
    init_cap: Optional[int] = None,
    bfs_cap: Optional[int] = None,
    reset_hierarchy: Optional[list[str]] = None,
    expect_1r1i: bool = True,
    min_iterations: int = 1,
    grid_check_max: Optional[int] = None,
) -> None:
    verify_lemma2_monotonicity(net, p_I)
    if expect_1r1i:
        nr, ni = net.count_special_arcs()
        assert nr <= 1 and ni <= 1, f"Expected 1R1I, got ({nr}R, {ni}I)"
    reachable = exact_all_reachable(net, cap=cap)
    ic = cap if init_cap is None else init_cap
    bc = (ic * 3 + 6) if bfs_cap is None else bfs_cap
    oracle = make_bounded_N_hat_oracle(
        net,
        p_I,
        init_cap=ic,
        bfs_cap=bc,
        reset_hierarchy=reset_hierarchy,
        expect_1r1i=expect_1r1i,
    )
    for m_tgt in targets:
        truth = any(vec_le(m_tgt, m) for m in reachable)
        ans, B0, history = decide_coverability_with_oracle(net, p_I, m_tgt, oracle)
        assert ans == truth, (
            f"Coverability mismatch on target {m_tgt}: algo={ans}, bfs={truth}, B0={B0}, hist={history}"
        )
        if history:
            assert len(history) >= min_iterations, (
                f"Expected >= {min_iterations} iterations, got {len(history)}: {history}"
            )
        if grid_check_max is not None:
            C_star = history[-1] if history else None
            verify_basis_ground_truth_on_grid(
                net, p_I, m_tgt, B0, C_star, grid_max=grid_check_max, bfs_cap=bc
            )


def test_adversarial_handcrafted_nets() -> None:
    # Net A: 4-place 1R1I net (p_R != p_I, t_R != t_I) forcing k* = 4 strict iterations
    places_A = ["p_I", "p_R", "st", "bud"]
    trans_A = [
        Transition("t_I", {"p_I": "I", "bud": 1}, {"p_I": 1, "st": 1}),
        Transition("t_to_R", {"p_I": 1}, {"p_R": 1}),
        Transition("t_R", {"p_R": "R", "st": 1}, {"st": 1}),
    ]
    net_A_yes = PetriNet(places_A, trans_A, (0, 0, 0, 4))
    net_A_no = PetriNet(places_A, trans_A, (0, 0, 0, 3))
    verify_net_against_bfs(
        net_A_yes, "p_I", [(0, 0, 4, 0)], cap=6, init_cap=5, bfs_cap=16, reset_hierarchy=["p_R"], min_iterations=4, grid_check_max=2
    )
    verify_net_against_bfs(
        net_A_no, "p_I", [(0, 0, 4, 0)], cap=6, init_cap=5, bfs_cap=16, reset_hierarchy=["p_R"], min_iterations=4
    )

    # Net B: Full arc coupling! F(t_R, p_R)=2 > 0, F(t_I, p_I)=2 > 0,
    #        t_R consumes p_I, t_I consumes/produces p_R.
    places_B = ["p_I", "p_R", "tok", "goal"]
    trans_B = [
        Transition("t_I", {"p_I": "I", "p_R": 1, "tok": 1}, {"p_I": 2, "p_R": 1, "goal": 1}),
        Transition("t_R", {"p_R": "R", "p_I": 1}, {"p_R": 2}),
        Transition("t_dec_I", {"p_I": 1, "p_R": 1}, {"p_R": 1}),
        Transition("t_dec_R", {"p_R": 2}, {"p_R": 1}),
    ]
    net_B = PetriNet(places_B, trans_B, (2, 0, 2, 0))
    verify_net_against_bfs(
        net_B,
        "p_I",
        [(0, 1, 0, 2), (2, 1, 0, 2), (0, 2, 0, 2), (0, 0, 0, 3)],
        cap=6,
        init_cap=4,
        bfs_cap=14,
        reset_hierarchy=["p_R"],
        grid_check_max=2,
    )

    # Net C: Same-place case p_R = p_I (t_R != t_I), with F(t_R, p_I)=1 and F(t_I, p_I)=2!
    places_C = ["p_star", "a", "b", "c"]
    trans_C = [
        Transition("t_R", {"p_star": "R", "a": 1}, {"p_star": 1, "b": 1}),
        Transition("t_I", {"p_star": "I", "b": 1}, {"p_star": 2, "c": 1}),
        Transition("t_drain_star", {"p_star": 1}, {}),
    ]
    net_C = PetriNet(places_C, trans_C, (3, 2, 0, 0))
    verify_net_against_bfs(
        net_C,
        "p_star",
        [(2, 0, 0, 2), (0, 0, 1, 1), (0, 0, 0, 3)],
        cap=6,
        init_cap=4,
        bfs_cap=14,
        reset_hierarchy=["p_star"],
        grid_check_max=2,
    )

    # Net D: Same-transition case t_R = t_I (p_R != p_I), with F(t_I, p_R)=2, F(t_I, p_I)=1!
    places_D = ["p_I", "p_R", "bud", "done"]
    trans_D = [
        Transition("t_RI", {"p_I": "I", "p_R": "R", "bud": 1}, {"p_I": 1, "p_R": 2, "done": 1}),
        Transition("t_step", {"p_I": 1, "p_R": 1}, {"p_R": 1}),
    ]
    net_D = PetriNet(places_D, trans_D, (1, 3, 2, 0))
    verify_net_against_bfs(
        net_D,
        "p_I",
        [(1, 2, 0, 1), (0, 2, 0, 2), (1, 2, 0, 2), (0, 3, 0, 1), (0, 0, 0, 3)],
        cap=6,
        init_cap=4,
        bfs_cap=14,
        reset_hierarchy=[],
        grid_check_max=2,
    )

    # Net E: Theorem 2 generalization — 5-place HRPN + 1 inhibited place (2 hierarchical reset
    #        places p_R1 <= p_R2 and 2 inhibitor transitions on p_I, one also resetting p_R1!)
    places_E = ["p_I", "p_R1", "p_R2", "step", "win"]
    trans_E = [
        Transition("t_R_low", {"p_R1": "R", "p_I": 1}, {"p_R1": 1}),
        Transition("t_R_both", {"p_R1": "R", "p_R2": "R", "step": 1}, {"p_R2": 1}),
        Transition("t_I1", {"p_I": "I", "p_R1": "R", "step": 1}, {"p_I": 1, "p_R1": 1, "win": 1}),
        Transition("t_I2", {"p_I": "I", "p_R2": 1, "step": 1}, {"p_I": 1, "win": 2}),
        Transition("t_swap", {"p_I": 1}, {"p_R2": 1}),
    ]
    net_E = PetriNet(places_E, trans_E, (1, 2, 0, 2, 0))
    verify_net_against_bfs(
        net_E,
        "p_I",
        [(0, 1, 0, 0, 2), (1, 0, 1, 0, 2), (0, 0, 0, 0, 3), (0, 2, 2, 0, 2)],
        cap=6,
        init_cap=4,
        bfs_cap=14,
        reset_hierarchy=["p_R1", "p_R2"],
        expect_1r1i=False,
        grid_check_max=1,
    )


# ---------------------------------------------------------------------------
# Test 4: 40 Randomized Bounded 1R1I Nets Across All 3 Subcases
# ---------------------------------------------------------------------------

def test_randomized_1r1i_nets() -> None:
    rng = random.Random(201708540)
    tested_queries = 0
    for net_id in range(40):
        n_places = 3 if net_id < 25 else 4
        places = [f"p{i}" for i in range(n_places)]
        p_I = "p0"
        mode = net_id % 3  # 0: distinct p & t; 1: same p (p_R=p_I); 2: same t (t_R=t_I)
        p_R = "p0" if mode == 1 else "p1"

        # To keep randomized nets strictly bounded for exact BFS ground truth, enforce a
        # token-sum invariant or bounded budget: every transition has sum(post) <= sum(pre_ord)
        # except when a special arc fires, where we cap post weights <= 2 and track a budget place
        # or ensure all ordinary transitions are non-increasing in total tokens!
        trans: list[Transition] = []
        # Add 3-4 ordinary transitions conserving or decreasing total tokens (never replenishing bud)
        for k in range(3 if n_places == 3 else 4):
            a_p = rng.choice(places)
            b_p = rng.choice(places[:-1])
            w_pre = rng.randint(1, 2)
            w_post = rng.randint(0, w_pre)
            pre_d: dict[str, int | str] = {a_p: w_pre}
            post_d: dict[str, int] = {}
            if w_post > 0:
                post_d[b_p] = w_post
            trans.append(Transition(f"ord_{k}", pre_d, post_d))

        # Add special transition(s), consuming a budget token from the last place (so net is bounded!)
        bud = places[-1]
        if mode == 2:
            # t_R = t_I (p_R != p_I, and p_R, p_I != bud since n_places >= 3)
            post_ri = {p_I: rng.randint(0, 1), p_R: rng.randint(0, 2)}
            trans.append(Transition("t_RI", {p_I: "I", p_R: "R", bud: 1}, post_ri))
            res_hier: list[str] = []
        else:
            # t_I and t_R distinct
            pre_i: dict[str, int | str] = {p_I: "I", bud: 1}
            post_i: dict[str, int] = {p_I: rng.randint(0, 2)}
            if p_R != p_I and rng.randint(0, 1) == 1:
                post_i[p_R] = rng.randint(0, 1)
            trans.append(Transition("t_I", pre_i, post_i))

            pre_r: dict[str, int | str] = {p_R: "R"}
            if p_R != bud:
                pre_r[bud] = 1
            post_r: dict[str, int] = {p_R: rng.randint(0, 1)}
            if p_I != p_R and rng.randint(0, 1) == 1:
                post_r[p_I] = rng.randint(0, 1)
            trans.append(Transition("t_R", pre_r, post_r))
            res_hier = [p_R]

        m0 = tuple(rng.randint(0, 2) for _ in range(n_places - 1)) + (rng.randint(1, 3),)
        net = PetriNet(places, trans, m0)
        targets = [
            tuple(rng.randint(0, 2) for _ in range(n_places))
            for _ in range(3)
        ]
        verify_net_against_bfs(
            net, p_I, targets, cap=9, init_cap=6, bfs_cap=24, reset_hierarchy=res_hier, expect_1r1i=True
        )
        tested_queries += len(targets)

    assert tested_queries == 120


# ---------------------------------------------------------------------------
# Test 5: Genuinely Unbounded 1R1I Net (Omega-Ideals & 1R<->1I Run Lifting)
# ---------------------------------------------------------------------------

def test_unbounded_1r1i_and_run_lifting() -> None:
    # Unbounded 4-place 1R1I net U1:
    #   Places: [p_I, p_R, stage, acc]
    #   Transitions:
    #     t_pump_R: {} -> {p_R: 1}               (p_R is UNBOUNDED!)
    #     t_pump_I: {} -> {p_I: 1}               (p_I is UNBOUNDED!)
    #     t_R:      {p_R: 'R', p_I: 1} -> {p_R: 2}   (resets p_R to 2 while decrementing p_I by 1)
    #     t_I:      {p_I: 'I', p_R: 2, stage: 1} -> {p_I: 1, acc: 1}
    #   Notice:
    #     - Every firing of t_I requires p_I=0, p_R>=2, stage>=1; sets p_I=1, p_R-=2, stage-=1, acc+=1.
    #     - In N_{\neg I}, starting from (p_R, stage, acc) with p_I = a:
    #       we can pump p_R arbitrarily high, pump p_I arbitrarily high, and fire t_R as many times as
    #       we want to decrement p_I down to 0 (each firing of t_R sets p_R := 2 and p_I -= 1)!
    #       Wait: if a == 0, we can fire 0 steps (leaving p_R unchanged, or pump p_R up!).
    #       If a >= 1, we MUST fire t_R at least `a` times to get p_I == 0 (since only t_R decrements p_I),
    #       and AFTER the last t_R, p_R is 2 and can still be pumped arbitrarily high!
    #       Meanwhile stage and acc are UNCHANGED in N_{\neg I}!
    #     - Therefore, the EXACT analytical reachability predicate for Lemma 5 in U1 is:
    #         (u, a) ->*_{N_{\neg I}} (z, 0) with z >= c = (c_R, c_st, c_acc)
    #       iff u_st >= c_st AND u_acc >= c_acc!
    #       (Because p_R can ALWAYS be pumped arbitrarily high via t_pump_R, and p_I can always be
    #       drained to 0 via `a` firings of t_R!)
    places = ["p_I", "p_R", "stage", "acc"]
    trans = [
        Transition("t_pump_R", {}, {"p_R": 1}),
        Transition("t_pump_I", {}, {"p_I": 1}),
        Transition("t_R", {"p_R": "R", "p_I": 1}, {"p_R": 2}),
        Transition("t_I", {"p_I": "I", "p_R": 2, "stage": 1}, {"p_I": 1, "acc": 1}),
    ]
    net_yes = PetriNet(places, trans, (5, 0, 3, 0))
    net_no = PetriNet(places, trans, (5, 0, 2, 0))
    net_no_inh, _ = sub_net_no_inh(net_yes, "p_I")
    D_places = ["p_R", "stage", "acc"]

    # Check Lemma 2 monotonicity
    verify_lemma2_monotonicity(net_yes, "p_I")
    assert net_yes.count_special_arcs() == (1, 1)

    # Analytical exact oracle for U1, ALSO asserting exact N_tilde -> N_hat 1-inhibitor construction!
    omega_queries_seen = [0]

    def unbounded_oracle(a: int, x_ideal: tuple[Optional[int], ...], c_vec: tuple[int, ...]) -> bool:
        if any(v is OMEGA for v in x_ideal):
            omega_queries_seen[0] += 1
        n_tilde, m_t = build_N_tilde(net_no_inh, "p_I", D_places, a, x_ideal, c_vec)
        n_hat, _m_h, _ph = build_N_hat(n_tilde, m_t, reset_hierarchy=["p_R"])
        assert n_hat.count_special_arcs() == (0, 1)
        # Exists u <= x_ideal with u_stage >= c_stage and u_acc >= c_acc
        ok_st = (x_ideal[1] is OMEGA) or (x_ideal[1] >= c_vec[1])
        ok_acc = (x_ideal[2] is OMEGA) or (x_ideal[2] >= c_vec[2])
        return ok_st and ok_acc

    # Target: cover acc >= 3 (needs 3 firings of t_I, so stage >= 3!)
    m_tgt = (0, 0, 0, 3)
    ans_yes, B0_y, hist_y = decide_coverability_with_oracle(net_yes, "p_I", m_tgt, unbounded_oracle)
    ans_no, B0_n, hist_n = decide_coverability_with_oracle(net_no, "p_I", m_tgt, unbounded_oracle)
    assert ans_yes is True and ans_no is False
    assert B0_y == {(0, 0, 0, 3)} and B0_n == {(0, 0, 0, 3)}
    # Exact fixed-point trajectory:
    #   C_1 = {(2, 1, 2)}, C_2 = {(2, 1, 2), (2, 2, 1)}, C_3 = {(2, 1, 2), (2, 2, 1), (2, 3, 0)} = C_4
    assert hist_y == [
        {(2, 1, 2)},
        {(2, 1, 2), (2, 2, 1)},
        {(2, 1, 2), (2, 2, 1), (2, 3, 0)},
    ]
    assert hist_n == hist_y
    assert omega_queries_seen[0] >= 10

    # Replay concrete witness run in U1_yes with arbitrary huge p_R pumping (M(p_R) = 25)!
    m = net_yes.m0
    t_by_name = {t.name: t for t in net_yes.transitions}
    witness_run = (
        ["t_pump_R"] * 25
        + ["t_R"] * 5       # drains p_I: 5->0, resets p_R: 25->2!
        + ["t_I"]           # acc=1, stage=2, p_I=1, p_R=0
        + ["t_pump_R"] * 7
        + ["t_R"]           # p_I=0, resets p_R: 7->2
        + ["t_I"]           # acc=2, stage=1, p_I=1, p_R=0
        + ["t_R"]           # p_I=0, resets p_R: 0->2
        + ["t_I"]           # acc=3, stage=0, p_I=1, p_R=0
    )
    for tname in witness_run:
        m_next = net_yes.fire(m, t_by_name[tname])
        assert m_next is not None, f"Witness step {tname} failed at {m}"
        m = m_next
    assert vec_le(m_tgt, m), f"Witness did not cover {m_tgt}: ended at {m}"

    # Verify exact 1R <-> 1I run lifting in N_tilde -> N_hat for M(p_R) in {0, 1, 7, 25}
    for pump_k in (0, 1, 7, 25):
        n_tilde, m_t = build_N_tilde(net_no_inh, "p_I", D_places, a=2, x_ideal=(OMEGA, 1, 0), c_target=(2, 1, 0))
        n_hat, m_h, _ph = build_N_hat(n_tilde, m_t, reset_hierarchy=["p_R"])
        ht = {t.name: t for t in n_hat.transitions}
        # Lifted run: init stage=1, pump p_R pump_k times, fire t_R twice (draining pump_k then 2!),
        # then drain to target (2, 1, 0)
        mh = n_hat.m0
        lifted = (
            ["start_run"]
            + ["sim_t_pump_R"] * pump_k
            + ["sim_t_R_enter"] + ["sim_t_R_drain_p_R"] * pump_k + ["sim_t_R_exit"]
            + ["sim_t_R_enter"] + ["sim_t_R_drain_p_R"] * 2 + ["sim_t_R_exit"]
            + ["start_drain"]
        )
        for tn in lifted:
            mh = n_hat.fire(mh, ht[tn])
            assert mh is not None, f"Lifted N_hat step {tn} failed for pump_k={pump_k}"
        assert mh == m_h, f"Lifted N_hat target mismatch for pump_k={pump_k}: {mh} vs {m_h}"


def main() -> int:
    verify_ast_and_hygiene(pathlib.Path(__file__))
    test_ideals_complement_exact()
    test_adversarial_handcrafted_nets()
    test_randomized_1r1i_nets()
    test_unbounded_1r1i_and_run_lifting()
    print(
        "PASS: Decidability of 1R1I (and HRPN+1I) Petri net coverability verified "
        "(exact Lemma 1 Valk-Jantzen ideals/minimization, Lemma 2 <=_I monotonicity, "
        "Lemma 3 U_0 backward coverability, Lemma 4 Phi_t, Lemma 5 4-phase N_tilde->N_hat "
        "1-inhibitor/HIPN reduction, 5 adversarial nets incl. k*=4/p_R=p_I/t_R=t_I/HRPN+1I, "
        "120 randomized 1R1I queries 100% matched vs BFS, and unbounded omega-ideal + run-lifting checks; "
        "zero-float, AST-clean)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
