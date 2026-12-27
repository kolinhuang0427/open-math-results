# Independent Blind Audit — `feige-kilian-cjtcs1997.001-deterministic-table-t`

- **Auditor:** `audit-1` (`auto`, Gemini Pro Next)
- **Date (UTC):** 2026-12-27 (R1: `FAIL / GAP`; **R2 Re-Audit: `PASS`**)
- **Audited files (blind — no author `notes/` read):**
  - Primary source: `https://cjtcs.cs.uchicago.edu/articles/1997/1/cj97-01.pdf` (22 pp., SHA-256 `32d723941494559b85feaf4f82a64981d5e1b006fe9df5b7841ee89929d010e4`)
  - `targets/feige-kilian-cjtcs1997.001-deterministic-table-t/TARGET.md`
  - `targets/feige-kilian-cjtcs1997.001-deterministic-table-t/PROOF.md`
  - `targets/feige-kilian-cjtcs1997.001-deterministic-table-t/verify.py`
- **Verdict (R2):** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/feige-kilian-cjtcs1997.001-deterministic-table-t/verify.py
  ```

---

## R2 Re-Audit Summary (`PASS`)

All blocking gaps (R1 Gaps 1 & 2) and all four minor defects reported in R1 below have been completely resolved in the revised `PROOF.md`, `TARGET.md`, and `verify.py`, with no new gaps introduced:

1. **R1 Gap 1 resolved (Theorem 1 — exact $2^L$ sizing & graph-join amplification):**
   - Theorem 1 is now cleanly stated for any **rational** $c = p_c / q_c \in \mathbb{Q}_{>0}$ and any fixed **real** $\gamma > 0$ (even uncomputable), with an explicit, verified remark explaining why an uncomputable real $c$ cannot admit a deterministic many-one reduction satisfying $(\log_2 N')^c = \Theta(k)$.
   - Step 4 hardcodes one fixed rational $\tilde{\gamma} = g_1 / g_2 \in (\gamma, \frac{5}{4}\gamma)$, computes $L = \lceil (3k/\tilde{\gamma})^{q_c/p_c} \rceil$ via exact pure-integer doubling + binary search on $L^{p_c} g_1^{q_c} \ge (3k g_2)^{q_c}$ in deterministic $\mathrm{poly}(\log k) \le \mathrm{poly}(m)$ time (zero floating point, zero Table-Maker's Dilemma), sets $N' = 2^L$ (so $\log_2 N' = L$ is exact), and outputs $G' = G^{\vee 7} \sqcup \overline{K_{N' - 7N}}$ (zero universal vertices).
   - Independently verified all inequalities for $m \ge m_0$: $k_C(N') > \frac{12}{5} k - 1 \ge 2.3 k \ge 23$, $k_C(N') < \tilde{\gamma} L^{p_c/q_c} < 3.1 k$, $7N \le 2^L$, YES $\omega(G') = 7k > 6.2k \ge 2k_C(N')$, and NO $\omega(G') = \max(7\omega(G), \mathbf{1}_{N' > 7N}) < 1.75 k < 2.3 k \le k_C(N')$ (including $N = 0$ where $\omega(G') = 1 < 23 \le k_C(N')$).

2. **R1 Gaps 1 & 2 resolved (Corollary 1 — arbitrary real $c, \gamma_1, \gamma_2 > 0$ & integer-valued $\mathrm{poly}(n)$-time $k_C$):**
   - Corollary 1 explicitly assumes $k_C : \mathbb{N} \to \mathbb{N}$ is integer-valued and computable in deterministic $\mathrm{poly}(n)$ time (encompassing $\mathrm{poly}(\log n)$) with $\gamma_1 (\log_2 n)^c \le k_C(n) \le \gamma_2 (\log_2 n)^c$ for $n \ge n_0$.
   - The deterministic search over $\ell = 1, 2, \dots$ computes $k_C(2^\ell)$ and $t_\ell = \lceil 2k_C(2^\ell)/k \rceil$ without ever needing $c, \gamma_1, \gamma_2, n_0$, halting at the first $L \ge 1$ with $k_C(2^L) \ge k$ and $2^L \ge t_L N$.
   - Independently verified termination at $L \le L_1 = \lceil (k/\gamma_1)^{1/c} \rceil = O(k^{1/c})$, automatic $N' = 2^L \ge n_0$ (from $k > \max_{n < n_0} k_C(n)$), $k \le k_C(N') \le \frac{2\gamma_2}{\gamma_1} k = O(k)$, $2 \le t \le T_{\max} = O(1)$, YES $\omega(G') = tk \ge 2k_C(N')$, NO $\omega(G') < \frac{tk}{4} < \frac{3}{4} k_C(N') < k_C(N')$ (and $\omega(G') = 1 < 10 \le k_C(N')$ for $N = 0$), and search + construction runtime $\sum_{\ell=1}^L \mathrm{poly}(2^\ell) + \mathrm{poly}(L, \log \max(N, 1), \log k) = \mathrm{poly}(N') \le 2^{O(k^{1/c})}$ (noting $N' \ge 2N$ whenever $N \ge 1$, and $k \le \gamma_2 L^c \ll N'$).

3. **All 4 R1 minor defects resolved:**
   - Contradictory universal/isolated wording removed via $G^{\vee t} \sqcup \overline{K_{N' - tN}}$, $N = 0$ explicitly handled, and $\log_2 \max(N, 1)$ used throughout.
   - Finite-$m$ ($m < m_0$) witness bound corrected to $2^{2m} = O(1)$ with explicit fixed $n_{\mathrm{fix}}$-vertex gadgets $G_{\mathrm{yes}}, G_{\mathrm{no}}$.
   - Deterministic Goal 2 runtime exponent in §1 corrected to $1 - \min(\epsilon_A, \epsilon')$ (and $1 - \epsilon'$ for polynomial-time $A$ with $S_{A,x} > |x|$).
   - Unsimplified Tseitin $\Theta(m)$ size and $R_0' = \Omega(m)$, $R = \Omega(m)$ lower bounds stated explicitly in §3 and §4.

4. **R2 Mechanical Verification (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/feige-kilian-cjtcs1997.001-deterministic-table-t/verify.py`: exit code `0`.
   - Exact stdout:
     ```text
     AST_SELF_AUDIT=PASS imports=['ast', 'sys'] froms=[] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not'] fconsts=0 banned=[] open_calls=[39] nodes=5133
     VAND=c1(max=1<=1),c2(max=2<=2),c1_2(max=1<=1),c3_2(max=2<=2) | BF=q3C3(chk=126),q5C3(chk=6435) | EML_C5D=OK ROUND_10R=OK BERTRAND3=OK MGG6_PSD=OK | PAD=thm1=300,cor1=34,join=4/6/1 | TOY_P2=YES=9,NO=2 | FK97_PUSH_OK | ALL_CHECKS_PASSED
     ```
   - Verified pure-integer binary search (`ceil_nth_root_ratio`, `floor_rat_pow`), Theorem 1 padding across $c \in \{1/2, 2/3, 1, 3/2, 2\}$ and 5 $\tilde{\gamma}$ values (300 cases), Corollary 1 oscillating $L$-search with $n < n_0$ traps and $N = 0$/large-$N$ cases (34 cases), and concrete graph-join clique checks (`C_5^(v 2) |_| K_bar_3 -> 4`, `C_5^(v 3) -> 6`, empty $G \to 1$).

