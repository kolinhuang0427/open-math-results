# Blind Pro Gate 3 Adversarial Audit: `moore-1001.2314-undirected-circuit-partition`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-3.md` was **not** read)
- **Date (UTC):** `2026-12-01`
- **Target:** [`targets/moore-1001.2314-undirected-circuit-partition/`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/TARGET.md)
- **Verdict:** **PASS** (`0` blocking defects; `3` minor non-blocking editorial/bib nits; mandatory `z = 2` `#EO` / Boolean-Holant prior-art disclosure and paywall/scope disclosures verified for `RESULTS.md`)

---

## 1. Primary Source, Definitions, and Prior-Art Audit

Checked [`tools/.arxiv_cache/eprint/1001.2314/nump-complete-integrals.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1001.2314/nump-complete-integrals.tex) verbatim against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/PROOF.md), [`notes/watch-1-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/notes/watch-1-prior-art.md), and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/notes/novelty-gate2-watch-6.md):

1. **Citation & Verbatim Open Problem (`nump-complete-integrals.tex` `L105–109, L206–242, L267–319, L353–360`):**
   - Authors & preprint title (`L44–48`): Cristopher Moore and Alexander Russell, *"Circuit partitions and #P-complete products of inner products"*, `arXiv:1001.2314v1`; published as *"A Graph Integral Formulation of the Circuit Partition Polynomial"*, *Combinatorics, Probability and Computing* **20**(6):911–920 (2011), `DOI:10.1017/S0963548311000393`.
   - Section 4 (`Theorem \ref{thm:q-j-real}`, `L305–319`): defines $j_{\mathrm{undirected}}(G; z) = \sum_{t=1}^\infty r_t z^t$, relates it to real unit-vector inner-product expectations $q(G; k)$ (`Eq. \ref{eq:q-j-real}`, `L310–316`) and Gaussian expectations (`Eq. \ref{eq:q-j-real-gaussian}`, `L353–360`), and states verbatim (`L319`):
     > *"To our knowledge, the computational complexity of $j_{\mathrm{undirected}}(G;z)$ is open, although it seems likely that it is also $\#P$-hard."*
   - Exact model match: stub-pairing / Brauer-algebra definition (`L252–305`) matches `PROOF.md` Section 1 (`L9–12`) verbatim, including self-loop semantics (2 distinct stubs per self-loop; pairing them closes a 2-stub cycle for factor $z$).
2. **Prior-Art Audit & Mandatory `z = 2` Special-Point Disclosure (`watch-1` `L41, L48`):**
   - **Special point $z = 2$ (MUST credit in `RESULTS.md`):** On $4$-regular graphs, $j_{\mathrm{undirected}}(G; 2) = 2^{|V|} \#\mathrm{EO}(G)$ is the Boolean Holant problem $\mathrm{Holant}([3, 0, 1, 0, 3])$ counting Eulerian orientations `#EO`, already proved `#P`-hard by **Huang–Lu (*FOCS 2012*)** and **Cai–Guo–Williams (`arXiv:1204.6445v3` *STOC 2013* / *SICOMP 2016*)**, building on **Las Vergnas / Bollobás (2002)** and noted by **Regts–Sevenster (`arXiv:1602.02026v2` `L315–321, L974`)**.
   - **Genuinely open & new settlement:** All integers $k \ge 3$, general algebraic $z \notin \{-2, -1, 0, 1, \pm\sqrt{2}\}$ with $1 + z/2$ not a root of unity (every real algebraic $z \in \mathbb{R} \setminus \{-2, -1, 0, 1, \pm\sqrt{2}\}$), negative even integers $z = -4, -6, \dots$ (explicitly noted open by Regts–Sevenster `1602.02026v2 L976`), the self-contained reduction directly onto **connected strictly simple $4$-regular graphs** without Holant dichotomy black boxes, and the exact `Theorem 3` Brauer annihilation boundary ($z \in \{-2, 0, 1\}$, $\Delta(G) \ge 2m+2$) are genuinely new and settle Moore–Russell §4 `L319`.
   - **Honest disclosures (carry into `RESULTS.md`):** Cambridge Core *CPC* 2011 (`10.1017/S0963548311000393`) full PDF is subscription-gated; `S2` / OpenAlex returned `HTTP 429` on some endpoints (covered via `S2 DOI` `3/3`, OpenCitations, arXiv sweeps, and direct source audits of `1602.02026v2` and `2304.05299v2`); remaining isolated points $z \in \{-1, \pm\sqrt{2}\}$ and non-real roots of unity $1 + z/2 = e^{2\pi i r}$ ($r \in \mathbb{Q} \setminus \frac{1}{2}\mathbb{Z}$) are honestly disclosed in `PROOF.md` `L130–131`.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

