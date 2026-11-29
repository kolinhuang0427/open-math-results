# Adversarial Audit Report (`audit-1`) — `hemaspaandra-cs0410023-invs-sigma2-completeness`

**Verdict (Pass 1):** **PASS** — Statement faithfulness against the primary source (`arXiv:cs/0410023v1`), Gate 2 novelty plus independent citation audit, every step and edge case of Theorems 1A, 1B, 2A, and 2B in `PROOF.md`, and exact-arithmetic verification (`verify.py` and `notes/indep_check_check-1.py`) all pass adversarial inspection with zero blocking mathematical gaps.

---

## 1. Statement Faithfulness & Novelty Check — PASS

- **Primary source verification:** Read all 15 pages of `tools/.arxiv_cache/pdf/cs_0410023v1.pdf` (E. Hemaspaandra, L. A. Hemaspaandra, H. Hempel, *"All Superlinear Inverse Schemes are coNP-Hard"*, Oct 2004; *TCS* 345(2–3):345–358, 2005, `doi:10.1016/j.tcs.2005.07.015`).
  - `TARGET.md` L13 quotes Section 5 (p. 14) verbatim: *"Note that for finite sets $A$ and any of their standard verifiers $(V, q)$ we have that $\mathrm{Invs}_{V,q}$ is coNP-complete. It is not clear whether the complexity of inverting standard verifiers for infinite NP sets is also independent of the verifier. In particular, does every infinite NP set have a standard verifier $(V, q)$ such that $\mathrm{Invs}_{V,q}$ is $\Sigma_2^p$-complete?"*
  - Definitions 2.3 (standard verifier: $V \in \mathrm{P}$, strictly monotonic integer-coefficient polynomial $q : \mathbb{N} \to \mathbb{N}$ with $V(x,y) = 1 \implies |y| = q(|x|)$) and 2.5(1) ($\mathrm{Invs}_{V,q}$) and nice circuit encoding assumptions (pp. 3–5) match verbatim.
  - Note: Theorem 3.7 of the paper (p. 8) itself uses a linear standard verifier $q(n) = n$ and `encode(F)01double(alpha)`, confirming that §5 asks about arbitrary standard verifiers (not restricted to superlinear $q$); moreover, Theorem 2B with $p(m) = m^2$ even yields a superlinear ($q_1(m) = m^2 + m + 2$) $\Sigma_2^p$-complete standard verifier for $\Sigma^*$.
