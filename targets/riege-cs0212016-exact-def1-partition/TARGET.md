---
source: "arXiv:cs/0212016v3 (published 2002-12-09, updated 2004-03-23; journal version Theory Comput. Syst. 38(4):435-469 / doi:10.1007/s00224-004-1209-8; also surveyed in ECCC TR06-036 Table 2 Row 4)"
status: reported
reported_utc: 2026-12-29T07:33:00Z
owner: scout-2
updated: 2026-12-22T20:04:05Z
identifiers: ["cs/0212016", "cs/0212016v3", "10.1007/s00224-004-1209-8", "ECCC-TR06-036", "cs/0109018", "10.1016/S0020-0190(03)00229-1", "Riege", "Rothe", "Exact-4-def1-partition"]
---

# Riege & Rothe (2002/2004) — Improving `Exact-(k, {0,1}, N)-Partition` from `k >= 5` to `k >= 4`

## Primary Source & Exact Statement

- **Paper:** Tobias Riege and Jörg Rothe, *Complexity of the Exact Domatic Number Problem and of the Exact Conveyor Flow Shop Problem*, `arXiv:cs/0212016v3` (submitted 2002-12-09, 24.0 yrs old; updated 2004-03-23; `Comments: 37 pages; 4 figures`; journal DOI `10.1007/s00224-004-1209-8`).
- **Source file:** `main.tex` (`3256` lines) inside the gzipped tar archive `tools/.arxiv_cache/eprint/cs_0212016.src`.
- **Framework Definition (`def:heggernes-telle-approach`, `main.tex` L1497–L1516):**
```latex
\begin{definition}[Heggernes and Telle]\quad 
\label{def:heggernes-telle-approach}
  Let $G$ be a given graph, let $\sigma \subseteq \nats$ and $\rho
  \subseteq \nats$ be given sets, and let $k \in \Pos$.
\begin{enumerate}
\item A subset $U \subseteq V(G)$ of the vertices of $G$ is said to be a {\em
    $(\sigma, \rho)$-set\/} if and only if for each $u \in U$, $||N(u) \cap
  U|| \in \sigma$, and for each $u \not\in U$, $||N(u) \cap U|| \in \rho$.
  
\item A {\em $\ksparg{k}$-partition of $G$\/} is a partition of $V(G)$ into
  $k$ pairwise disjoint subsets $V_1, V_2, \ldots, V_k$ such that $V_i$ is a
  $(\sigma,\rho)$-set for each $i$, $1 \leq i \leq k$.
  
\item Define the problem
\begin{eqnarray*}
\kspargpartition{k} & = & \{ G \condition \mbox{$G$ is a graph that has a
  $\ksparg{k}$-partition}\}.  
\end{eqnarray*}
\end{enumerate}
\end{definition}
```
- **Definition of $\alpha(G)$ and Theorem `thm:theoremeins` (`main.tex` L2414–L2426):**
```latex
\begin{definition}
  For every graph~$G$, define the minimum value of $k$ for which $G$ has a
  $\kspargs{k}{\{0,1\}}{\nats}$-partition as follows:
\begin{eqnarray*}
\alpha(G) & = & \min \{k \in \Pos \condition G \in
\kspargspartition{k}{\{0,1\}}{\nats} \}.
\end{eqnarray*}
\end{definition}

\begin{theorem}
\label{thm:theoremeins}
For each $i \geq 5$, $\ekspargs{i}{\{0,1\}}{\nats}$ is $\DP$-complete.
\end{theorem}
```
- **Table `tab:cutofftablezwei` (`main.tex` L1715):** Row $\sigma = \{0,1\}, \rho = \mathbb{N}$ reports `5^*`.
- **Open Problem (`sec:conclusions`, `main.tex` L3146–L3163):**
```latex
In particular, the minimization problems $\ekspargs{5}{\{0, 1\}}{\nats}$ and
$\ekspargs{5}{\{1\}}{\nats}$ both are $\DP$-complete, and so are the
maximization problems $\ekspargs{3}{\Pos}{\Pos}$ and
$\ekspargs{5}{\nats}{\Pos}$.  Since $\ekspargs{k}{\nats}{\Pos}$ equals
$\exactdomatic{k}$, the latter result says that, for each given integer $i
\geq 5$, it is $\DP$-complete to determine whether or not~$\delta(G) = i$ for
a given graph~$G$.  In contrast, $\exactdomatic{2}$ is $\conp$-complete, and
thus this problem cannot be $\DP$-complete unless the boolean hierarchy
collapses.  For $i \in \{3,4\}$, the question of whether or not the problems
$\exactdomatic{i}$ are $\DP$-complete remains an interesting open problem.

The same question arises for the other problems studied: It is open whether or
not the value of $k = 3$ for $\sigma = \rho = \Pos$ and the value of $k = 5$
in the other cases is optimal in the results stated above.  We were only able
to show these problems $\np$-complete or $\conp$-complete for the value of $k
= 1$ if $\sigma = \rho = \Pos$, and for the value of $k = 2$ in the other
cases, thus leaving a gap between $\DP$-completeness and membership in $\np$
or~$\conp$.
```
- **Cited hardness theorem (`arXiv:cs/0109018v1`, Jörg Rothe, *Exact Complexity of Exact-Four-Colorability*, 2001-09-14, IPL 87(1):7–12, 2003, `doi:10.1016/S0020-0190(03)00229-1`, `main.tex` L1136–L1140):**
```latex
\begin{theorem}
  For fixed $k \geq 1$, let $M_k = \{3k+1, 3k+3, \ldots, 5k-1 \}$.  Then,
  $\exactcolor{M_k}$ is $\bhlevel{2k}$-complete.  In particular, for $k = 1$,
  it follows that $\exactcolor{\{4\}}$ is $\DP$-complete.
\end{theorem}
```

