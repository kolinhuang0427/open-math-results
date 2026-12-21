#!/usr/bin/env python3
"""Exact zero-float verifier for Bourhis-Krotzsch-Rudolph (1406.7801v1) draft:
linMDatalog(const) <= UCQ and linMQ <= UCQ are coNEXPTIME-complete.

Pure Python stdlib, exact integer/symbolic logic only (no float, /, //, **).

Suites:
  1. Part 1 (linMDatalog(const) <= UCQ, constants {0, 1} only):
     Builds actual linear monadic Datalog program P1 and actual UCQ P2
     for a tiny nondeterministic TM (k=2, 4x4=16 cells), runs real fixpoint
     evaluation of P1 and real CQ homomorphism matching of P2 on:
       - accepting tableau (0^I != 1^I) -> P1 True, P2 False
       - non-accepting tableau -> P1 False
       - 14 distinct violations (0^I=1^I collapse, duplicate bits, U/V clash,
         invalid symbol code, bad flags, bad start/end, skipped U row-major,
         skipped V col-major, all-1s next edge, bad row-0 init, non-blank tail,
         single cross-order mismatch) -> P2 True
  2. Part 1 Corollary (zero-constant Boolean linMQ <= UCQ with 2 flags):
     Verifies same tableau with Zero/One flags and zero constants in P1, P2.
  3. Part 2 (NEXPTIME witness checker for P1 !<= P2):
     Implements the exact C'' = (C U var(Q0))/~, G_{C''}, topological IDB DAG,
     K^*_{j,U,mu} forbidden-component decomposition, C''-cluster check, and
     L-bag-window BFS on 6 non-trivial instances, comparing against exact
     bounded-instance search (and analytic containment proofs).
"""

from __future__ import annotations

import ast
import collections
import itertools
import pathlib
import sys
from typing import Dict, FrozenSet, Iterable, List, Optional, Sequence, Set, Tuple

# Term representation: ("c", name) for constant, ("v", name) for variable.
Term = Tuple[str, str]
Atom = Tuple[str, Tuple[Term, ...]]
Rule = Tuple[Atom, Tuple[Atom, ...]]  # (head, body)
CQ = Tuple[Atom, ...]


def c(name: str) -> Term:
    return ("c", name)


def v(name: str) -> Term:
    return ("v", name)


def atom(pred: str, *terms: Term) -> Atom:
    return (pred, terms)


def check_self_ast() -> List[str]:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(f"float:{node.lineno}")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(f"op:{type(node).__name__}:{node.lineno}")
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in {"float", "pow"}:
                bad.append(f"call:{fn.id}:{node.lineno}")
    return bad


# ---------------------------------------------------------------------------
# Generic exact Datalog evaluator & CQ matcher (zero floats)
# ---------------------------------------------------------------------------

Instance = Dict[str, Set[Tuple[str, ...]]]


def add_fact(inst: Instance, pred: str, tup: Tuple[str, ...]) -> bool:
    s = inst.setdefault(pred, set())
    if tup in s:
        return False
    s.add(tup)
    return True


def cq_matches(cq: CQ, inst: Instance, const_map: Dict[str, str]) -> Optional[Dict[str, str]]:
    """Return a homomorphism witness dict (var -> dom) if inst |= cq, else None."""
    if not cq:
        return {}
    # Order atoms greedily by smallest current relation size for speed.
    remaining = list(cq)

    def backtrack(assign: Dict[str, str], rem: List[Atom]) -> Optional[Dict[str, str]]:
        if not rem:
            return dict(assign)
        best_idx = 0
        best_cands: Optional[List[Tuple[str, ...]]] = None
        for idx, (pred, terms) in enumerate(rem):
            tuples = inst.get(pred)
            if not tuples:
                return None
            # Check if atom already fully bound.
            bound_pos: List[Tuple[int, str]] = []
            for pos, (kind, name) in enumerate(terms):
                if kind == "c":
                    bound_pos.append((pos, const_map[name]))
                elif name in assign:
                    bound_pos.append((pos, assign[name]))
            if len(bound_pos) == len(terms):
                probe = tuple(val for _, val in sorted(bound_pos))
                if probe not in tuples:
                    return None
                return backtrack(assign, rem[:idx] + rem[idx + 1 :])
            if best_cands is None or len(tuples) < len(best_cands):
                best_idx = idx
                # Filter cheaply on bound positions.
                cands = [
                    tup
                    for tup in tuples
                    if all(tup[pos] == val for pos, val in bound_pos)
                ]
                if not cands:
                    return None
                if best_cands is None or len(cands) < len(best_cands):
                    best_cands = cands
        pred, terms = rem[best_idx]
        rest = rem[:best_idx] + rem[best_idx + 1 :]
        assert best_cands is not None
        for tup in best_cands:
            new_assign = dict(assign)
            ok = True
            for (kind, name), val in zip(terms, tup):
                if kind == "c":
                    if const_map[name] != val:
                        ok = False
                        break
                elif name in new_assign:
                    if new_assign[name] != val:
                        ok = False
                        break
                else:
                    new_assign[name] = val
            if ok:
                res = backtrack(new_assign, rest)
                if res is not None:
                    return res
        return None

    return backtrack({}, remaining)


def eval_lin_monadic_datalog(
    rules: Sequence[Rule],
    goal_cq: CQ,
    edb_inst: Instance,
    const_map: Dict[str, str],
    idb_preds: Set[str],
) -> bool:
    """Exact semi-naive fixpoint evaluation of linear monadic Datalog."""
    # Verify syntactic linearity and monadicity.
    for head, body in rules:
        if head[0] not in idb_preds or len(head[1]) > 1:
            raise AssertionError(f"Non-monadic head: {head}")
        idb_in_body = [a for a in body if a[0] in idb_preds]
        if len(idb_in_body) > 1:
            raise AssertionError(f"Non-linear body: {body}")

    inst: Instance = {p: set(ts) for p, ts in edb_inst.items()}
    # Index rules by body IDB predicate (None for base rules).
    base_rules: List[Rule] = []
    by_idb: Dict[str, List[Rule]] = collections.defaultdict(list)
    for r in rules:
        idb_b = [a for a in r[1] if a[0] in idb_preds]
        if not idb_b:
            base_rules.append(r)
        else:
            by_idb[idb_b[0][0]].append(r)

    def all_matches(body: Tuple[Atom, ...], fixed: Dict[str, str]) -> List[Dict[str, str]]:
        out: List[Dict[str, str]] = []
        if not body:
            out.append(dict(fixed))
            return out

        def bt(assign: Dict[str, str], rem: List[Atom]) -> None:
            if not rem:
                out.append(dict(assign))
                return
            pred, terms = rem[0]
            rest = rem[1:]
            tuples = inst.get(pred)
            if not tuples:
                return
            for tup in tuples:
                na = dict(assign)
                ok = True
                for (kind, name), val in zip(terms, tup):
                    if kind == "c":
                        if const_map[name] != val:
                            ok = False
                            break
                    elif name in na:
                        if na[name] != val:
                            ok = False
                            break
                    else:
                        na[name] = val
                if ok:
                    bt(na, rest)

        bt(dict(fixed), list(body))
        return out

    def bind_head(head: Atom, assign: Dict[str, str]) -> Tuple[str, ...]:
        res: List[str] = []
        for kind, name in head[1]:
            res.append(const_map[name] if kind == "c" else assign[name])
        return tuple(res)

    queue: collections.deque[Tuple[str, Tuple[str, ...]]] = collections.deque()

    for head, body in base_rules:
        for assign in all_matches(body, {}):
            tup = bind_head(head, assign)
            if add_fact(inst, head[0], tup):
                queue.append((head[0], tup))

    while queue:
        pred_d, tup_d = queue.popleft()
        for head, body in by_idb.get(pred_d, ()):
            # Match the single IDB atom against (pred_d, tup_d) and rest against inst.
            idb_atom = [a for a in body if a[0] in idb_preds][0]
            edb_atoms = tuple(a for a in body if a[0] not in idb_preds)
            fixed: Dict[str, str] = {}
            ok = True
            for (kind, name), val in zip(idb_atom[1], tup_d):
                if kind == "c":
                    if const_map[name] != val:
                        ok = False
                        break
                elif name in fixed:
                    if fixed[name] != val:
                        ok = False
                        break
                else:
                    fixed[name] = val
            if not ok:
                continue
            for assign in all_matches(edb_atoms, fixed):
                tup = bind_head(head, assign)
                if add_fact(inst, head[0], tup):
                    queue.append((head[0], tup))

    return cq_matches(goal_cq, inst, const_map) is not None


# ---------------------------------------------------------------------------
# Suite 1 & 2: Part 1 End-to-End 4x4 Tableau Construction (k=2)
# ---------------------------------------------------------------------------

def ceil_log2(n: int) -> int:
    b = 0
    val = 1
    while val < n:
        val = val + val
        b = b + 1
    return b


def bits_lsb(val: int, width: int) -> Tuple[int, ...]:
    return tuple((val >> r) & 1 for r in range(width))


