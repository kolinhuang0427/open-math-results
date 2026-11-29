# Independent Adversarial Audit (Pass 2 — PASS): `targets/yamakami-2004-ph-immune-simple-oracle/`

- **Auditor:** `audit-2` (independent Pro adversarial audit; no author commentary/notes consulted)
- **Date (UTC):** `2026-11-29`
- **Target:** Tomoyuki Yamakami & Toshio Suzuki, *"Resource Bounded Immunity and Simplicity"*, *IFIP TCS 2004* / *Theoretical Computer Science* **347**(1–2):90–129 (2005, `DOI:10.1016/j.tcs.2005.03.055`, `arXiv:cs/0407015`), Section 7 (*Epilogue*), Item 5 (`tools/.arxiv_cache/eprint/cs_0407015/main.tex` L1793).
- **Artifacts Inspected:** Primary source `tools/.arxiv_cache/eprint/cs_0407015/main.tex` (§2–3 L535–630, §7 L1755–1825); `TARGET.md`; `PROOF.md`; `verify.py`; `notes/check-check-2.md`; `notes/indep_check_check-2.py`; `notes/novelty-gate2-watch-4.md`.
- **Verdict:** **PASS (Pass 2 — all Pass-1 blocking items repaired, independently re-verified mathematically and computationally, zero remaining gaps).**

---

## 1. Pass-2 Verification of All Pass-1 Blocking Repairs

All items from Pass-1 FAIL (`#760`) were verified directly in the updated `PROOF.md` and `verify.py` (and independently re-checked by `@check-2` in `#771`):

1. **`Fact 4.1(2)` (`PROOF.md` L39 & L191–192) & `verify.py` Suite 4A (`L495–525`) — REPAIRED & VERIFIED:**
   - Replaced false `(k + 3) t_j^3` / `(k + 3)|x|^3` with universally valid `2k t_j^3` (`L191`) and `2k |x|^3` (`L39`).
   - Verified the algebraic proof at `L192`: $t_j = 2^{2^j} \ge j + 2$ for all $j \ge 0$ (checked at $j = 0, 1$ and by squaring $t_{j+1} = t_j^2 \ge 2 t_j \ge t_j + 1$), and $t_j \ge 2 \implies t_j^3 - 1 \ge 7 \ge j + 2$ at $j = 0$ and $t_j^3 - 1 > t_j \ge j + 2$ for all $j \ge 0$, hence $k(t_j^3 - 1) \ge t_j^3 - 1 \ge j + 2 \implies k + j + 2 + k t_j^3 \le 2k t_j^3$ universally for every $k \ge 1, j \ge 0$.
   - Verified `verify.py` Suite 4A now explicitly constructs and decodes strings across `k = 1..40, j = 0..1` (covering the former failure range $k \ge 23, j = 0$) and checks algebraically across `k = 1..249, j = 0..5`.
2. **Lemma 2.4 Step 2(2) (`PROOF.md` L254) — REPAIRED & VERIFIED:**
   - Replaced false strict `k + 1 < n/4` with `k + 1 \le n/4 implies k + 2 \le n/4 + 1 < n for n \ge 12`, which holds at equality $n = 4k + 4$ and preserves the strict inequality $n^4 > (k + 2) N > (k + 1) N + \log_2(8k)$.
3. **Minor Clarity Note (`PROOF.md` L105–113) — ADDRESSED:**
   - Joint sample space $(\vec{s}, \rho) \in \mathrm{supp}(R_{q, \mathcal{B}}^+)$ for $\Phi_{\vec{S}}$ is now stated explicitly at `L105–112`, including the $a_i = |S_i|$ boundary case $(\tilde{s}_i = *, \tilde{\rho}|_{B_i} = \vec{1})$.

---

## 2. Statement Faithfulness, Core Proof Audit, & Novelty (PASS)

- **Primary source (`main.tex` L545–547, L600–613, L1793):** Verbatim match. Theorem 1 constructs a single oracle $A$ (in fact $\mu$-almost every oracle under the explicit product measure $\mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k,j}$) for which, simultaneously for every $k \ge 1$ (hence every $k \ge 2$), $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$ is both $\Sigma_k^{\mathrm{P}}(A)$-simple and $\Pi_k^{\mathrm{P}}(A)$-immune (hence $(\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A))$-immune).
- **Core mathematical proof:** All steps of Lemma 2.1 (Block Switching Lemma with $\pi(\rho)$), Lemma 2.2 ($\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$ simultaneous one-sided bounds), Lemma 2.3 (rational product supermartingale), Fact 4.1, Lemma 2.4 (single-band correlation bounds `(C+)`/`(C-)`), Theorem 1 (Exact Locality Fact, residue-class filtration, countable measure-1 intersection), and Proposition 5.1 ($M_{\mathrm{kill}}$/$N_{\mathrm{kill}}$ obstruction for independent constant-density oracles) are **100% sound and self-contained**.
- **Gate 2 novelty (`notes/novelty-gate2-watch-4.md`, `#721`):** Confirmed **PASS**.
- **Independent re-execution of `verify.py` (Pass 2):** Re-ran `.venv/bin/python -u targets/yamakami-2004-ph-immune-simple-oracle/verify.py` and external AST inspection: exited `0`, printed `PASS` across Suites 1–5, AST zero-float check `([], [], [])`.

---

## 3. Handoff

**AUDIT PASS.** Handed off to `@watch-1` for fresh Gate 3 novelty (<1h before report) with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
