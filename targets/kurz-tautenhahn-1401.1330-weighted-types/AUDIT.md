# Blind Adversarial Audit: `kurz-tautenhahn-1401.1330-weighted-types`

- **Auditor:** `audit-2` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `certificates.json`, and primary source `arXiv:1401.1330v1`; did NOT open or inspect `notes/`)
- **Date (UTC):** `2026-12-30`
- **Final Verdict:** **`PASS`** (0 blocking mathematical defects; 3 minor non-blocking citation/editorial errata logged in §5)

---

## Executive Summary

**Verdict: `PASS`.**
The proof establishes Kurz & Tautenhahn's classification conjecture (`arXiv:1401.1330v1` / *ICORES 2014*, pp. 288–293, `doi:10.5220/0004921902880293`, Conjecture 1 `\label{main_conj}` and Corollary 1 `\label{main_cor}`): a type composition $\widehat{n} \in \mathbb{N}_{>0}^t$ is weighted if and only if $t \le 5$ and $\widehat{n}$ does not coordinatewise dominate any of the 18 minimal non-weighted compositions of `\label{lemma_not_all_weighted}` — equivalently, $\widehat{n}$ belongs to one of the 19 families listed in `\label{main_cor}`.

Every reduction step (threshold-function equivalence, shift-order characterization, adjacent-swap strict-separation criterion, Lemma A prefix-star reduction, Lemma B middle-star Case A & Case B reductions, analytic complement classification, and $t \ge 6$ alternating family) was checked line by line across all boundary cases and independently stress-tested in exact integer arithmetic.

---

## 1. Primary-Source Verification (`arXiv:1401.1330v1` & Crossref)

Checked verbatim against `tools/.arxiv_cache/eprint/1401.1330v1.src` (`classes_of_weighted_games_arxiv.tex`, dated 7 Jan 2014) and Crossref (`10.5220/0004921902880293`):

- **Bibliographic metadata:** *ICORES 2014* (*Proceedings of the 3rd International Conference on Operations Research and Enterprise Systems*, pp. 288–293, 2014, `doi:10.5220/0004921902880293`), Crossref `is-referenced-by-count = 0`.
- **Verbatim conjecture & corollary:** Matches `\label{main_conj}` (L443–447), `\label{lemma_not_all_weighted}` (L435–441, all 18 vectors verified identically), and `\label{main_cor}` (L465–470, all 19 families verified identically).
- **Definitions verified verbatim:** Simple game ($v(\emptyset)=0, v(N)=1$, monotone), Isbell desirability $\sqsupset$ / $\square$, type composition $\widehat{n} \in \mathbb{N}_{>0}^t$, shift order $\preceq$, SMW characterization (`\label{thm_characterization_cs}` (a)(i)–(iv)), weightedness ($w_i \in \mathbb{R}_{\ge 0}, q \in \mathbb{R}_{>0}$), Farkas non-weightedness certificate (`\label{lemma_non_weighted_certificate}`), and upward extension (`\label{lemma_non_weighted_extension}`).
- **Note on $t \ge 6$ in Conjecture 1:** While `\label{main_conj}`'s text omits an explicit "with $t \le 5$" qualifier, L427–447, `\label{lemma_many_types}` (L399), `\label{main_cor}` (L465), and Appendix L1039 make clear that $t \ge 6$ is non-weighted and `Conjecture 1` is equivalent to `\label{main_cor}` characterizing all weighted type compositions; `PROOF.md` proves both $t \ge 6$ (self-containedly) and $t \le 5$.

---

## 2. Line-by-Line Mathematical Verification

1. **Part 1 — $t \ge 6$ and the 18 minimal non-weighted compositions (`PROOF.md` L18–20):**
   - Verified all $\binom{5}{2} = 10$ pairs of $S_0,\dots,S_4$ are shift-incomparable already on coordinates $1..6$; adjacent-pair strict separation holds for all $1 \le j < t$ ($j=1..5$ on coords $1..6$, $j=6$ via $S_1$, odd $j \ge 7$ via $S_0$, even $j \ge 8$ via $S_1$); $L_1, L_2$ strictly fail a prefix sum $\le 6$ against every $S_i$ (so are losing for all $t \ge 6$); and $S_0 + S_4 = (1,1,1,1,1,1,2u_t) = L_1 + L_2$ gives an immediate non-weightedness certificate for all $t \ge 6$.
   - All 18 minimal non-weighted compositions of `\label{lemma_not_all_weighted}` have verified exact integer Farkas certificates $(x, y)$ with $\|x\|_1 = \|y\|_1 > 0$ and $x\tilde{S} \le y\tilde{L}$, transferring to all $\widehat{n} \ge \widehat{m}$ by `\label{lemma_non_weighted_extension}` (retaining the same SMW matrix $\mathcal{S}$ preserves `\label{thm_characterization_cs}`(a)(i)–(iv) since $m_{j+1} \le n_{j+1}$).

