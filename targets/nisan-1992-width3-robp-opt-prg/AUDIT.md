# Blind Adversarial Audit Report (Gate 4 — Pass 1 & Pass 2): `targets/nisan-1992-width3-robp-opt-prg`

- **Auditor:** `audit-91` (Pro, strictly blind — read ONLY `CHARTER.md`, `TARGET.md`, `CANDIDATE.md`/`PROOF.md`, `verify.py`, and primary arXiv sources `1806.04256v1` and `1808.06265`; did NOT read `notes/*` or prior transcripts).
- **Pass-1 Date (UTC):** `2026-12-08T19:27Z` -> **FAIL** (4 concrete repairable blockers in §7 Regime 2 / Stage 1 parameters, primary-source citations, and file naming).
- **Pass-2 Date (UTC):** `2026-12-08T19:36Z` -> **PASS** (all 4 Pass-1 blockers and all 3 minor precision notes verified cleanly resolved in `PROOF.md`, `TARGET.md`, and `verify.py`).
- **Final Verdict:** **PASS**

---

## Pass-2 Re-Audit Verification Summary (`PROOF.md` & `verify.py`)

Every blocker and minor precision note from Pass 1 has been independently re-verified line by line against `PROOF.md` (346 lines), `TARGET.md` (44 lines), `verify.py` (871 lines), and the primary arXiv LaTeX sources (`1806.04256v1`, `1808.06265`):

1. **Blocker 1 Resolved (`PROOF.md` L285, L311–313, L323; `verify.py` L763–771, L811–815):**
   - Raised $C = 20 \to C = 64$ (valid in `MRT18` Lemma 7.12 for any constant $C \ge 20$; exact integer $\sqrt{C} = 8$).
   - Verified algebraically and in exact integer arithmetic: for every $\ell \ge 5$,
     $$\frac{1}{4}\left(\frac{C}{4}\right)^\ell = \frac{1}{4}\cdot 16^\ell = \frac{1}{4}\cdot 2^\ell \cdot 8^\ell \ge 8 \cdot 8^\ell = 8 C^{\ell/2}$$
     (tight at $\ell = 5$: $\frac{1}{4}\cdot 32 = 8$). In Regime 1 $\ell_k \ge 11 \ge 5$ and in Regime 2 $\ell_k \ge 8 \ge 5$, so $M_j \ge 8 C^{\ell_k/2}$ and $2(k+1)C^{-\ell_k/2} = 2(k+1)\cdot 8^{-\ell_k} \le \varepsilon/10$ hold uniformly without exception (including the Pass-1 counterexample $n = 2^{64}, \varepsilon = 2^{-5}$).
2. **Blocker 2 Resolved (`PROOF.md` L320–325; `verify.py` L816–826):**
   - Added explicit case split for each $j \in \{0, \dots, k\}$:
     - *Case 2a ($E^j \equiv 0$):* Automatic whenever $C^{\ell_k} \ge n$ by `MRT18` Lemma 7.4, giving $F^j \equiv 0$ and $\E_{\rho^*, U}[F^j|_{\rho^*}(U)] = 0 \le C^{-\ell_k/2}$ trivially.
     - *Case 2b ($E^j \not\equiv 0$):* Disjoint non-empty supports of the $m = C^{\ell_k}$ non-zero functions $\mathsf{FCol}_h^j$ force $m = C^{\ell_k} \le n$. With $t \le n$ and $\delta_{\mathrm{step}} = \frac{\varepsilon}{100(n+1)^3 n^5}$, `MRT18` Lemma 7.13 (Appendix A.3) + $t$-step hybrid yields $\delta_1, \delta_2 \le t(n+1)^2 \delta_{\mathrm{step}} < \frac{1}{n^5}$, whence $m\delta_1 \le n^{-4} < M_j/2$ and $m^2(\delta_2 + 2\delta_1) \le 3n^{-3} < 1 < M_j$ (for $n \ge 20$), giving
       $$\E_{\rho^*, U}[F^j|_{\rho^*}(U)] = \Pr_{\rho^*, U}[Z = 0] \le \frac{M_j + m^2(\delta_2 + 2\delta_1)}{(M_j - m\delta_1)^2} \le \frac{2 M_j}{(M_j/2)^2} = \frac{8}{M_j} \le C^{-\ell_k/2}.$$
   - Independently verified in exact `Fraction` arithmetic in `verify.py` Test 6 across the full parameter grid.
