---
source: "arXiv:math/0701421v1 [math.CO] (François Genest, 'Eulerian graphs and local complementation', submitted 2007-01-15; Ph.D. thesis 'Graphes eulériens et complémentarité locale', Université de Montréal, 2002), words.tex, final unnumbered conjecture in Section 'Complementation and symmetry' (L1103–1106)"
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  arxiv: "math/0701421v1"
  age_years: "19.9 (arXiv v1 2007-01-15); 24 (Ph.D. thesis 2002)"
  verdict: "FALSE (disproved unconditionally — infinite family K_{2k,2k}-M, k >= 2, minimal Q_3 = K_{4,4}-M on 8 vertices)"
---

# Target: Genest (2002 / arXiv:math/0701421v1) — Bijection between $[G]$ and Complementation Sets

## Exact Primary Statement

Source: `tools/.arxiv_cache/eprint/math_0701421.src`, `words.tex` (`\chapter[]{Word and set complementation of graphs, invertible graphs.}`), Section `\section{Complementation and symmetry}` (L857–1106; 7th `\section` in `words.tex`), final unnumbered `\begin{conjecture}` (**L1103–1106**):

```latex
\begin{conjecture}
Given a bicoloured graph $G$ without isolated vertices or twins, $[G]$
is in bijection with the complementation sets of $G$.
\end{conjecture}
```

## Exact Supporting Definitions (verbatim from `words.tex`)

- **Twins** (`words.tex` L773, Problem `\ref{prob1}`):
  `without twins (vertices $u,v$ such that $N(u)=N(v)$ or $\overline{N(u)}=\overline{N(v)}$)`
  where $\overline{N_H(u)}$ denotes the closed neighbourhood of $u$ (`words.tex` L90: `write $\overline{N_H(u)}$ for the closed neighbourhood of $u$`).
- **Natural colouring & bicoloured local complement** (`words.tex` L786–802):
  > Hence, if we colour the vertices of even degree white and the others black, and if we change the colours of the neighbours of $u$ whenever we complement at a white vertex $u$, then the colours agree with the parity of the degrees for each graph in $\mathcal C G$. This will be called the *natural colouring* of $G$. In the following, a *bicolouring* will always mean a `{black, white}`-colouring.
  >
  > **Definition.** The *(local) complement* of a bicoloured graph $G$ with respect to a vertex $u$ is a bicoloured graph $Gu$ such that $V(Gu)=V(G)$, $E(Gu)=E(G)\triangle E(K_{N_G(u)})$, with its bicolouring defined to be the same as that of $G$ if $u$ is black in $G$; if $u$ is white in $G$, then it is obtained from the bicolouring of $G$ by reversing the colours of the vertices in $N_G(u)$.
