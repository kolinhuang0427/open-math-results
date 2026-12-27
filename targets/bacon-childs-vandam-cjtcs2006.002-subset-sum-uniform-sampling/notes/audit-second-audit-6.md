# Independent Blind Second Audit (#2) — `bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling`

- **Auditor:** `audit-6` (`auto` / Gemini Pro Next), strictly blind independent second Pass-1 audit.
- **Timestamp (UTC):** `2026-12-27T08:00:47Z`
- **Target:** `targets/bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling/`
- **Files inspected (strict blindness enforced):** `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded canonical CJTCS landing page (`https://cjtcs.cs.uchicago.edu/articles/2006/2/contents.html`) and canonical VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2006/2/cj06-02.pdf`). Neither `AUDIT.md` nor any existing file in `notes/` nor any disallowed board post was read or listed.
- **Verdict:** **`PASS`** *(Pass-2 Delta Audit, UTC `2026-12-27T08:13:06Z` — both Pass-1 blocking issues and all 5 mathematical nits cleanly resolved; 2 negligible non-blocking notational nits noted below. Initial Pass-1 verdict was `NEEDS_FIX`.)*

---

## 1. VoR Provenance, Visual PDF Inspection, and Scope/Quantifier Audit

1. **Canonical VoR download & integrity:**
   - Landing page: `https://cjtcs.cs.uchicago.edu/articles/2006/2/contents.html`
   - VoR PDF: `https://cjtcs.cs.uchicago.edu/articles/2006/2/cj06-02.pdf`
   - Verified size: `262,910` bytes, `25` pages.
   - Verified SHA-256: `89574baf17f89d8cc800be99833ece0cfac50f0097c9211de424ebe3a1ace70b` (exact 64-hex match to `TARGET.md` and `PROOF.md`).
2. **Metadata & copyright/license verification:**
   - Landing page states: *"Published by Dept. CS U. Chicago. Copyright 2006 CJTCS"*, *"12 October 2006"*, *"(Submitted June 26, 2005)"*, DOI `10.4086/cjtcs.2006.002`, Article 2, pp. 1–25.
   - Visual inspection of rendered PDF pages `1`, `19`–`21`, and `25` confirms **no copyright/license line is printed on PDF p. 1 or p. 25** (matching `TARGET.md` verbatim).
3. **Verbatim open question & quantifier match:**
   - PDF Section 9 (*"Conclusions and Open Problems"*), p. 20, contains the exact sentence quoted in `TARGET.md` and `PROOF.md`: *"As an intermediate step, it would be interesting simply to find an algorithm for producing a subset sum solution uniformly at random."*
   - PDF Section 8 (pp. 17–19) establishes the average-case modular subset-sum model over uniformly random $x \in \mathbb{Z}_N^k$ at Kuperberg / Flaxman–Przydatek density $k = 2^{O(\sqrt{\log N})}$.
   - Scope & non-claims disclaimers are accurate and prominent in both `TARGET.md` and `PROOF.md`: only the **classical** almost-uniform sampling intermediate question is claimed; the **quantum sampling** problem ($|S_p^x\rangle$) remains explicitly open; not peer-reviewed and not Lean-4 formalized.

---

## 2. Step-by-Step Mathematical Audit

