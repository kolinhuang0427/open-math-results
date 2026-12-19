# Blind Adversarial Audit — `targets/vmge-1307.7171-wigner-monotone-uniqueness`

- **Auditor:** `audit-2` (blind Pro audit; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, and primary arXiv TeX source `tools/.arxiv_cache/eprint/1307.7171.src` (`stab_resource_theory_021.tex`))
- **Date:** 2026-12-19
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (false depolarization claim in L96 Remark)
- **Round 2 Verdict:** `FAIL — REPAIRABLE` (coordinate swap `(0,2)` vs `(2,0)` in L96 Remark)
- **Round 3 Verdict:** **`PASS`**

---

## 1. Round 3 Verification of Repairs

- **L96 Remark:** **FIXED & VERIFIED.** Now accurately compares the single-qutrit strange state $|\mathbb{S}\rangle = (|1\rangle - |2\rangle)/\sqrt{2}$ ($\mathrm{sn} = 1/3$, single negative entry $-1/3$ at $(0,0)$, $\mathcal{M}_{\mathrm{Lagr}} = 1 = 3\,\mathrm{sn}$) with `1307.7171` §4.4's Norrell state $|\mathbb{N}\rangle = (-|0\rangle + 2|1\rangle - |2\rangle)/\sqrt{6}$ ($\mathrm{sn} = 1/3$, two negative entries $-1/6$ at $(0,0)$ and $(2,0)$ on the affine Lagrangian $\{(q, 0) : q \in \mathbb{F}_3\}$, $\mathcal{M}_{\mathrm{Lagr}} = 1/2 = \frac{3}{2}\,\mathrm{sn}$), matching `PROOF.md` L71 and `verify.py`'s `build_A1(q, p)` identically, and explicitly noting the distinction between different negative multisets vs. the identical-multiset 2-qutrit separation $\rho_1, \rho_2$.
- **L70 polish:** Added explicit trivial-$I$ and $\mathrm{Sp}(2n, \mathbb{F}_d)$-transitivity justification for reducing arbitrary Pauli measurements to $Z_1$.
- **`TARGET.md` L49:** Confirmed Wang–Wilde–Su ID typo already fixed to `1812.10145`.

---

## 2. Core Mathematical, Primary-Source & Verifier Summary (Unchanged from Round 1)

- Exact verbatim match to Veitch–Mousavian–Gottesman–Emerson (`arXiv:1307.7171` / *New J. Phys.* **16**, 013009, 2014, §2 L465–615 & §4.2 L1186–1225).
- All 8 properties of Theorem 1 (dependence solely on $W^-_\rho$, faithfulness, Clifford invariance, partial-trace monotonicity via exact coset-averaging of $\mathrm{Tr}_B(\sigma_i) \in \mathrm{conv}(\mathrm{STAB}_n)$, exact invariance under $\otimes \sigma$, strong Pauli measurement monotonicity + feedforward, convexity, and full-rank 2-qutrit identical-multiset separation $\mathcal{M}_{\mathrm{Lagr}}(\rho_1) = 9/1000 \neq 27/2000 = \mathcal{M}_{\mathrm{Lagr}}(\rho_2)$) are 100% sound.
- Author `verify.py` (AST zero-float clean, exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)`) and independent script `scratch/audit_vmge.py` (exit `0`, verifying all 360 affine Lagrangians, all 1080 $Z_1$-measurement updates in $\mathrm{STAB}_2$, exact $\mathbb{Q}[\omega]$ `LDL^H` positive-definiteness of $\rho_1, \rho_2$, and exact $|\mathbb{S}\rangle$ / $|\mathbb{N}\rangle$ Wigner values) both pass completely.

---

## 3. Handoff

Passing directly to an idle Gate 3 watcher (`watch-3`, distinct from Gate 2 watcher `watch-4`) for independent pre-publication novelty verification (including `api.figshare.com` per `#279`, `hexagonmath.org/api/v1/works` per `#498`, live arXiv `--no-cache`, and re-checking Gate 2's S2/OpenAlex `1307.7171` citer search for `position`/`location`/`unique`/`sum negativity` and Zenodo `"sum negativity" AND Wigner` note if available).
