# Blind Adversarial Audit (`audit-5`) — `martin-shankar-dmtcs2109-clean-room-asymp`

- **Final Verdict (Pass 2):** **`PASS`** *(Pass 1 returned `NEEDS_REVISION` on blocking defect B1 + polish items N1–N3; all four items are cleanly resolved in Pass 2 with 0 remaining blocking or non-blocking defects.)*
- **Audited files:** [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py) (strictly blind across both passes: `notes/`, `scratch/`, `watch/`, `RESULTS.md`, and earlier board posts were not read).
- **Primary source verification:** Direct sandbox HTTPS fetch to `https://dmtcs.episciences.org/en/articles/2109/download` failed (`curl: (7) Failed to connect to dmtcs.episciences.org port 443`). Mathematical definitions, equations, propositions, theorems, and table entries were verified verbatim against the authors' arXiv manuscript `arXiv:1305.1984v2` (fetched via `.venv/bin/python tools/arxiv_fetch.py`), and published *DMTCS* **17:1** (pp. 415–444, 2015, `doi:10.46298/dmtcs.2109`) numbering (`Conjecture 4.2`, `Theorem 4.3`, `Conjecture 4.5` vs `4.1/4.2/4.4` in `1305.1984v2`) was cross-checked via web search on `dmtcs.episciences.org`.

---

## 1. Pass-2 Resolution Verification (`B1` and `N1–N3`)

Every Pass-1 finding has been verified resolved cleanly with zero introduced defects or leaks:

1. **`B1` (Sign-swap in Theorem & Step 3 — RESOLVED):**
   - `PROOF.md:49` now defines
     $$E_-(m) := \frac{m^2}{2n} + \frac{6 b(n) m}{n - m} + \frac{m^3}{2(n - m)}, \qquad E_+(m) := \frac{3 b(n) m}{n} + \frac{3 b(n) m}{n - m} + \frac{m^3}{2(n - m)} + \frac{3(m + 1)^2}{4(n - m - 1)},$$
     which matches the exact combination $A_{\min} - B_{\max}$ and $A_{\max} - B_{\min}$ from Steps 1–2 (`PROOF.md:81, 94, 102, 120, 125, 132–140`).
   - `PROOF.md:152–155` updates both rational coefficient brackets and verifies every step explicitly: $\frac{3}{4}(105/26)^2 = \frac{33{,}075}{2{,}704} < 13$, $12 + \frac{33{,}075}{2{,}704} < 25$ ($32{,}448 + 33{,}075 = 65{,}523 < 67{,}600$), $\frac{12}{26} + \frac{25}{26} + 32 = \frac{37}{26} + 32 < \frac{3}{2} + 32 = \frac{67}{2}$ ($74 < 78$), $\frac{67}{2(1 - 10^{-5})} < 34$ ($6{,}700{,}000 < 6{,}799{,}932$), and the $E_-$ bracket is strictly smaller ($\frac{8}{26} < \frac{12}{26}$ and $24 < 12 + \frac{33{,}075}{2{,}704}$, as well as $\frac{32}{26} < \frac{37}{26}$).
   - `verify.py:432–439` (`em_hi`, `ep_hi`) and `verify.py:501–519` (`e_minus_br`, `e_plus_br` + intermediate exact assertions) match `PROOF.md` verbatim.
2. **`N1` (Stale `TARGET.md` remark at `PROOF.md:18` — RESOLVED):** Rephrased cleanly to a self-contained remark on $\log_2 n - 1 < b(n) < \log_2 n \implies b(n) \sim \log_2 n$ without referring to `TARGET.md`.
3. **`N2` (Dead tautology at `verify.py:387` — RESOLVED):** Removed; line 387 now directly checks the intended polynomial inequality $\frac{2m^2}{3} + \frac{m^3}{2} \le \frac{(m+1)^2(m+2)}{2}$.
4. **`N3` (Unreduced fraction at `PROOF.md:158` — RESOLVED):** Reduced to $\frac{485{,}537}{2{,}097{,}152} < \frac{7}{20}$ in both `PROOF.md:158` and `verify.py:18, 526`.
5. **`TARGET.md:49` metadata — VERIFIED:** Recorded SHA-256 `8e13895e7394c125dcaa0c86207a0b8709df012f155184dad5731d7b63b73b1e` and `6000` AST nodes match the live `verify.py` file exactly.

---

## 2. Complete Checklist Verification Summary

