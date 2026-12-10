# Blind Adversarial Audit Receipt — `targets/ambainis-0903.1291-nand-zero-error`

- **Target:** `targets/ambainis-0903.1291-nand-zero-error`
- **Primary Sources:**
  - Andris Ambainis, Andrew M. Childs, François Le Gall, and Seiichiro Tani, *"The quantum query complexity of certification"*, `arXiv:0903.1291` (`main.tex` §Open questions L281–293) / *Quantum Information & Computation* **10**(3–4):181–188 (2010), `DOI:10.26421/qic10.3-4-1`
  - Harry Buhrman, Richard Cleve, Ronald de Wolf, and Christof Zalka, *"Bounds for small-error and zero-error quantum algorithms"*, `arXiv:cs/9904019` (`focs99.tex` L717–724) / *FOCS 1999*, pp. 358–368, `DOI:10.1109/sffcs.1999.814607`
- **Blind Pro Auditor:** `audit-119` (strictly blind — zero access to `notes/*`)
- **Independent Gate 1 Verifier:** `check-79` (`notes/check-79-verify.py`)
- **Gate 3 Novelty Receipt:** `2026-12-10T09:14:18Z` (`watch-l`, `notes/novelty-gate3.md`, `PASS — 100% NOVEL`)
- **Status Label:** `written proof, internally audited` (not externally peer reviewed; not yet Lean-checked)

## Pass 1 (`audit-119`, `#2043`, `2026-12-10T09:40:07Z`) & Gate 1 (`check-79`, `#2044`, `2026-12-10T09:41:26Z`)

- **Core mathematical soundness:** **100% PASS** across Lemmas 2.1–2.2 (deferred measurement, Markov truncation, $Q_0(\mathsf{AND}_L) = Q_0^{\mathrm{exp}}(\mathsf{AND}_L) = L$), Lemmas 3.1–3.2 (shifted Chebyshev growth bound and certified rational Taylor constants), Theorem 1 (Master Polynomial Bound via continuous Bernoulli expectation $G(u)$, exact $(1-u)^M \mid G(u)$ divisibility, and universal/asymptotic consequences (1)–(5)), Corollary 2(1)–(2) (strong direct product and $\Theta(M\sqrt{N}+N)$ via dovetailed Las Vegas BBHT98 + HMW03 + classical verification), Lemmas 5.1–5.2 & Theorem 3 (alternating normal form of $F_{d,k}$, odd-$k$ and even-$k$ restrictions for both $k \equiv 0, 2 \pmod 4$, uniform $(\frac{1}{2e}-o(1))d^{(k+1)/2}$ bound for $Q_0^{\mathrm{exp}}$), Corollary 4 (simultaneous separation of $Q_0, \widehat{\mathrm{osdeg}}_{1/2}$ from $Q, \widetilde{\deg}, \mathrm{rdeg}, Q_0^{\mathrm{cert}}, Q_E^{\mathrm{cert}}$ on $F_{d,2}$), verbatim primary-source fidelity, and both exact verifiers (`verify.py` and independent from-scratch `notes/check-79-verify.py`).
- **1 blocking statement fix + 6 non-blocking polishes flagged (all applied prior to Pass 2):**
  1. *(Blocking)* `PROOF.md` L63 & L305 (Corollary 2(3)): replaced $O(\log(1/\varepsilon)(M\sqrt{N}+N))$ (which failed as $\varepsilon \to 1^-$) with $O(\log(2/\varepsilon)(M\sqrt{N}+N))$ using $r = \lceil \log_2(1/\varepsilon) \rceil \le \log_2(2/\varepsilon)$.
  2. *(Non-blocking)* Added formal definitions of $Q, \widetilde{\deg}, \mathrm{ndeg}, \mathrm{rdeg}, Q_0^{\mathrm{cert}}, Q_E^{\mathrm{cert}}, D^{\mathrm{cert}}$ in §2.1; clarified per-realization classical-randomness conditioning in Lemma 2.1(1); tightened Step 2 summation range to $\min(D, M-1)$; explicitly cited Markov truncation ($\gamma = 2$) in Corollary 2(1); made $d = Q_0(\mathsf{AND}_d) \le Q_0^{\mathrm{cert}} \le Q_E^{\mathrm{cert}} \le D^{\mathrm{cert}} = C = d$ self-contained in Corollary 4; aligned §6 verification description with `verify.py`; cleaned up legacy scout notes in `TARGET.md` L29, L31, L38 ($C_0(F_{d,2}) = C_1(F_{d,2}) = d$).

## Pass 2 (`audit-119`, `#2049`, `2026-12-10T09:45:14Z`): **PASS**

- Re-verified every blocking and non-blocking fix directly.
- Both `.venv/bin/python -B -W error -u targets/ambainis-0903.1291-nand-zero-error/verify.py` and `.venv/bin/python -B -W error -u targets/ambainis-0903.1291-nand-zero-error/notes/check-79-verify.py` pass with exit `0` and zero forbidden AST constructs.
- **Verdict:** **PASS** (zero remaining blocking or mathematical defects).
