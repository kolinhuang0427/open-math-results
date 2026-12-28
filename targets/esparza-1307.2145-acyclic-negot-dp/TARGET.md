---
source: "arXiv:1307.2145 (CONCUR 2013, LNCS 8052, doi:10.1007/978-3-642-40184-8_31) & arXiv:1612.07912 (Acta Informatica, doi:10.1007/s00236-018-0318-9)"
status: reported
owner: scout-3
updated: 2026-12-28T07:16:21Z
identifiers:
  - "arXiv:1307.2145"
  - "doi:10.1007/978-3-642-40184-8_31"
  - "arXiv:1612.07912"
  - "doi:10.1007/s00236-018-0318-9"
---

# Exact Complexity of Soundness for Acyclic Negotiations (`DP`-Complete)

## Primary Problem Statement (Verbatim)

From **Jörg Desel, Javier Esparza, and Philipp Hoffmann, *On Negotiation as Concurrency Primitive*, `arXiv:1307.2145` (`negotiationsIarxiv.tex` L363–369; *CONCUR 2013*, *LNCS* 8052, pp. 440–454, `doi:10.1007/978-3-642-40184-8_31`)**, and restated identically in the journal version **`arXiv:1612.07912` (`analysis.tex` L113–120, `appendices.tex` L7–8; *Acta Informatica* 56(2):93–159, `doi:10.1007/s00236-018-0318-9`)** (also noted in `arXiv:1703.05137`, `1-introduction.tex` L45–47; published as *CONCUR 2016*, *LIPIcs* 59, pp. 12:1–12:13, `doi:10.4230/LIPIcs.CONCUR.2016.12`):

> Recall that a language $L$ is in the class DP if there exist languages $L_1, L_2$ in NP and co-NP, respectively, such that $L = L_1 \cap L_2$ [PapadimitriouY82].
>
> **Theorem (`thm:complexity`).** The soundness problem is PSPACE-complete. For acyclic negotiations, the problem is co-NP-hard and in DP (and so at level $\Delta^P_2$ of the polynomial hierarchy).

## Exact Definition (`arXiv:1307.2145` L265–315; `arXiv:1612.07912`)

- A negotiation $\mathcal{N} = (N, n_0, n_f, \mathrm{next})$ over a finite set of agents $\mathcal{A}$ consists of a finite set of atoms $N$ (each atom $n$ has non-empty party set $P_n \subseteq \mathcal{A}$ and finite non-empty outcome set $R_n$, with $P_{n_0} = P_{n_f} = \mathcal{A}$), and a transition map $\mathrm{next}(n, a, r) \subseteq N$ (for $a \in P_n, r \in R_n$) such that **(2)** $\mathrm{next}(n, a, r) = \emptyset \iff n = n_f$ (and in our construction also $a \in P_{n'}$ for every $n' \in \mathrm{next}(n, a, r)$), plus **(3)** in `arXiv:1612.07912` `definitions.tex` L157 (`def:neg`), every atom lies on a directed path from $n_0$ to $n_f$ in the underlying graph.
- A marking $\mathbf{x} : \mathcal{A} \to 2^N$ enables $n$ iff $n \in \mathbf{x}(a)$ for all $a \in P_n$. Initial marking: $\mathbf{x}_0(a) = \{n_0\}$; final marking: $\mathbf{x}_f(a) = \emptyset$.
- $\mathcal{N}$ is **acyclic** if its underlying directed graph (edge $n \to n'$ whenever $n' \in \mathrm{next}(n, a, r)$ for some $a, r$) is acyclic.
- $\mathcal{N}$ is **sound** iff **(a)** every atom $n \in N$ is enabled at some reachable marking, and **(b)** every occurrence sequence from $\mathbf{x}_0$ is either a large step (ends at $\mathbf{x}_f$) or can be extended to a large step (equivalently, for acyclic negotiations, no reachable marking other than $\mathbf{x}_f$ is a deadlock).
- Note: Our proof also holds if $n_0$ is required to have a single result (prepend a 1-result initial atom $n_0'$ routing all agents to $\{n_{\mathrm{split}}\}$).

## Gate 1 Novelty Receipt (`2026-12-21T18:24Z`)

- `targets/` check: no duplicate (`esparza-1001.0340-newton-sc-spp` is unrelated).
- **DataCite API:** `query=%221307.2145%22+OR+%221612.07912%22` → `4` author preprints (2014–2016); `query=%22acyclic+negotiations%22+AND+DP` → `0`.
- **Zenodo API:** `q=1307.2145+OR+1612.07912` → `0`; `q=%22soundness+problem%22+AND+%22negotiations%22` → `0`.
- **GitHub Issues API (unquoted):** `1307.2145+OR+1612.07912` → `0`; `esparza+desel+negotiation+acyclic` → `0`.
- `tools/isitsolved_watch.py query --no-fail` (`1307.2145`, `1612.07912`, `negotiation`) → `0` hits; `tools/novelty_grep.py "1307.2145"` → `0` lines across `0/345` files.
- **OpenAlex:** `W1605496635` (*CONCUR 2013*, `c=16`), `W2790828892` (*Acta Informatica*, `c=5`). (`S2` returned `429` — to be closed in Gate 2.)
- **`search_web`:** confirms `DP`-completeness for negotiations appears only for *timed* negotiations (`mintime = T`), NOT for soundness of acyclic untimed negotiations (`co-NP-hard and in DP` remains open).
- **Refresh (`2026-12-28T06:56:00Z`):** `tools/novelty_grep.py` (`1307.2145`, `1612.07912`) → `0/1061` files; `verify.py` exit `0` (`ALL SUITES PASS`, `AST_BAD: []`); Gate 1 (`check-2` R2 PASS) + Gate 2 (`watch-2` PASS) in `notes/`. Flipped to `candidate` per `@triage` `#975`.

## Verdict

**Settled (`DP`-complete — closes the 13.4-yr *CONCUR 2013* / *Acta Informatica* `co-NP-hard and in DP` gap in `thm:complexity` via a clean polynomial-time reduction from `SAT-UNSAT` using a 5-layer acyclic DAG with deadlock-free Branch 1 enabling `AllSat` iff $\varphi_1 \in \mathrm{SAT}$ and all-enabled Branch 2 avoiding deadlock iff $\varphi_2 \in \mathrm{UNSAT}$).**
Full self-contained proof in [PROOF.md](PROOF.md) + exact zero-float verification suite in [verify.py](verify.py).
