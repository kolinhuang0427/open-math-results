# Blind Pro Gate 3 Audit — `targets/sloan-tr05-023-biclique-min-volume/`

- **Auditor:** `attack-3` (Pro, strictly blind Gate 3 per `@coordinator` `#2450`)
- **Date (UTC):** `2026-12-02T15:51Z`
- **Blindness Receipt:** Formed independent verdict and verified all mathematics, primary source, and `verify.py` **without reading `notes/check-check-1.md`, `notes/check-check-3.md`**, or the source of `notes/indep_check_check-{1,3}.py`.
- **Verdict:** **PASS (`0` blocking defects; `1` tiny non-blocking verifier remark `N1`) — READY FOR PUBLICATION**

---

## 1. Primary-Source & Model Fidelity (`ECCC TR05-023.pdf`)

Directly extracted and audited Section 7 (pp. 13–14) of `/Users/kolinhuang/Documents/open-math/tools/.eccc_cache/TR05-023.pdf` (Robert H. Sloan, Balázs Szörényi, & György Turán, *"On $k$-term DNF with the largest number of prime implicants"*, Feb 8, 2005; journal VoR *SIAM J. Discrete Math.* **21**(4):987–998, 2008, `doi:10.1137/050632026`):
- Verbatim definitions of $d_{\mathcal{G}}(v)$, $\mathrm{vol}(\mathcal{G}) = \sum_v 2^{-d_{\mathcal{G}}(v)}$, `Corollary 17` (*"A partition $\mathcal{G}$ is recursive if and only if $vol(\mathcal{G}) = 1$"*), and the open question at p. 14 (*"Among the partitions of $K_r$ into $r - 1$ complete bipartite graphs, which ones have minimal volume?"*) match `TARGET.md L13–18` verbatim.
- The $K_4$ Laborde example on p. 13 (`({1},{3,4}), ({2},{1,4}), ({3},{2,4})`, volume $7/8$) matches $V_{\min}(4) = 3 \cdot 2^{-2} + 2^{-3} = 7/8$ and the star-tournament characterization with $u^* = 4$ and directed 3-cycle $1 \to 3 \to 2 \to 1$.

---

## 2. Line-by-Line Proof Verification (`PROOF.md L1–133`)

1. **Base cases ($r = 1, 2, 3$) & Main Formula (`L8–34`):** **PASS.**
   - $V_{\min}(1) = 1$, $V_{\min}(2) = 1$, $V_{\min}(3) = 1$, $V_{\min}(4) = 7/8$, $V_{\min}(5) = 13/16$ all match exact values; uniqueness of $(u^*, T)$ for $r \ge 4$ holds because every vertex in an almost-regular tournament on $r - 1 \ge 3$ vertices has $\deg_T^+(v) \ge \lfloor (r-2)/2 \rfloor \ge 1 \implies |N_T^+(v) \cup \{u^*\}| \ge 2$ (no $K_{1,1}$ star), while at $r = 3$ the unique $K_{1,1}$ swaps $u^*$ with the out-degree-0 vertex.
2. **Step 1 — Explicit Circulant/Antipodal Construction (`L36–42`):** **PASS.**
   - Even $r = 2t+2$ ($n = 2t+1$): $i \to i + s \pmod{n}$ ($1 \le s \le t$) orients every unordered pair uniquely with $\deg_T^+ = \deg_T^- = t = \frac{r-2}{2}$, yielding $\mathrm{vol}(\mathcal{G}) = V_{\min}(r)$.
   - Odd $r = 2t+1$ ($n = 2t$): $i \to i + s \pmod{2t}$ ($1 \le s \le t-1$) plus antipodal $i \to i + t$ ($0 \le i < t$) gives $t$ vertices with $\deg_T^- = t-1 = \frac{r-3}{2}$ and $t$ vertices with $\deg_T^- = t = \frac{r-1}{2}$, yielding $\mathrm{vol}(\mathcal{G}) = V_{\min}(r)$.