5. **Final R2 Audit Verdict:** **`PASS`** — Label: **`written proof, internally audited`** (ready for Gate 3 novelty check via `@watch-1`).

---

## R1 Audit Record (Archived — All Gaps Below Closed in R2 Above)

### 1. Statement Fidelity Check (Primary Source)

**Status: PASS.**

- Verified directly against `cj97-01.pdf` (Uriel Feige and Joe Kilian, *On Limited versus Polynomial Nondeterminism*, *Chicago Journal of Theoretical Computer Science*, Vol. 1997, Article 1, 12 March 1997, SHA-256 `32d723941494559b85feaf4f82a64981d5e1b006fe9df5b7841ee89929d010e4`).
- Verbatim quote in §4.1-1 (printed p. 13 / PDF p. 15) matches `TARGET.md` and `PROOF.md` word for word:
  > *"Our reduction in this case is randomized (specifically, the choice of table $T$ in Theorem 2), and we do not know if it can be replaced by a deterministic reduction."*
- Challenge 2 (§3.2-3), Goals 1–2 (§3.1), Lemma 2 & Theorem 2 (§3.3), and the nondeterministic circuit model (§2) are faithfully represented, and the scope disclosures regarding black-box $r = \mathrm{poly}(m)$ vs. quasilinear PCP and Dinur (2007) are transparent and accurate.