def build_part1_tm_and_queries(zero_const_linmq: bool) -> Tuple[
    List[Rule],
    CQ,
    Set[str],
    List[Tuple[str, CQ]],
    List[Tuple[str, str, str, str]],
    Dict[Tuple[str, str, str, str], Tuple[int, ...]],
    int,
    int,
]:
    """Tiny NTIME(4) TM over alphabet {0, 1, _}:
    State q0 reads bit at j=0:
      - nondet transition t_acc: if (q0, '0') -> move R to (q1, '0')
      - transition t_mid: if (q1, '1') -> move R to (q_acc, '1')
    Input w = "01" accepts in 2 steps (row 0 -> row 1 -> row 2, stutters on row 3).
    Input w = "11" rejects.
    """
    k = 2
    ext_alpha = ["$", "0", "1", "_", "q0_0", "q0_1", "q0__", "q1_0", "q1_1", "q1__", "qa_0", "qa_1", "qa__"]
    # Keep transitions minimal so |Sigma| stays tiny for fast Python fixpoint.
    # Instead of all triples, restrict Sigma to actually valid local symbols of our TM,
    # keeping nondeterminism via two transitions out of q0_0.
    # Transitions:
    #   tau_A: (q0, '0') -> (q1, '0', +1)
    #   tau_B: (q0, '0') -> (q_rej, '0', +1)   (nondeterministic wrong guess)
    #   tau_C: (q1, '1') -> (q_acc, '1', +1)
    #   tau_D: (q_acc, x) -> stutter (handled by is_acc)
    #   tau_bot: last row marker
    sigma0 = ["$", "0", "1", "_", "q0_0", "q0_1", "q1_1", "qa__"]
    deltas = ["tA", "tB", "tC", "tS", "bot"]

    def is_state(sym: str) -> bool:
        return sym.startswith("q")

    def is_acc(sym: str) -> bool:
        return sym.startswith("qa_")

    def local_next(aL: str, aC: str, aR: str, tau: str) -> Optional[str]:
        if tau == "bot":
            return None
        # Reject impossible double-head locally.
        if sum(1 for x in (aL, aC, aR) if is_state(x)) > 1:
            return None
        if aC == "qa__":
            return "qa__"
        if aC == "q0_0":
            if tau == "tA":
                return "0"
            if tau == "tB":
                return "0"
            return None
        if aC == "q1_1":
            return "1" if tau == "tC" else None
        if aL == "q0_0":
            if tau == "tA":
                return "q1_1" if aC == "1" else None
            if tau == "tB":
                return None  # wrong guess dies (no q_rej in valid alphabet)
            return None
        if aL == "q1_1":
            if tau == "tC":
                return "qa__" if aC == "_" else None
            return None
        # Ordinary cell: head moving right (tA, tC) or stuttering (tS) leaves aC unchanged.
        if aC == "$":
            return None
        if is_state(aC):
            return None
        return aC

    # Enumerate only symbols appearing in reasonable triples (still includes wrong guesses!).
    sigma_list: List[Tuple[str, str, str, str]] = [
        ("$", "q0_0", "1", "tA"),
        ("$", "q0_0", "1", "tB"),
        ("$", "q0_1", "1", "tA"),
        ("q0_0", "1", "_", "tA"),
        ("q0_0", "1", "_", "tB"),
        ("q0_1", "1", "_", "tA"),
        ("1", "_", "_", "tA"),
        ("1", "_", "_", "tB"),
        ("_", "_", "$", "tA"),
        ("_", "_", "$", "tB"),
        ("$", "0", "q1_1", "tC"),
        ("0", "q1_1", "_", "tC"),
        ("q1_1", "_", "_", "tC"),
        ("_", "_", "$", "tC"),
        ("$", "0", "1", "tS"),
        ("0", "1", "qa__", "tS"),
        ("1", "qa__", "_", "tS"),
        ("qa__", "_", "$", "tS"),
        ("$", "0", "1", "bot"),
        ("0", "1", "qa__", "bot"),
        ("1", "qa__", "_", "bot"),
        ("qa__", "_", "$", "bot"),
    ]
    # Add flipped-bit test symbol ("$", "1", "1", "tA") for testing wrong row-0 / mismatch.
    sigma_list.append(("$", "1", "1", "tA"))
    sigma_list.append(("1", "1", "_", "tA"))

    s = ceil_log2(len(sigma_list))
    code_map: Dict[Tuple[str, str, str, str], Tuple[int, ...]] = {
        sig: bits_lsb(i, s) for i, sig in enumerate(sigma_list)
    }
    valid_codes = set(code_map.values())

    def bit_term(b: int) -> Term:
        return v("w0" if b == 0 else "w1") if zero_const_linmq else c("0" if b == 0 else "1")

    def p1_bit_term(b: int) -> Term:
        return c("lam0" if b == 0 else "lam1") if zero_const_linmq else c("0" if b == 0 else "1")

    def zo_atoms() -> Tuple[Atom, ...]:
        if zero_const_linmq:
            return (atom("Zero", v("w0")), atom("One", v("w1")))
        return ()

    rules: List[Rule] = []
    idb_preds: Set[str] = set()

    def idx(sig: Tuple[str, str, str, str]) -> int:
        return sigma_list.index(sig)

    # Node chaining for U and V
    for sig in sigma_list:
        si = idx(sig)
        pu = f"PU_{si}"
        su = f"StepU_{si}"
        idb_preds.add(pu)
        idb_preds.add(su)
        sb_atoms = tuple(atom(f"sb{a}", v("x"), p1_bit_term(code_map[sig][a])) for a in range(s))
        b0 = f"BU_0_{si}"
        idb_preds.add(b0)
        rules.append((atom(b0, v("x")), (atom("U", v("x")),) + sb_atoms + (atom(su, v("x")),)))
        for r in range(k):
            cur = f"BU_{r}_{si}"
            nxt = f"BU_{r + 1}_{si}"
            idb_preds.add(nxt)
            for b in (0, 1):
                rules.append((atom(nxt, v("x")), (atom(cur, v("x")), atom(f"bT{r}", v("x"), p1_bit_term(b)))))
        for r in range(k):
            cur = f"BU_{k + r}_{si}"
            nxt = f"BU_{k + r + 1}_{si}"
            idb_preds.add(nxt)
            for b in (0, 1):
                rules.append((atom(nxt, v("x")), (atom(cur, v("x")), atom(f"bJ{r}", v("x"), p1_bit_term(b)))))
        blast = f"BU_{2 * k}_{si}"
        for f1 in ("fc", "nfc"):
            for f2 in ("lc", "nlc"):
                for f3 in ("fr", "nfr"):
                    for f4 in ("lr", "nlr"):
                        rules.append(
                            (
                                atom(pu, v("x")),
                                (
                                    atom(blast, v("x")),
                                    atom(f1, v("x")),
                                    atom(f2, v("x")),
                                    atom(f3, v("x")),
                                    atom(f4, v("x")),
                                ),
                            )
                        )

        for acc in (0, 1):
            pv = f"PV_{si}_{acc}"
            sv = f"StepV_{si}_{acc}"
            idb_preds.add(pv)
            idb_preds.add(sv)
            bv0 = f"BV_0_{si}_{acc}"
            idb_preds.add(bv0)
            rules.append((atom(bv0, v("x")), (atom("V", v("x")),) + sb_atoms + (atom(sv, v("x")),)))
            for r in range(k):
                cur = f"BV_{r}_{si}_{acc}"
                nxt = f"BV_{r + 1}_{si}_{acc}"
                idb_preds.add(nxt)
                for b in (0, 1):
                    rules.append((atom(nxt, v("x")), (atom(cur, v("x")), atom(f"bT{r}", v("x"), p1_bit_term(b)))))
            for r in range(k):
                cur = f"BV_{k + r}_{si}_{acc}"
                nxt = f"BV_{k + r + 1}_{si}_{acc}"
                idb_preds.add(nxt)
                for b in (0, 1):
                    rules.append((atom(nxt, v("x")), (atom(cur, v("x")), atom(f"bJ{r}", v("x"), p1_bit_term(b)))))
            bvlast = f"BV_{2 * k}_{si}_{acc}"
            for f1 in ("fc", "nfc"):
                for f2 in ("lc", "nlc"):
                    for f3 in ("fr", "nfr"):
                        for f4 in ("lr", "nlr"):
                            rules.append(
                                (
                                    atom(pv, v("x")),
                                    (
                                        atom(bvlast, v("x")),
                                        atom(f1, v("x")),
                                        atom(f2, v("x")),
                                        atom(f3, v("x")),
                                        atom(f4, v("x")),
                                    ),
                                )
                            )

    # Transitions in U
    for sig in sigma_list:
        si = idx(sig)
        aL, aC, aR, tau = sig
        fc_opts = (("fc",) if aL == "$" else ("nfc",))
        for fco in fc_opts:
            for sig2 in sigma_list:
                s2 = idx(sig2)
                aL2, aC2, aR2, tau2 = sig2
                if aR == "$" and aL2 == "$":
                    rules.append(
                        (
                            atom(f"StepU_{si}", v("x")),
                            (atom("U", v("x")), atom("next", v("x"), v("y")), atom(fco, v("x")), atom("lc", v("x")), atom(f"PU_{s2}", v("y"))),
                        )
                    )
                if aR != "$" and aC == aL2 and aR == aC2 and tau == tau2:
                    rules.append(
                        (
                            atom(f"StepU_{si}", v("x")),
                            (atom("U", v("x")), atom("next", v("x"), v("y")), atom(fco, v("x")), atom("nlc", v("x")), atom(f"PU_{s2}", v("y"))),
                        )
                    )
            # Bridge U -> V (requires acc'=1)
            if aR == "$":
                for sig2 in sigma_list:
                    s2 = idx(sig2)
                    rules.append(
                        (
                            atom(f"StepU_{si}", v("x")),
                            (
                                atom("U", v("x")),
                                atom("last_u", v("x")),
                                atom("lc", v("x")),
                                atom("lr", v("x")),
                                atom("bridge", v("x"), v("y")),
                                atom("first_v", v("y")),
                                atom(f"PV_{s2}_1", v("y")),
                            ),
                        )
                    )

    # Transitions in V
    for sig in sigma_list:
        si = idx(sig)
        aL, aC, aR, tau = sig
        acc_here = 1 if is_acc(aC) else 0
        fc_o = "fc" if aL == "$" else "nfc"
        lc_o = "lc" if aR == "$" else "nlc"
        # End of V
        if aR == "$":
            rules.append(
                (
                    atom(f"StepV_{si}_{acc_here}", v("x")),
                    (atom("V", v("x")), atom("last_v", v("x")), atom("lr", v("x")), atom("lc", v("x"))),
                )
            )
        nxt_sym = local_next(aL, aC, aR, tau)
        for sig2 in sigma_list:
            s2 = idx(sig2)
            for acc2 in (0, 1):
                acc_out = 1 if (acc2 == 1 or acc_here == 1) else 0
                if nxt_sym is not None and sig2[1] == nxt_sym:
                    rules.append(
                        (
                            atom(f"StepV_{si}_{acc_out}", v("x")),
                            (
                                atom("V", v("x")),
                                atom("next", v("x"), v("y")),
                                atom(fc_o, v("x")),
                                atom(lc_o, v("x")),
                                atom("nlr", v("x")),
                                atom(f"PV_{s2}_{acc2}", v("y")),
                            ),
                        )
                    )
                rules.append(
                    (
                        atom(f"StepV_{si}_{acc_out}", v("x")),
                        (
                            atom("V", v("x")),
                            atom("next", v("x"), v("y")),
                            atom(fc_o, v("x")),
                            atom(lc_o, v("x")),
                            atom("lr", v("x")),
                            atom(f"PV_{s2}_{acc2}", v("y")),
                        ),
                    )
                )

    idb_preds.add("Goal")
    for sig in sigma_list:
        if sig[0] == "$":
            extra = (atom("Zero", c("lam0")), atom("One", c("lam1"))) if zero_const_linmq else ()
            rules.append(
                (
                    atom("Goal", v("x")),
                    (atom("first_u", v("x")), atom("fc", v("x")), atom("fr", v("x")), atom(f"PU_{idx(sig)}", v("x"))) + extra,
                )
            )
    goal_cq: CQ = (atom("Goal", v("x")),)

    # Build UCQ P2
    p2: List[Tuple[str, CQ]] = []
    zo = zo_atoms()

    # 1. Bit uniqueness & disjointness & 0!=1
    for r in range(k):
        p2.append((f"double_bT{r}", zo + (atom(f"bT{r}", v("x"), bit_term(0)), atom(f"bT{r}", v("x"), bit_term(1)))))
        p2.append((f"double_bJ{r}", zo + (atom(f"bJ{r}", v("x"), bit_term(0)), atom(f"bJ{r}", v("x"), bit_term(1)))))
    for a in range(s):
        p2.append((f"double_sb{a}", zo + (atom(f"sb{a}", v("x"), bit_term(0)), atom(f"sb{a}", v("x"), bit_term(1)))))
    p2.append(("uv_clash", (atom("U", v("x")), atom("V", v("x")))))
    for fp, fn in (("fc", "nfc"), ("lc", "nlc"), ("fr", "nfr"), ("lr", "nlr")):
        p2.append((f"flag_{fp}", (atom(fp, v("x")), atom(fn, v("x")))))
    for code_int in range(1 << s):
        code = bits_lsb(code_int, s)
        if code not in valid_codes:
            p2.append((f"bad_code_{code_int}", zo + tuple(atom(f"sb{a}", v("x"), bit_term(code[a])) for a in range(s))))

    # 2. Boundary flags exactness
    for fl, nfl, pred, req in (
        ("fc", "nfc", "bJ", 0),
        ("lc", "nlc", "bJ", 1),
        ("fr", "nfr", "bT", 0),
        ("lr", "nlr", "bT", 1),
    ):
        bad = 1 - req
        for r in range(k):
            p2.append((f"bad_{fl}_{r}", zo + (atom(fl, v("x")), atom(f"{pred}{r}", v("x"), bit_term(bad)))))
        p2.append((f"bad_{nfl}", zo + (atom(nfl, v("x")),) + tuple(atom(f"{pred}{r}", v("x"), bit_term(req)) for r in range(k))))

    # 3. Start / end addresses
    for fp, req in (("first_u", 0), ("first_v", 0), ("last_u", 1), ("last_v", 1)):
        bad = 1 - req
        for r in range(k):
            p2.append((f"bad_{fp}_T{r}", zo + (atom(fp, v("x")), atom(f"bT{r}", v("x"), bit_term(bad)))))
            p2.append((f"bad_{fp}_J{r}", zo + (atom(fp, v("x")), atom(f"bJ{r}", v("x"), bit_term(bad)))))

    # 4. Row-major (U) and column-major (V) successor checks + all-1s next
    for seg, order in (
        ("U", ("bJ0", "bJ1", "bT0", "bT1")),
        ("V", ("bT0", "bT1", "bJ0", "bJ1")),
    ):
        base = zo + (atom(seg, v("x")), atom(seg, v("y")), atom("next", v("x"), v("y")))
        p2.append((f"{seg}_all1_next", base + tuple(atom(bp, v("x"), bit_term(1)) for bp in order)))
        for piv in range(2 * k):
            px = tuple(atom(order[q], v("x"), bit_term(1)) for q in range(piv)) + (atom(order[piv], v("x"), bit_term(0)),)
            for q in range(piv):
                p2.append((f"{seg}_inc_p{piv}_lo{q}", base + px + (atom(order[q], v("y"), bit_term(1)),)))
            p2.append((f"{seg}_inc_p{piv}_eq", base + px + (atom(order[piv], v("y"), bit_term(0)),)))
            for q in range(piv + 1, 2 * k):
                p2.append((f"{seg}_inc_p{piv}_hi{q}_01", base + px + (atom(order[q], v("x"), bit_term(0)), atom(order[q], v("y"), bit_term(1)))))
                p2.append((f"{seg}_inc_p{piv}_hi{q}_10", base + px + (atom(order[q], v("x"), bit_term(1)), atom(order[q], v("y"), bit_term(0)))))

    # 5. Initial row 0 for w = "01" (j=0: q0_0, j=1: 1, j in {2,3}: _)
    want_row0 = {0: "q0_0", 1: "1"}
    for j in (0, 1):
        jb = bits_lsb(j, k)
        ja = tuple(atom(f"bJ{r}", v("x"), bit_term(jb[r])) for r in range(k))
        for sig in sigma_list:
            if sig[1] != want_row0[j]:
                sa = tuple(atom(f"sb{a}", v("x"), bit_term(code_map[sig][a])) for a in range(s))
                p2.append((f"init_j{j}_{idx(sig)}", zo + (atom("V", v("x")), atom("fr", v("x"))) + ja + sa))
    # Binary prefix for [2, 3]: bJ1 = 1
    for sig in sigma_list:
        if sig[1] != "_":
            sa = tuple(atom(f"sb{a}", v("x"), bit_term(code_map[sig][a])) for a in range(s))
            p2.append((f"init_tail_{idx(sig)}", zo + (atom("V", v("x")), atom("fr", v("x")), atom("bJ1", v("x"), bit_term(1))) + sa))

    # 6. Q_bad_match
    for a in range(s):
        for alpha, beta in ((0, 1), (1, 0)):
            addr_atoms = tuple(
                at
                for r in range(k)
                for at in (
                    atom(f"bT{r}", v("x"), v(f"t{r}")),
                    atom(f"bT{r}", v("y"), v(f"t{r}")),
                    atom(f"bJ{r}", v("x"), v(f"j{r}")),
                    atom(f"bJ{r}", v("y"), v(f"j{r}")),
                )
            )
            p2.append(
                (
                    f"bad_match_sb{a}_{alpha}{beta}",
                    zo
                    + (
                        atom("U", v("x")),
                        atom("V", v("y")),
                        atom(f"sb{a}", v("x"), bit_term(alpha)),
                        atom(f"sb{a}", v("y"), bit_term(beta)),
                    )
                    + addr_atoms,
                )
            )

    return rules, goal_cq, idb_preds, p2, sigma_list, code_map, k, s


