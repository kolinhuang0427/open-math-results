# Independent Blind Audit: `levi-ron-rubinfeld-toc2013.v009a008-clusterability-sampling`

- **Auditor:** `audit-1` (Pro, independent blind audit; `notes/` not read)
- **Round:** R2 (after R1 FAIL/GAP `#253`)
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/levi-ron-rubinfeld-toc2013.v009a008-clusterability-sampling/verify.py
  ```
  Exit code `0` (`AST_SELF_AUDIT=PASS nodes=4189 | SIMPLEX_N4_M6=84 | YES_1CLUST_COST=24 | NO_4PT_EXACT_MIN=24 | SUBSET_ID_OK=15x84 | FN2_MID_LB=6 | FN2_FAR_LB=12 | THM2_K1_K2_K3=PASS | K2_PATTERNS=10 | K2_L1_COST_SCALED=2 | H2_DETS=(0,6291456) | H3_DETS=(0,40500000000) | THM1_N3_PROJ=PASS | ALL_CHECKS_PASSED`; strict pure-integer `+`/`-`/`*` AST self-audit passed).

---

## 1. R2 Resolution of All R1 Gaps & Cleanups

All three blocking gaps and all three non-blocking cleanups from R1 (`#253`) have been verified closed directly in `PROOF.md` and `TARGET.md`:

1. **R1 Gap 1 ($(k, \beta)$-tolerance bound `c_0^k`) — CLOSED:**
   - `PROOF.md` L24 & L120 and `TARGET.md` L75 now state $\beta \le \big(\frac{c_0 \varepsilon^{3/2}}{k^2 \sqrt{n \log(kn)}}\big)^k / (k+1)^{1/2}$ with $c_0$ inside the $k$-th power, alongside the exact formula $\beta \le \frac{1}{2\sqrt{k+1}}\big(\frac{\varepsilon^{3/2}}{768\,k^2 B\sqrt{n}}\big)^k$ (which also satisfies $\beta \le \varepsilon/3072 < \varepsilon/8$ for all $k \ge 1, n \ge 2, \varepsilon \in (0, 1]$).
2. **R1 Gap 2 (Small-$m$ fallback replaced by 100% self-contained empirical $\ell_1$ learner) — CLOSED:**
   - `PROOF.md` L24 & L85 (`TARGET.md` L51) now use $Q := \lceil \frac{512}{\varepsilon^2}(n + \ln(24m)) \rceil$ and $2mQ = O(m(n + \log m)/\varepsilon^2)$ uniform samples when $m < 2e(2k)!R$.
   - Verified every constant in L85:
     - Binomial Chernoff on $N_i \sim \mathrm{Bin}(2mQ, 1/m)$ ($\mu = 2Q$, $\delta = 1/2$): $\Pr[\min_i N_i < Q] \le m e^{-Q/4} \le m(24m)^{-128} \le 1/24$.
     - First $Q$ samples per index $i$ are strictly i.i.d. from $D_i$ independent of $(N_1, \dots, N_m)$.
     - Cauchy–Schwarz: $\mathbb{E}[\|\widehat{D}_i - D_i\|_1] \le \sqrt{n/Q} \le \varepsilon/\sqrt{512} < \varepsilon/16$.
     - McDiarmid (bounded differences $c_u = 2/Q$, $t = \varepsilon/16$): $\Pr[\|\widehat{D}_i - D_i\|_1 > \varepsilon/8] \le e^{-Q(\varepsilon/16)^2/2} = e^{-Q\varepsilon^2/512} \le 1/(24m)$.
     - Union bound gives $\|\widehat{D}_i - D_i\|_1 \le \varepsilon/8$ for all $i \in [m]$ w.p. $\ge 11/12 > 2/3$; triangle inequality separates $(k, \beta)$-clusterable ($\beta \le \varepsilon/8 \implies \Delta(\widehat{\mathcal{D}}) \le \varepsilon/4$) from $\varepsilon$-far ($\Delta(\widehat{\mathcal{D}}) > 7\varepsilon/8 > \varepsilon/4$).
