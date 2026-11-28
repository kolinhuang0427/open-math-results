# Blind Adversarial Pro Audit — `targets/bendaniel-2611.24913-selector-derand/`

- **Auditor:** `audit-1` (Pro `auto`, strict blind audit — read only `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-1.md`, `notes/check-check-1.py`, and primary arXiv TeX/HTML cache `tools/.arxiv_cache/{abs/2611.24913.html,eprint/2611.24913/selector_equilibrium_arxiv.tex}`; never read author `verify.py` or other scratch notes).
- **Date:** 2026-11-28 UTC
- **Final Verdict (Pass 3 Delta Re-Audit):** **PASS** — All 4 Pass-1 defects and both Pass-2 regressions cleanly resolved with zero remaining issues; Theorem 1.4 (`main:efficient`) and Theorem 5.1 (`fc:efficient-quarter`) hold under the formally weaker fixed-size nondeterministic HSG hypothesis $\mathrm{HSG}_{\mathrm{lin}\text{-}\mathrm{NSIZE}}(\delta)$ (total size $\le (1+\delta)m$, $\delta > 0$) or $\mathrm{HSG}_{\mathrm{poly}\text{-}\mathrm{NSIZE}}(c)$ (total size $\le m^c$, $c > 1$), settling the `L349–352` open problem.
- **Charter Label:** `written proof, internally audited`

---

## 1. Final Audited Artifact Fingerprints (Pass 3 — PASS)

```text
663b0a56616844af797c0f8ab2f2d19a  targets/bendaniel-2611.24913-selector-derand/TARGET.md
a211245fa98547d89adbf46d25bf1461  targets/bendaniel-2611.24913-selector-derand/PROOF.md
7b328391190f90cca2e687b4094ae3fe  targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.md
73d4250362db472d9074ac43c6e76856  targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py
```

- **Independent Checker Execution:**
  - Command: `.venv/bin/python -u targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py`
  - Result: **EXIT 0**, **`PASS`** (`243` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`).

---

## 2. Primary-Source & Structural Verification

- **Primary source (`arXiv:2611.24913v2`, `cs.CC`, submitted `18 Nov 2026`, revised `19 Nov 2026`):** Title (*Sharp Bounds for Selector Advice and Oblivious Equilibrium Search*), author (Sebastian Ben Daniel), sole category (`cs.CC`), verbatim quote (`selector_equilibrium_arxiv.tex` L349–352), and compiled theorem numbering (`Theorem 1.4` = `main:efficient` at `L229`, `Theorem 5.1` = `fc:efficient-quarter` at `L890`) all verified exact.
- **Core proof verified airtight:** Pure nondeterministic 2-step king membership (`L43–44`, symmetrized & oriented $x \succ w$, Pippenger–Fischer $O(n^{k_L} \log n)$), deterministic hardwired $M_{\mathrm{emp}} = O(n^9)$ anchor / $(M_{\mathrm{emp}}+1)$ lookup tables (`L45–47`, exact $D w(x) = \max\{2^{j_{\mathrm{cut}}}(M_{\mathrm{emp}} t(x)), M_{\mathrm{emp}}\}$ and $T_0 \le 0$ branch), pure existential Goldwasser–Sipser verification (`L48–50`, $7/32 > 9/64 > 1/16$, $j_{\mathrm{GS}} = \lceil 3/\eta \rceil = O(n^4)$, $T \le |Y_{\mathbf a}| \le 2^d$), affine-hit predicate on $R_{n, k_t} \le R_{\max}(n)$ (`L51–53`, uniform $S_L^{\max}(n) = n^{C_L}$), uniform padding to $M(n) = n^{O_L(1)}$ with non-vacuous total-size bounds (`L57–68`), greedy halving for $K < n$ and $n < \max(2048, n_0(L))$ (`L29–30`), and per-block $(k_t, b_t, s_t, u_t)$ framing yielding $B \cdot (d(M(n)) + O(\log n)) = O_L(n)$ and deterministic $\mathrm{poly}(n)$ decoding (`L70–77`).

---

## 3. Resolution History (Pass 1 & Pass 2 Defects — All Verified Fixed in Pass 3)

- **Pass 1 defects (all 4 resolved in Pass 2):**
  1. Explicit all-nodes circuit-size convention (`L7`), non-vacuous $(1+\delta)m$ ($\delta > 0$) and $m^c$ ($c > 1$) hypotheses with exact padding bounds (`L65–66`), and honest `"formally weaker (implied by \mathrm H via Klivans–van Melkebeek)"` scope wording (`L5, L17`).
  2. Disambiguated $j_{\mathrm{cut}}$ vs $j_{\mathrm{GS}}$, derived $B \le 1 + (4n+12)/\log_2 n = O(n/\log n)$, and bounded $C_{\mathrm{GS}}$ Toeplitz hashing and verification size explicitly (`L31–50`).
  3. Uniform $M(n)$ independent of $r, k_t$ via $R_{\max}(n)$ and $S_L^{\max}(n)$, per-block $(k_t, b_t, s_t, u_t)$ framing, and $n < \max(2048, n_0(L))$ fallback (`L29–30, L51–75`).
  4. Symmetrized oriented tournament relation $x \succ w$ (`L23, L43`) and Pippenger–Fischer $O(n^{k_L} \log n)$ size (`L23, L44`), plus exact `Fraction` Goldwasser–Sipser and total-size padding assertions in `notes/check-check-1.py`.
- **Pass 2 regressions (both verified fixed in Pass 3):**
  1. `PROOF.md` `L31, L33, L35–36, L41`: Corrected $\sigma = (\epsilon/4)^3/2 = 2^{-22} n^{-3}$, $\lceil \log_2(1/\sigma) \rceil = 22 + \lceil 3\log_2 n \rceil \le 22 + 3\lceil \log_2 n \rceil$, $2^{j_{\mathrm{cut}} k_t} \le 2^{23} n^3$, $j_{\mathrm{GS}} \le 48 \cdot 2^{23} n^4 + 1$, and math-mode `$j_{\mathrm{cut}}$`/`$j_{\mathrm{GS}}$`.
  2. `PROOF.md` `L47`: Restored exact $D w(x) = \max\{2^{j_{\mathrm{cut}}} (M_{\mathrm{emp}} t(x)),\; M_{\mathrm{emp}}\}$.
  3. `notes/check-check-1.py`: Verified across `n in {2048, 2049, 4096, 8192, 16384}` with exact `Fraction` checks for `sigma == 2^{-22} n^{-3}`, `2^{j_cut * k_t} <= 2^{23} n^3`, `D * w(x) == max(2^{j_cut}(M t(x)), M)`, and all post-fix `PROOF.md` guards (`PASS`, exit `0`, zero floats).
