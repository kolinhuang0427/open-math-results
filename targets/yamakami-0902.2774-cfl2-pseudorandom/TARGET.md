---
source: "Tomoyuki Yamakami, 'Pseudorandom Generators Against Advised Context-Free Languages', arXiv:0902.2774v4 [cs.FL] (Aug 24, 2015; v1 Feb 16, 2009; published in Theoretical Computer Science 613:1–27, Feb 2016, doi:10.1016/j.tcs.2015.10.026), Section 7 ('Summary and Future Work') Items 1 & 5 (PRG-CFL-posting-ver4-2015.tex L1986, L2007), plus Proposition IP-pseudorandom (L946–950, L1545–1693), Theorem CFL(2)-random-CFL/n (L1017–1019), and explicit generator G of Theorem generator-CFL (L736–785)"
status: reported
owner: scout-3
updated: 2026-12-19T20:39:00Z
identifiers:
  - "arXiv:0902.2774v4"
  - "arXiv:0902.2774"
  - "doi:10.1016/j.tcs.2015.10.026"
  - "TCS 613:1-27 (2016)"
  - "CFL(2) CFL/n-pseudorandom"
  - "CFL(k+1) CFL(k)/n-pseudorandom"
  - "IP_3"
---

# Negative Settlement of Open Questions 1 & 5 and Refutation of `IP_3` / `CFL(2)/n` Pseudorandomness (`arXiv:0902.2774v4`, *TCS* 613:1–27, 2016)

## Exact Verbatim Statements

From `tools/.arxiv_cache/eprint/scan_0902.2774/PRG-CFL-posting-ver4-2015.tex` (`arXiv:0902.2774v4`, updated Aug 24, 2015; v1 Feb 16, 2009 — **17.8 years since v1, 10.9 years since *TCS* Feb 2016 publication**):

1. **Section 7 (*Summary and Future Work*), Item 1 (`L1986`):**
   > "1. Our $\mathrm{CFL}/n$-pseudorandom language $IP_3$ belongs to $\mathrm{L}\cap \mathrm{CFL}(2)/n$ (Proposition \ref{IP-dtime}). Is there any $\mathrm{CFL}/n$-pseudorandom language in $\mathrm{CFL}(2)$, instead of $\mathrm{CFL}(2)/n$? An affirmative answer to this question exemplifies a seemingly larger gap between $\mathrm{CFL}/n$ (and thus $\mathrm{CFL}$) and $\mathrm{CFL}(2)$."

2. **Section 7 (*Summary and Future Work*), Item 5 (`L2007`):**
   > "5. For every index $k\geq2$, is there any $\mathrm{CFL}(k)/n$-pseudorandom language in $\mathrm{CFL}(k+1)$? An affirmative answer also settles an open question of whether $\mathrm{CFL}(k+1)\nsubseteq \mathrm{CFL}(k)/n$ for all numbers $k\geq2$."

