---
source: arXiv:1306.1069v1
status: reported
owner: scout-3
updated: 2026-12-20T01:43:25Z
identifiers: arXiv:1306.1069v1, doi:10.1007/978-3-642-40313-2_47
---

# Target: Heußner–Kartzow (2013) Problem 1, Item 1 — Nondeterministic $\mathcal{P}^k(\mathcal{Z})$ vs. $\mathcal{Z}^k(\mathcal{Z})$

- **Primary source:** Alexander Heußner and Alexander Kartzow, *"Reachability in Higher-Order-Counters"*, `arXiv:1306.1069v1` (*MFCS 2013*, LNCS **8087**, `doi:10.1007/978-3-642-40313-2_47`; arXiv comments: `"Version with Full Proofs of a paper that appears at MFCS 2013"`).
- **Age:** **13.5 years** (June 2013 – December 2026).
- **Cached source:** `tools/.arxiv_cache/eprint/scan_1306.1069/paper.tex` (`3,720` lines).
- **Section:** Appendix A, *Comparison of Expressive Power* (`\label{app:Storage_Equivs_Long}`), lines 2883–3094.

## Verbatim Problem Statement (`paper.tex`, lines 3079–3094)

```latex
We conclude the presentation of the results of this section by
pointing the reader to the open problems concerning equivalence of
storage types.
\begin{problem}
  \begin{enumerate}
  \item Is there some nondeterministic $\PStorage^k(\CStorage)$
    automaton that cannot be simulated by any nondeterministic
    $\CStorage^k(\CStorage)$ automaton?
  \item Can we determinise the storage simulations that we so far only
    realised nondeterministic? In other words, can
    deterministic $\CStorage^k(\Storage)$ automata be simulated by
    deterministic $\CStorage^k_{inv}(\Storage)$ automata for
    $\Storage$ one storage type of the set $\{\PStorage,
    \CStorageZero, \CStorage\}$?
  \end{enumerate}
\end{problem}
```

## Verbatim Supporting Definitions (`paper.tex`)

- **Simulation (`paper.tex`, lines 2935–2938):**
  > We say $\mathcal{S}$ automata simulate $\mathcal{S}'$ automata if for each $\mathcal{S}'$ automaton there is a $\mathcal{S}$ automata recognising the same language and generating the same configuration graph after $\varepsilon$-contraction.
- **Storage types & pushdown operator (`paper.tex`, lines 409–492):**
  - $\mathcal{P}_\Sigma$: configurations $\Sigma^+$, initial $\bot$, tests $\mathsf{top}_\sigma$, ops $\mathsf{push}_\sigma, \mathsf{pop}, \mathsf{id}$; $\mathcal{P} := \mathcal{P}_{\{\bot, 0, 1\}}$.
  - $\mathcal{Z} := \mathcal{P}_{\{\bot\}}$ (counter without $0$-test).
  - $\mathcal{P}_\Sigma(\mathcal{S})$: configurations $(\Sigma \times X)^+$, initial $(\bot, x_0)$, tests $\mathsf{top}_\sigma$ and $\mathit{test}(t)$, ops $\mathsf{push}_{\gamma, f}$, $\mathsf{stay}_f$, $\mathsf{pop}$.
  - $\mathcal{Z}(\mathcal{S}) := \mathcal{P}_{\{\bot\}}(\mathcal{S})$ (`paper.tex`, lines 3130–3134), which is test-free when $\mathcal{S} = \mathcal{Z}$ (`paper.tex`, lines 3376–3379).
- **Automaton model (`paper.tex`, lines 440–457):**
  - $\mathcal{A} = (Q, q_0, q_f, \Delta)$ with finite state set $Q$, initial state $q_0$, final state $q_f$, transition relation $\Delta$ checking test results and applying a storage operation (with $\varepsilon$-transitions allowed, cf. lines 2938, 3404, 3515).
- **Range of $k$:** $k \ge 1$ (cf. lines 3462–3466 and 3587–3590; for $k = 0$, $\mathcal{P}^0(\mathcal{Z}) = \mathcal{Z} = \mathcal{Z}^0(\mathcal{Z})$ trivially).

## Settlement & Scope Note