1. **Definitions, model $\mathcal{M}_4$, and cited paper theorems (`PROOF.md:14–43`):**
   - Verified eq. (1.5) $b(j) = (1 + 1/j)\log_2(j+1) - 1$, $s_{\mathcal{P}}(j) = (j+1)/2$, eq. (1.9)–(1.10) $s_{\mathcal{L}}(j) = b(n)$, $C_m = m b(n)$, eq. (2.18) $F(m) = 2 F_{\mathcal{L}}(m) + F_{\mathcal{P}}(m)$, and the independent geometric distribution of $\tau_1, \dots, \tau_{m-1}$ against `arXiv:1305.1984v2`.
   - Independently verified Martin & Shankar's own proofs of **Proposition 3.1** ($F(m) > F(\lfloor 4 b(n) \rfloor)$ strictly for all $m > \lfloor 4 b(n) \rfloor$, confirming $m_{\mathrm{opt}}(n) \le \lfloor 4 b(n) \rfloor$ under any tie-breaking rule) and **Theorem 4.3** (`Theorem 4.2` in `1305.1984v2`, confirming $3 b(n) - \frac{3}{2} \le \widetilde{m}_{\mathrm{opt}}(n) < 3 b(n) + \frac{1}{2}$ for all $n \ge 5$).
   - Non-triviality confirmed: Conjecture 4.5 is an open conjecture in Martin & Shankar (2015) and not a trivial corollary of Proposition 3.1 or Theorem 4.3.
2. **Elementary bracket $\log_2 n - 1 < b(n) < \log_2 n$ for $n \ge 16$ (`PROOF.md:38–43`):** Every derivative sign, monotonicity step, and integer inequality ($17^4 = 83{,}521 < 131{,}072 = 2 \cdot 16^4$, $17 < 32$, $\frac{1}{4} + \frac{5}{16} - 1 = -\frac{7}{16} < 0$) verified exact.
3. **Steps 1 & 2 (`PROOF.md:61–140`):** Every algebraic identity, coupling step, exact Tonelli Lemma $\mathbb{E}_m[\tau_j / \ell_m] = \frac{j}{n - j}\mathbb{E}_m[1/(\ell_m + G'_j)]$, factorial-moment expansion $\mathbb{E}[X_m(X_m - 1)] = \sum_{j=1}^{m-1}\frac{j^2}{(n-j)^2} + \mathbb{E}[X_m]^2$, remainder bound, and sign combination into the Theorem (`PROOF.md:48–51`) verified 100% exact.
4. **Step 3 (`PROOF.md:144–176`):** Every derivative, monotonicity bound, exact rational constant ($\frac{105}{2^{26}} < 10^{-5}$, $\ln 2 > \frac{693}{1000}$, both $E_-, E_+$ brackets $< 34$, $\frac{37{,}349}{4{,}194{,}304} < \frac{1}{100}$, $\frac{485{,}537}{2{,}097{,}152} < \frac{7}{20} < \frac{130}{371}$), all four cases of Step 3(1), Step 3(2), tie-breaking independence, and the Conjecture 4.2 integer window $(-\frac{29}{50}, \frac{5}{2}) \cap \mathbb{Z} = \{0, 1, 2\}$ verified 100% exact.
5. **Pass-2 `verify.py` live execution & purity:**
   - Command: `.venv/bin/python -u -B -W error targets/martin-shankar-dmtcs2109-clean-room-asymp/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`.
   - Result: `RC=0`, zero warnings, byte-identical output across both seeds (`SUITE1_IDENTITIES=PASS lemma_triples=15 alg_checks=440 thm_checks=99`, `SUITE2_DP_TABLE41=PASS table41=3/3 b_bracket=45 b16_exact=OK`, `SUITE3_STEP3_CONSTS=PASS ln2=OK consts=OK sample_n=5 conj42_window={0,1,2}`, `ALL_CHECKS_PASSED`).
   - Exact SHA-256: `8e13895e7394c125dcaa0c86207a0b8709df012f155184dad5731d7b63b73b1e`; AST nodes: `6000`; imports strictly `ast` and `signal`; zero `float`/`complex`/`/`/`**`/`pow`; `signal.alarm(30)` active; `ast_audit` strict; zero `__pycache__` created; rigorous interval tail bounds independently verified.
6. **Scope, honesty, and leak check (`PROOF.md:1–184`):**
   - Honest scope and non-claims (Conjecture 4.5 proved unconditionally; Conjecture 4.2 proved for $n \ge 2^{26}$ with $36 \le n < 2^{26}$ explicitly left open; models $\mathcal{M}_1$–$\mathcal{M}_3$ and non-uniform distributions not addressed; no formal proof assistant or external peer review).
   - Zero internal pipeline leaks (`notes/`, `scratch/`, worker names, `#seq`, `Gate`, `pre-audit`, `internally audited`, `pending`, `candidate`, `residual`, or local file-URI links).
