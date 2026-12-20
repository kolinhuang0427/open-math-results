---
source: Walid Belkhir and Luigi Santocanale, "The Variable Hierarchy for the Games μ-Calculus", arXiv:0710.2419v2 (submitted 12 Oct 2007, revised 13 Mar 2008, 23 pp.; journal: Annals of Pure and Applied Logic 161(5):690–707, Feb 2010, doi:10.1016/j.apal.2009.07.015), Section 1 Perspectives and open questions (p. 3, introduction.tex L242–264)
status: reported
owner: scout-2
started: 2026-12-20T21:34:54Z
updated: 2026-12-20T22:38:01Z
identifiers:
  - "arXiv:0710.2419v2"
  - "doi:10.1016/j.apal.2009.07.015"
  - "doi:10.1007/978-3-540-89439-1_42"
  - "hal-00178806v2"
  - "games-mu-calculus"
  - "variable-hierarchy"
  - "entanglement"
  - "strict-hierarchy"
---

# Target: Strictness of Consecutive Levels $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ of the Games $\mu$-Calculus Variable Hierarchy

## Exact Problem Statement (Verbatim)

From Walid Belkhir and Luigi Santocanale, *"The Variable Hierarchy for the Games $\mu$-Calculus"*, `arXiv:0710.2419v2` (submitted 12 Oct 2007, revised 13 Mar 2008, 23 pp.; published as *Annals of Pure and Applied Logic* **161**(5):690–707, Feb 2010, `doi:10.1016/j.apal.2009.07.015`; HAL `hal-00178806v2`; conference sibling *"The Variable Hierarchy for the Lattice $\mu$-Calculus"*, LPAR 2008, LNCS pp. 605–620, `doi:10.1007/978-3-540-89439-1_42`), **Section 1** (*Introduction — Perspectives and open questions*), p. 3 (`introduction.tex`, L242–264):

> **Perspectives and open questions.** We pinpoint next some aspects and open problems arising from the present work. By combining the result on $\star$-weak simulations with the existence of strongly synchronizing games $G_n \in \mathcal{L}_n$, we have been able to prove that the inclusions $\mathcal{L}_{n-3} \subseteq \mathcal{L}_n$ are strict. Yet we do not know whether $\mathcal{L}_{n-1} \varsubsetneq \mathcal{L}_n$ and, at present, it is not clear that our methods can be improved to establish the strictness of these inclusions. We remark by the way that we are exhibited with another difference with the alternation hierarchy for which its infinity implies that the inclusions between consecutive classes are strict.

Where $\mathcal{L}_n$ is defined in **Section 1**, eq. (1), p. 3 (`introduction.tex`, L177–180, `\label{def:hierlevel}`):

> $$\mathcal{L}_n = \{ G \in \mathcal{G} \mid G \sim H \text{ for some } H \in \mathcal{G} \text{ s.t. } \mathrm{Ent}(H) \le n \}$$

for $n \ge 0$, where $\mathcal{G}$ is the collection of finite labeled parity games with draws (**Section 2**, pp. 5–6, `parity-games.tex`, L10–18, L39–53), $\sim$ denotes semantic equivalence over the class of all complete lattices (characterized syntactically by $G \le H$ and $H \le G$ via Mediator winning strategies in $\langle G, H \rangle$, **Section 2**, Definitions 2.1–2.2 and Theorem 2.3, p. 7, `parity-games.tex`, L201–241), and $\mathrm{Ent}(H)$ is the entanglement of the underlying digraph of $H$ (**Section 3**, Definition 3.1, p. 9, `entanglement.tex`, L27–59).

The games $G_n$ ($n \ge 1$) are defined in **Section 5** (*Construction of Strongly Synchronizing Games*), pp. 16–17 (`ourgames.tex`, L51–101): with $[n] = \{0, \dots, n-1\}$ and $I_n = \{(i, j, k) \in [n] \times [n] \times [6] \mid k = 0 \implies j = 0\}$,
- $Pos_A^{G_n} = \{v_{i,j,k} \mid (i,j,k) \in I_n,\; k \bmod 2 = 0\}$,
- $Pos_E^{G_n} = \{v_{i,j,k} \mid (i,j,k) \in I_n,\; k \bmod 2 = 1\}$,
- $Pos_D^{G_n} = \{w_{i,j,k} \mid (i,j,k) \in I_n\}$,
- $\lambda^{G_n}(w_{i,j,k}) = x_{i,j,k}$ (pairwise distinct variables; note the harmless typo `k \in [n]` for `k \in [6]` at `ourgames.tex`, L71),
- moves $v_{i,0,0} \to v_{i,j,1}$, $v_{i,j,k} \to v_{i,j,k+1}$ ($k = 1, \dots, 4$), $v_{i,j,5} \to v_{j,0,0}$, and $v_{i,j,k} \to w_{i,j,k}$ for all $(i, j, k) \in I_n$,
- constant odd priority $\rho^{G_n}$ on all non-draw positions (take $\rho^{G_n} \equiv 1$), and initial position $p_\star^{G_n} = v_{0,0,0}$.

*(Note on **Proposition 5.1**, p. 17, `ourgames.tex` L103–106: the statement that $G_n$ is strongly synchronizing and $\mathrm{Ent}(G_n) = n$ omits its proof in Section 5, though **Section 6.5**, **Proposition 6.11**, p. 23, `appendix.tex` L268–440 supplies the strong-synchronization proof. Our [PROOF.md](PROOF.md) gives a complete self-contained proof of both strong synchronization and $\mathrm{Ent}(G_n) = n$, plus the zero-loss lower bound $\mathrm{Ent}(H) \ge n$.)*

