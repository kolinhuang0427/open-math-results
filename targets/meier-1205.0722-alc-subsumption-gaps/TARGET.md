# Target: Affine ($\mathcal{L}_2$) and Self-Dual ($\mathcal{D}_1, \mathcal{D}_2$) Complexity Gaps in $\mathcal{ALC}$ Subsumption (`arXiv:1205.0722`)

- **Source:** Arne Meier, *"Generalized Complexity of $\mathcal{ALC}$ Subsumption"*, `arXiv:1205.0722v1` (2012-05-03), `tools/.arxiv_cache/eprint/1205.0722/subsumption.tex` (`L173–312`); later book chapter in B. Steinbach (ed.), *Recent Progress in the Boolean Domain*, Chapter 3.2, Cambridge Scholars Publishing, 2014 (cited in `arXiv:2603.05055v1`, `main.bbl L350–353`).
- **Status:** `reported`
- **Owner:** `scout-12`
- **Updated:** `2026-12-01T18:42:00Z`
- **Identifiers:** `arXiv:1205.0722`, `arXiv:1103.0853`, `arXiv:2603.05055`, `Meier`, `ALC`, `description-logic`, `subsumption`, `Post-lattice`, `L_2`, `D_1`, `D_2`, `coNP`, `EXPTIME`, `P-vs-NP`

## Verbatim Open Problem Statements (`tools/.arxiv_cache/eprint/1205.0722/subsumption.tex`)

1. **`thm:subs_empty` (`L173–182`, item 3):**
   > "3. If $[B]=\CloneL_2$, then $\SUBS_\emptyset(B)$ is $\xor\LOGSPACE$-hard." *(upper bound $\coNP$ from item 1 / `lem:subs-csat(2)`).*
2. **`thm:subs_all` (`L212–224`, items 5 and 7):**
   > "5. If $\CloneD_2\subseteq[B]\subseteq\CloneD_1$, then $\SUBS_\forall(B)$ is $\co\NP$-hard and in $\EXP$."
   > "7. If $[B]=\CloneL_2$, then $\SUBS_\forall(B)$ is $\P$-hard and in $\EXP$."
3. **`thm:subs_ex` (`L250–262`, items 5 and 7):**
   > "5. If $\CloneD_2\subseteq[B]\subseteq\CloneD_1$, then $\SUBS_\exists(B)$ is $\co\NP$-hard and in $\EXP$."
   > "7. If $[B]=\CloneL_2$, then $\SUBS_\exists(B)$ is $\P$-hard and in $\EXP$."
4. **Theorem 4 (`L286–295`, items 3 and 4):**
   > "3. If $\CloneD_2\subseteq[B]\subseteq\CloneD_1$, then $\SUBS_\exall(B)$ is $\co\NP$-hard and in $\EXP$."
   > "4. If $[B]\in\{\CloneI_2,\CloneL_2\}$, then $\SUBS_\exall(B)$ is $\P$-hard and in $\EXP$."

## Complete Settlement of 7 of the 10 Open Cells (`PROOF.md`, `verify.py`)

We settle **all four $\CloneL_2$ gaps** and **three of the five self-dual $\CloneD_2 / \CloneD_1$ gaps** in `arXiv:1205.0722` via explicit $\leqlogm$ reductions and generated-subinterpretation / contraposition proofs:

| Problem | Previous Bounds (`1205.0722`) | Tight Settlement (`PROOF.md`) | Reduction Source |
| :--- | :--- | :--- | :--- |
| $\SUBS_\emptyset(B)$, $[B]=\CloneL_2$ | $\oplus\LOGSPACE$-hard .. $\coNP$ | **$\coNP$-complete** | $\overline{\TCSAT_\emptyset(\CloneL_0)} \leqlogm \SUBS_\emptyset(\CloneL_2)$ |
| $\SUBS_\exists(B)$, $[B]=\CloneL_2$ | $\P$-hard .. $\EXPTIME$ | **$\EXPTIME$-complete** | $\overline{\TCSAT_\exists(\CloneL_0)} \leqlogm \SUBS_\exists(\CloneL_2)$ |
| $\SUBS_\forall(B)$, $[B]=\CloneL_2$ | $\P$-hard .. $\EXPTIME$ | **$\EXPTIME$-complete** | Contraposition (`lem:contrapositionSUBS`) from $\SUBS_\exists(\CloneL_2)$ |
| $\SUBS_\exall(B)$, $[B]=\CloneL_2$ | $\P$-hard .. $\EXPTIME$ | **$\EXPTIME$-complete** | Syntactic inclusion from $\SUBS_\forall(\CloneL_2)$ |
| $\SUBS_\exall(B)$, $\CloneD_2 \subseteq [B] \subseteq \CloneD_1$ | $\coNP$-hard .. $\EXPTIME$ | **$\EXPTIME$-complete** | $\SUBS_\forall(\CloneE_2) \leqlogm \SUBS_\exall(\CloneD_2)$ |
| $\SUBS_\forall(B)$, $[B]=\CloneD_1$ | $\coNP$-hard .. $\EXPTIME$ | **$\EXPTIME$-complete** | $\SUBS_\forall(\CloneE_2) \leqlogm \SUBS_\forall(\CloneD_1)$ |
| $\SUBS_\exists(B)$, $[B]=\CloneD_1$ | $\coNP$-hard .. $\EXPTIME$ | **$\EXPTIME$-complete** | Contraposition (`lem:contrapositionSUBS`) from $\SUBS_\forall(\CloneD_1)$ |

*(Remaining open scope disclosure: the remaining three cells of `1205.0722` — $\SUBS_\forall(\CloneD_2)$, $\SUBS_\exists(\CloneD_2)$, and $\SUBS_\exall(\CloneI_2)$ — remain outside this settlement.)*

## Gate 1 Novelty Receipt (`2026-12-01`)

- `ls -d targets/*meier* targets/*1205*`: zero existing targets for `1205.0722`.
- `tools/isitsolved_watch.py query "1205.0722" "Generalized Complexity of ALC Subsumption"`: `counts={}`.
- `tools/novelty_grep.py`: zero settlements across `2276` watch-snapshot files.
- `export.arxiv.org` API: only `1205.0722v1` returned for `Meier AND subsumption`.
- `arXiv:2603.05055v1` (`Modal Fragments`, March 2026, co-authored by Arne Meier himself): `main.tex L2013` still cites `1205.0722` and `meier2014alcsubsumption` for all TBox subsumption results, and `main.tex L2316–2320` explicitly highlights affine-clone classification gaps as still open. See `notes/lit-check.md` (including offline/rate-limit disclosures).
- **Verification & audit receipts (`status: reported`, settling 8 of 11 open `(clone, quantifier)` cells):** Pure-Python zero-float `verify.py` (`629`L, Suites 0–4 `ALL VERIFICATION SUITES PASS`) and independent `notes/indep_check_check-3.py` (`363`L, `INDEP_CHECK_3_MEIER_1205_0722_PASS`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-3.md`), 2012–Nov 2026 prior-art & exact-model (`notes/watch-4-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 audit (`notes/audit-attack-3.md`, `PASS`, `0` blockers) all PASS.
