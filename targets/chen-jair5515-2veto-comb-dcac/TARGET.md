---
slug: chen-jair5515-2veto-comb-dcac
title: "Parameterized Complexity of 2-Veto-Comb-DCAC (and t-Veto-Comb-DCAC) by Number of Voters"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-28T06:51:15Z"
source: "J. Chen, P. Faliszewski, R. Niedermeier, and N. Talmon, Elections with Few Voters: Candidate Control Can Be Easy, Journal of Artificial Intelligence Research 60 (2017), 937-1002, Section 1.2 (Footnote 3, p. 940), Table 1 (p. 947), and Section 9 (Open Question 1, p. 978)"
doi: "10.1613/jair.5515"
vor_url: "https://www.jair.org/index.php/jair/article/view/11100"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11100/26290"
vor_pdf_sha256: "8a8dc07a00331874e6ccc8f5b731aa508dd9743fb2cb93a432f184fe6d935cd9"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2017 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.5515", "jair:11100/26290"]
tags: ["computational-social-choice", "parameterized-complexity", "fpt", "erdos-szekeres", "candidate-control", "diamond-oa"]
---

# Target: Parameterized Complexity of `2-Veto-Comb-DCAC` (Solved: `FPT(n)` for Every Fixed $t \ge 1$)

- **Source:** Jiehua Chen, Piotr Faliszewski, Rolf Niedermeier, and Nimrod Talmon, *Elections with Few Voters: Candidate Control Can Be Easy*, *Journal of Artificial Intelligence Research* **60** (2017), 937–1002 (submitted `03/17`, published `12/17`; age `9.0` years as of Dec 2026), §1.2 Fn. 3 (p. 940 / PDF p. 4), Table 1 (p. 947 / PDF p. 11), §8.2 Thm. 8.5 (p. 977 / PDF p. 41), and §9 Open Question 1 (p. 978 / PDF p. 42).
- **PDF checked (publisher VoR):** `66` pages (exact match to printed `pp. 937–1002`), `617,970` bytes, SHA-256 `8a8dc07a00331874e6ccc8f5b731aa508dd9743fb2cb93a432f184fe6d935cd9`, zero errata/corrigenda/retractions/addenda on the landing page.

## Verbatim Problem Statement

**§9 (*Outlook*), Open Question 1 (p. 978 / PDF p. 42):**
> "1. We still do not know the exact complexity of `2-Veto-Comb-DCAC`. This open question is marked by a question mark (`?`) in Table 1."

**§1.2, Footnote 3 (p. 940 / PDF p. 4):**
> "There is one exception. For $t$-`Veto-Comb-DCAC` ($t \ge 2$) we only show `XP` membership. Thus, from our point of view, the case of $t$-`Veto-Comb-DCAC` is still partially open."

**Typo disclosed in source paper:** §4 item 3 (p. 950 / PDF p. 14) prints *"For each fixed integer $t \ge 2$, $t$-Veto-Comb-DCAC is W[1]-hard."* This contradicts §1.2 Fn. 3 (p. 940), Table 1 (p. 947, `? / XP`), §7.1 (p. 975, citing only $t$-Approval-Comb-DCAC as W[1]-hard from §4), and §9 OQ1 (p. 978). Inspection of §4 (Theorems 4.1–4.4, pp. 952–958) confirms no W[1]-hardness proof for $t$-Veto-Comb-DCAC appears there.