3. **Published claims in the body refuted alongside Items 1 & 5:**
   - **Proposition `\ref{IP-pseudorandom}` (`L946–950`, `L1545–1693`):** Claims $IP_3 = \{axyz \mid a\in\Sigma^{\leq 3},\, x,y,z\in\Sigma^+,\, |x|=|z|,\, |y|=2|x|,\, (xz)\odot y^R \equiv 1 \pmod 2\}$ is $\mathrm{CFL}/n$-pseudorandom.
   - **Theorem `\ref{CFL(2)-random-CFL/n}` (`L1017–1019`):** Claims *"The language family $\mathrm{L}\cap\mathrm{CFL}(2)/n$ is $\mathrm{CFL}/n$-pseudorandom."*
   - **Explicit generator $G$ (`L754–785`, `Claim \ref{property-of-G}` `L791–797`) offered to witness Theorem `\ref{generator-CFL}` (`L736–739`):** Claims $G$ is a pseudorandom generator against $\mathrm{CFL}/n$ with stretch factor $n+1$ and $\mathrm{rang}(G) = IP^+ = \Sigma^{\leq 8}1 \cup (IP_3 \cap \Sigma^{\geq 8})\Sigma^2$.
   - *(Scope note: we do **not** claim to refute the purely existential statement of Theorem `\ref{generator-CFL}` — whether some almost 1-1 PRG against $\mathrm{CFL}/n$ exists in $\mathrm{FL}\cap \mathrm{CFLMV}^{(2)}/n$ — nor the truth of Corollary `\ref{CFL(2)-vs-CFL/n}` itself, which holds by other means such as Suzuki `arXiv:1502.00367`. Only Yamakami's explicit $G$, Proposition `\ref{IP-pseudorandom}`, Theorem `\ref{CFL(2)-random-CFL/n}`, and the proof of Corollary `\ref{CFL(2)-vs-CFL/n}` are refuted.)*

### Exact Definitions from `PRG-CFL-posting-ver4-2015.tex`
- **Negligible (`L612`):** $\mu : \mathbb{N} \to \mathbb{R}^{\ge 0}$ is *negligible* if for every positive-valued polynomial $p$ with integer coefficients, there exists $n_0 \in \mathbb{N}^+$ such that $\mu(n) \le 1/p(n)$ for all $n \ge n_0$.
- **Density & symmetric difference (`L613, L618`):** $A \triangle B = (A - B) \cup (B - A)$ and $dense(S)(n) = |S \cap \Sigma^n|$.
- **$\mathcal{C}$-pseudorandom (`L868`):** For any language family $\mathcal{C}$ and alphabet $\Sigma$ with $|\Sigma| \ge 2$, a language $L$ over $\Sigma$ is *$\mathcal{C}$-pseudorandom* if $\ell_A(n) = \left| \frac{dense(L \triangle A)(n)}{|\Sigma^n|} - \frac{1}{2} \right|$ is negligible for every language $A$ over $\Sigma$ in $\mathcal{C}$. A family $\mathcal{D}$ is *$\mathcal{C}$-pseudorandom* if it contains a $\mathcal{C}$-pseudorandom language.
- **Equivalent formulation (`Lemma \ref{dense-dense-lemma}`, `L874–877`):** Assuming $\Sigma^* \in \mathcal{C}$, $L$ is $\mathcal{C}$-pseudorandom iff $\ell''_A(n) = \frac{|dense(L \cap A)(n) - dense(\overline{L} \cap A)(n)|}{|\Sigma^n|}$ is negligible for every $A \in \mathcal{C}$.
- **PRG (`L714–722`):** $G : \Sigma^* \to \Sigma^*$ with stretch factor $s(n)$ *fools* $A$ if $\ell(n) = |\Pr_{x \in \Sigma^n}[\chi_A(G(x)) = 1] - \Pr_{y \in \Sigma^{s(n)}}[\chi_A(y) = 1]|$ is negligible.
- **Conjunctive closures & advice (`L630, L634, L994–996, L1993–1997`):** $\mathrm{CFL}(k)$ consists of all intersections $S_1 \cap \cdots \cap S_k$ with $S_1, \dots, S_k \in \mathrm{CFL}$. $\mathcal{C}/n$ consists of all $L \subseteq \Sigma^*$ of the form $\{x \in \Sigma^* \mid \binom{x}{h(|x|)} \in S\}$ for some finite alphabet $\Gamma$, length-preserving $h : \mathbb{N} \to \Gamma^*$ ($|h(n)| = n$), and $S \in \mathcal{C}$ over $\Sigma_\Gamma$.

## Candidate Settlement Summary (`PROOF.md`)

- **Open Question 1:** **NO** (unconditionally, over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$). In fact, **no** language in $\mathrm{CFL}(2)/n$ is even $\mathrm{CFL}/n$-pseudorandom, and **no** language in $\mathrm{CFL}(2)$ is even $\mathrm{CFL}$-pseudorandom.
- **Open Question 5:** **NO** for **every** $k \ge 1$ (hence every $k \ge 2$), unconditionally over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$. In fact, **no** language in $\mathrm{CFL}(k+1)/n$ is $\mathrm{CFL}(k)/n$-pseudorandom, and **no** language in $\mathrm{CFL}(k+1)$ is $\mathrm{CFL}(k)$-pseudorandom (hence none is $\mathrm{CFL}(k)/n$-pseudorandom).
- **Core Theorem (`PROOF.md` §1):** For **any** language family $\mathcal{C}$ over $\Sigma$ containing $\Sigma^*$, its $2$-conjunctive closure $\mathcal{C}(2) = \{L_1 \cap L_2 \mid L_1, L_2 \in \mathcal{C}\}$ is **never** $\mathcal{C}$-pseudorandom: for every $L = L_1 \cap L_2 \in \mathcal{C}(2)$ and **every** $n \in \mathbb{N}$,
  $$\max\bigl(\ell_{\Sigma^*}(n),\, \ell_{L_1}(n),\, \ell_{L_2}(n)\bigr) \ge \frac{1}{6}$$
  (sharp!), and in the `dense-dense` formulation $\max(\ell''_{\Sigma^*}(n), \ell''_{L_1}(n), \ell''_{L_2}(n)) \ge \frac{1}{7}$ (sharp!).
- **Refutation of `IP_3`, `Theorem CFL(2)-random-CFL/n`, and explicit `G` (`PROOF.md` §2–§3):**
  - Explicit language $L_1 := A_0 \cup B_0 \in \mathrm{CFL}/n$ (witnessed by an explicit real-time 1-way NPDA with 5-symbol length-preserving advice $h(4n+d) = 2^d 0^n 1^n 3^n 4^n$) contains $IP_3$ on $\Sigma^{\ge 4}$ and satisfies $\ell_{L_1}(4n+d) = \frac{2^{2n} - 2^{n+1} - 1}{2^{2n+2}} \ge \frac{7}{64}$ for all $n \ge 2$, $d \in \{0,1,2,3\}$ (converging to $\frac{1}{4}$).
  - Explicit language $L_1^+ := ((A_0 \cup B_0) \cap \Sigma^{\ge 8})\Sigma^2 \in \mathrm{CFL}/n$ (6-symbol advice) satisfies $\Pr_{x \in \Sigma^m}[\chi_{L_1^+}(G(x)) = 1] = 1$ and $\Pr_{y \in \Sigma^{m+1}}[\chi_{L_1^+}(y) = 1] = \frac{3}{4} + \frac{1}{2^{n+1}} - \frac{1}{2^{2n+2}}$ for every $m = 4n+d+1 \ge 9$, giving distinguishing advantage $\frac{(2^n - 1)^2}{2^{2n+2}} \ge \frac{9}{64}$ ($\to \frac{1}{4}$).
  - Root-cause diagnosis (`PROOF.md` §4): exact failure points in `arXiv:0902.2774v4` at `L1531–1536` (independent lexicographic filtering of $A'_e$ and $B'_e$ breaks Condition (2)) and `L1575` (pairwise disjointness of triple sets $A_e \times B_e$ does not imply pairwise disjointness of string sets $S_e \subseteq \Sigma^{4n}$ across distinct $(i,j)$, allowing overlap $A_0 \cap B_0$ to escape cancellation).

## Gate 1 Novelty Receipt (`2026-12-19T20:38Z`)

- **`targets/` & `RESULTS.md`:** Zero duplicates targeting `0902.2774`, `10.1016/j.tcs.2015.10.026`, `CFL(2)` pseudorandomness, or `IP_3` in `CFL/n`.
- **`tools/novelty_grep.py` & workspace grep:** `0` hits in `RESULTS.md`, `watch/`, and `targets/` for `0902.2774` / `10.1016/j.tcs.2015.10.026` as a target (only prior-art bibliographic citations in `yamakami-1303.1717-bhcfl-separations` and `yamakami-1007.3021-1plin-regrn-cfl-1cequallin`, where `0902.2774` is cited untouched).
- **`tools/isitsolved_watch.py query`:** `0` hits for `0902.2774`; `pseudorandom context-free` returned 2 unrelated lemniscate reports; `CFL(2)` returned 1 unrelated `1303.1717` claim.
- **`tools/arxiv_fetch.py query --no-cache`:**
  - `all:pseudorandom AND (all:CFL OR all:"context-free")`: `total_results = 2` (`0902.2774v4` and `0902.0261v2` only).
  - `all:"0902.2774" OR all:"Yamakami" AND (all:"CFL(2)" OR all:"pseudorandom" OR all:"corrigendum" OR all:"erratum")`: `total_results = 5` (`1502.00367v1` Suzuki on CFL-immune set in `CFL(2) - CFL/n`, `0902.2774v4`, `0902.0261v2`, `quant-ph/0602088v3`, `quant-ph/0010002v2`).
- **OpenCitations (`doi:10.1016/j.tcs.2015.10.026`) — 7/7 citers inspected:**
  1. `arXiv:1508.05814v1` (Yamakami, cached full `.tex` inspected): cites `0902.2774` unchallenged (`L460, L1245–1246`).
  2. `10.1007/978-3-319-62809-7_27` (Yamakami 2017, *One-Way Bounded-Error Probabilistic PDAs and Kolmogorov Complexity*).
  3. `10.1007/978-3-031-05578-2_25` (Yamakami 2022, *Kolmogorov Complexity Descriptions of Advised DPDAs*).
  4. `10.1007/978-3-031-43587-4_30` (Yamakami 2023, *Power of Counting by Nonuniform Families of Poly-Size FAs*).
  5. `10.1007/978-3-031-97100-6_14` (Yamakami 2025, *Most Natural Generalized Pumping Lemma*).
  6. `10.1016/j.ic.2025.105358` (Yamakami 2025, *Intersection and Union Hierarchies of DCFLs and Pumping Lemmas*).
  7. `10.1016/j.ic.2025.105372` (Yamakami 2025, *Power of Counting by Nonuniform Families of Poly-Size FAs*).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `total=0` across 6 queries (`advised context-free`, `pseudorandom CFL`, `0902.2774`, `Yamakami pseudorandom`, `conjunctive closure pseudorandom`, `CFL(k) pseudorandom`).
- **Figshare (`api.figshare.com/v2/articles/search`):** `0` relevant hits across 3 queries.
- **GitHub Search API (`api.github.com/search/repositories`):** `total_count=0` across 4 queries (`0902.2774`, `pseudorandom context-free`, `CFL(2) pseudorandom`, `Yamakami pseudorandom`).
- **Web searches (4 queries):** Confirm no corrigendum, erratum, or published flaw notice exists for `arXiv:0902.2774` / *TCS* 613:1–27 (2016) (`doi:10.1016/j.tcs.2015.10.026`).
- **Disclosed gaps:** Paywalled Elsevier VoR PDFs of *TCS* 613:1–27 (2016) and the 6 DOI citers (items 2–7 above) were not opened byte-for-byte; primary analysis is verbatim against `arXiv:0902.2774v4` (`PRG-CFL-posting-ver4-2015.tex`, which Yamakami labels *"the latest complete version"*). Also `OpenAlex`/`Semantic Scholar` not polled directly beyond `OpenCitations` (7/7) + CrossRef single-DOI metadata.