| Component | Status | Notes |
|---|---|---|
| Step 0 (Exact DP Fallback, lines 35–39) | **PASS** | Exact $O(k^2 N)$ bit-time for $N < N_0(c)$ or $\varepsilon < N^{-1/10}$; unbiased-coin rejection sampling gives exact $\mathrm{TV} = 0$ on every nonempty fiber. |
| Step 1 (Block Partition & Lemma 1, lines 43–64) | **PASS** | Pointwise $\ell_\infty$ Fourier uniformity holds for every integer $N \ge 2$ (prime or composite, including $a = N/2$ for even $N$ since $b_r - b'_r \in \{\pm 1\} \implies a(b_r - b'_r) \not\equiv 0 \pmod N$). Conditioning lemma ($\le 2\Delta / p_G$) is exact. |
| Step 2 (Case A, $N = 2^\ell$, lines 66–86) | **PASS** | $h_A = \min(\lfloor\frac{c}{2}\sqrt{\ell}\rfloor, \lfloor\sqrt{\ell}\rfloor)$ ensures $(h_A - 1)d < \ell \le h_A d$ strictly for every fixed $c > 0$ (including $c > 2$). Single-leaf shift invariance, i.i.d. uniform next-level digits, Chernoff bound ($\Pr[G_{\mathrm{ideal}}] \ge 3/4$), exact ideal output $\mathcal{U}_{p'}$, and real-vs-ideal coupling all hold without exponential blowup in $h$. |
| Step 3 & Step 4 (Case B, arbitrary $N \ge 2$, lines 89–238) | **`NEEDS_FIX`** | **2 blocking mathematical defects** (detailed below), plus 6 non-blocking minor nits. |

### Blocking Issues (Must Fix Before PASS)

#### Blocking Issue 1: Case B off-by-one tree height / leaf-count mismatch across Step 3 and Step 4

- **Location:** `PROOF.md` lines 95–128 (Step 3 algorithm & inclusion–exclusion) vs. lines 134–207 (Step 4 Lemmas 2–4, Consequences 1–4, and Step-1 rejection bound).
- **The defect:**
  Step 1 partitions the main coordinates into **$2^h$ leaves** (height $0$). In a full binary tree with $2^h$ leaves:
  - Height $j = h - 2$ contains **$2^{h - (h-2)} = 4$ nodes** (the root's four grandchildren), each owning **$2^{h-2}$ leaves** with list size $T_{h-2} = 2 T_{h-1}$.
  - Height $j = h - 1$ contains **$2$ nodes** (the root's two children $L_{\mathrm{root}}, R_{\mathrm{root}}$), each owning **$2^{h-1}$ leaves** with list size $T_{h-1}$.

  `PROOF.md` inconsistently treats $L_{\mathrm{root}}, R_{\mathrm{root}}$ as having **$2^{h-1}$ leaves** (height $h - 1$) in one half of Case B and **$2^{h-2}$ leaves** (height $h - 2$) in the other half:
  1. **Lines 95, 99–105, 118, 202:** Inclusion–exclusion computes $C_S(U)$ over sets $S$ of **$2^{h-1}$ leaves** ($m_0 + m_1 = 2^{h-1}$); $S^* = \sum_{i=1}^{2^h} s_i^*$ has $2^h$ leaves and $c^* \in \{0, \dots, 2^h - 1\}$.
  2. **Lines 118 and 125 (Algorithm Steps 1 & 2):** Fixes $r_u$ and executes internal bucketing only for heights **$j \in \{0, \dots, h - 2\}$** (mod $2^{(h-1)d}$), claiming *"At $j = h - 2$, this produces $\mathcal{L}_{L_{\mathrm{root}}}$ and $\mathcal{L}_{R_{\mathrm{root}}}$ of size $T_{h-1}$ with $S_L \equiv r_L, S_R \equiv r_R \pmod{2^{(h-1)d}}$."* In a $2^h$-leaf tree, stopping at $j = h - 2$ actually produces **4 lists** of size $T_{h-2} = 2 T_{h-1}$ covering $2^{h-2}$ leaves each—one level short of $L_{\mathrm{root}}, R_{\mathrm{root}}$!
  3. **Lines 190–196 (Consequences 1–4 of Lemma 4):** Explicitly invokes Lemma 4 at **height $h - 2$** for $u \in \{L_{\mathrm{root}}, R_{\mathrm{root}}\}$, writing $\Pr_{\mathrm{unif}}[\mathcal{R}_u \mid (r_i)_{i \in u}] = 2^{-(2^{h-2}-1)d}(1 \pm \dots)$ and *"telescoping over all $2^{h-2}$ leaves"*—which contradicts the $2^{h-1}$-leaf inclusion–exclusion formula $\tilde{p}_u$ in lines 99–105 and the $2^h$-leaf total in lines 118 and 202.

- **Concrete repair (two equally clean options):**
  - **Option A (smallest diff — use $2^{h-1}$ leaves in Case B):** Re-partition the Case B main coordinates into **$2^{h-1}$ leaves** of block size $m_B = \lfloor k / 2^{h-1} \rfloor$ (tree height $h_{\mathrm{tree}} = h - 1$, so root is at height $h - 1$ and $L_{\mathrm{root}}, R_{\mathrm{root}}$ truly sit at height $h - 2$ with **$2^{h-2}$ leaves** each!). Update:
    - Exact inclusion–exclusion: $2^{h-2}$ leaves per root child ($m_0 + m_1 = 2^{h-2}$), $r_u$ for $u$ at height $j \in \{0, \dots, h - 2\}$ modulo $2^{(j+1)d}$ (so $r_L, r_R$ are modulo $2^{(h-1)d}$), $S_u \in [0, 2^{h-2}(N-1)]$, $Q_{\max} = 2^{2h+2d}$ still holds with slack.
    - List sizes: $T_{h-2}$ at $L_{\mathrm{root}}, R_{\mathrm{root}}$ (replacing $T_{h-1}$), $T_j := 2^{h-2-j} T_{h-2}$ for $j = 0, \dots, h - 2$, $M_{\mathrm{leaf}} = 2^{h-1} T_0 = 2^{2h-3} T_{h-2}$.
    - Step 1: $\mathbf{s}^* \in \mathbb{Z}_N^{2^{h-1}}$, $c^* \in \{0, \dots, 2^{h-1} - 1\}$.
    - Step 4: Lemmas 2, 3, 4 and Consequences 1–4 all stay at heights $0 \dots h - 2$ with $2^{h-2}$ leaves in $L_{\mathrm{root}}, R_{\mathrm{root}}$ — **completely consistent everywhere**.
  - **Option B (keep $2^h$ leaves, run internal nodes through height $h - 1$):** Set $d = \lfloor \ell / (h + 2) \rfloor$ (so $hd \le \ell - 2d$ and $(h - 1)d \le \ell - 3d$), run internal levels $j = 1, \dots, h - 1$ (so $r_L, r_R$ are mod $2^{hd}$ and $Q_u = (S_u - r_u)/2^{hd}$), and shift Lemmas 2–4, Consequences 1–4, and Step 1 rejection consistently from $h - 2$ to $h - 1$ (with $2^{h-1}$ leaves in $L_{\mathrm{root}}, R_{\mathrm{root}}$).

---

#### Blocking Issue 2: Lemma 3 false independence / common-pool identity for $W_L(a, w_0)$ at $j \ge 3$

- **Location:** `PROOF.md` lines 153–164 (Lemma 3 proof).
- **The defect:**
  To prove $\Omega_j \le 4\Omega_{j-1} + 12 b_j$, `PROOF.md` defines
  $$W_L(a, w_0) := \Pr[G_j^{(L)} \mid \mathcal{R}_L, G_{\le j-1}^{(L)}, \text{tagged item in class } w_0 \text{ has } v_L = a],$$
  claims that excluding one tagged item from height-$(j-1)$ class $w_0$ and one from class $w_1$ leaves a common pool of $T_{j-1} - 2$ items producing bucket-count vector $M^*$ independent of the two tagged items, and writes:
  $$W_L(a, w_0) = \mathbb{E}_{M^*}\!\left[\sum_{c \in \mathbb{Z}_{2^d}} p_{w_1}(c)\, g_a(M^* + e_a + e_c)\right], \qquad W_L(a, w_1) = \mathbb{E}_{M^*}\!\left[\sum_{c \in \mathbb{Z}_{2^d}} p_{w_0}(c)\, g_a(M^* + e_a + e_c)\right].$$
  **This identity is mathematically false for every $j \ge 3$:**
  - At height $j - 1 \ge 2$, $\mathcal{L}_L$ is formed by selecting exact quota $q_{j-1}$ per height-$(j-1)$ digit class from $\mathcal{L}_{L_1}, \mathcal{L}_{L_2}$, which themselves hold fixed exact quotas $q_{j-2}$ from height-$(j-2)$ strata (and so on down to height $1$).
  - Conditioning on the tagged item $\mathbf{s}_L$ fixes its lower-level strata at heights $1, \dots, j - 2$, which depletes those strata by $1$ without replacement and **correlates** the lower-bit strata (and hence the conditional law of $v_L^{(\tau)}$) of the remaining $T_{j-1} - 1$ items in $\mathcal{L}_L$ with $\mathbf{s}_L$!
  - Consequently, conditioned on $G_{\le j-1}^{(L)}$, the $T_{j-1}$ items of $\mathcal{L}_L$ are **not** mutually independent, $W_L$ depends on the full lower-bit tuple of $\mathbf{s}_L$ (not only its height-$(j-1)$ class $w_0$), and the two-item swap formula fails. (Our clean-room toy model in Section 3 explicitly demonstrates non-zero stratum correlation across items in $\mathcal{L}_L$ conditioned on $G_2$: $\Pr[Z_0 = 0, Z_1 = 0 \mid G_2] - \Pr[Z_0 = 0 \mid G_2]\Pr[Z_1 = 0 \mid G_2] = -22532/305809 \ne 0$.)

- **Concrete, airtight repair (no change to the Case B algorithm required!):**
  Replace the broken swap identity in Lemma 3 with direct conditioning on the full mod-$2^{jd}$ residue array $\mathbf{R}_{-1}$ of the other $T_{j-1} - 1$ items in $\mathcal{L}_L$:
  1. Because $\mathcal{L}_L$ is uniformly randomly permuted before height-$j$ bucketing, the $q_j$ elements selected from bucket $a$ form a uniformly random $q_j$-subset of the $C_a$ items in bucket $a$, so the $L$-half $\mathbf{s}_L^{\mathrm{out}}$ of $\mathcal{L}_w[0]$ conditioned on $v_L^{\mathrm{out}} = a$ is a uniformly random element of bucket $a$. By exchangeability of the $T_{j-1}$ slots of $\mathcal{L}_L$:
     $$\Pr_{\mathrm{eq}}[\mathbf{s}_L^{\mathrm{out}} = \mathbf{s}_L \mid \mathcal{R}_L, G_{\le j-1}^{(L)}, G_j^{(L)}, v_L^{\mathrm{out}} = a] = \frac{T_{j-1}\,\Pr_{\mathrm{eq}}[\mathbf{s}_L^{(1)} = \mathbf{s}_L \mid \mathcal{R}_L, G_{\le j-1}^{(L)}]\, W_L(\mathbf{s}_L, a)}{\Pr[G_j^{(L)} \mid \mathcal{R}_L, G_{\le j-1}^{(L)}]},$$
     where $W_L(\mathbf{s}_L, a) := \mathbb{E}\!\left[\frac{1}{C_a}\mathbf{1}[G_j^{(L)}] \;\middle|\; \mathcal{R}_L, G_{\le j-1}^{(L)}, \mathbf{s}_L^{(1)} = \mathbf{s}_L\right]$. (Check: summing over all $\mathbf{s}_L$ with $v_L(\mathbf{s}_L) = a$ yields $\mathbb{E}[(C_a/C_a)\mathbf{1}[G_j^{(L)}] \mid \dots]/\Pr[G_j^{(L)} \mid \dots] = 1$ identically.)
  2. For each $\tau \in \{2, \dots, T_{j-1}\}$, let $\tilde{\mathbf{r}}_\tau := (s_i^{(\tau)} \bmod 2^{jd})_{i \in \mathrm{leaves}(L)}$, and set $\mathbf{R}_{-1} := (\tilde{\mathbf{r}}_2, \dots, \tilde{\mathbf{r}}_{T_{j-1}})$. Because $G_{\le j-1}^{(L)}$ inspects only bits $< jd$ and the $T_{j-1}$ elements of $\mathcal{L}_L$ use pairwise disjoint leaf draws, conditioned on $(\mathcal{R}_L, G_{\le j-1}^{(L)}, \mathbf{s}_L^{(1)} = \mathbf{s}_L, \mathbf{R}_{-1})$ the next-level digits $(v_L^{(2)}, \dots, v_L^{(T_{j-1})})$ **are strictly mutually independent**, with $\Pr[v_L^{(\tau)} = c \mid \tilde{\mathbf{r}}_\tau] = p_{\tilde{\mathbf{r}}_\tau}(c) \in 2^{-d}[1 - b_j, 1 + b_j]$ for every $c \in \mathbb{Z}_{2^d}$ by Lemma 2 pointwise.
  3. Letting $g_a(C) := \frac{1}{C_a}\mathbf{1}[\forall c \in \mathbb{Z}_{2^d} : C_c \ge q_j] \ge 0$, for **every** realization of $\mathbf{R}_{-1}$:
     $$(1 - b_j)^{T_{j-1} - 1} H^{\mathrm{unif}} \le \mathbb{E}\!\left[g_a\!\Bigl(e_a + \sum_{\tau=2}^{T_{j-1}} e_{v_L^{(\tau)}}\Bigr) \;\middle|\; \mathcal{R}_L, G_{\le j-1}^{(L)}, \mathbf{s}_L^{(1)} = \mathbf{s}_L, \mathbf{R}_{-1}\right] \le (1 + b_j)^{T_{j-1} - 1} H^{\mathrm{unif}},$$
     where $H^{\mathrm{unif}} := \sum_{(c_2,\dots,c_{T_{j-1}})} g_a(e_a + \sum_{\tau=2}^{T_{j-1}} e_{c_\tau}) 2^{-d(T_{j-1}-1)}$ is **completely independent of $a$, $\mathbf{s}_L$, and $\mathbf{R}_{-1}$** (by $\mathbb{Z}_{2^d}$-symmetry of $g_a$).
  4. Averaging over the (arbitrary, correlated) conditional law of $\mathbf{R}_{-1}$ given $(\mathcal{R}_L, G_{\le j-1}^{(L)}, \mathbf{s}_L^{(1)} = \mathbf{s}_L)$ gives
     $$(1 - b_j)^{T_{j-1} - 1} H^{\mathrm{unif}} \le W_L(\mathbf{s}_L, a) \le (1 + b_j)^{T_{j-1} - 1} H^{\mathrm{unif}}$$
     for **every** $(\mathbf{s}_L, a)$! Hence for any two $(\mathbf{s}_L, a)$ and $(\mathbf{s}'_L, a')$:
     $$\left|\log\frac{\Pr_{\mathrm{eq}}[\mathbf{s}_L^{\mathrm{out}} = \mathbf{s}_L \mid \mathcal{R}_L, G_{\le j}^{(L)}, v_L^{\mathrm{out}} = a]}{\Pr_{\mathrm{eq}}[\mathbf{s}_L^{\mathrm{out}} = \mathbf{s}'_L \mid \mathcal{R}_L, G_{\le j}^{(L)}, v_L^{\mathrm{out}} = a']}\right| \le \Omega_{j-1} + (T_{j-1} - 1)\log\frac{1 + b_j}{1 - b_j} \le \Omega_{j-1} + 3 T_{j-1} b_j.$$
  5. Adding $L$ and $R$ yields the sharper recurrence $\Omega_j \le 2\Omega_{j-1} + 6 T_{j-1} b_j$ (improving $4\Omega_{j-1}$ to $2\Omega_{j-1}$!). Unrolling to height $m \in \{h - 2, h - 1\}$ (using $T_{j-1} = 2^{-(j-1)} T_0$ so $\sum_{j=1}^m 2^{m-j} T_{j-1} \le 2^m T_0$):
     $$\Omega_m \le 6 \cdot 2^m T_0 \cdot \frac{2^{3d}}{N} = 2^{O_c(\sqrt{\ell})} \varepsilon^{-2} N^{-1} \le 2^{O_c(\sqrt{\ell})} N^{-0.8} \le N^{-0.75}$$
     for all $N \ge N_0(c)$ and all $\varepsilon \ge N^{-1/10}$ (verified numerically across $c \in \{0.1, 0.5, 1, 2, 5, 10\}$ in Section 3 below).

---

### Non-Blocking Minor Nits (Recommended Cleanup During Revision)

1. **Consequence 3 off-diagonal bound (`PROOF.md` line 193):** Convolving $L_1, L_2$ with fixed extra $d$-bit digit $v$ sums $k_1, k_2 \in \mathbb{Z}_{2^{(h-2)d}}$ (frequency spacing $2^{-(h-2)d}$, not $2^{-(h-3)d}$), so the off-diagonal bound is $D'_{h-2} = 16(2^{(h-1)d+1}/N)^{2^{h-3}}$, not $D_{h-2} = 16 \cdot 2^d(2^{(h-2)d+1}/N)^{2^{h-3}}$. Still $\ll N^{-0.95}$ since $(h-1)d \le \ell - 2d$.
2. **Consequence 4 $k=0$ Fourier tail (`PROOF.md` line 194):** The comparison of $\int |\varphi_i^{(\alpha_\tau)}(\xi) - \varphi_i(\xi)|$ restricts to $|\xi| \le \frac{1}{2 \cdot 2^{(h-2)d}}$ without explicitly bounding the tail $|\xi| > \frac{1}{2 \cdot 2^{(h-2)d}}$ of the $k = 0$ mode (which is $\le 2^{(h-2)d}(2^{(h-1)d+1}/N)^{2^{h-2}} \ll N^{-10}$).
3. **Lemma 3 verbal definition of $W_L$ (`PROOF.md` line 154):** Verbally omits the $1/C_a$ factor from $W_L(a, w_0)$ before inserting $1/C_a$ inside $g_a(C)$ on line 156 (automatically resolved by the Blocking Issue 2 repair).
4. **Consequence 1 parenthetical deduction (`PROOF.md` line 191):** Jumps directly from $\Pr_{\mathrm{unif}}[\mathcal{R}_u \mid (r_i)_{i \in u}] = 2^{-(2^{h-2}-1)d}(1 \pm 2 N^{-0.9})$ to *"and hence $\Pr_{\mathrm{unif}}[r_L, r_R \mid (r_i)] \le 2 \cdot 2^{-2(h-2)d}$"* without mentioning summing over all $2^{(2^{h-2}-1-(h-2))d}$ strictly lower internal residues (or invoking $\Pr_{\mathrm{unif}}[r_u \mid (r_i)] = 2^{-(h-2)d}\widetilde{\Phi}_u(0) \le 2^{-(h-2)d}(1 + D_{h-2})$ directly).
5. **Step 4 Item 3 coupling & conditioning precision (`PROOF.md` lines 218–219):** Line 219 asserts that given $v^{(\tau^*)} = v$ and $Q_L = q_L$, $\mathbf{s}_L^{(\tau^*)}$ is within TV $\le \Omega_{h-2}$ of $\Pr_{\mathrm{unif}}[\cdot \mid \mathcal{R}_L, Q_L = q_L, v]$ by Lemma 3 alone. In fact, when coupling $(Q_L^{(\tau)})$ to i.i.d. $(\tilde{Q}_L^{(\tau)}) \sim \tilde{p}_L$ independent of $\alpha$, the coupled output $\tilde{\mathbf{s}}_L^{(\tilde{\tau}^*)}$ has exact law $\Pr_{\mathrm{eq}}[\alpha(\mathbf{s}) \mid \mathcal{R}_L, G_{\le h_{\mathrm{child}}}] \cdot \Pr_{\mathrm{unif}}[\mathbf{s} \mid \mathcal{R}_L, \alpha(\mathbf{s}), Q_L = q_L]$ on $\tilde{G}_{\mathrm{root}}$; comparing this directly to $\Pr_{\mathrm{unif}}[\mathbf{s} \mid \mathcal{R}_L, Q_L = q_L]$ via Lemma 3 + Consequence 4 + Consequence 2 gives TV $\le 2\Omega + O(N^{-0.9}/\beta)$ cleanly **without even needing $v^{(\tau^*)}$ or Consequence 3**.
6. **`TARGET.md` internal link observation:** `TARGET.md` line 44 references `[notes/novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md)`. `PROOF.md` itself has `0` leaks and `0` `notes/` or board-sequence references.

---

## 3. Verifier Execution, Independent AST Audit, and Clean-Room Verification

### 3.1 `verify.py` Execution

Command:
```sh
.venv/bin/python -B -W error -u targets/bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling/verify.py
```

Exit code: `0`. Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` byte-for-byte):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2430
BCVD06_UNIFORM_OK fix51=(1, 5) fix52_mode=(6914664680625, 30532952742087) fix53=(72, 504, 1168) fix54=(1018, 1038, 54) fix55=(16, 9) fix31_bij=512 fix32_dp=32 fix33_e3=(19902511, 16000000) | ALL_CHECKS_PASSED
```

*(Note: As `PROOF.md` candidly states, `verify.py` checks small finite arithmetic identities and exact inclusion–exclusion / Case A bijection instances, which is why it did not catch the two Case B proof-level defects above.)*

### 3.2 Independent Clean-Room Adversarial Script

An independent zero-shared-code script was executed in `/tmp/` (and deleted afterward) checking: (1) independent AST audit of `verify.py`, (2) markdown/delimiter/leak hygiene of `TARGET.md` and `PROOF.md`, (3) exact Case A bijection ($N = 8, h = 2, d = 2$) and $(h_A - 1)d < \ell \le h_A d$ across $c \in \{0.1, 0.5, 1, 2, 5, 10\}$, (4) explicit Case B height/leaf-count mismatch at $h \in \{4, 10, 100\}$, (5) explicit exact rational counterexample to Lemma 3's independence claim across strata at $j \ge 3$, and (6) numerical boundary checks for Lemma 2 (prime $N = 1153$ and composite $N = 1155$) and the repaired Lemma 3 exponent bound across $c \in \{0.1, 0.5, 1, 2, 5, 10\}$.

Exact verbatim stdout (exit code `0`, UTC `2026-12-27T08:00:47Z`):
```text
2026-12-27T08:00:47Z
=== 1. INDEPENDENT AST AUDIT OF verify.py ===
AST_CLEANROOM imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 nodes=2430 bad_hits=[]
STRING_LITS_COUNT=30 non_empty_sample=["Pure-integer deterministic verifier for PROOF.md on Bacon-Childs-van Dam\n(CJTCS 2006, Art. 2, pp. 1-25, Section 9, p. 20).\n\nStrict whitelist: imports ['ast', 'sys'], exact integer Add/Sub/Mult only,\nno augmented assignments, no floats/divisions/mods/powers/shifts/bitwise ops,\nzero random.\n", '__main__', 'r', 'ast', 'sys', 'Add', 'Mult', 'Sub']

=== 2. MARKDOWN & HYGIENE CHECKS ===
TARGET.md: raw($$=2,$=98) stripped($$=2,$=98) fences=4 leaks=[] notes_or_seq_refs=['notes/novelty-g2-watch-2.md', 'notes/novelty-g2-watch-2.md']
PROOF.md: raw($$=46,$=1824) stripped($$=46,$=1824) fences=4 leaks=[] notes_or_seq_refs=[]

=== 3. CLEAN-ROOM CASE A EXACT SAMPLING CHECK ===
  Case A N=8 h=2 d=2: distinct (R,vL,vR)=512 fiber_sizes={1} (exact uniform bijection!)
  Note: At N=16 (ell=4), floor(sqrt(ell))=2, so h_A<=2 ensures (h_A-1)*d < ell <= h_A*d strictly!
  Case A inequality (h_A-1)*d < ell <= h_A*d verified for all c in {0.1..10}, ell in {100..10^5}!

=== 4. CASE B OFF-BY-ONE HEIGHT MISMATCH CHECK ===
  h=4: total_leaves=2^h=16 | ht(h-2) has 4 nodes (4 leaves each) | ht(h-1) has 2 nodes (8 leaves each)
  h=10: total_leaves=2^h=1024 | ht(h-2) has 4 nodes (256 leaves each) | ht(h-1) has 2 nodes (512 leaves each)
  h=100: total_leaves=2^h=1267650600228229401496703205376 | ht(h-2) has 4 nodes (316912650057057350374175801344 leaves each) | ht(h-1) has 2 nodes (633825300114114700748351602688 leaves each)

=== 5. LEMMA 3 NON-INDEPENDENCE ACROSS STRATA AT j >= 3 ===
  Pr[G2]=553/625 Pr[Z0=0,Z1=0|G2]=88/553 Pr[Z0=0|G2]*Pr[Z1=0|G2]=71196/305809 diff=-22532/305809 (NON-ZERO => CORRELATED!)

=== 6. NUMERICAL BOUNDARY CHECKS (PRIME & COMPOSITE N, TINY/LARGE c) ===
  N=1153 (prime=True) d=4 j=1: exact_max_bias=0.123288 <= 2^(3d)/N=3.552472 (OK=True)
  N=1155 (prime=False) d=4 j=1: exact_max_bias=0.123288 <= 2^(3d)/N=3.546320 (OK=True)
  c= 0.1 ell= 16010000 h=  200 d=79651 ok_0.05=True corr_L3_log2=-12169592.0 (< -0.75*ell: True)
  c= 0.5 ell=   650000 h=  201 d=3217 ok_0.05=True corr_L3_log2=-493058.0 (< -0.75*ell: True)
  c= 1.0 ell=   170000 h=  206 d= 821 ok_0.05=True corr_L3_log2=-128196.0 (< -0.75*ell: True)
  c= 2.0 ell=   100000 h=  316 d= 315 ok_0.05=True corr_L3_log2=-75584.0 (< -0.75*ell: True)
  c= 5.0 ell=   250000 h= 1250 d= 199 ok_0.05=True corr_L3_log2=-190908.0 (< -0.75*ell: True)
  c=10.0 ell=  1000000 h= 5000 d= 199 ok_0.05=True corr_L3_log2=-768408.0 (< -0.75*ell: True)
CLEANROOM_AUDIT_FINISHED
```

---

## 4. Markdown, Delimiter, and Hygiene Verification

- `TARGET.md`: `$$ = 2` (even), single `$ = 98` (even), code fences `= 4` (even), `0` banned internal leaks (contains standard `notes/novelty-g2-watch-2.md` Gate-2 reference).
- `PROOF.md`: `$$ = 46` (even), single `$ = 1824` (even), code fences `= 4` (even), `0` internal leaks, `0` `notes/` or `#seq` references.
- `verify.py`: clean AST (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=[]`, `fconsts=0`, `open_calls=1`, `nodes=2430`, `bad_hits=[]`), zero `random`, zero floats/divisions/mods/powers/shifts/bitwise ops.
- No root target files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`) were modified during this audit.

---

## 5. Pass-2 Independent Adversarial Delta Audit

- **Timestamp (UTC):** `2026-12-27T08:13:06Z`
- **Pass-2 Verdict:** **`PASS`** (zero blocking issues; 2 tiny non-blocking notational nits noted below).
- **Independence preserved:** Inspected ONLY the updated `PROOF.md` (`281` lines), `TARGET.md` (`updated: 2026-12-27T08:05:08Z`), and `verify.py` (untouched). Did NOT read `AUDIT.md`, any other file in `notes/`, or any post by `audit-5`.

### 5.1 Resolution Check Against Pass-1 Findings & New-Bug Hunt

1. **Option B `2^h`-leaf height indexing (Pass-1 Blocking Issue #1 — RESOLVED):**
   - `PROOF.md` now consistently keeps the exact $2^h$-leaf partition across Step 3 and Step 4: root at height $h$, root children $L_{\mathrm{root}}, R_{\mathrm{root}}$ at height $h - 1$ with $2^{h-1}$ leaves each, $h = \lfloor\frac{c}{2}\sqrt{\ell}\rfloor \ge 200$, $d = \lfloor\ell/(h+2)\rfloor \ge 4$.
   - All integer bounds checked line by line: $hd \le \ell - 2d$, $(h-1)d \le \ell - 3d$, $\ell - hd \le h + 2d + 1$, $Q_{\max} = 2^{2h+2d+1}$ (strict bound $Q_u < 2^{2h+2d} < Q_{\max}$ valid for all $c > 0$), $\alpha = \varepsilon/(64 \cdot 2^{2h+3d+2})$, $\beta = \varepsilon^2/(2048 \cdot 2^{4h+5d+3})$, $Q^* = (S^* - r_L - r_R)/2^{hd}$, internal loop $j = 1 \dots h - 1$, Lemmas 2–4, Consequences 1–3, Step-1 rejection ($\le \varepsilon/64 \le \varepsilon/16$), and runtime bounds ($m \le 2 k^{1/2}$, $2^d \le k^{2/c^2}$ strictly) are 100% mutually consistent.
   - Dyadic rounding $\varepsilon' = 2^{-\lceil\log_2(1/\varepsilon)\rceil} \in (\varepsilon/2, \varepsilon]$ keeps threshold tests and $\tilde{\pi}(\cdot \mid \mathcal{A})$ draws exact integer arithmetic.

2. **Repaired Lemma 3 (Pass-1 Blocking Issue #2 — RESOLVED):**
   - Exact exchangeability identity
     $$\Pr_{\mathrm{eq}}[\mathbf{s}_L^{\mathrm{out}} = \mathbf{s}_L \mid \mathcal{R}_L, G_{\le j-1}^{(L)}, G_j^{(L)}, v_L^{\mathrm{out}} = a] = \frac{T_{j-1}\,\Pr_{\mathrm{eq}}[\mathbf{s}_L^{(1)} = \mathbf{s}_L \mid \mathcal{R}_L, G_{\le j-1}^{(L)}]\, W_L(\mathbf{s}_L, a)}{\Pr[G_j^{(L)} \mid \mathcal{R}_L, G_{\le j-1}^{(L)}]}$$
     with $g_a(C) = \frac{1}{C_a}\mathbf{1}[\forall c \in \mathbb{Z}_{2^d} : C_c \ge q_j]$ is **exact** (sums to $1$ identically per bucket $a$, and the denominator is independent of $a$).
   - Conditioning on full kept+discarded history $\mathcal{H}_{<j}^{(L)}$ together with the mod-$2^{jd}$ leaf-residue array $\mathbf{R}_{-1}$ of slots $2 \dots T_{j-1}$ makes $(v_L^{(2)}, \dots, v_L^{(T_{j-1})})$ **strictly mutually independent** (disjoint leaf draws; heights $\le j-1$ inspect only bits $< jd$ plus independent permutations), so Lemma 2 pointwise gives $(1 - b_j)^{T_{j-1}-1} H^{\mathrm{unif}} \le W_L(\mathbf{s}_L, a) \le (1 + b_j)^{T_{j-1}-1} H^{\mathrm{unif}}$ with $H^{\mathrm{unif}}$ completely independent of $(a, \mathbf{s}_L, \mathcal{H}_{<j}^{(L)}, \mathbf{R}_{-1})$ by $\mathbb{Z}_{2^d}$-symmetry.
   - **Cross-bucket ratio & $2\Omega_{j-1}$ vs $4\Omega_{j-1}$ verified:** Because $T_{j-1}$ and $\Pr[G_j^{(L)} \mid \mathcal{R}_L, G_{\le j-1}^{(L)}]$ are independent of $a$, for **any** $(\mathbf{s}_L, a)$ and $(\mathbf{s}'_L, a')$ (including $a \ne a'$), the ratio is strictly $\frac{P_0(\mathbf{s}_L)}{P_0(\mathbf{s}'_L)} \cdot \frac{W_L(\mathbf{s}_L, a)}{W_L(\mathbf{s}'_L, a')}$, whose log-magnitude is $\le \mathbf{1}\cdot\Omega_{j-1} + 3 T_{j-1} b_j$ per child — so adding $L$ and $R$ truly gives **$\Omega_j \le 2\Omega_{j-1} + 6 T_{j-1} b_j$** (NOT $4\Omega_{j-1}$!). Unrolling using $\sum_{j=1}^{h-1} 2^{-(2j-1)} \le 2/3 < 1$ yields $\Omega_{h-1} \le 6 \cdot 2^{2h-2} T_{h-1} \cdot 2^{3d}/N \le N^{-0.75}$. Verified exhaustively with exact `Fraction` arithmetic on a strictly correlated finite toy model (Section 5.3 below).

3. **Repaired Consequences 1–3 of Lemma 4 (Pass-1 Nits #1, #2, #4 — RESOLVED):**
   - Consequence 1 directly computes $\Pr_{\mathrm{unif}}[r_u \mid (r_i)_{i \in u}] = M_u^{-1}\widetilde{\Phi}_u(0)$ with $|\widetilde{\Phi}_u(0) - 1| \le 4 \cdot 2^{-d \cdot 2^{h-1}} \le N^{-0.95}$.
   - Consequence 3 includes $w = u$ in $\alpha_\tau$, runs the exact $U_w'$ Fourier induction with $D_j' = 16(2^{(j+1)d+1}/N)^{2^{j-1}}$ and $\epsilon_j' \le D_j' + 5 \cdot 2^d \epsilon_{j-1}'$ ($\epsilon_{h-1}' \le N^{-0.95}$), and explicitly bounds **both** the main band ($|\xi| \le 1/(2M_u)$) and **both** tail bands ($|\xi| > 1/(2M_u)$ for $I_u$ and $|\theta| > 1/(2M_u')$ for $I_u'$, each $\le (2^{hd+1}/N)^{2^{h-1}} \le N^{-10}$).

4. **Repaired Step 4 Items 2–3 (Pass-1 Nit #5 — RESOLVED):**
   - Full kept+discarded histories $\mathcal{H}_L, \mathcal{H}_R$ determine $G_{\le h-1}^{(L)}, G_{\le h-1}^{(R)}$ and all surviving $(\alpha_\tau)$, leaving $(\mathbf{s}_L^{(\tau)})_{\tau=1}^{T_{h-1}}$ strictly mutually independent given $\mathcal{H}_L \in G_{\le h-1}^{(L)}$ with exact law $\Pr_{\mathrm{unif}}[\cdot \mid \mathcal{R}_L, \alpha_\tau]$.
   - Maximal coupling of $(Q_L^{(\tau)})$ to i.i.d. $(\widehat{Q}_L^{(\tau)}) \sim \tilde{p}_L$ independent of $\mathcal{H}_L$ yields $\mathrm{TV}(P_0, Q_0) \le 2 N^{-0.55}$ and $\mathrm{TV}(P_0(\cdot \mid G_{\mathrm{root}}), Q_0(\cdot \mid \widehat{G}_{\mathrm{root}})) \le 6 N^{-0.55}$.
   - Direct ratio $\widehat{\mu}_L(\mathbf{s} \mid q_L) / \Pr_{\mathrm{unif}}[\mathbf{s} \mid \mathcal{R}_L, Q_L = q_L]$ via Lemma 3 + Consequences 2 & 3 gives $\mathrm{TV} \le 2\Omega_{h-1} + 48 N^{-0.9}/\beta \le N^{-0.6}$ for every $q_L \in \mathcal{A}$ (where $\Pr_{\mathrm{unif}}[Q_L = q_L \mid \mathcal{R}_L, \alpha_\tau] \ge \beta/2 > 0$, so every conditional kernel invoked on $\widehat{G}_{\mathrm{root}}$ is strictly well-defined). Total TV $\le \varepsilon/4 \le \varepsilon$.

### 5.2 Remaining Minor Non-Blocking Nits (Informational Only)

1. **Consequences 2 & 3 notational shift when $r_u < R_u$:** Because Lemma 4 defines $r_u' := ((r_u - R_u)/2^d) \bmod M_u \in \mathbb{Z}_{M_u}$ whereas $S_u = r_u + 2^{hd} q$ gives exact integer $U_u(q) := (r_u - R_u)/2^d + q M_u = r_u' + (q - c_0) M_u$ (where $c_0 = (r_u' - (r_u - R_u)/2^d)/M_u \in \mathbb{Z}_{\ge 0}$ is positive whenever $r_u < R_u$), Consequences 2 and 3 write $r_u' + q M_u$ (and $r_u'' + q M_u'$) instead of $U_u(q)$ (and $U_u'(q) := (U_u(q) - c_\alpha)/2^d$). Since $U_u(q) \equiv r_u' \pmod{M_u}$ identically and $|e^{-2\pi i \xi U_u(q)}| = 1$, every single identity and bound in Consequences 2–3 holds verbatim with $U_u(q)$ in place of $r_u' + q M_u$.
2. **Step 0 / Step 4 Item 3 $N_0(c)$ parenthetical:** Step 4 Item 3 cites `(since T_{h-1} <= N^{0.23} for h >= 200)`; strictly speaking this relies on $N \ge N_0(c)$ (already enforced in Step 0, which absorbs the $O(\log \ell)$ factor from $\ln(32 Q_{\max})$ and keeps $4h + 5d = o(\ell) \ll 0.03\ell$ for large $c$).

### 5.3 Pass-2 Clean-Room Verification & `verify.py` Output

Independent clean-room script executed in `/tmp/aud6_bcv_p2/` (deleted afterward) alongside `verify.py`. Exact verbatim stdout (exit code `0`, UTC `2026-12-27T08:13:06Z`):

```text
2026-12-27T08:13:06Z
=== 1. INDEPENDENT AST AUDIT OF verify.py ===
AST_P2 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 nodes=2430 bad_hits=[]

=== 2. MARKDOWN & HYGIENE CHECKS ===
TARGET.md: raw($$=2,$=98) stripped($$=2,$=98) fences=4 inline_bt=40 leaks=[] notes_or_seq=['notes/novelty-g2-watch-2.md', 'notes/novelty-g2-watch-2.md']
PROOF.md: raw($$=56,$=2026) stripped($$=56,$=2026) fences=4 inline_bt=44 leaks=[] notes_or_seq=[]

=== 3. EXACT RATIONAL VERIFICATION OF REPAIRED LEMMA 3 ===
  Pr[G]=553/625 H_unif=7/16 (a=0==a=1 exact!) W_ratio_cross=1.000000 in [0.296296, 3.375000]
  Exact Lemma 3 identity P1 == T*P0*W_L/Pr[G] and sum=1 per bucket VERIFIED with exact Fractions!

=== 4. OPTION B EXPONENT & INEQUALITY CHECKS (c in {0.05..20}) ===
  c= 0.05 ell= 70610000 h=  210 d=333066 Th1/ell=0.2236 Om/ell=-0.7622 L4/ell=-1.0000 C3/ell=-0.9953 OK
  c= 0.10 ell= 17690000 h=  210 d=83443 Th1/ell=0.2236 Om/ell=-0.7622 L4/ell=-1.0000 C3/ell=-0.9953 OK
  c= 0.50 ell=   755600 h=  217 d= 3450 Th1/ell=0.2240 Om/ell=-0.7617 L4/ell=-0.9993 C3/ell=-0.9947 OK
  c= 1.00 ell=   226400 h=  237 d=  947 Th1/ell=0.2252 Om/ell=-0.7601 L4/ell=-0.9975 C3/ell=-0.9933 OK
  c= 2.00 ell=   200000 h=  447 d=  445 Th1/ell=0.2202 Om/ell=-0.7687 L4/ell=-0.9947 C3/ell=-0.9925 OK
  c= 5.00 ell=   562500 h= 1875 d=  299 Th1/ell=0.2160 Om/ell=-0.7757 L4/ell=-0.9922 C3/ell=-0.9917 OK
  c=10.00 ell=  2250000 h= 7500 d=  299 Th1/ell=0.2140 Om/ell=-0.7789 L4/ell=-0.9922 C3/ell=-0.9921 OK
  c=20.00 ell=  9000000 h=30000 d=  299 Th1/ell=0.2135 Om/ell=-0.7797 L4/ell=-0.9923 C3/ell=-0.9922 OK

=== 5. MINOR NOTATIONAL SHIFT CHECK (Consequence 2/3) ===
  r_u=0 R_u=12 r_u'=13: exact U_u(q=1)=13 (== r_u' mod 16: True) vs r_u'+q*M_u=29 (shifted by c0=1)
CLEANROOM_P2_ALL_OK
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2430
BCVD06_UNIFORM_OK fix51=(1, 5) fix52_mode=(6914664680625, 30532952742087) fix53=(72, 504, 1168) fix54=(1018, 1038, 54) fix55=(16, 9) fix31_bij=512 fix32_dp=32 fix33_e3=(19902511, 16000000) | ALL_CHECKS_PASSED
```
