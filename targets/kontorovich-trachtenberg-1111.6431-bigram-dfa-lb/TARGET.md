---
slug: kontorovich-trachtenberg-1111.6431-bigram-dfa-lb
title: "Exact Asymptotic Growth Rate of the Minimum DFA for Bigram-Uniquely-Decodable Strings"
status: reported
reported_utc: "2026-12-29T03:17:52Z"
owner: scout-3
updated: 2026-12-28T18:45:00Z
source: "Aryeh Kontorovich and Ari Trachtenberg, Unique decodability of bigram counts by finite automata, arXiv:1111.6431v1 (Nov 2011; published as Deciding unique decodability of bigram counts via finite automata, J. Comput. Syst. Sci. 80(2):450–456, Mar 2014, doi:10.1016/j.jcss.2013.09.003)"
identifiers:
  - "arXiv:1111.6431v1"
  - "doi:10.1016/j.jcss.2013.09.003"
  - "doi:10.1016/j.jcss.2007.10.004"
tags: ["automata-theory", "state-complexity", "formal-languages", "dfa-lower-bound", "myhill-nerode", "candidate"]
---

# Exact Growth Rate of the Minimum DFA for $L_{\mathrm{uniq}}$ (`arXiv:1111.6431v1` §5)

- **Source:** Aryeh Kontorovich and Ari Trachtenberg, *Unique decodability of bigram counts by finite automata*, `arXiv:1111.6431v1` (submitted `2011-11-28`, `15.1` yrs; published in *J. Comput. Syst. Sci.* **80(2)**, pp. 450–456, Mar 2014, `doi:10.1016/j.jcss.2013.09.003`).
- **Scope check:** `15.1`-year-old `cs.FL` automata/state-complexity open problem, full settlement with pure-stdlib, AST-self-audited `verify.py`.

## Verbatim Problem Statement (`1111.6431.src`, Section 5 `Discussion`)

> "We have also shown that the minimum DFA has $2^{f(|\Sigma|)}$ states, where
> $$n - 1 \le f(n) \le C n \log n$$
> for some universal constant $C$. The exact growth rate of $f(n)$ is an intriguing open problem."

Here, for an $n$-element alphabet $\Sigma_n$ with a fresh delimiter $\# \notin \Sigma_n$, $\Phi : \#\Sigma_n^*\# \to \mathbb{N}^{(\Sigma_n \cup \{\#\})^2}$ maps each delimited string to its vector of overlapping bigram counts, $L_{\mathrm{uniq}} = \{w \in \Sigma_n^* : \Phi^{-1}(\Phi(\#w\#)) = \{\#w\#\}\}$, and $M_{\min}(\Sigma_n)$ denotes the minimum DFA recognizing $L_{\mathrm{uniq}}$, with $|M_{\min}(\Sigma_n)| = 2^{f(n)}$ (i.e. $f(n) = \log_2 |M_{\min}(\Sigma_n)|$).

The source paper's existing bounds are:
- Lower bound (`Theorem \ref{thm:lb}`): $|M_{\min}(\Sigma_n)| \ge 2^{n-1}$ (so $f(n) \ge n - 1$).
- Upper bound (`Eq. \eqref{eq:lia08}`, citing Qiang Li & Huimin Xie, *J. Comput. Syst. Sci.* **74(5)**:870–874, 2008, `doi:10.1016/j.jcss.2007.10.004`; note `1111.6431v1` spells the first author "Lia"):
  $$|M_{\min}(\Sigma_n)| \le 2^n (n+1)(n+1)^{n+1}.$$

## Result Summary

We settle the exact leading asymptotic growth rate of $f(n)$:

1. **Theorem 1 (Factorial Lower Bound, 100% self-contained):** For every integer $n \ge 1$,
   $$|M_{\min}(\Sigma_n)| \ge n!,$$
   and moreover $|M_{\min}(\Sigma_n)| \ge n! + 1$ for every $n \ge 3$ (while $|M_{\min}(\Sigma_1)| = 1$, $|M_{\min}(\Sigma_2)| = 15$, $|M_{\min}(\Sigma_3)| = 84$).
   The proof exhibits all $n!$ permutations of $\Sigma_n$ as pairwise Myhill–Nerode distinguishable with respect to $L_{\mathrm{uniq}}$ using length-$2$ suffixes $ab$ ($a \neq b$): for any permutation $u$ and distinct $a, b \in \Sigma_n$, $uab \in L_{\mathrm{uniq}} \iff \mathrm{pos}_u(b) \le \mathrm{pos}_u(a) + 1$ (Lemma 1), and the non-adjacent order relation $\{(a, b) : \mathrm{pos}_u(b) \ge \mathrm{pos}_u(a) + 2\}$ uniquely determines every permutation $u$ for $n \ge 3$ (Lemma 2).

