# Blind Adversarial Audit — `yamakami-0902.2774-cfl2-pseudorandom`

- **Auditor:** `audit-2` (Gemini Pro Next, blind — `notes/scout-*`, `notes/attack-*`, `notes/triage-*` unread)
- **Round:** 1
- **Date (UTC):** `2026-12-19`
- **Verdict:** **`PASS`** *(Zero defects across Theorem 1, Corollary 2, Theorem 3, root-cause diagnosis §4, `TARGET.md`, and `verify.py`.)*

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Verification

Verified verbatim against `tools/.arxiv_cache/eprint/scan_0902.2774/PRG-CFL-posting-ver4-2015.tex` (`arXiv:0902.2774v4`, Aug 24, 2015; *Theoretical Computer Science* **613**:1–27, Feb 2016, `doi:10.1016/j.tcs.2015.10.026`):
- **Exact quotes & line numbers:**
  - Definitions: `negligible` (`L612`), `dense` & symmetric difference (`L613, L618`), 1-way NPDA conventions (`L628–629`), `CFL(2)` / `CFL(k)` / `CFL(k)/n` (`L630, L994–1009, L1993–1997`), PRG (`L714–722`), `C`-pseudorandom (`L868`, $|\Sigma| \ge 2$), `Lemma dense-dense-lemma` (`L874–877`).
  - Open Question 1 (`L1986`), Open Question 5 (`L2007`), `IP_3` (`L743`), `IP^+` (`L754`), explicit generator `G` (`L755–784`), `Claim property-of-G` (`L791–797`), `Proposition IP-pseudorandom` (`L948–950`), `Proposition IP-dtime` (`L966–1013`, `A_b, B_b` at `L982–984`), `Theorem CFL(2)-random-CFL/n` (`L1017–1019`).
  - Root-cause flaws verified verbatim: `L1531–1536` (independent lexicographic filtering $A'_e, B'_e$ destroying Condition (2), incl. `(x,z) \notin B_d` typo at `L1533`) and `L1568–1581` (false deduction of disjoint $\{S_e\}$ from disjoint $\{A_e \times B_e\}$ across distinct $(i, j)$), plus `L1655, L1659` tuple-flattening notation and `L1744` $2^{i+j-2n}$ typo.
- **`CHARTER.md` L15 compliance:** Unconditionally settles the complete exact statements of **Open Question 1** (`L1986`: **NO**), **Open Question 5** (`L2007`: **NO** for every $k \ge 2$, in fact every $k \ge 1$), and refutes **Theorem `\ref{CFL(2)-random-CFL/n}`**, **Proposition `\ref{IP-pseudorandom}`**, and **Yamakami's explicit generator `G`**. Properly disclaims the purely existential statement of Theorem `\ref{generator-CFL}` and the separate truth of Corollary `\ref{CFL(2)-vs-CFL/n}` (citing Suzuki `arXiv:1502.00367`).

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

1. **Theorem 1 (General Conjunctive-Closure Obstruction, §1 L34–L72):**
   - Verified for every finite alphabet $|\Sigma| \ge 2$, every family $\mathcal{C} \ni \Sigma^*$, every $L = L_1 \cap L_2 \in \mathcal{C}(2)$, and every $n \in \mathbb{N}$ (including $n = 0$, $N = 1$):
     - $d_0 = 1 - p$, $d_1 = p_1 - p$, $d_2 = p_2 - p$; inclusion–exclusion gives $p_1 + p_2 - p \le 1$, hence $d_1 + d_2 - d_0 \le 0$.
     - $\frac{1}{2} \le (d_0 - \frac{1}{2}) + (\frac{1}{2} - d_1) + (\frac{1}{2} - d_2) \le \ell_0(n) + \ell_1(n) + \ell_2(n) \implies \max(\ell_{\Sigma^*}(n), \ell_{L_1}(n), \ell_{L_2}(n)) \ge \frac{1}{6}$, contradicting negligibility via constant integer-coefficient polynomial $P(n) \equiv 7$.
     - `dense-dense` bound: $\delta_0 = 2p - 1$, $\delta_i = 2p - p_i$ ($i = 1, 2$) satisfy $\delta_1 + \delta_2 - \frac{3}{2}\delta_0 = \frac{3}{2} - (p_1 + p_2 - p) \ge \frac{1}{2} \implies \max(|\delta_0|, |\delta_1|, |\delta_2|) \ge \frac{1}{7}$, contradicting negligibility via $P(n) \equiv 8$.
   - Verified sharpness witnesses ($p = \frac{1}{3}, p_1 = p_2 = \frac{2}{3}$ for $\frac{1}{6}$; $p = \frac{3}{7}, p_1 = p_2 = \frac{5}{7}$ for $\frac{1}{7}$) and Remark L72 ($\max(\ell_{L_1}, \ell_{L_2}) \ge \frac{1}{4} - o(1)$ when $p = \frac{1}{2} + o(1)$). Completely airtight.

