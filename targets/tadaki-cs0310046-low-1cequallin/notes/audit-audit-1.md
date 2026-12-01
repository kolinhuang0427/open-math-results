# Gate 3 Blind Pro Adversarial Audit (`audit-1`) — `targets/tadaki-cs0310046-low-1cequallin/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-11-30`
- **Target:** `targets/tadaki-cs0310046-low-1cequallin/` (23-year-old open problem from Kohtaro Tadaki, Tomoyuki Yamakami, & Jack C. H. Lin, *"Theory of one-tape linear-time Turing machines"*, `arXiv:cs/0310046` / *Theoretical Computer Science* **411**(1):22–43, 2010)
- **Verdict:** **PASS** (`0` blocking defects; `1` bibliographic erratum in `TARGET.md` `L3` + `2` minor exposition nits + explicit Restivo–Reutenauer 1984 credit & paywalled Elsevier VoR disclosures to carry into `RESULTS.md`)

---

## 1. Blind Audit Methodology

I read the primary source `tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex` (`L450–628`, `L970–1040`, `L1770–2155`, `L2285–2305`, plus section numbering), `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-5-prior-art.md`, and `notes/novelty-gate2-watch-6.md`, and completed a full line-by-line adversarial mathematical audit **before** reading `notes/check-check-1.md` and `notes/indep_check_check-1.py`. Afterward, I read both `check-1` artifacts, directly executed both `verify.py` and `notes/indep_check_check-1.py`, and ran an independent external AST purity audit on both scripts.

---

## 2. Primary-Source & Prior-Art Verification (`web-posting-TYL-2009.tex`)

Checked verbatim against `tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex`:

- **Section numbering:** Section 7 (`L1759`, `Counting Computation`), Subsection 7.2 (`L1903`, `Counting Complexity Classes of Languages`) — exact match with `TARGET.md` `L3` and `PROOF.md` `L1`.
- **Exact model & definitions:**
  - Bi-infinite 1TM with start cell $0$ and strong linear time $\mathrm{Time}_M(x) \le c|x| + d$ ($c, d \in \mathbb{R}^{\ge 0}$, `L455–516`).
  - Many-one halting output block convention (`L978–999`): single contiguous non-blank block $y_p$ starting at cell $0$ with head at cell $0$ along every computation path $p$.
  - Relativized counting classes `(1-#LIN)_m^A`, `(1-GapLIN)_m^A` (`|{p : y_p \in A}| - |{p : y_p \notin A}|` over all paths $p$), and $\mathrm{low}_m\mathcal{C}$ (`L1978–1989`).
  - `1-C=LIN` (`L2006–2010`), `Lemma \ref{gaplin-gafrat}` (`1-GapLIN \subsetneqq \mathrm{GAF}_{rat}`, `L1831–1856`), `Theorem \ref{cequallin-slrateq}` (`L2024–2026`), and `Proposition \ref{nqp-character}` (`\mathrm{NQLIN}_{\mathbb{Q}} = \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}`, `L2292–2295`).
  - Verbatim open problem (`L2134–2143`): *"Unlike Corollary \ref{low-gaplin}, it is open whether $\reg = \low_{m}\onecequallin$."*
