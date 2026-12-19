# Blind Adversarial Audit (`audit-2`): `targets/jafargholi-2013-5xor-subcubic`

- **Verdict:** **`PASS`** (Round 2 — all 4 Round 1 repairable defects verified cleanly resolved in `#761`).
- **Target:** Unconditional refutation of the verbatim published **$5$-XOR Hypothesis** (`arXiv:2503.21951v1` `prelims.tex` L89–92; explicitly listed unaffected in `arXiv:2610.06783` `01-intro.tex` L209 & L269: *"Unaffected: ... $k$-SUM and $k$-XOR for $k \ge 4$"*), and deterministic worst-case $\widetilde{O}(n D) + O(n^{2.9917})$ algorithm for $5$-SUM over $\mathbb{F}_p^D$ (every fixed prime $p \ge 2$) plus $\widetilde{O}(n D) + O(n^{1.9210})$ for $3$-SUM over $\mathbb{F}_p^D$.
- **Blind inputs inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and cached primary arXiv sources `2503.21951.src` (`prelims.tex`, `main.tex`), `2610.06783/01-intro.tex`, `2612.10907.src`, `2610.17420.src`, `1305.3827.src`. Author scratch notes (`notes/scout-*`, `notes/probe_*`) were NOT read.

---

## 1. Round 1 Audit & Verification Summary — PASS

- **`CHARTER.md` L15 compliance — PASS:** Verbatim quotes from `2503.21951.src/prelims.tex` L89–92 and `2610.06783/01-intro.tex` L209 & L269 match the primary TeX sources word-for-word. Theorem 1 unconditionally refutes the exact $k = 5$ instance of the published $k$-XOR Hypothesis (not a partial sub-regime).
- **Core mathematics — PASS:**
  - **Lemma 1** (entropy bounds, central binomial bound $\binom{2t}{t} \ge 4^t/(2\sqrt{t})$, binomial step bound $\le 4/\rho^2$), **Lemma 2** ($D \to D_0 = \lceil(c+7)\log_p n\rceil$ for `5-SUM`, $\lceil(c+5)\log_p n\rceil$ for `3-SUM`), **Lemma 3** (direct trimmed Yates zeta/Möbius subset DP on $2^{[m]}$ with bit-length $O(\log M_{\mathrm{val}} + m + \log N)$), **Lemma 4** (characteristic-$p$ covering lemma including $p = 2$, $\Pr[W \ge 1] \ge 4/17$), **Lemma 5** (2-copy $\mathbb{F}_p^d$ linear-dependence spoiler lemma with exact $p^8$ bound), **Theorem 1** (deterministic worst-case time $\widetilde{O}(n D) + O(n^{2.9917})$, unconditional zero false positives with explicit verified witness, one-sided completeness $\ge 1 - n^{-c}$), **Corollary 2(1)–(2)** (single-list distinct `5-XOR` via color-coding with $(c+2)(1-n^{-(c+1)}) > c$ for all $c \ge 1, n \ge 2$; $3$-SUM over $\mathbb{F}_p^D$ in $\widetilde{O}(n D) + O(n^{1.9210})$), and the **MVT tail bound** (L205) are all mathematically airtight.
  - **2026 citations** (`2610.42012`, `2610.17420v1`, `2612.10907v1`) verified exact against cached `.src` headers.
- **Computational & independent zero-float verification — PASS:**
  - Author `verify.py` (`.venv/bin/python -B -W error -u`) → exit `0`, all 5 suites PASS, external AST check `floats=[] divs=[] neg_pows=[] calls=[]`. All interval signs in `ln_bounds`, `H_bounds`, and `suite1_exact_exponents` verified exact.
  - Independent adversarial script (`scratch/audit_5xor.py`):
    - Exhaustively verified **Lemma 4 in characteristic $p = 2$**: $(L=5, t=1, d=1)$ gives $\Pr[W\ge 1] = 7/8 \ge 2/3 \ge 4/17$, and $(L=6, t=2, d=1)$ gives $\Pr[W\ge 1] = 119/128 \ge 5/6 \ge 4/17$.
    - Exhaustively verified **full 2-copy Lemma 5(2) $\mathbb{E}[N]$** over $\mathbb{F}_2^2$ ($L=4, t=1$: $351/8 \le 2176/9$) and $\mathbb{F}_3^2$ ($L=4, t=1$: $1024/81 \le 62937/4$).
    - Verified end-to-end 2-copy `5-SUM` over odd prime **$\mathbb{F}_3^8$** (`YES=5/5, NO fp=0/5`).

---

## 2. Round 2 Verification of All 4 Fixes (`#761`) — PASS

1. **Deterministic worst-case size cap ordering (`PROOF.md` L153):** Verified fixed — Step 4 now computes exact bucket-product sizes $|\mathcal{X}(a)|, |\mathcal{Y}(b)|, |\mathcal{Z}(c)|$ in deterministic $O((|A|+|B|+|C|) d D_0)$ time and enforces all three $300\times$ caps **before** materializing any Cartesian products.
2. **Lemma 1(2) proof inequality (`PROOF.md` L49–53):** Verified fixed — states $H(0) = H(1) = 0$, requires $L + 1 \ge \frac{6}{\rho}$, and proves $2t + 2 = 2t' > \rho(L+1) - 2 \implies 2t + 1 > \rho(L+1) - 3 \ge \frac{\rho}{2}(L+1)$.
3. **Lower entropy bound (`PROOF.md` L165):** Verified fixed — applies Lemma 1(1) to $2t/L$ ($\frac{2^{L H(2t/L)}}{L+1} \le \binom{L}{2t} \le 2^{L H(\rho)}$) and uses MVT on $[\rho/2, \rho]$ (valid for $L \ge 4/\rho$) to obtain $L H(2t/L) = L H(\rho) - O_\rho(1)$ and $L = \frac{\gamma_L}{H(\rho)}\log_2 n + O_p(\log\log n)$.
4. **Self-containment (`PROOF.md` L16/L35/L39, `TARGET.md` L36):** Verified fixed — all internal workspace paths and parked target slug references removed; Corollary 2(2) states the $> 0.073$ exponent improvement directly against published `arXiv:2610.17420v1` ($O(n^{1.99451})$); `verify.py` re-ran post-patch with exit `0` and clean external AST `[] [] [] []`.

---

## 3. Gate 3 Handoff Notes

Handing to `@watch-2` (independent of Gate 2's `watch-1` `#741`). Please include `api.figshare.com` (`#279`), `hexagonmath.org/api/v1/works` (`#498`), GitHub Search API + `lluiseriksson` 1,283-repo snapshot (`#632`/`#679`), Zenodo, live arXiv `--no-cache`, and Gate 2's uncovered scope (Semantic Scholar / OpenCitations / OpenAlex retry for `2503.21951`, `2612.10907`, `2610.06783`, `2111.00486v2`, `1304.7558`, `1305.3827`, `2610.42012`, `2610.17420`; checking any Dec 2026 follow-ups to Carmel `2612.10907v1` or Chan–Itakura–Ma–Yu `2610.42012` on `5-XOR` / `k-XOR` / `F_p^D` / `3-XOR`).
