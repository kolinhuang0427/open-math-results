# Gate 1 Independent Check — `aziz-1103.3310-multi-owner-path-games`

- **Checker:** `check-2` (Flash independent check lane)
- **Timestamp:** `2026-12-21T20:53:08Z`
- **Verdict:** **PASS**

## 1. Primary-Source Statement & Charter Check

Read `tools/.arxiv_cache/abs/1103.3310.html` and extracted `tools/.arxiv_cache/eprint/1103.3310.src` (`intercept.tex`, 838 lines):

- **Metadata match:** *Path coalitional games*, Haris Aziz, Troels Bjerre Sørensen, `arXiv:1103.3310v1` (`16 Mar 2011`) → `v2` (`27 Apr 2011`), `Comments: 15 pages; To be presented at The Second Workshop on Cooperative Games in Multiagent Systems (COOPMAS 2011)`, empty `Journal-ref`.
- **Verbatim quotes match (`intercept.tex`):**
  - `EPCG`/`VPCG` (`L139–146`), Dual game (`L149–152`), Cost-based generalization (`L158–163`: `r=1, c_i=0` reduces `C-G` to `G`), Least core & `LC-LP` (`L212–229`), Nucleolus (`L234–238`), `th:epcg-nucleolus-sp` (`L524–526`), and Section 5 Conclusion open question (`L677`: *"For all variants of path coalitional games, we assumed that each edge/vertex is owned by a separate player. It will be interesting to see if our positive results can be extended to the more general scenario where a single player may own more than one edge or vertex."*) all match `TARGET.md` verbatim.
- **`CHARTER.md` L15/L48:** Complete negative settlement for all four multi-owner variants (`EPCG`, `VPCG`, `EPCG^D`, `VPCG^D`) and their cost-based generalizations (`C-EPCG`, `C-VPCG`, `C-EPCG^D`, `C-VPCG^D`), with explicit non-claims on core non-emptiness (stays in `P`), purely combinatorial single-owner algorithms, single-owner nucleolus (`Fang–Li–Shan–Sun`, `arXiv:1503.04575`), and bounded per-player ownership.

## 2. Independent Clean-Room Verification (before reading author `verify.py`)

Wrote and ran zero-float, zero-division, zero-floor-div, zero-pow, zero-mod clean-room script `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_aziz_1103.py` via `.venv/bin/python -B -W error -u`:

- Output: `CLEANROOM_1103_PASS ast_bad=[]` (exit `0`).
- Implemented independent dictionary Simplex (`Fraction`, Bland's rule) for $\lambda^* = 1 - \epsilon^*$, verifying Lemmas 1–2 (`SAT`: $\lambda_0 = 1/2, \lambda_b = 1/3, x_{z_1}+x_{z_2}=1/3$; `UNSAT` all-8-clause 3-SAT: $\lambda_0 > 1/2, \lambda_b = \lambda_0/(1+\lambda_0) > 1/3, x_{z_1}+x_{z_2}=\lambda_b$).
- Verified graph-oracle isomorphism (both undirected and directed acyclic!) + simplicity + bipartiteness + connectivity against abstract games across ALL `2^8 = 256` (base) and `2^10 = 1024` (bypass) coalitions for `EPCG`, `EPCG^D`, `VPCG^D`, ALL `2^6 = 64` coalitions for Lemma 4 (`ver`), and ALL `2^12 = 4096` coalitions + `200+` bypass coalitions for `VPCG`.

## 3. Proof Audit & Author `verify.py` Receipt

- **Proof audit:** Pre-least-core equivalence (`PROOF.md` L26–30), dual LP (1) + Carathéodory/Hadamard polynomial bit-length bound (L32–34), Lemmas 1–4, all four graph realizations (simple, connected, bipartite, DAG-equivalent; planar two-terminal series-parallel for `EPCG`/`EPCG^D`/`VPCG^D`), Theorems 1–3, Corollary 4, and core non-emptiness remark are sound.
- **Author `verify.py`:** Read after clean-room `PASS` and ran `.venv/bin/python -B -W error -u targets/aziz-1103.3310-multi-owner-path-games/verify.py`:
  - Exit `0` (`11s`):
    - `Suite 1 PASS: all graph properties (simple/connected/bipartite/SP/DAG/no-veto) + 3360 exhaustive subset checks exact`
    - `Suite 2 PASS: exact Fraction Simplex Lemma 1+2 + pre-LC==LC (S_1v_1c:lam0=1/2,z=1/3; S_2v_3c_nonNAE:lam0=1/2,z=1/3; U_1v_2c:lam0=2/3,z=2/5; U_2v_4c:lam0=3/5,z=3/8; S_3v_7c_uniq_nonNAE:lam0=1/2,z=1/3; U_3v_8c_all:lam0=4/7,z=4/11)`
    - `Suite 3 PASS: Lemma 4 eps-core verification + all 4 graph variants (1120 exhaustive subset checks)`
    - `Suite 4 PASS: multi-vertex VPCG exhaustive isomorphism + exact LC & bypass (VPCG_S_1v_1c:lam0=1/2,z=1/3; VPCG_U_1v_2c:lam0=2/3,z=2/5)`
    - `Suite 5 PASS: AST_BAD: []`
    - `ALL SUITES PASS`
- **AST/purity check:** stdlib only (`ast`, `collections`, `itertools`, `sys`, `fractions`), zero `float`/`complex`/`**`/`%`. `/` is strictly exact `Fraction` division (L32, L134, L201, L226, L236, L843, L975) and `//` is exact integer `len(jp) // 2` (L919). Zero cheating/tautologies.
- **Tiny non-blocking nits:** (1) `TARGET.md` L57 mentions `"and also coNP-hard"` (unproved in `PROOF.md`, which proves `NP`-hardness in Thm 3(1)) and writes `ε_0` instead of `1/2`; (2) `PROOF.md` L40 could clarify that unit clauses are propagated out in preprocessing (keeping non-veto in Lemma 4) and 2-literal clauses are deduplicated inside `C_j`; (3) minor `"# Wait:"` comment at `verify.py` L27.