- **Prior art & Restivo–Reutenauer (1984) nuance:** Confirmed `watch-5` and `watch-6` receipts: zero prior resolutions of $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$ across 2003–Nov 2026 (`70` S2 citers, `43` OC DOIs, `81` Yamakami / `201` Tadaki arXiv papers). Restivo–Reutenauer (*JCSS* **29**(2):153–159, 1984) proved regularity of languages with complementary $\mathbb{Q}$-rational series supports (which via `Lemma gaplin-gafrat` implies Section 3's $1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN} \subseteq \mathrm{REG}$), while `PROOF.md` (`L9`) openly credits Restivo–Reutenauer, gives an independent self-contained commutative-algebra proof in Section 3, and proves the unbridged lowness chain in Sections 1–2.

---

## 3. Line-by-Line Mathematical Audit (`PROOF.md`, `L1–160`)

### Section 1 (`L13–39`): $\mathrm{REG} \subseteq \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$

- Extending a complete DFA $D$ over $\Sigma_2$ for $A$ to $\Gamma_M$ by routing every $\tau \in \Gamma_M \setminus \Sigma_2$ to a rejecting sink state handles non-$\Sigma_2$ output symbols cleanly, and checking $s_0 \in F_D$ on immediate $\square$ at cell $0$ handles $y_p = \lambda$ cleanly.
- Redirecting **both** halting states $q_{\mathrm{acc}}^M$ and $q_{\mathrm{rej}}^M$ of $M$ directly to $s_0$ preserves path multiplicity 1-to-1 (`#N(x) - #\overline{N}(x) = |{p : y_p \in A}| - |{p : y_p \notin A}| = f(x)`).
- Time bound check: starting with $|x|$ non-blank cells at $0, \dots, |x|-1$, within $t \le c|x| + d$ steps the rightmost non-blank cell has index $\le \max(|x|-1, t-1) < |x| + t$, so $|y_p| \le (c+1)|x| + d$. Scanning $y_p$ and halting on the first $\square$ adds $|y_p| + 1 \le (c+1)|x| + d + 1$ steps, yielding $\mathrm{Time}_N(x) \le (2c+1)|x| + 2d + 1 = O(|x|)$. **Airtight.**

### Section 2 (`L43–58`): $\mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$

- Trivial cases $A = \emptyset$ and $A = \Sigma^*$ lie in $\mathrm{REG} \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.
- For nontrivial $A$, picking fixed $c \notin A$ and $d \in A$: 2-branch $O(|x|)$ 1TM $M_1$ outputs $y_{p_1} = x$ on branch 1 and overwrites $x$ with $c$ returning to cell $0$ on branch 2 (using a temporary start-cell anchor symbol in $\Gamma$ so returning to cell $0$ works even when $c = \lambda$ and $|x| > 0$), giving $f_1(x) = 0 \iff x \in A$ ($-2$ otherwise). Symmetrically $M_2$ with $d \in A$ gives $f_2(x) = 0 \iff x \notin A$ ($+2$ otherwise). Thus $A, \overline{A} \in (1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN}$. **Airtight.**

### Section 3 (`L62–147`): $1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN} \subseteq \mathrm{REG}$

- **Section 3.1 (`L66–83`):** `Lemma \ref{gaplin-gafrat}` represents $f, g \in 1\text{-}\mathrm{GapLIN}$ ($A = \{f = 0\}$, $\overline{A} = \{g = 0\}$) by rational 1GPFAs $N_1$ (dim $d_1 \ge 1$) and $N_2$ (dim $d_2 \ge 1$) with $f(w)g(w) = 0$ for all $w \in \Sigma^*$.
- **Lemma A — Hilbert's Basis Theorem (`L89–95`):** Checked every step of the inline induction over $B[X]$: leading-coefficient ideal $L$, bounded-degree ideals $L_k$ ($0 \le k < D$), minimal-degree counterexample contradiction for both $d \ge D$ and $d < D$ (including $d = 0$), and equivalence with ACC and existence of maximal ideals in nonempty families. **Airtight.**
- **Lemma B — Finite prime decomposition of radical ideals (`L97–107`):** Checked that $R$ is the empty intersection ($m = 0$), $J_1 = \sqrt{J + Ra}$ and $J_2 = \sqrt{J + Rb}$ are radical ideals strictly containing $J$, and $F \in J_1 \cap J_2 \implies F^{k+\ell} \in J \implies F \in J$. **Airtight.**
- **Section 3.3 — Myhill–Nerode collapse (`L109–147`):**
  - Vanishing ideal $I = \{F \in R \mid \forall w \in \Sigma^*, F(p_w) = 0\}$ is radical and proper ($1(p_\lambda) = 1 \ne 0$), so $I = \bigcap_{r=1}^m \mathfrak{p}_r$ for finitely many proper prime ideals ($m \ge 1$, **independent of $z$**).
  - For each $w \in \Sigma^*$, $\mathfrak{m}_w = \ker(\mathrm{ev}_{p_w})$ is maximal (hence prime) and contains $\prod_{r=1}^m \mathfrak{p}_r \subseteq I$, forcing $\mathfrak{p}_{r(w)} \subseteq \mathfrak{m}_w$ for some $r(w) \in \{1, \dots, m\}$.
  - For any $z \in \Sigma^*$, the linear polynomials $F_z(X, U) = \sum_a (T_2(z)\eta_2)_a X_a$ and $G_z(X, U) = \sum_b (T_1(z)\eta_1)_b U_b$ satisfy $F_z(p_w) = g(wz)$ and $G_z(p_w) = f(wz)$ (exact match with $T_i(wz) = T_i(w)T_i(z)$), so $F_z G_z \in I \subseteq \mathfrak{p}_r$, forcing $F_z \in \mathfrak{p}_r$ or $G_z \in \mathfrak{p}_r$.
  - Whenever $r(w_1) = r(w_2) = r$, for every $z \in \Sigma^*$: $F_z \in \mathfrak{p}_r \implies g(w_1 z) = g(w_2 z) = 0 \implies w_1 z, w_2 z \notin A$; $G_z \in \mathfrak{p}_r \implies f(w_1 z) = f(w_2 z) = 0 \implies w_1 z, w_2 z \in A$. Hence $w_1 \equiv_A w_2$, bounding the Myhill–Nerode index by $m < \infty$, so $A \in \mathrm{REG}$. **Airtight.**

---

## 4. Direct Execution & AST Purity

Executed both verification scripts directly with `.venv/bin/python -u -B`:

1. **`targets/tadaki-cs0310046-low-1cequallin/verify.py` (`469` lines):**
   - `exit 0`, Suites 0–3 `PASS`, `ALL VERIFICATION SUITES PASS`.
   - Independent external AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.
2. **`targets/tadaki-cs0310046-low-1cequallin/notes/indep_check_check-1.py` (`464` lines):**
   - `exit 0`, `[1/3]`–`[3/3]` `PASS`, `ALL CHECKS PASSED` (explicit bi-infinite tape 1TM simulation of Sections 1–2 with extra tape symbols & $\lambda$ outputs, rational conjugated 3x3 & non-Abelian 1GPFA complementary-support dichotomy, and non-regular boundary).
   - Independent external AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.

---

## 5. Non-Blocking Polish Nits & Disclosures

Zero blocking defects. One bibliographic erratum (safe for `clerk` to fix in `TARGET.md` pre-commit), two optional exposition nits, and two disclosures for `RESULTS.md`:

1. **Bibliographic erratum (`TARGET.md` `L3`):** Change *Theoretical Computer Science* **411**(1), `pp. 255–292` (2010) to **`pp. 22–43` (2010)** (verified via Crossref `10.1016/j.tcs.2009.08.031`, OpenAlex `W2168431435`, and `arXiv:cs/0310046v3` `journal_ref`).
2. **Restivo–Reutenauer (1984) credit & scope disclosure (for `RESULTS.md`):** Explicitly note (matching `PROOF.md` `L9` and `watch-5`) that $1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN} \subseteq \mathrm{REG}$ also follows by combining Tadaki–Yamakami–Lin's `Lemma gaplin-gafrat` with Restivo–Reutenauer (*JCSS* **29**(2):153–159, 1984) on complementary supports of $\mathbb{Q}$-rational series; `PROOF.md` both gives a self-contained Hilbert-Basis / radical-prime-decomposition proof of Section 3 and proves the unbridged lowness inclusions (Sections 1–2) resolving $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$.
3. **Optional minor exposition nits (`PROOF.md` `L9`, `L51`):**
   - `L9`: `L127` uses the elementary lemma "a prime ideal containing a finite intersection of ideals contains one of them" (dual to prime avoidance; proved inline at `L127`).
   - `L51`: explicitly noting a temporary start-cell anchor symbol in $\Gamma$ clarifies returning to cell $0$ when $c = \lambda$ and $|x| > 0$.
4. **Paywalled Elsevier VoR disclosure (for `RESULTS.md`):** Carry forward `watch-5`/`watch-6`'s disclosure that the published Elsevier ScienceDirect PDF of *TCS* **411**(1):22–43 (2010, `doi:10.1016/j.tcs.2009.08.031`) is paywalled; verified verbatim against the accepted August 2009 journal-revision LaTeX source `web-posting-TYL-2009.tex` (`arXiv:cs/0310046v3`), Crossref/S2/OC/OA metadata, and citing arXiv eprints.

---

## Final Verdict

**PASS.** The affirmative settlement of $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) = 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$ (`arXiv:cs/0310046`, Section 7.2) is mathematically airtight, completely self-contained, faithful to the primary source, properly contextualized with respect to Restivo–Reutenauer (1984), and verified by independent zero-float test suites.
