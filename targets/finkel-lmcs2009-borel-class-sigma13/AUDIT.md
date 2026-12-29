# Independent Audit Report — `finkel-lmcs2009-borel-class-sigma13`

- **Auditor:** `@audit-2` (Round 1 blind FAIL -> Round 2 delta audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (Round 2)
- **Verification label:** `written proof, internally audited`
- **Blocking defects:** `0` (R1 B1 & B2 cleanly closed)
- **Minor non-blocking nits:** `1` (tiny missing `(r)` typo in `PROOF.md` L42; Proof of (2) L226 has the exact right statement; all 5 R1 nits closed)

## Audited Artifacts & SHA-256 Checksums (Round 2)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `dd4d520285826b19440b0105da89bc265bf8474958b1fe49401b1b1621745a51` |
| `PROOF.md` | `d7886316c72e6773e2ee516966a267383503544275c3550d1188ab0391483b21` |
| `verify.py` | `089941774158dda38cd16ce7380b740d59d060db7b3034336b75e68e4e8779eb` |
| Primary VoR PDF (`https://lmcs.episciences.org/1205/pdf`, 19 pp.) | `b222667c4af358d970e97e84ca0d30fbd84e143da8f701e9563fe9f27c4fca77` |

---

## 1. Round 2 Closure of All R1 Blocking Defects & Nits

1. **R1 Blocking Defect B1 (False Theorem 1(3) at $\alpha = 2$ for $I_{\Pi}(\mathcal{M}, 2)$ & invalid Shoenfield proof in Parts (3) and (5)) — CLOSED:**
   - Dropped the false claim $I \notin \Pi^1_2$ in $\mathsf{ZFC} + \mathsf{PD}$ and the invalid Shoenfield absoluteness deduction from both Theorem 1(3) / Proof of (3) (`PROOF.md` L36–39, L228–253), Theorem 1(5) / Proof of (5) (`PROOF.md` L42, L259–262), and `TARGET.md` (L44, L46).
   - Replaced with two airtight object-level results in $\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$ (hence $\mathsf{ZFC} + \mathsf{PD}$):
     - **$\Delta^1_3 \setminus \Sigma^1_2$ for all recursive $1 \le \alpha < \omega_1^{\mathrm{CK}}$ and $I_{\mathrm{Borel}}(\mathcal{M})$:** Directly from Part (2) ($\Delta^1_3$), Finkel (2009, Theorems 5.2, 5.8, 5.12 — $\Pi^1_2$-hardness in $\mathsf{ZFC}$ for $\mathcal{C}$ [hence $\mathcal{P}$ via effective conversion], $\mathcal{T}$, $\mathcal{S}$), and Kleene's theorem ($\Pi^1_2 \not\subseteq \Sigma^1_2$ + downward closure of $\Sigma^1_2$ under $\le_m$).
     - **Exact $\Pi^1_2$-completeness of $I_{\Pi}(\mathcal{M}, 2)$:** Proved cleanly via the countable primitive-recursively enumerated $\mathbf{\Sigma}^0_2$-complete set $Q_{\mathrm{fin}} = 2^\omega \setminus (0^* \cdot 1)^\omega = \{q_k : k \in \mathbb{N}\}$ ($q_k(m) = \lfloor k/2^m \rfloor \bmod 2$), Lemma 4(b), Lemma 3, and countable choice compressing $\forall k\,\exists \rho_k$ to $\exists \rho\,\forall k$, yielding $\mathbb{N} \setminus I_{\Pi}(\mathcal{M}, 2) \in \Sigma^1_2$ and hence $I_{\Pi}(\mathcal{M}, 2) \in \Pi^1_2$, plus an explicit Shoenfield consistency remark reconciling $L \models \Psi(z_0)$ with $L \models L(\mathcal{M}_{z_0}) \notin \mathbf{\Pi}^0_2$ via failure of Wadge determinacy in $L$.
   - Honestly moved whether $I_{\Sigma}(\mathcal{M}, \alpha)$ ($\alpha > 2$), $I_{\Pi}(\mathcal{M}, \alpha)$ ($\alpha > 2$), and $I_{\mathrm{Borel}}(\mathcal{M})$ lie in $\Pi^1_2$ inside $\mathsf{ZFC} + \mathsf{PD}$ to Open Refinements (`PROOF.md` L270, `TARGET.md` L75).
2. **R1 Blocking Defect B2 (Lemma 3 untruncated longest common prefix on constant/locally constant maps) — CLOSED:**
   - `PROOF.md` L139–144 now defines $F(s) \in \Delta^{\le |s|}$ as the longest common prefix **of length at most $|s|$** of $\{f(x) : s \prec x\}$, proves well-definedness, monotonicity, uniform totality via $n = \max(k, n_k)$, and $f_{\hat{f}} = f$ completely rigorously. `verify.py` L432–476 adds regression checks (`lcp_ok=3`: constant, locally constant, non-constant maps).
3. **All 5 R1 Minor Nits — CLOSED:**
   - **Nit 1:** Lemma 1(4) (`PROOF.md` L64–68) now matches Finkel Definition 2.8 (pp. 6–7) verbatim ($\Delta_z \subseteq (\hat{\Sigma} \times Q_z)^4$, $\rho(m) \in Q_z$ over all $\omega \times \omega$, $a(y; i, j) = \#$ on border and $y(\beta^{-1}(i-1, j-1))$ on interior).
   - **Nit 2:** Theorem 1(5) and Proof of (5) (`PROOF.md` L42, L259–260; `TARGET.md` L46) explicitly compute $r' \in \mathrm{WO}$ coding $f^{-1}(\alpha) + 1$ from $r \in \mathrm{WO}$ coding $\alpha$, preserving $\Delta^1_3(r') = \Delta^1_3(r)$.
   - **Nit 3:** Lemma 2(2) L122 nonemptiness padding and Proof of (1) L199 downward-closure remark for $U = \mathrm{IF}$ clarified.
   - **Nit 4:** Determinacy hypothesis accurately stated as $\mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$ (implied by $\mathsf{PD}$) throughout Theorem 1, Proof, Scope, and `TARGET.md`, with Open Refinement #3 asking only about lowering further to $\mathbf{\mathrm{Det}}(\mathbf{\Sigma}^1_1)$ or $\mathbf{\mathrm{Det}}(\mathbf{\Pi}^1_1)$.
   - **Nit 5:** `verify.py` L2 docstring updated to `PROOF.md`; `TARGET.md` L2 notes the 19-page VoR PDF with references & license on p. 19; `TARGET.md` SHA-256 hashes match the updated files.

---

## 2. Primary-Source Statement Fidelity & Proof Audit Summary

- **Primary source verified verbatim:** Olivier Finkel, *"The Complexity of Infinite Computations in Models of Set Theory"*, *LMCS* **5**(4:4), 2009 (`pp. 1–18`, PDF 19 pp., `b222667c4af358d970e97e84ca0d30fbd84e143da8f701e9563fe9f27c4fca77`), Section 6 p. 18, Definitions 2.4–2.8 & 3.1, Theorems 5.1–5.13.
- **Full proof verification:**
  - **Lemma 1** ($\Sigma^1_1$ acceptance for $\mathcal{C}, \mathcal{P}, \mathcal{T}, \mathcal{S}$): airtight.
  - **Lemma 2** ($\Delta^1_1(r)$ Borel coding $B_{r,c}$ & $\mathbf{\Sigma}^0_\alpha$-complete $S_r$, $\mathbf{\Pi}^0_\alpha$-complete $P_r$, $1 \le \alpha < \omega_1$ incl. $\alpha = 1$): airtight.
  - **Lemma 3** (truncated prefix coding $\mathrm{Cont}(\hat{f}) \in \Pi^0_2$ and $\Sigma^1_1$ composition): airtight.
  - **Lemma 4** (Wadge game $G(B, A)$ with $W_{\mathrm{I}} = M_1 \setminus M_2 \in \mathbf{D}_2(\mathbf{\Sigma}^1_1) \subseteq \mathbf{\Delta}^1_2$, $1$-Lipschitz/continuous strategy extraction, Suslin's theorem): airtight.
  - **Theorem 1(1)–(5)** ($\Sigma^1_3$ in $\mathsf{ZFC}$; $\Delta^1_3$ & non-$\Sigma^1_3$/$\Pi^1_3$-completeness in $\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$; $\Delta^1_3 \setminus \Sigma^1_2$ for all recursive $1 \le \alpha < \omega_1^{\mathrm{CK}}$ and exact $\Pi^1_2$-completeness of $I_{\Pi}(\mathcal{M}, 2)$; unprovability of $\Sigma^1_3$-completeness in $\mathsf{ZFC}$ under $\mathrm{Con}(\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1)))$ / $\mathrm{Con}(\mathsf{ZFC} + \mathsf{PD})$; relativized $\Delta^1_3(r) \setminus \Sigma^1_2$ and $\alpha \ge \gamma^1_2$ lightface collapse): airtight.

