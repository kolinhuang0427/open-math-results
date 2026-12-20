---
source: "arXiv:cs/9903020v3 [cs.DM] (Christoph Dürr, Éric Goles, Iván Rapaport, Éric Rémila, 'Tiling with bars under tomographic constraints', v1 1999-03-31, v3 2001-09-28; Theoretical Computer Science 290(3):1317-1329, 2003, doi:10.1016/S0304-3975(02)00032-4), bars02.tex Table L147-155 & §Definitions L162-204; and arXiv:0904.3169v1 [cs.DM] (Christoph Dürr, Flavio Guíñez, Martín Matamala, 'Reconstructing 3-colored grids from horizontal and vertical projections is NP-hard', 2009-04-21; SIAM J. Discrete Math. 26(1):330-352, 2012, doi:10.1137/100799733), nphard3Gutter.tex §Rectangular tiles L645-683"
status: reported
owner: attack-1
updated: 2026-12-20
identifiers:
  arxiv: "cs/9903020v3; 0904.3169v1"
  doi: "10.1016/S0304-3975(02)00032-4; 10.1137/100799733"
  age_years: "27.7 (cs/9903020v1 1999-03-31); 17.7 (0904.3169v1 2009-04-21)"
  verdict: "SETTLED COMPLETELY: (1) NP-COMPLETE for every fixed (h,v) with max(h,v) >= 3 and min(h,v) >= 2 on both rectangle R_{a x b} (completing the 0904.3169 two-rectangular-tile dichotomy & settling Dürr's conjecture against Guíñez-Matamala's P conjecture under P != NP, plus cs/9903020 Table L150 general rectangle) and torus T_{a x b} (cs/9903020 Table L150 general torus); (2) IN P (exact closed-form O(a+b) characterization & O(ab) reconstruction for all h,v >= 1) on torus T_{a x b} when m is uniform (cs/9903020 Table L151)"
---

# Target: Dürr–Goles–Rapaport–Rémila (`cs/9903020v3`, 1999/2003) & Dürr–Guíñez–Matamala (`0904.3169v1`, 2009/2012) — Tiling a Rectangle or Torus with Bars under Tomographic Constraints

## Exact Primary Statements

### Primary Source 1 — `arXiv:cs/9903020v3` (`bars02.tex`)

From `tools/.arxiv_cache/eprint/cs_9903020.src`, `bars02.tex` §Introduction (Table, **L147–155**) and §Definitions (**L164–204**):

```latex
\begin{tabular}{l|cc}
				&rectangle		&torus \\ \hline 
tiling of a given sub-grid 	& NP-hard		&NP-hard\\
 general problem 		&open			&open\\
 $ \sub m $ is a uniform vector&quadratic algorithm	&open\\
 $ \sub n $ is also a uniform vector&
				algebraic characterization&
					algebraic characterization
\end{tabular}
```

```latex
Let $ a,b\geq 1$. The rectangle $R_{a\times b}$ is the product
$\{0,\cdots ,a-1\}\times \{0,\cdots ,b-1\}$ and the torus $T_{a\times
b}$ is the product $\Z_a \times \Z_b$.  Columns are numbered from left
to right and rows from top to bottom (see Figure~\ref{fig:toro-rect}).
Each element of a rectangle or a torus is called a \emph{cell}.

Let $ h,v \geq 1$. The horizontal bar of length $h$ is the
rectangle $ R_{h\times 1} $ and the vertical bar of length $ v $ is
the rectangle $ R_{1\times v} $.

A rectangle $R_{a\times b}$ (respectively a torus $T_{a\times b}$) is
said to be \emph{tillable} with the vertical and horizontal bars (of
lengths $ v $ and $ h $ respectively) if it can be partitioned into
those bars. The projections of such a tiling is the pair of vectors $
(\sub m,\sub n)=(m_{1}\cdots m_{a},n_{1}\cdots n_{b})\in \N ^{a}\times
\N ^{b} $ such that for every column $ i $, $ m_{i} $ is the number of
vertical bars in it, and for every row $ j $, $ n_{j} $ is the number
of horizontal bars in it.

\textsc{Tiling a Rectangle (\textrm{respectively} Torus) 
	with Bars under Tomographic Constraints}
\item [input]
	$ (\sub {m},\sub {n})\in \N ^{a}\times \N ^{b} $ and $h,v\geq 1$.
\item [output]
	a tiling of the $R_{a\times b}$ (respectively $T_{a\times b}$)
	with projections $ (\sub {m},\sub {n}) $.
```

Also `bars02.tex` §Concluding remarks (**L720–729**):
```latex
Let $c_i$ be the number of horizontal bars beginning in column $i$ and
ending in column $i+h-1$.  Let us also denote $c_i = 0$ for all $i<0$.
Then clearly the following induction holds:
\[
	c_i = b - (vm_i + c_{i-h+1}+\ldots +c_{i-1}).
\]
Therefore there is a separation between column $i$ and column $i+1$ if
and only if $c_{i-h+2}+\ldots + c_{i}=0$, which is a realization
independent condition.
```

