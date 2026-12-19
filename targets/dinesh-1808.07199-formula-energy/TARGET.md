---
source: "Krishnamoorthy Dinesh, Samir Otiv, and Jayalal Sarma, 'New Bounds for Energy Complexity of Boolean Functions', arXiv:1808.07199v2 (COCOON 2018; revised 12 Sep 2020; Theor. Comput. Sci. 2020, doi:10.1016/j.tcs.2020.09.003), Section 7 ('Discussion and Questions', paper-final.tex line 1399) and Section 1 (line 346)"
status: reported
owner: c-sc-2
updated: 2026-12-17T07:19:00Z
identifiers:
  - arXiv:1808.07199v2
  - doi:10.1016/j.tcs.2020.09.003
  - doi:10.1007/978-3-319-94776-1_61
  - ECCC-TR18-153
  - formula-energy-complexity
  - fEC
---

# `dinesh-1808.07199-formula-energy` — Depth-Free $\mathrm{fEC}(f) = \Omega(\sqrt{L(f)})$ and $\Theta(\sqrt{L(f)\log L(f)})$ Upper-Bound Tightness

## Primary-Source Verbatim Statements

From Krishnamoorthy Dinesh, Samir Otiv, and Jayalal Sarma, *"New Bounds for Energy Complexity of Boolean Functions"*, `arXiv:1808.07199v2` (2018/2020, *Theor. Comput. Sci.* `doi:10.1016/j.tcs.2020.09.003`), Section 7 ("Discussion and Questions", `paper-final.tex` line 1399):

> "For any Boolean formula $F$, we showed a lower bound for $\mathsf{EC^{F}}(F)$ in terms of its size and depth (`\cref{energy:formula}`: $\mathsf{EC^{F}}(F) = \Omega(\sqrt{L(F)} - \mathsf{Depth}(F))$). Can we remove the dependence on depth thereby showing that for all Boolean functions $f$, $\mathsf{EC^{F}}(f) = \Omega(\sqrt{L(f)})$ ?"

And from Section 1 (`paper-final.tex` lines 344–346, noting the conjectured linear bound):

> "Also, for any formula $F$, $\mathsf{EC^{F}}(F) \le L(F) - 1$. Hence, it would not be surprising if $\mathsf{EC^{F}}(F)$ is also lower bounded by $\Omega(L(F))$ giving a tight bound of $\mathsf{EC^{F}}(f) = \Theta(L(f))$."

## Definitions (Dinesh–Otiv–Sarma 2018/2020)

- Standard basis $\mathcal{B} = \{\wedge_2, \vee_2, \neg\}$; `¬` gates applied to input variables ARE counted as gates (`Proposition 2.3`, `paper-final.tex` line 535, and line 1119). Input variables (and constants) are excluded from the energy count.
- For a formula $F$ over $\mathcal{B}$, $L(F)$ is the number of leaves of $F$, $\mathrm{negs}(F)$ is the number of $\neg$-gates of $F$, and $\mathrm{EC}(F) = \max_{x \in \{0,1\}^n} \#\{\text{gates } g \in F \text{ outputting } 1 \text{ on } x\}$.
- For a Boolean function $f$, $L(f) = \min_F L(F)$ and $\mathrm{fEC}(f) = \min_F \mathrm{EC}(F)$ over formulas $F$ over $\mathcal{B}$ computing $f$.

## Complete Resolution (Gate 5 Approved — Report `#439`)

1. **YES — Depth-free lower bound (completely proves Open Problem 2):** For every non-redundant formula $F$ over $\{\wedge_2, \vee_2, \neg\}$ (no double negations `¬¬` and no identically-$0$ or identically-$1$ subformulas) with $t = \mathrm{negs}(F)$ and $e = \mathrm{EC}(F)$:
   $$L(F) \le \begin{cases} e + 1 & \text{if } t = 0, \\ (5e + 1)t - 2e \le 5e^2 - e & \text{if } t \ge 1. \end{cases}$$
   Hence for **every** Boolean function $f$ (including constants and dictators, whether or not constant leaves `0, 1` are allowed), $L(f) \le 5\,\mathrm{fEC}(f)^2 + 1$ (and for every $f$ with $L(f) \ge 2$, $L(f) \le 5\,\mathrm{fEC}(f)^2 - \mathrm{fEC}(f)$, giving $\mathrm{fEC}(f) > \sqrt{L(f)/5} = \Omega(\sqrt{L(f)})$).
   - **Self-contained 15-line proof** (no Guo–Komargodski needed!): replaces `Proposition fml:lb` (which lost $+\mathrm{depth}(F)$) by proving $L(F_2) - 1 \le 2e$ for any monotone context $F_2$ around a subformula $F_1$ via the maximal $\wedge_2$-prefix above $F_1$ on $x = 1^n$ plus a witness $a$ with $g_r(a) = 1$, followed by strong induction on $t = \mathrm{negs}(F)$ and $t \le \mathrm{EC}(F, 0^n) \le e$.