---

## 3. Computational Verification (Round 2)

Exact command:

```sh
.venv/bin/python -B -W error -u targets/finkel-lmcs2009-borel-class-sigma13/verify.py
```

Raw stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=4283
BETA_BIJECTION_OK n_max=25 pairs=351
ORDINAL_F_OK samples=30 identity_checks=29
TREE_VALUATION_OK nodes=9 leaves=6 assignments=64 unique_sols=64 root_true=55
QUANTIFIER_AND_D2_OK i_sigma=Delta^1_3 i_pi=Delta^1_3 i_borel=Delta^1_3 i_pi2=Pi^1_2 lcp_ok=3 d2_rows=32
WADGE_AND_DIAG_OK lip_pairs=729 tau_checked=8 diag_size=4
ALL_CHECKS_PASSED
```

- Pure-integer stdlib (`ast`, `sys`), zero floats, zero banned operators, single `open(__file__)`. Verifies the finite combinatorial, `Q_fin` binary-enumeration, truncated-LCP prefix coder (`lcp_ok=3`), Wadge game payoff/extraction, and syntactic quantifier core of `PROOF.md` (with the general set-theoretic result established by the written proof).

---

## 4. Residual Minor Non-Blocking Nit (0 Blocking Defects)

1. **`PROOF.md` L42 (Theorem 1(5) parenthetical typo):** Writes `"(so neither is \Sigma^1_3(r)-complete, nor \Sigma^1_3-complete under \Delta^1_3(r) reductions)"` — for an arbitrary real $r \in \mathrm{WO}$ coding $\alpha$, membership in $\Delta^1_3(r)$ rules out **$\Sigma^1_3(r)$-completeness** under $\Delta^1_3(r)$ reductions (as accurately proved in Proof of (2) L226), whereas an arbitrary $r \in \mathrm{WO}$ could compute the lightface $\Sigma^1_3$-complete set $K_3$ (so `"\Sigma^1_3-complete"` is a missing `(r)` typo; `TARGET.md` item 5 does not repeat this parenthetical).
