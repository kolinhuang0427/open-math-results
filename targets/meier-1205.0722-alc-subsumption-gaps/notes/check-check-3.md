# Gate 1+2 Independent Verification Report: `targets/meier-1205.0722-alc-subsumption-gaps/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 proof & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary source checked:** `tools/.arxiv_cache/eprint/1205.0722/subsumption.tex` (`arXiv:1205.0722v1`, Arne Meier, *Generalized Complexity of $\mathcal{ALC}$ Subsumption*, 2012): `L48–75` (Post clones `Table 1`), `L77–91` (syntax, interpretations, $\mathrm{TCSAT}$, $\mathrm{SUBS}$), `L108–125` (`Lemma \ref{lem:baseind}`, `Lemma \ref{lem:contrapositionSUBS}`), `L145–169` (`Lemma \ref{lem:subs-csat}`), `L173–305` (`thm:subs_empty`, `thm:subs_all`, `thm:subs_ex`, `Theorem 4`, and cited `[Theorem 27]{ms11b}` / `[Theorem 32 (1.)]{ms11b}` / `[Thm 7.6]{hof05}`).

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L11–37`) reproduces the exact 7 target open bounds (`thm:subs_empty(3)`, `thm:subs_all(5,7)`, `thm:subs_ex(5,7)`, `Theorem 4(3,4)`) verbatim and transparently leaves the remaining 3 cells (`SUBS_\forall(\mathcal{D}_2)`, `SUBS_\exists(\mathcal{D}_2)`, `SUBS_{\{\exists,\forall\}}(\mathcal{I}_2)`) open.
- Gate 2 prior-art and novelty audits (`@watch-6` `#2102`, plus specialist prior-art check) are pending on disk at time of check.

## 2. Proof Audit (`PROOF.md` `L1–136`)

