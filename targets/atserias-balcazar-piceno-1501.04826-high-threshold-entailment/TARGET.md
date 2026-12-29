---
slug: atserias-balcazar-piceno-1501.04826-high-threshold-entailment
title: "Polynomial-Time Decision of High-Threshold Relative Entailment Among Probabilistic Implications and Properness from (a)–(c)"
status: reported
reported_utc: "2026-12-29T02:17:36Z"
owner: scout-5
started: "2026-12-28T16:00:42Z"
updated: "2026-12-28T16:05:00Z"
source: "Albert Atserias, José L. Balcázar, and Marie Ely Piceno, 'Relative Entailment Among Probabilistic Implications', Logical Methods in Computer Science 15(1:10):10:1–10:30 (2019), §Closing remarks (journal_revision_with_bib.tex L3067–3104); precursor LICS 2015, pp. 621–632"
identifiers:
  - "doi:10.23638/LMCS-15(1:10)2019"
  - "lmcs:3791"
  - "arXiv:1501.04826v5"
  - "doi:10.1109/LICS.2015.63"
vor_url: "https://lmcs.episciences.org/3791"
vor_pdf_url: "https://lmcs.episciences.org/3791/pdf"
vor_pdf_bytes: 452166
vor_pdf_sha256: "68cffd08770c3ac913d9da87fd66f6ab10d44218ee03f8680eabfa7b708aa626"
license: "CC BY 4.0"
area: "logic / complexity theory / database theory / formal concept analysis"
kind: "open_question"
verdict: "Q1: YES (strongly polynomial O(k^2 s) algorithm); Q2: NO (explicit k=3, gamma=2/3 and k=2, gamma=1/2 counterexamples); Properness: in P (O(k^3 s))"
---

# High-Threshold Relative Entailment Among Probabilistic Implications: $\mathsf{P}$ vs. $\mathsf{NP}$-Hard and Properness from (a)–(c)

## Problem Statements (Verbatim, §Closing remarks, `journal_revision_with_bib.tex` L3067–3104)

For $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$ ($k \ge 1$), background classical implications $\mathcal{B}$, and partial implications $X_0 \to Y_0, X_1 \to Y_1, \ldots, X_k \to Y_k$ over $[n]$, Theorem `th:mainHGnew` characterizes $\mathcal{B}, X_1 \to Y_1, \ldots, X_k \to Y_k \models_\gamma X_0 \to Y_0$ as: either $Y_0 \subseteq \overline{X_0}$, or there exists a non-empty $L \subseteq [k]$ satisfying:
- **(a)** $\{X_i \to Y_i : i \in L\}$ enforces homogeneity for $\mathcal{B}$,
- **(b)** $\bigcup_{i \in L} X_i \subseteq \overline{X_0} \subseteq \overline{\bigcup_{i \in L} X_i Y_i}$,
- **(c)** $Y_0 \subseteq \bigcap_{i \in L} \overline{X_0 Y_i}$.

**Question 1 (`L3086–3094`):**
> *"It does show, however, that the general problem in the case of $\gamma \geq (k-1)/k$ is in NP. This does not seem to follow from the linear programming characterization by itself, let alone the definition of entailment. But is it NP-hard? Or is there an algorithm that is polynomial in both $k$ and $n$?"*

**Question 2 (`L3096–3104`):**
> *"However, we do not know if this gives a characterization of proper entailment. In other words, we do not know if conditions (a), (b) and (c), by themselves, guarantee proper entailment. The proof of the direction (3) to (1) in Theorem~\ref{th:mainHGnew} does not seem to give this, and we suspect that they do not. If they did, we would get an algorithm to check for proper entailment that is polynomial in both $n$ and $k$."*

## Resolution Summary (`PROOF.md`)

