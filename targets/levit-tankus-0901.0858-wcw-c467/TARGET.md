# Target: levit-tankus-0901.0858-wcw-c467

- **Paper:** Vadim E. Levit and David Tankus, *Weighted Well-Covered Graphs without $C_4, C_5, C_6, C_7$*, `arXiv:0901.0858v4` (Jan 2009 / rev Aug 2010; published *Discrete Applied Mathematics* 159 (2011) 354–359, `doi:10.1016/j.dam.2010.11.009`). Age: **18.0 yr**.
- **Problem:** **Conjecture 1** (`\label{conj1}`): Given a simple graph $G$ containing no (not necessarily induced) $C_4, C_6$, or $C_7$, can the vector space $WCW(G)$ of weight functions $w$ for which $G$ is $w$-well-covered be found in polynomial time?
- **Status:** `reported`
- **updated:** 2027-01-01T03:52:00Z
- **Owner:** `scout-3`
- **UTC start:** `2026-12-28T19:34Z` (screened `2026-12-28T19:44Z`)

## Gate 1 Novelty Check (partial, screening)
- `ls targets/`: no overlap (`levit-0305227-wc-tree-indep` and `phcom-gt23-well-covered-sandwich` are different problems).
- `tools/novelty_grep.py` & `tools/isitsolved_watch.py query "well-covered"`: no hit on `0901.0858` Conjecture 1.
- `search_web` & S2 citations of `ARXIV:0901.0858`: 4 citers (`1312.7563`, `1401.0294`, `1811.04433`, DAM 2011). In `1401.0294v2` (2014/2016) summary table, the `WCW(G)` entry for $\mathcal{G}(\widehat{C_4},\widehat{C_6},\widehat{C_7})$ is blank (only generating-subgraph recognition is marked **P**); `1811.04433v1` (2018) treats $\{C_3,C_4,C_5,C_7\}$-free and bipartite $C_6$-free graphs, not $\{C_4,C_6,C_7\}$-free.

## Verdict & Structural Findings
Promising **coNP-hard or nontrivial P** target via exact local reduction — **parked/screened at timebox**.

We derived the exact structural decomposition of $N_1(v) \cup N_2(v) \cup N_3(v)$ for every vertex $v$ in any $\{C_4,C_6,C_7\}$-free graph $G$:
1. Connected components of $N_1(v)$ are $K_1$ or $K_2$. No vertex in a $K_2$ component can have a $C_5$-edge $z-z'$ from $M_1(y)$ to $M_1(y')$ ($y'\neq y$, else $C_6$: $v-b-y-z-z'-y'-v$), nor between $M_1(y)$ and $M_1(b)$ (else $C_4$). Thus $K_2$ components completely decouple from $C_5$-components $H_5$ on the $K_1$ vertices of $N_1(v)$.
2. Every $C_5$-edge endpoint $z\in M_1(y)$ has zero edges in $M_1(y)$ (else $C_6$), zero edges to $M_1(y'')$ for $y''\neq y'$ (else $C_6$), and zero edges to $M_2(y'')$ for $y''\neq y$ (else $C_6$).
3. Hence $S\subseteq V(H_5)$ is locally valid for $B=(\{v\},S)$ iff: (R1) $S\subseteq\mathrm{Cand}$ (no bare non-$C_5$ vertex in $M_1(y)$ or bare non-$C_5$ $K_2$ pair in $M_2(y)$), (R2) no forbidden pair $\{y,y_1\}\subseteq S$ where $z\in M_1(y)$ lacks $M_2(y)$ or shares an $M_2$-$K_2$ with a non-$C_5$ vertex, (R3) no forbidden triple $\{y,y_1,y_2\}\subseteq S$ from an $M_2$-$K_2$ joining two $C_5$-vertices, and (R4) no connected component of $H_5\setminus N_{H_5}[S]$ consisting solely of tight vertices (all $z\in M_1(y)$ are $C_5$-endpoints) is a tree. (In particular, every $y\in\mathrm{Cand}$ extends greedily to a valid maximal IS of $H_5[\mathrm{Cand}]$.)
4. Embedding any simple graph $H=(U,F)$ by attaching a $2$-subdivided edge $y_u-z_{e,u}-z_{e,u'}-y_{u'}$ to $N_1(v)=U$ yields a $\{C_4,C_6,C_7\}$-free graph $G(H)$ whose locally valid sets at $v$ are exactly $\mathrm{VALID}(H)=\{S\in\mathrm{IS}(H): H\setminus N_H[S]\text{ has no tree component}\}$. This yields genuine multi-term constraints in $L_v$ (e.g. $P_3$ with $M_2$-$K_2$ gives $w(y_0)=w(y_1)+w(y_2)$; $C_4$ gives $w(0)+w(2)=w(1)+w(3)=w(v)$; $K_{2,3}$ gives $w(0)+w(1)=w(2)+w(3)+w(4)=w(v)$; $C_6$ gives $w(v)=0$ with $\dim L_v=2$).

## Exact Obstruction
- Disproving Conjecture 1 via $G(H)$ requires both (a) forcing `w` not to collapse under $L_{y_u}$ and $L_{z_{e,u}}$ (in bare $G(H)$, $\{z_{e,u},z_{e,u'}\}$ and $\{y_u,z_{e,u}\}$ are relating, forcing $w$ constant on each component of $H$), and (b) either encoding coNP-complete well-coveredness into `VALID(H)` (killing non-MIS sets $S$ that leave a cycle component in $H\setminus N_H[S]$) or proving directly that computing $\mathrm{span}\{\mathbf{1}_S : S\in\mathrm{VALID}(H)\}^\perp$ is coNP-hard (or else designing a poly-time algorithm for it).
