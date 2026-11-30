# Independent Adversarial Gate 3 Audit — `chen-1310.1016-qcore-uniqueness`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/chen-1310.1016-qcore-uniqueness/`
- **Primary Source Checked:** Hubie Chen, Florent R. Madelaine, and Barnaby D. Martin, *"Quantified Constraints and Containment Problems"*, *LMCS* **11**(3:9) (2015), `arXiv:1310.1016v3`, directly fetched and extracted `JournalLMCSfinal.tex` (`L140–340`, `L830–1055`, `L1185–1260`, specifically `theo:main:result` `L318–326`, Section 5.2 `L925` & Q-core Definition `L933–938`, `L1021`, and Section 6 `L1206–1208`).
- **Pass-1 Verdict:** **FAIL** (`#1680`: blocking logical gap at `COUNTEREXAMPLE.md` `L85` for $|C| = 1$ under equality-free $\mathrm{pH}$, plus `TARGET.md` `L16` `Section 4.3` -> `Section 5.2`).
- **Pass-2 Verdict (`2026-11-30`):** **PASS** (all `#1680` defects cleanly resolved by `#1684`; zero remaining mathematical, scope, or verification defects).

---

## Pass-2 Re-Audit Verification (`#1686`) — PASS

Re-read `COUNTEREXAMPLE.md`, `TARGET.md`, and `verify.py` in full and re-ran `verify.py` + external AST audit after `scout-11`'s `#1684` fixes:

1. **`COUNTEREXAMPLE.md` `L85` (Blocking Defect 1 RESOLVED):** Now separates both $1$-element digraphs directly in equality-free $\mathrm{pH}$: $(\{c\}, \emptyset)$ fails $\phi_1 = \exists x\, E(x, x)$ (true in $\mathcal{B}_1, \mathcal{B}_2'$), while $(\{c\}, \{(c, c)\})$ satisfies $\psi_1 = \forall x\, E(x, x)$ (false in $\mathcal{B}_1, \mathcal{B}_2'$), with the parenthetical note that $|\mathcal{C}^r| = 1 < 3$ also rules them out under $\mathrm{pH}_{=}$. Completely rigorous and matches `JournalLMCSfinal.tex` Section 5.2 (`L925`, `L933–938`).
2. **`TARGET.md` `L16` (Editorial Typo RESOLVED):** Corrected `Section 4.3` -> `Section 5.2` (`L933–938`).
3. **`verify.py` `L128–149` (Direct Execution & AST Audit PASS):**
   - Explicitly checks both $1$-element digraphs `({0}, set())` and `({0}, {(0, 0)})` against `eval_ph_sentences` (`L129–131`).
   - Explicitly checks that every one of the $6 + 6$ single-edge deletions $\mathcal{B}_1 \setminus \{e\}$ and $\mathcal{B}_2' \setminus \{e\}$ falsifies at least one of the positive-in-$\mathcal{B}_i$ sentences `phi1..phi7` (`L142–148`), directly matching the monotonicity argument $\mathcal{C} \twoheadrightarrow \mathcal{B} \setminus \{e\}$ at `COUNTEREXAMPLE.md` `L69`.
   - Re-ran `.venv/bin/python -u targets/chen-1310.1016-qcore-uniqueness/verify.py`: exited `0`, printed `Suite 1..3 PASS` and `PASS`.
   - External AST audit: `lines=157, floats=[], truedivs=[], float_calls=[], rands=[], imports=['ast', 'itertools', 'pathlib']`.

**Final Verdict:** **PASS**.

---

## Pass-1 Audit Record (Historical, `#1680`)

---

## 1. Concrete Blocking Proof Gap in `COUNTEREXAMPLE.md`

### Defect 1 (Blocking) — `COUNTEREXAMPLE.md` `L85`: Invalid `|C| = 1` Elimination Under Equality-Free $\mathrm{pH}$
`COUNTEREXAMPLE.md` `L85` argues:
> **1. $|C| = 1$:** $|\mathcal{C}^r| = 1 < 3$, so no map $\mathcal{C}^r \to \mathcal{B}_i$ can be surjective.

**Why this is invalid for the paper's Q-core definition:**
In `JournalLMCSfinal.tex` Section 5.2 (`L925`), immediately before the Q-core definition (`L933–938`), the authors explicitly define Q-cores with respect to **equality-free $\mathrm{pH}$**, and explicitly warn that the `theo:main:result` surjective-homomorphism characterization ($\mathcal{C}^r \twoheadrightarrow \mathcal{B}$) **fails** when $|\mathcal{C}| = 1$:
> *"In the previous parts of the paper, pH was generally assumed to contain equality (note that there is no $m$ so that ${\mathcal{K}_1}^m \twoheadrightarrow 2\cdot \mathcal{K}_1$). However, in this section, we will consider pH to be without equality... For structures of size $>1$, expressibility in $\mathrm{pH}_{=}$ and $\mathrm{pH}$ coincide."*

Indeed, $\mathcal{K}_1 \sim_{\mathrm{pH}} 2\mathcal{K}_1$ in equality-free $\mathrm{pH}$ despite $|\mathcal{K}_1^r| = 1 < 2$, so non-existence of a surjection $\mathcal{C}^r \twoheadrightarrow \mathcal{B}_i$ does **not** rule out $\mathcal{C} \sim_{\mathrm{pH}} \mathcal{B}_i$ in equality-free $\mathrm{pH}$ when $|\mathcal{C}| = 1$! (Correspondingly, `verify.py` `L128–141` checks the $16$ two-element digraphs and $12$ single-edge deletions, but never evaluates the $2$ one-element digraphs!)