**Problem definition (`t-Veto-Comb-DCAC`, §2.1–§2.2 pp. 942–944, parameterized by $n = |V|$):**
- **Input:** An election $(C, V)$, a disjoint set $A$ of unregistered candidates ($m = |C \cup A|$, voters in $V$ give strict total orders over $C \cup A$), a despised candidate $d \in C$, a bundling function $\kappa : A \to \mathcal{P}(A)$ with **$a \in \kappa(a)$ for every $a \in A$** (p. 944; $\kappa(A') = \bigcup_{a \in A'} \kappa(a)$), and an integer $k \ge 0$.
- **Question:** Does there exist $A' \subseteq A$ with $|A'| \le k$ such that $d \notin R(C \cup \kappa(A'), V)$, where $R = t\text{-Veto}$ gives $1$ veto ($0$ points) to each voter's bottom $\min(t, |C \cup \kappa(A')|)$ present candidates and $0$ vetoes ($1$ point) to all others (non-unique-winner model)?
- **Previously known upper bound (Theorem 8.5, p. 977 / PDF p. 41):** `XP` time $O(m^{2tn} \cdot m \cdot n)$ for every fixed $t \ge 1$.

## Result Summary (`PROOF.md`)

- **Theorem 1 (`PROOF.md` SHA-256 `82ab0f44902c7a9767e55f53024d1e0069801ca01c99cfde644375304cee2214`):** For **every fixed integer $t \ge 1$**, `t-Veto-Comb-DCAC` parameterized by the number of voters $n = |V|$ is in **`FPT`**, solvable (with an explicit witness $A'$ on every yes-instance) in word-RAM time
  $$O\!\left(n^2 m^{3t} + n^2 m^t \cdot 2^{(2t)^{2^{n-1}}}\right)$$
  (for $t = 2$, `2-Veto-Comb-DCAC`: $O(n^2 m^6 + n^2 m^2 \cdot 2^{4^{2^{n-1}}})$; $O(1)$ returning `NO` when $n = 0$). Under $\mathrm{FPT} \neq \mathrm{W}[1]$, this also refutes the typo in §4 item 3 (p. 950).
- **Proof idea (iterated Erdős–Szekeres threshold):** Define $L_1(t) = 2t + 1$, $L_i(t) = (L_{i-1}(t) - 1)^2 + 1 = (2t)^{2^{i-1}} + 1$ ($L_1=5, L_2=17, L_3=257, L_4=65537$ at $t=2$). Any $n$ strict total orders on at least $L_n(t)$ elements contain a $(2t+1)$-element common monotone chain $S$ (agreeing with or reversing $\succ_1$ in every voter), whose median $y$ has $\ge t$ elements of $S$ strictly below it in every voter ($\mathrm{veto}(y) = 0$). Guess one voter $v_0$ vetoing $d$ ($r_0 = t - 1 - |\{x \in C : x \prec_{v_0} d\}| \ge 0$) and a minimal cover $A_0 \subseteq A$ ($|A_0| \le \min(k, r_0)$) of $T_0 = \kappa(A^*) \cap B_{v_0}$ ($|T_0| \le r_0$); restrict to $A_{\mathrm{rem}} = \{a \in A \setminus A_0 : \kappa(a) \cap B_{v_0} \subseteq T_0\}$ and $k' = k - |A_0|$:
  - **Subcase 1 ($k' \le 2t$):** DFS backtracking over all $O(m^{2t})$ subsets $A'' \subseteq A_{\mathrm{rem}}$ of size $\le k'$.
  - **Subcase 2a ($k' \ge 2t + 1$ and $|U| = |\kappa(A_{\mathrm{rem}})| \ge L_n(t)$):** Return `YES` immediately (covering $S \subseteq U$ with $\le 2t + 1 \le k'$ elements keeps $v_0$ vetoing $d$ while giving $y \in \kappa(A') \setminus \{d\}$ zero vetoes; checked via early-exit squaring in $O(n)$ word-RAM ops).
  - **Subcase 2b ($k' \ge 2t + 1$ and $|U| < L_n(t)$):** By $a \in \kappa(a)$, $|A_{\mathrm{rem}}| \le |U| \le L_n(t) - 1 = (2t)^{2^{n-1}}$, so DFS backtracking over all $\le 2^{(2t)^{2^{n-1}}}$ subsets $A'' \subseteq A_{\mathrm{rem}}$ with refcounts `cnt[u]` finishes in $O(n^2 m^t \cdot 2^{(2t)^{2^{n-1}}})$ total time.
- **Remarks (§7 of `PROOF.md`):** Also yields a 3-line `FPT(n)` algorithm for unique-winner destructive control $R(E') \neq \{d\}$, and preserves `FPT(n)` even without $a \in \kappa(a)$ via bundle-image deduplication ($|A_{\mathrm{rem}}| \le 2^{L_n(t)-1}$). Note the bound is `FPT(n)` for each fixed $t$, not `FPT(n + t)`.

## Gate 1 Novelty Receipt (`2026-12-28T06:34:13Z`)

- `tools/novelty_grep.py "Veto-Comb-DCAC" "Comb-DCAC" "2-Veto"`: `0` lines across `0/1058` files (`0.41s`).
- `tools/isitsolved_watch.py query "DCAC"` / `"Veto"`: `counts={}` on both.
- `tools/arxiv_fetch.py query --no-cache --max-results 10 'all:"Veto-Comb-DCAC" OR (all:"Comb-DCAC" AND all:Veto) OR (all:"2-Veto" AND all:DCAC)'`: `total_results: 0`.
- Crossref `10.1613/jair.5515`: `is-referenced-by-count: 18`, `update-to: None`.
- OpenCitations `OCv2` `doi:10.1613/jair.5515`: `18` citations (`17/17` unique Crossref titles inspected in prior turn; none resolve `2-Veto-Comb-DCAC` or `t-Veto-Comb-DCAC`).
- DataCite `titles.title:"Veto-Comb-DCAC"`: `DC: 0`.
- `search_web` (`"2-Veto-Comb-DCAC" OR "t-Veto-Comb-DCAC" OR "Veto-Comb-DCAC" FPT W[1]`): confirms status reported in literature as open / XP for $t \ge 2$ (FPT only for $1$-Veto).
- **Residuals disclosed for Gate 2 / Gate 3:** OpenAlex `filter=cites:W2776064821` hit daily free-budget `429` (`resets at 04:40 UTC`; prior turn recorded `OA W2776064821` `cites: 47`); Zenodo API timed out at `15s` (`curl: (28)`).

## Verification

- **Artifact hashes:**
  - `PROOF.md`: SHA-256 `82ab0f44902c7a9767e55f53024d1e0069801ca01c99cfde644375304cee2214`
  - `verify.py`: SHA-256 `7fd8c8acd9b242d09705387cf6a80b47f30ef6f3925962cf40fedc608c0ada75`
- **Command (`2026-12-28T06:33:35Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/chen-jair5515-2veto-comb-dcac/verify.py
  ```
- **Verbatim stdout (exit code `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=6808 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | PAPER_WIT=(orig:['c1', 'd'],id:False,bundle:True,new:['c1']) | L_VALS=(5,17,257,65537) ES_ALL_T1N2=120 ES_TRIALS=330 SUB2A_LARGE=4 | RAND=300 UNIQ=100 NONREF=40 STATS=(n0:1,a0:112,s1:348,s2a:10,s2b:70,y:187,n:124) | ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Finite `verify.py` checks (exact pure-integer Python stdlib, AST-audited, zero floats/complex/div/mod/pow/shifts/bitwise) verify the threshold recurrence/closed form, early-exit squaring routine, Erdős–Szekeres DP witness extractor (exhaustive over all `5! = 120` second orders at `t=1, n=2` plus `330` trials up to `|U|=257`), the `5`-voter bundle-separation witness, targeted edge cases (incl. `n=0`, `|C u A|<=t`, `k=0`, `A_0!=empty`, `4` large Subcase 2a witness tests up to `|U|=257`), `300` random brute-force cross-checks, and both remarks (`100` unique-winner + `40` non-reflexive), but do **not** substitute for the general proofs in `PROOF.md`.
- Not externally peer-reviewed and not formalized in Lean 4.
- OpenAlex citers (`429` budget) and Zenodo (`15s` timeout) are open Gate 2 / Gate 3 residuals.