Independently checked every lemma, calculation, simplicity invariant, and complexity bound in [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/PROOF.md) (`L1–131`) from scratch:

1. **Lemma 1 (`L27–42`, $r$-Rung Digon Chain $D_r$):**
   - Base $r = 1$: single degree-4 vertex gives $W_C = W_{T_1} = W_{T_2} = 1 = 2^0$.
   - Step $r \to r+1$: verified all 3 local pairings at $w_{r+1}$ across all 3 incoming types $(C, T_1, T_2)$:
     - `(0', 2')(1, 3)` maps $C \to z C$ (1 internal cycle) and $T_1, T_2 \to C$ (0 cycles), contributing $z C_r(z) + 2^r$ to $W_C$;
     - `(0', 1)(2', 3)` preserves $(C, T_1, T_2)$;
     - `(0', 3)(2', 1)` fixes $C$ and swaps $T_1 \leftrightarrow T_2$.
   - Recurrence $W_{T_1}(D_{r+1}) = W_{T_2}(D_{r+1}) = 2^r$, $C_{r+1}(z) = (z+2) C_r(z) + 2^r$ solves exactly to $z C_r(z) = (z+2)^r - 2^r$, hence $\alpha_r(z) = W_C(D_r; z) / 2^{r-1} = \frac{2}{z}((1 + z/2)^r - 1)$ for $z \neq 0$. **100% airtight.**
2. **Lemma 2 (`L44–53`, $2$-Terminal Edge Gadgets $K_5 - e$ and $\mathrm{Oct} - e$):**
   - Because all internal vertices have degree $4$, every internal pairing connects external stubs $a, b$ by a single path plus $\mathrm{cyc}_{\mathrm{int}}$ internal cycles, scaling $j_{\mathrm{undirected}}$ by $W_{E_2}(z)$ with $z W_{H-e}(z) = j_{\mathrm{undirected}}(H; z)$.
   - Independently sanity-checked $W_{E_2^{(1)}}(z) = 3(z+2)(5z+22)$ ($K_5$: $z=1 \to 243 = 3^5$, $z=-2 \to 0$, $z=2 \to 768 = 2^5 \cdot 24$, leading coeff $15$ decompositions into two triangles + $C_4$) and $W_{E_2^{(2)}}(z) = (z+2)(2z^2 + 55z + 186)$ ($\mathrm{Oct}$: $z=1 \to 729 = 3^6$, $z=-2 \to 0$, leading coeff $2$ checkerboard 4-triangle partitions).
   - Verified arithmetic at $z = -22/5$: $2(-22/5)^2 + 55(-22/5) + 186 = (968 - 6050 + 4650)/25 = -432/25 \neq 0$, so $z = -2$ is their unique common root. **100% airtight.**
3. **Lemma 3 (`L55–70`, $8$-Vertex Strictly Simple $4$-Regular Gadget $T^{\mathrm{simple}}$ at $z = -4$):**
   - Verified degree 4 at every vertex ($u, v$: $2$ internal + $2$ external; $w$: $u, v, k_0, k_1$; $k_0, k_1$: $3$ in $K_5-e$ + $w$; $k_2, k_3, k_4$: $4$ in $K_5-e$) and strict simplicity (zero self-loops, zero parallel edges).
   - Verified $T^\triangle$ contraction: summing the 3 pairings at $w$ replaces $uw\text{--}vw$ plus its self-loop by a single edge weighted $(z+2)$, turning $T^\triangle$ into $D_2$ scaled by $(z+2)$, giving $W_C(T^\triangle; z) = (z+2)(z+4)$ and $W_{T_1} = W_{T_2} = 2(z+2)$. Multiplying by $W_{E_2^{(1)}}(z) = 3(z+2)(5z+22)$ yields $W_C(T^{\mathrm{simple}}; z) = 3(z+2)^2(z+4)(5z+22)$ and $W_{T_1} = W_{T_2} = 6(z+2)^2(5z+22)$, evaluating at $z = -4$ to $(0, 48, 48)$ (with $W_{E_2^{(1)}}(-4) = -12 \neq 0$). **100% airtight.**
