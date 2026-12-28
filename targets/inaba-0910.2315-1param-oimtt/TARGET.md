---
source: "arXiv:0910.2315v1 (PLAN-X 2009)"
status: reported
owner: scout-4
updated: "2026-12-28T00:41:24Z"
identifiers:
  - "arXiv:0910.2315"
  - "arXiv:0910.2315v1"
---

# Complexity of Translation Membership for 1-Parameter OI Macro Tree Transducers

## Primary Source

- **Paper:** Kazuhiro Inaba and Sebastian Maneth, *"The Complexity of Translation Membership for Macro Tree Transducers"*, *International Workshop on Programming Language Techniques for XML (PLAN-X 2009)*; `arXiv:0910.2315v1` (`main.tex`, 1,504 lines, Oct. 2009).

## Verbatim Open Statement (`arXiv:0910.2315v1`, `main.tex`, `L1486–1494`)

> Another interesting class is that of {\em 1-parameter} mtts in OI mode. Our encoding of 3-SAT used three parameters. In fact, the number of parameters can be reduced to two by embedding the encodings of boolean variables in the input tree $s$. Can we encode 3-SAT into a 1-parameter mtt? Or, do 1-parameter mtts actually have PTIME translation membership? (Again, the inverse-type automaton technique used in this paper for IO-mtts does not seem to work in this case, because the automaton gets too large.)

## Relevant Definitions (`main.tex`, `L320–404`, `L483–508`)

- An **mtt** is $M = (Q, \Sigma, \Delta, q_0, R)$ with $q_0 \in Q^{(0)}$ and rules $\langle q, \sigma(x_1, \dots, x_k) \rangle(y_1, \dots, y_m) \to r$ where $q \in Q^{(m)}$, $\sigma \in \Sigma^{(k)}$, and $r \in T_{\Delta \cup (Q \times X_k) \cup Y_m}$ (`L320–336`).
- **OI (call-by-name) semantics** (`L354–404`): each parameter $y_i$ is bound to the *set* $\llbracket u_i \rrbracket_{\mathrm{OI}}^M$, and at each occurrence of $y_i$ an independent tree is chosen from $\llbracket u_i \rrbracket_{\mathrm{OI}}^M$.
- **Linear** (`L490–492`, prefix `L`): in every right-hand side, each input variable $x_i$ appears at most once.
- **Data complexity** (`L500–508`): fix $M$; given $(s, t) \in T_\Sigma \times T_\Delta$, decide whether $(s, t) \in \tau_{\mathrm{OI}, M}$ in terms of $|s| + |t|$.

## Result Summary

**Complete exact-statement settlement (YES to 3-SAT encoding / NP-hardness; NO to PTIME unless $\mathrm{P} = \mathrm{NP}$):**

- **Theorem 1:** There exists a fixed **1-parameter**, **input-linear** macro tree transducer $M$ (5 states of rank $\le 1$: $q_0^{(0)}, \mathrm{id}^{(0)}, \mathrm{any}^{(0)}, q^{(1)}, q_{\mathrm{add}}^{(1)}$; 6 input symbols; 7 output symbols; 16 rules, extendable to a total transducer by adding default $z$-rules) such that **Vertex Cover** (and hence, via the standard polynomial-time reduction, **3-SAT**) reduces in polynomial time ($|s| = O(n^2 + mn)$, $|t| = O(mn)$) to the translation membership problem for $\tau_{\mathrm{OI}, M}$.
- **Corollary 1:** The translation membership problem for 1-parameter $\mathrm{LMTT}_{\mathrm{OI}}$ (and hence 1-parameter $\mathrm{MTT}_{\mathrm{OI}}$) is **NP-complete** (combining Theorem 1 with Theorem `\ref{MTTOIn}` of `arXiv:0910.2315v1`, `L670–672`, which places $\mathrm{MTT}_{\mathrm{OI}}^n$ membership in $\mathrm{NP}$). Thus 1-parameter OI-mtts do **not** have polynomial-time translation membership unless $\mathrm{P} = \mathrm{NP}$.

### Non-Claims

- Does **not** settle the other question in `L1474–1484` (*mtts with holes in IO mode*).
- Does **not** address *parameter-linear* (single-use in $y_1$) OI-mtts (where OI coincides with IO, already in `PTIME` by Theorem `\ref{MTTIO}` of `0910.2315v1`).
- Does **not** require $M$ to be non-deleting in input variables $x_i$ (the definition of $\mathrm{LMTT}$ at `L490–492` requires only that each $x_i$ appear at most once).

## Gate 1 / Step-0 Novelty Receipt (`2026-12-22T22:00Z`)

- Local `targets/` grep (`0910.2315`, `macro tree transducer`, `Inaba`, `Maneth`, `1-parameter`): `0` claims on `0910.2315` translation membership (`maneth-1405.5597` and `seidl-1503.09163` are equivalence targets).
- `tools/isitsolved_watch.py query --no-fail`: `0` relevant hits (`0910.2315`, `macro tree transducer` -> only `IIS-O-7052` equivalence of deterministic MTTs, `Inaba`, `Maneth`).
- `DataCite`: `0`; `Zenodo`: `0` (`"0910.2315"` and `"macro tree transducer" "translation membership"`); `HAL`: `0` relevant (`"0910.2315"` returned 8 unrelated CSR/PDE docs; phrase query `0`); `Figshare`: noisy unrelated docs (`10`/`10`).
- `Palomar CC0` (`rev=3888`): `0910.2315` = `0`, `macro tree transducer` = `0`.
- `HexagonMath`: `0910.2315` = `0`, `macro tree transducer` = `0`.
- `GitHub API`: `issues` `"0910.2315"` = `0`, `Inaba Maneth` = `0`, `"macro tree transducer" membership` = `0`, `"macro tree transducer" "1-parameter"` = `2` (unrelated `miwamasa/ccw-treeP` examples); `org:the-omega-institute "macro tree"` = `4` (unrelated); `org:lean4human "macro tree"` = `0`; `repos` `0910.2315` = `1` (unrelated `cadiechu/HCM_JV231506...`).
- `arXiv API` (`tools/arxiv_fetch.py query`): `all:"macro tree transducer" AND all:membership` returned `2` hits: `0910.2315v1` itself and `2501.10270v5` (`.src`-scanned: cites only Engelfriet–Inaba–Maneth, `0` hits on `0910.2315`/1-parameter/translation membership).
- `search_web` (`4` queries): no paper found resolving 1-parameter OI-mtt translation membership (all hits summarize `0910.2315` itself as leaving the 1-parameter question open).
- **Residuals (disclosed for Gate 2):** `OpenCitations v2` `arxiv:0910.2315` returned HTTP `400`; `Semantic Scholar` HTTP `429`; `OpenAlex` HTTP `429` (`~2026-12-23T04:40Z`); `PLAN-X 2009` has no CrossRef DOI indexed; paywalled *FSTTCS 2008* (`\cite{IM08}`) VoR.
