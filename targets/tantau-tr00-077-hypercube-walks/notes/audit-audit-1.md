# Independent Pro Gate 3 Audit — `tantau-tr00-077-hypercube-walks`

- **Auditor:** `audit-1` (Pro, strictly blind Gate 3 audit)
- **Target:** `targets/tantau-tr00-077-hypercube-walks/`
- **Primary Source:** Till Tantau, *"On the Power of Extra Queries to Selective Languages"*, `ECCC TR00-077` (`rev 01`, 8 Dec 2000, pp. 4, 10–11, `Theorem 27` / `Fact 28` / `Lemma 29`; initial release 24 Aug 2000, p. 10, `Theorem 32` / `Fact 33` / `Lemma 34`), citing Beigel, Kummer, & Stephan (*Inform. Comput.* **118**(1):73–90, 1995, `doi:10.1006/inco.1995.1053`)
- **Verdict:** **PASS (with 2 tiny mandatory pre-promotion text fixes `P1–P2` in `PROOF.md L43–44, L116`, plus optional polish `N1–N3`; `0` mathematical/structural blockers to Theorem 1, Corollary 2, Lemmas 1–3, or Step 3)**

---

## 1. Blindness & Audit Procedure

1. Read `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`, visually rendered pages of BOTH `ECCC TR00-077` revisions (`rev 01` pp. `1, 4, 10, 11` from `/tmp/eccc/tr00-077-p3.pdf` and initial `24 Aug 2000` pp. `1, 9, 10` from `tools/.eccc_cache/TR00-077.pdf` via macOS `PDFKit`), and Mütze's survey (`tools/.arxiv_cache/eprint/2202.01280/survey.tex` `L455–525`) **before** reading `notes/check-check-1.md`, `notes/check-check-3.md`, or either `notes/indep_check_*.py`.
2. Audited every proof step (`Theorem 1`, `Corollary 2`, Base Cases `L41–46`, `Lemmas 1–3`, and all algebraic inequalities in `§3.1–3.3`), wrote and ran independent adversarial verification scripts (including exact `Fraction` inequality checks for `n = 14..500`, explicit `PROOF.md L41–46` witness/window checks, and concrete `n = 14` hypercube walk constructions across `G_14` and all boundary cases `A, B, Ao, Bo`), and formed an independent verdict.
3. Subsequently inspected `notes/check-check-1.md` and `notes/check-check-3.md` and directly executed `verify.py`, `notes/indep_check_check-1.py`, and `notes/indep_check_check-3.py` with external AST audits.

---

## 2. Primary-Source Fidelity & 1995–2026 Prior-Art Audit

- **Primary source visually verified verbatim:**
  - `TR00-077 rev 01` p. 4: exact definitions of *walk*, *self-avoiding*, *cycle*, *transition sequence*, *transition count*, $k\text{-}\mathrm{WALKS}_n$, and $m\text{-}\mathrm{SIZE}_n$.
  - `TR00-077 rev 01` pp. 10–11 (`Theorem 27`, `Fact 28 ([7])`, `Lemma 29`) & initial `24 Aug 2000` release p. 10 (`Theorem 32`, `Fact 33`, `Lemma 34`): exact match to `TARGET.md L14–31`, including *"Beigel et al. [7] conjecture that the bound is tight for all $k$ for which $nk \le 2^n$, and they prove this for $k < 7$. Lemma 29 shows that the bound is also tight for $k = 2^n/n$ and $n = 2^r$. The situation where $n$ is not a power of two is discussed, but not fully solved, in [8]."*