4. **Theorem 1 (`L76–93`, Directed Reduction & Fixed-Point `#P`-Hardness):**
   - **Strict simplicity & connectivity check (including multigraph $\vec{D}$ with self-loops and parallel arcs!):** Replacing every parallel rung pair inside $D_r$ with 1 direct edge + 1 fresh copy of $E_2$, and every one of the $2N$ arcs of $\vec{D}$ with a fresh copy of $E_2$ (total $N(r-1) + 2N = N(r+1)$ copies) eliminates all self-loops and parallel edges **even when $r = 1$ and $\vec{D}$ has self-loops or parallel arcs**, because $E_2$'s two external stubs lie on **distinct** vertices $a \neq b$ of a fresh vertex-disjoint copy! Connectivity and 4-regularity are preserved in both Case 1 ($\vec{D}^{(r)}_{\mathrm{simp}}$) and Case 2 ($\widetilde{\vec{D}}$).
   - **Expansion & distinctness:** Exact expansion $j_{\mathrm{undirected}}(\vec{D}^{(r)}_{\mathrm{simp}}; z) / (W_{E_2}(z)^{N(r+1)} 2^{(r-1)N}) = \sum_{k=0}^N A_k(\vec{D}; z) \alpha_r(z)^k$ with $A_0(\vec{D}; z) = j(\vec{D}; z)$. When $z \notin \{0, -2\}$ and $w = 1 + z/2$ is not a root of unity, $\alpha_1(z), \dots, \alpha_{N+1}(z)$ are pairwise distinct.
   - **Bit-complexity over $K = \mathbb{Q}(z)$:** Fixed $[K:\mathbb{Q}] = O(1)$; each query graph has $O(N^2)$ vertices/edges; oracle values and scaling factors have bit-size $O(N^2)$; each $\alpha_r(z)$ has bit-size $O(N)$; Lagrange interpolation at $0$ performs $\mathrm{poly}(N)$ operations in $K$ on $O(N^2)$-bit numbers, running in $\mathrm{poly}(N)$ bit time.
   - **Planar medial + Vertigan (2006):** Disconnected planar graphs factor multiplicatively into connected components; for connected planar $H$ ($m \ge 1$), $\vec{H}_m$ is connected $2$-in-$2$-out with $N = m$ and $j(\vec{H}_m; z) = z T(H; z+1, z+1)$ (`Eq. \ref{eq:martin}`). Along $(x, y) = (z+1, z+1)$, Vertigan's exceptional set ($(x-1)(y-1) \in \{0, 1, 2\}$ and $\{(1,1), (-1,-1), (\omega, \omega^*), (\omega^*, \omega)\}$) is **precisely** $z \in \{-2, -1, 0, 1, \pm\sqrt{2}\}$. For real $z$, $1 + z/2$ is a root of unity only at $z \in \{0, -4\}$, and $z = -4$ is handled directly by Case 2. **100% airtight.**