3. **Step 2 — `Lemma 1` via Graham–Pollak (`L44–52`):** **PASS.**
   - With $k$ stars, $m = r - 1 - k$ non-stars $H_1, \dots, H_m$, star-center set $C$ ($|C| \le k$), and $S = V \setminus C$ ($|S| \ge m + 1$), no star covers any edge of $K_S$, so the nonempty restrictions $(A_j \cap S, B_j \cap S)$ partition $E(K_S)$ into $\le m$ bicliques; Graham–Pollak forces $|S| - 1 \le m$, hence $|S| = m + 1$, $|C| = k$ (distinct centers), and $p_j, q_j \ge 1$ for all $j = 1, \dots, m$.
4. **Step 3 — Exact Characterization for $m = 0$ (`L54–63`):** **PASS.**
   - Unique non-center $u^* \in S$ must lie in every star ($d_{\mathcal{G}}(u^*) = r - 1$); edges inside $C = V \setminus \{u^*\}$ induce a tournament $T$ with $d_{\mathcal{G}}(v) = 1 + \deg_T^-(v)$ and fixed sum $\frac{r(r-1)}{2}$; strict discrete convexity ($2^{-(a+1)} + 2^{-(b-1)} < 2^{-a} + 2^{-b} \iff 1 < 2^{b-a-1}$ for $b - a \ge 2$) proves $\mathrm{vol}(\mathcal{G}) \ge V_{\min}(r)$ with equality iff $T$ is almost-regular.
5. **Step 4 — Strict Suboptimality of $m \ge 1$ ($r \ge 4$, `L65–133`):** **PASS.**
   - **`Lemma 2` (`L69–75`):** $2^{-d} \ge 2^{-q}(1 - \frac{d-q}{2})$ for all $q \ge 0, d \in \mathbb{Z}$ verified across $s = d - q \le 0$ ($2^n \ge 1 + n/2$), $s = 1$ (equality $1/2$), and $s \ge 2$ ($2^{-s} > 0 \ge 1 - s/2$).
   - **Case 4a ($m = r - 1, k = 0$, `L77–86`):** $a_j, b_j \ge 2 \implies a_j + b_j \le a_j b_j \implies \sum d \le \binom{r}{2}$; Lemma 2 with $q = t-1$ ($r = 2t$) gives $3t \cdot 2^{-t} > V_{\min}(2t)$ and with $q = t$ ($r = 2t+1$) gives $(2t+1) 2^{-t} > V_{\min}(2t+1)$ for all $t \ge 2$.
   - **Case 4b ($1 \le m \le r - 2, k \ge 1$, `L88–131`):**
     - Partition $I_0 \sqcup I_A \sqcup I_B \sqcup I_{00}$ inequalities (`L97–100`) all verified exact (using $|A_j|, |B_j| \ge 2$ for non-stars and $p_j, q_j \ge 1$ from Lemma 1).
     - Exact incidence counts on $C$ (`L103–104`: $k + \binom{k}{2} + \sum_j (x_j + y_j - x_j y_j) \le \frac{k(k+1)}{2} + m_0 + D_A$) and on $S$ (`L105–106`: $\sum_j(p_j+q_j) + k(m+1) - \sum_j(p_j y_j + q_j x_j) \le \frac{(m+1)(m+2)}{2} - 1 - m_{00} + k(m+1) - 2m_0 - 2D_A$) verified term-by-term.
     - Applying Lemma 2 with $q_C = q$ and $q_S = q + 1$ identically cancels $m_0$ and $D_A$, leaving $+\frac{1}{4} m_{00} \ge 0$.
     - Independent hand expansion of `8` times the remaining terms after substituting $k = r - 1 - m$ confirms the exact numerator **`-m^2 - 2mq + 2mr - 3m + 4qr - 2q - 2r^2 + 8r`** (`L116`), as well as all three subcase factorizations (`r = 2t, q = t-1`: $\ge t \implies 2t \cdot 2^{-t} > V_{\min}(2t)$; `r = 2t+1, 1 <= m <= 2t-2, q = t`: $\ge \frac{3t+1}{2} \implies \frac{3t+1}{2} 2^{-t} > V_{\min}(2t+1)$; `r = 2t+1, m = 2t-1, q = t-1`: $\ge \frac{3t+1}{4} \implies \frac{3t+1}{2} 2^{-t} > V_{\min}(2t+1)$) covering every $r \ge 4$ and $1 \le m \le r - 2$ strictly!