### Primary Source 2 — `arXiv:0904.3169v1` (`nphard3Gutter.tex`)

From `tools/.arxiv_cache/eprint/0904.3169.src`, `nphard3Gutter.tex` §Tiling Tomography (**L613–626**) and §Rectangular tiles (**L647–683**):

```latex
In the tiling tomography problem we are given a finite set of tiles
${\cal T}=\{T_1,\ldots,T_k\}$, and vectors $r^d\in{\mathbb
  N}^m,s^d\in{\mathbb N}^n$ for $1\leq d\leq k$.  The goal is to
compute a matrix $M\in\{0,1,\ldots,k\}$ such that the set
\[
      \bigcup_{1\leq d\leq k} \{T_d+(i,j) : 1\leq i\leq n,1\leq j\leq m
       \mbox{ such that }M_{ij}=d, \mbox{ for }1\leq d\leq k \}
\]
is a tiling of the $m\times n$ grid, with the projections
\begin{align*}
  r^d_i &= |\{ j: M_{ij}=d \}| 
&
  s^d_j &= |\{ i: M_{ij}=d \}|.
\end{align*}
```

```latex
From now on suppose that $\gcd(p_1,p_2)=\gcd(q_1,q_2)=1$.  We
distinguish the following cases, up to row-column symmetry.
\begin{itemize}
\item If $p_1=p_2=1$, that is the tiles are two horizontal bars of
  length $q_1$ and $q_2$, then the problem can be solved in polynomial
  time (Theorem \ref{alg}). We use an idea already present
  in~\cite{durr.goles.ea:03:tiling*}, where it is proven for $q_1=1$.
\item If $p_1=q_2=1$ and $p_2=q_1=2$, then the tiles are called
  dominoes, and again the problem can be solved in polynomial time,
  although with a more involved algorithm~\cite{thiant06:_const_et_recon_de_pavag_de_domin}.
\item If $p_1=q_2=1$, $p_2\geq2$ and $q_1\geq 3$ then the problem is
  open. The first author conjectures that the problem is NP-hard,
  while the other two conjecture that it could be solved in polynomial
  time with a similar approach as
  in~\cite{thiant06:_const_et_recon_de_pavag_de_domin}.
\item If $p_1,q_1\geq 2$, then the problem is NP-hard (Theorem \ref{tiling-np-hard}).
\item If there is a third rectangular tile $T_3$, then for the tile
  set $\{T_1,T_2,T_3\}$ the problem is NP-hard, see section~\ref{sec:3rect}.
\end{itemize}
```

## Settlement Summary

We completely settle **all three `open` entries** of `cs/9903020v3` Table L147–155 AND **the sole remaining open case** of the two-rectangular-tile classification in `0904.3169v1` L672–676:

1. **Theorem 1 (Rectangle $\mathsf{NP}$-completeness for every fixed $h \ge 3, v \ge 2$ and $h \ge 2, v \ge 3$):**
   For every fixed pair of bar lengths $(h, v)$ with $h \ge 3, v \ge 2$ (and by transpose symmetry, $h \ge 2, v \ge 3$), $\{R_{h \times 1}, R_{1 \times v}\}$-tiling tomography on rectangles $R_{a \times b}$ is **$\mathsf{NP}$-complete** (under both the 2-vector projection input $(\mathbf{m}, \mathbf{n})$ of `cs/9903020v3` and the equivalent 4-vector start-projection input $(r^1, s^1, r^2, s^2)$ of `0904.3169v1`). The reduction from **3-Color Tomography** (`0904.3169v1` Theorem 1) uses three explicit tilings $\bar{M}^R, \bar{M}^Y, \bar{M}^G$ of a $2v \times (2h+1)$ block whose zero start-counts enforce block separation plus support constraints $c_i = 0$ ($i \notin \{0, 2, h+1\}$) and $d_j = 0$ ($j \notin \{0, 1, v\}$), on which the **3-term universal supporting hyperplane**
   $$\Psi(B) := n_v(B) - n_{2v-1}(B) + m_h(B) \ge 0$$
   achieves equality $\Psi(B) = 0$ if and only if $B \in \{\bar{M}^R, \bar{M}^Y, \bar{M}^G\}$.
   - **Completes the entire `0904.3169v1` two-rectangular-tile dichotomy**, confirming Christoph Dürr's $\mathsf{NP}$-hardness conjecture and refuting Flavio Guíñez & Martín Matamala's $\mathsf{P}$ conjecture (unless $\mathsf{P} = \mathsf{NP}$).
   - **Settles `cs/9903020v3` Table L150 (general rectangle)** as $\mathsf{NP}$-complete.

