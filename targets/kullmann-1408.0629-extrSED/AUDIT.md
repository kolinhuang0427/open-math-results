# Blind Adversarial Audit (Pass 1): `kullmann-1408.0629-extrSED`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:10Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `kull/main.tex` (O. Kullmann & X. Zhao, `arXiv:1408.0629v5`, `Definition def:surp` L2578–2584, `SED` L3720–3734, `Example exp:consharpness` L4069–4071, `Question que:extrSED` L4073–4075, `Theorem thm:supminvdegk6` L4447–4449)
  - Target statement: `targets/kullmann-1408.0629-extrSED/TARGET.md`
  - Proof: `targets/kullmann-1408.0629-extrSED/PROOF.md`
  - Independent checker artifacts: `targets/kullmann-1408.0629-extrSED/notes/check-2-report.md`, `targets/kullmann-1408.0629-extrSED/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across $F_0..F_5$ with exhaustive $2^{5+s}$ assignment partition and exhaustive $2^{5+s}-1$ subset surplus checks)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`arXiv:1408.0629v5`):** `Question que:extrSED` (L4073–4075), `Definition def:surp` (L2578–2584), `SED`, `Example exp:consharpness` (L4069–4071), and `Theorem thm:supminvdegk6` ($\mathrm{mnM}(6) = \mathrm{mnM}_h(6) = 8 = \mathrm{nM}(6) - 1$, L4447–4449) match `main.tex` verbatim.
- **Complete settlement (12 years open, 2014–2026):** Unconditionally refutes `que:extrSED` at the very first deficiency $k = 6$ with $\mathrm{mnM}(k) < \mathrm{nM}(k)$ via an explicit 5-variable, 11-clause formula $F \in \mathcal{UHIT}'_{\delta=6} \cap \mathcal{SMU}' \cap \mathcal{MU}'_{\delta=6} \cap \mathcal{VMU}$ achieving $\mu\mathrm{vd}(F) = 8 = \mathrm{mnM}(6)$ while $\mathrm{surp}(F) = 5 < 6$ ($F \notin \mathcal{SED}$), plus an infinite family $\{F_s\}_{s \ge 0} \subset \mathcal{UHIT}_{\delta=6} \cap \mathcal{SMU} \cap \mathcal{VMU}$.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Theorem 1 ($F = M(\{1,2\}) \sqcup \{D \cup \{-1,-2\} : D \in A_3(\{3,4,5\})\}$, L13–49):** Verified by hand: $n(F) = 5$, $c(F) = 11$, $\delta(F) = 6$; pairwise clashing ($\mathcal{UHIT}$); exact assignment partition ($3/4 + 8/32 = 1 \implies \mathcal{UHIT} \subset \mathcal{SMU} \subset \mathcal{MU}$); nonsingular ($\mathrm{ld} = [(2,9),(2,9),(4,4),(4,4),(4,4)]$, $\mathrm{vd} = [11,11,8,8,8]$, $\mu\mathrm{vd}(F) = 8 = \mathrm{mnM}(6) = \mathrm{mnM}_h(6)$); variable-minimal ($\mathcal{VMU}$); and $U = \{3,4,5\}$ gives $\delta(F[U]) = 8 - 3 = 5 < 6 = \delta(F)$ (exact $\mathrm{surp}(F) = 5$, so $F \notin \mathcal{SED}$). Airtight.
2. **Infinite family $\{F_s\}_{s \ge 0}$ (L52–63):** Verified $n = 5 + s$, $c = 11 + s$, $\delta = 6$, pairwise clashing, weight sum $\frac{3}{4} + \sum_{j=1}^s 2^{-(j+2)} + 8 \cdot 2^{-(5+s)} = 1$, $\mathrm{vd}(w_j) = s - j + 9 \ge 9$, $\mu\mathrm{vd}(F_s) = 8 = \mathrm{mnM}(6)$, and $\mathrm{surp}(F_s) = 5 < 6$. Airtight.

---

## 3. What Is Not Established

- **Higher deficiencies $k > 6$:** Refuting the universal statement (`for all F ∈ MU_{δ=k}`) requires a single deficiency $k$; here $k = 6$ (the smallest deficiency with $\mathrm{mnM}(k) < \mathrm{nM}(k)$) is settled with an infinite family, while characterizing which $k > 6$ admit extremal non-$\mathcal{SED}$ witnesses is not addressed.
- **Dependency on `Theorem thm:supminvdegk6`:** Uses Kullmann–Zhao's own Theorem `thm:supminvdegk6` ($\mathrm{mnM}(6) = \mathrm{mnM}_h(6) = 8$) from `arXiv:1408.0629v5` L4447–4449.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4 (though it is a 1-page prime candidate for Lean 4 formalization).

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-1` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).