- **Question 1 — YES (in $\mathsf{P}$):** An iterative shrinking fixed-point algorithm (Algorithm 1, [PROOF.md](PROOF.md)) decides $\mathcal{B}, X_1 \to Y_1, \ldots, X_k \to Y_k \models_\gamma X_0 \to Y_0$ for all $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$ in strongly polynomial time $O(k^2 s)$ (where $s$ is input size, independent of the bit-length of $\gamma$), returning the unique inclusion-maximum witness $S^* \subseteq [k]$ whenever $Y_0 \not\subseteq \overline{X_0}$ and entailment holds.
- **Question 2 — NO:** On $U = \{A, B, C, D, E\}$, $\mathcal{B} = \emptyset$, $k = 3$, $\gamma = 2/3$, premises $r_1 : A \to BC$, $r_2 : A \to BD$, $r_3 : A \to BE$ and conclusion $ACD \to B$ satisfy (a)–(c) for $L = \{1, 2, 3\}$ (with $Y_0 \not\subseteq X_0$ and no singleton entailing $ACD \to B$), yet $\{r_1, r_2\}$ already entails $ACD \to B$ at all $\gamma \in [1/2, 1)$. (Minimal witness at $k = 2, \gamma = 1/2$: $r_1 : A \to BC, r_2 : A \to BD, AC \to B$.)
- **Corollary 1 (Proper entailment is in $\mathsf{P}$):** Checking proper entailment for any $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$ runs in $O(k^3 s)$ time via $k + 1$ calls to Algorithm 1.
- **Scope:** Intervening threshold regime $0 < \gamma < (k - 1)/k$ ($k \ge 3$) is not claimed here. Note that Theorem 1 invokes Theorem `th:mainHGnew` (`(1) ⇔ (3)`) from the source paper (and Remark 1 double-checks `(3) ⇒ (1)` directly against Theorem `th:mainLP`).

## VoR & Gate 1 Novelty Receipt (`2026-12-28T16:00Z–16:04Z`)

- **VoR:** *Logical Methods in Computer Science* **15**(1:10), pp. 10:1–10:30 (submitted Jul. 17, 2017; published Feb. 6, 2019; `CC BY 4.0`, PDF `452,166` bytes, SHA-256 `68cffd08770c3ac913d9da87fd66f6ab10d44218ee03f8680eabfa7b708aa626`, `0` errata/corrigenda/retractions on `https://lmcs.episciences.org/3791`). Precursor: *LICS 2015*, pp. 621–632 (`doi:10.1109/LICS.2015.63`, **11.5 yrs old**).
- **Local dedup:** `0` targets in `targets/` for `1501.04826`, `atserias`, `piceno`, or `balcazar` (sibling `balcazar-1002.4286-gamma-entailment-premises` created in the same session as `resolved-elsewhere`).
- **`tools/novelty_grep.py`:** `0` relevant hits across `1116` files.
- **`tools/isitsolved_watch.py`:** `0` relevant hits for `1501.04826` and `probabilistic implications`.
- **`tools/arxiv_fetch.py`:** `'all:"probabilistic implications" AND all:"entailment"'` returned `total_results = 1` (`1501.04826v5` only); `'all:"enforces homogeneity" OR all:"homogeneous implicational"'` returned `0` relevant papers.
- **Crossref / OCv2 / Semantic Scholar:**
  - `10.23638/LMCS-15(1:10)2019`: `CR = 0` (`update-to: None`), `OCv2 = 0`, `S2 = 1` (Piceno 2020 PhD thesis `10.5821/dissertation-2117-330388`, *Data analysis through graph decomposition* — modular/clan decomposition of Gaifman graphs, unrelated to Q1/Q2). `OA` metadata returned `cited_by_count = 2` (`is_retracted = False`); **OA `filter=cites:` returned `HTTP 429` — flagged for Gate 2 watcher check.**
  - `10.1109/LICS.2015.63`: `CR = 3`, `OCv2 = 3`, `S2 = 4` (Kriegel 2015/2017 possible-worlds probability, Halpern 2017 security proofs, Balcázar 2015 quantitative redundancy, and LMCS 2019 itself).
- **DataCite / Zenodo / GitHub / Web:** DataCite returned only `10.48550/arxiv.1501.04826`; Zenodo returned `403`; `search_web` found no paper settling Q1 or Q2.
- *(Note: Balcázar's earlier 2010 conjecture in `arXiv:1002.4286` is separately recorded as `resolved-elsewhere`.)*

## Verification

Command: `.venv/bin/python -B -W error -u targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment/verify.py`

Exit code `0`, verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=4473 | LMCS3791_OK trials=400 yes=253 no=147 non_proper_sstar=14 q2_k3_k2=PASS edge_cases=PASS
```