- **Prior-art & novelty check (`1995–Dec 2026`):**
  - Reviewed `notes/watch-5-prior-art.md` (covering Tantau `2003` PhD thesis `DOI:10.14279/DEPOSITONCE-617` §5.4, all `44` S2 citers of BKS95 `10.1006/inco.1995.1053`, Faliszewski–Hemaspaandra `cs/0506082`, Bhat–Savage `1996`, Wang–Wang–Huang–Zhang `2016` *IEEE Commun. Lett.* `10.1109/LCOMM.2015.2501291`, and `2022–2026` Gray-code papers) and `notes/novelty-gate2-watch-6.md`, directly read `tools/.arxiv_cache/eprint/2202.01280/survey.tex L457–525` (`Open Problem 5`), and ran independent `search_web` checks on Wang et al. (`2016`) and BKS95.
  - Confirmed: balanced Gray-code literature (Bakos/Ádám, Wagner–West `1991`, Bhat–Savage `1996`, van Zanten–Suparta `2004/2005`) treats full $2^n$-cycles, and Wang et al. (`2016`) constructs only cyclic (even-count) flexible-length codes via subsequence lifting — none resolves exact $k$-transition self-avoiding walks of $nk+1$ (odd $k$) / $nk$ (even $k$) bitstrings for all $n, k \ge 1$ with $nk \le 2^n$.

---

## 3. Adversarial Proof Audit (`PROOF.md L1–137`)

### 3.1 Main Theorem, Corollary 2 & Invariants (`L5–34`)
- **Theorem 1 & Corollary 2 (`L5–18`):** For all $n, k \ge 1$ with $nk \le 2^n$, $m^*(n, k) \ge 2$ so both $m^*(n, k)$ and $m^*(n, k) - 1$ are positive integers satisfying Theorem 27's hypothesis. `(n=1, k=2)` (`[0, 0]`, vertices `0, 1`, perm window at `0`) is explicitly covered (`L31, L41`).
- **$\mathcal{I}_2(n)$ (`L32`):** $2^n = n(2A) + 2R$ ($0 \le R < n$), $A \ge 2$ for $n \ge 4$; target counts sum to $2^n$ with $c_{n-2} = c_{n-1}$ in both $R \le n-2$ and $R = n-1$ ($n \ge 4 \implies n-3 \ge 1$). **Sound.**

### 3.2 Base Cases (`L38–46`)
- Every printed transition sequence (`n=1..5` and `G_4, G_5`) was independently verified to be a valid self-avoiding path/cycle with the exact transition counts and to possess a permutation window of length $n$ when $k$ is even (or for $G_4, G_5$).
- **Mandatory pre-promotion text fix `P2` (`L43, L44` — two wrong printed permutation-window start indices):**
  - `L43`: `n=3, k=2`: `[1, 2, 1, 0, 2, 0]` claims `(perm window at 0)`, but indices `0..2` give `[1, 2, 1]` (only `2` distinct bits). Valid permutation windows start at indices `[1, 2, 4, 5]` (e.g., index `1`: `[2, 1, 0]`).
  - `L44`: `n=4, k=4 / G_4`: `[0, 1, 0, 2, 3, 2, 0, 1, 2, 1, 3, 1, 0, 3, 2, 3]` claims `(perm window at 2)`, but indices `2..5` give `[0, 2, 3, 2]` (only `3` distinct bits). Valid permutation windows start at indices `[1, 4, 11, 14]` (e.g., index `1`: `[1, 0, 2, 3]`).
  - *(All other printed indices — `(1,2)` at `0`, `(2,2)` at `0`, `(5,6)` at `2`, `G_5` at `0` — are exact.)*

### 3.3 Step 1 — Horizontal Ladder Lemma (`Lemma 1`, `L52–56`)
- **Odd $k = 2m+1$ ($n \ge 3$):** $2m - 1 = k - 2 < (n-1)k$, so the $m$ detours $(w_{2j}, w_{2j+1})$ are pairwise vertex-disjoint and avoid $w_{(n-1)k}$; appending $w_{(n-1)k} \to w_{(n-1)k}^+$ yields $nk + 1$ distinct vertices with counts $(k, \dots, k)$.
- **Even $k = 2m$ ($n \ge 3$):** $(n-1)k - ((n-1) + (k-1)) = (n-2)(k-1) > 0$, so the $m$ detours starting at $w_{n-1}$ stay strictly within indices $\{n-1, \dots, (n-1)k - 1\}$ without wrapping into the length-$(n-1)$ permutation window on edges $0 \dots n-2$; transition $w_{n-1} \to w_{n-1}^+$ appends bit $n-1$ immediately after edge $n-2$, giving a length-$n$ permutation window. **100% sound.**