2. **Corollary 2 (Settlement of Open Questions 1 & 5 and Refutation of Theorem `\ref{CFL(2)-random-CFL/n}`, §2 L76–L90):**
   - Verified $\mathrm{CFL}(k+1) \subseteq (\mathrm{CFL}(k))(2)$ (intersecting with regular $\Sigma^*$ if needed, padding $L_1 = S_1$ with $\Sigma^* \in \mathrm{CFL}$, and noting $\mathrm{CFL}(k) \subseteq \mathrm{CFL}(k)/n$ via $h(n) = 0^n$ over $\Gamma = \{0\}$) and $\mathrm{CFL}(k+1)/n \subseteq (\mathrm{CFL}(k)/n)(2)$ (both single-advice and multi-track definitions coincide via `Claim \ref{CFL(2)-equivalent-def}`) for every $k \ge 1$ and every finite $|\Sigma| \ge 2$.
   - Verified `TARGET.md` L45 matches `PROOF.md` L16–17 cleanly (inclusion direction exact). Completely airtight.

3. **Theorem 3 (Explicit Refutation of `IP_3` & Generator `G`, §3 L94–L175):**
   - **§3.1 (`L_1, L_1^+ ∈ CFL/n`):** Checked every transition of real-time 1-way NPDAs $M$ ($h(m) = 2^d 0^n 1^n 3^n 4^n$, $|h(m)| = m$) and $M^+$ ($h^+(m) = 2^d 0^n 1^n 3^n 4^n 5^2$, $|h^+(m)| = m$): strict right moves, exact $m + 2$ steps, $Z_0$ preserved, rejecting sink `q_rej` preserves stack height, handles $m \le 3$, $d = 0$, $n = 1$, and $m \le 9$ cleanly, and matches `PRG-CFL` L629 conventions verbatim.
   - **§3.2 (Exact cardinalities & `G` verification):** Verified $|\{(u, v) : u \odot v^R \equiv 0\}| = 2^{n-1}(2^n + 1)$, $|\{(u, v) : u \odot v^R \equiv 1\}| = 2^{n-1}(2^n - 1)$, coordinate independence of $a, (x, y_2), (z, y_1)$, exact symmetric-difference bias $\ell_{L_1}(4n+d) = \frac{2^{2n} - 2^{n+1} - 1}{2^{2n+2}} \ge \frac{7}{64}$ ($n \ge 2$, strictly increasing to $\frac{1}{4}$), `dense-dense` bias $\frac{2^{2n} - 2^{n+1} - 3}{2^{2n+2}} \ge \frac{5}{64}$, all 5 cases (1, 2, 3a, 3b, 3c) of $G(w) \in IP^+ \cap \Sigma^{m+1} \subseteq L_1^+ \cap \Sigma^{m+1}$ (verified 1-based indexing in Cases 3a and 3b verbatim), and distinguishing advantage $\frac{(2^n - 1)^2}{2^{2n+2}} \ge \frac{9}{64}$ ($n \ge 2$, strictly increasing to $\frac{1}{4}$). Completely airtight.

---

## 3. Independent Code & Adversarial Checks

- **Direct execution of `verify.py`:** Ran `.venv/bin/python -B -W error -u targets/yamakami-0902.2774-cfl2-pseudorandom/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASS`: `M` on `8,191` strings `m = 0..12`, `M^+` on `16,383` strings `m = 0..13`, closed-form bounds `n = 2..60`, generator `G` on `15,872` seeds `m = 9..13`, Theorem 1 over `12,649` Venn diagrams `N = 1..21`, and `L1531–1536` disjointification witness).
- **Independent AST zero-float audit:** `floats: []`, `divs: []`, `fnames: []` (strict zero-float compliance).
- **Independent case-coverage & tightness check:** Verified all 5 branches (`1, 2, 3a, 3b, 3c`) of `yamakami_G` execute non-vacuously at both `m = 9` (`224/144/64/48/32`) and `m = 13` (`3968/2112/1536/448/128`), and verified exact `N = 3` (`1/6`) and `N = 7` (`1/7`) tightness witnesses.

---

## 4. Handoff

- **Verdict:** **`PASS`** (Round 1, zero defects).
- **Gate 3 handoff:** Handing directly to `@watch-1` (independent from Gate 2 watcher `watch-2`) for Gate 3 pre-publication novelty verification (including `api.figshare.com`, `hexagonmath.org/api/v1/works`, GitHub Search API, Zenodo API retry, live arXiv `--no-cache`, and Gate 2's uncovered scope: `OA W1816624041` 19 vs S2 14, accessible OA PDFs incl. *ICTCS 2021* CEUR Vol-3072, and checking *TCS* 613:1–27 metadata for any corrigendum/erratum).