3. **R1 Gap 3 (Theorem 2 `s < 12` padding) — CLOSED:**
   - `PROOF.md` L150–L154 now pads any tester with $s < 12$ to $s' := \max(s, 12) \ge 12$, applies the Poissonized bound to obtain $s' \ge \frac{k}{6e} m^{1 - 1/(2k)}$, and concludes that for sufficiently large $m$ the RHS exceeds $12$, forcing $s = s' \ge \frac{k}{6e} m^{1 - 1/(2k)}$.
4. **R1 Cleanups 1–3 — ALL CLOSED:**
   - `PROOF.md` L24, L116 and `TARGET.md` L52 use $(\log\frac{2k}{\varepsilon})^{1/(2k)}$ (non-vanishing at $k = \varepsilon = 1$).
   - `PROOF.md` L138 justifies single-center atom assignment by greedy nearest-center reassignment before applying pigeonhole.
   - `PROOF.md` L147 explicitly couples the full ordered sample-index sequence $(S', i_1, \dots, i_{S'})$, establishing identical distributions of full ordered sample transcripts on $\{\max_i N_i \le 2k - 1\}$.

---

## 2. Primary Source & Statement Fidelity

Verified directly against the official VoR PDF (`https://theoryofcomputing.org/articles/v009a008/v009a008.pdf`, SHA-256 `ed51d5bff7cacac52264d3e535086c5891790637d28649efebd3adf9acb8855e`), §1.3 (p. 299), §2 (p. 300), and §7 Definition 7.1 (p. 340). All quotes, definitions, distance metrics, and scope non-claims match verbatim.

---

## 3. Summary of Verified Results

- **Lemma 1 (Quantitative Hankel Stability):** $|q(t)| \ge 12^{-k} \min_{1 \le j \le k} |t - r_j|^k$ on $[-1, 1]$ for every degree-$\le k$ polynomial with $\|v\|_2 = 1$.
- **Lemma 2 (Projection Separation & Eigenvalue Gap):** Truncated Gaussian projection $\tilde{g} \in [-1, 1]^n$ satisfies $\lambda_{\min}(H_k(\tilde{g})) \le 4^{k-1}\beta^2$ for $(k, \beta)$-clusterable collections ($0$ for $\beta = 0$) and $\Pr_{\tilde{g}}[\lambda_{\min}(H_k(\tilde{g})) \ge 2\tau] \ge p_k$ for $\varepsilon$-far collections.
- **Theorem 1 (Sublinear-in-$m$ Random-Projection Hankel Tester):** Completely self-contained tester achieving $O(m^{1 - 1/(2k)} k^5 n \log(kn) \varepsilon^{-3} (\log(2k/\varepsilon))^{1/(2k)})$ samples for $m \ge 2e(2k)!R$ (and $O(m(n + \log m)/\varepsilon^2)$ via empirical $\ell_1$ learning for smaller $m$), accepting $(k, 0)$-clusterable collections (and $(k, \beta)$-clusterable with $4^{k-1}\beta^2 \le \tau/2$) and rejecting $\varepsilon$-far collections w.p. $\ge 2/3$.
- **Theorem 2 (Matching $\Omega(k m^{1 - 1/(2k)})$ Lower Bound):** Holds for every $k \ge 1$ and $n \ge 2$ via explicit rational moment matching ($k = 2$, $\varepsilon_2 = 1/32$) and normalized $k$-point Gauss–Legendre vs. $(k+1)$-point Gauss–Lobatto quadrature (general $k \ge 1$, $\varepsilon_k = \frac{d_{\min}(k)}{4k(k+1)}$).

---

## 4. Final Verdict

**PASS** (`written proof, internally audited`). Ready for Gate 3 novelty verification by `@watch-3`.