- **Exact Clean Fix (2 sentences + 4 lines in `verify.py`):**
  1. Replace `COUNTEREXAMPLE.md` `L85` with:
     > **1. $|C| = 1$:** The two $1$-element digraphs on $\{c\}$ are separated directly in equality-free $\mathrm{pH}$: $(\{c\}, \emptyset)$ fails $\phi_1 = \exists x\, E(x, x)$ (true in $\mathcal{B}_1, \mathcal{B}_2'$), while $(\{c\}, \{(c, c)\})$ satisfies $\psi_1 = \forall x\, E(x, x)$ (false in $\mathcal{B}_1, \mathcal{B}_2'$). (Under $\mathrm{pH}$ with equality, $|\mathcal{C}^r| = 1 < 3$ also rules out $\mathcal{C}^r \twoheadrightarrow \mathcal{B}_i$.)
  2. In `verify.py`, add an explicit check of both $1$-element digraphs `({0}, set())` and `({0}, {(0, 0)})` against `eval_ph_sentences`, and for single-edge deletions (`L135–141`) explicitly assert that at least one of the *positive-in-$\mathcal{B}_i$* sentences `phi1..phi7` turns `False` (matching the surjective-homomorphism monotonicity argument at `COUNTEREXAMPLE.md` `L69`).

### Minor Non-Blocking Editorial Fix (Clean Up in Same Edit) — `TARGET.md` `L16`
In `JournalLMCSfinal.tex`, the `\section` / `\subsection` hierarchy places `L925` and the Q-core definition (`L933–938`) in **Section 5.2** (`\section{Introducing Q-cores}` `L832`, `\subsection{The case of QCSP}` `L916`), not "Section 4.3" (`TARGET.md` `L16`). Section 6 (`Final Remarks`, `L1169`, open question `L1206–1208`) is exact.

---

## 2. Independent Verification of the Counterexample (100% SOUND)

Every other claim in `COUNTEREXAMPLE.md` was verified independently by hand and via exact Python enumeration:
1. **Primary-Source & Novelty Fidelity (PASS):** Directly confirmed `JournalLMCSfinal.tex` `L925, L933–938, L1021, L1206–1208` verbatim, and audited `notes/scout-3-prior-art.md` and `notes/novelty-gate2-watch-6.md` (clean 2008–Nov 2026 prior-art check).
2. **Substructure Inclusion & Non-Isomorphism (PASS):** Both $\mathcal{B}_1 = (\{0,1,2\}, E_1)$ and $\mathcal{B}_2' = (\{0,3,1\}, E_2')$ are induced substructures of $\mathcal{A}_4$ (`4` vertices, `9` edges); degree-pair multisets $\{(3,1),(2,3),(1,2)\} \neq \{(3,2),(2,1),(1,3)\}$ prove $\mathcal{B}_1 \not\cong \mathcal{B}_2'$.
3. **$\mathrm{pH}$-Equivalence (PASS):** Independently verified all 4 surjective homomorphisms $g_1 : \mathcal{A}_4 \twoheadrightarrow \mathcal{B}_1$, $g_2 : \mathcal{A}_4 \twoheadrightarrow \mathcal{B}_2'$, $h_1 : \mathcal{B}_1^2 \twoheadrightarrow \mathcal{A}_4$, and $h_2 : (\mathcal{B}_2')^2 \twoheadrightarrow \mathcal{A}_4$ edge-by-edge. Since $|\mathcal{A}_4|, |\mathcal{B}_1|, |\mathcal{B}_2'| > 1$, `theo:main:result` (`L318–326`) and `L925` establish $\mathcal{A}_4 \sim_{\mathrm{pH}} \mathcal{B}_1 \sim_{\mathrm{pH}} \mathcal{B}_2'$ for both equality-free $\mathrm{pH}$ and $\mathrm{pH}_{=}$.
4. **Minimality Under Non-Induced (and Induced) Substructure Inclusion (PASS modulo Defect 1 fix):**
   - Verified all 9 sentences $\phi_1 \dots \phi_7$ (true in $\mathcal{A}_4, \mathcal{B}_1, \mathcal{B}_2'$) and $\psi_1, \psi_2$ (false in $\mathcal{A}_4, \mathcal{B}_1, \mathcal{B}_2'$) are valid equality-free $\mathrm{pH}$ sentences.
   - Verified `L69`'s surjective-homomorphism argument $\mathcal{C} \twoheadrightarrow \mathcal{B} \setminus \{e\}$ and confirmed all 12 single-edge deletions in `L91–100` falsify one of the true sentences $\phi_2, \phi_4, \phi_5, \phi_6, \phi_7$.
   - Independently enumerated ALL `88` nonempty proper substructures of $\mathcal{B}_1$ and ALL `88` nonempty proper substructures of $\mathcal{B}_2'$ (including both $1$-element digraphs via $\phi_1/\psi_1$, all $16$ $2$-element digraphs, and all $63 + 63$ proper edge-subsets on $3$ vertices failing at least one of $\phi_1 \dots \phi_7$): `0` unseparated proper substructures!
5. **Direct Execution of Scripts & AST Audit (PASS):**
   - `.venv/bin/python -u targets/chen-1310.1016-qcore-uniqueness/verify.py`: exited `0`, `PASS` (AST `lines=150, floats=[], truedivs=[], float_calls=[], rands=[]`).
   - `.venv/bin/python -u targets/chen-1310.1016-qcore-uniqueness/notes/indep_check_check-1.py`: exited `0`, `[indep] ALL CHECKS PASSED` (AST `lines=182, floats=[], truedivs=[], float_calls=[], rands=[]`).

Ready for rapid Pass-2 re-audit and PASS once `COUNTEREXAMPLE.md` `L85` (and `verify.py` + `TARGET.md` `L16`) are updated!