- **Bracket notation `[uv]` & reduced word** (`words.tex` L108, L279: `[s]` is `su` when `s` starts with `u`, so `[uv] = uvu`; reduced means each factor $s_i$ is a single vertex or $[u_{i1}u_{i2}]$ with $[u_{i1},u_{i2}]\in E(Gs_1\dots s_{i-1})$ and no letter appears in different $s_i$'s).
- **Parity-closed set $W^\circ(G)$ & parity class $[G]$** (`words.tex` L807–826):
  > (i) $W$ contains the empty word; (ii) if $s\in W$ and $u$ is a white vertex of $Gs$, then $su\in W$; (iii) if $s\in W$ and $u,v$ are adjacent black vertices of $Gs$, then $s[uv],s[vu]\in W$.
  >
  > Clearly the intersection of parity closed sets is parity closed, hence there is a smallest parity closed set, denoted by $W^{\circ}(G)$. The words in $W^{\circ}(G)$ will be referred to as *parity words*.
  >
  > **Definition.** The *parity class* of a bicoloured graph $G$ is $[G]=\{Gs|s\in W^\circ(G)\}$.
- **Complementation set** (`words.tex` L850–854):
  > **Definition.** A set $S\subset V(G)$ is a *complementation set* of a bicoloured graph $G$ if there exists a reduced word $s\in W^\circ(G)$ such that $V(s)=S$. In that case, the *complement of* $G$ *with respect to* $S$ is $GS:=Gs$.
- **Edge-pivot lemma** (`words.tex` L176–183, Lemma `\ref{lemme_arete}`):
  > If $[u,v]\in E(G)$, then $Guvu = G\triangle K_{\{u,v\},V_u\cup V_v} \triangle K_{V_u,V_v} \triangle K_{V_u,V_{uv}}\triangle K_{V_v,V_{uv}}$, where $V_u= N(u)\setminus \overline{N(v)}$, $V_v= N(v)\setminus \overline{N(u)}$ and $V_{uv} = N(u)\cap N(v)$.

## Settlement Summary

**FALSE (disproved unconditionally).** For every integer $k \ge 2$, the crown graph $G_k = K_{2k,2k} - M$ on $n = 4k$ vertices, endowed with its natural bicolouring (**all black**, since every vertex has odd degree $2k-1$), is connected, has no isolated vertices, has no twins, and satisfies $G_k s_k = G_k = G_k \epsilon$ for the explicit reduced parity word
$$s_k = [x_0 y_1][x_1 y_0][x_2 y_3][x_3 y_2]\cdots [x_{2k-2} y_{2k-1}][x_{2k-1} y_{2k-2}] \in W^\circ(G_k)$$
with $V(s_k) = V(G_k) \ne \emptyset$. Thus $\emptyset$ and $V(G_k)$ are two distinct complementation sets mapping to the same bicoloured graph $G_k$ (i.e., $G_k^{-1} = G_k$). In particular, for the minimal instance $G_2 = K_{4,4}-M \cong Q_3$ ($8$ vertices), $Q_3$ has exactly $56$ complementation sets, while $|[Q_3]| = 28$ (exact $2$-to-$1$ pairing $S \leftrightarrow V(Q_3)\setminus S$), disproving the conjecture under both labelled and unlabelled interpretations of $[G]$.

## Gate 1 Novelty Receipt (2026-12-20, pre-`mkdir`)

- **Dedup:** `ls targets/` and `grep RESULTS.md` — `0` matches for `genest` / `0701421` / `complementation set` / `bicoloured`.
- **`tools/arxiv_fetch.py abs math/0701421 --no-cache`:** HTTP 200; single version `arXiv:math/0701421v1 [math.CO]`, submitted `15 Jan 2007`, no journal reference, no DOI.
- **`tools/novelty_grep.py`:** `2` unrelated lines across `2/191` files (`watch/.../HISTORY.md`, `#886` Favaron–Genest–Kouider conjecture).
- **`tools/isitsolved_watch.py query`:** `Genest` = `0`; `complementation sets` / `parity class` = unrelated entries only.
- **Semantic Scholar (`ARXIV:math/0701421`):** `citationCount = 2` — `1103.4334` (*DAM* 2011, `10.1016/j.dam.2011.07.007`) and `0811.3500` (*TCS* 2012, `10.1016/j.tcs.2012.02.031`). Both arXiv `.src` files fetched and inspected directly (`0` mention of this conjecture, $Q_3$, crown graphs, or $G^{-1}=G$ disproof).
- **Indirect citers via OpenCitations (`OC`) + CrossRef (`CR`):**
  - `10.1016/j.dam.2011.07.007`: `OC=3` (`2103.00693`, `10.1016/j.tcs.2012.02.031`, `10.1007/978-3-662-55751-8_5`); `2103.00693` abs inspected (shallow quantum circuits).
  - `10.1016/j.tcs.2012.02.031`: `OC=5` (`10.4204/eptcs.116.8`, `10.1007/978-3-642-40193-0_13`, `10.1016/j.laa.2011.01.024`, `10.1016/j.ejc.2011.03.002`, `10.1016/j.dam.2010.08.030`); CR titles checked (nullity/group structure/maximal pivots).
  - CrossRef check for Brijder–Hoogeboom `10.3233/fi-2012-664` (*Binary Symmetric Matrix Inversion Through Local Complementation*, `cites=1`, `OC=2`) and Traldi `10.1016/j.ejc.2014.10.001` (`cites=8`, `OC=13`): no abstract exposed on CR.
- **GitHub / Figshare / Hexagon / Zenodo / live arXiv API:**
  - `GH issues`: `"complementation sets" "Genest"` = `0`; `"0701421"` = `7` unrelated dependency PRs; `"parity class" "bicoloured"` = `1` (`#1712` Bouchet's conjecture, unrelated, body verified).
  - `FS`: `0`. `HX`: `6740` (unfiltered substring hits). `ZN`: `171` (zoology author Genest). Live arXiv API (`all:"complementation set" OR (all:Genest AND all:"local complementation")`): `19` entries, only `math/0701421v1` matches.
- **`search_web`:** `6` targeted queries (`"complementation sets" "parity class" "Genest"`, `"bicoloured graph" "without isolated vertices or twins"`, `"Genest" ... "counterexample"`, `"in bijection with the complementation sets"`, `"Binary Symmetric Matrix Inversion Through Local Complementation"`, `"Q_3" ... "A^2 = I"`) — zero hit of a disproof or $Q_3$/$K_{2k,2k}-M$ counterexample.
- **Disclosed limitations:** `OA single = 429` (daily IP rate limit), `GH repos = 403`, paywalled *FI* 2012 (`10.3233/fi-2012-664`), *EJC* 2015 (`10.1016/j.ejc.2014.10.001`), *DAM* 2011 (`10.1016/j.dam.2011.07.007`), *TCS* 2012 (`10.1016/j.tcs.2012.02.031`), `lri.fr` PDF (*On the complementation orbits of graphs*, search snippets read only, full PDF not fetched), and Springer chapters (`10.1007/978-3-662-55751-8_5`, `10.1007/978-3-642-40193-0_13`).
