# Independent R1 Audit Report: `correa-1309.6659-diagonal-touching-mhs`

- **Auditor:** `@audit-2` (blind Pro R1 audit; read only primary sources `tools/.arxiv_cache/eprint/1309.6659.src` and `tools/.arxiv_cache/eprint/1508.03810.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Targets:**
  1. J. R. Correa, L. Feuilloley, P. Pérez-Lantero, J. A. Soto, *"Independent and Hitting Sets of Rectangles Intersecting a Diagonal Line: Algorithms and Complexity"*, `arXiv:1309.6659v2` (`arxivfinal.tex`, Definition `def-classes` L134–147, Section *Discussion* L980–981; *Discrete & Computational Geometry* **53**(2):344–365, 2015, `doi:10.1007/s00454-014-9661-y`).
  2. D. Catanzaro, S. Chaplick, S. Felsner, B. V. Halldórsson, M. M. Halldórsson, T. Hixon, J. Stacho, *"Max Point-Tolerance Graphs"*, `arXiv:1508.03810v1` (L148, Section 2, Theorem `thm:char` L1319–1342, L1282; *Discrete Applied Mathematics* **216**:84–97, 2017, `doi:10.1016/j.dam.2015.08.019`).
- **Verdict:** **PASS** (`0` blocking defects; `4` minor non-blocking nits `N1`–`N4`).
- **Verification label:** `"written proof, internally audited"` (supported by exact zero-float `verify.py` + independent clean-room exact `CaDiCaL` and `RC2` verification of `PERM-BL` and abstract MPT graph clique cover number $\theta(G)$).

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 | Size / EOF |
| :--- | :--- | :--- |
| `targets/correa-1309.6659-diagonal-touching-mhs/TARGET.md` | `92eae0808cd6beaaf6abfd09198ea0bb8a72e3c1189696bfb07ad9d242304fa3` (`92eae080`) | `8,540` bytes, `trailing_nl=True` |
| `targets/correa-1309.6659-diagonal-touching-mhs/PROOF.md` | `ab824f2fde5351a4b867899e07fc2550d28b2b708a4e0533a3c5920701955123` (`ab824f2f`) | `25,602` bytes, `trailing_nl=True` |
| `targets/correa-1309.6659-diagonal-touching-mhs/verify.py` | `bee76c9a46d5abd82edc9f293ad9ca2bc2cc4beb058420163cbad808f6833aaf` (`bee76c9a`) | `35,839` bytes, `trailing_nl=True` |
| `tools/.arxiv_cache/eprint/1309.6659.src` (`arxivfinal.tex`, 1,122 lines) | `fd71b771783dcbb22e73ecb68925f09bc629639af330a9883f43acfd95852132` (`fd71b771`) | `102,400+` bytes (gzip tar) |
| `tools/.arxiv_cache/eprint/1508.03810.src` (1,819 lines) | `e220c53c8c4f26aee6e92161eb8a9b85e7e794e89326ff216139e6be20415f43` (`e220c53c`) | `34,536` bytes (gzip tex) |

---

## 2. Primary-Source Fidelity & Strict L15 Completeness

1. **`arXiv:1309.6659v2` (`arxivfinal.tex`):**
   - `L104–126`: $\mathcal{R}$ is a family of closed axis-parallel rectangles in $\mathbb{R}^2$, diagonal $D: y = -x$, general position requires no two defining corners $\{\ell^r, u^r\}$ to share an $x$- or $y$-coordinate; `MHS` seeks a minimum hitting set $H \subseteq \mathbb{R}^2$.
   - `L134–147, L167–177`: Exact match for all five classes (`diagonal-touching` $\subseteq$ `diagonal-corner-separated`, `diagonal-splitting`, `diagonal-lower-intersecting`, `diagonal-intersecting`) and graph class inclusions $\mathcal{G}_{\text{touch}} \subsetneq \mathcal{G}_{\text{low-int}} = \mathcal{G}_{\text{split}} = \mathcal{G}_{\text{c-sep}} \subsetneq \mathcal{G}_{\text{int}}$ (`hook graphs` / $\mathrm{And}(1)$ graphs).
   - `L980–981`: *"First, note that the computational complexity of \MHS is open for all classes of rectangle families considered in this paper."* Verbatim match.
2. **`arXiv:1508.03810v1`:**
   - `L128–130, L293–399, L1319–1342`: MPT graphs = pointed-interval graphs $(I_v, p_v) = (s_v, p_v, e_v)$ with $uv \in E \iff \{p_u, p_v\} \subseteq I_u \cap I_v$ = linear L-graphs = linear rectangle-graphs (diagonal-touching rectangles).
   - `L148`: *"The complexity of the unweighted clique cover problem on MPT graphs remains unresolved."*
   - `L1282`: *"Two particularly interesting ones are: $k$-coloring (for fixed $k$) and unweighted clique cover."* Verbatim match.
3. **Strict L15 Completeness:**
   Both open problems are settled completely and unconditionally: `MHS` is $\mathsf{NP}$-complete for strict general-position diagonal-touching rectangles (simultaneously for closed or open rectangles, hitting points in $\mathbb{R}^2$ or $\mathbb{Z}^2$, settling all five rectangle classes of `1309.6659v2`), and unweighted Minimum Clique Cover is $\mathsf{NP}$-complete on MPT / hook graphs (both with and without geometric representation).

---

## 3. Mathematical Audit of Every Step

1. **$\mathsf{NP}$ membership (`PROOF.md:L19–21`):** Sound. Cell decomposition induced by the $2R$ vertical and $2R$ horizontal boundary lines produces $O(R^2)$ rational candidate points of polynomial bit-length (boundary vertices for closed rectangles; cell midpoints for open rectangles), giving polynomial-time verification of any hitting set of size $\le K$.
2. **Step 1: `3-SAT` $\le_p$ `$(\le 2, 1)$-\{2, 3\}-SAT` (`PROOF.md:L34–42`):** Sound. Duplicate/tautology cleanup, unit propagation, and pure-literal elimination terminate in polynomial time; empty-clause / empty-formula edge cases map to valid fixed `PERM-BL` NO/YES instances ($N = 2, \mathcal{B} = \{(1,1,1),(2,2,1)\}, \mathcal{L} = \emptyset$ and $N = 1, \mathcal{B} = \mathcal{L} = \emptyset$, both verified through Step 3); degree-$d \ge 4$ variable splitting into an implication cycle of $d$ distinct-variable 2-clauses yields occurrence counts in $\{(1,1),(2,1),(1,2)\}$, and negating $(1,2)$ variables leaves $(|P_t|, |N_t|) \in \{(1,1),(2,1)\}$ with all clause sizes in $\{2, 3\}$ and distinct variables per clause.
3. **Step 2: `$(\le 2, 1)$-\{2, 3\}-SAT` $\le_p$ `PERM-BL` (`PROOF.md:L46–105`):**
   - Index ranges: $M = \sum_r |C_r| = \sum_t d_t \ge 2$, $N = 2M$; every $\mathcal{B}$-triple $(a, c, h)$ and $\mathcal{L}$-triple $(a, u, v)$ satisfies $1 \le a \le c \le N$, $1 \le h \le N$, $1 \le u \le v \le N$ (notably $M+1 \le c_r + |C_r| - 1 < c_r + |C_r| \le 2M$ since $|C_r| \ge 2$). Total constraints $O(M)$.
   - **($\Rightarrow$):** Independently verified every constraint family (1)–(5) on all four variable/polarity cases:
     - $d_t = 3, \alpha(x_t) = 1$: $(v_t+5, v_t+1, v_t+4)$ puts $\{t_{o_1}, t_{o_2}, f_{o_3}\} \subseteq S$ and satisfies all four consistency constraints.
     - $d_t = 3, \alpha(x_t) = 0$: $(v_t+2, v_t+6, v_t+3)$ puts $\{f_{o_1}, f_{o_2}, t_{o_3}\} \subseteq S$ and satisfies all four consistency constraints.
     - $d_t = 2$: $(v_t+1, v_t+3)$ ($\alpha = 1$) and $(v_t+2, v_t+4)$ ($\alpha = 0$) both satisfy $(s_t+2, v_t+2, v_t+3) \in \mathcal{L}$.
     - Each clause block $T_r$ receives $|C_r|$ elements in $S^c$, including $f_{r, j^*}$ for a satisfied literal $(r, j^*)$; placing $f_{r, j^*}$ in slot $c_r + |C_r|$ keeps all $t_{r,j}$ in $\{1, \dots, c_r + |C_r| - 1\}$, satisfying (4) and (5).
   - **($\Leftarrow$):** Independently verified:
     - Pair selection (2) + $|S| = M$ forces $|S \cap P_e| = |S^c \cap P_e| = 1$ for every occurrence $e$.
     - Variable isolation (1) + induction on $t$ forces $\pi(I_t) = S \cap \{v_t+1, \dots, v_t+2d_t\}$.
     - Consistency for $d_t = 2$: $(s_t+2, v_t+2, v_t+3) \in \mathcal{L}$ + $\pi(I_1 \cup \dots \cup I_{t-1}) \le v_t$ rules out $\{t_{o_1}, t_{o_2}\} = \{v_t+1, v_t+4\}$.
     - Consistency for $d_t = 3$: if $v_t+6 \in \pi(I_t)$ ($o_3$ active), then $(s_t+3, s_t+3, v_t+4)$ excludes $v_t+6$ from slot $s_t+3$; $(s_t+1, s_t+2, v_t+2)$ places the unique element $a_1 \in S \cap P_{o_1}$ into $\{s_t+1, s_t+2\}$, forcing $\{\pi(s_t+1), \pi(s_t+2)\} = \{a_1, v_t+6\}$ and $\pi(s_t+3) = a_2 \in S \cap P_{o_2}$; $(s_t+1, v_t+2, v_t+5) \in \mathcal{L}$ then forces $\pi(s_t+1) = a_1 = v_t+2$ ($o_1$ inactive) and $\pi(s_t+2) = v_t+6$; finally $(s_t+2, s_t+3, v_t+3) \in \mathcal{B}$ forces $\pi(s_t+3) = a_2 = v_t+3$ ($o_2$ inactive). Thus $o_3$ active $\implies$ neither $o_1$ nor $o_2$ active.
     - Setting $\alpha(x_t) = 1$ iff some positive occurrence of $x_t$ is active satisfies every active literal.
     - Clause isolation (4) + induction on $r$ forces $\pi(T_r) = \bigcup_j (S^c \cap P_{r,j})$; if no literal of $C_r$ were active, then $\pi(T_r) = \{t_{r,1}, \dots, t_{r,|C_r|}\}$, so $\pi(c_r + |C_r|) = t_{r, j^*}$ for some $j^*$, contradicting (5).
4. **Step 3: `PERM-BL` $\le_p$ General-Position Diagonal-Touching `MHS` (`PROOF.md:L109–157`):**
   - For $r_k = [a'_k, c'_k] \times [-b'_k, -c'_k]$ with $a'_k = 10R a_k - k$, $c'_k = 10R c_k + k$, $b'_k = 10R b_k + 2R + k$ ($1 \le k \le R$):
     - Strictly positive integers of magnitude $O(RN) = O(m^2)$ with $a'_k < c'_k < b'_k$ (non-empty interior, upper-right corner $(c'_k, -c'_k) \in D$, all three other corners strictly below $D$).
     - Residues mod $10R$ lie in pairwise disjoint intervals $[9R, 10R-1]$, $[1, R]$, $[2R+1, 3R]$, so all $3R$ coordinates (hence all $2R$ $x$-coordinates and all $2R$ $y$-coordinates) are strictly distinct.
   - **($\Rightarrow$):** For $p_i = N + 1 - i$ and $q_i = N + \pi(i)$, the $N$ integer points $(10R p_i, -(10R q_i + 2R))$ satisfy $a'_k < 10R p_i < c'_k < 10R q_i + 2R < b'_k$ whenever $a_k \le p_i \le c_k \le q_i \le b_k$, strictly hitting every open (and closed) rectangle of $\mathcal{R}$.
   - **($\Leftarrow$):** For any hitting set $H' \subseteq \mathbb{R}^2$ of closed rectangles $\mathcal{R}$ with $|H'| \le N$, rounding $(p^*, -q^*) \mapsto (\lfloor(p^*+5R)/(10R)\rfloor, \lfloor(q^*+5R)/(10R)\rfloor)$ preserves $a_k \le p \le c_k \le q \le b_k$ (verified all 4 tight bounds since $k \le R$ and $2R + k \le 3R < 5R$). The $N$ vertical strips $V_i$ force $\{p : (p, q) \in H\} = \{1, \dots, N\}$ and $|H| = N$, and the $N$ horizontal strips $H_y$ force $\{q : (p, q) \in H\} = \{N+1, \dots, 2N\}$, yielding a bijection $\pi : \{1, \dots, N\} \to \{1, \dots, N\}$ solving $(N, \mathcal{B}, \mathcal{L})$.
5. **Corollary 1 (`PROOF.md:L160–164`):** Sound. All five rectangle class inclusions match `1309.6659v2` L144–147, L173. For MPT / hook graphs, $([a'_k, b'_k], c'_k)$ is an exact pointed-interval representation (verified $r_j \cap r_k \ne \emptyset \iff \{c'_j, c'_k\} \subseteq [a'_j, b'_j] \cap [a'_k, b'_k]$, identical for open and closed rectangles by general position), and by the 2D Helly property for closed axis-parallel rectangles, $\theta(\mathcal{I}(\mathcal{R})) = \mathrm{mhs}(\mathcal{R})$ identically.

---

## 4. Computational Verification & AST Check

- **Exact command run:**
  `.venv/bin/python -B -W error -u targets/correa-1309.6659-diagonal-touching-mhs/verify.py`
- **Result:** Exit code `0`, empty stderr, `ALL SUITES PASS` (Suites 1–5).
- **External AST check on `verify.py`:**
  `nodes=8191`, `imports=['ast', 'itertools', 'pathlib']` (stdlib-only), `floats_complex=0`, `div=0`, `fdiv=4` (all exact integer midpoint / floor-division verification in Suite 4), `pow=0`, `mod=2` (`(i+1) % d` in cycle splitting; one dead statement at `L645`), `asserts=43`, `trailing_nl=True`.
- **Independent clean-room verification (auditor-written, closing Suite 3/5 UNSAT `N <= 18` gap):**
  1. Exact literal `PERM-BL` SAT encoding in `CaDiCaL` (`pysat`) verified ALL `11/11` non-trivial formulas (all 10 non-trivial Suite 3 formulas plus minimal 4-variable `(2,1)-{2}-SAT` UNSAT `N=24`, covering $N \in [16, 144]$, both SAT and UNSAT) — `100%` exact match!
  2. Exact zero-assumption abstract MPT graph minimum clique cover number $\theta(G)$ via exact MaxSAT (`RC2`) over all maximal cliques (verified closed $=$ open $=$ MPT pointed-interval adjacency and every clique in $G$):
     - `sat_11_N8` (SAT, $N = 8, |V| = 38, |E| = 294$, $64$ max cliques): exact $\theta(G) = 8 \le N$ (`True`).
     - `sat_21_N20` (SAT, $N = 20, |V| = 100, |E| = 1682$, $400$ max cliques): exact $\theta(G) = 20 \le N$ (`True`).
     - `min_21_unsat_N24` (UNSAT, $N = 24, |V| = 124, |E| = 2610$, $576$ max cliques): exact $\theta(G) = 25 > N$ (`False`).
     - `2SAT_unsat_N48` (UNSAT, $N = 48, |V| = 248, |E| = 9732$, $2304$ max cliques): exact $\theta(G) = 49 > N$ (`False`).

---

## 5. Defects & Minor Non-Blocking Nits

- **Blocking defects:** None (`0`).
- **Minor non-blocking nits (`4`):**
  1. **`N1` (`PROOF.md:L96–97`):** The $d_t = 3$ consistency bullet opens *"suppose for contradiction that the negative occurrence $o_3$ is active"* leaving implicit *"and some positive occurrence ($o_1$ or $o_2$) is active"* from the sentence above (`L94`). The proof itself establishes $o_3 \text{ active} \implies o_1, o_2 \text{ both inactive}$, which is mathematically airtight.
  2. **`N2` (`PROOF.md:L149–154`):** The normalization bullets on $H$ are valid but stronger than needed: the $N$ vertical strips $V_i$ and $N$ horizontal strips $H_y$ already force $|H| = N$ and $H \subseteq \{1, \dots, N\} \times \{N+1, \dots, 2N\}$ directly before normalization.
  3. **`N3` (`PROOF.md:L164`):** Corollary 1(2) leaves $\mathsf{NP}$ membership of unweighted Minimum Clique Cover on MPT/hook graphs implicit (immediate in $O(|V|^2)$ time).
  4. **`N4` (`verify.py:L645, L741, L846`):** `L645` is a dead assignment immediately overwritten by `L647`; and `L741` (`if N <= 18:`) / `L846` (`if N <= 16:`) skip `solve_perm_bl_exact` on all 5 non-trivial compiled UNSAT formulas in Suites 3 & 5 ($N \in \{48, 66, 78, 144\}$). Closed independently by our exact `CaDiCaL` + `RC2` verification above.

---

## 6. Caveats & Residuals for Gate 3

- Primary sources audited locally are `1309.6659v2` (Jan 2014) and `1508.03810v1` (Aug 2015).
- **Gate 3 must verify literature novelty through December 2026** across both the *DCG* 2015 / *DAM* 2017 Versions of Record and all paywalled / residual near-misses listed in `TARGET.md` (`Mudgal–Pandit` *COCOA 2015* `10.1007/978-3-319-26626-8_10`, `Pandit` *COCOA 2019* `10.1007/978-3-030-36412-0_34`, `Mitchell–Pandit` *COCOA 2019* / *TCS* 2025 `10.1016/j.tcs.2025.115364`, `De–Mandal–Nandy` *TCS* 2026 `10.1016/j.tcs.2025.115657`, `Hixon 2013` / `Pandit` theses, `orbi.uliege.be/handle/2268/324078`, and full `OA`/`S2` citation sweeps on `1309.6659` and `1508.03810`) to confirm that neither `MHS` for diagonal-touching rectangles nor unweighted Minimum Clique Cover on MPT / hook graphs was already proved NP-complete.