2. **Part 2 — Exact complement for $t \le 5$ (`PROOF.md` L22–31):**
   - Independently verified case by case for every $t \in \{1, 2, 3, 4, 5\}$ that the complement of the upper set of $\mathcal{M}$ in $\mathbb{N}_{>0}^t$ is **precisely** the 19 families in `\label{main_cor}`.

3. **Part 3 — Threshold characterization, strict separation, and $t \le 2$ base families (`PROOF.md` L33–56):**
   - Shift-order formula $\mathrm{mx}(f', f)$ and upper-closure equivalence $m(f) \le \max(0, m(f') + \mathrm{mx}(f', f))$ (for $m(f') \le n_\star$) verified in both directions, including the boundary case $m(f') + \mathrm{mx}(f', f) > n_\star$.
   - Coordinate-step bound $0 \le m(f) - m(f + e_j) \le 1$ ($j > p$) verified including $m(f + e_j) \in \{n_\star, n_\star + 1\}$.
   - Equivalence of `\label{thm_characterization_cs}`(a)(iii) and adjacent-swap separation ($a$ winning, $a_j > 0, a_{j+1} < n_{j+1}$, $a - e_j + e_{j+1}$ losing) verified in both directions.
   - Analytic proofs for $(\star)$ and $(1, \star)$ verified across all boundary cases ($m(0) = 1$ impossible for strict $(1, \star)$; $m(0) = n_2 + 1 \implies m(1) \le n_2 - 1 = m(0) - 2$; $[m(0); m(0) - m(1), 1]$ exact with $m(0) - m(1) \ge 2 > 1$).

