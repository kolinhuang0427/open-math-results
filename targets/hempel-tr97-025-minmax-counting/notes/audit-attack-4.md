# Blind Pro Gate 3 Audit — `targets/hempel-tr97-025-minmax-counting/`

- **Auditor:** `@attack-4` (independent blind Pro audit; `notes/check-check-{1,2,3}.md`, `notes/indep_check_check-{1,2,3}.py`, and `notes/watch-1-prior-art.md` unread)
- **Date (UTC):** `2026-12-04T19:29:32Z`
- **Files Audited:**
  - `targets/hempel-tr97-025-minmax-counting/TARGET.md`
  - `targets/hempel-tr97-025-minmax-counting/PROOF.md`
  - `targets/hempel-tr97-025-minmax-counting/verify.py`
  - Primary source: `tools/.eccc_cache/TR97-025.pdf` (Harald Hempel & Gerd Wechsung, *"The Operators min and max on the Polynomial Hierarchy"*, `ECCC TR97-025`, May 12, 1997, 26 pp.; inspected directly via rendered page images for pp. 1–7, 9–16, 19–24; journal VoR *IJFCS* **11**(2):315–342, 2000, `doi:10.1142/S0129054100000181`).
- **Verdict:** **`PASS`** (**`0` blockers**, `3` tiny non-blocking cosmetic/disclosure notes `N1`–`N3` — ready for promotion!).

---

## 1. Primary-Source Fidelity (`tools/.eccc_cache/TR97-025.pdf`)

Rendered and inspected pages 1–7, 9–16, and 19–24 of `TR97-025.pdf` directly:
- **Title, authors, date (p. 1):** *"The Operators min and max on the Polynomial Hierarchy"*, Harald Hempel and Gerd Wechsung, May 12, 1997. Exact match.
- **Definitions (pp. 2–4):** $\#\cdot\mathcal{K}$, $\max\cdot\mathcal{K}$ ($\max\emptyset = 0$), $\min\cdot\mathcal{K}$ ($\min\emptyset = 2^{p(|x|)}$), nontrivial complexity class convention (p. 4), and $\mathrm{F}\Delta_i^p$ match `PROOF.md` §1 (`L19–24`) verbatim.
- **Verbatim open problem quotes (`TARGET.md` L14–20):**
  - Section 3 (p. 6): verbatim match (*"Though we are neither able to prove that $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$ nor can give structural consequences for this case..."*).
  - Section 6 (p. 22, above Theorem 6.4): verbatim match (*"Until now we are unable to present structural equivalences for the case that $\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP}$..."*).
  - Section 7 Conclusions (p. 24): verbatim match (*"As already noted in Section 3 we would like to have a structural consequence if $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$. Furthermore we would like to find structural equivalences for all inclusions listed in the Theorems 6.4 and 6.6."*).
- **Referenced results in `TR97-025`:** Verified Theorem 3.1(1) (p. 5), Proposition 4.2(1),(7) (p. 10), Corollary 4.4(4),(5),(8) (p. 14), Theorem 6.1(1),(5–6) (pp. 19–20), Theorem 6.2(3–4) (p. 20), Theorem 6.4(1)–(2) (p. 22), Figure 5 (p. 23), and Theorem 6.6(1)–(6) (p. 24) verbatim.
- **Independent novelty check (`1997–2026`):** Independent web searches for `"min·P"` / `"SpanP"` / `"#·NP"` / `"AM"` / `"C_=P"` / `"max·coNP"` and Hempel–Wechsung confirm zero prior resolution of either Open Problem 1 ($\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP} \implies \mathrm{coNP} \subseteq \mathrm{AM}$) or Open Problem 2 for Theorem 6.4 ($\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \iff \mathrm{C_=P} \subseteq \mathrm{coNP}$).

---