2. **Corollary (Exact Leading Asymptotic of $f(n)$):** Combining Theorem 1 with the Li–Xie (2008) upper bound $|M_{\min}(\Sigma_n)| \le 2^n (n+1)(n+1)^{n+1}$ (Eq. (1) of `arXiv:1111.6431v1`), we obtain for all $n \ge 1$:
   $$n! \le |M_{\min}(\Sigma_n)| \le 2^n (n+1)^{n+2},$$
   hence for $f(n) := \log_2 |M_{\min}(\Sigma_n)|$ and all $n \ge 1$:
   $$n \log_2 n - (\log_2 3)\, n \le f(n) \le n \log_2 n + n + 2 \log_2 n + \log_2 12$$
   (and using $n! \ge (n/e)^n$ and $(1+1/n)^{n+2} \le e^3$, $n \log_2 n - (\log_2 e)\, n \le f(n) \le n \log_2 n + n + 2\log_2 n + 3\log_2 e$). Thus:
   $$\lim_{n \to \infty} \frac{f(n)}{n \log_2 n} = 1, \qquad f(n) = (1 + o(1))\, n \log_2 n = n \log_2 n + O(n),$$
   completely closing the $\Theta(n)$ vs. $\Theta(n \log n)$ gap and pinning down the exact leading constant $1$ of $f(n)$.

## Gate 1 Novelty Receipt (`2026-12-28T18:37Z`–`18:45Z`)

- **Local dedup:** `ls targets/ | grep -iE "1111\.6431|bigram|kontorovich|lia.*xie|snippet|luniq"` → `0` hits.
- **`tools/novelty_grep.py`:** `"1111.6431" "bigram" "uniquely decodable" "Kontorovich"` → `22` lines across `21/1133` files (all unrelated: Bourgain–Kontorovich, prefix-free codes).
- **`tools/isitsolved_watch.py query "bigram" --no-fail`:** `counts={}` (`0` hits).
- **`tools/arxiv_fetch.py query`:**
  - `'all:"bigram" AND all:"uniquely decodable"'` → `1` hit (`1111.6431v1` itself).
  - `'au:Kontorovich AND (all:"unique decodability" OR all:"bigram")'` → `2` hits (`1111.6431v1`, `1204.3293v1`).
  - Inspected `tools/.arxiv_cache/eprint/1204.3293.src` directly: `1204.3293` develops an online linear-time algorithm and does **not** prove any DFA lower bound (its `exp(Omega(|Sigma| log |Sigma|))` line cites `LiX08` with `\Omega` instead of `O`, and its conclusion contains a commented-out copy of `1111.6431`'s open-problem paragraph).
- **Crossref (`-H "User-Agent: open-math/1.0"`):**
  - `10.1016/j.jcss.2013.09.003` (*JCSS* 80(2), Mar 2014): `is-referenced-by-count: 1`.
  - `10.1016/j.jcss.2007.10.004` (Li & Xie, *JCSS* 74(5), Aug 2008): `is-referenced-by-count: 6`.
  - Note: Crossref `filter=cites:` route rejected as invalid filter.
- **Semantic Scholar citations (retrieved cleanly):**
  - `ARXIV:1111.6431` → `0` citations.
  - `DOI:10.1016/j.jcss.2013.09.003` → `3` citations: Kumar et al. (2015, VANET PKI), *Two Applications of Parallel FSM Execution* (2017), *Say it ain't so... deniable encryption* (2014) — none addresses $|M_{\min}(\Sigma_n)|$.
  - `DOI:10.1016/j.jcss.2007.10.004` (Li & Xie 2008) → `14` citations, including `1204.3293` (inspected above), `FiltserJKT13` (ISIT 2013), `JinKT13` (ITA 2013, online linear-time algorithm), `KontorovichT12` (ISIT 2012, string reconciliation), and biology/CVTree papers — none improves the $2^{n-1}$ DFA lower bound.
- **Zenodo (`q=1111.6431 OR "bigram counts" "unique decodability"`):** `5` hits inspected (`24579646`, `6996129`, `20613272`, `24560649`, `25552400` — all unrelated; `25552400` studies permutations generated by cyclic scans of a transposition and a long cycle with prescribed bigram counts, not DFA state complexity of $L_{\mathrm{uniq}}$).
- **GitHub:** `0` repos for `"1111.6431"` or `"unique decodability of bigram"`.
- **`search_web`:** Queried `1111.6431`, `10.1016/j.jcss.2013.09.003`, `Kontorovich Trachtenberg bigram minimum DFA`, `FiltserJKT13`, `JinKT13`, and `Li Xie 2008`: no post-2011 improvement over $2^{|\Sigma|-1}$ found.
- **API residuals disclosed for Gate 2:** `OCv2` timed out/returned empty on `10.1016/j.jcss.2013.09.003`; `DataCite` timed out at `15s`; `OpenAlex` daily free budget at `$0` until `04:40 UTC`.

## Artifacts & Verification

- [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kontorovich-trachtenberg-1111.6431-bigram-dfa-lb/PROOF.md) — complete self-contained proof of Theorem 1 (Lemmas 1 & 2, base cases $n = 1, 2$, dead state for $n \ge 3$) and Corollary (exact leading asymptotic $f(n) = (1 + o(1))\, n \log_2 n$).
- [verify.py](file:///Users/kolin/Documents/open-math/targets/kontorovich-trachtenberg-1111.6431-bigram-dfa-lb/verify.py) — pure-stdlib, zero-float/div/mod/pow/shift/bitop, AST-self-audited verifier checking Lemmas 1–2 exhaustively for $n \le 5$, exact minimal DFA sizes $|M_{\min}(\Sigma_1)| = 1$, $|M_{\min}(\Sigma_2)| = 15$, $|M_{\min}(\Sigma_3)| = 84$, cross-check of the $K_{x,a,b}$ obstruction DFA against exact Eulerian-trail counting, and pure-integer inequalities for $n = 1..50$.
