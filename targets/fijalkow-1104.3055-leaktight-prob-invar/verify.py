#!/usr/bin/env python3
"""Exact stdlib zero-float verifier for fijalkow-1104.3055-leaktight-prob-invar."""

from __future__ import annotations

import ast
from fractions import Fraction
import gzip
import io
import itertools
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read_src_lines(aid: str) -> str:
    p = ROOT / "tools" / ".arxiv_cache" / "eprint" / f"{aid}.src"
    raw = p.read_bytes()
    try:
        raw = gzip.decompress(raw)
    except Exception:
        pass
    try:
        with tarfile.open(fileobj=io.BytesIO(raw)) as tf:
            parts = []
            for m in tf.getmembers():
                if m.isfile() and m.name.endswith(".tex"):
                    parts.append(tf.extractfile(m).read().decode("latin-1", "replace"))
            return "\n".join(parts)
    except Exception:
        return raw.decode("latin-1", "replace")


def check_sources() -> None:
    eprint_dir = ROOT / "tools" / ".arxiv_cache" / "eprint"
    if not (eprint_dir / "1104.3055.src").exists() or not (eprint_dir / "1709.03122.src").exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return

    s11 = read_src_lines("1104.3055")
    assert "Given a probabilistic automaton whose transition probabilities are unspecified" in s11
    assert "(only positivity is specified)," in s11
    assert "is it decidable whether the answer to the value $1$ problem is" in s11
    assert "the same for \\emph{any} choice of transition probabilities?" in s11
    assert "The first question, suggested by a referee of the present paper, is open," in s11

    s17 = read_src_lines("1709.03122")
    assert "\\begin{lemma}\\label{lem:construction}" in s17
    assert "\\val{\\A} = 1\\ \\Longleftrightarrow\\ \\forall \\Delta, \\val{\\M[\\Delta]} = 1\\ \\Longleftrightarrow\\ \\exists \\Delta, \\val{\\M[\\Delta]} = 1" in s17
    assert "\\begin{theorem}[\\cite{GO10}]\\label{thm:value_1}" in s17
    assert "The value $1$ problem is undecidable for simple PA." in s17


def run_pa(delta: dict[tuple[str, str], dict[str, Fraction]], q0: str, acc: set[str], word: tuple[str, ...]) -> Fraction:
    dist: dict[str, Fraction] = {q0: Fraction(1)}
    for ch in word:
        nxt: dict[str, Fraction] = {}
        for st, prob in dist.items():
            for dst, p in delta[(st, ch)].items():
                nxt[dst] = nxt.get(dst, Fraction(0)) + prob * p
        dist = nxt
    return sum((p for st, p in dist.items() if st in acc), Fraction(0))


def build_gadget_d(r: Fraction, p: Fraction, q: Fraction) -> tuple[list[str], list[str], str, set[str], dict[tuple[str, str], dict[str, Fraction]]]:
    assert Fraction(0) < r < Fraction(1)
    assert Fraction(0) < p < Fraction(1)
    assert Fraction(0) < q < Fraction(1)
    states = ["s0", "T1", "T2", "rst", "q_acc", "q_rej"]
    alpha = ["s", "a", "b"]
    acc = {"q_acc"}
    delta: dict[tuple[str, str], dict[str, Fraction]] = {
        ("s0", "s"): {"T1": r, "T2": Fraction(1) - r},
        ("s0", "a"): {"q_rej": Fraction(1)},
        ("s0", "b"): {"q_rej": Fraction(1)},
        ("T1", "s"): {"q_rej": Fraction(1)},
        ("T1", "a"): {"T1": p, "rst": Fraction(1) - p},
        ("T1", "b"): {"q_acc": Fraction(1)},
        ("T2", "s"): {"q_rej": Fraction(1)},
        ("T2", "a"): {"T2": q, "rst": Fraction(1) - q},
        ("T2", "b"): {"q_rej": Fraction(1)},
        ("rst", "s"): {"q_rej": Fraction(1)},
        ("rst", "a"): {"rst": Fraction(1)},
        ("rst", "b"): {"s0": Fraction(1)},
    }
    for sink in ("q_acc", "q_rej"):
        for ch in alpha:
            delta[(sink, ch)] = {sink: Fraction(1)}
    # Check totality and stochasticity
    for st in states:
        for ch in alpha:
            row = delta[(st, ch)]
            assert sum(row.values(), Fraction(0)) == Fraction(1)
            assert all(v > 0 for v in row.values())
    return states, alpha, "s0", acc, delta


