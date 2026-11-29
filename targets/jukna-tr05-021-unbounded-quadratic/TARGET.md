---
source: Stasys Jukna, "Disproving the Single Level Conjecture", SIAM J. Comput. 36(1):83-98 (2006, DOI 10.1137/s0097539705447001), Section 8, Problem 8.1 (p. 17) / ECCC TR05-021 Revision 2 (Nov 2005), Section 8, Problem 8.1 (p. 17); original ECCC TR05-021 (Feb 2005), Section 7, Problem 21 (p. 15)
status: reported
owner: scout-1
created_utc: 2026-11-29T19:19:08Z
updated: 2026-11-29T19:41:00Z
identifiers:
  - ECCC:TR05-021
  - 10.1137/s0097539705447001
  - jukna-single-level-conjecture
  - unbounded-fanin-monotone-circuits
  - quadratic-boolean-functions
  - induced-matching-vertex-cover
---

# Target: Unbounded Fan-In Monotone Circuit & Formula Complexity of Quadratic Functions vs. $\tau(G)/d$ (Jukna 2005/2006 Problem 8.1 & Original Problem 21)

## Exact Problem Statement

From Stasys Jukna, *"Disproving the Single Level Conjecture"*, *SIAM J. Comput.* 36(1):83–98 (2006), `DOI 10.1137/s0097539705447001` (identical to `ECCC TR05-021 Revision 2`, 28 Nov 2005), Section 8 "Concluding remarks and open problems", p. 17:

> **Problem 8.1.** Does there exist $n$-vertex graphs $G$ of maximal degree $d$ with $L_*(f_G) = o(\tau(G)/d)$ or $C_*(f_G) = o(\sqrt{\tau(G)/d})$?

And from the original `ECCC TR05-021` (14 Feb 2005), Section 7, p. 15:

> **Problem 21.** Exhibit a star-free $n$-vertex graph $G$ with $L_*(f_G) = o(|E|/d^2)$ or $C_*(f_G) = o(\sqrt{|E|}/d)$ (or prove a mere existence of such graphs).

### Primary Definitions & Context (*SICOMP* 2006, pp. 3–6, 15–17)

- For a finite simple undirected graph $G = (V, E)$, its **quadratic Boolean function** is $f_G(X) = \bigvee_{uv \in E} (x_u \land x_v)$ on variables $\{x_v : v \in V\}$.
- **Circuit size** (`SICOMP` p. 3, §2): *"By the size of a circuit we will always mean the number of gates in it."*
- **Unbounded fan-in monotone measures** (`SICOMP` p. 4, §2): *"For a monotone boolean function $f$, let $C_*(f)$ (resp., $L_*(f)$) be the minimum size of a monotone unbounded fanin circuit (resp., formula) computing $f$. Let also $C_*^1(f)$ and $L_*^1(f)$ denote the corresponding measures in a class of monotone $\Sigma_3$ circuits (i.e. the single level versions of these measures). Note that, also in the case of formulas, we now count the number of gates, not the number of leaves."* Here monotone circuits use $\{\bigvee, \bigwedge, 0, 1\}$ gates of arbitrary fan-in.
- **Graph parameters** (`SICOMP` p. 5, §2): $\tau(G)$ is the minimum cardinality of a vertex cover of $G$ (satisfying $|E|/d \le \tau(G) \le n - 1$ for maximum degree $d = \Delta(G) \ge 1$), and $m(G)$ is *"the maximum possible number $m$ such that $G$ contains a matching with $m$ edges as an induced subgraph."*
- **Theorem 2.3** (`SICOMP` p. 5): *"For every graph $G$ we have $C_*(f_G) \ge m(G) + 1$. Moreover, $L_*^1(f_G) \ge \tau(G)/d$ and $C_*^1(f_G) \ge \sqrt{\tau(G)/d}$, where $d$ is the maximum degree of $G$."*
  (Remark: for $m(G) = 1$, e.g. $G = K_2$, $f_{K_2} = x_1 \land x_2$ actually has circuit gate count $C_*(f_{K_2}) = 1$, whereas $C_*(f_{M_k}) = k + 1$ holds exactly for all $k \ge 2$.)

## Origin Year & Connection to P vs NP

- **Origin year:** **2005 / 2006** (`ECCC TR05-021` Feb 2005; Revision 2 Nov 2005; *SIAM J. Comput.* 36(1):83–98, 2006 — **20–21 years old**).
- **Connection to P vs NP / circuit lower bounds:** Quadratic Boolean functions $f_G$ and monotone graph complexity lie directly on the Valiant (1977) / Pudlák–Rödl–Savický (1988) / Jukna (2004–2006) path to super-linear non-monotone circuit lower bounds (`NC^1` vs `P/poly`), as Jukna explains in `SICOMP` §1–2 (pp. 2–5). Jukna proved that while the Single Level Conjecture fails strongly for fan-in-2 monotone circuits and formulas ($n / \log^3 n$ and $n^{\Omega(1)}$ gaps), Theorem 2.3 implied the unbounded fan-in single-level conjecture holds for graphs with $m(G) = \Omega(n)$ edges. Jukna posed Problem 8.1 because he believed graphs might still violate $\Omega(\tau(G)/d)$ for $L_*(f_G)$ or $\Omega(\sqrt{\tau(G)/d})$ for $C_*(f_G)$ when $m(G)$ is not explicitly assumed large.

## Resolution Summary (Settled in `PROOF.md`)