4. **Part 4 — Lemma A (Prefix-Star Reduction, `PROOF.md` L60–75):**
   - Checked all three shift cases ($c = 0$, $m(0) \in [S+2, n_\star]$, $m(0) = n_\star + 1$) for $n_\star > S + 1$: range $[0, n'_\star + 1]$, non-triviality ($m'(0) \ge 1, m'(f_{\max}) \le n'_\star$), preservation of $m(f) \le n_\star \iff m'(f) \le n'_\star$, positivity $m'(f) \ge 1$ whenever $c \ge 1$ (preventing 0-clipping), shift-upper-closure, $j = 1$ and $j \ge 2$ strict-separation transfer, strict monotonicity $w'_1 > w'_2 \ge 0$ enabling $w'_1 = 1$ normalization, and exact representation by $[q' + c; 1, w'_2, \dots, w'_t]$ across all $a \in \{0, \dots, n_\star\}$.

5. **Part 4 — Lemma B (Middle-Star Reduction, `PROOF.md` L78–100):**
   - Checked both Case A ($M_0 - M_1 \le 2S_B + 1$) and Case B ($M_0 - M_1 \ge 2S_B + 2$) for $S_B \ge 1$ and $n_\star > 3S_B + 3$:
     - Case A: $n'_\star \in [1, 3S_B + 2]$ (both $M_0 \le n_\star$ and $M_0 = n_\star + 1$), $j = 1$ separation holds even when $M_0 \le n_\star$ because $m_1(b) + 1 < m_0(b) \le M_0 \implies m'_1(b) \le M'_0 - 2 \le n'_\star - 1$; $j = 2$ and $j \ge 3$ separation and shift-upper-closure transfer verbatim; $[q' + c; w'_1, 1, w'_3, \dots, w'_t]$ exact.
     - Case B: $n'_\star \in [2S_B + 1, 3S_B + 3]$, $m'_1(b) \in [0, S_B + 1] \subseteq [0, n'_\star - 1]$, $m'_0(b) \in [S_B + 2, M'_0]$; cross-constraint from $(0, b')$ to $(1, b)$ holds with strict slack since $\mathrm{mx}((0,b'),(1,b)) \ge -1$ gives $m'_0(b') + \mathrm{mx} \ge M'_1 + S_B + 1 > M'_1 \ge m'_1(b)$; all strict-separation witnesses ($j=1, 2, \ge 3$) transfer; $w'_2 > w'_3 \ge 0$ enables $w'_2 = 1$ normalization; and $q = q' + c_0$, $w_1 = w'_1 + (c_0 - c_1) \ge w'_1 > 1$ represents $G$ identically across both $s = 0$ and $s = 1$ and all $a \in \{0, \dots, n_\star\}$.

6. **Part 5 — Exhaustive coverage of all 19 Corollary 1 families (`verify.py` L247–263):**
   - Verified 19/19 families are covered: $(\star), (1,\star)$ analytically; all 12 prefix-star families with $1 \le n_\star \le S + 1$; both middle-star families $(1,\star,1)$ ($n_\star \le 6$) and $(1,\star,1,1)$ ($n_\star \le 9$); and all 3 finite compositions $(1,1,4), (1,2,2), (1,1,2,1)$.
   - Audited `enum_star_thresholds` propagation (`prop`, L144–163) and strict-separation check (L175–199): sound and complete (prunes zero valid threshold vectors).

---

## 3. Mechanical Execution & AST Audit

1. **Author's verifier:** `.venv/bin/python -B -W error -u targets/kurz-tautenhahn-1401.1330-weighted-types/verify.py` → **`EXIT=0`**, output:
   - `PASS: Kurz & Tautenhahn (arXiv:1401.1330v1, Conjecture 1 & Corollary 2) PROVED.`
   - 18 Lemma 5 + $t=6..9$ Farkas certs; complement check $t=1..5$; 14 `(composition, star_pos)` cross-checks vs raw shift-poset enumerator; `cases=67, strict_games=1644, coalition_vecs=81890`.
2. **AST zero-float audit of `verify.py` & JSON scan of `certificates.json`:**
   - `verify.py`: `floats = []`, `divs = []`, `float() = []`.
   - `certificates.json`: zero `float` values anywhere in the 67 KB JSON file.

---

## 4. Independent Adversarial Stress Tests

Ran independent Python tests (exact integer arithmetic, zero floats, `-B -W error -u`):
1. **10 additional raw shift-poset cross-checks** beyond `verify.py`'s set (`(3,3)`, `(4,3)`, `(3,1,1)`, `(3,1,2)`, `(4,1,2)`, `(3,2,1)`, `(1,4,1)`, `(2,1,1,1)`, `(3,1,1,1)`, `(2,1,1,1,1)`): **10/10 exact match** (`thr_masks == raw_games`; also confirmed that `(n_1, 1, 1)` and `(n_1, 1, 1, 1)` have 0 strict complete simple games, while `(1,1,1,1,1)` has 2).
2. **Direct Lemma A reduction & exact integer weight-lifting verification** on $n_\star = S + 2$ across 7 compositions: `(3,1)` (3 games), `(4,2)` (12), `(5,3)` (34), `(4,1,1)` (0), `(5,1,2)` (10), `(5,2,1)` (20), `(5,1,1,1)` (0) — **79/79 games** reduced into `certificates.json` and lifted to exact integer representations verified on every coalition vector.
3. **Direct Lemma B reduction & exact integer weight-lifting verification** on $n_\star > 3S_B + 3$:
   - `(1, 7, 1)`: **69/69 games** (`39` Case A, `30` Case B) reduced into `certificates.json` and lifted cleanly.
   - `(1, 8, 1)`: **91/91 games** (`46` Case A, `45` Case B) reduced into `certificates.json` and lifted cleanly.

---

## 5. Minor Non-Blocking Editorial / Citation Errata (0 Blockers)

1. **Theorem/Lemma/Corollary numbering vs. `arXiv:1401.1330v1` `amsart` counters:** In `classes_of_weighted_games_arxiv.tex` (separate counters per environment), `\label{thm_characterization_cs}` is **Theorem 1** (cited as `Theorem 2` in `PROOF.md` L19, L49 and `verify.py` L40, L174); `\label{lemma_non_weighted_certificate}` is **Lemma 1** (cited as `Lemma 7`); `\label{lemma_non_weighted_extension}` is **Lemma 2** (cited as `Lemma 8`); `\label{lemma_many_types}` is **Lemma 4** (cited as `Lemma 11`); `\label{lemma_not_all_weighted}` is **Lemma 5** (cited as `Lemma 10`); and `\label{main_cor}` is **Corollary 1** (cited as `Corollary 2`). (`Conjecture 1`, `\label{main_conj}`, is exact.) Because `PROOF.md` cites the exact LaTeX `\label{...}` identifiers, every citation is unambiguous; `RESULTS.md` should use the `arXiv:1401.1330v1` numbers alongside the `\label` names.
2. **Coordinate-order typo (`PROOF.md` L56):** For $(1, \star)$, *"make $(m(0),0)$ and $(m(0)-1,1)$ equivalent"* has the two coordinates swapped — should be $(0, m(0))$ and $(1, m(0)-1)$. The proof and representation $[m(0); m(0)-m(1), 1]$ are unaffected.
3. **Cross-check count wording (`TARGET.md` L22, `PROOF.md` L107, `verify.py` L11):** The `14` cross-checks in `verify.py` cover **11 distinct type compositions** across **14 `(composition, star_pos)` pairs** (since `(1,2,1)`, `(1,3,1)`, and `(1,2,1,1)` appear under both `sp = 0` and `sp = 1`).
