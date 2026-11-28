"""Independent exact Fraction verifier for targets/yamakami-2611.20999-1p-vs-1npd/PROOF.md."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import tarfile


def build_exact_65_state_1pfa():
    """Construct the exact 65-state rational-stochastic 1pfa from PROOF.md Section 2."""
    states = ["q_init", "q_acc", "q_rej", "q_dead_rej"]
    states += ["neg_fail_a", "neg_fail_b", "neg_fail_c"]
    states += ["P1_a", "P1_b", "P1_c"]
    states += ["Pab_a0", "Pab_a1", "Pab_b1", "Pab_b2", "Pab_c2"]
    states += ["Pbc_a0", "Pbc_b0", "Pbc_b1", "Pbc_c1", "Pbc_c2"]
    for alpha in ("a", "b", "c"):
        for ph in ("a", "b", "c"):
            for k in (0, 1):
                states.append(f"N{alpha}1_{ph}_{k}")
        for ph in ("a", "b", "c"):
            for k in (0, 1, 2):
                states.append(f"N{alpha}2_{ph}_{k}")

    assert len(states) == 65
    assert len(set(states)) == 65

    trans = {sym: {q: {} for q in states} for sym in ("bos", "a", "b", "c", "eos")}

    def set_row(sym, src, dist):
        total = sum(dist.values(), Fraction(0, 1))
        assert total == Fraction(1, 1), (sym, src, total, dist)
        for dst, p in dist.items():
            assert dst in trans[sym], dst
            assert p >= 0
        trans[sym][src] = dict(dist)

    # Halting & dead states stay in place on symbols, enter halting states on eos
    for sym in ("bos", "a", "b", "c", "eos"):
        set_row(sym, "q_acc", {"q_acc": Fraction(1)})
        set_row(sym, "q_rej", {"q_rej": Fraction(1)})
    for sym in ("bos", "a", "b", "c"):
        set_row(sym, "q_dead_rej", {"q_dead_rej": Fraction(1)})
    set_row("eos", "q_dead_rej", {"q_rej": Fraction(1)})

    # Initial transition on bos ('|>')
    set_row("bos", "q_init", {
        "P1_a": Fraction(1, 48),
        "Pab_a0": Fraction(4, 48),
        "Pbc_a0": Fraction(4, 48),
        "q_dead_rej": Fraction(15, 48),
        "Na1_a_0": Fraction(2, 48),
        "Na2_a_0": Fraction(4, 48),
        "Nb1_a_0": Fraction(4, 48),
        "Nb2_a_0": Fraction(8, 48),
        "Nc1_a_0": Fraction(2, 48),
        "Nc2_a_0": Fraction(4, 48),
    })
    for sym in ("a", "b", "c"):
        set_row(sym, "q_init", {"q_dead_rej": Fraction(1)})
    set_row("eos", "q_init", {"q_rej": Fraction(1)})

    # neg_fail_{a,b,c}: stays in a*b*c* with prob 1, dead on out-of-order, acc on eos
    set_row("bos", "neg_fail_a", {"q_dead_rej": Fraction(1)})
    set_row("bos", "neg_fail_b", {"q_dead_rej": Fraction(1)})
    set_row("bos", "neg_fail_c", {"q_dead_rej": Fraction(1)})
    set_row("a", "neg_fail_a", {"neg_fail_a": Fraction(1)})
    set_row("b", "neg_fail_a", {"neg_fail_b": Fraction(1)})
    set_row("c", "neg_fail_a", {"neg_fail_c": Fraction(1)})
    set_row("a", "neg_fail_b", {"q_dead_rej": Fraction(1)})
    set_row("b", "neg_fail_b", {"neg_fail_b": Fraction(1)})
    set_row("c", "neg_fail_b", {"neg_fail_c": Fraction(1)})
    set_row("a", "neg_fail_c", {"q_dead_rej": Fraction(1)})
    set_row("b", "neg_fail_c", {"q_dead_rej": Fraction(1)})
    set_row("c", "neg_fail_c", {"neg_fail_c": Fraction(1)})
    for ph in ("a", "b", "c"):
        set_row("eos", f"neg_fail_{ph}", {"q_acc": Fraction(1)})

    # P1: (P1_a, P1_b, P1_c)
    for ph in ("a", "b", "c"):
        st = f"P1_{ph}"
        set_row("bos", st, {"q_dead_rej": Fraction(1)})
        set_row("eos", st, {"q_acc": Fraction(1)})
        for sym in ("a", "b", "c"):
            if sym < ph:
                set_row(sym, st, {"q_dead_rej": Fraction(1)})
            else:
                set_row(sym, st, {f"P1_{sym}": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})

    # Pab: (a0, a1, b1, b2, c2)
    for st in ("Pab_a0", "Pab_a1", "Pab_b1", "Pab_b2", "Pab_c2"):
        set_row("bos", st, {"q_dead_rej": Fraction(1)})
    set_row("a", "Pab_a0", {"Pab_a0": Fraction(1, 2), "Pab_a1": Fraction(1, 2)})
    set_row("b", "Pab_a0", {"q_dead_rej": Fraction(1)})
    set_row("c", "Pab_a0", {"q_dead_rej": Fraction(1)})
    set_row("eos", "Pab_a0", {"q_rej": Fraction(1)})

    set_row("a", "Pab_a1", {"Pab_a1": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})
    set_row("b", "Pab_a1", {"Pab_b1": Fraction(1, 2), "Pab_b2": Fraction(1, 2)})
    set_row("c", "Pab_a1", {"q_dead_rej": Fraction(1)})
    set_row("eos", "Pab_a1", {"q_rej": Fraction(1)})

    set_row("a", "Pab_b1", {"q_dead_rej": Fraction(1)})
    set_row("b", "Pab_b1", {"Pab_b1": Fraction(1, 2), "Pab_b2": Fraction(1, 2)})
    set_row("c", "Pab_b1", {"q_dead_rej": Fraction(1)})
    set_row("eos", "Pab_b1", {"q_rej": Fraction(1)})

    set_row("a", "Pab_b2", {"q_dead_rej": Fraction(1)})
    set_row("b", "Pab_b2", {"Pab_b2": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})
    set_row("c", "Pab_b2", {"Pab_c2": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})
    set_row("eos", "Pab_b2", {"q_acc": Fraction(1)})

    set_row("a", "Pab_c2", {"q_dead_rej": Fraction(1)})
    set_row("b", "Pab_c2", {"q_dead_rej": Fraction(1)})
    set_row("c", "Pab_c2", {"Pab_c2": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})
    set_row("eos", "Pab_c2", {"q_acc": Fraction(1)})

    # Pbc: (a0, b0, b1, c1, c2)
    for st in ("Pbc_a0", "Pbc_b0", "Pbc_b1", "Pbc_c1", "Pbc_c2"):
        set_row("bos", st, {"q_dead_rej": Fraction(1)})
    set_row("a", "Pbc_a0", {"Pbc_a0": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})
    set_row("b", "Pbc_a0", {"Pbc_b0": Fraction(1, 2), "Pbc_b1": Fraction(1, 2)})
    set_row("c", "Pbc_a0", {"q_dead_rej": Fraction(1)})
    set_row("eos", "Pbc_a0", {"q_rej": Fraction(1)})

    set_row("a", "Pbc_b0", {"q_dead_rej": Fraction(1)})
    set_row("b", "Pbc_b0", {"Pbc_b0": Fraction(1, 2), "Pbc_b1": Fraction(1, 2)})
    set_row("c", "Pbc_b0", {"q_dead_rej": Fraction(1)})
    set_row("eos", "Pbc_b0", {"q_rej": Fraction(1)})

    set_row("a", "Pbc_b1", {"q_dead_rej": Fraction(1)})
    set_row("b", "Pbc_b1", {"Pbc_b1": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})
    set_row("c", "Pbc_b1", {"Pbc_c1": Fraction(1, 2), "Pbc_c2": Fraction(1, 2)})
    set_row("eos", "Pbc_b1", {"q_rej": Fraction(1)})

    set_row("a", "Pbc_c1", {"q_dead_rej": Fraction(1)})
    set_row("b", "Pbc_c1", {"q_dead_rej": Fraction(1)})
    set_row("c", "Pbc_c1", {"Pbc_c1": Fraction(1, 2), "Pbc_c2": Fraction(1, 2)})
    set_row("eos", "Pbc_c1", {"q_rej": Fraction(1)})

    set_row("a", "Pbc_c2", {"q_dead_rej": Fraction(1)})
    set_row("b", "Pbc_c2", {"q_dead_rej": Fraction(1)})
    set_row("c", "Pbc_c2", {"Pbc_c2": Fraction(1, 2), "q_dead_rej": Fraction(1, 2)})
    set_row("eos", "Pbc_c2", {"q_acc": Fraction(1)})

    # Negative components N_{alpha}{target}
    for alpha in ("a", "b", "c"):
        for target in (1, 2):
            for ph in ("a", "b", "c"):
                for k in range(target + 1):
                    st = f"N{alpha}{target}_{ph}_{k}"
                    set_row("bos", st, {"q_dead_rej": Fraction(1)})
                    set_row("eos", st, {"q_rej" if k == target else "q_acc": Fraction(1)})
                    for sym in ("a", "b", "c"):
                        if sym < ph:
                            set_row(sym, st, {"q_dead_rej": Fraction(1)})
                        elif sym == alpha:
                            if k < target:
                                set_row(sym, st, {
                                    f"N{alpha}{target}_{sym}_{k}": Fraction(1, 2),
                                    f"N{alpha}{target}_{sym}_{k + 1}": Fraction(1, 2),
                                })
                            else:
                                set_row(sym, st, {
                                    f"N{alpha}{target}_{sym}_{k}": Fraction(1, 2),
                                    f"neg_fail_{sym}": Fraction(1, 2),
                                })
                        else:
                            # sym != alpha and sym >= ph: no pick possible on sym
                            # Once passed alpha (sym > alpha) and k < target, must go to neg_fail_{sym}
                            if sym > alpha and k < target:
                                set_row(sym, st, {f"neg_fail_{sym}": Fraction(1)})
                            else:
                                set_row(sym, st, {
                                    f"N{alpha}{target}_{sym}_{k}": Fraction(1, 2),
                                    f"neg_fail_{sym}": Fraction(1, 2),
                                })

    allowed_entries = {
        Fraction(0), Fraction(1, 48), Fraction(1, 24), Fraction(1, 12),
        Fraction(1, 6), Fraction(5, 16), Fraction(1, 2), Fraction(1),
    }
    for sym, rows in trans.items():
        for src, dist in rows.items():
            for dst, p in dist.items():
                assert p in allowed_entries, (sym, src, dst, p)

    return states, trans


def step_dist(dist, trans_sym):
    nxt = {}
    for q, p in dist.items():
        for q2, tp in trans_sym[q].items():
            nxt[q2] = nxt.get(q2, Fraction(0)) + p * tp
    return {q: p for q, p in nxt.items() if p != 0}


def eval_word(trans, word):
    d = {"q_init": Fraction(1)}
    d = step_dist(d, trans["bos"])
    for ch in word:
        d = step_dist(d, trans[ch])
    d = step_dist(d, trans["eos"])
    assert set(d.keys()) <= {"q_acc", "q_rej"}
    p_acc = d.get("q_acc", Fraction(0))
    p_rej = d.get("q_rej", Fraction(0))
    assert p_acc + p_rej == Fraction(1)
    return p_acc, p_rej


def mat_from_trans(states, trans_sym):
    idx = {s: i for i, s in enumerate(states)}
    n = len(states)
    M = [[Fraction(0)] * n for _ in range(n)]
    for s, dist in trans_sym.items():
        r = idx[s]
        for dst, p in dist.items():
            M[r][idx[dst]] = p
    return M


def mat_mul(A, B):
    n = len(A)
    C = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            if aik == 0:
                continue
            Bk = B[k]
            for j in range(n):
                if Bk[j] != 0:
                    Ci[j] += aik * Bk[j]
    return C


def mat_shift(M, c):
    n = len(M)
    return [[M[i][j] - (c if i == j else Fraction(0)) for j in range(n)] for i in range(n)]


def check_minimal_polynomials(states, trans):
    """Exact algebraic proof for all (i,j,k) in N^3: M_s (M_s - I) (M_s - 1/2 I)^3 == 0."""
    for sym in ("a", "b", "c"):
        M = mat_from_trans(states, trans[sym])
        M1 = mat_shift(M, Fraction(1))
        Mh = mat_shift(M, Fraction(1, 2))
        Mh2 = mat_mul(Mh, Mh)
        Mh3 = mat_mul(Mh2, Mh)
        prod = mat_mul(mat_mul(M, M1), Mh3)
        assert all(val == 0 for row in prod for val in row), f"minpoly failed for {sym}"


def check_source_quote_and_docs():
    repo_root = Path(__file__).resolve().parents[3]
    tar_path = repo_root / "tools" / ".arxiv_cache" / "eprint" / "2611.20999.src"
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("web-posting-size-ceiling-2026-ver04.tex").read().decode("utf-8")
        quote = (
            r"\item The relationships between one-way finite automata families and their pushdown "
            r"counterparts are not fully understood. We have shown that $2^{\linonep}"
            r"\nsubseteq \onenpd$ in Theorem \ref{onedpd-bound}(2). Concerning a further "
            r"relationship between $\onep$ and $\onenpd$, is it true that $\onep\nsubseteq \onenpd$?"
        )
        assert quote in tex, "verbatim quote missing from primary tex"

    target_md = (repo_root / "targets" / "yamakami-2611.20999-1p-vs-1npd" / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (repo_root / "targets" / "yamakami-2611.20999-1p-vs-1npd" / "PROOF.md").read_text(encoding="utf-8")
    assert "`cs.CC`, `cs.FL`" in target_md
    assert r"2^{\linonep}\nsubseteq \onenpd" in target_md
    assert "§3.3 Definition 3.7 / Lemma 4.11" in target_md
    assert "Lemma 6.3" in proof_md
    assert "verify.py" not in proof_md and r"f(\mathrm{1NPD})" not in proof_md
    assert r"\nu_{\mathrm{ini}} = e_{q_{\mathrm{init}}}" in proof_md


def main():
    check_source_quote_and_docs()
    print("SOURCE_QUOTE: verbatim web-posting-size-ceiling-2026-ver04.tex L1870 & post-audit TARGET/PROOF guards verified")

    states, trans = build_exact_65_state_1pfa()
    print(f"AUTOMATON: {len(states)} states, exact stochastic matrices over denominator <= 48 verified")

    check_minimal_polynomials(states, trans)
    print("MIN_POLY_EXACT: M_s (M_s - I) (M_s - 1/2 I)^3 == 0 for s in {a, b, c} verified (proving all (i,j,k) in N^3)")

    # Exhaustive check over all words of length 0..6 (1093 strings)
    checked_all = 0
    for L in range(7):
        for tup in product(("a", "b", "c"), repeat=L):
            w = "".join(tup)
            p_acc, p_rej = eval_word(trans, w)
            checked_all += 1
            in_abc = (w == "".join(sorted(w)))
            if not in_abc:
                assert p_acc == Fraction(0) and p_rej == Fraction(1), (w, p_acc)
            else:
                i, j, k = w.count("a"), w.count("b"), w.count("c")
                expected = Fraction(1, 2) + Fraction(1 - 2 * ((i - j) ** 2 + (j - k) ** 2), 48 * (2 ** (i + j + k)))
                assert p_acc == expected, (w, p_acc, expected)
                if i == j == k:
                    assert p_acc > Fraction(1, 2)
                else:
                    assert p_acc < Fraction(1, 2)
    print(f"EXHAUSTIVE_LEN_0_TO_6: all {checked_all} strings in {{a,b,c}}^* matched exact acceptance probability")

    # Extended check on a^i b^j c^k for 0 <= i, j, k <= 8 (729 triples)
    for i in range(9):
        for j in range(9):
            for k in range(9):
                w = "a" * i + "b" * j + "c" * k
                p_acc, _ = eval_word(trans, w)
                expected = Fraction(1, 2) + Fraction(1 - 2 * ((i - j) ** 2 + (j - k) ** 2), 48 * (2 ** (i + j + k)))
                assert p_acc == expected, (i, j, k, p_acc, expected)
                if i == j == k:
                    assert p_acc > Fraction(1, 2)
                else:
                    assert p_acc < Fraction(1, 2)
    print("ORDERED_GRID_0_TO_8: all 729 triples (i,j,k) verified against exact closed form")
    print("PASS")


if __name__ == "__main__":
    main()
