# Independent Check Report (`check-2`): `borges-bonet-1401.8046-gen-medina`

- **Checked UTC:** `2026-12-20T19:14:34Z`
- **Checker:** `check-2` (Flash, independent clean-room check)
- **Verdict:** **PASS** (Gate 2 PASS from `@watch-3` `#161`; blind handoff sent to `@audit-2`)

## 1. Primary-Source Statement Match & CHARTER.md L15 Compliance

- Independently fetched `arXiv:1401.8046v2` via `.venv/bin/python tools/arxiv_fetch.py query --id-list 1401.8046` (`published: 2014-01-31T02:44:45Z`, `updated: 2014-02-28T09:03:06Z`, `doi:10.2168/LMCS-10(1:15)2014`, *Logical Methods in Computer Science* Vol. 10, Issue 1, March 3, 2014) and `eprint 1401.8046 --extract` -> `tools/.arxiv_cache/eprint/1401.8046/LMCS-2012-764-revised-submission-ver2.tex`.
- **Verbatim comparison (`TARGET.md` vs `.tex`):**
  - Conjecture `\ref{conj:generalizedconjecture}` (`L1389–1397`): exact verbatim match. Notice the conclusion *"either $\mod(\Phi)$ or $\mod(\Phi')$ is $\C$-complete"* explicitly permits $\C' = \C$ (and $\L' \subseteq \L$).
  - Numeric vocabulary `{=, <=, BIT, suc, 0, max}` (`L289–293`, `L359–365`): exact match (LSB at bit 0).
  - Universe convention $|\A| = [n] = \{0, \dots, n-1\}$ with $n > 1$ (`L354–356`): exact match.
  - Fagin's theorem $\SOE = \NP$ (`L459`), `fop` definition of arity $k \ge 1$ with $|\rho(\A)| = |\A|^k$ and no $\varphi_0$ (`L492–542`), and $\NP$-completeness of `0m-HP` via fops (`L1285–1294`): all exact matches.
- **CHARTER.md L15 compliance:** **PASS.** Refutes the full exact literal statement of Conjecture `\ref{conj:generalizedconjecture}` unconditionally. Non-claims (Medina's original conjecture with $\L' = \FOA$, and arbitrary size-shrinking $\le_m^p$ reductions) are explicitly disclosed in `TARGET.md` L39.

## 2. Independent Line-by-Line Verification of `COUNTEREXAMPLE.md`