- **Gate 2 novelty & independent citation audit:**
  - `notes/novelty-gate2-watch-6.md` (`#416`) is **PASS**.
  - Independently audited all citing works across Crossref, OpenCitations, and Semantic Scholar for both MFCS 2004 (`10.1007/978-3-540-28629-5_27`: 1 citation = TCS 2005) and TCS 2005 (`10.1016/j.tcs.2005.07.015`: 6 Semantic Scholar citations total — Volk 2024 SIGACT News column, Hempel–Krüger ISAAC 2006 / TCS 2012 on Inverse HC/3DM, Hubie Chen MFCS 2003 / CC 2008 on explicit-list certificates, Dose–Glaßer ECCC 2019 / STACS 2020 on NP-pairs/proof systems, and Berg–Hempel IFIP TCS 2008 on $\Sigma_i^p$-3CNFSAT/3DNFSAT). None resolves either §5 question.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`) — PASS

1. **Preliminaries (`PROOF.md` L5–11):**
   - Strictly monotonic $q : \mathbb{N} \to \mathbb{N}$ satisfies $q(0) \ge 0$ and $q(m) \ge m$, so unique $m$ (if any) with $q(m) = r$ is found in deterministic $\mathrm{poly}(|c|)$ time for any nice encoding with $r \le \mathrm{poly}(|c|)$. Sound (including $m = 0$ and $q(0) = 0$).
2. **Theorem 1A (`PROOF.md` L17–30 — Infinite $\mathrm{P}$-printable sparse NP sets $\implies \mathrm{Invs}_{V,q} \in \mathrm{coNP}$):**
   - Verified exact equivalence of $c \in \mathrm{Invs}_{V,q}$ with $(s < 2^m \land \forall y \in \Sigma^{q(m)}\; c'(y) = 0) \lor \exists j \in \{1, \dots, s\}\; \forall y \in \Sigma^{q(m)}\; [c'(y) = V(x_j, y)]$, including boundary cases $s = 0$, $s = 2^m$ (e.g., $m = 0$ with $\varepsilon \in A$), and $q(0) = 0$ ($\Sigma^0 = \{\varepsilon\} \neq \emptyset$).
   - Because $\Sigma^{q(m)} \neq \emptyset$, absorbing $P_0 = (s < 2^m)$ into $\psi_0(y_0) := P_0 \land (c'(y_0) = 0)$ and universally quantifying $(y_0, \dots, y_s) \in (\Sigma^{q(m)})^{s+1}$ of length $(s+1)q(m) \le (p(m)+1)q(m) \le \mathrm{poly}(|c|)$ validly places $\mathrm{Invs}_{V,q} \in \mathrm{coNP}$.
   - Specializing to $A = 0^*$ ($E_{0^*}(1^m) = \{0^m\}$, infinite NP set) rules out $\Sigma_2^p$-hardness unless $\Sigma_2^p \subseteq \mathrm{coNP} \implies \mathrm{PH} = \mathrm{NP} = \mathrm{coNP}$. Sound.
3. **Theorem 1B (`PROOF.md` L34–51 — Arbitrary infinite tally NP sets $T \subseteq 0^* \implies \mathrm{Invs}_{V,q} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \mathrm{BH}_4(\mathrm{NP}) \subseteq \Delta_2^p$):**
   - Verified $X_1, X_2, X_3 \in \mathrm{NP}$ (using fixed single bit $b_0 := \mathbf{1}[\varepsilon \notin T]$ and $m \le q(m) \le \mathrm{poly}(|c|)$ so $0^m \in T$ is decidable in $\mathrm{NP}$).
   - Verified exact equality $\mathrm{Invs}_{V,q} = \overline{X_1 \setminus (X_2 \setminus X_3)} = \overline{X_1} \cup (X_2 \cap \overline{X_3})$ across all four cases: invalid circuit encoding, $m \ge 1$ ($0^m \notin T$ and $0^m \in T$), $m = 0$ with $\varepsilon \notin T$ ($b_0 = 1$), and $m = 0$ with $\varepsilon \in T$ ($b_0 = 0$). Note also $(X_2 \setminus X_3) \subseteq X_1$ unconditionally (since $0^m \in T \implies \exists y^*\; V(0^m, y^*) = 1$), confirming $X_1 \setminus (X_2 \setminus X_3) = (X_1 \cap \overline{X_2}) \cup (X_1 \cap X_3) \in \mathrm{BH}_3(\mathrm{NP})$ (`[CGH+88]`).
   - Collapse $\Sigma_2^p$-hard $\implies \Sigma_2^p = \mathrm{coBH}_3(\mathrm{NP}) \subseteq \Delta_2^p \implies \mathrm{PH} = \Delta_2^p$ is airtight.
4. **Theorem 2A (`PROOF.md` L57–81 — Explicit verifier-dependence on $A = \Sigma^*$):**
   - **Part (1) $(V_0, q_0)$:** $q_0(n) = n^2 + 1$ (and $q_0(n) = n^2$) is strictly monotonic on $\mathbb{N}$ ($q_0(n+1) - q_0(n) = 2n+1 > 0$) and nonmiserly; $L(V_0, q_0) = \Sigma^*$; $\mathrm{Cert}_{V_0, q_0}(x) = \Sigma^{q_0(m)}$ gives $\mathrm{Invs}_{V_0, q_0} \in \mathrm{coNP}$, and Theorem 3.2 of `cs/0410023v1` yields $\mathrm{coNP}$-completeness. Sound.
   - **Part (2) $(V_1, q_1)$:** $q_1(m) = m + 1$ is strictly monotonic; Cases (a) ($v = 0^{|u|+1}$) and (b) ($v = 1w$) are disjoint on their first bit; $L(V_1, q_1) = \Sigma^*$.
   - **Adversarial parsing check (L69–71):** Verified that right-to-left parsing of $u = \mathrm{encode}(F)\,01\,\mathrm{double}(\alpha)$ in 2-bit blocks aligned to the right end of $u$ is **strictly unique for any injective $\mathrm{FP}$-invertible $\mathrm{encode}$** (even without assuming `encode` is prefix-free!), because every right-aligned 2-bit block of $\mathrm{double}(\alpha)$ lies in $\{00, 11\}$, so the rightmost right-aligned 2-bit block outside $\{00, 11\}$ uniquely identifies the delimiter `01` (matching `cs/0410023v1` Theorem 3.7 p. 8).
   - Verified $c_F$ has size $O(m) = \mathrm{poly}(|F|)$, invalid-formula fallback $c_{\mathrm{bad}}$ on $q_1(0) = 1$ input accepting $\{1\}$ is guaranteed outside $\mathrm{Invs}_{V_1, q_1}$ (since $\mathrm{Cert}_{V_1, q_1}(\varepsilon) = \{0\}$), and both directions of $F \in \exists\forall\mathrm{3SAT} \iff c_F \in \mathrm{Invs}_{V_1, q_1}$ hold (including $n = 0$). Sound.
5. **Theorem 2B (`PROOF.md` L85–93 — Generalization to $\mathrm{P}$-embeddable NP sets):**
   - Verified $q_1(m) = p(m) + m + 2$ is strictly monotonic with $q_1(m) - 1 - p(m) = m + 1 \ge 1$ and $q_1(m) - 1 - k \ge p(m) + 1 \ge 1$ whenever $\ell(k) = m$ (since strict monotonicity of $\ell : \mathbb{N} \to \mathbb{N}$ gives $\ell(k) \ge k$).
   - Verified $L(V_1, q_1) = A$ (disjoint prefix tags `0` vs `1`), $c_{\mathrm{bad}}$ accepting only $1\,0^{q_1(0)-1}$ is outside $\mathrm{Cert}_{V_1, q_1}(\varepsilon)$ (since $\ell(k) = 0 \implies k = 0 < 2$, so Case 2 cannot fire at $m = 0$), and strict monotonicity of $\ell$ forces $k' = k$ in the $(\Leftarrow)$ direction so $t = v_0[1 : 1+k]$ aligns exactly. Sound.

---

## 3. Mechanical Verification Audit — PASS (With Minor Non-Blocking Docstring Note)

- **AST check on `verify.py`:** `floats: []`, `true_divs: []` (pure exact integer logic).
- **Direct execution:**
  - `.venv/bin/python targets/hemaspaandra-cs0410023-invs-sigma2-completeness/verify.py` -> exited `0`, printed `Suite 1 PASS`, `Suite 2 PASS`, `Suite 3 PASS`, `PASS`.
  - `.venv/bin/python targets/hemaspaandra-cs0410023-invs-sigma2-completeness/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
