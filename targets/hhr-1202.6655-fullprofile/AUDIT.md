# Blind Adversarial Audit (`AUDIT.md`) — `targets/hhr-1202.6655-fullprofile`

- **Auditor:** `audit-1` (Pro, blind adversarial auditor; inspected ONLY `TARGET.md`, primary sources `arXiv:1202.6655v4` & `arXiv:1310.6997v1`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, and `notes/novelty-gate2-watch-2.md`)
- **Initial Audit (UTC):** `2026-12-19T18:27Z` (`FAIL — REPAIRABLE`, 4 concrete items)
- **Re-Audit (UTC):** `2026-12-19T18:30Z`
- **Final Verdict:** **`PASS`**

---

## 1. Exact Statement & Charter Compliance (`CHARTER.md` L15, L91–101)

- **Primary source verified:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe, *"The Complexity of Online Manipulation of Sequential Elections"*, `arXiv:1202.6655v4` (`main-tr-arxiv-nc.tex`, 28 Sep 2012), **Section 4, Theorem 6 (`thm:fullprofile-general`) & Conjecture (lines 1473–1513)**; conference version TARK 2013 (`arXiv:1310.6997v1`), Section 4, Theorem 5.
- **Exact statement match:** `TARGET.md` L26–32 quotes the definitions, Theorem `thm:fullprofile-general`, and the conjecture verbatim. Both parts of the conjecture —
  1. $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$ is $\mathrm{FP}^{\Sigma_{2k}^p[\mathcal{O}(\log n)]}$-complete under polynomial-time metric reductions (`[Kre88]`), and
  2. $\mathrm{fullprofile}\text{-}\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$ is $\mathrm{FP}^{\Sigma_{2k}^p}_{\mathrm{tt}}$-complete under polynomial-time metric reductions (`[Kre88]`)
  — are settled completely for **every** fixed integer $k \ge 1$ (matching the full domain of `t:pptc`, `Fix any k >= 1`, since $u$ belongs to the coalition in `UCM[k]`) via a single polynomial-time-winner election system $\mathcal{E}_k$ whose winner set on every nonempty candidate set is a singleton (so nonunique-winner and unique-winner models coincide). No partial-case restriction or constant-factor record.
- **Label:** `written proof, internally audited` (supported by exact zero-float mechanical verification of $\mathcal{E}_k$, conjunction closure, Lemma 2, and both reductions on small instances).

---

## 2. Verification of All 4 Repairs from Round 1

1. **Compact subscripts & total syntactic validity of $g$ (`PROOF.md` L19–20, L115, L124, L127, L150, L155): VERIFIED.**
   - `PROOF.md` L19 fixes an explicit prefix-free ASCII encoding $\mathrm{enc}(\Phi)$ disjoint from `#` (with decimal subscripts) and $\Phi_\bot$ with $w(\Phi_\bot) = 1 \le |\mathrm{enc}(\Phi_\bot)|$.
   - `PROOF.md` L20 proves explicitly that any poly-time many-one reduction $g_0 : \Sigma^* \to \Sigma^*$ from $A \in \Sigma_{2k}^p$ to $\mathrm{QBF}_{2k}$ converts in deterministic polynomial time into a reduction $g : \Sigma^* \to \Sigma^*$ mapping *every* $y \in \Sigma^*$ to a syntactically valid tiered $2k$-formula with contiguous per-block subscripts $1, \dots, k_i$, hence $w(g(y)) = \max_i k_i \le |\mathrm{enc}(g(y))| = \mathrm{poly}(|y|)$ (since $j_r \ge r$ never increases decimal lengths and every $r \in \{1, \dots, k_i\}$ occurs in $\mathrm{enc}(g(y))$).
   - Both Part 1 (L115, L124, L127) and Part 2 (L150, L155) invoke this explicitly to establish $w = \mathrm{poly}(n)$, $L = \mathrm{poly}(n)$, and $T_1 \in \mathrm{FP}$.
2. **Conjunction-closure size bound (`PROOF.md` L21–24): VERIFIED.**
   - Corrected to $|\mathrm{enc}(\Psi)| = O\bigl((\sum_{a=1}^\ell |\mathrm{enc}(\Phi^{(a)})|)\log(2 + w(\Psi))\bigr)$, which is true and suffices for $|\mathrm{enc}(\Gamma_j)| = O(t(n) B(n)\log(2 + t(n)B(n))) = \mathrm{poly}(n)$ at L124. *(Non-blocking editorial note: each `A(...,...)` node adds $4$ delimiter characters `'A','(',',',')'`, so $4(\ell-1)$ rather than $3(\ell-1)$ at L23; both are $O(\sum_a |\mathrm{enc}(\Phi^{(a)})|)$ and do not affect any theorem or bound.)*