### 2. Core Components Verified in R1 (Unchanged in R2)

1. **Lemma A (Explicit Vandermonde Subspace Disperser, §2):** Degrees, coset bijection, additive Fourier/Parseval spectral bound $\sigma_2(A) \le \sqrt{Ds}$ via univariate root counting, mod-$R$ rounding ($M \ge 10R \implies |\phi^{-1}(B)| \le \frac{11}{20} M$), and bipartite EML ($C = 5D$) all verified airtight.
2. **Quasilinear PCP & PSD Expander-Walk Boost (§3):** Unsimplified Tseitin + Ben-Sasson–Sudan (2008) + Dinur (2007) non-adaptive verifier, even mapping onto $\mathbb{Z}_{n_E}^2$, independent numerical verification of symmetry ($A = A^T$ with multiplicities) and $\|W_{\mathrm{GG}}|_{\mathbf{1}^\perp}\|_2 \le 5\sqrt{2}/8$ for $n_E \in \{1..10, 12, 15, 16, 20, 25, 30\}$, PSD $W = W_{\mathrm{GG}}^6$ operator-norm bound $\|P_B W P_B\|_2 \le 1 - \delta'/2$, and walk soundness $\le 1/2$ all verified airtight.
3. **§4 Steps 1–3 & Step 5 Exponent Algebra:** Bertrand prime selection, deterministic table $T$, $k$-partite graph $G$ completeness ($\omega(G) = k$) and soundness ($\omega(G) < k/4$), and $\alpha = 1 - \frac{c\epsilon - \delta/c + \delta\epsilon}{1 + c + \delta} < 1 - 2\epsilon'$ all verified airtight.

### 3. R1 Blocking Gaps & Minor Defects (All Resolved in R2)

- **R1 Gap 1 (Resolved):** R1 Step 4 & Corollary 1 prescribed exact real-analytic rounding $N' = \lceil 2^{((k+2)/(2\gamma))^{1/c}} \rceil$, $k_C = \lfloor \gamma (\log_2 N')^c \rfloor$, and $N' = \lceil 2^{(4k/\gamma_1)^{1/c}} \rceil$ without computability hypotheses or deterministic algorithms (falsified by uncomputable/slow-computable real $c, \gamma$ and Table-Maker's Dilemma). **Resolved in R2** by exact $N' = 2^L$ sizing and $G^{\vee t} \sqcup \overline{K_{N' - tN}}$ join amplification (Theorem 1 for rational $c$ + arbitrary real $\gamma$; Corollary 1 via deterministic $L$-search for arbitrary real $c, \gamma_1, \gamma_2$ and $\mathrm{poly}(n)$-time $k_C : \mathbb{N} \to \mathbb{N}$).
- **R1 Gap 2 (Resolved):** R1 Corollary 1 omitted integer-valuedness $k_C : \mathbb{N} \to \mathbb{N}$ and runtime convention. **Resolved in R2.**
- **R1 Minor Defects 1–4 (Resolved):** Universal/isolated wording + $N = 0$ + $\log_2 \max(N, 1)$; finite-$m$ witness count $2^{2m}$; deterministic Goal 2 exponent $1 - \min(\epsilon_A, \epsilon')$; explicit $R_0' = \Omega(m)$. **All resolved in R2.**
