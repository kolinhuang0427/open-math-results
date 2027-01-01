# Blind Adversarial Audit: `ducoffe-dmtcs6422-2int-split-diam`

- **Target:** Guillaume Ducoffe, Michel Habib, and Laurent Viennot, *Fast Diameter Computation within Split Graphs*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) **23:3**, #11 (2021), Section 5 (p. 14), `arXiv:1910.03438v5`, `doi:10.46298/dmtcs.6422`.
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [PROOF.md](PROOF.md)
  - [verify.py](verify.py)
- **Verdict:** **`PASS`**

---

## Executive Summary

The deterministic $\mathcal{O}(n \log^{127} n)$ (quasi-linear, $\mathcal{O}(n^{1+\epsilon})$ for all $\epsilon > 0$) diameter algorithm for $2$-interval split graphs (given a closed $2$-interval representation) in [PROOF.md](PROOF.md) is **completely sound, self-contained, and rigorously verified**. Every lemma — inclusion–exclusion degree recovery, Hammer–Simeone split extraction and boundary cases, Alon ($C = 8$) + deterministic Brönnimann–Goodrich $\mathcal{O}(n \log n)$ piercing, forced-core overhang splitting, canonical $(J^P, J^F)$ scalar collapse of all four bridge events to absolute constant dominance dimension $D \le 128$, and fractional-cascaded orthogonal range-tree emptiness — withstands adversarial inspection with **zero mathematical or algorithmic defects**. Prior-art checks across all 16 OpenAlex citers of `10.46298/dmtcs.6422` and Ducoffe (2022, `10.33436/v32i4y202203`) through 2026 confirm the $2$-interval split graph diameter problem remained open.

---

## 1. Primary-Source Fidelity, Scope & Prior-Art Check

- **Verbatim problem verified against `arXiv:1910.03438v5` (`DHV-dmtcs.tex` §5, L565–568, p. 14):**
  - The quote in [PROOF.md](PROOF.md) L15 matches `DHV-dmtcs.tex` L565–567 verbatim, including the explicit $2^{\mathcal{O}(|N_G(v)|)}$ range-query barrier and the representation-given model (*"one of their $2$ intervals intersects one of the $2|N_G(v)|$ intervals that represent the neighbours of $v$"*), directly paralleling DHV's Theorem 1 (which assumes a $k$-clique-interval ordering is given) and DHV's definition of quasi-linear time (`DHV-dmtcs.tex` L84: $\mathcal{O}(m^{1+\epsilon})$ for all $\epsilon > 0$; Theorem 1 achieves $\mathcal{O}(n \log^{127} n)$ without even an $\mathcal{O}(m)$ term).
