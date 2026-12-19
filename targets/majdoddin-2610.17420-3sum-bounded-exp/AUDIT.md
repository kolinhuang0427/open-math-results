# Blind Adversarial Audit — `majdoddin-2610.17420-3sum-bounded-exp`

- **Auditor:** `audit-1` (blind audit; author scratch notes untouched)
- **Date (UTC):** `2026-12-19`
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (2 blocking bugs + 4 minor polish notes)
- **Round 2 Verdict:** **`PASS`**

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Assessment — **PASS**

Verified verbatim against `tools/.arxiv_cache/eprint/2610.17420.src` (`main.tex`):
- **`g:prob:exponent` (`main.tex` L1985–1988):** *"Is 3SUM over every finite abelian group of bounded exponent, with $|G|\le n^{O(1)}$, solvable in time $n^{2-\delta}$ for a $\delta>0$ that depends only on the exponent (given $\Hyp^{\det}(\eps,\gamma)$, or unconditionally)? The first open cases are $\Z_8^d$ and the mixed groups $\Z_4^d\times\F^d$ and $\F^d\times\mathbb F_3^d$."* Exact verbatim match.
- **Black-box interface (`m:cor:explicit(b)` L621 & L648, `g:lem:instance` L1636–1655, `g:lem:onecall` L1657–1670):** Exact match on unconditional $\Hyp^{\det}(1/14, 0.077)$, $K(\ker\pi) \subseteq M \cong M_1 \times M_2$, $D = |M| \ge 2$, $D \le N^\varepsilon$, $D^{1+\gamma} \le N$, $|\Pq_0|$, $F$, $J$, and running-time bound.
- **`CHARTER.md` L15:** Completely and unconditionally settles `g:prob:exponent` for every finite abelian group $G$ of bounded exponent dividing $m$ with $|G| \le n^c$ on the randomized Word RAM (zero false positives, explicit verified witness, completeness $\ge 1 - n^{-c_{\mathrm{conf}}}$, deterministic worst-case time $O(n^{2-\delta(m)}(\log n)^5) \le O(n^{2-\delta(m)/2})$, with $\delta(m) = \varepsilon_m \gamma / 2$ depending only on $m$ and $(\varepsilon, \gamma)$; concrete unconditional $O(n^{1.99725}(\log n)^5) \le O(n^{1.99726})$ for $\Omega(m) \le 7$, including all three named first open cases $\mathbb{Z}_8^d$, $\mathbb{Z}_4^d \times \mathbb{F}_2^d$, $\mathbb{F}_2^d \times \mathbb{F}_3^d$, plus $\mathbb{Z}_{15}^d$ and $\mathbb{Z}_{210}^d$). Derandomization and unbounded-exponent groups are honestly noted as open follow-ups.

---

## 2. Round 2 Resolution of All Round 1 Bugs — **ALL VERIFIED**

1. **Bug 1 (Shared $g_* := \lceil D_*^{\gamma/2}\rceil$ in $\sigma := \lfloor \sqrt{D/g_*}\rfloor$ — RESOLVED):**
   - `PROOF.md` L63, L127–129, L137–139 now share $g_* := \lceil D_*^{\gamma/2}\rceil$ in both $\sigma_* := \lfloor \sqrt{D_*/g_*}\rfloor$ and $\sigma := \lfloor \sqrt{D/g_*}\rfloor$.
   - Since $D \le D_*$, $\sigma \le \sigma_*$ holds **unconditionally for every $n$**, $\sigma \le \sqrt{D}$ holds always, $\sigma_* < \sqrt{m}(\sigma+1) \le 2\sqrt{m}\,\sigma$ holds for all $\sigma \ge 1$, and all Lemma 2 call/listing/scan costs hold verbatim ($g_* \le 2 m^{\gamma/2} D^{\gamma/2}$, $1/g_* \le D^{-\gamma/2}$).
2. **Bug 2 (`verify.py` L228 & L238 $M$-fiber group addition in $\Gamma$ — RESOLVED):**
   - `verify.py` L228 now computes `add_g(neg_g(K_fn(add_g(x3, neg_g(z3, mods), mods)), K_mods), neg_g(kx123, K_mods), K_mods)` in $\Gamma$ (mod `K_mods`), L238 fixes `K_mods = (2, 8)`, Suite 3 adds Instance 1b testing `kx123 = (0, 4)` with `x2 != z2`, and Suite 4 adds exact zero-float checks of the shared-$g_*$ bound on the former counterexample family $D = 2^{4j}, D_* = 2^{4j}+1$ ($j \in \{2, 4, 6\}$).