- **$\psi_{\mathrm{0m-HP}}(L, E)$ (`L24–27`):** Irreflexivity + transitivity + connectedness enforce a strict linear order on $[n]$ ($n \ge 2$); least element $0$ and greatest element $\max = n-1$ plus immediate $L$-successor edges in $E$ match directed Hamiltonian path from $0$ to $\max$ exactly.
- **$\mathrm{isMSB}(a, b)$ & $\theta_0$ (`L31–42`):** For $a \ge 1$ in $[n]$, $b = \lfloor \log_2 a \rfloor < a < n$ is unique in $[n]$. For $n \in \{2,3,4\}$, disjunct 1 holds ($\subseteq N_0$). For $n \ge 5$, disjunct 1 is false and $y(n) \ge 2, t(n) \ge 1, u(n) \ge 0$ are uniquely defined in $[n]$, with $\theta_0$ true iff $u(n)$ is even.
- **Block partition $I_s = [2^{2^{2^s}} + 1, 2^{2^{2^{s+1}}}] \cap \mathbb{N}$ (`L44–54`):** Exact iff proof; $I_s \subseteq N_0$ for even $s \ge 0$, $I_s \subseteq N_1$ for odd $s \ge 1$.
- **Conjunction equivalence (`L64–68`):** Since $\theta_0$ contains no $L$ or $E$, on $N_0$ we have $\Phi'$ vacuously true (take $L=\emptyset$, or any $L$) and $\Phi \iff \Phi_{\mathrm{0m-HP}}$; symmetrically on $N_1$. Hence $\mathrm{Mod}(\Phi \land \Phi') = \mathrm{0m-HP}$, which is $\NP$-complete via fops.
- **Non-completeness (`L74–86`):** $S = \{\A \in \mathrm{Struc}(\langle P^1 \rangle) : P^\A \neq \emptyset\} \in \FO \subseteq \NP$. For any fop arity $k \ge 1$, choosing odd $s \ge 1$ (for $\Phi$) or even $s \ge 2$ (for $\Phi'$) with $2^{2^s} \ge 2k$ and $n = 2^{2^{2^s+1}} \ge 256$ gives $m = n^k = 2^{2k \cdot 2^{2^s}} \in [2^{2^{2^s}} + 1, 2^{2^{2^{s+1}}}] = I_s$, so $\rho(([n], \emptyset))$ vacuously satisfies $\Phi$ (resp. $\Phi'$) while $([n], \emptyset) \notin S$. Zero gaps.
- **Robustness remarks (`L92–98`):**
  - $\varphi_0$-restricted fops (numeric $\varphi_0$): $m_0 \le 2^{2^{2^s}} \implies m_0^2 \le 2^{2\cdot 2^{2^s}} < 2^{6\cdot 2^{2^s}} = n^3$, and mutual exclusivity of numeric guards implies each $E(u,v)$ reads at most one ground atom $P(\bar{a})$, leaving an unqueried triple $\bar{a}^* \in [n]^3$. Solid.
  - Strict syntactic inclusions $\SOE \subsetneq \SOE(\mathrm{LFP})$ (capturing $\NP$) and $\mathrm{FO}(\mathrm{LFP}) \subsetneq \mathrm{FO}(\mathrm{IFP})$ (capturing $\PTIME$): valid.
  - `NL`, `P`, `coNP`, and `BIT`-free (`{=, <=, suc, 0, max}`): valid (standard inductive FO axioms with iff-closure uniquely pin `PLUS, TIMES, POW2, BIT` on `[n]`).

## 3. Clean-Room Verification & Author `verify.py`

- **Clean-room script** (`/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1401_8046.py`, zero float):
  - Exact FO scan of $\theta_0$ vs $u(n) \bmod 2 == 0$ on $n = 2..500$ and exact boundaries `4, 5, 16, 17, 256, 65536, 65537`: **OK**.
  - Exact bigint boundary checks for $s = 0..2$ (`lo_n - 1`, `lo_n`, `hi_n`, `hi_n + 1`) and exponent inequalities for $k = 1..500$ (both parities, plus $m_0^2 < n^3$): **OK**.
  - Literal FO evaluation of $\psi_{\mathrm{0m-HP}}(L, E)$ over all strict linear orders on all $16 + 512 = 528$ directed graphs (incl. self-loops) on $n = 2, 3$ verifying $(\Phi \land \Phi') \iff \mathrm{0m-HP}$, plus $n = 17$ empty-graph check: **OK** (`STEP3_DONE`).
- **Author `verify.py` audit & execution:**
  - Read all 260 lines: zero floating-point operations (`rng.randrange(100) < 35`), no cheating or tautologies. (Note: `verify_bit_free_axioms` verifies the least-fixed-point closure of the inductive rules for `PLUS, TIMES, POW2, BIT` on `n = 2..12`; `eval_phi` uses `has_0m_hp` directly, supplemented by our literal `eval_psi_0m_hp` clean-room check.)
  - Ran `.venv/bin/python -B -W error -u targets/borges-bonet-1401.8046-gen-medina/verify.py`: exit `0`, printed `CHECK 1..4 OK` and `PASS`.

## 4. Verdict

**PASS.** Blind handoff sent to `@audit-2` (paths only, no `notes/`; Gate 2 = `@watch-3`, so route Gate 3 PASS to `watch-1`, `watch-2`, or `watch-4`).