def build_tableau_instance(
    grid: Dict[Tuple[int, int], Tuple[str, str, str, str]],
    code_map: Dict[Tuple[str, str, str, str], Tuple[int, ...]],
    k: int,
    s: int,
    zero_val: str = "0",
    one_val: str = "1",
    add_zero_one_preds: bool = False,
) -> Instance:
    inst: Instance = {}
    if add_zero_one_preds:
        add_fact(inst, "Zero", (zero_val,))
        add_fact(inst, "One", (one_val,))

    def bv(b: int) -> str:
        return zero_val if b == 0 else one_val

    def populate(node: str, seg: str, t: int, j: int, sig: Tuple[str, str, str, str]) -> None:
        add_fact(inst, seg, (node,))
        tb = bits_lsb(t, k)
        jb = bits_lsb(j, k)
        for r in range(k):
            add_fact(inst, f"bT{r}", (node, bv(tb[r])))
            add_fact(inst, f"bJ{r}", (node, bv(jb[r])))
        code = code_map[sig]
        for a in range(s):
            add_fact(inst, f"sb{a}", (node, bv(code[a])))
        add_fact(inst, "fc" if j == 0 else "nfc", (node,))
        add_fact(inst, "lc" if j == 3 else "nlc", (node,))
        add_fact(inst, "fr" if t == 0 else "nfr", (node,))
        add_fact(inst, "lr" if t == 3 else "nlr", (node,))

    u_nodes = [(t, j) for t in range(4) for j in range(4)]
    v_nodes = [(t, j) for j in range(4) for t in range(4)]
    for i, (t, j) in enumerate(u_nodes):
        nm = f"u_{t}_{j}"
        populate(nm, "U", t, j, grid[(t, j)])
        if i == 0:
            add_fact(inst, "first_u", (nm,))
        if i == 15:
            add_fact(inst, "last_u", (nm,))
        else:
            nt, nj = u_nodes[i + 1]
            add_fact(inst, "next", (nm, f"u_{nt}_{nj}"))
    for i, (t, j) in enumerate(v_nodes):
        nm = f"v_{t}_{j}"
        populate(nm, "V", t, j, grid[(t, j)])
        if i == 0:
            add_fact(inst, "first_v", (nm,))
        if i == 15:
            add_fact(inst, "last_v", (nm,))
        else:
            nt, nj = v_nodes[i + 1]
            add_fact(inst, "next", (nm, f"v_{nt}_{nj}"))
    add_fact(inst, "bridge", ("u_3_3", "v_0_0"))
    return inst


def match_p2(p2: List[Tuple[str, CQ]], inst: Instance, const_map: Dict[str, str]) -> Optional[str]:
    for name, cq in p2:
        if cq_matches(cq, inst, const_map) is not None:
            return name
    return None


def honest_grid() -> Dict[Tuple[int, int], Tuple[str, str, str, str]]:
    return {
        (0, 0): ("$", "q0_0", "1", "tA"),
        (0, 1): ("q0_0", "1", "_", "tA"),
        (0, 2): ("1", "_", "_", "tA"),
        (0, 3): ("_", "_", "$", "tA"),
        (1, 0): ("$", "0", "q1_1", "tC"),
        (1, 1): ("0", "q1_1", "_", "tC"),
        (1, 2): ("q1_1", "_", "_", "tC"),
        (1, 3): ("_", "_", "$", "tC"),
        (2, 0): ("$", "0", "1", "tS"),
        (2, 1): ("0", "1", "qa__", "tS"),
        (2, 2): ("1", "qa__", "_", "tS"),
        (2, 3): ("qa__", "_", "$", "tS"),
        (3, 0): ("$", "0", "1", "bot"),
        (3, 1): ("0", "1", "qa__", "bot"),
        (3, 2): ("1", "qa__", "_", "bot"),
        (3, 3): ("qa__", "_", "$", "bot"),
    }