**Complete negative resolution (`NO`) to both parts of Problem 8.1 (`SICOMP` 2006 / `TR05-021 rev 2`) and both parts of Problem 21 (`TR05-021` original):**
1. **Induced Matching vs. Vertex Cover (`PROOF.md` Lemma 1):** For every simple graph $G = (V, E)$ with $|E| \ge 1$ and maximum degree $d = \Delta(G) \ge 1$, the closed neighborhood union $S = \bigcup_{uv \in M} (N_G(u) \cup N_G(v))$ of any inclusion-maximal induced matching $M$ is a vertex cover of $G$ of size $\le 2d|M|$. Thus $m(G) \ge \lceil \tau(G)/(2d) \rceil \ge \frac{|E|}{2d^2}$.
2. **Self-Contained Circuit Bound (`PROOF.md` Lemma 2):** Direct gate-elimination proof showing $C_*(f_{M_1}) = 1$ and $C_*(f_{M_k}) = k + 1$ for all $k \ge 2$ over $\{\bigvee, \bigwedge, 0, 1\}$.
3. **Main Theorem (`PROOF.md` Theorem 3):** For every simple graph $G$ with $E \neq \emptyset$ and maximum degree $d \ge 1$,
   $$L_*(f_G) \ge C_*(f_G) \ge \max\left(1,\ \frac{\tau(G)}{2d}\right) \ge \max\left(1,\ \frac{|E|}{2d^2}\right),$$
   and hence also $C_*(f_G) \ge \frac{1}{\sqrt{2}}\sqrt{\tau(G)/d}$ (and $> \sqrt{\tau(G)/d}$ whenever $\tau(G) > 2d$). Consequently, no graphs satisfy $L_*(f_G) = o(\tau(G)/d)$, $C_*(f_G) = o(\sqrt{\tau(G)/d})$, $L_*(f_G) = o(|E|/d^2)$, or $C_*(f_G) = o(\sqrt{|E|}/d)$. Moreover, for bounded-degree graphs ($d = O(1)$), $L_*^1(f_G)/L_*(f_G) \le 4d + 1 = O(1)$.

## Gate 1 Novelty Receipt

- **`tools/novelty_grep.py`:** `0` matches across repository for `"single level"`, `"Single Level"`, `"unbounded fanin"`, `"05447001"`; `"05-021"` matched only an unrelated arXiv ID `1905.02167` in `watch/snapshots/discovered/`; `"tau(G)"` and `"induced matching"` matched only unrelated graph-theory/Tuza/Erdős targets.
- **`tools/isitsolved_watch.py`:** `query "jukna"` returned `1` hit (`IIS-C-2143` on `arXiv:1203.5414v2`, unrelated); `query "single level"` returned unrelated `IIS` entries (no match on Jukna `TR05-021` or quadratic functions).
- **Author & follow-up sources (2005–2026) directly inspected:**
  - `ECCC TR05-021` original (Feb 2005), `Revision 1` (Sep 2005), `Revision 2` (Nov 2005), and published *SIAM J. Comput.* 36(1):83–98 (2006) (`single1.pdf` from Jukna's VU homepage, including "Note after the paper was published" on p. 19): `Problem 8.1` stands unmodified and unresolved; the post-publication note addresses only Mirwald–Schnorr and `Problem 8.3`.
  - `ECCC TR05-021 Comment #1` (S. Jukna, 21 Feb / 2 Mar 2006) & Dagstuhl Seminar Proceedings `06111.8` (*Graphs and Circuits: Some Further Remarks*, 2006): prove an $\Omega((\log n)^{1/2-o(1)})$ unbounded fan-in gap for the saturated Sylvester graph (with $d = \Theta(n)$), addressing `Problem 8.3` — not `Problem 8.1`.
  - Jukna (2006, *CPC*, `ECCC TR04-005`), Jukna (*Boolean Function Complexity*, 2012, Springer, Ch. 9 & author's `boolean/comments.html`), Jukna (*Computational Complexity of Graphs*, 2013, pp. 1–61), Jukna & Sergeev (*Complexity of Linear Boolean Operators*, *Found. Trends Theor. Comput. Sci.*, 2013): none state $m(G) \ge \tau(G)/(2d)$ or resolve `Problem 8.1`.
  - **All 10 citing papers returned by Semantic Scholar (`DOI:10.1137/s0097539705447001`) checked (2006–2026):** `Krapivin–Przybocki–Subercaseaux` (`arXiv:2603.28954`, 2026 — cites only $T_2$ single-level bounds), `Boyar–Find` (`arXiv:1305.3041`, *TCS* 2015), `Find–Göös–Järvisalo–Kaski–Koivisto–Korhonen` (`arXiv:1304.0513`, *JCSS* 2016), `Mubayi–Turán` (`arXiv:0905.2527`, *IPL* 2010), `Amano–Maruoka` (*Algorithmica* 2006): none address or solve `Problem 8.1`.
- **Web check:** Searched for `"tau(G)/2d"`, `"tau(G)/(2d)"`, `"m(G) >= tau"`, `"Problem 8.1"` + `"Disproving the single level conjecture"`, and external formal-verification logs (`pequalnp.com`, which treats fan-in-2 $|E|+\tau(G)-1$ bounds, not unbounded fan-in $C_*(f_G)$ / $L_*(f_G)$). No prior proof of $m(G) \ge \tau(G)/(2d)$ or resolution of Problem 8.1 / Problem 21 found.
