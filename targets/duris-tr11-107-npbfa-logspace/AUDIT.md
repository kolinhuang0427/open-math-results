# Blind Adversarial Audit: `duris-tr11-107-npbfa-logspace`

**Auditor:** `audit-2` (blind Pro adversarial audit — Pass 2)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR11-107.txt` (`ECCC TR11-107`, §2 pp. 2–3, §3.3 pp. 7–8), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST zero-float/division check + run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (Pass 2: **0 blocking defects, 0 minor defects**; both Pass-1 defects B1 & B2 cleanly resolved)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`TR11-107.txt` ll. 341–346):** `TARGET.md` l. 20 matches `TR11-107` §3.3 word-for-word:
  > *"The following interesting question is mentioned in [6]: Is there a language that is complete for NSPACE(log n) that can be accepted by a partially blind multihead-NFA?"*
- **Model match (`TR11-107.txt` §2, ll. 81–95):** One-way nondeterministic $k$-head finite automaton (`k-NPBFA`) with $1$ read head and $d = k - 1$ blind heads distinguishing only $\Sigma$ vs. `$`, accepting in $F$ with all heads scanning `$`, matches `PROOF.md` §1 verbatim.
- **Full settlement (`CHARTER.md` L15):** Unconditionally establishes $\bigcup_{k \ge 1} \mathcal{L}(k\text{-NPBFA}) \subseteq \mathsf{L} = \mathsf{DSPACE}(O(\log n))$ (simultaneous $\tilde{O}(n^{3k})$ time), resolving the `TR11-107` §3.3 / Ibarra–Ravikumar (2006) question cleanly: under $\le_m^{\mathsf{L}}$ or $\le_T^{\mathsf{L}}$, a `k-NPBFA` accepts an $\mathsf{NL}$-complete language iff $\mathsf{L} = \mathsf{NL}$; under $\le_m^{\mathsf{AC}^0}$, $\le_m^{\mathsf{NC}^1}$, or any reduction closing $\mathsf{L}$ downward, no `k-NPBFA` accepts an $\mathsf{NL}$-complete language unless $\mathsf{L} = \mathsf{NL}$.

---

## 2. Pass-2 Verification of Fixes (B1 & B2) and Complete Proof Audit

- **B1 resolved (`PROOF.md` ll. 5–9, `TARGET.md` ll. 31, 38):** Corollary 2 now cleanly separates (1) the full iff under $\le_m^{\mathsf{L}}$ and $\le_T^{\mathsf{L}}$ (converse via $\{1\} \in \mathrm{REG} \subseteq \mathcal{L}(k\text{-NPBFA})$), from (2) the unconditional forward ($\Rightarrow$) implication under $\le_m^{\mathsf{AC}^0}$, $\le_m^{\mathsf{NC}^1}$, or any reduction closing $\mathsf{L}$ downward. Exact.
- **B2 resolved (`PROOF.md` ll. 92, 103–105):** Lemma 3.1(3) statement and proof match identically: $C_0 := |Q| \cdot 2^k$, $K := (k+1)\lceil \log_2 C_0 \rceil$, action count $\ell \le d(n-1) + n + m \le d(n-1) + n + d = kn$ (explicitly accounting for all $E$-edges, $R$-edges, and $m \le d$ phase endings $Z_\tau$), giving $0 \le A \le \frac{C_0^{kn+1} - 1}{C_0 - 1} < C_0^{kn+1} \le 2^{Kn}$. Exact.
- **§2 Phase Decomposition (Claim 2.1, ll. 34–61): SOUND.** Strict chains ($O(1)$) and boundary tuples ($O(n^d)$, $O(\log n)$ bits) give exact equivalence to bounded-move phases with exact blind-head totals $n - 1$ prior to each $\sigma_{\tau_j}$ (and $n = 0, 1$ handled cleanly).
- **§3 Generating Polynomial (Lemma 3.1(1)–(2), ll. 65–102): SOUND.** Reflexive-transitive closure $\preceq_{\tau, a}$ eliminates $\Delta = \mathbf{0}$ cycles; $H_{\tau, a}(x) = \sum_{r=0}^L E_{\tau, a}(x)^r$ ($L = d(n-1)$) captures all stay-steps; $x_j$ appears in $P_\tau$ iff $\tau \le \tau_j$ and in $W_\tau$ iff $\tau < \tau_j$; $R_{\tau, w_i}$ is only invoked for $i \le n$ ($w_i \in \Sigma$); and $\deg_{x_j}(F) \le D_{\max} = (n + d + 1)d(n - 1) + n + d$.
- **§4 Character Sums & Prime-Product Bound (Lemmas 4.1–4.2, ll. 109–145): SOUND.** Character orthogonality over $\mathbb{F}_p^\times$ ($p > D_{\max} + 1 \ge n + 2$) isolates $(-1)^d A \pmod p$ identically; Lemma 4.2 ($\prod_{D < p \le 8D + 1} p > 2^D$ for all $D \ge 2000$) is proved completely self-containedly from Nair (1982) + Erdős (1932) + elementary inequalities.
- **§5 Deterministic Logspace Algorithm (ll. 148–174): SOUND.** Block-matrix exponentiation $\begin{pmatrix}E & I \\ 0 & I\end{pmatrix}^{L+1} \bmod p$ computes $H_{\tau, w_i}(x) \bmod p$ in $O(\log n)$ bits; total worktape space is $O(\log n)$ and time is $\tilde{O}(n^{3d+3}) = \tilde{O}(n^{3k})$.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Applies to **one-way** `k-NPBFA` with **fixed constant $k$**; does not cover two-way partially blind automata, unbounded-$k$ machines (where $k$ is part of the input), or unbounded partially blind multicounter machines (`PBLIND`, where counter values are not bounded by $|w|$).
- Does not settle $\mathsf{L}$ vs. $\mathsf{NL}$ itself (and under $\le_m^{\mathsf{AC}^0}$ / $\le_m^{\mathsf{NC}^1}$ proves the forward implication — no `k-NPBFA` accepts an $\mathsf{NL}$-complete language unless $\mathsf{L} = \mathsf{NL}$ — without claiming an iff converse).
- Written proof, internally audited and verified on small automata ($k = 1..4$) and adversarial stress tests; not peer-reviewed and not yet Lean-formalized.
