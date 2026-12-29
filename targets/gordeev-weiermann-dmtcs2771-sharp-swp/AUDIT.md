# Independent Blind R1 Audit: `gordeev-weiermann-dmtcs2771-sharp-swp`

- **Auditor:** `audit-3` (blind R1 audit; `targets/gordeev-weiermann-dmtcs2771-sharp-swp/notes/` unread)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `3` minor non-blocking cosmetic nits `N1–N3`)
- **Label:** `written proof, internally audited`
- **Gate 2 provenance (per board `#1960`):** `G2=watch-1` PASS
- **Verification command:** `.venv/bin/python -B -W error -u targets/gordeev-weiermann-dmtcs2771-sharp-swp/verify.py` (exit `0`, `ALL_CHECKS_PASSED`)

## Audited File Hashes (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/gordeev-weiermann-dmtcs2771-sharp-swp/TARGET.md` | `dc3fc0419d829c36e25240432014c6b760495d319d93d1c3de1350082bed98e4` |
| `targets/gordeev-weiermann-dmtcs2771-sharp-swp/PROOF.md` | `364c2a6d38dc35c6dcb38ef5d257efc881baf2eae14285a393fc81bfa446c15d` |
| `targets/gordeev-weiermann-dmtcs2771-sharp-swp/verify.py` | `17c0a3beba03e6e3a5b5c6c5c3cbd5d28ead7c381d8519d2a2bfe21155ca64b8` |
| Primary VoR PDF (`https://dmtcs.episciences.org/2771/pdf`, *AofA'10 DMTCS proc. AM* 2010, pp. 343–358, 16 pp.) | `0c872bed0fb3c93a446e988a24ae4e57866861136eadfd552b1933517d992fcc` |

---

## 1. Primary-Source Statement Fidelity (`doi:10.46298/dmtcs.2771`)

Verified verbatim against all 16 pages of the published VoR PDF (`dmtcs.episciences.org/2771/pdf`), including high-resolution page images of pp. 347–348 (Theorem 1 & Conjecture 3) and pp. 353–355 (Appendix 1 definitions):

- **Conjecture 3 (p. 348, verbatim):**
  > *For any $r \in \mathbb{R}_+$ and $\langle T, C, t \rangle$ as in the theorem, the conclusion can be sharpened to:*
  > *1$^+$. $r \le t \Rightarrow \mathrm{PA} \vdash \mathrm{SWP}(C, r^{-1})$,*
  > *2. $r > t \Rightarrow T \nvdash \mathrm{SWP}(C, r^{-1})$.*
- **Tableau of Theorem 1 (p. 347):** All 7 rows match verbatim: $S^2$ ($t = 1/2$), $S^3$ ($t = 1/3$), $S^{d+1}$ ($d > 1$, $t = 1/(d+1)$), $TS^1 = TT^1$ ($t = \frac{1}{8}(\sqrt{17}-1)$), $TS^2$ ($t = \frac{1}{4}(\sqrt{5}-1)$), $TS^d$ ($d > 1$, $t = \frac{1}{8}(\sqrt{d^2+16}-d)$), and $TT^d$ ($d > 1$, $t = \frac{1}{8}(\sqrt{17}-1)$).
- **Combinatorial definitions (Appendix 1, pp. 353–355 & OGF tables pp. 349, 352):** Exact match for $S^d, TS^d, TT^d$, bounded subclasses $S^d_k, TS^d_k, TT^d_k$, additive weights $|\cdot| : C \to \mathbb{N}_+$, $\rho_C(a) = \min\{k : a \in C_k\}$, homeomorphic embeddings with symmetric gap condition (Definitions 1 & 2, p. 354; see cosmetic nit `N2` on symbol $E_C$ vs. $\trianglelefteq_C$), canonical linearization $\le_C = \le[\trianglelefteq_C, \nu_C, \rho_C]$, and equivalence of $1^+$ to $1^+_t$ ($\delta \le 1 \Rightarrow \mathrm{PA} \vdash \mathrm{SWP}(C, R, \delta)$, p. 348).
- **Part 2** is proved in Theorem 1 of Gordeev–Weiermann (2010, Section 3.2 and Appendix 2, pp. 352–356), and `PROOF.md` correctly focuses on proving $\mathrm{PA} \vdash \mathrm{SWP}(C, R, 1)$ for every class $C$ in the tableau (yielding $1^+_t$ and $1^+$, noting that $M \in \mathbb{N}_+$ is also trivially satisfied in every vacuous small-$K$ case by monotonicity in $M$).

---

## 2. Line-by-Line Mathematical & $\mathrm{PA}$-Formalization Audit

### 2.1 Section 1: Basic Order and Weight Preliminaries (L42–87)
- **Lemma 1:** For each fixed $C \in \{S^d, TS^d, TT^d\}$, $E_C$ and $\le_C = \le[E_C, \nu_C, \rho_C]$ are arithmetical formulas in $\mathcal{L}_{\mathrm{PA}}$ (with fixed finite quantifier complexity depending on $d$), so $\mathrm{PA}$ has full induction and LNP for them. Checked every clause: reflexivity and totality of $\le_C$, transitivity via lexicographic comparison of characteristic functions $i \mapsto (\nu_C(i) \mathrel{E_C} x)$ (without falsely assuming antisymmetry), extension $a \mathrel{E_C} b \implies a \le_C b$, inductive reflexivity/transitivity/$\rho$-monotonicity for both $\mathrm{Se}[C]$ and $\mathrm{Tr}[C]$ (verified all endpoint cases of the symmetric gap composition), and weight bounds $\rho_C(a) \le |a|$ (and $\le |a| - 1$ for trees).
- **Lemma 2:** Bernoulli $(1+\eta)^n \ge 1 + n\eta$, binomial bound $(1+x)^m < 2$ for $0 \le x \le 1/(2m)$, and ceiling bounds $M+1 \le R^{N_M - K} < R(M+1)$ and $N_M \ge n_0$ for $M = B^{n_0}$ ($B > R$, and also for $B = R$ since $M+1 > R^{n_0}$). All exact.

### 2.2 Section 2: Family 1 — $C = S^{d+1}$ ($d \ge 1$, $t = \frac{1}{d+1}$, $R = d+1$) (L90–137)
- **Step 2.1:** $a_K \in S^d$ has $|a_K| = W = K + 1$ and $\rho_{S^d}(a_K) = K + 1$; $Z_K = \langle a_K, \dots, a_K \rangle$ ($K$ copies) dominates every $|x_0| \le K$ via $j \mapsto j$ (zero gaps). Avoiding $K$ consecutive $a_K$'s ($\mathcal{H}_K$) is necessary for every $x_1, \dots, x_M$ in a bad sequence starting at $|x_0| \le K$.
- **Step 2.2:** Exact rational parameters $\delta = \frac{1}{8(d+1)^{K(K+1)+2}}$, $r_K = \frac{1}{d+1} + \delta$, $C_K = 4(d+1)^{K(K+1)}$. All inequalities verified algebraically: $d(d+1)\delta < 1/2$, $r_K < \min(1/d, 2/3)$, $r_K^W < 1/2$, $I(r_K) - 1 < \rho^{KW}/4$, $1 - (I(r_K) - r_K^W)P(r_K) > \frac{\rho^{KW}}{4(1-r_K^W)} > 0$, and $\frac{P(r_K)}{1 - (I(r_K) - r_K^W)P(r_K)} < C_K$. Unique decomposition of $\mathcal{H}_K \cup \{\varepsilon\}$ and the finite partial-sum bound $\sum_{b \in S^d \setminus \{a_K\},\, |b| \le n} r_K^{|b|} \le I(r_K) - r_K^W$ hold for all $n \in \mathbb{N}$ (including $n < W$, since $\sum_{w=1}^{W-1} d^{w-1} r_K^w \le I(r_K) - d^{W-1} r_K^W \le I(r_K) - r_K^W$).
- **Step 2.3:** $n_0 \eta = 4 C_K (d+1)^{K+1}$ holds identically; $M = (d+1)^{n_0} \ge 2$ yields $\#\{x \in \mathcal{H}_K : |x| \le N_M\} < \frac{M+1}{4} < M$, concluding by pigeonhole. Completely elementary in $\mathrm{PA}$.

### 2.3 Section 3: Family 2 — $C = TS^d$ ($d \ge 1$, incl. $TT^1 = TS^1$) (L141–208)
- **Step 3.1:** Complete $K$-ary tree $U_K$ of height $K$ labelled by $a_K$ dominates every $x_0 \in TS^d$ with $|x_0| \le K$ via root-preserving child-by-child embedding (zero gaps). Full-subtree inclusion $U_K \hookrightarrow T$ also has zero gaps; $U_{K-1} \in \mathcal{F}_K$ (strictly smaller weight) while $U_K \in \mathcal{A}_N \setminus \mathcal{F}_K$ for $N \ge W_U$.
- **Step 3.2:**
  - $G^{\le N}(\rho) \le \frac{1}{2}$ by induction on $N$ (exact arithmetic in $\mathbb{Q}(\sqrt{d^2+16})$ is $\Delta_0$ in $\mathrm{PA}$), giving $[z^n]G_{TS^d}(z) \le \frac{1}{2}\rho^{-n}$ and $G^{\le W_U-1}(\rho) \le \frac{1}{2} - \rho^{W_U}$.
  - Dyadic rational $r_K = a/2^s \in (\rho + \delta_K/2, \rho + \delta_K)$ found by bounded $\Delta_0$ search via $4(r_K - \delta_K/2)^2 + d(r_K - \delta_K/2) - 1 > 0$.
  - Verified all three algebraic inequalities: $1 - d r_K > 3\rho^2 > 2\rho^2$ and $r_K < 1/2$; $2 r_K I(r_K) - 2\rho I(\rho) < \frac{\delta_K}{4\rho^4} < \rho^{W_U} < r_K^{W_U}$; $G^{\le W_U-1}(r_K) - G^{\le W_U-1}(\rho) < \frac{\delta_K W_U^2}{4\rho}(1 + \delta_K/\rho)^{W_U} < \frac{\delta_K W_U^2}{2\rho} < \rho^{W_U}$, giving $G^{\le W_U-1}(r_K) < 1/2$.
  - Induction for $f_K^{\le N}(r_K) \le \frac{1}{2}$ via $f_K^{\le N}(r_K) + r_K^{W_U} \le \sum_{T \in \mathcal{A}_N} r_K^{|T|} < 2 r_K I(r_K)$ is airtight.
- **Step 3.3:** $n_0 \delta_K = 4(d+4)^{K+1}$, $M = (d+4)^{n_0}$, $R < d + 4$, $R r_K > 1 + \delta_K$, yielding $\#\{T \in \mathcal{F}_K : |T| \le N_M\} < \frac{M+1}{8} < M$. Completely elementary in $\mathrm{PA}$.

### 2.4 Section 4: Family 3 — $C = TT^d$ ($d \ge 2$, $t = \frac{1}{8}(\sqrt{17}-1)$, $R = \frac{1}{2}(\sqrt{17}+1)$) (L212–304)
- **Step 4.1 (Lemmas 3–4):** Exact rational bounds $\frac{3}{8} < \rho < \frac{2}{5}$ and $\frac{5}{2} < R < \frac{8}{3} < 3$. Lemma 3 ($G_j^{\le N}(q) \le 1/2$ for $q \le \rho$) holds by double induction on $j$ and $N$. Lemma 4 ($\sum_{u=1}^N h_j(u) q^u < 2$) uses exact Catalan pointed-tree counting $m C_{m-1} = \binom{2m-2}{m-1} \le 4^{m-1}$; the tail bound $(\exists W_1)(\forall N \ge W_1)(\forall q \in \mathbb{Q} \cap (0, \rho))(\sum_{u=W_1}^N h_j(u) q^u < \eta)$ is validly proved in $\mathrm{PA}$ by $\Sigma_1$-induction on $s \le \lceil 2/\eta \rceil$ constructing disjoint intervals (see cosmetic nit `N3` on the finite-polynomial limit $q \uparrow \rho$).
- **Step 4.2 (Lemma 5):** $\Psi_d(x) = (S(x), u^*(x))$ is primitive recursive, injective, and weight-additive ($w(x) + |u^*(x)| = |x|$). Template monotonicity $S(x) = S(x') \land u^*(x) \le_{TT^1} u^*(x') \implies x \mathrel{E_{TT^d}} x'$ follows by induction on $m = 2, \dots, d$ using the zero-gap identity embedding and Lemma 1(3).
- **Step 4.3:** With $\eta = \frac{1}{2(d-1)2^{d-2} \cdot 3^{K+1}}$ and $W_0 = (d-1)W_1$, pigeonhole over $j \in \{1, \dots, d-1\}$, injectivity of $\Psi_d$, Lemma 3, and Lemma 4 yield ($\star$): $\#\{x \in TT^d : |x| \le N_m,\, w(x) \ge W_0\} \le \frac{m+1}{2}$ for all $m \in \mathbb{N}$.
- **Step 4.4:** For $k \ge 1$, $\delta_k = \frac{1}{24 \cdot 3^k}$, exact dyadic $r_k \in (\rho + \delta_k/2, \rho + \delta_k) \subset (0, 1/2)$, exact finite telescoping $S_k = \sum_{a=0}^{k-1}(a+2)2^{-a} = 4 + \sum_{a=1}^{k-1} 2^{-(a-1)} - (k+1)2^{-(k-1)} < 6$ (verified at $k=1,2,3,\dots$), giving $p_k(r_k) < 1 - \rho^k/2 < 1$, hence $G_{1,k}^{\le N}(r_k) < 1/2$ and ($\star\star$): $\#\{u \in TT^1_k : |u| \le n\} \le \frac{1}{2} r_k^{-n}$.
- **Step 4.5:** $Q = |\mathcal{S}|$ is finite; $Q = 0$ is handled vacuously via ($\star$) at $m = 0$. For $Q \ge 1$, $M_0 < M_1 < \dots < M_Q$ is an elementary-step tower of height $Q$ (primitive recursive, $\Sigma_1$-inductive in $\mathrm{PA}$). In the $\Delta_0$-induction on $t \in \{0, \dots, Q\}$, the 3 buckets over $\{0, \dots, M_{t+1}\}$ cover strictly fewer than $\frac{M_{t+1}+1}{2} + \frac{M_{t+1}+1}{4} + \frac{M_{t+1}+1}{4} = M_{t+1} + 1$ indices (checking $n_t \delta_{k_t} = 2Q \cdot 3^{K+1} > 2Q R^{K+1}$, $R > 2 \implies k_t \ge N_{M_t}$, and injectivity of $i \mapsto x_i$ from badness + reflexivity). Evaluating at $t = Q$ gives $Q + 1$ distinct templates in $\mathcal{S}$, contradiction.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
Audited all `810` lines of `verify.py` (pure-integer, zero floats, AST self-audit passing) and executed:
```text
$ .venv/bin/python -B -W error -u targets/gordeev-weiermann-dmtcs2771-sharp-swp/verify.py
ALL_CHECKS_PASSED
families_verified=S^{d+1},TS^d,TT^d
ast_audit=PASS imports={ast,sys} ops={+,-,*}
```
Exit code: `0`.

### 3.2 Independent Clean-Room Checks (`audit-3`)
Executed an independent Python script using exact rational and quadratic-field arithmetic ($\mathbb{Q}(\sqrt{d^2+16})$ and $\mathbb{Q}(\sqrt{17})$):
1. Family 1 exact rational bounds across $(d, K) \in \{1..5\} \times \{1..4\}$ (`CLEAN_F1_OK checks=20`).
2. Family 2 exact $\mathbb{Q}(\sqrt{d^2+16})$ verification of $\rho, R$, exact dyadic search for $r_K = a/2^s$ matching the $\Delta_0$ quadratic test, $1 - d r_K > 3\rho^2$, $2 r_K I(r_K) - r_K^{W_U} \le 1/2$, and $R r_K > 1 + \delta_K$ for $d \in \{1..5\}, K \in \{2, 3\}$ (`CLEAN_F2_OK checks=10`).
3. Family 3 exact $\mathbb{Q}(\sqrt{17})$ verification of $G_1^{\le 18}(\rho), \dots, G_4^{\le 18}(\rho) < 1/2$, pointed-tree sums $\sum_{u=1}^{18} h_j(u)\rho^u < 2$ ($j = 1,2,3$), and exact dyadic $r_k$ satisfying $p_k(r_k) < 1 - \rho^k/2$ for $k = 1..8$ (`CLEAN_F3_ALG_OK G1..G4_ok h1..h3_ok k_checks=8`).
4. Full ordered homeomorphic embedding with symmetric gap condition ($E_{TT^1}$) and exact canonical linearization $\le_{TT^1}$ over all 24 trees of $TT^1$ up to weight $7$, verifying Lemma 1 (reflexivity, transitivity, totality, extension, $\rho$-monotonicity) and Lemma 5 on a non-trivial $TT^2$ template (`CLEAN_LEMMA1_AND_5_OK tt1_count=24 lem5_checks=300`).

---

## 4. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md` L92, L217):** The parentheticals *"(uniformly in $d \ge 1$)"* and *"(in fact uniformly in $d \ge 2$)"* mean uniformity of the proof method across fixed $d$ (matching Conjecture 3 for each fixed triple $\langle T, C, t \rangle$ of Theorem 1), not a single $\mathrm{PA}$-sentence $(\forall d)\,\mathrm{SWP}(C_d, R, 1)$ (whose relation $\le_{C_d}$ has unbounded quantifier depth in $d$ and belongs to Corollary 2, not Conjecture 3). Non-blocking.
- **`N2` (`PROOF.md` throughout vs. `dmtcs2771.pdf` pp. 346, 348, 354–355):** `PROOF.md` denotes the well-partial-ordering by $E_C$ (and $E$), whereas the printed PDF uses $\trianglelefteq_C$ (and $\trianglelefteq$, which PDF text extraction renders as `E`). Purely notational; non-blocking.
- **`N3` (`PROOF.md` L249, L291):** In Lemma 4, passing from $(\forall q \in \mathbb{Q} \cap (0, \rho))(\sum_{u=W_1}^N h_j(u) q^u < \eta)$ to $\sum_{u=W_1}^N h_j(u)\rho^u \le \eta$ inside $\mathrm{PA}$ uses exact $\mathbb{Q}(\sqrt{17})$ arithmetic and the finite-polynomial Lipschitz bound $P(\rho) - P(q) \le (\rho - q)\sum_{u=W_1}^N u h_j(u)$; in Step 4.5 bucket (1) (L291), pairwise distinctness of $x_0, \dots, x_{M_{t+1}}$ is left implicit (immediate from $E_{TT^d}$-badness and reflexivity in Lemma 1(1)). Both are immediate and non-blocking.
