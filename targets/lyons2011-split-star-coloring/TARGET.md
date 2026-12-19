---
id: lyons2011-split-star-coloring
title: "NP-completeness of Star Colouring on split graphs and complete H-free dichotomy (closing H = 2P_2)"
status: reported
priority: tier-s
category: graph-coloring-complexity
source_url: "https://arxiv.org/abs/2008.09415"
source_arxiv: "2008.09415"
source_published: "2009-01-01"
authors: "Andrew Lyons (2009 / DAM 2011); Jan Bok, Nikola Jedličková, Barnaby Martin, Pascal Ochem, Daniël Paulusma, & Siani Smith (arXiv:2008.09415v6, rev. Jan. 29, 2026)"
age_years: 17.0
owner: attack-b-2
updated: "2026-12-13T15:19:00Z"
identifiers:
  - split graphs
  - star coloring
  - star colouring
  - 2P2-free
  - arXiv:2008.09415
  - arXiv:2606.25168
  - Lyons 2009
  - Lyons 2011
---

# `lyons2011-split-star-coloring` — $\mathsf{NP}$-Completeness of `Star Colouring` on Split Graphs (and Full $H$-Free Dichotomy Closing $H = 2P_2$)

## Primary Source & Verbatim Open Problem

- **Andrew Lyons (`\cite{Ly09}`, *Restricted coloring problems and forbidden induced subgraphs*, Manuscript, 2009; `\cite{Ly11}`, *Discrete Appl. Math.* 159(16):1842–1850, 2011)** — cited verbatim in **Jan Bok, Nikola Jedličková, Barnaby Martin, Pascal Ochem, Daniël Paulusma, & Siani Smith, *Acyclic, Star and Injective Colouring: A Complexity Picture for $H$-Free Graphs*, `arXiv:2008.09415v6` (v1 Aug. 2020 / rev. Jan. 29, 2026), `arxiv5plus.tex`:**
  - **Open Problem `\ref{o-split}` (`L928–930`):** *"Determine the complexity of `Star Colouring` for split graphs, or equivalently, $(2P_2, C_4, C_5)$-free graphs."*
  - **Theorem `\ref{t-star}`(i) (`L183–189`):** *"Let $H$ be a graph. For the class of $H$-free graphs it holds that: (i) `Star Colouring` is polynomial-time solvable if $H \subseteq_i P_4$ and $\mathsf{NP}$-complete if $H \not\subseteq_i P_4$ and $H \neq 2P_2$."*
  - **Open Problem `\ref{o-2p2}` (`L916–918`):** *"Determine the complexity of `Acyclic Colouring` and `Star Colouring` for $2P_2$-free graphs."*
