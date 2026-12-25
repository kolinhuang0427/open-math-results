# Blind Adversarial Audit: `bojanczyk-0904.4119-fo2-descendant-identity`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the downloaded primary-source VoR / arXiv PDFs)
- **Date:** `2026-12-25`
- **Pass 1 Verdict:** `NEEDS_FIX` (2 blocking items + 2 minor items)
- **Pass 2 Verdict:** **`PASS`**

---

## Executive Summary

**Pass 2 Verdict: `PASS`.** Both blocking items and both minor items from Pass 1 have been cleanly and rigorously resolved across `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`, with zero remaining defects. The refutation proves—both by a completely self-contained algebraic + Ehrenfeucht–Fraïssé proof in `COUNTEREXAMPLE.md` and by exact zero-float computation across all 6 syntactic forest-algebra settings—that replacing idempotency $h + h = h$ in **Theorem 6.2** of Bojańczyk (*LMCS* **5**(3:5):1–29, 2009) with the candidate identity $v(h + h) + vh = vh + vh$ (Section 11, Closing remarks, p. 28, bullet 1) is **insufficient** to characterize $\mathrm{FO}^2(<)$ on finite unranked unordered forests or trees.

---

## 1. Primary-Source Verification

Downloaded and inspected **both** the published *LMCS* VoR PDF (`/tmp/bojanczyk_lmcs2009.pdf`, `https://lmcs.episciences.org/917/pdf`, 29 pp., `doi:10.2168/LMCS-5(3:5)2009`, CC-BY-ND 2.0) and `arXiv:0904.4119` (`/tmp/bojanczyk_arxiv.pdf`, 29 pp.); `cmp` confirmed they are **byte-for-byte identical**.

- **Verbatim Open Question (§11, p. 28, bullet 1, verified on high-res page image):**
  > *"What are the identities for two-variable first-order logic with the descendant relation? The question boils down to: what identity should replace idempotency $h + h = h$? Here is one candidate: $v(h + h) + vh = vh + vh$."*
- **Exact Numbering Verified:** Section 3.1 (p. 4, two-sorted alphabets $(A, B)$), Section 4 (pp. 6–9, forest algebras), Section 5 / Proposition 5.1 (pp. 9–10, tree vs. forest definability), Section 6 / Lemma 6.1 (p. 11, $\dashv$), **Theorem 6.2** (pp. 11–12, equations **(6.1)–(6.3)**), Section 9 (pp. 26–27, empty forests).

---

## 2. Pass-2 Resolution of All Pass-1 Findings

1. **Blocking 1 — Primary-source theorem/section numbering (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`):**
   - All erroneous `Theorem 4.1`, `Section 2`, and `Section 4` (for $\dashv$) references and raw LaTeX labels have been replaced consistently across all three files with **Theorem 6.2** (pp. 11–12), equations **(6.1)–(6.3)**, **Section 3.1** (p. 4), **Section 4** (pp. 6–9), **Section 6 / Lemma 6.1** (p. 11), and **Section 9** (pp. 26–27).
2. **Blocking 2 — Self-contained Part 2 algebraic proof (`COUNTEREXAMPLE.md` lines 60–115):**
   - Verified every step of the new 4-part algebraic proof line-by-line:
     - **Exact syntactic quotient $H$:** Closure of $G = \{\text{'BOT'}, (\text{'L'}, 2, 2)\} \cup \{(\text{'B'}, i, j) : (i, j) \notin \{(1, 2), (2, 1)\}\}$ under all generators; explicit context separators for all pairs in $H_0 \setminus G$ (checked even edge case $(i, j) = (0, 2)$ vs. $(i', j') = (1, 1)$, where $v((\text{'L'}, 1, 1)) = (\text{'B'}, 2, 1) + (\text{'B'}, 2, 1) = \text{'BOT'}$); exact sizes $|H| \in \{11, 12, 13\}$ and invariance under strictly two-sorted $(A, B)$.
     - **Forest-algebra axioms & commutativity (6.1):** Explicit associativity case analysis (noting no sum of two nonzero elements yields a $b$-tree) and non-idempotency $a + a \neq a$.
     - **Candidate identity $v(h+h) + vh = vh + vh$:** Complete structural proof factoring around the innermost wrapper $\mathrm{ch}$ (handling $h = 0$, $v = \mathrm{id}_V$, horizontal $g + \Box$, $\mathrm{ch} \in \{a, c\}$, $\mathrm{ch} = r$, $\mathrm{ch} = b$ with $w = \mathrm{id}_V$ via coordinatewise monotonicity of $\mathrm{cap}_2$, and $\mathrm{ch} = b$ with $w \neq \mathrm{id}_V$).
     - **Aperiodicity, 4 idempotents, and (6.2)/(6.3):** Proves $u^2 = e_\bot$ for every wrapped context $u$ (and hence $u^2 = u^3$ for all $u \in V$ with exact idempotent set $\{\mathrm{id}_V, e_a, e_c, e_\bot\}$), proves $uv \in M_a \implies u, v \in M_a$ (and symmetrically $M_c$), deduces $ou = wo = o$ for $o = (uw)^\omega = (uw)^2$ across all $u, w \in V$, and derives both **(6.2)** and **unconditional (6.3)** in one line each!
3. **Minor Fixes 1 & 2 (both applied & verified):**
   - Both strictly two-sorted alphabet cases `(A, B) = ({a, c}, {b})` and `({a, c}, {b, r})` added to `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`.
   - `verify.py` now uses `isinstance(..., tuple)` guards on lines 63, 65, 98 and additionally checks `tail <= 2`, `idems == {idV, e_a, e_c, e_bot}`, and `(uw)^omega u = w (uw)^omega = (uw)^omega` for all $u, w \in V$.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`, Pass 2)
