---
source: arXiv:1103.3756v5 (v1 2011-03-19; v5 2012-09-21) / The Electronic Journal of Combinatorics 19(1) (2012), #P32
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:1103.3756
  - arXiv:1103.3756v5
  - arXiv:1103.3756v1
  - doi:10.37236/2036
  - doi:10.48550/arXiv.1103.3756
  - openalex:W2097029176
---

# Target: Non-Forced Vertex Equality Bound in Foucaud–Perarnau (`1103.3756`)

## Primary Source Statement (Exact Verbatim Quotes)

**Paper:** Florent Foucaud and Guillem Perarnau, *"Bounds for identifying codes in terms of degree parameters"*, `arXiv:1103.3756v1` (19 Mar 2011) / `arXiv:1103.3756v5` (21 Sep 2012; cached in `tools/.arxiv_cache/eprint/1103.3756.src`, `15.7 yrs` from v1 / `14.2 yrs` from v5), published in *The Electronic Journal of Combinatorics* **19**(1) (2012), `#P32`, DOI `10.37236/2036`.

**Standing assumptions and definitions (`1103.3756.src`, §1 Introduction, L131–151 & L177–180):**
> Given a graph $G$, a subset of vertices of $V(G)$ which is both a dominating set and a separating set is called an *identifying code* of $G$.
>
> In fact a graph admits an identifying code if and only if it is *twin-free*, i.e. it has no pair of twins (one can see that if $G$ is twin-free, $V(G)$ is an identifying code of $G$). Note that if for three distinct vertices $u,v,w$ of a twin-free graph $G$, $N[u]\Delta N[v]=\{w\}$, then $w$ belongs to any identifying code of $G$. In this case we say that $w$ is *$uv$-forced*, or simply *forced*. ... In order to shorten the statements of our results, we assume that all considered graphs do not have any isolated vertices.
>
> **Conjecture 1 (`\ref{conj}`, citing `\cite{FKKR10}`):** There exists a constant $c$ such that for any nontrivial connected twin-free graph $G$ of maximum degree $d$, $\gamma^{\mathrm{ID}}(G)\leq n-\tfrac{n}{d}+c$.

**Context and Question (`1103.3756.src`, §3.2 "Bounding the number of non-forced vertices: proofs", L827–854):**
> Note that Proposition `\ref{prop:f(G)}` is tight. Indeed, consider the graph $A_k$ on $2k$ vertices defined in `\cite{FGKNPV10}` as follows: $V(A_k)=\{x_1,\ldots, x_{2k}\}$ and $E(A_k)=\{x_ix_j, |i-j|\leq k-1\}$. $A_k$ can be seen as the $(k-1)$-th power of the path $P_{2k}$. In the graph $A_k$ with an additional universal vertex $x$ (i.e. $x$ is adjacent to all vertices of $A_k$), one can check that all vertices but $x$ are forced. This graph has $n=2k+1$ vertices, maximum degree $2k$ and exactly $1=\tfrac{n}{d+1}$ non-forced vertex. Taking all forced vertices gives a minimum identifying code of this graph.
>
> However, note that since for a fixed even value of $d$, we know only one such graph, it is not enough to give a counterexample to Conjecture `\ref{conj}`. Indeed in this case the size of the code is $n-1= n-\frac{n}{d+1}=n-\tfrac{n}{d}+\frac{1}{n-1}= n-\tfrac{n}{d}+1$. So we ask the following question:
>
> **Question (unnumbered, `1103.3756.src`, L844–847):**
> `Does there exist a value of $d$ such that for an infinite number of values of $n$ there exists a graph on $n$ vertices of maximum degree $d$ having exactly $\tfrac{n}{d+1}$ non-forced vertices?`
>
> Answering this question in positive would provide counterexamples to Conjecture `\ref{conj}`.

**Scope disclosure (connected vs. disconnected graphs):**
The question text at L844–847 omits the word "connected", even though L838–850 explicitly ties it to producing counterexamples to Conjecture `\ref{conj}` (which assumes connected twin-free graphs, L178). Without connectedness, disjoint unions of $t$ copies of $P_3$ (for $d=2, n=3t$) or $t$ copies of $A_k + x$ (for $d=2k, n=t(2k+1)$) trivially achieve $|S|=\frac{n}{d+1}$ for infinitely many $n$. Our theorem in `PROOF.md` settles **both** readings completely:
1. For **connected** finite twin-free graphs (the intended reading tied to Conjecture `\ref{conj}`), the answer is **NO** unconditionally: for every $d\ge 1$, every finite connected twin-free graph $G$ on $n$ vertices with maximum degree $d$ and exactly $\frac{n}{d+1}$ non-forced vertices satisfies $|S|=1$ and $n=d+1$ (and for $d=0$, $G=K_1$ has $|S|=0\neq 1$).
2. For **arbitrary (possibly disconnected)** finite twin-free graphs without isolated vertices, $|S|=\frac{n}{d+1}$ holds if and only if every connected component $H$ has order $d+1$ and exactly $1$ non-forced vertex (with a universal vertex $s_H$ whose deletion leaves a twin-free graph on $d$ vertices whose vertices are all forced).