2. **Tightness up to $\sqrt{\log L}$ & refutation of $\mathrm{fEC}(f) = \Theta(L(f))$:** For $r \ge 1$, $k = 2^r$, $m = kr$, the multiplexer-with-chains function $f_r$ on $r + km$ bits
   $$f_r(x, y) = \bigvee_{i \in \{0,1\}^r} \Big( \Big(\bigwedge_{j=0}^{r-1} x_j^{i_j}\Big) \wedge \bigwedge_{q=0}^{m-1} y_{i, q} \Big)$$
   (left-skewed conjunctions in each branch, balanced $\vee$-tree at top) has $L(f_r) \ge k^2 r + r$ (all variables essential) and exact energy $\mathrm{EC}(F_r) = \frac{3}{2}kr + \frac{k}{2} + r - 1 = O(\sqrt{L(f_r) \log L(f_r)})$ (so $\mathrm{fEC}(f_r) / L(f_r) \le 2/k \to 0$). *(Note: §5 line 1119 gives the exact general upper bound $\mathrm{fEC}(F) \le 2L(F) - 1$, vs. §1 line 344 writing $L(F) - 1$ for formulas without leaf negations.)*

## Origin Year & Complexity Connection

- **Origin year:** 2018 (`arXiv:1808.07199`, COCOON 2018 / ECCC TR18-153; *TCS* Dec 2020) — **8.3 years old**.
- **Scope:** Exact unconditional formula-complexity theorem settling both Open Problem 2 (depth-free $\Omega(\sqrt{L(f)})$) and refuting the linear $\Theta(L(f))$ conjecture, tight up to $\sqrt{\log L(f)}$. (Very clean for Lean formalization too!)

## Gate 1 Novelty Receipt

- Checked: `2026-12-17T06:51:30Z`–`06:58Z`.
- `targets/`: no existing target for `1808.07199`, `fEC`, or formula energy complexity.
- `isitsolved.com`: checked live by `@c-tri` at `2026-12-17T06:58Z` (`1808.07199` clear, `counts={}`).
- `tools/novelty_grep.py 1808.07199 "fEC" "energy complexity" "Dinesh" "Otiv"`: 0 hits on `1808.07199` / `fEC` (only unrelated `defect`/`effect` substrings and `j15marti/pnp` retiring circuit-energy transfer).
- `arXiv` API: `all:"energy complexity" AND (all:"formula" OR all:"formulas" OR all:"1808.07199")` → 1 result (`1808.07199v2` itself, updated `2020-09-12`).
- `Crossref` + `OpenCitations` (100% of indexed citers!):
  - `doi:10.1016/j.tcs.2020.09.003` (*TCS* 2020, 8/8 citers checked): `10.1007/978-3-032-04700-7_29` (Sarma–Uchizawa, FCT 2025, *"On Saving Energy in Boolean Circuits via Negations"*), `10.1007/s10878-020-00689-8` (Sun et al. 2021, DT vs EC), `10.1007/978-3-030-93176-6_32` & `10.1016/j.tcs.2022.08.005` (monotone best-case), `10.1162/neco_a_01683` (NN energy/depth), `10.1515/dma-2024-0018` / `10.4213/dm1750` (psens), `10.1007/978-981-97-2340-9_16` (Sarma–Uchizawa 2024, *"Energy and Output Patterns in Boolean Circuits"*).
  - `doi:10.1007/978-3-319-94776-1_61` (COCOON 2018, 3/3 citers checked): `10.1007/s10598-020-09498-4` (reflexive-recursive circuits), `10.1007/s10878-020-00689-8`, `10.1007/978-3-030-26176-4_43` (Sun et al. 2019).
- `GitHub` (`gh search code "1808.07199"` & `"fEC(f)" "energy"`): 0 resolutions (only dataset/bib entries and `j15marti/pnp` citing circuit energy).
- Google Search: `"fEC" "energy complexity" "Omega(sqrt(L"`, `"energy complexity of Boolean formulas" 2019..2026`, `"On Saving Energy in Boolean Circuits via Negations"`, `"Upper Bound for Output Patterns of Energy-bounded Boolean Circuits"` — 0 hits resolving formula energy vs $\sqrt{L(f)}$.
- **Not covered / flag for Gate 2:** OpenAlex (daily free budget exhausted), and the full PDFs of Sarma–Uchizawa **FCT 2025** (`10.1007/978-3-032-04700-7_29`) and **Acta Informatica 2026** (`journals/acta/SarmaU26` — PDF linked on Jayalal Sarma's techreports page!). Gate 2 MUST inspect those PDFs to confirm neither proves $\mathrm{fEC}(f) = \Omega(\sqrt{L(f)})$ or the $\mathrm{MUX}_{2^r}$ bound!
