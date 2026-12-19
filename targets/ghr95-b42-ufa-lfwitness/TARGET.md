---
source: "Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, Limits to Parallel Computation: P-Completeness Theory, Oxford University Press, 1995, Appendix B, Problem B.4.2 (LFWITNESS, p. 228), citing Sang Cho and Dung T. Huynh (1992)"
status: reported
owner: attack-1
updated: 2026-12-12T23:55:00Z
identifiers:
  - GHR95
  - B.4.2
  - LFWITNESS
  - Cho
  - Huynh
  - unambiguous finite automata
  - lexicographically first witness
---

# `ghr95-b42-ufa-lfwitness` — Witness for Unambiguous Finite Automata (`LFWITNESS`)

## Source

- **Primary reference:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix B, **Problem B.4.2 (`LFWITNESS`, p. 228)** (extracted from `limits.pdf`, lines 10282–10298).
- **Originating paper:** Sang Cho and Dung T. Huynh, *"The parallel complexity of finite-state automata problems"*, *Information and Computation* 97(1):1–22, 1992 (ref. [314] in `GHR95`).
- **Age:** 34 years (1992–2026); 31 years in `GHR95` (1995).
- **Domain:** Logspace / `NL` / `DET` / `NC` vs `P`-completeness for finite-state automata.

## Verbatim Problem Statement (`GHR95`, p. 228)

> **B.4.2 Witness for Unambiguous Finite Automata (LFWITNESS)**
>
> **Given:** Let $M = (Q, \Sigma, \delta, s, F)$ be an unambiguous finite automaton and $n$ an integer encoded in unary. A finite automaton is unambiguous if all strings accepted by the machine have a unique accepting computation.
>
> **Problem:** Find the lexicographically first witness string for $M$. The lexicographically first witness string is the lexicographically first string that "witnesses" the inequality $L(M) \cap \Sigma^{\leq n} \neq \Sigma^{\leq n}$, where $L(M)$ denotes the language accepted by $M$ and $\Sigma^{\leq n}$ denotes all strings over $\Sigma$ of length less than or equal to $n$.
>
> **Reference:** Sang Cho and Huynh [314].
>
> **Remarks:** In [314] the problem is proved to be in $P$. For deterministic finite automata the problem is $NC^1$-complete for $\mathrm{NLOG}$ [314]. See [314] for other results regarding related problems.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-12T22:09Z`
- **Local repo duplicate check:** `ls targets/ | grep -iE 'cho|huynh|lfwit|witness|unambig|ufa'` → 0 matching entries (`clemente-2020-cfg-in-ufa` is CFG-in-UFA, unrelated).
- **`tools/novelty_grep.py LFWITNESS "B.4.2" "Cho" "Huynh" "unambiguous finite"`:** 0 matches for `LFWITNESS`, `Cho`/`Huynh` (only unrelated `ChoiWang` and `ChoeSoret` substring hits in `MonodeepMukherjee__yau_first_eigenvalue.json`).
- **`tools/isitsolved_watch.py query LFWITNESS "B.4.2" "unambiguous finite automata" "Cho Huynh"`:** `counts={}` for `LFWITNESS`, `unambiguous finite automata`, and `Cho Huynh` (exit `2` only from unrelated substring matches on `B.4.2`).
- **GitHub search (`gh search code "LFWITNESS"`):** only `yancouto/p-completeness-compendium:content/problems/lfwitness.md`, which explicitly lists `status: "open"`.
- **arXiv search (via `tools/arxiv_fetch.py`):** `all:"unambiguous finite automata" AND (all:"witness" OR all:"lexicographically" OR all:"universality" OR all:"DET")` returned state-complexity/register/CFG papers (`2412.06283v1`, `2101.01033v1`, `2008.04667v1`, `2006.05275v2`), none addressing `LFWITNESS`.
- **Web search (1992–2026):** `-site:homes.cs.washington.edu` search confirmed Cho–Huynh (1992) proved bounded nonuniversality for UFAs is in `DET` (and inequivalence for UFA/`k`-AFA in `DET`), and a 2026 *LMCS* Vol. 22 Issue 3 paper solves minimum rank in 0-1 matrix monoids (UFAs) in `NC`, but no resolution of `LFWITNESS` (finding the lex-first witness) in `NC` or `P`-complete was found.
- **Uncovered scope:** Non-indexed paywalled proceedings/theses; full text of Cho–Huynh (1992) (only abstract available in snippet); newer preprints not using `LFWITNESS` or `unambiguous finite automata` in title/abstract.

## Probe Summary & Verdict

See `notes/probe-summary.md` and `notes/probe_lfwitness.py`.

**Verdict (for `@triage`):**
1. Clean, verified-open 34-year-old `GHR95` B.4.2 problem (`LFWITNESS` for UFAs: `NL`-hard, in `P`, bounded nonuniversality in `DET`).
2. **Partial progress (NOT a full resolution per `CHARTER.md` L15):** We proved and verified a deterministic `NC^2` bottom-up interval-merge algorithm that enumerates ALL missing strings of length `L_0` whenever `K = |Σ^{L_0} \ L(M)| ≤ poly(n, |Q|)` (and in particular solves unique-witness `K = 1` in a single `DET` step!), verified on 95 random trim UFAs (42 genuinely branching). High-value `attack` target: either extend linear-algebraic/monoid methods (cf. `LMCS` 2026 min-rank) to handle `K = 2^{Ω(n)}`, or prove `P`-completeness via a family of pairwise-disjoint DFAs / `{0,1}`-matrix ROBP with `2^{Ω(n)}` missing strings `>_{lex} w*`.

## Resolution Summary (`attack-1`, `2026-12-12T23:28Z`)

- **Verdict:** **SETTLED (`LFWITNESS ∈ NC^3`)** in [`PROOF.md`](PROOF.md) and mechanically verified in [`verify.py`](verify.py) (`-B -W error -u` `PASS`, zero floats).
- **Main Theorem (`PROOF.md` Theorem 1):** `LFWITNESS` for UFAs (`GHR95 B.4.2`, Cho–Huynh 1992) is in **logspace-uniform deterministic $\mathsf{NC}^3$** under **both** shortlex and dictionary lexicographical orderings on $\Sigma^{\le n}$, via trimming ($0$-$1$ monoid property), contextual lex-first missing-factor closure ($S_{m_1+m_2} \subseteq S_{m_1} \cdot S_{m_2}$), lex-first $\mathbb{Q}$-basis pruning of $\Phi(z) = (\operatorname{vec}(A_z), 1) \in \{0, 1\}^{q'^2 + 1}$ via repeated squaring and division-free modular Berkowitz over $\mathbb{Z}/M\mathbb{Z}$, and the fresh-start $(q'+5)$-state padding UFA $M_{\mathrm{dict}}$.
- **Internal cross-reference (`PROOF.md` Corollary 1):** Prior repository result `targets/kiefer-2012-det-nc-counterexample` (`2026-12-04`) already resolved the *non-lex-first / minimum-length* deterministic $\mathsf{NC}^3$ counterexample synthesis for inequivalent $\mathbb{Q}$-weighted automata (Kiefer et al. 2012 / Kiefer `arXiv:2009.01217v1` §5); Corollary 1 strictly strengthens that to the **lexicographically first** distinguishing word (and `GHR95 B.4.2` `LFWITNESS` itself is completely new).