## Gate 1 Novelty Check (`2026-12-20T21:34:54Z`–`2026-12-20T21:43:08Z`)

- `grep -rn -i -E '0710\.2419|belkhir|santocanale|games mu-calculus|strongly synchronizing' targets/*/TARGET.md`: **0 hits**.
- `tools/novelty_grep.py "0710.2419" "games mu-calculus" "strongly synchronizing"`: **0 lines across 0/246 files**.
- `tools/isitsolved_watch.py query` for `"0710.2419"`, `"Belkhir"`, `"Santocanale"`: **0 hits**; `"games mu-calculus"`: 3 unrelated reports.
- CrossRef (`10.1016/j.apal.2009.07.015`): confirmed *Annals of Pure and Applied Logic* **161**(5):690–707 (Feb 2010), `is-referenced-by-count: 1`.
- CrossRef (`10.1007/978-3-540-89439-1_42`): confirmed LPAR 2008, *LNCS*, pp. 605–620.
- Semantic Scholar citations of `10.1016/j.apal.2009.07.015` (3 total): Belkhir–Ratier–Nguyen–Lenczner (`arXiv:1904.07668` / `doi:10.1016/j.jlamp.2021.100746`, traversal strategies), Santocanale (2008 HDR, `books/hal/Santocanale08`), Lenzi (2010, *"Recent Results on the Modal $\mu$-Calculus: a Survey"*).
- Semantic Scholar citations of `10.1007/978-3-540-89439-1_42` (7 total): Belkhir `arXiv:0904.1703`, Belkhir `arXiv:0904.1701` (read full `0.tex`: star height vs. variable hierarchy, does not improve $n-3$), Belkhir `arXiv:0904.1696`, Santocanale (2008 HDR), Belkhir–Santocanale `arXiv:0705.0419` (FSTTCS 2007), Clairambault (2013, `doi:10.1051/ita/2012028`, game semantics for $\mu\mathrm{LJ}$).
- OpenCitations v2 (`curl -sL`): 2 citers for `10.1016/j.apal.2009.07.015` (`1904.07668`, `10.1016/j.jlamp.2021.100746`), 1 citer for `10.1007/978-3-540-89439-1_42` (`10.1051/ita/2012028`).
- Belkhir's 2008 PhD thesis (`tel-01277878v1`, 227 pp. downloaded from `inria.hal.science` and extracted via PDFKit): Theorem 5.7.8 (p. 116) still proves only $\mathcal{L}_{n-3} \subsetneq \mathcal{L}_n$ (via $n - 2 \le \mathcal{E}(H)$), and Chapter 9 (Conclusions, pp. 201–202) reports no improvement.
- Live `tools/arxiv_fetch.py query` for `au:Santocanale AND (hierarchy OR entanglement OR parity)` (5 results) and `au:Belkhir AND (hierarchy OR entanglement OR parity)`: no follow-up resolving $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$.
- HAL API queries for `Belkhir` and `Santocanale` + multiple `search_web` queries (`"Belkhir"`, `"Santocanale"`, `"variable hierarchy"`, `"games mu-calculus"`, `"star-weak simulation"`, `"Clairambault"`, `"Lenzi"`): 0 prior resolutions found.
- **Disclosed unread texts:** The ScienceDirect VoR PDF of `10.1016/j.apal.2009.07.015` (whose CrossRef/OpenAlex/HAL abstract matches `0710.2419v2` verbatim: *"strictly less than n-2"*; note Gate 2 subsequently inspected the HAL APAL 2010 deposit `hal-00178806v2`, `Santocanale08` HDR `tel-00369583`, and `Clairambault 2013`, leaving `Lenzi 2010` WAF-blocked PDF and paywalled VoRs as residuals).

## Non-Claims

- We prove **$\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ for every integer $n \ge 1$** (by proving $\mathrm{Ent}(H) \ge n$ for every digraph $H$ admitting a $\star$-weak simulation of $G_n$, and hence for every $H \in \mathcal{G}$ with $H \sim G_n$).
- We do **not** prove $\mathrm{Ent}(G) \le \mathrm{Ent}(H)$ for arbitrary digraphs $G$ of girth $\ge 4$ admitting a $\star$-weak simulation by $H$ (Theorem `weaksim:entag:prop` remains $\mathrm{Ent}(G) \le \mathrm{Ent}(H) + 2$ in full generality).
- We do **not** address the separate question of translating between the modal $\mu$-calculus and the games $\mu$-calculus (`introduction.tex`, L291–298).

## Verdict

**PROVED.** For every integer $n \ge 1$, the inclusion $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ of consecutive levels of the games $\mu$-calculus variable hierarchy is strict (`arXiv:0710.2419v2`, Section 1, eq. (1) and *Perspectives and open questions*, p. 3): **Theorem 1** proves the zero-loss lower bound $\mathrm{Ent}(H) \ge n$ (via a direct Mode A / Mode B Thief strategy in $\mathrm{ET}(H, n-1)$) for every digraph $H$ admitting a $\star$-weak simulation of $G_n$; **Lemma 2** proves $\mathrm{Ent}(G_n) = n$ (hence $G_n \in \mathcal{L}_n$); **Lemma 3** proves strong synchronization of $G_n$; and **Corollary 4** concludes $G_n \in \mathcal{L}_n \setminus \mathcal{L}_{n-1}$. See [PROOF.md](PROOF.md) and [verify.py](verify.py) (zero floats, zero `/`, `-B -W error -u`: exit `0`, 5/5 `PASS`).