## Settlement Summary

**YES — `Exact-(4, {0,1}, N)-Partition` (and every fixed $k \ge 4$) IS $\mathbf{DP}$-COMPLETE**, improving `cs/0212016v3` Theorem `thm:theoremeins` (and `ECCC TR06-036` Table 2 Row 4) from `2 | 5` to `2 | 4`! (Full self-contained proof in `PROOF.md`; zero-float exact verification in `verify.py`.)
1. **Theorem 1 (Universal Exact Defective-1 Equivalence):** For every finite simple graph $H$ with $|V(H)| \ge 1$, the lexicographic product $H[K_2]$ satisfies
   $$\alpha\!\bigl(H[K_2]\bigr) \;=\; \chi(H)$$
   (where $\alpha(G)$ is the minimum $k \ge 1$ such that $V(G)$ partitions into $k$ induced subgraphs of maximum degree $\le 1$). Proof is completely self-contained (12 lines: partition $V(H) = M \sqcup B$, show $M$ excludes its colors from all neighbors, delete disjoint-list edges to form $(B, F)$ of maximum degree $\le 2$, rule out uniform-list cycles, and $2$-list-color every component).
2. **Theorem 2 ($\mathbf{DP}$-completeness for every fixed $k \ge 4$):** For every fixed integer $k \ge 4$, $\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathbf{DP}$-complete — even on finite, simple, connected, isolate-free graphs, and identically under both the possibly-empty-parts and nonempty-parts conventions — via $H \mapsto H'[K_2]$ from $\mathrm{Exact}\text{-}k\text{-}\mathrm{Colorability}$ (Rothe `cs/0109018v1`).
3. **Theorem 3 ($\mathbf{BH}_{2r}(\mathbf{NP})$-completeness):** For every fixed $r \ge 1$ and $M_r := \{3r + 1, 3r + 3, \dots, 5r - 1\}$, $\mathrm{Exact}\text{-}M_r\text{-}(\{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathbf{BH}_{2r}(\mathbf{NP})$-complete (matching the optimal known `Exact-M_r-Colorability` range of Rothe `cs/0109018v1`, and improving the `cs/0212016v3` lift pattern $\{4r+1, 4r+3, \dots, 6r-1\}$ down by $r$ at every element).

## Explicit Non-Claims

- **$\mathrm{Exact}\text{-}(3, \{0,1\}, \mathbb{N})\text{-Partition}$ ($k = 3$) remains open** (this proof does not settle whether $k = 5 \to 4$ is optimal — it closes $k = 4$ only, exactly mirroring how `targets/tr06-036-exact-induced-matching-partition/` closed $k = 4$ for $\sigma = \{1\}, \rho = \mathbb{N}$ while leaving $k = 3$ open).
- $\mathrm{Exact}\text{-}(3, \{1\}, \mathbb{N})\text{-Partition}$, $\mathrm{Exact}\text{-}(k, \sigma, \{0,1\})\text{-Partition}$ for $\sigma \in \{\{0\}, \{0,1\}, \{1\}\}$, and re-proving Rothe's Theorem (`cs/0109018v1`, via Guruswami–Khanna) are **not** claimed.
- Already-reported sibling results `targets/tr06-036-exact-induced-matching-partition/` (`Exact-(4, {1}, N)`), `targets/tr06-036-exact-total-domatic/` (`Exact-(2, N+, N+)`), and `arXiv:2607.09442` (`Exact-3/4-DNP`) are **not** claimed.

## Gate 1 Novelty Receipt (`2026-12-22T19:58Z–20:03Z`)

- `targets/` collision check: `tr06-036-exact-total-domatic` (`(2, N+, N+)`) and `tr06-036-exact-induced-matching-partition` (`(4, {1}, N)`, explicitly lists `Exact-(i, {0,1}, N)` for `i in {3,4}` under "What Is NOT Claimed" L28!). No `{0,1}, N` target exists.
- `tools/novelty_grep.py`: `0` hits for `(0,1)-set`, `rho = {0,1}`, or `Exact-(4, {0,1}, N)`.
- `tools/isitsolved_watch.py query`: `0212016` (`counts={}`), `Riege` (`counts={}`), `defective` (unrelated), `improper coloring` (unrelated), `lexicographic` (unrelated), `0,1)-partition` (unrelated), `subcoloring` (`counts={}`), `1-improper` (unrelated), `Exact-4-Colorability` (unrelated).
- `Semantic Scholar`: `arXiv:cs/0212016` & `DOI:10.1007/s00224-004-1209-8` (`17` citations total; recent 2026 citers `2607.09442` = `Exact-3/4-DNP` and `2607.18878` = `DomCrit_k` inspected in `.src` — neither touches `({0,1}, N)`).
- `OpenCitations v2` (`10.1007/s00224-004-1209-8`): `6` citations (none on `Exact-(4, {0,1}, N)`).
- `arXiv` (`au:Riege AND "domatic"`): only `cs/0603060`, `cs/0506090`, `cs/0212016v3`.
- `DataCite`: `DC1` (`defective AND DP-complete`: `37` unrelated physics/materials Zenodo records), `DC2` (`improper AND coloring AND DP-complete`: `1` unrelated), `DC3` (`defective AND lexicographic AND K_2`: `0`).
- `Zenodo`: `"defective coloring" AND "DP-complete"` (`0`).
- `HAL`: `"defective coloring" "DP-complete"` (`0`).
- `GitHub`: `issues?q=Riege+Rothe+0,1` (`1` unrelated `atlas-lean#7828`), `issues?q=defective+coloring+DP-complete` (`15`, top `6` inspected — all unrelated).
- `search_web`: `0` hits for `Exact-(4, {0,1}, N)` / `exact 1-defective DP-complete` / $\alpha(H[K_2]) = \chi(H)$ (only standard `chi(G[K_2])` proper-coloring bounds appeared).
- **Residuals / not covered:** `OpenAlex` unauthenticated daily quota exhausted (`429`); `TR06-036` / `JUCS 2006` full text and `Riege 2006` PhD thesis not read in full; paywalled `ToCS 2004` VoR (`10.1007/s00224-004-1209-8`).