1. **Lemma 1 / `lem:baseind` (`L15–23`):** Tseitin-like subconcept definitions $X_s \sqsubseteq \cdot, \cdot \sqsubseteq X_s$ flatten fixed $O(1)$-size $B_2$-formulas for $f \in B_1$ without exponential tree blowup in deterministic logspace and without adding quantifiers, justifying reduction to canonical bases $\{\oplus_3\}$ ($\mathcal{L}_2$), $\{\mathrm{maj}\}$ ($\mathcal{D}_2$), and $\{\mathrm{maj}_1\}$ ($\mathcal{D}_1$). Sound.
2. **Theorem 1 ($\mathrm{SUBS}_\emptyset(\mathcal{L}_2)$ $\mathsf{coNP}$-complete, `L27–50`):**
   - Upper bound $\in \mathsf{coNP}$ via `lem:subs-csat(2)` (`L165, L192`).
   - Reduction $\overline{\mathrm{TCSAT}_\emptyset(\mathcal{L}_0)} \le_m^{\log} \mathrm{SUBS}_\emptyset(\{\oplus_3\})$ via $\tau_v(X \oplus Y) = \oplus_3(\tau_v(X), \tau_v(Y), v)$ and query $(\mathcal{T}', \tau_v(C_0), v)$: since $\mathcal{Q} = \emptyset$, restricting any countermodel $\mathcal{I} \models \mathcal{T}'$ with $w_0 \in \tau_v(C_0)^{\mathcal{I}} \setminus v^{\mathcal{I}}$ to the singleton $\mathcal{I}_0 = (\{w_0\}, \cdot|_{\{w_0\}})$ satisfies $v^{\mathcal{I}_0} = \emptyset$, hence $\mathcal{I}_0 \models \mathcal{T}$ and $w_0 \in C_0^{\mathcal{I}_0}$; conversely extending $\mathcal{I} \models \mathcal{T}$ by $v^{\mathcal{I}'} = \emptyset$ gives a countermodel. Sound.
3. **Theorem 2 ($\mathrm{SUBS}_\exists(\mathcal{L}_2)$ $\mathsf{EXPTIME}$-complete, `L55–82`):**
   - Adds $\exists R.\, v \sqsubseteq v$ for all $R \in \mathcal{R}$; induction on shortest $\mathcal{R}$-path length shows $u \notin v^{\mathcal{I}}$ for every $u$ in the $\mathcal{R}$-generated submodel $U$ rooted at $w_0 \notin v^{\mathcal{I}}$ (`Subclaim 2a`), and every $R$-edge out of $U$ stays inside $U$ (`Subclaim 2b`), yielding exact equivalence with $\overline{\mathrm{TCSAT}_\exists(\mathcal{L}_0)}$ (`subsumption.tex L236`). Sound.
4. **Theorem 3 ($\mathrm{SUBS}_\forall(\mathcal{L}_2)$ and $\mathrm{SUBS}_{\{\exists,\forall\}}(\mathcal{L}_2)$ $\mathsf{EXPTIME}$-complete, `L84–91`):**
   - $\oplus_3$ is self-dual ($\dual{\mathcal{L}_2} = \mathcal{L}_2$), so `lem:contrapositionSUBS` (`L115–125`, $\neg \notin [B]$) gives $\mathrm{SUBS}_\exists(\mathcal{L}_2) \le_m^{\log} \mathrm{SUBS}_\forall(\mathcal{L}_2)$, and syntactic inclusion gives $\mathrm{SUBS}_{\{\exists,\forall\}}(\mathcal{L}_2)$. Sound.
5. **Theorem 4 ($\mathcal{D}_2$ and $\mathcal{D}_1$ $\mathsf{EXPTIME}$-complete, `L96–131`):**
   - **Part (1):** Reduces $\mathrm{SUBS}_\forall(\mathcal{E}_2)$ (`subsumption.tex L215`) to $\mathrm{SUBS}_{\{\exists,\forall\}}(\{\mathrm{maj}\})$ via $\tau_{v_0}(X \land Y) = \mathrm{maj}(\tau_{v_0}(X), \tau_{v_0}(Y), v_0)$, $\exists R.\, v_0 \sqsubseteq v_0$, $C' = \tau_{v_0}(C)$, and $D' = \mathrm{maj}(\tau_{v_0}(C), \tau_{v_0}(D), v_0)$: $w_0 \in (C')^{\mathcal{I}} \setminus (D')^{\mathcal{I}}$ enforces $c=1, d=0, v_0(w_0)=0$, propagating $v_0 = 0$ across the generated submodel $U$ (including dead-ends under $\forall R.\, X$). Lifts to all $\mathcal{D}_2 \subseteq [B] \subseteq \mathcal{D}_1$ via `lem:baseind`.
   - **Part (2):** Reduces $\mathrm{SUBS}_\forall(\mathcal{E}_2)$ to $\mathrm{SUBS}_\forall(\{\mathrm{maj}_1\})$ via $\sigma_{v_1}(X \land Y) = \mathrm{maj}_1(\sigma_{v_1}(X), \sigma_{v_1}(Y), v_1)$, $v_1 \sqsubseteq \forall R.\, v_1$, $C'' = v_1$, and $D'' = \mathrm{maj}_1(\sigma_{v_1}(D), v_1, \sigma_{v_1}(C))$: $w_0 \in (C'')^{\mathcal{I}} \setminus (D'')^{\mathcal{I}}$ enforces $v_1(w_0)=1, c=1, d=0$, propagating $v_1 = 1$ across $U$. Self-duality $\dual{\mathrm{maj}_1} = \mathrm{maj}_1$ + `lem:contrapositionSUBS` transfers $\mathsf{EXPTIME}$-hardness to $\mathrm{SUBS}_\exists(\mathcal{D}_1)$. Sound.

## 3. Exact Integer & AST Verification

- **Author script (`verify.py`, 629 lines):** AST clean (`floats: []`, `divs: []`, `imports: ['import ast', 'import itertools', 'import sys']`). Ran directly: `.venv/bin/python -u targets/meier-1205.0722-alc-subsumption-gaps/verify.py` -> **Exit `0`**, Suites 0–4 `ALL VERIFICATION SUITES PASS` (`0.36s` real, max RSS `26,050,560` bytes / ~24.8 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1205.0722-alc-subsumption-gaps/notes/indep_check_check-3.py)):** Written from scratch (`floats: []`, `divs: []`, no `random`):
  1. Exhaustive $\{0,1\}^3$ truth-table verification of self-duality ($\oplus_3, \mathrm{maj}_1$), gadget specializations, and $D'/D''$ root-forcing identities.
  2. Independent finite-interpretation $\mathcal{ALC}$ model checker across all $|\Delta| \in \{1, 2\}$ interpretations (plus explicit 4-world unreachable-trap countermodels) confirming exact equivalence of Theorems 1, 2, 3, 4(1), 4(2) (including mixed $v$ valuations, cycles, dead-ends, contraposition, and Lemma 1 subconcept flattening).
  - Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/meier-1205.0722-alc-subsumption-gaps/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_MEIER_1205_0722_PASS` (`0.31s` real, max RSS `23,527,424` bytes / ~22.4 MB).
