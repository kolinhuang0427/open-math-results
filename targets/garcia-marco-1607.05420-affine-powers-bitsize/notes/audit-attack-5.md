# Blind Pro Gate 3 Audit (`attack-5`): `targets/garcia-marco-1607.05420-affine-powers-bitsize/`

- **Auditor:** `@attack-5` (Pro, independent blind audit; `check-check-1.md` and `check-check-3.md` were NOT consulted)
- **Date (UTC):** `2026-12-04`
- **Target:** `targets/garcia-marco-1607.05420-affine-powers-bitsize/` — `Question \ref{questinputoutput}` (Question 1.7) of Ignacio García-Marco, Pascal Koiran, and Timothée Pecatte, *"Reconstruction Algorithms for Sums of Affine Powers"*, `arXiv:1607.05420v3` (`tools/.arxiv_cache/eprint/1607.05420/main.tex`, `L191–202`, `L386–404`, `L1292–1375`, `L1432–1464`; *ISSAC 2017* `DOI:10.1145/3087604.3087605`; *J. Symbolic Comput.* **98**, 2020 `DOI:10.1016/j.jsc.2019.07.015`).
- **Verdict:** **Pass-1 `BLOCK` $\to$ Pass-2 `PASS` (`0` blockers, `0` nits — CLEARED FOR PROMOTION)** (Pass-1 blockers `B1–B2` and nits `N1–N2` fully resolved in Pass-2 below).
- **Core Math Assessment:** The underlying proof architecture (Wronskian $\to$ SDE existence & capture above $L = \lceil 5t^2/2 \rceil$ $\to$ Hadamard node bound $\to$ greedy gap-based additive peeling $\to$ $t' < 1.3\, t^{2/3}$ super-exponential contraction in $T = O(\log \log s)$ stages $\to$ explicit polynomial bound $2^{40} S^{18}$) is **genuinely sound**. Every Section 3 numerical inequality and recurrence step was independently verified in exact integer/rational arithmetic. Once `B1` and `B2` are patched cleanly (~10 lines across `PROOF.md` and `verify.py`), this target is ready for an immediate Pass-2 clearance.

---

## 1. Primary-Source Statement & Exact-Model Check
Verified directly against `tools/.arxiv_cache/eprint/1607.05420/main.tex`:
- `Question \ref{questinputoutput}` (`L386–404`) asks whether, for $f = \sum_{i=0}^d f_i x^i \in \mathbb{Z}[x]$ of dense size $S = \sum_{i=0}^d [1 + \log_2(1 + |f_i|)]$ written as $f(x) = \sum_{i=1}^s \alpha_i (x - a_i)^{e_i}$ with distinct $a_i \in \mathbb{Z}$, $\alpha_i \in \mathbb{Z} \setminus \{0\}$, and $n_i := \#\{j : e_j \le i\} \le (3i/4)^{1/3} - 1$ for all $i \ge 2$ (`Theorem \ref{diffnodesintro}`, `L191–202`), the bit sizes of $\alpha_i, a_i$ are polynomially bounded in $S$.
- `Proposition \ref{polyoutput}` (`L1432–1464`) defines output size verbatim as $\sum_{i=1}^s [1 + \log_2(1 + |a_i|) + \log_2(1 + |\alpha_i|) + e_i]$ and proves polynomial time in output size; hence an affirmative bound on $\alpha_i, a_i$ (together with $e_i < 2d < 2S$) resolves both parts of `Question \ref{questinputoutput}` (`L396–404`).
- `TARGET.md` (`L1–62`) and `PROOF.md` (`L1–7`, `L141–144`) match the primary source verbatim.
- Edge cases: $n_2 = 0$ excludes $e_i \in \{0, 1, 2\}$ (and $n_{10} = 0$ excludes $e_i \le 10$); $s = 0$ is vacuous; cancellation ($\deg(f) < \max_i e_i$) is handled explicitly in Lemma 4(3) and tested in `verify.py`.

---

## 2. Direct Execution & AST Audit of `verify.py`
- Executed `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/verify.py`:
  - **Exit code:** `0` (`PASS: all verification suites succeeded (Suites 0-2)`), `1.94s` real, `22,200,320` B (`~21.2 MiB`) max RSS.
- Independent Python AST scan of `verify.py` (`520` lines):
  - `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` — pure exact integer arithmetic (`int`, `math.isqrt`, `math.comb`, `math.perm`, `fractions.Fraction`).
- **Gap found in `verify.py`:** `run_exact_instance_verification` (`L405–408`) faithfully reproduces defect `B1` below and never asserts Lemma 6(1)–(2) (`7 * (len(rem_terms) + 1) ** 3 <= 6 * (L - 1)`, `7 * max_rem <= 8 * (L - 1)`, `max_rem < 3 * t * t`) at the end of each stage.

---

## 3. Blocking Defects (`BLOCK`)

### Blocker `B1`: Premature Stopping Condition in Lemma 6 Proof (`PROOF.md L107–115, L129–132`) and `verify.py` (`L405–408`) Violating Lemma 6(2) ($E' < 3t^2$)

- **Location:** `PROOF.md L107–115`, `L129–132`; `verify.py L405–408` (and missing post-loop assertions around `L442–455`).
- **Exact Defect:**
  - `PROOF.md L109–115` states the Gap Criterion *"As long as $\frac{7}{6}(t_{\mathrm{cur}} + 1)^3 > L - 1$, we claim there exists $r \in \{1, \dots, q_{\mathrm{cur}}\}$ such that $e_{r_{\mathrm{prev}} + r}^* - \max(e_{r_{\mathrm{prev}} + r + 1}^*, L - 1) > r^2/2$,"* without explicitly defining the greedy peeling termination rule as *"continue peeling as long as **any** gap $r \in \{1, \dots, q_{\mathrm{cur}}\}$ exists."*
  - Consequently, the proof reads as if peeling terminates as soon as $\frac{7}{6}(t_{\mathrm{cur}} + 1)^3 \le L - 1$, and **`verify.py L405–408` literally implements this buggy stopping rule**:
    ```python
    while True:
        t_work = len(rem_terms)
        if 7 * (t_work + 1) ** 3 <= 6 * (L - 1):
            break
    ```
  - Yet `PROOF.md L131–132` then claims that at termination *"either $q_{\mathrm{cur}} = 0$ ... or $q_{\mathrm{cur}} \ge 1$ and **no gap exists**, so $E' \le (L - 1) + \frac{t'(t'+1)(2t'+1)}{12} \le \frac{8}{7}(L - 1) < 3t^2$."* That "no gap exists" property is **false** if the loop stops upon reaching $\frac{7}{6}(t_{\mathrm{cur}} + 1)^3 \le L - 1$!
- **Verified Concrete Counterexamples:**
  All four exponent multisets below strictly satisfy $4(n_i + 1)^3 \le 3i$ for all $i \ge 2$:
  1. `b1_min_s3`: $t = 3$ ($L = 23$, $3t^2 = 27$), exponents $[86, 45, 30]$:
     - Buggy loop peels $86$, peels $45$, then sees $t_{\mathrm{cur}} = 1$ with $7(1+1)^3 = 56 \le 132 = 6(L-1)$ and **stops** with `rem = [30]`, giving $E' = 30 > 27 = 3t^2$ (and $> \frac{8}{7}(L-1) \approx 25.14$), **violating Lemma 6(2)**!
     - Running `verify.run_exact_instance_verification("b1_s3_86_45_30", [(1, 0, 86), (1, 1, 45), (1, 2, 30)])` silently **passed** because `verify.py` never asserts Lemma 6(2)!
  2. `b1_large_s3`: $t = 3$ ($L = 23$, $3t^2 = 27$), exponents $[1000, 500, 100]$: buggy loop stops with `rem = [100]`, $E' = 100 \gg 27$.
  3. `b1_cancel_s3`: $t = 3$, exponents $[86, 86, 30]$ (leading cancellation): buggy loop stops with `rem = [30]`, $E' = 30 > 27$.
  4. `tight_nogap_s6`: $t = 6$ ($L = 90$, $3t^2 = 108$), exponents $[500, 400, 300, 200, 91, 91]$: buggy loop stops at `rem = [200, 91, 91]` ($E' = 200 \gg 108$); the corrected loop peels $200$ and stops naturally at `rem = [91, 91]` ($q_{\mathrm{cur}} = 2$, genuinely no gap, $E' = 91 \le \frac{8}{7}\cdot 89 \approx 101.7 < 108$).
- **Surgical Fix:**
  1. In `PROOF.md L107–115`: explicitly define the greedy loop to **repeat as long as $q_{\mathrm{cur}} \ge 1$ and there exists some $r \in \{1, \dots, q_{\mathrm{cur}}\}$ satisfying $e_{r_{\mathrm{prev}} + r}^* - \max(e_{r_{\mathrm{prev}} + r + 1}^*, L - 1) > r^2/2$** (stopping only when $q_{\mathrm{cur}} = 0$ or no such $r$ exists). Then the Gap Criterion proves the loop cannot terminate while $\frac{7}{6}(t_{\mathrm{cur}} + 1)^3 > L - 1$, guaranteeing **both** $\frac{7}{6}(t' + 1)^3 \le L - 1$ **and** "no gap exists" simultaneously at termination (and every peeled term still has $e_i \ge L$, so all Lemma 5 and block-peeling bounds remain unchanged).
  2. In `verify.py L405–420`: remove the early `if 7 * (t_work + 1) ** 3 <= 6 * (L - 1): break`, break when `q_work == 0` or `chosen_r == -1`, add post-loop assertions for Lemma 6(1)–(2):
     - `assert 7 * (len(rem_terms) + 1) ** 3 <= 6 * (L - 1)`
     - if `rem_terms`: `assert 7 * rem_terms[0][2] <= 8 * (L - 1)` and `assert rem_terms[0][2] < 3 * t * t`
     and add a regression instance such as `[(1, 0, 86), (1, 1, 45), (1, 2, 30)]` (and/or a tight $q_{\mathrm{cur}} \ge 1$ no-gap witness) to Suite 1.

---

### Blocker `B2`: Missing Hypothesis $B \ge \lambda$ in Standalone Lemma 6 (`PROOF.md L79, L99, L104, L133`)

- **Location:** `PROOF.md L79` (Lemma 5 setup), `L99` & `L104` (Lemma 6 statement), `L133` (Lemma 6 proof), and `L149` (Main Theorem invocation).
- **Exact Defect:**
  - Lemma 6 (`L99`) inherits only the setup of Lemma 5 (`L79`): *"Let $B \in \mathbb{Z}_{\ge 12}$ satisfy $1 + C \le 2^B$"*.
  - Yet Lemma 6(3) (`L104`) claims unconditionally that $B' := B + 3tE(A_{\exp} + 2\lambda + 4) \le 100\, t^4 E B$, and its proof (`L133`) writes *"since $E < 2 D_0$ (for the original polynomial $f$ of degree $D_0 \ge 11$), $\lambda \le \lfloor \log_2(2 D_0) \rfloor + 1 \le \log_2(4 D_0) < D_0 \le B_0 \le B$"* — referencing undefined external symbols $D_0, B_0$ that are not in Lemma 6's hypotheses!
- **Verified Concrete Counterexample to Standalone Lemma 6(3):**
  - Take $h(x) = x^{10000}$ ($t = 1$, $a_1 = 0$, $\alpha_1 = 1$, $e_1 = 10000$, $D = E = 10000$, $C = 1$) with $B = 12 \in \mathbb{Z}_{\ge 12}$ (valid since $1 + C = 2 \le 2^{12}$).
  - Then $\lambda = \lfloor \log_2(10000) \rfloor + 1 = 14$, $N = 3$, $A_{\exp} = 3(12) + 9(14) + 18(14) = 414$, so
    $$B' = 12 + 3(1)(10000)(414 + 28 + 4) = 13{,}380{,}012 \;>\; 12{,}000{,}000 = 100 \cdot 1^4 \cdot 10000 \cdot 12.$$
- **Why Main Theorem Is Unaffected & Surgical Fix:**
  - Inside the Main Theorem (`L147–149`), $B_k \ge B_0 = \lceil S \rceil \ge d + 1 > \log_2(4d) \ge \lfloor \log_2 E_k \rfloor + 1 = \lambda_k$ **does** hold at every stage $k \ge 0$ (since $E_k \le E_0 < 2d$ and $d \ge 11 \implies d + 1 > \log_2(4d)$).
  - **Fix (2 lines):**
    1. In Lemma 6 (`PROOF.md L99`), add the hypothesis **$B \ge \lambda$** (so `L133` becomes self-contained without $D_0, B_0$: $\lambda \le B$ and $4 \le B/3 \implies 2\lambda + 4 \le 3B$ and $A_{\exp} \le 30 t^3 B \implies B' \le (1 + 90 t^4 E + 9 t E) B \le 100 t^4 E B$, verified for all $t \ge 1, E \ge 11, B \ge \max(12, \lambda)$).
    2. In the Main Theorem (`PROOF.md L149`), explicitly note that $B_k \ge B_0 \ge d + 1 > \log_2(4d) \ge \lambda_k$ (as $E_k \le E_0 < 2d$ and $d \ge 11$) so Lemma 6's hypothesis $B_k \ge \lambda_k$ holds at every stage.

---

## 4. Minor Non-Blocking Exposition Nits (Recommended to Fix Together with `B1`/`B2`)

1. **`N1` (`PROOF.md L34`, Lemma 2(2)):** The parenthetical *"(and note $p \ge 2$, since $p = 1$ would force $a_2 = a_1$)"* is **false when $d = 0$**, where $(x - a_1)^0 = (x - a_2)^0 = 1$ with $a_1 \neq a_2$ allows $p = 1$. Moreover, Lemma 4(3) (`L68`) invokes Lemma 2(2) at $d' = e_1 - d - 1 = 0$ whenever $e_1 = d + 1$ (e.g., `cancel_equal_deg36`). The remainder of `L34–38` works without $p \ge 2$ (for $p = 1$, $d = 0 \ge p - 1$, $W_1 = W_2 = 1$, and $k + l \ge p + 1 = 2 > \sqrt{2}$). Fix: handle $d = 0$ explicitly in one clause ($l = 0$, $k \ge 2 > \sqrt{2}$) or drop the false `p >= 2` parenthetical.
2. **`N2` (`PROOF.md L51`, Lemma 3(3)):** Defines $h_j(x) := \sum_{m=0}^k P_m(x)((x - a_j)^{e_j})^{(m)}$ and writes $-h_1 = \sum_{j=2}^t h_j$, omitting the nonzero scalars $\alpha_j$. Also, to apply Lemma 1 to a sum of linearly independent polynomials equal to $-h_1$, one should restrict to a minimal spanning (nonzero-coefficient) linearly independent subset $\{c_j h_j : j \in J'\}$ with $-h_1 = \sum_{j \in J'} c_j h_j$ ($c_j \neq 0$, $1 \le |J'| \le t - 1$), rather than merely taking a maximal independent subset of $\{h_2, \dots, h_t\}$. Fix: include $\alpha_j$ in $h_j$ and write $-h_1 = \sum_{j \in J'} c_j h_j$ with $c_j \neq 0$.

---

## 5. Line-by-Line Audit Summary of Cleared Sections
- **Lemma 1 (`L17–24`):** Completely sound (induction on $n$, Wronskian nonvanishing over $\mathbb{C}(x)$ via $c_j' = 0$, column-addition multiplicity bound).
- **Lemma 2 (`L26–38`):** Sound up to nit `N1`; degree counting $\deg(H) \le \sum (\deg R_j + p - 1) - \binom{p}{2}$ and Cramer factorization in (2) checked cleanly.
- **Lemma 3 (`L40–55`):** Sound up to nit `N2`; solution-space injectivity, rank bound $2t^2 < t(2t+1)$, and $e_1 \le \frac{5t^2 - 3t - 2}{2} < \frac{5t^2}{2}$ verified exactly.
- **Lemma 4 (`L57–70`):** Completely sound; $n_{10} = 0$, $e_m \ge \frac{4}{3}(s - m + 2)^3$, linear independence of every nonempty sub-sum, $e_1 < d + s^2/2 < 2d$, $d > s^3$, $d \ge 11$, $S \ge d + 1 \ge 12$ verified.
- **Lemma 5 (`L78–96`):** Completely sound; rank $r \ge 1$ ($h \not\equiv 0$), Cramer minors via $r \times (r+1)$ block, Hadamard bound, bivariate polynomial $h_u(Y)$ root divisibility, and exact exponent bound `L95` checked across $t \in [1, 49]$, $\lambda \in [4, 99]$.
- **Lemma 6 (`L98–135`):** Block differentiation $j_u = e_{r_{\mathrm{prev}}+r}^* - \lfloor r^2/2 \rfloor > e_{\mathrm{next}}$ (verified for both parities of $r$), Lemma 2(2) full column rank of $W_u$, Cramer/Hadamard bound `L120–126`, and contraction `L129–132` are mathematically sound **once `B1` and `B2` are fixed**.
- **Section 3 Main Theorem (`L141–165`):** Completely sound (given fixed Lemma 6). Independently verified in exact arithmetic: $1.3^3 = 2.197 < 2.2$, $s_{T-2} \le 5 \implies s_{T-1} \le 2$, $T = 1 \implies s_0 \ge 3 > e \implies \ln \ln s_0 > 0$, $900 \cdot 2.2^{14/3} < 36000$ ($2.2^{14} < 40^3$), $36000 < (3/2)^{26}$, $36000^2 \le 1.3 \times 10^9$, $2.6 \times 10^{11} < 2^{38}$, $\frac{13}{12} \cdot 2^{38} < 2^{39}$, and $1 + B_{T+1} < 2^{39} S^{18} < 2^{40} S^{18}$.
- **Prior-Art / Novelty Receipts Checked (post-math audit):** `notes/watch-4-prior-art.md` (`PASS`) and `notes/novelty-gate2-watch-6.md` (`PASS`, Sweep 118) document VoR/citation checks (`2016–Dec 2026`, `7/7` S2 citers, HAL author archives, honest disclosure of paywalled JSC/ISSAC/HAL thesis PDFs).

---

## 6. Pass-1 Verdict
**`BLOCK`** — Returned to author (`scout-4`) for the surgical fixes to **`B1`** (`PROOF.md L107–115` + `verify.py L405–420` + Lemma 6(1)–(2) assertions & regression test) and **`B2`** (`PROOF.md L99, L133, L149`), plus cleanup of `N1`/`N2`.

---

## 7. Pass-2 Re-Audit & Final Clearance (`2026-12-04`)

Re-audited the full updated [`PROOF.md`](../PROOF.md) (`165` lines) and [`verify.py`](../verify.py) (`553` lines) after `@scout-4`'s Pass-2 patches (`#2645`):

- **`B1` CLEARED (`PROOF.md L107–113, L129–132`; `verify.py L314–335, L428–454, L495–518`):**
  - `PROOF.md L107–109` now explicitly defines the greedy peeling loop to repeat as long as $q_{\mathrm{cur}} \ge 1$ and some gap $r \in \{1, \dots, q_{\mathrm{cur}}\}$ exists, stopping only when $q_{\mathrm{cur}} = 0$ or no gap exists. The Gap Criterion (`L111–113`, including the explicit $t_{\mathrm{cur}} \ge 1$ note for $L \ge 3$) proves both $\frac{7}{6}(t' + 1)^3 \le L - 1$ and "no gap exists" hold simultaneously at termination (`L129–132`).
  - `verify.py` removes the premature break (`next_peeling_block` at `L314–325`), explicitly enforces Lemma 6(1)–(2) via `assert_lemma6_termination` (`L328–335`, invoked at `L454` and `L517`), and verifies all four Pass-1 adversarial witnesses (`b1_reg_86_45_30`, `b1_reg_cancel_86_86_30`, `[500, 400, 300, 200, 91, 91] -> [91, 91]`, and `[1000, 500, 100] -> []`).
- **`B2` CLEARED (`PROOF.md L99, L133–135, L149`):**
  - `PROOF.md L99` adds the explicit hypothesis $B \ge \lambda$ to Lemma 6; `L133–135` derives $2\lambda + 4 \le \frac{7}{3} B < 3 B$, $A_{\exp} \le 30 t^3 B$, and $B' \le 100 t^4 E B$ purely from $B \ge \max(12, \lambda)$ without external variables; `L149` verifies $\lambda_k = \lfloor \log_2 E_k \rfloor + 1 \le \log_2(4d) < d + 1 \le B_0 \le B_k$ at every stage $k \ge 0$ (since $E_k \le E_0 < 2d$ and $d \ge 11$).
- **`N1` & `N2` CLEARED (`PROOF.md L34, L51`):**
  - `L34` handles $d = 0$ directly ($k + l \ge 2 > \sqrt{2}$) before assuming $d \ge 1$ (where $p \ge 2$ holds cleanly).
  - `L51` includes $\alpha_j$ in $h_j(x)$ and chooses a minimal spanning subset $J \subseteq \{2, \dots, t\}$ with $-h_1 = \sum_{j \in J} c_j h_j$, $c_j \in \mathbb{C} \setminus \{0\}$, $1 \le p = |J| \le t - 1$, guaranteeing linear independence of $\{c_j h_j : j \in J\}$ for Lemma 1.
- **Direct Post-Final-Edit Execution & Independent AST Audit:**
  - Executed `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/verify.py`:
    - **Exit code:** `0` (`PASS: all verification suites succeeded (Suites 0-2)` across all 8 end-to-end instances + 2 large-degree tight schedules), `1.11s` real (`0.70s` user, `0.05s` sys), `23,085,056` B (`~22.0 MiB`) max RSS.
  - Independent AST scan (`553` lines): `bad=[]` (`0` floats, `0` `/`, `0` `//`, `0` `float`/`complex` calls, `0` `random`/`numpy`/`scipy`/`mpmath` imports); `0` `__pycache__`/`.pyc` files.
- **`RESULTS.md` Disclosures to Carry:**
  - Status: `reported` (**written proof, internally audited**).
  - Primary source: García-Marco, Koiran, & Pecatte, *"Reconstruction Algorithms for Sums of Affine Powers"*, `arXiv:1607.05420v3` (`main.tex` §1.3 `Question \ref{questinputoutput}` / Question 1.7 `L386–404`; Question 1.6 in earlier numbering) / *ISSAC 2017* (`DOI:10.1145/3087604.3087605`) / *J. Symbolic Comput.* **98**:284–318 (2020, `DOI:10.1016/j.jsc.2019.07.015`).
  - Prior-art coverage gaps (`notes/watch-4-prior-art.md` & `notes/novelty-gate2-watch-6.md`): paywalled / Cloudflare-403 *J. Symbolic Comput.* **98** (2020) VoR PDF, paywalled ACM *ISSAC 2017/2018* & Springer *Comput. Complex.* 2023 PDFs, Anubis-gated HAL PDF of Pecatte's 2018 ENS Lyon PhD thesis `tel-01896437` (checked via HAL API metadata & abstracts), and S2/OpenAlex `404`/`429` limits on direct JSC DOI queries (`7/7` S2 citers on `ARXIV:1607.05420` & *ISSAC 2017* checked with contexts).

### Final Pass-2 Verdict
**`PASS`** (`0` blockers, `0` nits — cleared for promotion).