def support_of(delta: dict[tuple[str, str], dict[str, Fraction]]) -> dict[tuple[str, str], set[str]]:
    return {k: set(v.keys()) for k, v in delta.items()}


def check_lemma_1() -> None:
    # Support invariance across different (r, p, q) in (0,1)^3
    _, _, _, _, d_base = build_gadget_d(Fraction(1, 2), Fraction(2, 3), Fraction(1, 3))
    sup_base = support_of(d_base)

    # Case 2: p <= q -> Pr(w) <= r for all words up to length 8
    params_le = [
        (Fraction(1, 2), Fraction(1, 3), Fraction(2, 3)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
        (Fraction(3, 5), Fraction(2, 5), Fraction(2, 5)),
        (Fraction(1, 4), Fraction(2, 7), Fraction(3, 5)),
        (Fraction(7, 10), Fraction(1, 10), Fraction(9, 10)),
    ]
    for r, p, q in params_le:
        states, alpha, q0, acc, delta = build_gadget_d(r, p, q)
        assert support_of(delta) == sup_base
        for length in range(9):
            for w in itertools.product(alpha, repeat=length):
                pr = run_pa(delta, q0, acc, w)
                assert pr <= r, f"Failed p<=q bound at {(r,p,q)} w={w}: {pr} > {r}"
        # Verify exact one-block transition identity on s a^n b
        for n in range(7):
            blk = ("s",) + ("a",) * n + ("b",)
            dist: dict[str, Fraction] = {q0: Fraction(1)}
            for ch in blk:
                nxt: dict[str, Fraction] = {}
                for st, prob in dist.items():
                    for dst, pv in delta[(st, ch)].items():
                        nxt[dst] = nxt.get(dst, Fraction(0)) + prob * pv
                dist = nxt
            a_n = r * (p ** n)
            b_n = (Fraction(1) - r) * (q ** n)
            g_n = Fraction(1) - a_n - b_n
            assert dist.get("q_acc", Fraction(0)) == a_n
            assert dist.get("q_rej", Fraction(0)) == b_n
            assert dist.get("s0", Fraction(0)) == g_n
            assert a_n + (Fraction(1) - a_n - b_n) * r == r + r * (Fraction(1) - r) * (p ** n - q ** n)
            assert r + r * (Fraction(1) - r) * (p ** n - q ** n) <= r

    # Case 1: p > q -> closed-form on (s a^n b)^m and convergence arbitrarily close to 1
    params_gt = [
        (Fraction(1, 2), Fraction(2, 3), Fraction(1, 3)),
        (Fraction(1, 10), Fraction(3, 4), Fraction(2, 3)),
        (Fraction(1, 5), Fraction(5, 6), Fraction(1, 2)),
    ]
    for r, p, q in params_gt:
        states, alpha, q0, acc, delta = build_gadget_d(r, p, q)
        assert support_of(delta) == sup_base
        for n in range(1, 5):
            a_n = r * (p ** n)
            b_n = (Fraction(1) - r) * (q ** n)
            g_n = Fraction(1) - a_n - b_n
            assert Fraction(0) < g_n < Fraction(1)
            for m in range(1, 5):
                w = (("s",) + ("a",) * n + ("b",)) * m
                got = run_pa(delta, q0, acc, w)
                expected = (a_n / (a_n + b_n)) * (Fraction(1) - g_n ** m)
                assert got == expected
        # Explicit witness > 99/100 for (1/2, 2/3, 1/3)
        if (r, p, q) == (Fraction(1, 2), Fraction(2, 3), Fraction(1, 3)):
            n, m = 8, 6000
            a_n = r * (p ** n)
            b_n = (Fraction(1) - r) * (q ** n)
            g_n = Fraction(1) - a_n - b_n
            exact_val = (a_n / (a_n + b_n)) * (Fraction(1) - g_n ** m)
            assert exact_val > Fraction(99, 100)


def combine_m_and_d(
    m_states: list[str],
    m_alpha: list[str],
    q_m: str,
    f_m: set[str],
    delta_m: dict[tuple[str, str], dict[str, Fraction]],
    delta_d: dict[tuple[str, str], dict[str, Fraction]],
) -> tuple[list[str], list[str], str, set[str], dict[tuple[str, str], dict[str, Fraction]]]:
    d_states = ["D_s0", "D_T1", "D_T2", "D_rst", "D_q_acc", "D_q_rej"]
    d_alpha = ["D_s", "D_a", "D_b"]
    sel_a, sel_b = "SEL_M", "SEL_D"
    m_map = {s: f"M_{s}" for s in m_states}
    am_map = {c: f"M_{c}" for c in m_alpha}
    states = ["q0_prime"] + list(m_map.values()) + d_states
    alpha = list(am_map.values()) + d_alpha + [sel_a, sel_b]
    acc = {m_map[s] for s in f_m} | {"D_q_acc"}
    delta: dict[tuple[str, str], dict[str, Fraction]] = {}
    for ch in alpha:
        if ch == sel_a:
            delta[("q0_prime", ch)] = {m_map[q_m]: Fraction(1)}
        elif ch == sel_b:
            delta[("q0_prime", ch)] = {"D_s0": Fraction(1)}
        else:
            delta[("q0_prime", ch)] = {"D_q_rej": Fraction(1)}
    for s in m_states:
        for ch in alpha:
            if ch in am_map.values():
                orig_c = next(k for k, v in am_map.items() if v == ch)
                delta[(m_map[s], ch)] = {m_map[t]: p for t, p in delta_m[(s, orig_c)].items()}
            else:
                delta[(m_map[s], ch)] = {"D_q_rej": Fraction(1)}
    for ds in d_states:
        orig_s = ds[2:]
        for ch in alpha:
            if ch in d_alpha:
                orig_c = ch[2:]
                delta[(ds, ch)] = {f"D_{t}": p for t, p in delta_d[(orig_s, orig_c)].items()}
            else:
                delta[(ds, ch)] = {"D_q_rej": Fraction(1)}
    for st in states:
        for ch in alpha:
            assert sum(delta[(st, ch)].values(), Fraction(0)) == Fraction(1)
            assert all(v > 0 for v in delta[(st, ch)].values())
    return states, alpha, "q0_prime", acc, delta


def binarize(
    states: list[str],
    alpha: list[str],
    q0: str,
    acc: set[str],
    delta: dict[tuple[str, str], dict[str, Fraction]],
) -> tuple[list[str], list[str], str, set[str], dict[tuple[str, str], dict[str, Fraction]], dict[str, tuple[str, ...]]]:
    k = len(alpha)
    L = 1
    while (1 << L) < k:
        L += 1
    code: dict[str, tuple[str, ...]] = {}
    code_rev: dict[tuple[str, ...], str] = {}
    for i, c in enumerate(alpha):
        bits = tuple(str((i >> (L - 1 - j)) & 1) for j in range(L))
        code[c] = bits
        code_rev[bits] = c
    prefixes: set[tuple[str, ...]] = {()}
    for bits in code.values():
        for j in range(1, L):
            prefixes.add(bits[:j])

    b_states = list(states) + ["BIN_BOT"]
    node_name: dict[tuple[str, tuple[str, ...]], str] = {}
    for q in states:
        node_name[(q, ())] = q
        for p in sorted(prefixes):
            if p:
                nm = f"TRIE_{q}_{''.join(p)}"
                node_name[(q, p)] = nm
                b_states.append(nm)

    b_delta: dict[tuple[str, str], dict[str, Fraction]] = {}
    for b in ("0", "1"):
        b_delta[("BIN_BOT", b)] = {"BIN_BOT": Fraction(1)}
    for q in states:
        for p in prefixes:
            src = node_name[(q, p)]
            for b in ("0", "1"):
                pb = p + (b,)
                if len(pb) < L:
                    if pb in prefixes:
                        b_delta[(src, b)] = {node_name[(q, pb)]: Fraction(1)}
                    else:
                        b_delta[(src, b)] = {"BIN_BOT": Fraction(1)}
                else:
                    if pb in code_rev:
                        b_delta[(src, b)] = dict(delta[(q, code_rev[pb])])
                    else:
                        b_delta[(src, b)] = {"BIN_BOT": Fraction(1)}
    for st in b_states:
        for b in ("0", "1"):
            assert sum(b_delta[(st, b)].values(), Fraction(0)) == Fraction(1)
            assert all(v > 0 for v in b_delta[(st, b)].values())
    return b_states, ["0", "1"], q0, set(acc), b_delta, code


def check_lemma_2_and_binary() -> None:
    _, _, _, _, d1 = build_gadget_d(Fraction(1, 2), Fraction(2, 3), Fraction(1, 3))
    _, _, _, _, d2 = build_gadget_d(Fraction(1, 2), Fraction(1, 3), Fraction(2, 3))

    # 4 test automata M covering val=1 / val<1 and q_M in F_M / q_M not in F_M
    cases = [
        ("m_acc_eps", ["m0"], ["x"], "m0", {"m0"}, {("m0", "x"): {"m0": Fraction(1)}}),
        ("m_val1_noeps", ["m0", "m1"], ["x"], "m0", {"m1"}, {("m0", "x"): {"m1": Fraction(1)}, ("m1", "x"): {"m1": Fraction(1)}}),
        ("m_val_half", ["m0", "m1", "m2"], ["x"], "m0", {"m1"}, {
            ("m0", "x"): {"m1": Fraction(1, 2), "m2": Fraction(1, 2)},
            ("m1", "x"): {"m1": Fraction(1)},
            ("m2", "x"): {"m2": Fraction(1)},
        }),
        ("m_val_zero", ["m0"], ["x"], "m0", set(), {("m0", "x"): {"m0": Fraction(1)}}),
    ]
    for name, ms, ma, qm, fm, dm in cases:
        for dname, dd in (("d1", d1), ("d2", d2)):
            st, al, q0, acc, delta = combine_m_and_d(ms, ma, qm, fm, dm, dd)
            assert len(st) == len(ms) + 7
            assert len(al) == len(ma) + 5
            # Check exact equality on all words of length <= 4
            for length in range(5):
                for w in itertools.product(al, repeat=length):
                    got = run_pa(delta, q0, acc, w)
                    if not w:
                        exp = Fraction(0)
                    elif w[0] == "SEL_M" and all(c.startswith("M_") for c in w[1:]):
                        exp = run_pa(dm, qm, fm, tuple(c[2:] for c in w[1:]))
                    elif w[0] == "SEL_D" and all(c in ("D_s", "D_a", "D_b") for c in w[1:]):
                        exp = run_pa(dd, "s0", {"q_acc"}, tuple(c[2:] for c in w[1:]))
                    else:
                        exp = Fraction(0)
                    assert got == exp, f"{name}/{dname} w={w}: {got} != {exp}"

            # Verify binary trie corollary preserves exact values on all codewords and 0 elsewhere
            bst, bal, bq0, bacc, bdelta, code = binarize(st, al, q0, acc, delta)
            assert bal == ["0", "1"]
            L = len(next(iter(code.values())))
            # Valid codeword sequences of length 0..2
            for ulen in range(3):
                for u in itertools.product(al, repeat=ulen):
                    enc: tuple[str, ...] = ()
                    for ch in u:
                        enc += code[ch]
                    assert run_pa(bdelta, bq0, bacc, enc) == run_pa(delta, q0, acc, u)
                    # Any strict nonempty prefix gives 0
                    if ulen >= 1:
                        for cut in range(1, L):
                            assert run_pa(bdelta, bq0, bacc, enc[:-cut]) == Fraction(0)
            # Exhaustive binary words up to length L+1
            code_set = set(code.values())
            for blen in range(L + 2):
                for bw in itertools.product(("0", "1"), repeat=blen):
                    if blen % L != 0:
                        assert run_pa(bdelta, bq0, bacc, bw) == Fraction(0)
                    else:
                        blocks = [bw[i : i + L] for i in range(0, blen, L)]
                        if not all(bl in code_set for bl in blocks):
                            assert run_pa(bdelta, bq0, bacc, bw) == Fraction(0)


def check_ast_zero_float() -> None:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for stmt in tree.body:
        if isinstance(stmt, ast.FunctionDef) and stmt.name == "check_ast_zero_float":
            continue
        for node in ast.walk(stmt):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"Float literal found: {node.value}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError("float symbol referenced")
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert alias.name != "math"


def main() -> None:
    check_ast_zero_float()
    check_sources()
    check_lemma_1()
    check_lemma_2_and_binary()
    print("PASS")


if __name__ == "__main__":
    main()