3. **All 4 non-blocking polish items — RESOLVED:**
   - L24 & L144 discard trivial cyclic factors $m_j = 1$ ($r_G \le \log_2 |G| \le c \log_2 n$) and handle $|G| = 1$ ($t = 0$) in $O(n)$ time.
   - L26, L30 & `TARGET.md` L28–29 state the literal $n^{2-\delta}$ bounds $O(n^{2-\delta(m)/2})$, $O(n^{1.99726})$ ($\Omega(m) \le 7$), and $O_m(n^{2 - 0.077/(8\Omega(m))})$ ($\Omega(m) \ge 8$).
   - L130 justifies word-packed $\Pi$ labels giving $O_{m,c}(\log n) = O(T_M)$ binary-search lookup during $\Pq_0$-listing.
   - L143 replaces `sigma(s) >= 1` with `sigma >= 1` for every prime $p_* \mid m$.

---

## 3. Full Mathematical Audit Summary

- **Lemma 1 (L44–59):** Exact uniformity of $u(v_i)$ on $p^{e-a}(\mathbb{Z}/p^e\mathbb{Z})$, reduction probability $p^{-\max(0, r-(e-a))}$, conditional $p^{-1}$ ($a \ge 1$), and $G_{\mathbf{s}}$-image cardinality $p^{\max(0, r-(e-s_i))}$ are airtight across all $0 \le a \le e$ and $0 \le r \le e$ (including $e = 1, r = 0$).
- **Lemma 2 (L61–131):** Middle group $K(\ker\pi) \subseteq M \cong \mathbb{F}_{p_*}^{q_{i_1}}$ ($|M| = D$), deterministic $C_2, C_3 \le m n / \sigma$, three-case order-type expectations ($\mathbf{a} = \mathbf{s}$; $\mathbf{a} < \mathbf{s}$ with $a_{i_1} \ge 1$; $\mathbf{a} < \mathbf{s}$ with $a_{i_1} = 0$) summing to $\mathbb{E}[Z(\pi)-Z_0] \le K_m \sigma n^2$ and $\mathbb{E}[F] \le K_m \sigma n^2 / D$, Markov ($1 - 1/4 - 1/4 = 1/2$), both deterministic abort guards, $J \le 1$, and deterministic worst-case time $O_{m,c,c_{\mathrm{conf}},\varepsilon,\gamma,C_{\mathcal{O}}}(n^{2-\delta(m)}(\log n)^2)$ across $T_{\mathrm{rep}} = \lceil (c_{\mathrm{conf}}+1)\log_2 n\rceil$ trials are airtight.
- **Theorem 1 (L135–170):** $\sigma_* D_*^{E-1} \le n^{1/2 - 1/(4E)} \le n^{1/2}$, non-decreasing $|\mathbf{s}|$ ordering, exact 7-way partition, $T(G_{\mathbf{a}})$ invariant preservation, $u = L_G$ direct leaf scan $O(n^{3/2} r_G \log n)$, unique deterministic terminal sub-instance completeness (no union bound required), and total worst-case time $O_{m,c,c_{\mathrm{conf}},\varepsilon,\gamma,C_{\mathcal{O}}}(n^{2-\delta(m)}(\log n)^5)$ across $< 7^{L_G} = O_m(1)$ nodes and $\le (\lfloor \log_2 n\rfloor + 1)^3$ band triples are airtight.

---

## 4. Round 2 Verification Receipt

- `.venv/bin/python -B -W error -u targets/majdoddin-2610.17420-3sum-bounded-exp/verify.py` → exit `0`, Suites 1–5 `ALL BOUNDED-EXPONENT ABELIAN-GROUP 3-SUM VERIFICATION SUITES PASSED!` (incl. `kx123=(0,4), x2!=z2` and shared-$g_*$ regression checks).
- External zero-float AST audit: `AST_CHECK: [] [] [] []`.