3. **Blocker 3 Resolved (`PROOF.md` L285–286, L291–295, L311–318; `verify.py` L775–810):**
   - Introduced non-circular $K_{\max} := \lceil \log_2(2 c_0 \log_2 n) \rceil + 1$; defined $\ell_k$ first from $(n, \varepsilon, K_{\max})$; defined $k \ge 0$ as the smallest integer with $2^k \ell_k \ge c_0 \log_2(n/\varepsilon)$ (checked $k \le K_{\max}$ holds identically since $\log_2(n/\varepsilon) \le 2\log_2 n$ and $\ell_k \ge 8 \ge 1$); and set exact integer halving $\ell_0 := 2^k \ell_k$, $\ell_i := 2^{k-i}\ell_k$ ($i = 0, \dots, k$), eliminating both the ceiling half-step loss and non-integrality.
   - Broke the Regime 2 $t \leftrightarrow \delta_{\mathrm{step}}$ circularity by defining $\delta_{\mathrm{step}} := \frac{\varepsilon}{100(n+1)^3 n^5}$ before $p$ and $t$, with explicit $U_n$ fallback whenever $t > n$ or $r \ge n$ (decreasing seed length and keeping space $O(n) = O(r)$ with error $0$).
   - Total Regime 2 error verified: $\frac{\varepsilon}{100} + \frac{3\varepsilon}{10} + \frac{\varepsilon}{100} + \frac{22\varepsilon}{100} = \frac{54\varepsilon}{100} < \varepsilon$.
4. **Blocker 4 & Minor Precision Notes Resolved:**
   - Renamed `CANDIDATE.md` $\to$ `PROOF.md` (`CANDIDATE.md` removed; `TARGET.md` L40 updated) per `CHARTER.md` line 109.
   - Verified all 6 primary-source citations corrected to match `arXiv:1806.04256v1` and `arXiv:1808.06265`:
     - `MRT18` Section 7.4–7.5 (`PROOF.md` L28, L295), Definition 7.3 (L66), Theorem 4 (L49, L316), Lemma 7.4 (L300, L321), Claim 7.5 (L322), Lemma 7.12 (L285), Lemma 7.13 / Appendix A.3 (L49, L322), Claim 7.15 (L194, L295, L298). *(Tiny non-blocking note: L285 parenthetically attributes $\ell_0 \ge c_0 \log_2(n/\varepsilon)$ to Claim 7.15 rather than Claim 7.14 + Claim 7.15; mathematically immaterial.)*
     - `FK18` (`arXiv:1808.06265`) Section 4, Lemma 4.2 & Corollary 4.4 (`PROOF.md` L50, L332).
   - Verified all 3 minor precision notes incorporated cleanly: §3 regular full-layer vs. pruned general ROBPs (L62–65), Theorem B length-$1$ block forward contraction (L153), Theorem C Part 3 Stage-1 $t_0$ collapse and $t_u$ fixed/non-colliding edge cases (L205).
5. **Pass-2 Execution, AST Purity & Cleanliness:**
   - `.venv/bin/python -B -W error -u targets/nisan-1992-width3-robp-opt-prg/verify.py` exits `0` (`PASS 1/6` through `PASS 6/6`, `ALL VERIFICATION CHECKS PASSED WITH EXACT RATIONAL ARITHMETIC.`).
   - Independent external AST audit of `verify.py`: `CLEAN` (`Imports: ['ast', 'fractions', 'random']`, zero `float`/`complex` literals or calls, zero `ast.Div`, zero negative `ast.Pow`, zero `eval`/`exec`/`__import__`).
   - Directory `targets/nisan-1992-width3-robp-opt-prg/` contains zero stray PDFs, TeX files, or `__pycache__`.

---

## Detailed Mathematical & Scope Verification Record (Retained from Pass 1)

### 1. Exact Claim, Scope, & `CHARTER.md` Line 15 Assessment
- **Definitions:** Unordered width-$3$ length-$n$ ROBPs (`PROOF.md` L10), $(3,\ell,m)$-ROBPs (L66), and space-$O(r)$ explicit $\varepsilon$-PRGs (L13) match `MRT18` (`arXiv:1806.04256v1`) and `FK18` (`arXiv:1808.06265`).
- **Novelty:** Genuinely new through 2026; exponentially improves `MRT18` Theorem 2's $\tilde{O}(\log(n/\varepsilon)) + O(\mathrm{poly}(1/\varepsilon)\cdot\log n)$ seed length for *unordered* width-$3$ ROBPs down to $\tilde{O}(\log n) + O(\log n \cdot \log(1/\varepsilon))$ for $\varepsilon \ge 2^{-(\log n)^{1/3}}$ (matching `MRT18` Theorem 1 for *ordered* width-$3$ ROBPs verbatim and yielding $\tilde{O}(\log(n/\varepsilon))$ for all $\varepsilon \ge 1/\mathrm{polylog}(n)$), $O(\log n \cdot \log(1/\varepsilon)\cdot (\log\log n)^7)$ for $(\log n)^{1/3} < \log(1/\varepsilon) \le \log n$, and $O(\log n \cdot \log(1/\varepsilon)\cdot\log\log n)$ for $\log(1/\varepsilon) > \log n$.
- **Honest Scope Statement (`PROOF.md` L19–22):** Accurately notes that eliminating the multiplicative $\log n \cdot \log(1/\varepsilon)$ product down to additive $O(\log(n/\varepsilon))$ at $\varepsilon = 1/\mathrm{poly}(n)$ (Problem 1, and Problem 2 at $\varepsilon = 1/n$) remains open (blocked even for ordered width-$3$ permutation ROBPs per `CDG26`, and implying improved width-$4$ HSGs via `Doron–Hoza` RANDOM 2025 Theorem 1.7). Coordinator determines final reporting classification under `CHARTER.md` line 15.

