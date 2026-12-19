# Blind Adversarial Audit (Pass 1): `kullmann-1408.0629-elimlit`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:07Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `kull/main.tex` (O. Kullmann & X. Zhao, `arXiv:1408.0629v5`, L2685–2750: `lem:charakmarsat`, `Question que:elimlit` L2718–2720, `lem:uhit1l` L2723–2728, `lem:auxSMUSAT` L2740–2747)
  - Target statement: `targets/kullmann-1408.0629-elimlit/TARGET.md`
  - Proof: `targets/kullmann-1408.0629-elimlit/PROOF.md`
  - Independent checker artifacts: `targets/kullmann-1408.0629-elimlit/notes/check-2-report.md`, `targets/kullmann-1408.0629-elimlit/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across 124 $\mathcal{SMU}$ formulas / 1,667 triples + Remark 1 $F_0$)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`arXiv:1408.0629v5`):** `Question que:elimlit` (L2718–2720), `lem:uhit1l` (L2723–2728), and `lem:auxSMUSAT` (L2740–2747) match `main.tex` verbatim.
- **Transparent scope:** Completely resolves **Part 1** (literal elimination on $F \in \mathcal{SMU}$) in the negative by proving it lies in $\mathsf{AC}^0 \subseteq \mathsf{L} \subseteq \mathsf{P}$ (time $O(|F| \cdot \|F\|)$), refuting conjectured $\mathsf{NP}$-completeness unless $\mathsf{P} = \mathsf{NP}$ (indeed $\mathsf{AC}^0 / \mathsf{L} = \mathsf{NP}$). Explicitly leaves **Part 2** (whether marginality on general $F \in \mathcal{MU}$ is $\mathsf{coNP}$-complete) open.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 (Self-contained proof of saturation splitting `lem:auxSMUSAT(3)`, L23–38):** Verified injectivity of $E \mapsto E \setminus \{\neg \ell\}$ on $F_{\neg \ell}$ (clash with $F \in \mathcal{MU}$ if two clauses differ only by $\neg \ell$), unsatisfiability of $\varphi * F$, and minimality via both cases $\neg \ell \in E$ and $\neg \ell \notin E$ (using saturation on $E \cup \{\ell\}$). Airtight.
2. **Theorem 1 (`(1) ⇔ (2) ⇔ (3)`, L42–68):** Verified all four implications `(3) ⇒ (2)` (automatic $\neg x \in D$ via saturation on $D \cup \{\neg x\}$), `(2) ⇒ (3)` (clash-freeness of $C$), `(1) ⇒ (2)` (subsumption), and `(2) ⇒ (1)` (picking $\ell \in C' \setminus D$ and splitting via Lemma 1 to obtain a model of $F \setminus \{D\}$ with $\tau(\ell) = 1$, satisfying $C'$ and hence $F' \setminus \{D\}$), plus the $|C| = 1$ edge case. Airtight.
3. **Corollary 2 & Remarks (L72–87):** Verified $\mathsf{AC}^0 \subseteq \mathsf{L} \subseteq \mathsf{P}$ membership ($O(|F| \cdot \|F\|)$ time) and Remark 1's 5-clause $\mathcal{MU} \setminus \mathcal{SMU}$ counterexample $F_0$ showing saturation is essential. Airtight.

---

## 3. What Is Not Established

- **Part 2 of `que:elimlit`:** Whether deciding marginality for general $F \in \mathcal{MU}$ is $\mathsf{coNP}$-complete remains open (explicitly not claimed here).
- **Review & formalization status:** Internal blind Pro audit and exact SAT verification are not external peer review, and the proof is not yet formalized in Lean 4 (though it is a 7-line prime candidate for Lean 4 formalization).

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-1` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).