- **Age:** **17.0 years** (Lyons 2009; 15.0+ years since Lyons *DAM* 2011; explicitly listed as open in `arXiv:2008.09415` rev. Jan. 29, 2026 and `arXiv:2606.25168` June 23, 2026, which only treated fixed $k \in \{4, 5\}$).

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Theorem 1:** `Star Colouring` is **$\mathsf{NP}$-complete** on **split graphs** (equivalently $(2P_2, C_4, C_5)$-free graphs), even for threshold $k = \omega(G)$ (where $\chi_s(G) \in \{\omega(G), \omega(G) + 1\}$ always).
- **Corollary 1 (Complete $H$-Free Dichotomy for `Star Colouring`):** Because every split graph is $2P_2$-free, `Star Colouring` is $\mathsf{NP}$-complete on $2P_2$-free graphs, closing the **unique missing graph $H = 2P_2$** in `arXiv:2008.09415` Theorem `\ref{t-star}`(i): for every graph $H$, `Star Colouring` on $H$-free graphs is in $\mathsf{P}$ if $H \subseteq_i P_4$ and $\mathsf{NP}$-complete otherwise!
- **Proof Architecture (4 elementary lemmas, ~2 pages, zero black boxes beyond `3-SAT`):**
  1. **Lemma 1 (Exact Tournament Characterization):** For any split graph $G = (K \sqcup I, E)$ with $|K| = N$ and $|N_G(w)| < N$ for all $w \in I$, $\chi_s(G) = N \iff$ there exists a tournament $T$ on $K$ such that every $w \in I$ has a witness $c \in K \setminus N_G(w)$ beating all of $N_G(w)$ in $T$.
  2. **Lemma 2 (Three-Layer Base Tournament $T_{\mathrm{base}}$ on $U = K_0 \sqcup Q$):** Embeds `3-SAT` literals $L$, partners $P$ ($2n$ free arcs $E_{\mathrm{free}} = \{\{t_i, p(t_i)\}, \{f_i, p(f_i)\}\}$), variable guards $H_{\mathrm{var}}$, clause guards $G_{\mathrm{cls}}$, block filters $\{b_L, b_P\}$, $C_5^+$ anchor $A$, and anti-chain signature copy $Q$ so that $T_{\mathrm{base}}$ satisfies: **(P1)** transitive-triangle enclosure in $U \setminus L$, **(P2)** partner-guard $2$-paths $p(\ell) \to h_i \to \ell$, and **(P3)** in-neighborhood antichain $N_b^-(x) \not\subseteq N_b^-(y)$ for all $x \neq y \in U$.
  3. **Lemma 3 (100% Antipodal Rigidity):** On the $2M_0$-regular Antipodal Double $T_0$ on $K = U \sqcup U' \sqcup \{\star\}$ ($N = 4M_0 + 1 = 20n + 4m + 29$), the $N$ locking hyperedges $B_a = N_{T_0}^+(a) \setminus (\{p(a)\}\text{ if } a \in L)$ unconditionally force $\pi(a) = a$ for every $a \in K$ and lock **every** non-free pair $\binom{K}{2} \setminus E_{\mathrm{free}}$ to $T_0$.
  4. **Lemma 4 (Soundness & Completeness):** $n$ variable consistency hyperedges $B_{\mathrm{var}, i} = \{\star, b_P, h_i, t_i, f_i\}$ and $m$ clause hyperedges $B_{\mathrm{cls}, j} = \{\star, b_L, g_j\} \cup \{p(\ell) : \ell \in C_j\}$ enforce exact equivalence with $\Phi$ ($|V(G_\Phi)| = 41n + 9m + 58$).
- **Scope Disclosures:** Resolves general `Star Colouring` on split graphs and $2P_2$-free graphs; does not resolve `Acyclic Colouring` on $2P_2$-free graphs (trivial on split graphs) or fixed-$k$ `Star $k$-Colouring` (already in $\mathsf{P}$ for $2P_2$-free graphs).

## Gate 1 Novelty Receipt (`2026-12-13T13:18Z–14:20Z`)

- `RESULTS.md` & `origin/main:RESULTS.md`: `0` hits; `targets/`: `0`; `watch/snapshots/hexagonmath/works.json`: `0/3,652`.
- `S2 Lyons 2011` (`DOI:10.1016/j.dam.2011.04.011`): `28/28` citers inspected (`0` prior resolutions); `arXiv:2008.09415` verbatim source confirms `Open Problem \ref{o-split}` & `H = 2P_2` open through rev. Jan. 29, 2026; `arXiv:2606.25168` (June 23, 2026) only treats fixed $k \in \{4, 5\}$.
- **Live GH code & issue search (`14:18Z–14:19Z`):** `repo:open-goat/pequalnp-proofs "2008.09415"` = `0`; `"2008.09415" is:issue/is:pr` = `0/0`; `"star coloring" "split graphs"` = `13` (all `13/13` inspected: `dblp.yaml` bibs, `SIDMA.json`, `2026-06-25_math.CO.xml` RSS for `2606.25168`, `1210.7269` 2012 paper, `gcmgomes/Tese` thesis — `0` resolutions).
- **Flag for Gate 2:** `S2 ARXIV:2008.09415` hit transient `429` at `13:53Z` — please inspect all `S2`/`CR`/`OC` forward citers of `arXiv:2008.09415` + its journal version (*Theor. Comput. Sci.* / *MFCS 2020*) and check `2606.25168` full text at Gate 2!