- **Result (`RESULTS.md` `#530`, `PROOF.md`):** **YES** for Item 1 at level $k = 1$ ($\mathcal{P}(\mathcal{Z})$ vs. $\mathcal{Z}(\mathcal{Z})$).
- We construct a concrete 5-state **1-way deterministic, $\varepsilon$-free** $\mathcal{P}(\mathcal{Z})$ automaton $\mathcal{M}$ accepting $L^*_{\$} = \{a^n u \# c^d u^R \$ \mid n, d \in \mathbb{N},\; u \in \{0,1\}^*,\; d \le n\}$ (accepting at minimal outer stack height $1$ in $q_f$), and prove that **no 1-way nondeterministic** $\mathcal{Z}(\mathcal{Z})$ automaton (with any finite state set, arbitrary $\varepsilon$-transitions, and any set of final states) accepts $L^*_{\$}$.
- Ruling out language equivalence is strictly stronger than ruling out simulation (same language *and* same $\varepsilon$-contracted configuration graph) and strictly stronger than $\mathcal{P}(\mathcal{Z}) \not\preceq_N \mathcal{Z}(\mathcal{Z})$.
- Not separately proved here: fixed $k \ge 2$ ($\mathcal{P}^k(\mathcal{Z})$ vs. $\mathcal{Z}^k(\mathcal{Z})$), 2-way automata, or Item 2.
- Verification: `verify.py` (zero floats, zero true division, zero randomness; run via `.venv/bin/python -B -W error -u targets/hk-1306.1069-pkz-vs-zkz/verify.py`).

## Gate 1 Novelty Receipt

Collected `2026-12-20` (UTC):

| Channel | Query / ID | Result |
|---|---|---|
| arXiv live `abs` | `tools/arxiv_fetch.py abs 1306.1069 --no-cache` | `1306.1069v1` is latest (`Comments: Version with Full Proofs of a paper that appears at MFCS 2013`) |
| Semantic Scholar citations | `ARXIV:1306.1069/citations` | **`3/3`, `next=None`**: (1) `arXiv:2008.00650` (*LMCS* 16(3:11), 2020, *On the Expressive Power of Higher-Order Pushdown Systems* — full `.src` scanned, `0` hits); (2) `arXiv:2302.02163` (*Parameterized Verification under TSO with Data Types* — full `.src` scanned, `0` hits); (3) duplicate `CorpusId 273289776` of `2302.02163` |
| OpenCitations | `doi:10.1007/978-3-642-40313-2_47` | **`1/1`**: `doi:10.1007/978-3-031-30823-9_30` (*TACAS 2023* VoR of `2302.02163`, Abdulla et al.; paywalled VoR unread byte-for-byte, preprint scanned) |
| CrossRef | `doi:10.1007/978-3-642-40313-2_47` | Confirmed *MFCS 2013* LNCS 8087 |
| OpenAlex `filter=cites:` | — | **HTTP 429** daily IP cap (resets `2026-12-20T04:40Z`; disclosed) |
| `tools/novelty_grep.py` | Target terms | **`0/139`** |
| `tools/isitsolved_watch.py` | `query "higher-order counter"` | HTTP 200: `outclaim=2, report=17`, **`0` relevant hits** (none concern higher-order counter automata) |
| arXiv synonym search | `all:"higher-order" AND all:"counter" AND all:"automata"` | `8` results (`2610.39678`, `2605.14850`, `2511.21559`, `2302.02163`, `2201.08275`, `1703.04429`, `1605.03149`, `1306.1069`); none settle Problem 1 |
| arXiv author/ID search | `all:"Heussner" AND all:"Kartzow"` / `all:"1306.1069"` | `1` (`1306.1069v1` only) / `0` |
| HexagonMath | `works?q=higher-order+counter+automata` | **`0`** |
| Zenodo (quoted) | `"higher-order counter"` | **`0`** |
| Figshare | `higher-order counter automata` | `0` relevant of `10` |
| GitHub Search | `higher-order counter automata` / `1306.1069` | **`0`** / **`0`** |
| Web search | `Heussner Kartzow` / `higher-order counter` / Problem 1 | **`0`** resolutions found |

No duplicate target in `targets/` or `RESULTS.md`.
