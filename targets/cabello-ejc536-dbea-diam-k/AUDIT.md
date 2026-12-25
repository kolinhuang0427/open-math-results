# Blind Independent Audit — `cabello-ejc536-dbea-diam-k`

**Verdict:** `PASS` (Pass 1)
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and compiled primary-source VoR PDF / *E-JC* landing page; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts were not read)
**Target:** `targets/cabello-ejc536-dbea-diam-k/` (`owner: audit-1`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Electronic Journal of Combinatorics* Version of Record PDF (downloaded from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p49/pdf`, 10 pages, SHA-256 `420849aac0d2f7159a5fe336c524270376f4afb4f123a706e21e2437566dc3ba`), the *E-JC* landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p49` (`HTTP 200 OK`), and the *E-JC* About page (`https://www.combinatorics.org/ojs/index.php/eljc/about`):

- **Citation & metadata:** Sergio Cabello and Primož Lukšič, *"The complexity of obtaining a distance-balanced graph"*, *The Electronic Journal of Combinatorics* **18** (2011), `#P49`, pp. 1–10 (OJS CSL lists `18(1), #P49`), DOI `10.37236/536`, MSC `05C12`. Exact match in `TARGET.md`.
- **Exact dates:** PDF p. 1 header reads `Submitted: Jul 20, 2010; Accepted: Feb 18, 2011; Published: Feb 28, 2011` (OJS `citation_date` is `2011/02/28`). Exact match in `TARGET.md`.
- **Open access / no paywalled extension:** *E-JC* is the final peer-reviewed diamond open-access journal VoR; *E-JC*'s About page confirms it is a totally free journal leaving copyright with authors.
- **Definitions & prior results (PDF pp. 1–4, 8):**
  - Graphs are finite, simple, unweighted, and connected (pp. 1–2, 4).
  - Distance-balanced $\iff$ self-median ($d_G(v)$ constant; Balakrishnan et al. [2], p. 2) and strongly distance-balanced $\iff$ DDR ($|\{x : d_G(v,x) = k\}| = d_k$ constant; Kutnar et al. [11], p. 2) — both checked verbatim and re-derived from first principles for connected graphs.
  - Decision problems `DBEA` and `STRONG-DBEA` (p. 3) match verbatim.
  - Cabello–Lukšič prove `DBEA` and `STRONG-DBEA` are in $\mathrm{P}$ for graphs of diameter $2$ (Theorem 2.2, p. 4) and NP-complete for graphs of diameter $3$ (Theorem 3.2 and Corollary 3.3, p. 8). Note that in Cabello–Lukšič, *"for graphs of diameter $k$"* constrains the **input** graph's exact diameter (in Lemma 3.1, input $H$ has diameter $3$ while output $H + F$ has diameter $2$); here $\widetilde{\Gamma}_D(G, k)$ has exact diameter $D$ on input and $\widetilde{\Gamma}_D(G, k) + F^*$ also retains exact diameter $D$ on output.
- **Verbatim open problem (Section 4, Conclusions, Bullet 1, p. 9):** Verified character-for-character against PDF p. 9 (including `"there is dichotomy"`):
  > *Is DBEA NP-hard for graphs of diameter 4? More generally, we conjecture that, for every constant $k \neq 1, 2$, the problem DBEA is NP-hard for graphs of diameter $k$.*
  - `TARGET.md` and `PROOF.md` transparently note the trivial cases $D = 0$ ($K_1$) and $D = 1$ ($K_n$, $n \ge 2$), both already strongly distance-balanced, and $D = 2$ (in $\mathrm{P}$ by Theorem 2.2), establishing the full nontrivial scope $D \ge 3$ for both `DBEA` and `STRONG-DBEA`.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, edge case, index bound, and reduction step was audited line by line:

1. **NP-membership (Preliminaries):** Correctly handles binary-encoded edge budgets $b < 0$ (NO), $b \ge \binom{|V|}{2} - |E|$ (YES via $K_{|V|}$), and $0 \le b < \binom{|V|}{2} - |E|$ (polynomial-size certificate $F$ verified via all-pairs BFS in $O(|V|^3)$ time for both self-median and DDR).
2. **`Dom3` normalization & Lemma 0 (Ore's bound):** Spanning-forest 2-coloring yields $\gamma(G) \le n/2$ for every finite cubic graph $G$ (connected or disconnected). Boundary inputs ($n = 4 \implies G \cong K_4$; $n \ge 6$ with $k \le 1$ or $k > n/2$) map in $O(1)$ time to $(C_{2D}, 0)$ (vertex-transitive of exact diameter $D$, YES) and $(P_{D+1}, 0)$ (exact diameter $D$, $d(v_0) - d(v_1) = D - 1 \ge 2 > 0$, NO). Reduces cleanly to even $n \ge 6$ and $2 \le k \le n/2$.
3. **Lemma 1 (Shield Lemma):** The 1-Lipschitz potential $\phi(v) = d_\Gamma(w, v)$ is preserved along all edges of $E \cup F$ whenever $|d_\Gamma(w, p_1) - d_\Gamma(w, p_2)| \le 1$ for every $\{p_1, p_2\} \in F$, locking $d_{\Gamma + F}(w, v) = d_\Gamma(w, v)$ for all $v \in V$ and hence $d_{\Gamma + F}(w) = d_\Gamma(w)$. Airtight.
4. **Even-order core $H^{\mathrm{even}}(G, k)$ & Lemma 2:**
   - Order $N = 8n - 2k + 6$ is even ($N/2 = 4n - k + 3$). Part sizes $n_A = 2n + 1 \ge 13$, $n_B = 2n + 5 - 2k \ge n + 5 \ge 11$, $n_C = 2n - 1 \ge 11$ are all valid for every even $n \ge 6$ and $2 \le k \le n/2$.
   - Step 4 circulant on $C$ satisfies $1 \le k - 1 \le n/2 - 1 < n_C / 2$ (simple, $(2k-2)$-regular, contains all step-$1$ edges).
   - Step 6 deletes two vertex-disjoint step-$1$ edges $\{c_0, c_1\}, \{c_2, c_3\}$ and joins them to $a_{n_C}, a_{n_C + 1}$ ($n_A = n_C + 2$) with zero parallel edges; every $a \in A$ has $\deg_C(a) = 2$ and every $c \in C$ has $\deg_A(c) \ge 2$ and $\deg_A(c) + \deg_C(c) = 2k$.
   - Step 7 deletes $k - 2 \ge 0$ vertex-disjoint step-$1$ edges $\{b_{2j}, b_{2j+1}\}$ (vacuous at $k = 2$; at max $k = n/2$, $2k - 4 \le n - 4 < n + 5 \le n_B$) and matches them to $a_{n_B}, \dots, a_{n_A - 1}$ with zero parallel edges; every $a \in A$ has $\deg_B(a) = 1$ and every $b \in B$ has $\deg_A(b) \ge 1$ and $\deg_A(b) + \deg_B(b) = 5$.
   - Balanced split $L^- \uplus L^+$ satisfies $|X_0| = 2n < 4n - k + 3 = N/2$ so $X_0 \subseteq L^-$ and $z \in L^+$; all $15$ part-pair distances, degrees, and distance-sums ($14n - 4k + 5$ on $W_0$, $+2$ on $X_0$, $+2n + 2k$ on $z$) verified exact. Works equally for disconnected cubic $G$.
5. **Explicit circulant $R(n, k)$ & Lemma 3:** Strict inequality $0 < n + 1 < 2n + 3 < 4n - k + 3 = N/2$ gives $2n + 5$ distinct symmetric nonzero generators; covering intervals $[1, n+1]$, $[n+2, 2n+2]$, $\{2n+3\}$, $[2n+4, 3n+4]$, $[N/2 - (n+1), N/2 - 1]$, $\{N/2\}$ overlap since $3n - k + 2 \le 3n < 3n + 4 \le N/2 - 2$ for all $n \ge 6, 2 \le k \le n/2$. Exact diameter $2$, distance-sum $14n - 4k + 5$, balanced parity split with cross-parity step $1$. Airtight.
6. **Sign-split Hamming blow-up $\widetilde{\Gamma}_D(G, k)$, Lemma 4, and Corollary 5:**
   - Size $M^{D-1} N = (2(n+k)+2)^{D-1}(8n - 2k + 6) \le (3n + 2)^{D-1}(8n + 2) = \Theta(n^D)$, max degree $(2n + 5) + (D - 1)(M - 1)(N/2) = O(n^2)$, edge count $\Theta(n^{D+2})$ — polynomial construction time $O(n^{D+2})$ for every fixed constant $D \ge 3$.
   - Lemma 4 holds for **arbitrary** $F \subseteq \binom{L_{q_0}}{2} \setminus E(\Gamma)$: inter-layer edges preserve sign and change $Q$-coordinate along $E(Q)$, while intra-layer edges preserve $Q$-coordinate. For $q \neq q'$, at least one endpoint layer is $R(n, k)$, supplying the single cross-sign step. For $q = q' = q_0$, exiting $L_{q_0}$ costs $\ge 2$ inter-layer edges (matching $\le 2$ for same-sign pairs by Lemma 2(2)) and $\ge 2 + 1 = 3$ edges if flipping sign (matching $\mathrm{diam}(H^{\mathrm{even}}) = 3$), so intra-$L_{q_0}$ distances never shortcut through outside layers.
   - Corollary 5 exact diameter $D$, external sum $S_{\mathrm{ext}}$, $d^*$, and initial distance-sum profile verified airtight.
7. **Theorem 6 & Main Theorem:**
   - **Forward $(1) \implies (2)$:** $n + k$ distinct non-edges $F^*$ inside $L_{q_0}$ make $H^{\mathrm{even}} + F_0^*$ $(2n+5)$-regular of diameter $2$; Lemma 4 yields the exact identical DDR profile $(d_0, d_1, \dots, d_D)$ with $d_D = (M - 1)^{D-1}(N/2) > 0$ at every vertex (valid for $D = 3$ as well as all $D \ge 4$).
   - **Reverse $(3) \implies (1)$:** $|P_F| \le 2|F| \le 2(n+k) = M - 2 \implies$ each coordinate has $\le M - 1$ forbidden values (including $0$), yielding $q^* \neq q_0$ at Hamming distance $D - 1$ from every $q \in P_F$. Hence $d_\Gamma(w^*, p) \in \{D - 1, D\}$ for every endpoint $p$ of $F$, satisfying Lemma 1 and locking $d_{\Gamma + F}(v) = d^*$ everywhere. Step 3 confines $F$ to $\{q_0\} \times (\{z\} \cup X_0)$ since every vertex outside already has $d_\Gamma(v) = d^*$ and any incident added edge strictly drops $d_{\Gamma + F}(v) \le d^* - 1$. Step 4 applies Corollary 5(2) and exact counting inside $H^{\mathrm{even}}$ to force $|U| = 2k$, $|Y| = 2n - 2k$, $|F_0| = n + k$, $\deg_{F_0}(y) = 1$ for every $y \in Y$, and a perfect matching on $Y$ with no $U$–$Y$ edges in $F_0$. Step 5 shows every $y \in Y$ must have $d_{H^{\mathrm{even}} + F_0}(z, y) = 2$ through $U$ via an original edge of $G \uplus G'$, yielding $\min(|U \cap V(G)|, |U \cap V(G')|) \le k$. Airtight.

---

## 3. Computational Verification & Packaging Hygiene

### Target Script Execution

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/cabello-ejc536-dbea-diam-k/verify.py` (exit `0`, `5.37s` real):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'collections', 'itertools', 'pathlib']
SUITE1_OK checked_h_even_configs=14
SUITE2_OK checked_circulants=27
SUITE3_OK verified_blowups=5
SUITE4_OK shield_v=1350 petersen_4sets=4845 petersen_dom4=0 petersen_blowup_v=656
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_cabello.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u /tmp/audit_cabello.py` (exit `0`, `0.94s` real):

```text
EXT_AST_OK imports=['ast', 'collections', 'itertools', 'pathlib']
HYGIENE_OK entries=['PROOF.md', 'TARGET.md', 'notes', 'verify.py']
CLEANROOM_H_EVEN_OK cases=9 moebius8_4sets=1820
CLEANROOM_CIRCULANT_OK configs=44
CLEANROOM_BLOWUP_OK arb_f0_v=400 k33_k3_d3_v=432 m8_k3_d4_v=512
CLEANROOM_SHIELD_STEP3_OK v=1250 d_star=2681 touched_v_after=2523
CLEANROOM_ALL_PASSED
```

Independent checks performed beyond `verify.py`:
- External AST scan of `verify.py`: `0` forbidden imports, operations (`Div`, `FloorDiv`, `Pow`), float/complex constants, or dynamic-execution calls.
- Packaging hygiene scan of `TARGET.md`, `PROOF.md`, `verify.py`: exact bare YAML `status: candidate` and `owner: audit-1` preserved; `0` `__pycache__`; no `CONTESTED.md`; zero raw `.tex`/`.src`/unexpanded LaTeX/internal-pipeline/agent/gate/search leaks or absolute paths; complete `## Scope and Non-Claims` sections in both `TARGET.md` and `PROOF.md`.
- Clean-room rebuild of $H^{\mathrm{even}}(G, k)$ including extreme $k = n/2$ cases ($K_{3,3}$ at $k = 3$, Prism at $k = 3$, Möbius ladder $M_8$ at $k \in \{2, 3, 4\}$, $3 K_4$ and $C_6 \square K_2$ at $n = 12, k = 6$), plus exhaustive $M_8$ NO-instance check ($\binom{16}{4} = 1{,}820$ $4$-subsets of $M_8 \uplus M_8'$).
- Clean-room rebuild of $R(n, k)$ across all `44` pairs for even $n \in [6, 20]$ and $2 \le k \le n/2$ (full all-pairs BFS for $n \le 10$).
- Clean-room verification of Lemma 4 with an **arbitrary** non-matching intra-$L_{q_0}$ edge set touching $A, B, C, X_0, z$ ($400$ vertices, every pair checked), plus DDR forward checks at $k = n/2$ ($K_{3,3}, k = 3, D = 3$, $432$ vertices) and on $M_8$ ($k = 3, D = 4$, $512$ vertices).
- Clean-room verification of Lemma 1 (Shield Lemma) + Theorem 6 Step 3 with $3$ simultaneous multi-layer adversarial chords on $\widetilde{\Gamma}_3(K_{3,3}, 2)$ ($M = 5$, $1{,}250$ vertices): $w^*$ keeps every single distance and $d_{\Gamma+F}(w^*) = d^* = 2{,}681$, while the touched vertex in $W_0$ strictly drops to $2{,}523 < 2{,}681$.

---

## 4. Verdict

**`PASS`** — Primary-source statement/dates/license, mathematical proof, edge cases, polynomial-time bounds, pure-integer computational verification, and packaging hygiene are all verified clean with zero defects. Ready for independent Gate 3 novelty audit (excluding `watch-2`).