5. **Theorem 2 (`L96–106`, `#P`-Completeness at $k \ge 2$ and $q(G; k)$):**
   - `#P` membership via canonically indexed cycle colorings $(\mu, \chi)$; `#P`-hardness from Theorem 1 ($|1 + k/2| \ge 2 > 1$).
   - $k = 2$ identity on $4$-regular $G$: verified both `Eq. \ref{eq:q-j-real}` ($q(G; 2) = (0!!/4!!)^{|V|} j_{\mathrm{undirected}}(G; 2) = 8^{-|V|} j_{\mathrm{undirected}}(G; 2)$) and the unit-circle Fourier expansion ($q(G; 2) = 2^{-|E|} \#\mathrm{EO}(G) = 4^{-|V|} \#\mathrm{EO}(G)$, valid even with self-loops), giving $j_{\mathrm{undirected}}(G; 2) = 2^{|V|} \#\mathrm{EO}(G)$.
   - Nonzero polynomial-time computable rational prefactors $(k(k+2))^{-|V|}$ (spherical) and $k^{-2|V|}$ (Gaussian) immediately yield `#P`-hardness of $q(G; k)$ for all $k \ge 2$. **100% airtight.**
6. **Theorem 3 (`L110–126`, Exact $\mathbf{FP}$ Boundary at $z \in \{-2, 0, 1\}$ and $\Delta(G) \ge 2m+2$):**
   - Verified the pairing-contraction induction $\sum_{\sigma \in M_s} z^{c(\pi_0 \cup \sigma)} = \prod_{j=0}^{s-1} (z + 2j)$ cleanly: base $s = 1$ gives $z$; for $s \ge 2$, $\{a, b\} \in \sigma$ gives $z$-scaled $M_{s-1}$ and $\{a, b\} \notin \sigma$ contracts $x - a - b - y \to \{x, y\}$ with exact $2(s-1)$-to-$1$ fiber onto $M_{s-1}$ (total $(1 + 2(s-1))|M_{s-1}| = (2s-1)!!$).
   - Applying at any vertex $v$ of even degree $d_v = 2s \ge 4$ shows $\prod_{j=0}^{s-1}(z + 2j) \mid j_{\mathrm{undirected}}(G; z)$ identically, so $j_{\mathrm{undirected}}(G; -2m) = 0$ whenever $\Delta(G) \ge 2m + 2$, and at $z = -2$ equals $(-2)^{c(G)}$ on $2$-regular graphs and $0$ whenever $\Delta(G) \ge 4$. **100% airtight.**

---

## 3. Direct Execution & AST Audit of Verification Scripts

Ran both scripts directly in `.venv/bin/python` and audited their ASTs:

1. **[`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/verify.py) (`770` lines):**
   - **Raw execution:** Exit code `0` (`0.58s` wall, `0.36s` user):
     - `[Suite 0]` self-AST audit PASS (`lines=770, floats=0, divs=0, mods=0, random=0`).
     - `[Suite 1]` Exact gadget polynomials for $D_r$ ($r=1,2,3$ + recurrence $r=1..6$), $K_5-e$, $\mathrm{Oct}-e$, and brute-force 8-vertex `T^simple` (`6,561` pairings) PASS.
     - `[Suite 2]` End-to-end $C_2, C_3$ Tutte $\to$ medial $\to$ strictly simple connected $4$-regular Lagrange recovery (`z = -3, 2, 3, 5`) + direct `z = -4` recovery + 7-vertex brute-force Lemma 2 check PASS.
     - `[Suite 3]` Theorems 2 & 3 (`#EO` at $z = 2$, Brauer pairing contraction $s=1,2,3$, vanishing at $z=-2,-4$) PASS.
     - Final line: `ALL VERIFICATION SUITES PASS`.
   - **External AST audit:** `lines=770`, `floats=[]`, `divs=[]`, `imports=[(1, ['ast'])]`, `froms=[(2, 'itertools', ['product']), (3, 'pathlib', ['Path'])]`, `calls=[]`. Pure exact integer arithmetic.
2. **[`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/moore-1001.2314-undirected-circuit-partition/notes/indep_check_check-3.py) (`605` lines):**
   - **Raw execution:** Exit code `0` (`0.90s` wall, `0.58s` user): `INDEP_CHECK_3_MOORE_1001_2314_PASS` (independently checks Lemmas 1–3 incl. brute-force 8-vertex `T^simple`, Martin identity on $C_2, C_3$, strict simplicity/4-regularity/connectivity of `D^(r)_simp` and `z=-4` graphs, exact `Fraction` Vandermonde solve at $z \in \{2, 3, -3, -5, -22/5\}$ incl. `Oct-e` fallback at $z=-22/5$, `#EO` on $K_5, \mathrm{Oct}, K_{4,4}$, and Brauer pairing contraction for $s=1..4$).
   - **External AST audit:** `lines=605`, `floats=[]`, `divs=[]`, `imports=[(17, ['ast']), (19, ['itertools'])]`, `froms=[(18, 'fractions', ['Fraction'])]`, `calls=[(23, 'open')]` (self-AST check). Clean pure exact arithmetic.

---

## 4. Non-Blocking Editorial Nits & Disclosures for `RESULTS.md`

- **Non-blocking nits:**
  1. `TARGET.md` `L13`: add published *CPC* **20**(6):911–920 (2011) VoR title *"A Graph Integral Formulation of the Circuit Partition Polynomial"* alongside the arXiv preprint title (`watch-1` `L18`).
  2. `PROOF.md` `L49`: $\mathrm{Oct} = K_{2,2,2}$ is edge-transitive, so $\mathrm{Oct} - (0, 2)$ is unambiguous once parts are understood as $\{0,1\}, \{2,3\}, \{4,5\}$.
  3. `PROOF.md` `L100`: canonically indexing the $c(\mu)$ cycles (e.g. by smallest stub) makes the `#P` witness encoding $(\mu, \chi)$ explicitly bijection-exact.
- **Disclosures to carry into `RESULTS.md`:**
  1. Credit **Las Vergnas / Bollobás (2002)**, **Huang–Lu (*FOCS 2012*)**, **Cai–Guo–Williams (`arXiv:1204.6445v3` *STOC 2013* / *SICOMP 2016*)**, and **Regts–Sevenster (`arXiv:1602.02026v2`)** for `#P`-hardness at the single Boolean-Holant / `#EO` point **$z = 2$** on $4$-regular graphs, contrasting our general algebraic-$z$ ($k \ge 3$, negative even $z = -4, -6, \dots$, real algebraic $z \notin \{-2,-1,0,1,\pm\sqrt{2}\}$), strictly simple $4$-regular reduction, and `Theorem 3` Brauer boundary.
  2. Carry standard non-peer-review label, remaining isolated locus ($z \in \{-1, \pm\sqrt{2}\}$ and non-real roots of unity $1 + z/2 = e^{2\pi i r}$), and Cambridge Core *CPC* 2011 paywall / S2 & OpenAlex `429` disclosures.