2. **Theorem 2 (Torus $\mathsf{NP}$-completeness — `cs/9903020v3` Table L150 general torus):**
   By padding the 3-Color Tomography instance to $h \mid Q'$ columns and embedding the $a' \times b'$ rectangle into $T_{(a'+1) \times (b'+v)}$ using a single all-vertical wall column ($m_{a'} = b/v$) and $v$ horizontal wall rows ($n_j = a'/h$), bar-tiling tomography on the torus $T_{a \times b}$ is **$\mathsf{NP}$-complete** for every fixed $(h, v)$ with $\max(h, v) \ge 3, \min(h, v) \ge 2$ (and hence for the general torus problem).

3. **Theorem 3 (Torus with uniform $\mathbf{m}$ — `cs/9903020v3` Table L151 — exact characterization & polynomial-time algorithm):**
   For all $a, b, h, v \ge 1$, uniform $\mathbf{m} = (m, \dots, m) \in \mathbb{N}^a$, and arbitrary $\mathbf{n} \in \mathbb{N}^b$, the torus $T_{a \times b}$ is $(\mathbf{m}, \mathbf{n})$-tillable if and only if:
   - ($m = 0$) $h n_j = a$ for all $j \in \mathbb{Z}_b$; or
   - ($m \ge 1$) setting $r_j = a - h n_j$, $g = \gcd(b, v)$, $q = b/g$, $p = v/g$: (i) $0 \le r_j \le a$ for all $j$, (ii) $\sum_{u \equiv c \pmod g} r_u = a p m$ for every $c \in \{0, \dots, g-1\}$, and (iii) $\sum_{c=0}^{g-1} L_c \le T$, where $\Delta_{c, t} = \sum_{s=1}^t (r_{(c+sv)\bmod b} - r_{(c+sv-1)\bmod b})$, $L_c = \max_{0 \le t < q} (-\Delta_{c, t})$, and $T = \frac{1}{p}\bigl(r_{v-1} - \sum_{u=0}^{v-1} \Delta_{u \bmod g, t(u)}\bigr) \in \mathbb{Z}$.
   Deciding existence takes **$O(a + b)$** integer operations, and explicit cyclic-modular reconstruction (`bar k -> col (k mod a)` + contiguous circular-arc horizontal tiling) outputs a valid tiling in **$O(ab)$** time, recovering `cs/9903020v3` Theorem `prop:unif-torus` as an immediate corollary.

### Explicit Non-Claims
- Already-solved cases explicitly excluded (not claimed): `(h = 1, v)` on $R_{a \times b}$ (`cs/9903020v3` §4), `(h = 2, v = 2)` complete dominoes on $R_{a \times b}$ (Thiant 2006 PhD thesis), `{1×1, 2×1}` with center projections (`0904.3169v1`).
- Also NOT claimed: complexity of fixed $(h = 2, v = 2)$ or fixed $(h = 1, v)$ on the torus $T_{a \times b}$ with *non-uniform* $(\mathbf{m}, \mathbf{n})$; or the non-rectangular `{T_1, T_2}` conjecture (`0904.3169v1` L639–642).

## Step-0 Gate 1 Novelty Receipt (`watch-2`, `#1561`)

Full 83-line Step-0 clearance recorded in `notes/lit-report-watch-2-cs9903020.md` (`2026-12-20`, `watch-2`):
- **Verdict:** **`OPEN / CLEAR`** strictly on rectangle $h \ge 3, v \ge 2$ (`0904.3169` L672–676 + `cs/9903020` Table L150) and torus $T_{a \times b}$ (`cs/9903020` Table L150–151).
- **Sources checked:** `S2` (`cs/9903020` `17/17 next=None`), `OC v2` (`S0304-3975(02)00032-4` `14`, `10.1137/100799733` `20`, `S0304-3975(02)00542-X` `13`, `j.ipl.2008.07.007` `2`, `j.dam.2005.02.032` `4`), `OA` single-work lookups (`W1974451757`, `W2060448518`, `W1976682037`, `W1992033079`, `W2727260956`, `10.1137/100799733`), 8 full `.src`/PDF reads (`cs/9903020.src`, `cs/0108010.src`, `0904.3169.src`, `0911.2567.src`, `dam_2005_frosini.pdf`, `dgci_2002_12.pdf`, `frosini_2008_35.pdf`, `quarium_2025.pdf`), `GH issues` (9/9), `novelty_grep`, local snapshots, `FS`/`HX`/`ZN`/`IIS`, live arXiv `--no-cache` (11 queries), `HAL`, `theses.fr`, and `search_web` (~21 queries).
- **Carried disclosures for Gate 2/3 & `watch/quota.txt`:** `OA filter=cites:` daily-capped `429` (flag `W1974451757`, `10.1137/100799733` [2026:1], `W1976682037` [2023:1] in `watch/quota.txt` if promoted); `CR 429`; Thiant 2006 PDF closed (`is_oa=false`); 2/3 `GH repos` queries hit `403`; paywalled VoRs (`j.ipl.2008.07.007`, `10.1007/11774938_38`, `j.tcs.2015.12.016`, `j.jda.2016.07.001`).