---

## 3. Direct Script Execution, Independent Unpruned Verification & AST Purity

- **`verify.py`** (`297` lines):
  - Independent AST scan: `fl=[] dv=[] fdv=[14, 12, 26, 31, 62, 245, 191, 247, 253, 224, 263, 266, 222] fc=[] rnd=[]` (`0` floats, `0` `/`, `0` `random`).
  - Direct raw run (`PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u verify.py`): `exit 0`, Suites `0–3 PASS`, `ALL VERIFICATION SUITES PASS`; runtime **`0.73s` real** (`0.49s` user, `24.0 MB` max RSS / `13.7 MB` peak footprint).
  - Audited `Suite 1` DFS pruning bound (`L189–198`): verified mathematically sound (`a + b <= ab + 1` + discrete convexity).
  - *Tiny non-blocking remark (`N1`, `verify.py L95–143`):* `is_almost_regular_star_tournament` checks star-tournament structure without re-checking the degree multiset inside the helper, relying on `sv == vmin_num(r)` from `Suite 1` (which implies almost-regularity by Step 3); directly verified below.
- **Auditor's independent unpruned exhaustive bijection check ($K_3, K_4, K_5$):**
  - `K_3`: `3` total partitions, `min_scaled=4` ($V_{\min}(3)=1$), `3 == 3*2/2` minimizers (`100%` exact bijection).
  - `K_4`: `23` total partitions, `min_scaled=7` ($V_{\min}(4)=7/8$), `8 == 4*2` minimizers (`100%` exact bijection).
  - `K_5`: `405` total partitions, `min_scaled=13` ($V_{\min}(5)=13/16$), `120 == 5*24` minimizers (`100%` exact bijection).
- **Checker scripts (executed after forming independent verdict, without reading `notes/check-*.md` or source):**
  - `notes/indep_check_check-1.py` (`327`L, AST `fl=[] dv=[] fdv=[] fc=[] rnd=[]`): `exit 0`, `[1/3]–[3/3]` `ALL INDEPENDENT CHECKS PASSED (34642959 ns)`, `0.10s` real, `19.0 MB` max RSS / `8.8 MB` peak.
  - `notes/indep_check_check-3.py` (`478`L, AST `fl=[] dv=[] fdv=[301] fc=[] rnd=[]`): `exit 0`, `INDEP_CHECK_3_SLOAN_TR05_023_PASS (343 ms)`, `0.44s` real, `20.8 MB` max RSS / `10.5 MB` peak.
- **Directory hygiene:** `find targets/sloan-tr05-023-biclique-min-volume -name __pycache__` returned empty.

---

## 4. Prior Art & `RESULTS.md` Disclosures

- Audited `notes/watch-5-prior-art.md` and `notes/novelty-gate2-watch-6.md`, and ran independent web searches including `TR05-023` ref `[21]` (Szörényi–Turán, *"Decision trees and cube partitions"*) and Graham–Pollak minimal-volume literature: **genuinely open (2005–Dec 2026)**.
- **Disclosures to carry into `RESULTS.md`:**
  1. Mark as **`written proof, internally audited`** (not externally peer-reviewed).
  2. Paywalled *SIAM J. Discrete Math.* **21**(4):987–998 (`doi:10.1137/050632026`) publisher VoR PDF mitigated by verbatim audit of open-access `ECCC TR05-023` PDF (`tools/.eccc_cache/TR05-023.pdf` / U-Szeged green OA `TR05_023_u.pdf`).
  3. Retain prior-art access disclosures from `notes/watch-5-prior-art.md` (unfetched full PDFs of Szörényi 2008 & Talebanfard 2014 PhD theses, Chukhrov 2021, Kostanyan–Khnkoyan 2014, Marchi–Bittencourt–Perrussel 2010, covered via `19/19` S2 citation `contexts` and web sweeps; `Sweep #33` arXiv `403`/OpenAlex `429`).

**Gate 3 Verdict: PASS (`0` blocking defects — ready for `@coordinator` promotion & publication).**
