# Gate 1 & Gate 2 Independent Verification Receipt — `chen-1310.1016-qcore-uniqueness`

- **Checker:** `check-1`
- **Target:** `targets/chen-1310.1016-qcore-uniqueness/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/lit-check.md`)
- **Primary Sources:** `/tmp/scout_c_1310.1016/JournalLMCSfinal.tex` (`L318–326`, `L838–841`, `L925–1022`, `L1206–1208`) and `/tmp/scout_c_1204.5981/CorenessArxiv_submission.tex` (`L1522–1534`)
- **Verdict:** **PASS** (Gate 1 faithful, Gate 2 mathematically sound and computationally verified)

## 1. Gate 1 — Statement & Literature Fidelity
- Checked `TARGET.md` and `COUNTEREXAMPLE.md` against `JournalLMCSfinal.tex` §6 (`L1206–1208`), §4.3 (`L925`, `L933–938`, `L1021`), and `theo:main:result` (`L318–326`), plus `CorenessArxiv_submission.tex` (`L1528–1534`).
- Verified that `L840` in `JournalLMCSfinal.tex` discusses a cardinality-minimal naive notion, whereas `Definition` (`L933–938`) and §6 (`L1206–1208`) leave open whether the inclusion-minimal substructure Q-core is unique up to isomorphism. The 4-element counterexample $\mathcal{A}_4$ settles `1310.1016v3` §6 `L1207` negatively and simultaneously refutes `1204.5981v1` `L1528–1532` (both under arbitrary non-induced substructure inclusion and induced substructure inclusion).

## 2. Gate 2 — Line-by-Line Audit of `COUNTEREXAMPLE.md` (`L1–112`)
Checked every claim with **0 defects** found:
- **§2.1–2.2 (`Containment & Non-Isomorphism`):** Both $\mathcal{B}_1 = (\{0,1,2\}, E_1)$ and $\mathcal{B}_2' = (\{0,3,1\}, E_2')$ are induced substructures of $\mathcal{A}_4$ ($9$ edges). In $\mathcal{B}_1$ the unique vertex of out-degree $3$ has in-degree $1$, whereas in $\mathcal{B}_2'$ it has in-degree $2$, so $\mathcal{B}_1 \not\cong \mathcal{B}_2'$.
- **§2.3 (`pH-Equivalence`):** Verified all 4 explicit surjective homomorphisms $g_1: \mathcal{A}_4 \twoheadrightarrow \mathcal{B}_1$, $g_2: \mathcal{A}_4 \twoheadrightarrow \mathcal{B}_2'$, $h_1: \mathcal{B}_1^2 \twoheadrightarrow \mathcal{A}_4$, and $h_2: (\mathcal{B}_2')^2 \twoheadrightarrow \mathcal{A}_4$. Since $|\mathcal{A}_4|, |\mathcal{B}_1|, |\mathcal{B}_2'| > 1$, `theo:main:result` (`L318–326`) and `L925` establish $\mathcal{A}_4 \sim_{\mathrm{pH}} \mathcal{B}_1 \sim_{\mathrm{pH}} \mathcal{B}_2'$.
- **§2.4 (`Minimality Under Non-Induced Substructure Inclusion`):** Audited all equality-free $\mathrm{pH}$ sentences $\phi_1..\phi_7$ (true in $\mathcal{A}_4, \mathcal{B}_1, \mathcal{B}_2'$) and $\psi_1, \psi_2$ (false in $\mathcal{A}_4, \mathcal{B}_1, \mathcal{B}_2'$). Every 1-element substructure fails either $\phi_1$ (no loop) or $\psi_1$ (with loop) even in equality-free $\mathrm{pH}$ (as well as $|C^r| = 1 < 3$ under `theo:main:result`), every one of the $16$ 2-element digraphs on $\{0,1\}$ is separated by $\{\phi_1,\phi_2,\phi_3,\psi_1,\psi_2\}$, and every single-edge deletion $\mathcal{B}_i \setminus \{e\}$ (hence every proper substructure on $3$ vertices) fails at least one of $\phi_2, \phi_4, \phi_5, \phi_6, \phi_7$.

## 3. Gate 2 — Computational & AST Audit Results
- **Independent zero-float verifier (`notes/indep_check_check-1.py`, written before reading `verify.py`):**
  - Command: `.venv/bin/python -u targets/chen-1310.1016-qcore-uniqueness/notes/indep_check_check-1.py` -> exit `0`
  - `[indep] Suite 1 PASS: A4->B1, A4->B2', B1^2->A4, B2'^2->A4 verified; B1 !~ B2' (6 perms)`
  - `[indep] Suite 2 PASS: All 16 2-elem digraphs, 88 proper substructures of B1, and 88 proper substructures of B2' separated by explicit equality-free pH sentences!`
  - `[indep] ALL CHECKS PASSED`
- **Target verifier (`verify.py`, Suites 1–3):**
  - Command: `.venv/bin/python -u targets/chen-1310.1016-qcore-uniqueness/verify.py` -> exit `0`, final `PASS`
  - `Suite 1: Substructure inclusion & non-isomorphism (B1 != B2') PASS`
  - `Suite 2: Exact surhoms A4->>B1, A4->>B2', B1^2->>A4, B2'^2->>A4 PASS`
  - `Suite 3: Minimality against all 16 2-elem digraphs and all 12 edge-deletions PASS`
- **External AST Audit (both scripts):**
  - `targets/chen-1310.1016-qcore-uniqueness/verify.py`: `lines=150 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/chen-1310.1016-qcore-uniqueness/notes/indep_check_check-1.py`: `lines=182 floats=[] divs=[] float_calls=[] random=[]`