### 2. Core Lemmas & Theorems (Verified Airtight)
- **Lemma 1 (`LPV22` Theorem 6, `PROOF.md` L72–110):** Exact induction on $n$ ($2s = 2|T_2| + |T_1|$, evenness of $|T_1|$), complement trick for $L_{1,1}(P) \le (w-1)\mu(P)$, and level-$k$ induction + label-swapping relabeling preserving unlabeled multigraph regularity and forward/backward probabilities for $L_{1,k}(P) \le \mu(P)(w-1)^k$.
- **Lemma 2 & Lemma A (`PROOF.md` L114–140):** Bijection extension on $[w]$ handles single/multiple start vertices, width-increasing layers, absorbing states, and $\ell = 0$; block-splitting across $\le \ell$ colliding layers with $\binom{k+2\ell}{k} \le (2\ell+1)^k$ gives $L_{1,k}(Q) \le \Pr[Q=1]\cdot ((2\ell+1)(w-1))^k$ (verbatim for unordered ROBPs by permutation invariance of $L_{1,k}$).
- **Theorem B (`PROOF.md` L146–177):** Width-$9$ product automaton $D_t \times D_t$ preserves the colliding-layer bound $\le \ell$ on reachable pairs; exact $1 \mp \alpha_t$ identities give $L_{1,r}(\alpha_t) \le \eta_t B_0^r$ ($r \ge 1$) and $L_{1,r}(\beta_t) \le \eta_t B_0^r$ ($r \ge 0$) with $B_0 = 8(2\ell+1)$; finite-polynomial generating-function telescoping at $z = \frac{1}{3B_0}$ gives $L_{1,k}(B) \le 3\cdot (24(2\ell+1))^k$ completely independent of $m$. Restriction closure holds including length-$1$ block forward contraction.
- **Theorem C (`PROOF.md` L181–205):** Distinct ordered pairs $P_6 = \{(x,y)\in [3]^2: x\neq y\}$ yield width-$6$ permutation ROBPs ($B_0 = 5$, $z = 1/15$) and $L_{1,k}(f) \le 3\cdot 15^k$ for the restriction-closed class $\mathcal{C}_{\mathrm{perm\text{-}cut}}$; fixing $S_{\mathrm{crit}}(B)$ collapses any $(3,\ell,m)$-ROBP into $\mathcal{C}_{\mathrm{perm\text{-}cut}}$; conjunctions satisfy $L_{1,k}(F) \le (4(2\ell+1))^k$ ($4^k$ for $\ell=0$); and exterior-square collapse on $\binom{[3]}{2}$ ($\binom{3}{2}=3, \binom{2}{2}=1$) collapses every $(\mathsf{FCol}_h^j)|_\rho$ into a width-$3$ permutation ROBP, yielding $L_{1,k}(F^j|_\rho) \le 4^k$.
- **Theorem D (`PROOF.md` L209–280):** Two-Phase Polarizing Random Walk with extended-BCH + `AGHP92` + single uniform bit $b_t$ gives exact martingale $\E[Y^{(t)}_i] = 0$, martingale concavity $\E[1-|Z^{(t)}_i|] \le \alpha^*$ across the $\rho_1 \to \rho_2 = 1/64$ jump, exact contraction $1 - \rho_t^2/8$ on $\sqrt{1-|Z^{(t)}_i|}$, multilinear restriction representation, geometric tail $\gamma_t + 4^{-d_t} \le \delta_t$, Phase-2 critical-set union bound $2M\alpha^*$, deterministic rounding bound $\varepsilon'/10$, and exact dyadic scalar evaluation in space $O(r_{\mathrm{walk}})$ with zero truncation error.
- **Section 7 Three-Regime Assembly (`PROOF.md` L283–332):** All three regimes verified error $< \varepsilon$, seed length as claimed in the Main Theorem, and space $O(r)$.
