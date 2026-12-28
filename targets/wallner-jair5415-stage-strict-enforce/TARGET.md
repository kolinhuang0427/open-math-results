---
slug: wallner-jair5415-stage-strict-enforce
title: "Exact Complexity of Strict Extension Enforcement under Stage Semantics"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-28T07:16:54Z"
source: "J. P. Wallner, A. Niskanen, and M. Jarvisalo, Complexity Results and Algorithms for Extension Enforcement in Abstract Argumentation, Journal of Artificial Intelligence Research 60 (2017), 1-40, Section 3.2 (Corollary 10 & conjecture, pp. 17-18)"
doi: "10.1613/jair.5415"
vor_url: "https://www.jair.org/index.php/jair/article/view/11080"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11080/26265"
vor_pdf_sha256: "55028b86a14d0c7019d6164da0ba9fb2af64a9d08f4c41955cfc0f70d5c23944"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2017 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.5415", "jair:11080/26265"]
tags: ["abstract-argumentation", "complexity-theory", "polynomial-hierarchy", "sigma2p", "stage-semantics", "diamond-oa"]
---

# Target: Complexity of Strict Extension Enforcement for Stage Semantics (Solved: $\Sigma_2^P$-Complete)

- **Source:** Johannes P. Wallner, Andreas Niskanen, and Matti Järvisalo, *Complexity Results and Algorithms for Extension Enforcement in Abstract Argumentation*, *Journal of Artificial Intelligence Research* **60** (2017), 1–40 (submitted `12/16`, published `09/17`; age `9.3` years as of Dec 2026), Section 3.2 (pp. 17–18 / PDF pp. 17–18).
- **PDF checked (publisher VoR):** `40` pages (exact match to printed `pp. 1–40`), `1,070,144` bytes, SHA-256 `55028b86a14d0c7019d6164da0ba9fb2af64a9d08f4c41955cfc0f70d5c23944`, zero errata/corrigenda/retractions/addenda on the landing page (`jair:11080`).

## Verbatim Problem Statement

**Corollary 10 (p. 17 / PDF p. 17):**
> "Strict extension enforcement for stage semantics is in $\Sigma_2^P$ and $\mathrm{coNP}$-hard."

**Conjecture (p. 17 / PDF p. 17):**
> "Based on our attempts to pinpoint its complexity, we conjecture that strict enforcement for stage semantics is $\Sigma_2^P$-complete; this is the only missing piece in the complexity map (recall Table 1) established in this paper."

## Definitions (Self-Contained)