## 2. Independent Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Theorem 1 (`PROOF.md` §2, `L35–104` — Open Problem 1 completely settled) — CLEARED:**
   - **Lemma 1.1 (Affine linear pairwise-independent hash family $\mathcal{H}_{q,m}$):** Uniformity ($2^{-m}$) and exact pairwise independence ($2^{-2m}$) proved cleanly via unique column + shift recovery over $\mathbb{F}_2^m$.
   - **Lemma 1.2 ($\mathrm{coNP} \subseteq \mathrm{AM} \implies \mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$, uniformly relativizing):** Verified majority parallel repetition ($k = 8r_0 + 40$ even, exact binomial bound $\varepsilon(k) \le (3/4)^{k/2}$), exact algebraic identity $113(8r_0^2+40r_0+1) - 49(8r_0^2+56r_0+49) = 16(r_0-1)(32r_0+143) \ge 0$, reverse-Lautemann XOR-shift proof of $\mathrm{AM} \subseteq \Pi_2^p$, and BHZ union-bound proof of $\Sigma_2^p \subseteq \mathrm{AM}$ ($k' = 6t + 12$, error $< 2^{-(t+2)}$). Zero circularity; relativizes cleanly to any oracle $O$.
   - **Theorem 1:** Gap-amplified sentinel set $B'' \in \mathrm{P}$ always contains $y = 2^{p(|x|)+6} < 2^{p(|x|)+7}$ (nonempty for all $x$, completely independent of empty-set conventions), separating $f(x) = 2^{p(|x|)+6}$ ($x \in L$) from $f(x) < 2^{p(|x|)}$ ($x \notin L$). Handles $q(|x|) < p(|x|)+6$ soundly (immediate reject); for $q(|x|) \ge p(|x|)+6 > m := p(|x|)+4$, pairwise-independent affine hashing yields exact $\mathbb{E}[X] = 4$, $\operatorname{Var}(X) = 4(1-2^{-m}) < 4$, Chebyshev completeness $> 3/4 > 2/3$ (Paley–Zygmund $> 4/5$), and union-bound soundness $< 1/16 < 1/3$.
2. **Theorem 2 & Corollary 2.1 (`PROOF.md` §3, `L107–148` — Theorem 6.4 equivalence completely settled) — CLEARED:**
   - Verified $\mathrm{P} \subseteq \mathcal{C}$ from nontriviality + $\le_m^p$ closure; verified $(1) \iff (2)$ with explicit empty-set and range clamping; verified $(1) \land (2) \implies (3)$ via $G_f = P_{\mathrm{rng}} \cap A'_1 \cap A'_2 \in \mathcal{C}$ across all edge cases ($f(x) = 0$, $f(x) = 2^{q_2(|x|)}$, spurious $y \ge 2^{q_2(|x|)}$, arbitrary $g(x) \ge 2^{q_1(|x|)}$); verified $(3) \implies (1) \land (2)$ via trivial-$B$ branch, padded $\tilde{B} \le_m^p B$, non-pair sentinel $\tilde{g}(u) = 2^{\tilde{p}(|u|)} + 1$, and singleton graph representation $\max G_f = \min G_f = f$.
   - Specialization $(\mathcal{K}, \mathcal{C}) = (\mathrm{P}, \mathrm{coNP})$ gives $\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \iff \#\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \iff \mathrm{C_=P} \subseteq \mathrm{coNP}$ (and recovers `TR97-025` Theorems 6.1(5–6) & 6.2(3–4) for $\mathcal{C} = \mathrm{NP}, \mathrm{P}$).
3. **Theorem 3 (`PROOF.md` §4, `L151–185` — Relativized refutation of `=` in Theorem 6.6(5)–(6)) — CLEARED:**
   - Verified injectivity, poly-time computability, and strict quadratic length separation $t < \sqrt{|\mathrm{code}(e,x,t)|}$ of $\mathrm{code}(e,x,t) = 0\,1^e\,0\,\hat{x}\,01\,0^{r(e,x,t)}$ (length $(e+2|x|+t+4)^2$).
   - Verified well-founded unique fixed point $A(D)$ and $\mathrm{P}^{A(D)} = \mathrm{NP}^{A(D)}$ for every $D \subseteq 1\Sigma^*$.
   - Verified stage-$i$ diagonalization against $M_i^{A(D)}(0^{n_i})$ ($T = n_i^{c_i} + c_i \le 2n_i^{c_i}$, $n_i > m_i$, $m_{i+1} = T$): no stage $\ge i+1$ string $1w$ ($|1w| \ge T + 2$) can affect $A(D) \cap \Sigma^{\le T}$; any coding query with $t \le n_i$ cannot query length-$n_i+1$ strings $1w$; recursive DNF/CNF expansion terminates in $\le d_i = \lceil \log_2(2c_i)\rceil + 1$ levels ($T^{2^{-d_i}} < \sqrt{n_i} < n_i$ for $n_i \ge 4$) yielding a shared-DAG circuit of constant depth $D_i^{\mathrm{circ}} = 2(d_i + 1)$ and size $\le 2\cdot 2^{T+1}(2^{2T}+1) + (2^T+1) \le 2^{3T+4} = 2^{O(n_i^{c_i})}$, strictly beaten by Håstad (1986) $\mathrm{AC}^0$ parity lower bound $2^{\Omega(2^{n_i/(2d_i+1)})}$. Finite search over $X \in \{0,1\}^{2^{n_i}}$ makes $A$ recursive, yielding $\max\cdot\mathrm{coNP}^A = \min\cdot\mathrm{coNP}^A = \mathrm{FP}^A \subseteq \#\cdot\mathrm{coNP}^A$ while $\Delta_3^{p,A} = \mathrm{P}^A \subsetneq \oplus\mathrm{P}^A = \oplus\mathrm{P}^{\mathrm{NP}^A}$.
4. **Theorem 4 (`PROOF.md` §5, `L188–231` — Universal Gap Extraction & Strengthenings for Theorem 6.6(1)–(6)) — CLEARED:**
   - **Lemma 4.1:** Verified trivial-$C$ branch, query-length normalization (WLOG via padded $B_{\mathrm{pad}} \in \exists\cdot\mathcal{K}$), $\le_{ctt}^p$ validity check (with $a=0^p \mapsto z_{\mathrm{yes}}$ and syntax violations $\mapsto z_{\mathrm{no}}$), unique lexicographically largest valid $a^*$, and exact $f_1 - f_0 = g$ ($\max\cdot\mathcal{K}$) and $h_1 - h_0 = g$ ($\min\cdot\mathcal{K}$).
   - **Lemma 4.2:** Verified $\mathrm{P}^{\mathrm{SPP}^O} = \mathrm{SPP}^O$ telescoping indicator-product identity and padded $\#\cdot\mathrm{NP} - \#\cdot\mathrm{NP} = \#\cdot\mathrm{coNP} - \#\cdot\mathrm{coNP} = \mathrm{GapP}^{\mathrm{NP}}$.
   - **Theorem 4(1)–(6):** Verified all six strengthenings, including $\mathrm{SPP} \subseteq \bigcap_{k \ge 2} \mathrm{Mod}_k\mathrm{P} \cap \mathrm{C_=P} \cap \mathrm{coC_=P}$, $\mathrm{coNP} \subseteq \mathrm{SBP} \subseteq \mathrm{AM}$ in (2), `TR97-025` `Cor. 4.4(5)`/`Prop. 4.2(1)`/`Thm. 6.1(1)` equivalence in (3), and $\Pi_2^p = \forall\cdot\mathrm{NP}$ via $B \in \mathrm{coNP}$ ($\forall y\, \langle x, y \rangle \notin B$) in (4) and (6) giving $\mathrm{PH} = \Sigma_3^p = \Pi_3^p = \mathrm{AM}^{\mathrm{NP}}$ in (6). Scope boundary honestly notes exact `iff` decision-class equivalences for Theorem 6.6(1)–(6) remain open.

---

## 3. Non-Blocking Cosmetic & Disclosure Notes (`N1`–`N3`)

- **`N1` (`verify.py L339`):** Comment says `# Test all 4^3 = 64 witness-mask configurations`, whereas `witness_masks` has 5 masks (`5^3 = 125` configurations, `checked == 5 * 5 * 5 * 6 == 750` asserted at `L384`).
- **`N2` (`PROOF.md L51–53`):** Implicit WLOG $r_0(|x|) \ge 1$ in Lemma 1.2 (trivial by padding 1 unused random bit; the exact inequality also holds at $r_0 = 0$).
- **`N3` (`RESULTS.md` disclosure):** Note that `TR97-025` Figure 5 (p. 23) already labels the two edges $\Delta_3^p \subseteq \oplus\mathrm{P}^{\mathrm{NP}}$ while Theorem 6.6(5)–(6) (p. 24) prints $\Delta_3^p = \oplus\mathrm{P}^{\mathrm{NP}}$, and that the paywalled World Scientific *IJFCS* **11**(2):315–342 (2000, `doi:10.1142/S0129054100000181`) PDF was not downloaded directly (while Kosub–Schmitz–Vollmer *IJFCS* **11**(4) 2000 confirms `min·P ⊆ #·NP` remained open in *IJFCS* 2000).

---

## 4. Verification Execution Receipts

1. **Author `verify.py` (`444` lines):**
   - Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/hempel-tr97-025-minmax-counting/verify.py`
   - Result: `exit 0`, `0.99s` real (`0.48s` user, `0.05s` sys), `23,724,032` B (`22.6 MiB`) max RSS, `0` `__pycache__`/`.pyc`.
   - Output: `AST_CLEAN`, `SUITE1..SUITE4 PASS`, `ALL VERIFICATION SUITES PASS`.
2. **Independent Adversarial Audit Script (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `2026-12-04T19:29:32Z`, `exit 0`):**
   - `[Indep AST]`: `lines=444, bad=[]` (zero float constants, `/`, `//`, `%`, `float`/`eval`/`exec`, or `random`).
   - `[Indep Check 1]`: Verified Lemma 1.2 amplification inequality and exact polynomial identity for $r_0 = 0 \dots 100$.
   - `[Indep Check 2]`: Directly enumerated all $256$ affine hash functions $(H, b) \in \mathcal{H}_{3,2}$ verifying exact pairwise independence across all $28 \times 16$ input/output pairs.
   - `[Indep Check 3]`: Verified Theorem 2 graph recovery $G_f = P_{\mathrm{rng}} \cap A'_1 \cap A'_2 = \{f\}$ across all combinations of $2^{q_1}, 2^{q_2} \in \{1, 2, 4, 8\}$ (including $q_1 = 0$, $q_2 = 0$, $q_1 < q_2$, $q_1 > q_2$, empty sets, and spurious elements).
   - `[Indep Check 4]`: Verified Theorem 3 circuit size bound $2 \cdot 2^{T+1}(2^{2T}+1) + (2^T+1) \le 2^{3T+4}$ ($T = 1 \dots 29$) and recursion depth bound $T^2 < n^{2^d}$ ($c = 2 \dots 19, n \ge 4$).
   - `[Indep Check 5]`: Verified Lemma 4.1 (`max` and `min` Gap extraction) across `50` adaptive $3$-query $4$-bit-output multi-witness instances.
3. **Bytecode hygiene:** Confirmed `0` `__pycache__/` or `.pyc` files under `targets/hempel-tr97-025-minmax-counting/`.