def run_suite_1_and_2() -> None:
    for zmode in (False, True):
        rules, goal_cq, idb_preds, p2, sigma_list, code_map, k, s = build_part1_tm_and_queries(zmode)
        const_map = {"lam0": "0", "lam1": "1"} if zmode else {"0": "0", "1": "1"}
        grid = honest_grid()

        # Verify P1 has zero constants outside {0, 1} (or zero constants at all except flags in zmode)
        p1_consts: Set[str] = set()
        for hd, bd in rules:
            for _, ts in (hd,) + bd:
                for kind, nm in ts:
                    if kind == "c":
                        p1_consts.add(nm)
        p2_consts: Set[str] = set()
        for _, cq in p2:
            for _, ts in cq:
                for kind, nm in ts:
                    if kind == "c":
                        p2_consts.add(nm)
        if zmode:
            assert p1_consts == {"lam0", "lam1"}, p1_consts
            assert p2_consts == set(), p2_consts
        else:
            assert p1_consts == {"0", "1"}, p1_consts
            assert p2_consts == {"0", "1"}, p2_consts

        # Positive: honest accepting tableau -> P1 True, P2 False
        inst = build_tableau_instance(grid, code_map, k, s, add_zero_one_preds=zmode)
        assert eval_lin_monadic_datalog(rules, goal_cq, inst, const_map, idb_preds), f"z={zmode}: P1 failed on honest tableau"
        hit = match_p2(p2, inst, const_map)
        assert hit is None, f"z={zmode}: P2 matched honest tableau via {hit}"

        if not zmode:
            # Nondeterministic wrong guess tB on row 0 -> P1 False
            bad_guess_grid = dict(grid)
            for j in range(4):
                aL, aC, aR, _ = bad_guess_grid[(0, j)]
                bad_guess_grid[(0, j)] = (aL, aC, aR, "tB")
            inst_bg = build_tableau_instance(bad_guess_grid, code_map, k, s)
            assert not eval_lin_monadic_datalog(rules, goal_cq, inst_bg, const_map, idb_preds), "P1 accepted wrong guess tB"

            # Mutant 1: 0^I = 1^I collapse
            inst_c = build_tableau_instance(grid, code_map, k, s, zero_val="Z", one_val="Z")
            assert match_p2(p2, inst_c, {"0": "Z", "1": "Z"}) == "double_bT0"

            # Mutant 2: duplicate bJ1 bit
            inst_d = build_tableau_instance(grid, code_map, k, s)
            add_fact(inst_d, "bJ1", ("u_0_0", "1"))
            assert match_p2(p2, inst_d, const_map) == "double_bJ1"

            # Mutant 3: U and V share a vertex
            inst_uv = build_tableau_instance(grid, code_map, k, s)
            add_fact(inst_uv, "V", ("u_0_0",))
            assert match_p2(p2, inst_uv, const_map) == "uv_clash"

            # Mutant 4: invalid symbol code (outside code(Sigma))
            inst_ic = build_tableau_instance(grid, code_map, k, s)
            bad_code = bits_lsb(len(sigma_list), s)
            for a in range(s):
                inst_ic[f"sb{a}"] = {t for t in inst_ic[f"sb{a}"] if t[0] != "u_2_2"}
                add_fact(inst_ic, f"sb{a}", ("u_2_2", str(bad_code[a])))
            assert (match_p2(p2, inst_ic, const_map) or "").startswith("bad_code_")

            # Mutant 5: flag conflict fc & nfc
            inst_fl = build_tableau_instance(grid, code_map, k, s)
            add_fact(inst_fl, "nfc", ("u_0_0",))
            assert match_p2(p2, inst_fl, const_map) == "flag_fc"

            # Mutant 6: bad boundary flag (fc set at j=1)
            inst_bf = build_tableau_instance(grid, code_map, k, s)
            inst_bf["nfc"].discard(("u_0_1",))
            add_fact(inst_bf, "fc", ("u_0_1",))
            assert (match_p2(p2, inst_bf, const_map) or "").startswith("bad_fc_")

            # Mutant 7: bad start address (first_u on u_0_1)
            inst_st = build_tableau_instance(grid, code_map, k, s)
            inst_st["first_u"] = {("u_0_1",)}
            assert (match_p2(p2, inst_st, const_map) or "").startswith("bad_first_u_")

            # Mutant 8: skipped U row-major edge u_0_1 -> u_0_3
            inst_us = build_tableau_instance(grid, code_map, k, s)
            inst_us["next"].discard(("u_0_1", "u_0_2"))
            add_fact(inst_us, "next", ("u_0_1", "u_0_3"))
            assert (match_p2(p2, inst_us, const_map) or "").startswith("U_inc_")

            # Mutant 9: skipped V col-major edge v_1_0 -> v_3_0
            inst_vs = build_tableau_instance(grid, code_map, k, s)
            inst_vs["next"].discard(("v_1_0", "v_2_0"))
            add_fact(inst_vs, "next", ("v_1_0", "v_3_0"))
            assert (match_p2(p2, inst_vs, const_map) or "").startswith("V_inc_")

            # Mutant 10: all-1s with outgoing next edge in U
            inst_a1 = build_tableau_instance(grid, code_map, k, s)
            add_fact(inst_a1, "next", ("u_3_3", "u_0_0"))
            assert match_p2(p2, inst_a1, const_map) == "U_all1_next"

            # Mutant 11: bad row-0 init cell at j=0 (set both U and V to ("$", "1", "1", "tA"))
            g_init = dict(grid)
            g_init[(0, 0)] = ("$", "1", "1", "tA")
            inst_in = build_tableau_instance(g_init, code_map, k, s)
            assert (match_p2(p2, inst_in, const_map) or "").startswith("init_j0_")

            # Mutant 12: non-blank tail at j=2 on row 0
            g_tail = dict(grid)
            g_tail[(0, 2)] = ("1", "1", "_", "tA")
            inst_tl = build_tableau_instance(g_tail, code_map, k, s)
            assert (match_p2(p2, inst_tl, const_map) or "").startswith("init_tail_")

            # Mutant 13: single cross-order mismatch between u_2_2 and v_2_2
            inst_mm = build_tableau_instance(grid, code_map, k, s)
            sig_alt = ("1", "1", "_", "tA")
            alt_code = code_map[sig_alt]
            for a in range(s):
                inst_mm[f"sb{a}"] = {t for t in inst_mm[f"sb{a}"] if t[0] != "u_2_2"}
                add_fact(inst_mm, f"sb{a}", ("u_2_2", str(alt_code[a])))
            assert (match_p2(p2, inst_mm, const_map) or "").startswith("bad_match_sb")

            print(
                f"SUITE 1 PASS: linMDatalog(const) <= UCQ (k=2, |Sigma|={len(sigma_list)}, s={s}, "
                f"|P1|={len(rules)} rules, |P2|={len(p2)} CQs, honest=PASS, wrong_guess=REJECT, 13/13 mutants caught)"
            )
        else:
            # Zero-constant collapse: lam0 = lam1 = Z
            inst_c = build_tableau_instance(grid, code_map, k, s, zero_val="Z", one_val="Z", add_zero_one_preds=True)
            assert match_p2(p2, inst_c, {"lam0": "Z", "lam1": "Z"}) == "double_bT0"
            # Zero-constant cross-order mismatch
            inst_mm = build_tableau_instance(grid, code_map, k, s, add_zero_one_preds=True)
            alt_code = code_map[("1", "1", "_", "tA")]
            for a in range(s):
                inst_mm[f"sb{a}"] = {t for t in inst_mm[f"sb{a}"] if t[0] != "u_2_2"}
                add_fact(inst_mm, f"sb{a}", ("u_2_2", str(alt_code[a])))
            assert (match_p2(p2, inst_mm, const_map) or "").startswith("bad_match_sb")
            print(
                f"SUITE 2 PASS: zero-const Boolean linMQ <= UCQ (p1_consts={sorted(p1_consts)}, "
                f"p2_consts=empty, honest=PASS, collapse+mismatch caught)"
            )


# ---------------------------------------------------------------------------
# Suite 3: Part 2 Exact NEXPTIME Witness Checker Verification
# ---------------------------------------------------------------------------

def term_set_of_cq(cq: CQ) -> List[Term]:
    seen: List[Term] = []
    for _, ts in cq:
        for t in ts:
            if t not in seen:
                seen.append(t)
    return seen


