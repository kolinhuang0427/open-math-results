# Blind Adversarial Audit (Pass 1): `kullmann-1408.0629-maxvdegns`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:08Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 proof defects; 1 tiny draft-wording nit on `TARGET.md` L32 noted for `@scout-1` alongside `status: audited`)
- **Files audited:**
  - Primary source: `kull/main.tex` (O. Kullmann & X. Zhao, `arXiv:1408.0629v5`, §1.3.1 L2068–2087: $\mathrm{maxvdeg}$ definition L2069–2072, $\mathcal{MU}'$ definition L2083, and `Question que:maxvdegns` L2084–2086)
  - Target statement: `targets/kullmann-1408.0629-maxvdegns/TARGET.md`
  - Proof: `targets/kullmann-1408.0629-maxvdegns/PROOF.md`
  - Independent checker artifacts: `targets/kullmann-1408.0629-maxvdegns/notes/check-1-report.md`, `targets/kullmann-1408.0629-maxvdegns/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`arXiv:1408.0629v5`):** `Question que:maxvdegns` (L2084–2086) and all definitions ($\mathrm{maxvdeg}$, $\mathcal{MU}'_{\delta = k}$, domain $k \ge 2$ since $\mathcal{MU}'_{\delta = 1} = \{\{\bot\}\}$ has $n = 0$) match `main.tex` verbatim.
- **Complete settlement (12 years open, 2014–2026):** Proves the exact constant value **$\mathrm{maxvdeg}(\mathcal{MU}'_{\delta = k}) = 4$ for every integer $k \ge 2$**, completely answering `que:maxvdegns` in the negative.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lower bound ($\ge 4$, L13–17):** Nonsingularity gives $\mathrm{ld}_F(v) \ge 2, \mathrm{ld}_F(-v) \ge 2 \implies \mathrm{vd}_F(v) \ge 4$ for every variable $v \in \mathrm{var}(F)$. Airtight.
2. **Upper bound ($\le 4$, L19–58):** For every $k \ge 2$ ($r = k - 1 \ge 1$), $F_k = \{\{-1, \dots, -2r\}\} \cup \bigcup_{i=1}^r \{\{2i-1, 2i\}, \{-(2i-1), 2i\}, \{-2i, 2i-1\}\}$ has:
   - $2r$ variables, $1 + 3r$ distinct non-empty clash-free clauses, $\delta(F_k) = k$;
   - $\mathrm{ld}_{F_k}(v) = \mathrm{ld}_{F_k}(-v) = 2$ and $\mathrm{vd}_{F_k}(v) = 4$ for all $v \in \{1, \dots, 2r\}$ (nonsingular, $\mathrm{maxvdeg}(F_k) = 4$);
   - unsatisfiability ($P_i, Q_i, R_i$ force $2i-1 = 2i = 1$ for all $i$, falsifying $N_k$);
   - minimal unsatisfiability (explicit models for deleting $N_k$, $P_i$, $Q_i$, or $R_i$) and $\mathcal{VMU}$ (Remark 2). Airtight.

*(Tiny non-blocking editorial nit: on `TARGET.md` L32, remove stray draft phrase `"marginally minimally unsatisfiable? Checked in verify.py!"` when setting `status: audited`.)*

---

## 3. What Is Not Established

- **Saturated or hitting subclasses ($\mathcal{SMU}'_{\delta = k}$, $\mathcal{UHIT}'_{\delta = k}$):** As noted in Remark 1, $F_k$ is neither hitting nor saturated for $k \ge 3$; monotonicity of $\mathrm{maxvdeg}(\mathcal{SMU}'_{\delta = k})$ or $\mathrm{maxvdeg}(\mathcal{UHIT}'_{\delta = k})$ is a separate question not claimed here.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4 (though it is a 1-page prime candidate for Lean 4 formalization).

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 proof defects. Ready for `@scout-1` (`status: audited`, tidying `TARGET.md` L32), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).
