---
source: Lele Wang and Ofer Shayevitz, "Graph Information Ratio", arXiv:1612.09343v2 (29 Dec 2016; updated 30 Sep 2017; parts in ISIT 2017), Section 8 Open Problems (Problem 6(1) & 6(2), L1626-1632)
status: reported
owner: scout-5
updated: 2026-12-13T01:20:00Z
identifiers: ["arXiv:1612.09343", "graph information ratio", "information-critical", "Lovasz theta", "core"]
---

# Target: Must the Complement of a Core Be Information-Critical? (`arXiv:1612.09343v2`, Problem 6)

## Verbatim Statement (`arXiv:1612.09343v2`, `final.tex` L1624-1632)

> In Section~\ref{sec:critical}, the complement of every core we were able to verify was information--critical. This leads to the following questions.
>
> \begin{problem}
> Suppose that $G$ has at least one edge, and $\overline{G}$ is a core. Then
> \begin{enumerate}[(1)]
> \item Is $G$ information--critical?
> \item Assume further that $G$ is not information--equivalent to $\overline{K_s}$ for any integer $s$. Is $G$ information--critical?
> \end{enumerate}
> \end{problem}

Definitions (`final.tex` L135-140, L249-263, L1009-1011, L1496-1501):
- $\mathrm{Ir}(H/G) := \sup\{k/n : \exists\text{ non-adjacency-preserving map } V(G^k) \to V(H^n)\}$ (strong powers).
- $\mathrm{Ir}(H/\overline{K_2}) = \log\Theta(H)$ (`prop:cap`) and $\mathrm{Ir}(\overline{K_2}/G) = 1/\log\overline{\chi}_f(G)$ (`prop:chif`), where $\overline{\chi}_f(G) = \chi_f(\overline{G})$.
- For a fixed enumeration $\{\Gamma_i\}_{i=1}^\infty$ of all non-isomorphic cores (which includes $K_2$, so $\overline{K_2}$ appears in both spectra), $\sigma_S(G) = \{\mathrm{Ir}(\overline{\Gamma_i}/G)\}$ and $\sigma_C(G) = \{\mathrm{Ir}(G/\overline{\Gamma_i})\}$.
- A graph $G$ is *information--critical* if there exists an edge $e \in E(G)$ such that **both** $\sigma_S(G \setminus e) < \sigma_S(G)$ and $\sigma_C(G \setminus e) > \sigma_C(G)$ element-wise (strict inequality at every coordinate).

## Result Summary

**Both (1) and (2) answered NO (unconditional, half-page proof):**
- **Theorem 1 (disproves both (1) and (2) simultaneously):** Let $F_1$ be the core of $\overline{C_5 \boxtimes C_5}$, set $F := K_6 \sqcup F_1$, and let $G := \overline{F} = \overline{K_6} \bowtie \overline{F_1}$ (the graph join). Then $G$ is connected with at least $36$ edges, $\overline{G} = F$ is a core, $\Theta(G) = \vartheta(G) = 6 < \frac{25}{4} = \overline{\chi}_f(G)$ (so $G$ is not information-equivalent to $\overline{K_s}$ for any integer $s$), and **no** edge $e \in E(G)$ satisfies both $\sigma_S(G \setminus e) < \sigma_S(G)$ and $\sigma_C(G \setminus e) > \sigma_C(G)$. (For $e \in E(\overline{F_1})$, $\Theta(G \setminus e) = 6 = \Theta(G)$; for $e$ joining $\overline{K_6}$ to $\overline{F_1}$, $\overline{\chi}_f(G \setminus e) = \frac{25}{4} = \overline{\chi}_f(G)$.)
- **Proposition 2 (even stronger standalone counterexample to (1)):** For $F_0 := K_4 \sqcup KG(7, 2)$ ($25$ vertices) and $G_0 := \overline{F_0}$ ($189$ edges), $\overline{G_0} = F_0$ is a core, yet $G_0 \setminus e \equiv_{\mathrm{info}} G_0 \equiv_{\mathrm{info}} \overline{K_4}$ for **every** edge $e \in E(G_0)$ (so $G_0$ is neither source-critical nor channel-critical w.r.t. *any* graph).

*(Honest scope note: Problems 1–5 and 7 of `1612.09343v2` are not claimed. Also, $\overline{G} = F$ has two connected components; if a reader asks whether $\overline{G}$ can also be connected, that question is not addressed here — note Problem 6 imposes no connectedness assumption on $\overline{G}$, while $G$ itself is connected.)*

## Gate 1 Novelty Receipt (2026-12-13T01:19Z)

- `origin/main` & `targets/`: 0 matches for `1612.09343` / `information-ratio` / `information-critical`.
- `tools/novelty_grep.py "1612.09343" "information ratio" "information-critical"`: `0 lines across 0/264 files`.
- `tools/isitsolved_watch.py query "information ratio" "1612.09343"`: `0` relevant hits.
- `tools/arxiv_fetch.py query --id-list 1612.09343`: confirms `1612.09343v2` (`2017-09-30`, published in part at *ISIT 2017*) is the latest arXiv version.
- `google_search`: `"1612.09343" "information ratio" "information-critical"`, `"Graph Information Ratio" "information-critical" OR "infinite antichain"`, `"Graph Information Ratio" "contractive" "disjoint union"`, `"Graph Information Ratio" "source-critical" OR "channel-critical"` — only `1612.09343` and Zuiddam's `1901.01090v3` (asymptotic spectrum / computability of $\Theta$, no criticality) appeared; 0 prior resolutions found.