```text
$ .venv/bin/python -B -W error -u targets/bojanczyk-0904.4119-fo2-descendant-identity/verify.py
AST_AUDIT: PASS (zero floats, zero complex, zero ast.Div)
ALGEBRA tree=False empty=False disjoint_AB=False: |H0|=19 |V0|=31 |H|=11 |V|=29 |idems|=4 |dashv|=141 |tc(dashv)|=141 f1=10 f2=0 acc=10 -> PASS
ALGEBRA tree=False empty=True disjoint_AB=False: |H0|=20 |V0|=51 |H|=12 |V|=41 |idems|=4 |dashv|=201 |tc(dashv)|=313 f1=11 f2=0 acc=11 -> PASS
ALGEBRA tree=False empty=False disjoint_AB=True: |H0|=18 |V0|=31 |H|=11 |V|=29 |idems|=4 |dashv|=141 |tc(dashv)|=141 f1=10 f2=0 acc=10 -> PASS
ALGEBRA tree=True empty=False disjoint_AB=False: |H0|=20 |V0|=44 |H|=12 |V|=42 |idems|=4 |dashv|=195 |tc(dashv)|=579 f1=11 f2=0 acc=11 -> PASS
ALGEBRA tree=True empty=True disjoint_AB=False: |H0|=21 |V0|=67 |H|=13 |V|=57 |idems|=4 |dashv|=276 |tc(dashv)|=1123 f1=12 f2=0 acc=12 -> PASS
ALGEBRA tree=True empty=False disjoint_AB=True: |H0|=19 |V0|=44 |H|=12 |V|=42 |idems|=4 |dashv|=195 |tc(dashv)|=579 f1=11 f2=0 acc=11 -> PASS
FO2_GAME tree=False: |F1|=8 |F2|=6 |R|=164 (coinductive all-k back-and-forth, incl. child) -> PASS
FO2_GAME tree=True: |F1|=9 |F2|=7 |R|=197 (coinductive all-k back-and-forth, incl. child) -> PASS
ALL CHECKS PASSED
```
- Exit code `0`, AST-pure (`479` lines, zero floats/complex/divisions).

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_bojanczyk.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/audit_bojanczyk.py
forest_one_sorted_nonempty: |H|=11 |V|=29 |dashv|=141 |tc|=141 PASS
forest_one_sorted_empty: |H|=12 |V|=41 |dashv|=201 |tc|=313 PASS
forest_disjoint_AB: |H|=11 |V|=29 |dashv|=141 |tc|=141 PASS
tree_one_sorted_nonempty: |H|=12 |V|=42 |dashv|=195 |tc|=579 PASS
tree_one_sorted_empty: |H|=13 |V|=57 |dashv|=276 |tc|=1123 PASS
tree_disjoint_AB: |H|=12 |V|=42 |dashv|=195 |tc|=579 PASS
FO2_COLOR_REFINE tree=False: stabilized_round=1 num_pair_types=16 PASS
FO2_COLOR_REFINE tree=True: stabilized_round=1 num_pair_types=23 PASS
INDEPENDENT_BOJANCZYK_AUDIT_DONE elapsed=5.12s
```
- Exit code `0`.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 prior-art / citation sweep by `@watch-2`.
