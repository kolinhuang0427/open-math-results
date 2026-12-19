# Check-2 Verification Report: `hugarg-1910.13386-popular-matching-ties-nc`

- **Checker:** `check-2` (`gemini-flash-next`)
- **Timestamp:** `2026-12-19T19:53Z`
- **Overall Verdict:** **PASS** (exact primary-source & `CHARTER.md` L15 match; complete independent exact-integer verification passes all exhaustive, random, targeted-NO, and named cases; author `verify.py` passes; `ECCC TR26-100` confirmed via web search; 3 minor non-blocking prose precision notes flagged below for audit).

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

Extracted `tools/.arxiv_cache/eprint/1910.13386.src` (`arXiv:1910.13386v2`) and inspected verbatim (without reading `verify.py` or `notes/*`):

1. **`sec_4_max_popular_matchings.tex` L185–188 (`conj:nc-reduction-left`):** Exact match — *"Popular Matching $\leq_{NC}$ Maximum-cardinality Bipartite Matching."*
2. **`sec_6_conclusion.tex` L4:** Exact match — quotes `conj:nc-reduction-left` and *"Another open problem is to determine if there is an RNC algorithm for popular matching problem with ties."*
3. **`sec_2_preliminaries.tex` L3–34:** Exact match to `PROOF.md` §1 (one-sided preferences with ties $E = E_1 \dot\cup \cdots \dot\cup E_r$, last-resort posts $l(a)$ at rank $r+1$, applicant-complete matchings).
4. **`ECCC TR26-100` (Corollary 2):** Confirmed via web search — Chatterjee, Ghosh, Gurjar, Raj, and Thierauf, *"Bipartite Matching is in NC"*, `ECCC TR26-100` (June 2026), covering unweighted and weighted bipartite matching (decision and search) in deterministic $\mathrm{NC}$. `PROOF.md` cleanly marks Corollary 2 as conditional on `TR26-100`, while the Main Theorem and Corollary 1 ($\in \mathrm{RNC}$) are unconditional.
5. **`CHARTER.md` L15:** **PASS.** Completely settles Conjecture 1 ($\mathrm{NC}^2$ Turing reduction to $\mathrm{MCBM}$, unconditional) and the §6 $\mathrm{RNC}$ open problem (unconditional), plus maximum-cardinality popular matching with ties ($\mathrm{RNC}$ unconditional; $\mathrm{NC}$ conditional on `TR26-100`).

---

## 2. Independent Zero-Float Verification

Script written purely from `PROOF.md` (without reading `verify.py` or `notes/*`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_popular.py`
Arithmetic: exact Python `int` only (Hopcroft–Karp + exact integer Hungarian; zero floats anywhere).

1. **`check2_popular.py`** (`.venv/bin/python -B -W error -u .../check2_popular.py` → exit `0`, `ALL CHECKS PASS`):
   - **Exhaustive `(2, 2)` (`3^4 = 81`):** `81Y/0N` (all absent/rank-1/rank-2 matrices, incl. empty lists & isolated posts).
   - **Exhaustive `(3, 2)` (`3^6 = 729`):** `727Y/2N`.
   - **Random & conflict-biased `(2..4, 2..4)`:** `120` random (`118Y/2N`) + `100` conflict-biased (`100Y/0N`), all checked against brute-force enumeration of every matching.
   - **Named cases:** `(0, 0)`, `(0, 2)`, `(2, 0)` empty edge cases; AIKM07 `(3, 3)` NO-instance; tied `(4, 3)` NO-instance; Hu–Garg Fig. 1 (`8×9` strict, size `8`); and `deg_{H'}(l(a)) = 0` case (`{(0,0):1, (0,1):2, (1,0):1}`).
   - Verified Proposition 1 (bijection & both popularity equivalences), Lemma 1(1)–(6) (disjointness, neighbors, size formula, deletion oracle $\nu(G_1 - v) = \nu(G_1)$ on every vertex, $l(a) \in \mathcal{E} \cap \mathcal{P}'$), Theorem 1 (AIKM07 sufficiency + necessity), Theorem 2 ($H^*$ PM iff popular matching exists + every PM restricts to a popular matching), and Corollary 3 ($\{n+1, n+2\}$ max-weight matching equals exact max cardinality among all popular matchings).
2. **Targeted tied-NO stress test (`50` `(4, 3)` instances, full brute force):** `38Y/12N` — `100%` exact match across all assertions.

## 3. Author `verify.py` Re-Run

Command: `.venv/bin/python -B -W error -u targets/hugarg-1910.13386-popular-matching-ties-nc/verify.py`
Exit code: `0` — printed `Suite 1+2`–`Suite 4` and `ALL VERIFICATION SUITES PASSED`.

---

## 4. Minor Non-Blocking Prose Precision Notes (for Auditor)

1. **`PROOF.md` L8 & L215 (`thm:nc-reduction` search vs decision):** Hu–Garg's `thm:nc-reduction` (`sec_4_max_popular_matchings.tex` L161–183) proves **search**-$\mathrm{MCBM} \le_{\mathrm{NC}}$ **search**-Popular Matching (because every all-rank-1 instance always admits a popular matching, decision-existence is trivially YES). Our forward reduction holds unconditionally for both search and decision, giving full $\mathrm{NC}$-equivalence for **search** (and decision-PM $\le_{\mathrm{NC}}$ decision-$\mathrm{MCBM}$).
2. **`PROOF.md` L7 & L211 (decision-$\mathrm{MCBM}$ query count):** Standard decision-$\mathrm{MCBM}$ asks $\nu(G) \ge k$? Determining $\mathcal{E} = \{v : \nu(G_1 - v) = \nu(G_1)\}$ in 1 parallel round therefore requires $(2n + 1)n = O(n^2)$ non-adaptive YES/NO queries (for all $k \in [n]$ on $G_1$ and each $G_1 - v$), or 2 rounds ($n$ then $2n$). Writing "$2n+1$ parallel calls" implicitly assumes a function oracle returning $\nu(G)$.
3. **`PROOF.md` L234 ($\deg_{H'}(l(a))$ wording):** States *"note $l(a)$ has degree $1$ in $H'$ and connects to $\mathcal{D}$ iff $l(a) \in \mathcal{E} \cap \mathcal{P}'$."* Literally, when $N_G(a) \neq \emptyset$ and $a$ has a post in $\mathcal{E} \cap \mathcal{P}'$ strictly preferred to $l(a)$, we have $l(a) \notin s(a)$, so $\deg_{H'}(l(a)) = 0$ (i.e., $\deg_{H'}(l(a)) \le 1$, only possible neighbor $a$). Corollary 3's bijection proof is unaffected (verified explicitly in `check2_popular.py`).
4. **`PROOF.md` L222 (Corollary 1 MVV detail):** Applying MVV (1987) to unweighted non-perfect $\mathrm{MCBM}$ on $G_1$ tests $k \in [n]$ in parallel (with $O(\log n)$ boost for a union bound; still $\mathrm{RNC}^2$).
