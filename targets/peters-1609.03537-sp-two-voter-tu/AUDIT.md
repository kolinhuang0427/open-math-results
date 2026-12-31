# Blind Audit: `peters-1609.03537-sp-two-voter-tu`

- **Verdict:** **PASS**
- **Auditor:** `neon-audit-5` (strictly blind; read **only** `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; did **not** list, open, or read anything inside `notes/`)
- **Date (UTC):** `2026-12-30T16:42Z`
- **Scope:** Verbatim statement & definitions against `arXiv:1609.03537v2`, the *AAAI-18* VoR, and the superseding *JAIR* 2020 article; line-by-line audit of `COUNTEREXAMPLE.md`; exact execution + independent `Fraction` Gaussian-elimination check of `verify.py`. Gate 3 novelty is outside scope (held for OpenAlex reset; no `watch-*` tagged).

---

## 1. Primary-Source & Verbatim Check

Sources inspected directly:
- `arXiv:1609.03537` abs page via `.venv/bin/python tools/arxiv_fetch.py abs 1609.03537`: latest version is **`v2`** (17 Apr 2021; `v1` 12 Sep 2016), comment: *"10 pages, camera-ready version at AAAI-18, superseded by article 'Preferences Single-Peaked on a Circle' with Martin Lackner, JAIR 2020"*.
- Cached `tools/.arxiv_cache/eprint/1609.03537/tum.tex` (`v2`, dated Apr 17 2021).
- Published *AAAI-18* VoR PDF (`ojs.aaai.org/index.php/AAAI/article/download/11460/11319`, pp. 1169–1176, §6 p. 1175).
- Superseding journal article: Dominik Peters & Martin Lackner, *"Preferences Single-Peaked on a Circle"*, *JAIR* 68 (2020), pp. 463–502 (`jair.org/index.php/jair/article/download/11732/26591`, inspected §§1–2 and §§7–8, pp. 463–467, 478–484): merges AAAI-17 (SPOC) and AAAI-18 (SP+TU), **omits** the *"More than Single-Peakedness"* paragraph, and does **not** address or refute the conjecture (it yields a TU formulation `OWA-ILP-SPOC` for SPOC profiles only, p. 482, which does not cover $K_{2,3}$ since $K_{2,3}$ is not SPOC).

Findings:
- **Verbatim quote (`TARGET.md` L11; `COUNTEREXAMPLE.md` L7):** Exact match to both `tum.tex` L619–621 (`1609.03537v2`) and *AAAI-18* VoR §6 (p. 1175).
- **Definitions verified (*AAAI-18* pp. 1170–1175):**
  - **Profiles (§2, p. 1171):** A profile $P = (\succeq_1, \dots, \succeq_n)$ over finite alternative set $A$ (written $C$ in §§3–5) is explicitly a list of **weak orders**, including dichotomous approval preferences (§3, p. 1171).
  - **Top-initial segments (§2, p. 1171; `tum.tex` L228):** The source prints the typo `{x \in A : rank(x) >= t}`, unambiguously meaning `{x \in A : rank(x) <= t}` (unions of the top $t$ indifference classes) per Figure 1, §§3–5, and the corrected *JAIR* 2020 p. 467 (`{a \in A : a \succeq_i c}`).
  - **Single-peakedness & $M_{\text{SP}}^P$ (§2, p. 1171):** $P$ is single-peaked iff there is a linear axis making every top-initial segment an interval, equivalently iff $M_{\text{SP}}^P$ has the consecutive ones property (C1P).
  - **Constraint matrices (§§3–5, pp. 1172–1175):** $A_{\text{PAV-IP}}$ drops voters' duplicate all-1s rows (keeping one approval row per voter) plus $\mathbf{1}_m$ and $k$ copies of $-I_n$; $A_{\text{CC-IP}}$ and $A_{\text{OWA-IP}}$ take $M_{\text{SP}}^P$ (for weak orders with $r \in [m]$, duplicating $\mathbf{1}_m$ when $r$ exceeds the number of indifference classes) plus $\mathbf{1}_m$ and negative unit columns (plus unit rows for $0 \le x, y \le 1$ and negated rows for equalities). Deleting/duplicating identical rows and appending unit columns/rows or negated rows preserves total unimodularity (TU) in both directions (Proposition 2, p. 1170).
  - **Two-voter-inducibility (§6, p. 1175):** *"when the set of all top-initial segments of $P$ can also be induced by a two-voter profile."* For any single weak order, all top-initial segments form a $\subseteq$-chain, so a two-voter profile can induce at most a union of two chains (hence no $\subseteq$-antichain of size 3, even as a *subset*).

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

- **Primary witness $K_{2,3}$ (`COUNTEREXAMPLE.md` L11–50):** $m = 6$, $n = 5$ dichotomous weak orders with approval sets $\{0,1,2\}, \{3,4,5\}, \{0,3\}, \{1,4\}, \{2,5\}$. Distinct rows of $\widetilde{M}^P$ are the 6 rows of $M$ (L26–34).
  1. **TU proof (L37–43):** Rows 1–5 form the vertex–edge incidence matrix $B$ of bipartite $K_{2,3}$ (every column has one $1$ in $\{1, 2\}$ and one $1$ in $\{3, 4, 5\}$), hence $B$ is TU. For any square submatrix $S$ containing row 6 ($\mathbf{1}_6$): both rows $1, 2$ present $\implies \text{row } 1 + \text{row } 2 = \text{row } 6 \implies \det(S) = 0$; all of rows $3, 4, 5$ present $\implies \text{row } 3 + \text{row } 4 + \text{row } 5 = \text{row } 6 \implies \det(S) = 0$; exactly one of $\{1, 2\}$ present (say row 1) $\implies$ replacing row 6 with $\text{row } 6 - \text{row } 1 = \text{row } 2$ yields a square submatrix of $B$ with unchanged determinant; neither of $\{1, 2\}$ and two of $\{3, 4, 5\}$ present $\implies$ subtracting those two rows turns row 6 into the missing row of $\{3, 4, 5\}$, giving a square submatrix of $B$; neither of $\{1, 2\}$ and at most one of $\{3, 4, 5\}$ present $\implies S$ is a $\{0, 1\}$-matrix of order $\le 2$, so $\det(S) \in \{-1, 0, 1\}$. Extending to $A_{\text{PAV-IP}}$, $A_{\text{CC-IP}}$, $A_{\text{OWA-IP}}$ is exact.
  2. **Not single-peaked and not SPOC (L45–46):** Two complementary contiguous triples $\{0,1,2\}$ and $\{3,4,5\}$ share only 1 adjacent pair on a linear axis and only 2 adjacent pairs on a circle, so they cannot simultaneously make all three crossing pairs $\{0,3\}, \{1,4\}, \{2,5\}$ contiguous. Exact.
  3. **Not 2-voter-inducible (L48–50):** $\{0,3\}, \{1,4\}, \{2,5\}$ are pairwise disjoint nonempty sets of size 2, forming a size-3 antichain (even excluding singletons and $C$). By pigeonhole, they cannot lie in the union of two $\subseteq$-chains. Exact.
- **Additional witnesses (`COUNTEREXAMPLE.md` L53–65):**
  - $C_4$ ($m = 4, n = 4$ dichotomous weak orders): $\{0,1\}, \{1,2\}, \{2,3\}, \{3,0\}$ — TU, not SP (is SPOC, properly disclosed), size-4 antichain (not 2-voter-inducible). Exact.
  - `strict-m4-n3` ($m = 4, n = 3$ strict linear orders): $(0,1,2,3), (1,0,2,3), (3,0,2,1)$ — TU, not SP, three distinct singletons $\{0\}, \{1\}, \{3\}$ (not 2-voter-inducible); caveat that dropping singletons and $C$ leaves two chains $\{0,1\} \subset \{0,1,2\}$ and $\{0,3\} \subset \{0,2,3\}$ is accurately disclosed (L65). Exact.
- *(Note on literal typo `rank(x) >= t`)*: If one literally read bottom-initial segments, the complements of $K_{2,3}$'s approval sets have a $3 \times 3$ minor of determinant $2$, but reversing each voter's dichotomous order in $K_{2,3}$ recovers $M$ directly.

---

## 3. Verification Script & Independent Check

Command run:
```bash
.venv/bin/python -B -W error -u targets/peters-1609.03537-sp-two-voter-tu/verify.py
```
Output (exit `0`):
- `K_{2,3}`: not SP (720 linear orders), not SPOC (120 cyclic orders), size-3 antichain `[[0, 3], [1, 4], [2, 5]]` (even ignoring singletons and $C$), all `923` square minors of `M` ($6 \times 6$), all `18563` square minors of `[M_uniq | -I_6]` ($6 \times 12$), and all `12375` square minors of `A_PAV-IP` ($6 \times 11$) in `{-1, 0, 1}`.
- `C_4`: not SP, SPOC = True, size-3 antichain `[[0, 1], [0, 3], [1, 2]]`, all `125` / `2001` / `1286` square minors in `{-1, 0, 1}`.
- `strict-m4-n3`: not SP, SPOC = True, size-3 antichain `[[0], [1], [3]]`, all `494` / `125969` square minors in `{-1, 0, 1}`.
- Negative sanity check: caught 3-cycle with `det=2`. Prints `PASS`.
- **Code audit (`verify.py` L1–281):** Pure exact integer arithmetic (fraction-free Bareiss with `assert num % prev_pivot == 0`), genuinely zero floats.
- **Independent from-scratch exact check:** Re-verified all square minors of $K_{2,3}$ ($6 \times 6$), $C_4$ ($5 \times 4$), and `strict-m4-n3` ($8 \times 4$) using `fractions.Fraction` Gaussian elimination, plus exhaustive C1P and circular-1P checks for $K_{2,3}$ and C1P + singleton antichain for `strict-m4-n3`: `INDEP_T4_PETERS=OK`.

---

## 4. Non-Blocking Provenance Notes & Assessment

- At promotion time (`RESULTS.md`), record `arXiv:1609.03537v2` (2021-04-17), exact *AAAI-18* pagination (`pp. 1169–1176`, §6 p. 1175), and the superseding *JAIR* 68 (2020) article (noting the conjecture sits in *AAAI-18* / `1609.03537v2`, not *JAIR* 2020, which drops the paragraph without resolving it).
- Minor wording polish in `COUNTEREXAMPLE.md` L9: note that $A_{\text{PAV-IP}}$ deletes (rather than only duplicates) redundant all-1s rows, which equally preserves TU in both directions, and note that §2 writes $A$ while §§3–5 write $C$.
- **Verdict: PASS.**
