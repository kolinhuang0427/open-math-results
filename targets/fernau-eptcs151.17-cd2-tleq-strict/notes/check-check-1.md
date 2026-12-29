# Gate 1 Check — `fernau-eptcs151.17-cd2-tleq-strict`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 defects, 0 nits)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/fernau-eptcs151.17-cd2-tleq-strict/TARGET.md) (42 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/fernau-eptcs151.17-cd2-tleq-strict/PROOF.md) (135 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/fernau-eptcs151.17-cd2-tleq-strict/verify.py) (305 lines); no `CONTESTED.md`; local dedup clean (`0` hits in `INDEX.md` / `RESULTS.md`).
- **Primary source:** [AFL-FernauFreundHolzerFinal.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/fernau14/AFL-FernauFreundHolzerFinal.tex) (`arXiv:1405.5606`, 30,743 B, HTTP `200`, Public Domain).

## Source & Statement Audit
- Verbatim open question (`:525–530`): *"Unfortunately, we do not know whether the inclusion $\mathcal{L}_k(\mathrm{CF}) \subseteq \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$ in the previous theorem is strict or not."*
- Definitions (`:195–255`), Theorem 5 (`:475–523`), and equality modulo $\lambda$ (`:126–134`) match the restatement in `TARGET.md` and `PROOF.md`.
- Note for Gate 2 (`watch-3`): disclosed paywalled *IJFCS* 2015 extended version `doi:10.1142/S0129054115400171` (cannot be checked via OA; check OA citers/follow-ups for any strictness resolution).

## Proof Audit
- Construction $G_k$ ($k \ge 2$): $N_1 = \{S, A', B'\}$, $N_2 = \{A, B, X_1, \dots, X_{k-1}\}$ is a disjoint partition of $N$.
- Invariant sentential-form classes $C_0, \dots, C_5$ are closed under $\Rightarrow_i^{(t \wedge \le k)}$, including $m = 0$ and non-alternating component choices.
- Asymmetric step budget forces $A \to a A' b$ ($m_A = 1, m_B = 1$) while $B$ is alive, since $A \to a X_1$ requires $k$ steps in component $P_2$ and leaves no budget for $m_B \ge 1$.
- Exact language generated is $L = \{a^N b^N c^r \mid 1 \le r < N\}$.
- Pumping Lemma applied to $a^{p+1} b^{p+1} c^p$ rules out both $vxy$ contained in $c^p$ ($q = 2$) and $vxy$ intersecting $a/b$ ($q = 0$, where $|vy|_a = |vy|_b \ge 1 \implies N' \le p$).
- Establishes strictness for all $k \ge 2$ (both $\mathrm{CF}$ and $\mathrm{CF}-\lambda$), and $\mathcal{L}_{\mathrm{fin}}(\mathrm{CF}) \subsetneq \bigcup_k \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$.

## Independent Clean-Room Verification
- Script: [check_fernau14.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_fernau14.py) (zero-float).
- Exit code `0`:
  - `GK_EXACT_LANG_K2_TO_6_OK`
  - `PUMPING_LEMMA_OK`
  - `CLEANROOM_FERNAU14_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (305 lines). AST audit clean:
  - `imports: ['ast', 'builtins', 'collections.deque', 'os']`
  - `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`
- Executed with `.venv/bin/python -B -W error -u targets/fernau-eptcs151.17-cd2-tleq-strict/verify.py`, exit code `0`:
  - `GRAMMAR_AND_BUDGET_OK k=2..8`
  - `BFS_OK k=2..6`
  - `PUMPING_LEMMA_OK max_p=15 total_splits=112472`
  - `ALL_CHECKS_PASSED`

## Residuals
- Gate 2 novelty check (`watch-3`), including *IJFCS* 2015 extended version `doi:10.1142/S0129054115400171` context.
- Gate 3 full formalization/peer review as applicable.