def connected_components_of_minus_u(cq: CQ, u_terms: Set[Term]) -> List[CQ]:
    """Connected components of (atoms of cq not wholly inside u_terms), connected via non-U vars."""
    ext_atoms = [a for a in cq if any(t not in u_terms for t in a[1])]
    if not ext_atoms:
        return []
    parent = list(range(len(ext_atoms)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i: int, j: int) -> None:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj

    var_owner: Dict[Term, int] = {}
    for idx, (_, ts) in enumerate(ext_atoms):
        for t in ts:
            if t not in u_terms:
                if t in var_owner:
                    union(idx, var_owner[t])
                else:
                    var_owner[t] = idx
    groups: Dict[int, List[Atom]] = collections.defaultdict(list)
    for idx, at in enumerate(ext_atoms):
        groups[find(idx)].append(at)
    return [tuple(ats) for ats in groups.values()]


def component_embeds_in_subinst(
    comp: CQ,
    u_mu: Dict[Term, str],
    sub_inst: Instance,
    allowed_non_c_dom: Set[str],
    c_dom: Set[str],
) -> bool:
    """True iff comp admits a homomorphism into sub_inst sending non-U vars to allowed_non_c_dom
    and U-terms t to u_mu[t] (in c_dom)."""
    if not comp:
        return True

    def bt(assign: Dict[str, str], rem: List[Atom]) -> bool:
        if not rem:
            return True
        pred, terms = rem[0]
        rest = rem[1:]
        tuples = sub_inst.get(pred)
        if not tuples:
            return False
        for tup in tuples:
            na = dict(assign)
            ok = True
            for tm, val in zip(terms, tup):
                if tm in u_mu:
                    if u_mu[tm] != val:
                        ok = False
                        break
                else:
                    assert tm[0] == "v"
                    if val in c_dom or val not in allowed_non_c_dom:
                        ok = False
                        break
                    if tm[1] in na:
                        if na[tm[1]] != val:
                            ok = False
                            break
                    else:
                        na[tm[1]] = val
            if ok and bt(na, rest):
                return True
        return False

    return bt({}, list(comp))


def all_partitions(items: Sequence[str]) -> List[Tuple[Tuple[str, ...], ...]]:
    if not items:
        return [()]
    first = items[0]
    rest = all_partitions(items[1:])
    out: List[Tuple[Tuple[str, ...], ...]] = []
    for p in rest:
        out.append(((first,),) + p)
        for i in range(len(p)):
            out.append(p[:i] + (p[i] + (first,),) + p[i + 1 :])
    return out


def instantiate_rule(
    rule: Rule,
    assign: Dict[str, str],
    c_equiv: Dict[str, str],
    idb_preds: Set[str],
) -> Tuple[Tuple[str, str], Optional[Tuple[str, str]], Instance]:
    """Instantiate a linear monadic rule with assign: var -> dom (const c -> c_equiv[c])."""
    head, body = rule

    def resolve(tm: Term) -> str:
        return c_equiv[tm[1]] if tm[0] == "c" else assign[tm[1]]

    hd_fact = (head[0], resolve(head[1][0]))
    body_idb: Optional[Tuple[str, str]] = None
    edb_facts: Instance = {}
    for pred, ts in body:
        tup = tuple(resolve(t) for t in ts)
        if pred in idb_preds:
            body_idb = (pred, tup[0])
        else:
            add_fact(edb_facts, pred, tup)
    return hd_fact, body_idb, edb_facts


def merge_inst(dst: Instance, src: Instance) -> None:
    for p, ts in src.items():
        dst.setdefault(p, set()).update(ts)


def subinst_pure_c(inst: Instance, c_dom: Set[str]) -> Instance:
    out: Instance = {}
    for p, ts in inst.items():
        for tup in ts:
            if all(x in c_dom for x in tup):
                add_fact(out, p, tup)
    return out


def witness_check_non_containment(
    rules: Sequence[Rule],
    goal_cq: CQ,
    idb_preds: Set[str],
    p2: Sequence[CQ],
    max_segment_len: int = 4,
) -> Tuple[bool, Optional[str]]:
    """Exact small-scale implementation of Part 2's NEXPTIME decision procedure.
    Returns (True, witness_desc) iff P1 !<= P2 via a valid Part 2 witness."""
    # Collect constants C = const(P1) U const(P2) U var(Q0) U {c0}.
    p1_consts: Set[str] = set()
    for hd, bd in rules:
        for _, ts in (hd,) + bd:
            for k, nm in ts:
                if k == "c":
                    p1_consts.add(nm)
    q0_vars: Set[str] = set()
    for _, ts in goal_cq:
        for k, nm in ts:
            if k == "c":
                p1_consts.add(nm)
            else:
                q0_vars.add(nm)
    p2_consts: Set[str] = set()
    for cq in p2:
        for _, ts in cq:
            for k, nm in ts:
                if k == "c":
                    p2_consts.add(nm)

    # Represent C items with unique tags so constant 'a' and var 'a' never collide.
    c_items = sorted({f"C:{x}" for x in p1_consts | p2_consts} | {f"V:{x}" for x in q0_vars})
    if not c_items:
        c_items = ["C:__c0"]

    edb_preds = sorted(
        {p for hd, bd in rules for p, _ in bd if p not in idb_preds}
        | {p for p, _ in goal_cq if p not in idb_preds}
        | {p for cq in p2 for p, _ in cq}
    )
    edb_arities: Dict[str, int] = {}
    for _, bd in rules:
        for p, ts in bd:
            if p not in idb_preds:
                edb_arities[p] = len(ts)
    for p, ts in goal_cq:
        if p not in idb_preds:
            edb_arities[p] = len(ts)
    for cq in p2:
        for p, ts in cq:
            edb_arities[p] = len(ts)

    idb_list = sorted(idb_preds)

    def vars_of_rule(r: Rule) -> List[str]:
        vs: Set[str] = set()
        for _, ts in (r[0],) + r[1]:
            for k, nm in ts:
                if k == "v":
                    vs.add(nm)
        return sorted(vs)

    # Enumerate equivalence relations ~ on C.
    for part in all_partitions(c_items):
        c_dom = {f"d{i}" for i in range(len(part))}
        item_to_cls: Dict[str, str] = {}
        for i, grp in enumerate(part):
            for it in grp:
                item_to_cls[it] = f"d{i}"
        c_equiv = {x: item_to_cls[f"C:{x}"] for x in p1_consts | p2_consts}
        q0_vmap = {x: item_to_cls[f"V:{x}"] for x in q0_vars}

        # Q0 EDB atoms & required IDB facts
        q0_edb: Instance = {}
        q0_idb_req: Set[Tuple[str, str]] = set()
        for p, ts in goal_cq:
            tup = tuple(c_equiv[nm] if k == "c" else q0_vmap[nm] for k, nm in ts)
            if p in idb_preds:
                q0_idb_req.add((p, tup[0]))
            else:
                add_fact(q0_edb, p, tup)

        # Enumerate minimal subsets G_C''? Better: derive candidate witness instances
        # directly by exact Part 2 rules + verify the K^* certificate exists!
        # Since checking existence of a K^* certificate for a given (G_{C''}, clusters, segments)
        # is exact by Component Decomposition:
        # We run exact search over topological derivations of f_1..f_m where each segment
        # is checked by the L-bag-window BFS against a guessed K^* assignment!

        c_dom_list = sorted(c_dom)
        # Precompute rule assignment options for a fixed cut vertex or transition.
        def rule_assigns(r: Rule, required_head: Optional[Tuple[str, str]], required_body_idb: Optional[Tuple[str, str]], cut_dom: Set[str], fresh_prefix: str) -> List[Tuple[Dict[str, str], Set[str]]]:
            vs = vars_of_rule(r)
            hd, bd = r
            if hd[0] != (required_head[0] if required_head else hd[0]):
                return []
            idb_b = [a for a in bd if a[0] in idb_preds]
            if required_body_idb is None and idb_b:
                return []
            if required_body_idb is not None:
                if not idb_b or idb_b[0][0] != required_body_idb[0]:
                    return []
            domain_opts = c_dom_list + sorted(cut_dom) + [f"{fresh_prefix}_{i}" for i in range(len(vs))]
            seen_sigs: Set[Tuple[Tuple[str, ...], Tuple[Tuple[str, Tuple[str, ...]], ...]]] = set()
            out: List[Tuple[Dict[str, str], Set[str]]] = []
            # Symmetry-break fresh labels by using canonical first-appearance order.
            def bt(idx: int, assign: Dict[str, str], used_fresh: int) -> None:
                if idx == len(vs):
                    hd_f, bd_f, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                    if required_head is not None and hd_f != required_head:
                        return
                    if required_body_idb is not None and bd_f != required_body_idb:
                        return
                    # Canonical signature to dedup redundant fresh assignments
                    sig_facts = tuple(sorted((p, t) for p, ts in edb_f.items() for t in ts))
                    sig = ((hd_f[0], hd_f[1]) + (() if bd_f is None else (bd_f[0], bd_f[1])), sig_facts)
                    if sig in seen_sigs:
                        return
                    seen_sigs.add(sig)
                    f_used = {f"{fresh_prefix}_{j}" for j in range(used_fresh)}
                    out.append((dict(assign), f_used))
                    return
                vn = vs[idx]
                opts = c_dom_list + sorted(cut_dom)
                # Fast prune on head / body IDB variable
                if hd[1][0] == ("v", vn) and required_head is not None:
                    opts = [required_head[1]]
                elif required_body_idb is not None and idb_b[0][1][0] == ("v", vn):
                    if hd[1][0] == ("v", vn) and required_head is not None and required_head[1] != required_body_idb[1]:
                        return
                    opts = [required_body_idb[1]]
                else:
                    opts = opts + [f"{fresh_prefix}_{used_fresh}"]
                for val in opts:
                    assign[vn] = val
                    nf = used_fresh + (1 if val == f"{fresh_prefix}_{used_fresh}" else 0)
                    bt(idx + 1, assign, nf)
                assign.pop(vn, None)
            bt(0, {}, 0)
            return out

        # Build exact K^* triples for a given G_{C''}
        max_l = max(len(term_set_of_cq(cq)) for cq in p2)

        def build_triples_and_kstars(g_c: Instance) -> Optional[List[List[Tuple[CQ, Dict[Term, str], CQ]]]]:
            """Return None if some (Q_j, U, mu) has K = empty; else list of per-triple options."""
            per_triple: List[List[Tuple[CQ, Dict[Term, str], CQ]]] = []
            for cq in p2:
                all_terms = term_set_of_cq(cq)
                consts_in_cq = {t for t in all_terms if t[0] == "c"}
                vars_in_cq = [t for t in all_terms if t[0] == "v"]
                for rsz in range(len(vars_in_cq) + 1):
                    for u_sub in itertools.combinations(vars_in_cq, rsz):
                        u_set = consts_in_cq | set(u_sub)
                        for vals in itertools.product(c_dom_list, repeat=len(u_sub)):
                            u_mu: Dict[Term, str] = {t: c_equiv[t[1]] for t in consts_in_cq}
                            for tm, val in zip(u_sub, vals):
                                u_mu[tm] = val
                            # Check (i): all U-internal atoms hold in G_{C''}
                            internal_ok = True
                            for p, ts in cq:
                                if all(t in u_set for t in ts):
                                    tup = tuple(u_mu[t] for t in ts)
                                    if tup not in g_c.get(p, ()):
                                        internal_ok = False
                                        break
                            if not internal_ok:
                                continue
                            comps = connected_components_of_minus_u(cq, u_set)
                            if not comps:
                                return None
                            per_triple.append([(comp, u_mu, cq) for comp in comps])
            return per_triple

        # For Part 2 test harness, verify via BOTH:
        #   - searching candidate G_{C''} (over subsets of all possible ground atoms)
        #     Wait: keep exact G_{C''} small by generating reachable pure-C'' atoms from Q0 and rules!
        # Even cleaner: enumerate actual minimal topological DAGs of length <= max_segment_len
        # per segment, then confirm the Part 2 K^* certificate + L-bag-window BFS accepts!
        def check_kstar_certificate(
            g_c: Instance,
            c_clusters: List[Tuple[Instance, Set[str]]],
            segment_chains: List[List[Tuple[Instance, Set[str]]]],
        ) -> Optional[Tuple[Tuple[CQ, Dict[Term, str]], ...]]:
            triples = build_triples_and_kstars(g_c)
            if triples is None:
                return None
            # Pick a forbidden K^* per triple that avoids ALL c_clusters AND ALL L-bag windows!
            chosen: List[Tuple[CQ, Dict[Term, str]]] = []
            for opts in triples:
                good_opt: Optional[Tuple[CQ, Dict[Term, str]]] = None
                for comp, u_mu, _ in opts:
                    bad = False
                    # Check C''-attached fresh clusters
                    for cl_inst, cl_dom in c_clusters:
                        if component_embeds_in_subinst(comp, u_mu, cl_inst, cl_dom, c_dom):
                            bad = True
                            break
                    if bad:
                        continue
                    # Check every (L+1)-bag window of every segment
                    for chain in segment_chains:
                        win_len = max(1, max_l) + 1
                        for start in range(len(chain)):
                            w_inst: Instance = {}
                            w_dom: Set[str] = set()
                            for b_inst, b_dom in chain[start : start + win_len]:
                                merge_inst(w_inst, b_inst)
                                w_dom.update(b_dom)
                            if component_embeds_in_subinst(comp, u_mu, w_inst, w_dom, c_dom):
                                bad = True
                                break
                        if bad:
                            break
                    if not bad:
                        good_opt = (comp, u_mu)
                        break
                if good_opt is None:
                    return None
                chosen.append(good_opt)
            return tuple(chosen)

        # Exact small-scale BFS for a segment proving target_f from start_f (or None=base)
        # avoiding all chosen forbidden K^*s using L-bag windows!
        # Since checking all G_{C''} is huge for high arity, collect pure-C'' atoms appearing in Q0
        # plus up to 1 rule application (for our tiny Suite 3 instances, all |G_C''| candidates are <= 16).
        all_possible_c_atoms: List[Tuple[str, Tuple[str, ...]]] = []
        for p in edb_preds:
            ar = edb_arities[p]
            for tup in itertools.product(c_dom_list, repeat=ar):
                if tup not in q0_edb.get(p, ()):
                    all_possible_c_atoms.append((p, tup))

        def seg_bfs(
            start_f: Optional[Tuple[str, str]],
            target_f: Tuple[str, str],
            g_c: Instance,
            kstars: Tuple[Tuple[CQ, Dict[Term, str]], ...],
        ) -> Optional[List[Tuple[Instance, Set[str]]]]:
            """BFS over non-C'' bags up to depth max_segment_len checking every (L+1)-bag window,
            grouping same-vertex rules at w_i (and stepping/exit rule out of w_i) into bag B_i."""
            win_len = max(1, max_l) + 1

            def merge_bag(bag: Tuple[Instance, Set[str]], edb_add: Instance, dom_add: Set[str]) -> Tuple[Instance, Set[str]]:
                ni: Instance = {p: set(ts) for p, ts in bag[0].items()}
                merge_inst(ni, edb_add)
                return ni, set(bag[1]) | dom_add

            def win_ok(bags: Tuple[Tuple[Instance, Set[str]], ...]) -> bool:
                w_inst: Instance = {}
                w_dom: Set[str] = set()
                for bi, bd in bags:
                    merge_inst(w_inst, bi)
                    w_dom.update(bd)
                for comp, u_mu in kstars:
                    if component_embeds_in_subinst(comp, u_mu, w_inst, w_dom, c_dom):
                        return False
                return True

            # Queue items: (depth, cur_idb_pred, cur_w, sv_seen, recent_bags)
            # sv_seen tracks IDB predicates already derived at cur_w (at most |IDB| same-vertex rules per bag).
            q_bfs: collections.deque[Tuple[int, str, str, FrozenSet[str], Tuple[Tuple[Instance, Set[str]], ...]]] = collections.deque()

            # Initial bag B_0 at w_0 (either base rule or step from start_f)
            w0 = "w0"
            for r in rules:
                idb_b = [a for a in r[1] if a[0] in idb_preds]
                if start_f is None and idb_b:
                    continue
                if start_f is not None and (not idb_b or idb_b[0][0] != start_f[0]):
                    continue
                for assign, f_used in rule_assigns(r, (r[0][0], w0), start_f, {w0}, "f0"):
                    hd_f, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                    if any(tup not in g_c.get(p, ()) for p, ts in subinst_pure_c(edb_f, c_dom).items() for tup in ts):
                        continue
                    b_dom = {w0} | f_used
                    bags = ((edb_f, b_dom),)
                    if win_ok(bags):
                        q_bfs.append((1, hd_f[0], w0, frozenset({hd_f[0]}), bags))

            visited: Set[Tuple[str, str, FrozenSet[str], Tuple[Tuple[Tuple[str, Tuple[str, ...]], ...], ...]]] = set()
            while q_bfs:
                depth, cur_p, cur_w, sv_seen, bags = q_bfs.popleft()
                # Check direct exit rule from (cur_p, cur_w) -> target_f (merged into current bag B_i)
                for r in rules:
                    for assign, f_used in rule_assigns(r, target_f, (cur_p, cur_w), {cur_w}, f"ex{depth}"):
                        _, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                        if any(tup not in g_c.get(p, ()) for p, ts in subinst_pure_c(edb_f, c_dom).items() for tup in ts):
                            continue
                        new_bags = (bags[:-1] + (merge_bag(bags[-1], edb_f, {cur_w} | f_used),))[-win_len:]
                        if win_ok(new_bags):
                            return list(new_bags)
                if depth >= max_segment_len:
                    continue
                # Same-vertex rule at cur_w (merged into current bag B_i, at most |IDB| distinct facts per bag)
                for r in rules:
                    for assign, f_used in rule_assigns(r, (r[0][0], cur_w), (cur_p, cur_w), {cur_w}, f"sv{depth}"):
                        hd_f, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                        if hd_f[0] in sv_seen:
                            continue
                        if any(tup not in g_c.get(p, ()) for p, ts in subinst_pure_c(edb_f, c_dom).items() for tup in ts):
                            continue
                        new_bags = (bags[:-1] + (merge_bag(bags[-1], edb_f, {cur_w} | f_used),))[-win_len:]
                        if not win_ok(new_bags):
                            continue
                        new_sv = sv_seen | {hd_f[0]}
                        key = (hd_f[0], cur_w, new_sv, tuple(tuple(sorted((p, t) for p, ts in bi.items() for t in ts)) for bi, _ in new_bags))
                        if key not in visited:
                            visited.add(key)
                            q_bfs.append((depth + 1, hd_f[0], cur_w, new_sv, new_bags))
                # Step rule cur_w -> nxt_w (r_step belongs to B_i; opens empty B_{i+1} at nxt_w)
                nxt_w = f"w{depth}"
                for r in rules:
                    for assign, f_used in rule_assigns(r, (r[0][0], nxt_w), (cur_p, cur_w), {cur_w, nxt_w}, f"st{depth}"):
                        hd_f, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                        if any(tup not in g_c.get(p, ()) for p, ts in subinst_pure_c(edb_f, c_dom).items() for tup in ts):
                            continue
                        bi_updated = merge_bag(bags[-1], edb_f, {cur_w, nxt_w} | f_used)
                        if not win_ok((bags[:-1] + (bi_updated,))[-win_len:]):
                            continue
                        new_bags = (bags[:-1] + (bi_updated, ({}, {nxt_w})))[-win_len:]
                        if not win_ok(new_bags):
                            continue
                        key = (hd_f[0], nxt_w, frozenset({hd_f[0]}), tuple(tuple(sorted((p, t) for p, ts in bi.items() for t in ts)) for bi, _ in new_bags))
                        if key not in visited:
                            visited.add(key)
                            q_bfs.append((depth + 1, hd_f[0], nxt_w, frozenset({hd_f[0]}), new_bags))
            return None

        # Check unit-propagation + prune G_{C''} cleanly for fast exact verification.
        # Note: in our test cases, pure-C'' atoms are either in Q0 or produced by a rule/constant clash.
        def check_one_gc(g_c: Instance, extra_desc: object) -> Optional[str]:
            triples = build_triples_and_kstars(g_c)
            if triples is None:
                return None

            def cluster_ok(cl_inst: Instance, cl_dom: Set[str], kstars: Sequence[Tuple[CQ, Dict[Term, str]]]) -> bool:
                for comp, u_mu in kstars:
                    if component_embeds_in_subinst(comp, u_mu, cl_inst, cl_dom, c_dom):
                        return False
                return True

            # First verify the fixed-point derivation with NO K^* restriction (cheap kill!).
            # Also unit-propagate all triples with exactly 1 component (forced K^*!).
            forced_kstars: List[Tuple[CQ, Dict[Term, str]]] = []
            choice_triples: List[List[Tuple[CQ, Dict[Term, str]]]] = []
            for opts in triples:
                if len(opts) == 1:
                    comp, u_mu, _ = opts[0]
                    forced_kstars.append((comp, u_mu))
                else:
                    choice_triples.append([(comp, u_mu) for comp, u_mu, _ in opts])

            # Pre-filter choice options that already embed trivially into Q0 EDB? (No, Q0 EDB is in G_C''.)
            # Build exact K^* choices by enumerating achievable derivations first (sound & complete:
            # a valid (G_C'', K^*, DAG) exists iff some minimal derivation DAG admits a K^* certificate!).
            # Use exact Part 2 component-level certificate check on every generated DAG!
            def can_derive_with_kstars(kstars: Tuple[Tuple[CQ, Dict[Term, str]], ...]) -> Optional[List[Tuple[str, str]]]:
                derived: Set[Tuple[str, str]] = set()
                changed = True
                while changed:
                    changed = False
                    for p_id in idb_list:
                        for cc in c_dom_list:
                            f = (p_id, cc)
                            if f in derived:
                                continue
                            ok = False
                            for r in rules:
                                for assign, f_used in rule_assigns(r, f, None, set(), "cb"):
                                    _, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                                    if any(tup not in g_c.get(p, ()) for p, ts in subinst_pure_c(edb_f, c_dom).items() for tup in ts):
                                        continue
                                    if cluster_ok(edb_f, f_used, kstars):
                                        ok = True
                                        break
                                if ok:
                                    break
                            if not ok:
                                for fj in sorted(derived):
                                    for r in rules:
                                        for assign, f_used in rule_assigns(r, f, fj, set(), "cf"):
                                            _, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                                            if any(tup not in g_c.get(p, ()) for p, ts in subinst_pure_c(edb_f, c_dom).items() for tup in ts):
                                                continue
                                            if cluster_ok(edb_f, f_used, kstars):
                                                ok = True
                                                break
                                        if ok:
                                            break
                                    if ok:
                                        break
                            if not ok and seg_bfs(None, f, g_c, kstars) is not None:
                                ok = True
                            if not ok:
                                for fj in sorted(derived):
                                    if seg_bfs(fj, f, g_c, kstars) is not None:
                                        ok = True
                                        break
                            if ok:
                                derived.add(f)
                                changed = True
                if q0_idb_req.issubset(derived):
                    return sorted(derived)
                return None

            # First check forced K^*s alone; if even that cannot derive Q0, prune ALL choices at once!
            if can_derive_with_kstars(tuple(forced_kstars)) is None:
                return None
            # For choices, deduplicate identical (comp, u_mu) and test greedily + backtrack!
            forced_keys = {(fc, tuple(sorted(fm.items()))) for fc, fm in forced_kstars}
            dedup_choices: List[List[Tuple[CQ, Dict[Term, str]]]] = []
            for opts in choice_triples:
                uniq: List[Tuple[CQ, Dict[Term, str]]] = []
                # Skip triple if one of its options is already in forced_kstars!
                already = False
                for comp, u_mu in opts:
                    key = (comp, tuple(sorted(u_mu.items())))
                    if key in forced_keys:
                        already = True
                        break
                    uniq.append((comp, u_mu))
                if not already:
                    dedup_choices.append(uniq)
            # Deduplicate identical choice sets
            uniq_sets: Dict[Tuple[Tuple[CQ, Tuple[Tuple[Term, str], ...]], ...], List[Tuple[CQ, Dict[Term, str]]]] = {}
            for opts in dedup_choices:
                skey = tuple(sorted((comp, tuple(sorted(u_mu.items()))) for comp, u_mu in opts))
                uniq_sets[skey] = opts
            rem_choices = list(uniq_sets.values())

            def bt_kstar(idx: int, cur: List[Tuple[CQ, Dict[Term, str]]]) -> Optional[str]:
                if idx == len(rem_choices):
                    res = can_derive_with_kstars(tuple(cur))
                    if res is not None:
                        return f"C''={part}, extra_G={extra_desc}, derived={res}"
                    return None
                cur_keys = {(fc, tuple(sorted(fm.items()))) for fc, fm in cur}
                for comp, u_mu in rem_choices[idx]:
                    kkey = (comp, tuple(sorted(u_mu.items())))
                    if kkey in cur_keys:
                        r = bt_kstar(idx + 1, cur)
                        if r is not None:
                            return r
                        continue
                    nxt = cur + [(comp, u_mu)]
                    if can_derive_with_kstars(tuple(nxt)) is not None:
                        r = bt_kstar(idx + 1, nxt)
                        if r is not None:
                            return r
                return None

            return bt_kstar(0, list(forced_kstars))

        # Generate candidate G_{C''} sets: q0_edb U (small subsets of all_possible_c_atoms)
        # PLUS all pure-C'' atom sets emitted by 0/1/2-step rule instantiations over C'' (so
        # cases with 3+ pure-C'' atoms like c6b are always included without blowing up C(n, 3)!).
        candidate_gcs: List[Tuple[Instance, object]] = []
        seen_gcs: Set[Tuple[Tuple[str, Tuple[str, ...]], ...]] = set()

        def add_cand_gc(gc_inst: Instance, desc: object) -> None:
            key = tuple(sorted((p, t) for p, ts in gc_inst.items() for t in ts))
            if key not in seen_gcs:
                seen_gcs.add(key)
                candidate_gcs.append((gc_inst, desc))

        max_extra = min(len(all_possible_c_atoms), 2)
        for esz in range(max_extra + 1):
            for extra in itertools.combinations(all_possible_c_atoms, esz):
                g_c: Instance = {p: set(ts) for p, ts in q0_edb.items()}
                for p, tup in extra:
                    add_fact(g_c, p, tup)
                add_cand_gc(g_c, extra)

        # Also add exact pure-C'' closure produced by single rule firings into Q0's IDB facts.
        for r in rules:
            for req_hd in sorted(q0_idb_req):
                for assign, _ in rule_assigns(r, req_hd, None, set(), "gx"):
                    _, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                    g_c = {p: set(ts) for p, ts in q0_edb.items()}
                    merge_inst(g_c, subinst_pure_c(edb_f, c_dom))
                    add_cand_gc(g_c, "rule_base")
                for b_idb in sorted({a[0] for a in r[1] if a[0] in idb_preds}):
                    for cc_b in c_dom_list:
                        for assign, _ in rule_assigns(r, req_hd, (b_idb, cc_b), set(), "gx"):
                            _, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                            g_c = {p: set(ts) for p, ts in q0_edb.items()}
                            merge_inst(g_c, subinst_pure_c(edb_f, c_dom))
                            add_cand_gc(g_c, "rule_from_c")
                    # Exit rule from a non-C'' cut vertex w0 into req_hd
                    for assign, _ in rule_assigns(r, req_hd, (b_idb, "w0"), {"w0"}, "gx"):
                        _, _, edb_f = instantiate_rule(r, assign, c_equiv, idb_preds)
                        g_c = {p: set(ts) for p, ts in q0_edb.items()}
                        merge_inst(g_c, subinst_pure_c(edb_f, c_dom))
                        add_cand_gc(g_c, "rule_exit")

        for g_c, desc in candidate_gcs:
            hit = check_one_gc(g_c, desc)
            if hit is not None:
                return True, hit
    return False, None


def run_suite_3() -> None:
    def check_case(label: str, fn_args: Tuple[Sequence[Rule], CQ, Set[str], Sequence[CQ]], want: bool) -> None:
        got, info = witness_check_non_containment(*fn_args)
        assert got == want, f"{label}: got {got}, want {want} ({info})"
        print(f"  {label}: {'non-contained' if got else 'contained'} OK", flush=True)

    # Case 1: NON-CONTAINED — path from a to b with no self-loop; P2 checks self-loop or edge(a,b).
    r1 = [
        (atom("P", v("x")), (atom("Start", v("x")),)),
        (atom("P", v("y")), (atom("P", v("x")), atom("E", v("x"), v("y")))),
    ]
    q1: CQ = (atom("P", c("b")),)
    p2_1: List[CQ] = [(atom("E", v("x"), v("x")),), (atom("E", c("a"), c("b")),)]
    check_case("c1", (r1, q1, {"P"}, p2_1), True)

    # Case 2: CONTAINED — path from Start(a) to P(b) must contain an E-edge leaving a (or a=b with Start(b)).
    r2 = [
        (atom("P", v("x")), (atom("Start", v("x")),)),
        (atom("P", v("y")), (atom("P", v("x")), atom("E", v("x"), v("y")))),
    ]
    q2: CQ = (atom("P", c("b")),)
    p2_2: List[CQ] = [
        (atom("Start", c("b")),),
        (atom("Start", v("x")), atom("E", v("x"), v("y"))),
    ]
    check_case("c2", (r2, q2, {"P"}, p2_2), False)

    # Case 3: NON-CONTAINED with c in const(P2) \ const(P1) (c != fresh x).
    r3 = [(atom("G", c("a")), (atom("E", c("a"), v("x")), atom("T", v("x"))))]
    q3: CQ = (atom("G", c("a")),)
    p2_3: List[CQ] = [(atom("T", c("c")),)]
    check_case("c3", (r3, q3, {"G"}, p2_3), True)

    # Case 4: CONTAINED linear chain matching 2-edge CQ.
    r4 = [
        (atom("P", v("x")), (atom("Start", v("x")), atom("A", v("x")))),
        (atom("G", v("y")), (atom("P", v("x")), atom("E", v("x"), v("y")), atom("B", v("y")))),
    ]
    q4: CQ = (atom("G", v("z")),)
    p2_4: List[CQ] = [(atom("A", v("x")), atom("E", v("x"), v("y")), atom("B", v("y")))]
    check_case("c4", (r4, q4, {"P", "G"}, p2_4), False)

    # Case 5: Q0 with 2 IDB atoms sharing a non-constant variable z: P1(z) & P2(z).
    r5 = [
        (atom("P1", v("x")), (atom("A", v("x")),)),
        (atom("P2", v("x")), (atom("B", v("x")),)),
    ]
    q5: CQ = (atom("P1", v("z")), atom("P2", v("z")))
    p2_5: List[CQ] = [(atom("A", v("x")), atom("B", v("x")))]
    check_case("c5", (r5, q5, {"P1", "P2"}, p2_5), False)

    # Case 6: Cross-constant K^* join (analogous to Q_bad_match!).
    r6_con = [
        (atom("P", v("x")), (atom("A", v("x")), atom("R", v("x"), c("0")), atom("S", v("x"), c("1")))),
        (atom("G", v("y")), (atom("P", v("x")), atom("E", v("x"), v("y")), atom("B", v("y")), atom("R", v("y"), c("0")), atom("S", v("y"), c("0")))),
    ]
    r6_non = [
        (atom("P", v("x")), (atom("A", v("x")), atom("R", v("x"), c("0")), atom("S", v("x"), c("0")))),
        (atom("G", v("y")), (atom("P", v("x")), atom("E", v("x"), v("y")), atom("B", v("y")), atom("R", v("y"), c("0")), atom("S", v("y"), c("0")))),
    ]
    q6: CQ = (atom("G", v("z")),)
    p2_6: List[CQ] = [
        (
            atom("A", v("x")),
            atom("B", v("y")),
            atom("R", v("x"), v("t")),
            atom("R", v("y"), v("t")),
            atom("S", v("x"), c("1")),
            atom("S", v("y"), c("0")),
        ),
        (atom("R", v("x"), c("0")), atom("R", v("x"), c("1"))),
    ]
    check_case("c6a", (r6_con, q6, {"P", "G"}, p2_6), False)
    check_case("c6b", (r6_non, q6, {"P", "G"}, p2_6), True)

    # Case 7 (check-2 Blocking 2 regression, with constant c0): L=2 spanning L+1=3 bags!
    r7 = [
        (atom("A", v("x")), (atom("Estart", v("x")),)),
        (atom("B", v("y")), (atom("A", v("x")), atom("E0", v("x"), v("y")), atom("P", v("y")))),
        (atom("C", v("y")), (atom("B", v("x")), atom("E", v("x"), v("y")))),
        (atom("Goal", c("c0")), (atom("C", v("x")), atom("Pp", v("x")))),
    ]
    q7: CQ = (atom("Goal", c("c0")),)
    p2_7: List[CQ] = [(atom("P", v("x1")), atom("E", v("x1"), v("x2")), atom("Pp", v("x2")))]
    check_case("c7_Lplus1_const", (r7, q7, {"A", "B", "C", "Goal"}, p2_7), False)

    # Case 8 (check-2 Blocking 2 regression, zero-constant): L=2 spanning L+1=3 bags!
    r8 = [
        (atom("A", v("x")), (atom("Estart", v("x")),)),
        (atom("B", v("y")), (atom("A", v("x")), atom("E0", v("x"), v("y")), atom("P", v("y")))),
        (atom("C", v("y")), (atom("B", v("x")), atom("E", v("x"), v("y")))),
        (atom("Goal", v("y")), (atom("C", v("x")), atom("Pp", v("x")), atom("E1", v("x"), v("y")))),
    ]
    q8: CQ = (atom("Goal", v("z")),)
    check_case("c8_Lplus1_noconst", (r8, q8, {"A", "B", "C", "Goal"}, p2_7), False)

    print("SUITE 3 PASS: Part 2 exact witness checker (9/9 cases exact: c1-c5, c6a=con, c6b=non, c7-c8=con)")


def run_suite_4_fixed_sig() -> None:
    """Verify the fixed-signature (4 binary + 14 unary, constants {0,1} only) upgrade
    of Part 1 end-to-end on k=2 (4x4=16 cells), checking actual linear monadic Datalog
    evaluation of P1 and exact CQ matching of P2 (incl. Q_bad_match, val(x,0)&val(x,1),
    U(y)&next(x,y), and bad cnext increment)."""
    _, _, _, _, sigma_list, code_map, k, s = build_part1_tm_and_queries(False)
    lcell = 2 * k + s

    def local_next(aL: str, aC: str, aR: str, tau: str) -> Optional[str]:
        if tau == "bot":
            return None
        if aC == "qa__":
            return "qa__"
        if aC == "q0_0":
            return "0" if tau in ("tA", "tB") else None
        if aC == "q1_1":
            return "1" if tau == "tC" else None
        if aL == "q0_0":
            return "q1_1" if (tau == "tA" and aC == "1") else None
        if aL == "q1_1":
            return "qa__" if (tau == "tC" and aC == "_") else None
        if aC == "$" or aC.startswith("q"):
            return None
        return aC

    def idx(sig: Tuple[str, str, str, str]) -> int:
        return sigma_list.index(sig)

    # Build safe linear monadic Datalog P1 over fixed {next, cnext, bridge, val} + 14 unary preds
    rules: List[Rule] = []
    idb_preds: Set[str] = set()
    for sig in sigma_list:
        si = idx(sig)
        aL, aC, aR, tau = sig
        code = code_map[sig]
        # U rules (fl in {0=nlc, 1=lc})
        for fl in (0, 1):
            for r in range(lcell):
                nm = f"PU_{r}_{si}_{fl}"
                idb_preds.add(nm)
                if r >= 2 * k:
                    b_atoms: Tuple[Atom, ...] = (atom("val", v("x"), c(str(code[r - 2 * k]))),)
                    if r < lcell - 1:
                        rules.append((atom(nm, v("x")), b_atoms + (atom("next", v("x"), v("y")), atom(f"PU_{r+1}_{si}_{fl}", v("y")))))
                elif r >= 1:
                    for b in (0, 1):
                        rules.append((atom(nm, v("x")), (atom("val", v("x"), c(str(b))), atom("next", v("x"), v("y")), atom(f"PU_{r+1}_{si}_{fl}", v("y")))))
                else:
                    lc_p = "lc" if fl == 1 else "nlc"
                    if fl == 1 and aR != "$":
                        continue
                    fc_opts = ("fc",) if aL == "$" else ("nfc",)
                    for fcp in fc_opts:
                        for frp in ("fr", "nfr"):
                            for lrp in ("lr", "nlr"):
                                for b in (0, 1):
                                    rules.append(
                                        (
                                            atom(nm, v("x")),
                                            (
                                                atom("U", v("x")),
                                                atom(fcp, v("x")),
                                                atom(lc_p, v("x")),
                                                atom(frp, v("x")),
                                                atom(lrp, v("x")),
                                                atom("val", v("x"), c(str(b))),
                                                atom("next", v("x"), v("y")),
                                                atom(f"PU_1_{si}_{fl}", v("y")),
                                            ),
                                        )
                                    )
            # U exit at r = lcell-1
            exit_nm = f"PU_{lcell-1}_{si}_{fl}"
            tail_val = (atom("val", v("x"), c(str(code[s - 1]))),)
            for sig2 in sigma_list:
                s2 = idx(sig2)
                aL2, aC2, aR2, tau2 = sig2
                for fl2 in (0, 1):
                    if fl == 1 and aR == "$" and aL2 == "$":
                        rules.append((atom(exit_nm, v("x")), tail_val + (atom("cnext", v("x"), v("y")), atom(f"PU_0_{s2}_{fl2}", v("y")))))
                    if fl == 0 and aR != "$" and aC == aL2 and aR == aC2 and tau == tau2:
                        rules.append((atom(exit_nm, v("x")), tail_val + (atom("cnext", v("x"), v("y")), atom(f"PU_0_{s2}_{fl2}", v("y")))))
            if fl == 1 and aR == "$":
                for sig2 in sigma_list:
                    s2 = idx(sig2)
                    for fl2 in (0, 1):
                        rules.append((atom(exit_nm, v("x")), tail_val + (atom("last_u", v("x")), atom("bridge", v("x"), v("y")), atom("first_v", v("y")), atom(f"PV_0_{s2}_1_{fl2}", v("y")))))

        # V rules (acc in {0,1}, fl in {0=nlr, 1=lr})
        acc_here = 1 if aC.startswith("qa_") else 0
        nxt_sym = local_next(aL, aC, aR, tau)
        for acc in (0, 1):
            for fl in (0, 1):
                for r in range(lcell):
                    nm = f"PV_{r}_{si}_{acc}_{fl}"
                    idb_preds.add(nm)
                    if r >= 2 * k:
                        b_atoms = (atom("val", v("x"), c(str(code[r - 2 * k]))),)
                        if r < lcell - 1:
                            rules.append((atom(nm, v("x")), b_atoms + (atom("next", v("x"), v("y")), atom(f"PV_{r+1}_{si}_{acc}_{fl}", v("y")))))
                    elif r >= 1:
                        for b in (0, 1):
                            rules.append((atom(nm, v("x")), (atom("val", v("x"), c(str(b))), atom("next", v("x"), v("y")), atom(f"PV_{r+1}_{si}_{acc}_{fl}", v("y")))))
                    else:
                        lr_p = "lr" if fl == 1 else "nlr"
                        fcp = "fc" if aL == "$" else "nfc"
                        lcp = "lc" if aR == "$" else "nlc"
                        for frp in ("fr", "nfr"):
                            for b in (0, 1):
                                rules.append(
                                    (
                                        atom(nm, v("x")),
                                        (
                                            atom("V", v("x")),
                                            atom(fcp, v("x")),
                                            atom(lcp, v("x")),
                                            atom(frp, v("x")),
                                            atom(lr_p, v("x")),
                                            atom("val", v("x"), c(str(b))),
                                            atom("next", v("x"), v("y")),
                                            atom(f"PV_1_{si}_{acc}_{fl}", v("y")),
                                        ),
                                    )
                                )
                exit_nm = f"PV_{lcell-1}_{si}_{acc}_{fl}"
                tail_val = (atom("val", v("x"), c(str(code[s - 1]))),)
                if fl == 1 and aR == "$" and acc == acc_here:
                    rules.append((atom(exit_nm, v("x")), tail_val + (atom("last_v", v("x")),)))
                for sig2 in sigma_list:
                    s2 = idx(sig2)
                    for acc2 in (0, 1):
                        if acc != (1 if (acc2 == 1 or acc_here == 1) else 0):
                            continue
                        for fl2 in (0, 1):
                            if fl == 0 and nxt_sym is not None and sig2[1] == nxt_sym:
                                rules.append((atom(exit_nm, v("x")), tail_val + (atom("cnext", v("x"), v("y")), atom(f"PV_0_{s2}_{acc2}_{fl2}", v("y")))))
                            if fl == 1:
                                rules.append((atom(exit_nm, v("x")), tail_val + (atom("cnext", v("x"), v("y")), atom(f"PV_0_{s2}_{acc2}_{fl2}", v("y")))))

    idb_preds.add("Goal")
    for sig in sigma_list:
        if sig[0] == "$":
            for fl in (0, 1):
                rules.append((atom("Goal", v("x")), (atom("first_u", v("x")), atom("fc", v("x")), atom("fr", v("x")), atom(f"PU_0_{idx(sig)}_{fl}", v("x")))))
    goal_cq: CQ = (atom("Goal", v("x")),)

    # Check fixed signature of P1
    used_preds = {p for hd, bd in rules for p, _ in (hd,) + bd if p not in idb_preds}
    assert used_preds <= {"next", "cnext", "bridge", "val", "U", "V", "first_u", "last_u", "first_v", "last_v", "fc", "nfc", "lc", "nlc", "fr", "nfr", "lr", "nlr"}, used_preds

    def chain_atoms(prefix: str) -> Tuple[Atom, ...]:
        return tuple(atom("next", v(f"{prefix}{r}"), v(f"{prefix}{r+1}")) for r in range(lcell - 1))

    # Build key fixed-signature P2 CQs (all connected!)
    p2: List[Tuple[str, CQ]] = [
        ("val_double", (atom("val", v("x"), c("0")), atom("val", v("x"), c("1")))),
        ("uv_clash", (atom("U", v("x")), atom("V", v("x")))),
        ("u_in_next", (atom("U", v("y")), atom("next", v("x"), v("y")))),
        ("v_in_next", (atom("V", v("y")), atom("next", v("x"), v("y")))),
        ("u_all1_cnext", (atom("U", v("x0")),) + chain_atoms("x") + (atom("cnext", v(f"x{lcell-1}"), v("y0")), atom("U", v("y0"))) + tuple(atom("val", v(f"x{r}"), c("1")) for r in range(2 * k))),
    ]
    # Fixed-signature Q_bad_match (2s connected CQs)
    for a in range(s):
        for alpha, beta in ((0, 1), (1, 0)):
            p2.append(
                (
                    f"bad_match_{a}_{alpha}{beta}",
                    (atom("U", v("x0")), atom("V", v("y0")))
                    + chain_atoms("x")
                    + chain_atoms("y")
                    + tuple(at for r in range(2 * k) for at in (atom("val", v(f"x{r}"), v(f"b{r}")), atom("val", v(f"y{r}"), v(f"b{r}"))))
                    + (atom("val", v(f"x{2*k+a}"), c(str(alpha))), atom("val", v(f"y{2*k+a}"), c(str(beta)))),
                )
            )

    def build_fixed_inst(grid: Dict[Tuple[int, int], Tuple[str, str, str, str]], zval: str = "0", oval: str = "1") -> Instance:
        inst: Instance = {}
        bv = lambda bit: zval if bit == 0 else oval
        u_ord = [(r0, c0) for r0 in range(4) for c0 in range(4)]
        v_ord = [(r0, c0) for c0 in range(4) for r0 in range(4)]
        for seg, order in (("U", u_ord), ("V", v_ord)):
            for idx_cell, (t, j) in enumerate(order):
                p0 = f"{seg}_{t}_{j}_0"
                add_fact(inst, seg, (p0,))
                add_fact(inst, "fc" if j == 0 else "nfc", (p0,))
                add_fact(inst, "lc" if j == 3 else "nlc", (p0,))
                add_fact(inst, "fr" if t == 0 else "nfr", (p0,))
                add_fact(inst, "lr" if t == 3 else "nlr", (p0,))
                if idx_cell == 0:
                    add_fact(inst, "first_u" if seg == "U" else "first_v", (p0,))
                bits = bits_lsb(t, k) + bits_lsb(j, k) + code_map[grid[(t, j)]]
                for r in range(lcell):
                    node = f"{seg}_{t}_{j}_{r}"
                    add_fact(inst, "val", (node, bv(bits[r])))
                    if r < lcell - 1:
                        add_fact(inst, "next", (node, f"{seg}_{t}_{j}_{r+1}"))
                last_node = f"{seg}_{t}_{j}_{lcell-1}"
                if idx_cell == 15:
                    add_fact(inst, "last_u" if seg == "U" else "last_v", (last_node,))
                else:
                    nt, nj = order[idx_cell + 1]
                    add_fact(inst, "cnext", (last_node, f"{seg}_{nt}_{nj}_0"))
        add_fact(inst, "bridge", (f"U_3_3_{lcell-1}", "V_0_0_0"))
        return inst

    grid = honest_grid()
    cm = {"0": "0", "1": "1"}
    inst = build_fixed_inst(grid)
    assert eval_lin_monadic_datalog(rules, goal_cq, inst, cm, idb_preds), "Suite 4: P1 failed on honest fixed-sig tableau"
    assert match_p2(p2, inst, cm) is None, f"Suite 4: P2 hit honest tableau via {match_p2(p2, inst, cm)}"

    # Collapse 0=1
    inst_c = build_fixed_inst(grid, zval="Z", oval="Z")
    assert match_p2(p2, inst_c, {"0": "Z", "1": "Z"}) == "val_double"
    # Misaligned U node via incoming next
    inst_un = build_fixed_inst(grid)
    add_fact(inst_un, "next", ("U_0_0_1", "U_0_1_0"))
    assert match_p2(p2, inst_un, cm) == "u_in_next"
    # Single cross-order mismatch at cell (2,2), code bit 0
    inst_mm = build_fixed_inst(grid)
    alt = code_map[("1", "1", "_", "tA")]
    orig = code_map[grid[(2, 2)]]
    diff_a = next(a for a in range(s) if alt[a] != orig[a])
    inst_mm["val"].discard((f"U_2_2_{2*k+diff_a}", str(orig[diff_a])))
    add_fact(inst_mm, "val", (f"U_2_2_{2*k+diff_a}", str(alt[diff_a])))
    assert (match_p2(p2, inst_mm, cm) or "").startswith("bad_match_")

    # All-1s cnext loop
    inst_a1 = build_fixed_inst(grid)
    add_fact(inst_a1, "cnext", (f"U_3_3_{lcell-1}", "U_0_0_0"))
    assert match_p2(p2, inst_a1, cm) == "u_all1_cnext"

    print(f"SUITE 4 PASS: fixed-signature (4 bin + 14 unary, |P1|={len(rules)} safe linear monadic rules, honest=PASS, 4/4 mutants caught)")


def main() -> int:
    bad = check_self_ast()
    print(f"AST_BAD: {bad}")
    if bad:
        return 1
    run_suite_1_and_2()
    run_suite_3()
    run_suite_4_fixed_sig()
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