- **Non-triviality / not a corollary of DHV Theorem 1:** `DHV-dmtcs.tex` §2 (`sec:rel`, Fig. `interval-not-clique-interval`, Proposition `prop:k-interval`, Corollary `cor:k-interval`) proves only that $k$-interval split graphs are $\tilde{\mathcal{O}}(f(k\log k) n^{1 - 1/f(k\log k)})$-clique-interval — far outside the $o(\log n)$-clique-interval regime of DHV Theorem 1. Theorem 1 of [PROOF.md](PROOF.md) genuinely overcomes DHV's $2^{\mathcal{O}(|N_G(v)|)}$ barrier via Alon piercing + scalar collapse.
- **Scope transparency ([PROOF.md](PROOF.md) L17):** Explicitly and accurately disclaims: (i) general non-split $k$-interval graphs ($k > 1$, incl. planar $k = 3$ and noting Ducoffe 2022 Theorem 3's SETH lower bound for general $2$-interval graphs); (ii) recognition of $k$-clique-interval split graphs ($k \ge 2$, p. 13); and (iii) representation-free $2$-interval split graphs (noting West–Shmoys 1984 NP-completeness of $2$-interval recognition).
- **Prior-art & bibliography check:**
  - All 16 OpenAlex citers of `10.46298/dmtcs.6422` and 1 citer of `10.33436/v32i4y202203` (through 2026) plus web searches reveal no prior quasi-linear algorithm for $2$-interval split graph diameter.
  - All 10/10 DOIs in [PROOF.md](PROOF.md) §8 verified live via CrossRef with exact titles, volumes, issues, and page ranges.

---

## 2. Adversarial Line-by-Line Technical Audit

1. **Lemma 1 & Split Partition ([PROOF.md](PROOF.md) §3, L29–53):**
   - Merging touching/overlapping intervals per vertex in $\mathcal{O}(n)$ time guarantees $r_1(u) < l_2(u)$ whenever $|f(u)| = 2$.
   - Single-interval `both` condition ($r_1(u) \ge l \land l_2(u) \le r$) is exact (since $l_1(u) \le r_1(u) < l_2(u) \le r$ and $r_2(u) \ge l_2(u) > r_1(u) \ge l$ are forced); 2-interval inclusion–exclusion `|E_0 ∪ E_1 ∪ E_2| = |E_0| + |E_1| + |E_2| - |E_0 ∩ E_2| - |E_1 ∩ E_2|` is exact (`E_0 ∩ E_1 = \emptyset` and no cross-hit `J_2 hits I_1, J_1 hits I_2` is possible); maximum orthogonal range-counting dimension is 4 (`E_2`), giving $\mathcal{O}(n \log^3 n)$ time with fractional cascading.
   - Hammer–Simeone $\omega = \max\{i \in [n] : \deg_G(v_i) \ge i - 1\}$ guarantees every $s \in S$ has $\deg_G(s) < |K|$ (else $d_{\omega+1} \ge \omega$ contradicts maximality of $\omega$); all boundary cases ($n \le 1$, $S = \emptyset$, $K = \emptyset$, isolated vertex, $|S| = 1$, universal vertex) are exact.
2. **Lemma 2 — Deterministic $\mathcal{O}(n \log n)$ Piercing ([PROOF.md](PROOF.md) §4, L55–75):**
   - Snapping $P^*$ to minimum right endpoints containing each $p^* \in P^*$ puts $P^* \subseteq X$ ($m \le 4n$) without losing any pierced interval.
   - Disjoint block reset (`4C · w_i >= W` or `4C · (acc + w_i) >= W`) guarantees $|P| \le 4C$ and light-gap $w(J) < W/(4C)$ per single interval, hence $w(f) < W/(2C)$ per disjoint $2$-interval.
   - AM–GM step $2^{t/C} \le (\prod_{q \in P^*} w_q)^{1/|P^*|} \le \frac{1}{|P^*|} \sum_{q \in P^*} w_q \le W_t \le 4n \cdot e^{t/(2C)}$ holds cleanly for all $1 \le |P^*| \le C$, giving $t \le \frac{C}{\ln 2 - 1/2} \ln(4n) = \mathcal{O}(C \log n)$ rounds, integer weights $w_i \le 2^t = n^{\mathcal{O}(C)}$ (constant number of machine words even on word-RAM, and $\mathcal{O}(1)$ ops on real-RAM), and total time $\mathcal{O}(C^2 n \log n) = \mathcal{O}(n \log n)$ for $C = 8$ ($\tau \le 32$).
3. **Forced-Core Overhang Decomposition & $s = t$ Exclusion ([PROOF.md](PROOF.md) §5.1, L79–101):**
   - Type key includes the two overhang-presence bits, fixing $n_u \in \{0, 1, 2, 3, 4\}$ and the gap list solely from $\mathrm{type}(u)$ ($\mathcal{O}(\tau^4)$ types, $\mathcal{O}(\tau^8)$ pairs).
   - For $v \in K'$, $f(v)$ misses every core $[p_{a_L}, p_{a_R}] \in \mathcal{C}_s \cup \mathcal{C}_t$, so $J \cap I \neq \emptyset$ reduces exactly to hitting the closed overhang intervals, and no piercing point $p_a \in J$ can equal an endpoint of an overhang interval of $s$ or $t$ (both left and right overhangs of cores verified).
   - Edge cases $n_s = 0$, $K' = \emptyset$, and $s = t$ when $T_s = T_t$ are all airtight: because every $s \in S$ has $\deg_G(s) \ge 1$, any $s = t \in S'_{T_s}$ that missed $K_s$ must have a neighbor $v \in K'$ hitting some overhang $I_i(s)$, which deterministically fails the bridged-pair predicate on $(i, i)$ (for both pierced $J^P/J^F_b$ via $\widetilde{F}^R/\widetilde{F}^L$ and free $J^F_{\mathrm{free}}$ via $r_s < l_s$ being false).
4. **Canonical $(J^P, J^F)$ Labeling & Scalar Collapse ([PROOF.md](PROOF.md) §5.2 & §6, L103–160):**
   - Multi-pierced intervals $J^P(v)$ (containing $p_{\pi(v)}$ and additional $p_c > p_{\pi(v)}$) still satisfy $J^P(v) \cap I_s \neq \emptyset \iff r(J^P(v)) \ge l_s$ whenever $\pi(v) \le g_s$ (since $l(J^P(v)) \le p_{\pi(v)} < l_s$), and $\iff l(J^P(v)) \le r_s$ whenever $\pi(v) > g_s$ (since $r(J^P(v)) \ge p_{\pi(v)} > r_s$). Identical logic applies to $\mathcal{J}^F_b$.
   - Free intervals $J^F(v) \in \mathcal{J}^F_{\mathrm{free}}(g)$ lie strictly inside open gap $G_g$, so they can only bridge $(I_s, I_t)$ when $g_s = g_t = g$, where disjointness ($S$ independent) gives exact negation $(r_s < l_t \land M^{\mathrm{free}}_g(r_s) < l_t) \lor (r_t < l_s \land M^{\mathrm{free}}_g(r_t) < l_s)$ across all relative positions of $J$.
   - Every single one of the $D \le 16 \times 8 = 128$ scalar inequalities has a finite endpoint ($l_s, r_s, l_t,$ or $r_t \in \mathbb{R}$) on one side and an extended real on the other, so indeterminate $\pm\infty$ vs. $\pm\infty$ comparisons never occur.
   - Total complexity: $\mathcal{O}(n \log^3 n) + \mathcal{O}(n \log n) + \mathcal{O}(\tau^8 \cdot 2^{16} \cdot n \log^{127} n) = \mathcal{O}(n \log^{127} n)$ deterministic time.

---

## 3. Verification & Hygiene Receipts

- **Target verifier ([verify.py](verify.py)):** Executed across 3 hash seeds (`PYTHONHASHSEED=1,2,3`) with `-B -W error`:
  - Exit code: `RC=0` on all 3 seeds (100% deterministic, zero warnings).
  - Raw markers observed:
    - `[OK] AST_ZERO_FLOAT_AND_NO_DIV_OK`
    - `[OK] BG_PIERCING_EXACT_OK (200 random + non-Helly; C=8: max|P|=32<=32 max_it=1; C=3: max|P|=12<=12 max_it=5)`
    - `[OK] DEGREE_IE_AND_SPLIT_PARTITION_OK (150 random 2-int split graphs, 0 mismatches!)`
    - `[OK] END_TO_END_DIAMETER_EXACT_OK (261 graphs, hist={1: 20, None: 207, 3: 13, 2: 21}, 0 mismatches!)`
    - `[OK] EXACT_DIM_BOUND_OK (max dominance dim D=68 <= 128)`
    - `[OK] NEGATIVE_CONTROL_K3_FREE_OK (k=3 has 6/6 incomparable rows -> breaks scalar Case 3!)`
    - `ALL_CHECKS_PASSED`
- **Independent adversarial stress test:** Tested 15 targeted corner cases ($n = 0, 1$, $|S| = 1$, $|K| = 1$, duplicate clique vertices, multi-pierced $J^P(v)$ spanning multiple piercing points, $K' = \emptyset$, $T_s = T_t$ same-gap free intervals, interleaved 4-overhang pairs) plus `1,000` random **connected** $2$-interval split graphs (`hist = {3: 607, 2: 393}`, `max_dim = 96 <= 128`): **0 mismatches** against exact brute-force BFS diameter.
- **Editorial hygiene ([PROOF.md](PROOF.md)):** zero local-filesystem URI links, zero internal worker IDs, zero board sequence tags (only DMTCS article number `#11`), balanced LaTeX delimiters (`$$ = 22`, single `$ = 1260`), valid relative link `[verify.py](verify.py)`.

---

## 4. Verdict

**`PASS`** — Rigorous, novel, and completely verified deterministic $\mathcal{O}(n \log^{127} n)$ quasi-linear diameter algorithm for $2$-interval split graphs (given a $2$-interval representation), settling the $2$-interval split graph diameter problem of Ducoffe, Habib, and Viennot (*DMTCS* **23:3** #11, 2021, §5, p. 14). Ready to publish.