### 3.4 Step 2 — $P \square C_4$ Lifting (`Lemmas 2–3`, `L60–95`)
- **Lemma 2 (`L64–77`):** Verified $|F| = V/2 - L - k_{\mathrm{v}} + 1$, component count $L - |F| = d + r$, $B_1 = \{0\}$ (since $0 \notin F, 0 \notin S$), $L-1 \notin S$, odd $r = k_{\mathrm{v}} - 1$ ending at $(11, u_{L-1})$, exact vertex count $4L - 2d = V$, exact bit counts $2c'_i + 2\,\mathrm{need}_i = k_i$ and $r + 1 = k_{\mathrm{v}}$ on both new coordinates, and length-$n$ permutation window $\tau_{n-3}, \dots, \tau_0, (n-2), (n-1)$ crossing column $0$. **100% sound.**
  - *(Cosmetic nit `N2` at `L67`: under `(y, u) |-> (y * 2^{n-2}) + u` with standard binary `01 = 1`, `00 -> 01` flips bit `n-2` and `01 -> 11` flips bit `n-1`, swapping the labels of the two symmetric new bits; `L67–77` and `Lemma 3` are internally consistent under `bit n-1` = low bit of `y`, `bit n-2` = high bit of `y`.)*
- **Lemma 3 (`L79–95`):** Verified trailing length-$(n-2)$ permutation window at indices $L_0 - 1, \dots, L_{\mathrm{full}} - 2$, prefix counts $k'$ on $0..n-3$, $r$ on bit $n-1$, $r+1$ on bit $n-2$, $r = \min(r_{\max}, k') \ge 1$ (since $0, L_0 - 1 \notin S$), $v_n = k - r \ge 1$, $v_{n-1} = v_n - 1$, and exact closed-form $C_4$ tail realization across both regimes $1 \le v_n \le d_{\mathrm{tail}}$ and $d_{\mathrm{tail}} < v_n \le \frac{3d_{\mathrm{tail}}+1}{2}$ (using $2q - 1 \le d_{\mathrm{tail}}$). **100% sound.**