*(Secondary observation: `1103.3756.src` L838 mentions "only one such graph" for even $d$, e.g. $A_k+x$; for $d=4, n=5$ we note the wheel $W_5 = C_4 + x$ is a second non-isomorphic example with $|S|=1$.)*

**Excluded claims (`CHARTER.md` L15):**
- We do **not** claim to settle Conjecture `\ref{conj}` ($\gamma^{\mathrm{ID}}(G)\le n-\frac{n}{d}+c$), nor do we classify all graphs on $d+1$ vertices with $|S|=1$.

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Dedup:** `ls targets/ | grep -iE 'foucaud|perarnau|1103\.3756|nonforced|non-forced|identif'` — `NO_TARGET_MATCH`. `grep -niE 'foucaud|perarnau|1103\.3756|nonforced|non-forced|2036' RESULTS.md` — only unrelated Foucaud targets (`1607.04777` tropical homomorphisms, `1407.5336` Grundy coloring, `1405.2424` split $\cap$ interval graphs).
- **arXiv:** `tools/arxiv_fetch.py abs 1103.3756 --no-cache` (`v1` 2011-03-19, `v2` 2011-05-13, `v3` 2011-06-17, `v4` 2012-02-15, `v5` 2012-09-21 latest; *EJC* **19**(1) (2012) `#P32`). `.src` inspected verbatim at `tools/.arxiv_cache/eprint/1103.3756.src`.
- **`novelty_grep.py`:** `0` relevant hits (`2` unrelated Perarnau hits).
- **`isitsolved_watch.py`:** `query 'non-forced'` = `0` relevant; `query 'Perarnau'` = `{}`.
- **OpenAlex / S2 / OC:** OA `W2097029176` (`cited_by_count=30`, `doi:10.37236/2036`; note `filter=cites:` HTTP `429` daily IP cap active). S2 HTTP `429`. OpenCitations returned `12` citing DOIs — all `12` titles checked via OA single-work (`10.1016/j.dam.2026.02.032`, `10.1016/j.disc.2025.114826`, `10.1002/jgt.21686`, `10.1016/j.dam.2023.12.018`, `10.1016/j.ejc.2015.02.029`, `10.1137/22m148999x`, `10.1016/j.dam.2015.03.018`, `10.1016/j.dam.2012.02.009`, `10.1016/j.procs.2023.08.225`, `10.1002/rsa.21143`, `10.1007/978-3-030-51117-3_8`, `10.1007/s00373-019-02018-1`).
- **Synonym-shift `.src` reads (`#1245`):** Fetched and scanned full `.tex` sources of `arXiv:2204.05250` (*Revisiting and improving upper bounds for identifying codes*, `10.1137/22m148999x`), `arXiv:2403.13172` (*Characterizing trees*, `10.1016/j.disc.2025.114826`), `arXiv:2403.17877` (*triangle-free graphs of bounded maximum degree*), `arXiv:2407.09692` (*Identifying open codes in trees and 4-cycle-free graphs*, `10.1016/j.dam.2026.02.032`), `arXiv:2302.02152` (*Extremal digraphs*, `10.1016/j.dam.2023.12.018`), and `arXiv:1004.5230` (`FGKNPV10`, source of the `Ber01` proof). Zero mentions or resolutions of the L844–847 question.
- **Figshare / HexagonMath / Zenodo:** `FS=0`, `HX=0`, `ZN "1103.3756"=0`, `ZN "non-forced vertices"=0`.
- **GitHub (`#1194`):** `api.github.com/search/issues`: `"1103.3756"`=`0`, `"10.37236/2036"`=`0`, `"Foucaud" "Perarnau" "forced"`=`0`, `"Bounds for identifying codes in terms of degree parameters"`=`0`, `"non-forced vertices"`=`11` (all inspected: unrelated software/CAD/lean-genius/mathia issues), `"Perarnau" "forced"`=`2` (unrelated, incl. `1337isnot1337/solved-conjectures#156` meta-coordination issue), `"Foucaud" "forced"`=`2` (unrelated), `"identifying code" "forced vertices"`=`3` (unrelated). `search/repositories` exact: `0`.
- **Web search:** Checked `10.37236/2036`, `10.1137/22m148999x`, `10.1007/978-3-030-51117-3_8`, `10.1016/j.procs.2023.08.225`, `10.1007/s00373-019-02018-1`, and `"Foucaud" "Perarnau" "non-forced vertices" "n/(d+1)"` — zero prior resolutions found.
