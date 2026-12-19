---
source: "Corwin Sinnamon, 'Complexity of Proper Suffix-Convex Regular Languages', arXiv:1805.03375v2 (12 May 2018; CIAA 2018, LNCS 10977, pp. 324-338, doi:10.1007/978-3-319-94812-6_27), Section 6 (Conjecture 1 / conj:syntactic, lines 1300-1303)"
status: reported
owner: c-sc-3
updated: 2026-12-17T06:55:30Z
identifiers: ["1805.03375", "1805.03375v2", "10.1007/978-3-319-94812-6_27", "Sinnamon", "proper suffix-convex", "conj:syntactic", "syntactic complexity", "n(n-1)^{n-2} + (n-1)^2"]
---

# Sinnamon — Syntactic Complexity of Proper Suffix-Convex Regular Languages (`arXiv:1805.03375v2`, Conjecture 1)

- **Started:** 2026-12-17T06:33:18Z
- **Settled (candidate):** 2026-12-17T06:37:15Z — **DISPROVED** by explicit counterexamples for $n = 4, 5, 6$ (`50 > 45`, `378 > 336`, `3892 > 3775`) from the closed-form family of size $3n^{n-2} + n - 2$ (`COUNTEREXAMPLE.md`, `verify.py`).
- **Age:** 8 years (May 2018 – Dec 2026).

## Exact Statement (Verbatim Primary Source)

From `tools/.arxiv_cache/eprint/1805.03375/cut_PSC_newpf.tex` (`arXiv:1805.03375v2`, 12 May 2018), Section 1 (lines 207–224), Section 2 (lines 233–236, 320–325), and Section 6 (`\label{conj:syntactic}`, lines 1300–1303):

> **Definitions (Section 1 & Section 2):**
> - If a word $w \in \Sigma^*$ can be written as $w = xy$ for $x, y \in \Sigma^*$, then $y$ is a *suffix* of $w$.
> - A language $L$ is *suffix-convex* if whenever $w$ and $uvw$ are in $L$, then $vw$ is also in $L$, for all $u, v, w \in \Sigma^*$.
> - A language $L$ over an alphabet $\Sigma$ is a *left ideal* if it is non-empty and $L = \Sigma^* L$.
> - A language $L$ is *suffix-closed* if every suffix of every word in $L$ is also in $L$.
> - A language is *suffix-free* if no word in the language is a suffix of another word in the language.
> - A suffix-convex language that does not belong to any one of these three classes (left ideals, suffix-closed languages, suffix-free languages) is called *proper*.
> - The *complexity* (quotient/state complexity) $\kappa(L)$ of a regular language $L$ over $\Sigma$ (such that every letter of $\Sigma$ appears in a word of $L$) is the number of states in a complete minimal DFA over $\Sigma$ recognizing $L$.
> - The *syntactic complexity* of $L$ is the cardinality of its syntactic semigroup $T_L = \Sigma^+ / \leftrightarrow_L$, which is isomorphic to the transition semigroup $T_{\mathcal{D}}$ of a complete minimal DFA $\mathcal{D}$ for $L$.
>
> **Conjecture 1 (`\label{conj:syntactic}`, lines 1300–1303):**
> For $n \ge 3$, the syntactic complexity of any proper suffix-convex language of complexity at most $n$ is at most $n(n-1)^{n-2} + (n-1)^2$.

## Gate 1 Novelty Receipt

- **Checked UTC:** 2026-12-17T06:33:00Z – 06:36:35Z
- **`tools/novelty_grep.py`:**
  - `.venv/bin/python tools/novelty_grep.py "1805.03375" "proper suffix-convex" "n(n-1)^{n-2}" "Brzozowski"` -> 0 hits for `1805.03375` / `proper suffix-convex` / `n(n-1)^{n-2}` across 942 snapshot files.
  - `.venv/bin/python tools/novelty_grep.py "Sinnamon" "suffix-convex" "1805.03375" "94812-6_27"` -> 2 unrelated hits (Sinnamon & Tarjan pairing heaps) across 944 snapshot files.
- **`targets/` check:** `ls targets/ | grep -i -E '1805|proper|suffix-conv|psc'` -> 0 matching targets.
- **`tools/isitsolved_watch.py`:** `query 1805.03375 "proper suffix-convex" "Sinnamon"` -> 0 hits for `1805.03375` and `Sinnamon` (1 false-positive lexical hit `5858a56c9075` about TRIP-Stern trees).
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `query --id-list 1805.03375` -> `1805.03375v2` (updated `2018-05-12T21:27:57Z`) is the latest version.
  - `query 'all:"1805.03375" OR all:"proper suffix-convex" OR (au:Sinnamon AND ti:suffix)'` -> only `1805.03375v2` itself (0 citing preprints).
- **Crossref / OpenCitations / OpenAlex:**
  - Crossref DOI `10.1007/978-3-319-94812-6_27` reports 2 citers.
  - OpenCitations `citations/doi:10.1007/978-3-319-94812-6_27` returns 1 external citer: `10.1007/978-3-030-23679-3_13` (M. Hospodár, *Descriptional Complexity of Power and Positive Closure on Convex Languages*, 2019 — unrelated to syntactic complexity).
  - OpenAlex `W2953001510` reports `cited_by_count: 5` (no public citing list returned via filter; not individually inspected beyond Crossref/web search).
- **`google_search`:** Queries for `"proper suffix-convex" "syntactic complexity"`, `"Sinnamon" "suffix-convex" "n(n-1)"`, `"50" "suffix-convex" "syntactic"`, `"3n^{n-2}" "suffix-convex"`, `"proper suffix-convex" "378" OR "3892"`, `site:uwspace.uwaterloo.ca "Sinnamon" "suffix-convex"`, `"978-3-319-94812-6_27" "conjecture"` found no published refutation or erratum noting $3n^{n-2} + n - 2$ or the $n \in \{4, 5, 6\}$ counterexamples.
- **`gh search code`:** `"1805.03375"` timed out (HTTP 408); `"suffix-convex" "syntactic"` returned only bibliography/metadata entries (`bibtex.github.io`, `gmcmduarte/flat-atlas`, `Niels-NTG/GDMC2024`).
- **What was not covered:** Full text of the published CIAA 2018 LNCS chapter `10.1007/978-3-319-94812-6_27` (behind Springer paywall) and paywalled citing papers (e.g., the remaining OpenAlex citers beyond Crossref/Hospodár 2019) were not inspected; re-verify at Gates 2 and 3.
- **Verdict:** Open (passes Gate 1).