- An **argumentation framework (AF)** is a finite directed graph $F = (A, R)$ (self-attacks $(a, a) \in R$ permitted, matching Definition 4 p. 14, Figure 9 p. 18, and Theorem 9 p. 33 of Wallner et al., 2017).
- $S \subseteq A$ is **conflict-free** if $(a, b) \notin R$ for all $a, b \in S$. The **range** of $S$ in $F$ is $S_F^+ := S \cup \{b \in A : \exists a \in S,\, (a, b) \in R\}$.
- $S \in \mathrm{stg}(F)$ (a **stage extension**) iff $S$ is conflict-free and there is no conflict-free $S' \subseteq A$ with $S_F^+ \subsetneq (S')_F^+$.
- **Strict extension enforcement (stage semantics):** Given $F = (A, R)$, target $T \subseteq A$, and integer $k \ge 0$, does there exist $R' \subseteq A \times A$ with $|R \triangle R'| \le k$ such that $T \in \mathrm{stg}((A, R'))$?

## Result Summary (`PROOF.md`)

- **Theorem 1 (`PROOF.md` SHA-256 `e4ace5df7e75226433594ef67cf4744b338a931df475a55af7804059e3bfd5c2`):** Strict extension enforcement under stage semantics is **$\Sigma_2^P$-complete** (confirming the conjecture on p. 17).
- **Proof idea (direct reduction from $\mathrm{QBF}_{2,\exists}$: $\exists X \forall Y\, \varphi(X, Y)$ with $\varphi$ in DNF, $\neg\varphi = \bigwedge_{c \in C} c$ in CNF):**
  - Target $T := \{t\}$, budget $k := |X|$, arguments $A := \{t, f, w\} \cup \{x, \bar{x} : x \in X\} \cup \{y, \bar{y}, u_y : y \in Y\} \cup C$.
  - Existential gadgets: one-way $(x, \bar{x})$ and $(t, \bar{x})$, leaving $(t, x), (x, t), (x, x) \notin R$. Thus any $R'$ with $T \in \mathrm{stg}(F')$ must spend $\ge 1$ edit inside each pairwise-disjoint triple $E_x := \{(t, x), (x, t), (x, x)\}$ to block $T \cup \{x\}$ from strictly expanding $T^+$. Since $k = |X|$, **zero edits remain** outside $\bigcup_{x \in X} E_x$, preserving all of $R$.
  - Setting $\tau_X(x) = 1$ for $(t, x)$ and $\tau_X(x) = 0$ for $(x, x)$ or $(x, t)$: adding $(t, x)$ puts $x \in T^+$ (forcing $x \in S, \bar{x} \notin S$); adding $(x, x)$ kills $x$ (forcing $\bar{x} \in S$); adding $(x, t)$ leaves $x \notin T^+$ and $\bar{x}$ satisfied by $\bar{x} \in S$ (strictly easier for the counterexample set $S$).
  - Universal/clause/trigger gadgets: $y \leftrightarrow \bar{y} \to u_y \circlearrowleft$, literals $\ell \to c \circlearrowleft$, $t \leftrightarrow f \to w \circlearrowleft$ (all except $X \cup \{w\}$ attacked by $t$), so $T_{F'}^+ \subsetneq S_{F'}^+$ iff $w \in S_{F'}^+$ (forcing $f \in S, t \notin S$), iff $\exists \tau_Y$ satisfying every clause $c \in C$ with $\tau_X$.
- **Scope note:** Uses self-attacks $(a, a)$ as permitted throughout Wallner et al. (2017); whether strict stage enforcement remains $\Sigma_2^P$-complete restricted to *irreflexive* (self-attack-free) AFs is not claimed here.

## Gate 1 Novelty Receipt (`2026-12-28T06:45:58Z`)

- `tools/novelty_grep.py "strict enforcement" "stage enforcement" "extension enforcement" "jair.5415" "Wallner" "Niskanen"`: `0` relevant hits (`7` unrelated hits across `6/1061` files).
- `tools/isitsolved_watch.py query "stage semantics"` / `"extension enforcement"`: `0` relevant hits (`1` and `2` unrelated reports).
- `tools/arxiv_fetch.py query --no-cache`: `0` hits on `all:"extension enforcement" AND all:"stage"`, `0` hits on `all:"strict enforcement" AND all:"stage" AND all:"argumentation"`, `0` hits on `all:"strict" AND all:"extension enforcement" AND all:"argumentation"`.
- Crossref `10.1613/jair.5415`: `is-referenced-by-count: 27`, `update-to: None`.
- OpenCitations `OCv2` `doi:10.1613/jair.5415`: `26` citations, **all `26/26` Crossref titles inspected** — none settle strict stage enforcement (`10.1093/logcom/exae017` studies normal-expansion necessary/sufficient conditions; `10.3233/aac-180425` is a 2018 survey).
- DataCite `titles.title:"extension enforcement"`: `1` hit (`10.34726/1842`, grounded semantics, unrelated).
- `jair.org/index.php/jair/article/view/11080`: `0` errata/corrigenda/retractions.
- `search_web`: confirms literature reports strict stage enforcement as `in Σ_2^P and coNP-hard` (one summary hallucinated completeness citing Wallner 2017 itself, which we inspected verbatim p. 17).
- **Residuals disclosed for Gate 2 / Gate 3:** Zenodo API timed out at `15s` (`curl: (28)`); Semantic Scholar returned `None` (`0`); OpenAlex `429` daily budget limit.

## Verification

- **Artifact hashes:**
  - `PROOF.md`: SHA-256 `e4ace5df7e75226433594ef67cf4744b338a931df475a55af7804059e3bfd5c2`
  - `verify.py`: SHA-256 `4eeefc2db7eee76466f5340c00e68de9e65db5d04a6e60138c3fc0ab152667f`
- **Command (`2026-12-28T06:46:06Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/wallner-jair5415-stage-strict-enforce/verify.py
  ```
- **Verbatim stdout (exit code `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=3732 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] | BF_FULL_AXA_CASES=22 LARGE_X3Y2_TRUE_STAGE=True LARGE_X3Y2_ALL27_DEFEATED=27 | BASELINE=(sep3:0/1,fig9:0/1) | ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Self-attacks $(a, a)$ are permitted (as in Wallner et al., 2017); irreflexive (self-attack-free) AFs are not claimed.
- `verify.py` is an exact, AST-audited pure-integer Python stdlib script (`imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not']`; zero floats/complex/mult/div/mod/pow/shifts/bitwise) checking `22` full `A × A` brute-force equivalence instances (`|X| ∈ {0, 1, 2}`), explicit `|X|=3, |Y|=2, |C|=4` TRUE/FALSE witnesses (incl. all `27` `{0, 1, 2}^3` Option-0/1/2 defeat checks), and the `SEP3`/`FIG9` baselines. Finite checks do not substitute for the general proof in `PROOF.md`.
- Not externally peer-reviewed and not formalized in Lean 4.
- Residuals disclosed: `ZN` `15s` timeout, `S2` empty/rate-limited, `OA` `429` budget.
