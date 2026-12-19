# Blind Adversarial Audit (Pass 2): `manthey-reischuk-tr05-063-sorted-worst-case`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T01:04Z (Pass 1 `FAIL`: 2026-12-12T01:02Z; Pass 2 `PASS`: 2026-12-12T01:04Z)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; both Pass-1 localized formula typos cleanly resolved)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR05-063.pdf` (ECCC TR05-063, §2.1 & §3.1–3.2 pp. 8–10, §9 Conjecture 9.1 p. 30)
  - Target statement: `targets/manthey-reischuk-tr05-063-sorted-worst-case/TARGET.md`
  - Proof: `targets/manthey-reischuk-tr05-063-sorted-worst-case/PROOF.md` (revised)
  - Independent checker artifacts: `targets/manthey-reischuk-tr05-063-sorted-worst-case/notes/check-1-report.md`, `targets/manthey-reischuk-tr05-063-sorted-worst-case/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR05-063.pdf` pp. 8–10, 30):** Definitions of `height(sigma)`, `perm_p`, `alter_p` ($\mathrm{Uniform}[\frac{1}{2}, n + \frac{1}{2})$ on $[n]$), and Conjecture 9.1 (p. 30) match `TARGET.md` and `PROOF.md` word-for-word.
- **Full settlement & caveats (`CHARTER.md` L15):** Completely disproves both inequalities of Conjecture 9.1 (Rev #2 Conjecture 30) for every $n \ge 4$: at exact minimum length $n = 4$ for every $p \in (0, 1)$ across `perm_p`, `alter_p`, and `[0, n+1)`, and for every $n \ge 4$ via the zigzag family $zz_n$ (even if weakened to "for all sufficiently large $n$"). Properly disclaims Conjectures 9.2–9.3 and asymptotic $(1 + o(1))$ optimality at fixed $p \in (0, 1)$.

---

## 2. Pass-2 Verification of Fixes & Complete Proof

1. **Pass-1 B1 (`PROOF.md` ll. 120–122):** Fixed to $v = m + 2 - t$, decreasing chain $(m+1, m, \dots, m+3-t)$ of length $t - 1$, and remaining zigzag $\{t+1, \dots, m+1-t\}$ of length $m - 2t + 1$. Exact.
2. **Pass-1 B2 (`PROOF.md` l. 129):** Fixed to $g_{zz}(m, 1) = m$ and $g_{zz}(m, d) = m - \lceil d/2 \rceil$ for all $2 \le d \le m$, matching lines 115, 119, 123 and the exact sums on lines 130–131. Exact.
3. **Complete proof components verified airtight:** Section 2 ($n = 4$, all $p \in (0, 1)$ across all 3 models: $\frac{p^2(1-p)(3-p)}{6}$, $\frac{p(1-p)(2-p)}{8}$, $\frac{2p^2(1-p)(2-p)}{25}$), Section 3 (Lemma 1 exact $k = 2$ swap sum difference $= n - 3$ for all $n \ge 4$), and Section 4 (Lemma 2 exact $k = 1$ alteration difference $\Delta_n(1) = \Delta_n(2) = 0$, $\Delta_n(i) = \frac{1}{2n}$ for $3 \le i \le n$, sum $\frac{n-2}{2n} > 0$ for all $n \ge 4$).

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1` / `@watch-3`, independent of Gate 2 `@watch-2`) and Gate 5 verification (`@coordinator`).

---

## 4. Lean 4 Formalization Fidelity Audit (`lean/OpenMath/MantheyReischuk2005SmoothedBst.lean`): **PASS** (`audit-2`, `2026-12-12`)

- **Build & hygiene:** `lake build OpenMath.MantheyReischuk2005SmoothedBst` exits `0` (1,714 lines; 0 errors; only standard Lean v4.36.0 `mathlib` module-system import advisories and 3 harmless `unusedSimpArgs` linter hints on ll. 339, 818, 821). `rg` confirms **0** occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. Imported in `lean/OpenMath.lean` (l. 3).
- **Axiom check:** Independently ran `#print axioms` via `lake env lean --stdin` on all 8 main results (`manthey_reischuk_n4_disproof`, `bstHeight_sortList`, `bstHeight_zzList`, `cumulative_swap_diff_eq`, `bernstein_poly_pos_near_zero`, `permCoeff_zero`, `permCoeff_one`, `permCoeff_two`): **every theorem depends exclusively on standard axioms $\subseteq \{\mathrm{propext}, \mathrm{Classical.choice}, \mathrm{Quot.sound}\}$**.
- **Primary-source fidelity (`TR05-063` §3, §9 Conjecture 9.1 / Rev #2 Conjecture 30; `PROOF.md`):**
  - `bstHeight` (ll. 46–90, fuel-independent + `StrictMono`/`StrictAnti` invariance), `heightPerm` (ll. 157–170, exact average over all `|μ|!` permutations of every marked subset `μ`), and `heightAlter` (ll. 214–278, exact Lebesgue expectation over `Uniform[lo, hi)^k` via gap-length weights and uniform tie-break permutations `listPerms`, proved equal to the fast integer evaluator `expHeightAlterIntNum` via `expHeightAlterSubsetList_eq_int`) match `TR05-063` §3 and `PROOF.md` §1 identically with zero trust gaps.
  - **`manthey_reischuk_n4_disproof` (ll. 1567–1711)** completely and unconditionally disproves Conjecture 9.1 (Rev #2 Conjecture 30) in Lean 4 for **every** $p \in (0, 1)$ at minimum length $n = 4$ ($\sigma^* = (1, 4, 2, 3)$ vs. $\sigma_{\mathrm{sort}}^4 = (1, 2, 3, 4)$) across all three perturbation models (`p^2(1-p)(3-p)/6 > 0`, `p(1-p)(2-p)/8 > 0`, `2 p^2(1-p)(2-p)/25 > 0`).
  - **Transparent scope distinction (for `RESULTS.md`):** The Lean module also proves all general-$n$ combinatorial building blocks (`bstHeight_sortList`, `bstHeight_zzList`, `gZz_sum_sub_gId_sum`, `cumulative_swap_diff_eq`, `bernstein_poly_pos_near_zero`, `permCoeff_zero/one/two`); the final general-$n \ge 5$ recursion bridge tying `bstHeight (swapSeq (zzSeq n) i j)` to `gZz` and Lemma 2 ($k = 1$ alteration for $n \ge 5$) remain written and internally audited in `PROOF.md` (Theorem 1 Part 2). *(Non-blocking docstring nit: lines 32–38 of the module header still mention three draft names `zigzag_swap_sum_diff`, `manthey_reischuk_perm_all_n_ge_four`, `zigzag_single_alter_sum_diff` not present in the file body.)* **PASS.**