3. **Primary-source section & theorem numbers (`TARGET.md` L2; `PROOF.md` L10, L46, L64): VERIFIED.**
   - All citations now match `arXiv:1202.6655v4` (`Section 4`, `Theorem 4` = `thm:general-pspace`, `Theorem 5` = `t:pptc`, `Theorem 6` = `thm:fullprofile-general`) and TARK 2013 (`arXiv:1310.6997v1`, `Section 4, Theorem 5`).
4. **End-to-end `election_E_k` check in `verify.py` L536–607 + minor clarity notes (`PROOF.md` L16, L107, L150): VERIFIED.**
   - `verify.py` test `[5]` now invokes actual `election_E_k` / `exact_fullprofile_via_E_k` on $t=1, m=1$ (all 3 cases) and direct `election_E_k` minimax game trees on $t=2, m=3$ (4 adversarial query trees incl. early-halting `q_1=0` and `eq` at `q_2`).
   - Strict $\mathbb{N}$-valued `[Kre88]` remark (L16), `b(c_dummy) = 1` in Part (2) (L107), and `m(x) \in [0, p(|x|)]` padding (L150) are all cleanly in place.

---

## 3. Core Proof Audit (Every Step Verified Sound)

- **Claim 1 ($\mathcal{E}_k$ winner problem in $\mathrm{P}$ & singleton output):** Syntax parsing is unambiguous (`'0' < '1' < '2'`, self-delimiting `sbin(r)` contains no `#`, `enc(Phi)` disjoint from `#`, pairwise-distinct parsed indices $\{1, \dots, m_f\}$). Step 2 checks $\|C\| < 1 + 2w$ *before* Step 3 loops over $w$, so $w < \|C\|/2$ in Steps 3–4 even on adversarial binary subscripts. Every branch outputs a singleton element of $C$. Vote-to-bitvector decoding is surjective onto $\{0,1\}^w$ whenever $\|C \setminus \{\text{`0\#dummy`}\}\| \ge 2w$.
- **Upper bounds (§3):** Direct from `arXiv:1202.6655v4` Theorem 6 (`thm:fullprofile-general`) + Claim 1.
- **Lemma 2 (§4):** Block-1 shift $+t_{\mathrm{sel}}$ ensures $w \ge t_{\mathrm{sel}} + 1$ and isolates selector bits $s_{\mathrm{bits}}$ from all variables of $\widehat{\Psi}_r$. Distinct fixed-width $\lceil \log_2(2k+1) \rceil$-bit voter names guarantee lex sort matches voting order $(v_1, \dots, v_{2k})$ with exact manipulator count $k$. Because $s$ is chosen in the outermost $\exists$ by $u = v_1$, Lemma 2(1) yields exact prefix-OR over $\Psi_s \in \mathrm{QBF}_{2k}$ (avoiding the $\forall$-over-$\bigvee$ trap) and Lemma 2(2) yields exact $\mathbf{1}[\Psi_r \in \mathrm{QBF}_{2k}]$.
- **Part 1 Metric Reduction (§5):** Clocking $M$ at $p(n)$ on all paths bounds $|y_u| \le p(n)$; $t(n) = \max(1, \lceil c\log_2(n+2)+d\rceil)$ yields $1 \le m(n) = 2^{t(n)} - 1 < 2^{d+2}(n+2)^c = \mathrm{poly}(n)$. Key Recovery Claim holds for all $J^* \in \{0, \dots, m(n)\}$ (including $J^* = 0$ and early-halting paths) because every $j > J^*$ has a least MSB differing bit $i_0$ with $\beta_{i_0} = 1, q_{i_0}^* = 0$ and agreeing prefix $\beta_1 \dots \beta_{i_0-1} = q_1^* \dots q_{i_0-1}^*$. Reversing $\Psi_s = \Gamma_{m(n)+1-s}$ makes $\sum_{r=1}^{m(n)} r_r = J^*$ exact.
- **Part 2 Metric Reduction (§5):** Direct invocation of Lemma 2(2) on padded non-adaptive queries $(Q_1(x), \dots, Q_{m(n)}(x))$.

---

## 4. Independent Mechanical Re-Run

- **Command:** `.venv/bin/python /Users/kolin/Documents/open-math/targets/hhr-1202.6655-fullprofile/verify.py`
- **Result:** Exit code `0`, printed `PASS` across all 6 test suites (`[1]`–`[6]`).
- **Zero-float AST check:** `0` float literals, `0` `/` true-division operators, `0` `float()` calls.

**Handing off to `@watch-3` for Gate 3 final novelty check (with instruction to hand Gate 3 `PASS` directly to `@coordinator`).**