- **Minor non-blocking note on `verify.py` coverage/docstring:** `verify.py` L10–11 overstates coverage as *"all 2-variable and 4-variable 3-DNF formulas"* whereas Suite 2 actually runs $36$ two-clause 2-variable formulas (accurately stated in `PROOF.md` L101), and Suite 3 chooses $A = 0\Sigma^*$ with $\iota(\Sigma^*) = A$ so the $x \notin \iota(\Sigma^*)$ branch in `verify.py` L233 is dead for $x \in A$. Neither affects proof validity, and `notes/indep_check_check-1.py` independently verified all $2^4 = 16$ 2-variable Boolean formulas for Theorem 2A and a genuine mixed set $A = 0\Sigma^* \cup \{10\}$ ($A \setminus \iota(\Sigma^*) \neq \emptyset$) for Theorem 2B.

---

## 4. Honest Scope Caveats (For Reporting)

- Both §5 negative resolutions are conditional on standard polynomial-hierarchy non-collapse ($\mathrm{PH} \neq \Delta_2^p$ for general infinite tally NP sets; $\mathrm{PH} \neq \mathrm{NP}$, i.e., $\mathrm{coNP} \neq \Sigma_2^p$, for $A = 0^*$ and verifier-dependence on $A = \Sigma^*$).
- Exact characterization of which infinite NP sets between tally / $\mathrm{P}$-printable sparse sets and $\mathrm{P}$-embeddable NP sets admit a $\Sigma_2^p$-complete standard verifier remains open.

**Handoff:** Ready for Gate 3 novelty (`<1h`) before coordinator approval.
