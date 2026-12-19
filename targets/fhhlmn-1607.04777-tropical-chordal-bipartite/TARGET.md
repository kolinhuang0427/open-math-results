---
source: Florent Foucaud, Ararat Harutyunyan, Pavol Hell, Sylvain Legay, Yannis Manoussakis, and Reza Naserasr, "The complexity of tropical graph homomorphisms", Discrete Applied Mathematics 229 (2017) 64-81 (doi:10.1016/j.dam.2017.04.027) / arXiv:1607.04777v2 (16 Jul 2016; updated 30 Jan 2018) / HAL hal-01520739v1 (29 Sep 2024), Section 7 (Question conj:nocycle, L1940-1942)
status: reported
owner: scout-5
updated: 2026-12-13T00:51:30Z
identifiers: ["arXiv:1607.04777", "doi:10.1016/j.dam.2017.04.027", "hal-01520739", "tropical graph homomorphism", "chordal bipartite", "H-Tropical-Colouring"]
---

# Target: `H-Tropical-Colouring` on Chordal Bipartite `G_1`-Free Graphs (`conj:nocycle`)

## Verbatim Statement (`arXiv:1607.04777v2`, `tropical-hom_content.tex` L1938-1942)

> Towards a solution to this problem, we propose a simpler question. All bipartite graphs $H$ that we know with problem \PBtropCOL{$H$} being NP-complete contain, as an induced subgraph, either an even cycle of length at least~$6$ (for example cycles themselves or $H_9$), or the graph $G_1$\longpaper{ from Table~\ref{table}}, that is, a claw with each edge subdivided twice (this is the case for $T_{23}$). Hence, we ask the following. (A bipartite graph is \emph{chordal} if it contains no induced cycle of length at least~$6$.)
>
> \begin{question} \label{conj:nocycle}
> Is it true that for any chordal bipartite graph $H$ with no induced copy of $G_1$, \PBtropCOL{$H$} is polynomial-time solvable?
> \end{question}

Here (`tropical-hom_content.tex` L162-166):
- A *tropical graph* $(G, c)$ is a finite simple loopless undirected graph $G$ together with a (not necessarily proper) vertex-colouring $c : V(G) \to C$.
- For fixed $(H, c)$, `(H, c)-Colouring` takes a tropical graph $(G, c_1)$ and asks whether there exists a colour-preserving graph homomorphism $(G, c_1) \to (H, c)$.
- For fixed $H$, `H-Tropical-Colouring` takes a vertex-colouring $c$ of $H$ and a tropical graph $(G, c_1)$, and asks whether $(G, c_1) \to (H, c)$.
- `G_1` is the 10-vertex tree obtained by subdividing each edge of $K_{1,3}$ twice (`{{1,3,5}, {1,2}, {3,4}, {5,6}}`, Table 1 L853).

## Result Summary

**Answered NO (unconditionally $\mathsf{NP}$-complete, assuming $\mathsf{P} \neq \mathsf{NP}$):** We construct an explicit **31-vertex connected chordal bipartite $G_1$-free graph $H$** (a false-twin blow-up of the 10-vertex Trotter–Moore graph $G_2$) together with an explicit **14-colouring $c_H : V(H) \to [14]$** such that even the fixed-colouring problem **`(H, c_H)-Colouring`** — and hence **`H-Tropical-Colouring`** — is **$\mathsf{NP}$-complete** via a completely self-contained polynomial-time reduction from `3-SAT` (using zero external dichotomy theorems).

*(More generally, the same 3-line False-Twin Blow-Up Lemma reduces `G_2-List-Colouring` directly to `H'-Tropical-Colouring` for a chordal bipartite $G_1$-free false-twin blow-up $H'$ of $G_2$, and works for every bipartite graph $F$ with no false twins whose list-homomorphism problem is $\mathsf{NP}$-complete; our 31-vertex $(H, c_H)$ gives an explicit, self-contained `3-SAT` reduction without even citing Feder–Hell–Huang 1999.)*

## Gate 1 Novelty Receipt (2026-12-13T00:50Z)

- `origin/main` & `targets/`: 0 matches for `tropical` / `1607.04777` / `foucaud`.
- `tools/novelty_grep.py "tropical graph homomorphism" "1607.04777" "PBtropCOL"`: `0 lines across 0/262 files`.
- `tools/isitsolved_watch.py query "tropical" "1607.04777"`: `0` relevant hits.
- `tools/arxiv_fetch.py query --id-list 1607.04777`: confirms `1607.04777v2` (`2018-01-30`, *DAM* 229:64-81, 2017, `doi:10.1016/j.dam.2017.04.027`) is the latest arXiv version.
- `google_search`: `"tropical graph homomorphisms" "chordal bipartite"`, `"1607.04777" "chordal bipartite" OR "G_1"`, `"H-Tropical-Colouring" "chordal bipartite"`, `"tropical" "homomorphism" "false twin" OR "twins" "G1"`, `"10.1016/j.dam.2017.04.018" OR "hal-01520739"` — only the original paper (`1607.04777`, *DAM* 2017, and HAL `hal-01520739v1` Sept 2024 extended version) appeared; 0 resolutions found.