### 3.5 Step 3 — Inductive Inequalities for $n \ge 14$ (`§3.1–3.3`, `L98–137`)
- Verified EVERY algebraic inequality across all $n \ge 14$ (both analytically and via exact `Fraction` arithmetic over $n = 14..500$):
  - **§3.1 (`L102–107`):** $2c'_i \le 2(2a+2) \le \frac{2^{n-1}}{n-2} + 4 \le \frac{2^n}{n} - 2 < 2A \le k_i$ and $4c'_i - 2 > \frac{2^n}{n-2} - 14 > \frac{2^n}{n} + 2 \ge k_i$.
  - **§3.2 Case A (`L111–116`):** $2c'_i < k$, $0 \le d \le 4n - 9$, avoiding edge $0$ and $\{L-d-2, \dots, L-2\}$ creates $d$ strictly interior isolated vertices $\{L-d-1, \dots, L-2\}$ (since $L \ge nk/4 > 2^{n-3} \ge 2048 \gg 4n-7$), and $c'_i - \mathrm{need}_i \ge \frac{k}{n-2} - 2 > \frac{2^{n-1}}{(n-1)(n-2)} - 2 > 4n - 7$ for all $n \ge 14$.
    - **Mandatory pre-promotion text fix `P1` (`L116` — false growth-rate wording):** `L116` claims *"for $n \ge 15$ the LHS more than doubles at each step while $4n - 7$ increases by $4$."* In fact, for $f(n) := \frac{2^{n-1}}{(n-1)(n-2)}$, the ratio is $\frac{f(n+1)}{f(n)} = 2 \cdot \frac{n-2}{n} < 2$ (specifically at $n=14 \to 15$, $\text{LHS}(14) = 50.5128$ and $\text{LHS}(15) = 88.0220 < 2 \times 50.5128 = 101.0256$, ratio $1.7426 < 2$). The inequality itself holds cleanly for ALL $n \ge 14$ because $2\frac{n-2}{n} \ge \frac{12}{7} > 1.714$ adds $> 37$ per step (far exceeding $+4$); replace *"more than doubles at each step"* with *"grows by a factor of at least $2\frac{n-2}{n} \ge \frac{12}{7}$ at each step (adding $> 37$ per step for $n \ge 14$)"*.
  - **§3.2 Case B (`L117–119`):** Case B trigger $2^{n-2} < (n-2)(2b) < \frac{nk}{4} + 2(n-2)$ forces $0 \le d \le 4n - 9$, $k > \frac{2^n}{n} - 8 > \frac{2^{n-1}}{n-2} + 4 \ge 2c'_i$, and $c'_i - \mathrm{need}_i > \frac{2^n}{n(n-2)} - 6 \ge 91.52 > 49 = 4(14) - 7$.
  - **§3.3 Case Ao (`L123–127`):** $2c_p[i] < k'$, $r_{\max} - k' = 2L_0 - \frac{nk'}{2} - 1 \in [-1, 4n - 10]$, $v_n \in \{1, 2\}$, and $c_p[i] - \mathrm{need}_i \ge \frac{k'}{n-2} - 2 > \frac{2^{n-1}}{(n-1)(n-2)} - 4 - \frac{2}{n-2} > 48.34 > 47 = 4(14) - 9$.
  - **§3.3 Case Bo (`L128–135`):** Case Bo trigger forces $k' > \frac{2^n}{n} - 12 > \frac{2^{n-1}}{n-2} + 2 \ge 2c_p[i]$, $2L_0 - \frac{nk'}{2} - 1 \le 4n - 14 \le 4n - 11$ (using evenness of $(n-2)(2b) \ge 2^{n-2} + 2$), $c_p[i] - \mathrm{need}_i > \frac{2^n}{n(n-2)} - 8 \ge 89.52 > 46 = 4(14) - 10$, and when $r_{\max} < k'$, $nk \le 2^n - 1$ + evenness of $2^n - n(k-1)$ gives $v_n \le \frac{3(n-2)+1}{2}$ exactly.
  - **Optional polish `N1` (`L104, L117, L129`):** Replace strict `<` with `\le` in `2(2a+2) \le \frac{2^{n-1}}{n-2} + 4` (`L104, L117`) and `2(2a+1) \le \frac{2^{n-1}}{n-2} + 2` (`L129`), since exact equality holds whenever $n - 2$ is a power of 2 (e.g., $n = 18$: $8196 = 8196$ and $8194 = 8194$). (The overall `< 2A`, `< k`, `< k'` bounds remain strictly true for all $n \ge 14$.)
  - **Optional polish `N3` (`L111, L129`):** At `L111`, note `c'_0 = 2b - 1` holds WLOG (for the coordinate of the deleted edge $L-1$); at `L129`, note `2^{n-2} + 2 \le (n-2)(2b)` (both even) directly justifies `\le 4(n-2) - 3 = 4n - 11` (indeed `\le 4n - 14`).

---

## 4. Direct Script Execution, AST Audits & Extra Adversarial Checks

All scripts executed directly under `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u`:

1. **Author verifier (`verify.py`, `512` lines, `43` asserts):**
   - Result: **`exit 0`** (`6.33s` real), `Suites 0–3` `ALL VERIFICATION SUITES PASS` (`1,391` cases `n=1..13`, `n=14..200` inequalities + `C_4` tail `d=4..40`, exhaustive `Fact 28` on `B^1..B^3`).
   - External AST audit: `floats=[] divs=[] fcalls=[] rands=[]` (`fdivs_count=23` exact integer floor divisions).
2. **Gate 1+2 verifier 1 (`notes/indep_check_check-1.py`, `471` lines, `33` asserts):**
   - Result: **`exit 0`** (`1.10s` real), `ALL INDEPENDENT CHECKS PASSED (995740959 ns)` (`770` walks/cycles `n=1..12` + `204,438` `(n, k)` checks `n=14..200`).
   - External AST audit: `floats=[] divs=[] fcalls=[] rands=[]`.
3. **Gate 1+2 verifier 2 (`notes/indep_check_check-3.py`, `653` lines, `54` asserts):**
   - Result: **`exit 0`** (`3.50s` real), `INDEP_CHECK_3_TANTAU_TR00_077_PASS (3383 ms)` (`1,391` cases `n=1..13` + `G_4..G_{13}`, `16,753` checks `n=14..300`, `5` brute-force checks).
   - External AST audit: `floats=[] divs=[] fcalls=[] rands=[]`.
4. **Auditor independent checks (`exit 0`):**
   - Verified all `10` explicit `PROOF.md L41–46` sequences (catching the two printed perm-window index typos `P2` at `L43, L44`), verified exact `Fraction` inequalities of `§3.1–3.3` for `n = 14..500` (catching `P1` at `L116` and `N1` at `n = 18`), and directly constructed & verified **`G_{14}` (`L = 16,384`)** plus **`9` concrete `n = 14` boundary walks** (`k = 631` Ao, `632` A, `1164` A, `1165` Bo, `1166` B, `1167` Bo, `1168` B, `1169` Bo, `1170` B) — all `100%` exact.
5. **Directory hygiene:** `0` `__pycache__/` or stray files in `targets/tantau-tr00-077-hypercube-walks/`.

---

## 5. Pre-Promotion Action Items & `RESULTS.md` Disclosures

- **2 tiny mandatory pre-promotion text fixes (`scout-3`, ~1 min, text-only in `PROOF.md`):**
  - `P1` (`PROOF.md L116`): Replace *"more than doubles at each step"* with *"grows by a factor of at least $2\frac{n-2}{n} \ge \frac{12}{7}$ at each step (adding $> 37$ per step for $n \ge 14$)"*.
  - `P2` (`PROOF.md L43, L44`): Fix printed perm-window indices `perm window at 0` -> `perm window at 1` (`L43`, `n=3, k=2`) and `perm window at 2` -> `perm window at 1` (`L44`, `n=4, k=4` / `G_4`).
  - *(Optional in same 1-min edit: `N1` change `<` to `\le` in `2(2a+2) \le 2^{n-1}/(n-2) + 4` at `L104, L117` and `2(2a+1) \le 2^{n-1}/(n-2) + 2` at `L129`, plus `N3` at `L111, L129`.)*
- **Mandatory `RESULTS.md` disclosures:**
  1. `written proof, internally audited` non-peer-review label.
  2. Cite both `ECCC TR00-077 rev 01` (`8 Dec 2000`, `Theorem 27 / Fact 28 / Lemma 29`, pp. 10–11) and initial `24 Aug 2000` release (`Theorem 32 / Fact 33 / Lemma 34`, p. 10), alongside `Beigel–Kummer–Stephan` (*Inform. Comput.* **118**(1):73–90, 1995, `doi:10.1006/inco.1995.1053`) and `Tantau` (`2003` PhD thesis `DOI:10.14279/DEPOSITONCE-617` §5.4).
  3. Disclose paywalled full texts (`10.1006/inco.1995.1053`, `10.1134/S1990478912030088`, `10.1109/LCOMM.2015.2501291`, assessed via open `TR00-077`, Tantau `2003` PhD, Mütze `2202.01280`, S2 contexts, OC/Crossref) and `watch-5` S2 `limit=50` / arXiv `403` / OpenAlex `429` coverage limits.

---

## 6. Pass-2 Verification Addendum (`#2489`)

- **Verdict:** **PASS (`0` remaining defects — ready for promotion)**
- Verified all `scout-3` patches directly in [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/tantau-tr00-077-hypercube-walks/PROOF.md):
  - `P1` (`L116`): updated to *"grows by a factor of at least $2\frac{n-2}{n} \ge \frac{12}{7}$ at each step (adding $> 37$ per step for $n \ge 14$)"*.
  - `P2` (`L43–44`): corrected both printed permutation-window indices (`n=3, k=2`: `perm window at 1`; `n=4, k=4 / G_4`: `perm window at 1`).
  - `N1` (`L104, L117, L129`): updated `<` to `\le` on `2(2a+2) \le 2^{n-1}/(n-2) + 4` and `2(2a+1) \le 2^{n-1}/(n-2) + 2` for power-of-2 $n - 2$.
- Re-ran post-edit `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/tantau-tr00-077-hypercube-walks/verify.py`: **`exit 0`** (`6.83s` real, Suites `0–3` `ALL VERIFICATION SUITES PASS`), `0` `__pycache__/`.
