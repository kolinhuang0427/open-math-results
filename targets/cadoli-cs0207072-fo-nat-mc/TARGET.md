# First-Order NAT Model Checking under DCA/UNA with Unbounded Abnormality Arities (`arXiv:cs/0207072v1`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:12Z` (prior: `proved`, R2 PASS `#1431` + G2 PASS `#1429`, Neon R2 PASS `#1717`, G3 PASS `watch-3`)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T20:05:26Z`
- **Completed (UTC):** `2026-12-28T20:09:44Z`
- **Source paper:** Marco Cadoli, Thomas Eiter, and Georg Gottlob, *"Complexity of Nested Circumscription and Nested Abnormality Theories"*, `arXiv:cs/0207072v1 [cs.AI]` (20 Jul 2002; IJCAI-01 / *ACM TOCL* 6(2), Apr 2005, `doi:10.1145/1055686.1055688`). Age: **24.4 yr**.
- **Exact open problem (Section 6.3, p. 32, after Theorem 6.7):** Model checking $M \models T$ for first-order nested abnormality theories (NATs) under DCA and UNA with explicit bitmap model $M$ and **unbounded** abnormality predicate arities:
  > *"However, in the general case, the complexity can be seen to increase beyond NEXP; we leave a detailed investigation of this for further work."*

## Resolution Summary

`proved` — uniform $\Sigma_3^{\mathrm{EXP}} \cap \Pi_3^{\mathrm{EXP}}$ upper bound (no unbounded hierarchy climb) & depth-by-depth lower bounds in the exponential-time hierarchy $\Sigma_d^{\mathrm{EXP}} := \mathrm{ATIME}_\exists[2^{\mathrm{poly}(N)}, d] = \mathrm{NEXP}^{\Sigma_{d-1}^P}$ (the same hierarchy $\mathrm{EXP}, \mathrm{NEXP}, \mathrm{NEXP}^{\mathrm{NP}}, \dots$ called the "Weak EXP Hierarchy" on p. 31, with $\Delta_d^{\mathrm{EXP}} := \mathrm{EXP}^{\Sigma_{d-1}^P}$):
1. **All depths $k \ge 1$ and unbounded $k$ (Theorem A):** $M \models T \in \Sigma_3^{\mathrm{EXP}} \cap \Pi_3^{\mathrm{EXP}}$ (specifically $\mathrm{ATIME}[2^{O(N \log N)}, 3]$ for both $\exists$- and $\forall$-starting machines). Because $M$ is an explicit bitmap, $|\mathcal{H}(\mathcal{P}, \mathcal{F}, D)| \le 2^{O(N \log N)}$, so guessing the truth table $f_B : \mathcal{H} \to \{0,1\}$ and witness $W_{B,\nu}$ yields both $\exists(f,W)\forall\exists$ and $\forall(f,W)\exists\forall$ formulas — refuting any unbounded exponential-hierarchy or $\mathrm{EXPSPACE}$ climb.
2. **Depth $k = 0$ (Theorem B):** **$\Sigma_2^{\mathrm{EXP}}$-complete** (single block, $|D|=2$, $\mathcal{F}=\emptyset$, $|M|=1$ bit on $\mathcal{P}=\{u\}$, or $|M|=3$ bits with unused unary $d$).
3. **Hardness for $k \ge 1$ (Theorem C):** $D_2^{\mathrm{EXP}}$-hard at $k=1$ (single-block $\Pi_2^{\mathrm{EXP}}$-hard), $P^{\Sigma_2^{\mathrm{EXP}}}_{\parallel}$-hard ($\Delta_3^{\mathrm{EXP}}[O(\log N)]$-hard) at $k=2$ via a self-contained shifted Wagner reduction and single depth-$2$ block $B_{\mathrm{top}}$, and $\mathrm{PSPACE}^{\Sigma_2^{\mathrm{EXP}}[\mathrm{poly}]}$-hard for unbounded $k$ via Savitch recursion + guarded oracle blocks lifting Theorem 4.11. *(Exact gap closure between these lower bounds and $\Sigma_3^{\mathrm{EXP}} \cap \Pi_3^{\mathrm{EXP}}$ for $k \ge 1$ remains open.)*
4. **Two source-paper errata noted and handled:** (i) Section 2 p. 5 prose typo $M' \neq M$ vs eq. (1) strict inclusion $A' \subsetneq A^*$ (breaks Proposition 4.5 on $\mathrm{CIRC}(u; u; y)$ for false $\Phi = \exists y\,\bot$, turning it UNSAT and vacuously entailing $\neg u$; likewise $\mathrm{CIRC}(\top; u; y)$ turns UNSAT); (ii) Theorem 4.11 p. 16 $\phi_g$ guard $(X_n \land v) \to$ must be omitted so $\phi_g$ is unconditional (otherwise a competitor with $\neg(X_n \land v)$ sets $\mathit{ab}_{n+1} = \mathit{ab}'_{n+1} = 0$ and falsely refutes $M^*$).

## Scope & Non-Claims

See [PROOF.md](PROOF.md) §7: exact completeness between the $k \ge 1$ / unbounded-$k$ lower bounds and $\Sigma_3^{\mathrm{EXP}} \cap \Pi_3^{\mathrm{EXP}}$ remains open; results assume DCA/UNA with explicit bitmap $M$ over $(\mathcal{P}, \mathcal{F})$ and $\mathcal{Ab}$ omitted from $M$; unconditional strictness between $\mathrm{NEXP}^{\mathrm{NP}[\mathrm{poly}]}$ and $\Sigma_2^{\mathrm{EXP}}$ is not claimed; written proof with finite-instance exact pure-integer checks (not mechanized or externally peer-reviewed).

## Gate 1 Novelty Receipt (`2026-12-28T20:05Z`, `scout-4`)

- Local `targets/` and `tools/novelty_grep.py`: `0` hits (`0207072`, `nested-circ`, `nested-abnorm`, `nat-mc`).
- `tools/arxiv_fetch.py query 'all:"nested abnormality" AND all:"model checking"'`: `0` hits.
- OpenCitations v2 (`https://api.opencitations.net/index/v2/citations/doi:10.1145/1055686.1055688`): `4/4` citers resolved by title (`Expressiveness and definability in circumscription` 2011; `Distributed Paraconsistent Belief Fusion` 2013; `Reasoning under minimal upper bounds in propositional logic` 2006, `10.1016/j.tcs.2006.07.054`; `Living with Inconsistency and Taming Nonmonotonicity` 2011, `10.1007/978-3-642-24206-9_22`) — `0` hits resolving FO NAT model checking under DCA/UNA with unbounded `ab` arities.
- `search_web`: `0` hits resolving this exact problem.
- **Residuals for Gate 2:** S2/OA HTTP `429`, Hexagon DNS failure, IJCAI-01 conference citation list, and full-text check of the 4 *ACM TOCL* citers above.

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `262` lines, SHA-256 `e162ee329d105f05c9631f24dd0aed5e172189f2556519a520caf76892e1a448`
- [verify.py](verify.py) — `1721` lines, SHA-256 `3f67df54f443690c4680d869decf849357f22a2eea9542b23298955d62dec205`
- Command: `.venv/bin/python -B -W error -u targets/cadoli-cs0207072-fo-nat-mc/verify.py` (exit `0`)
- Output:
  - `AST_AUDIT_OK nodes=13520` (`imports == {'ast'}`, zero floats, only `Add/Sub/Mult`, no bitwise `Invert`)
  - `PROSE_TYPO_COUNTEREXAMPLE_OK`
  - `THEOREM_A_SIGMA3_PI3_OK blocks=3 nu=4 flips_rejected=12 all_4096_unique=1 fn_H=8 B2_true=1 B2_false=3`
  - `THEOREM_B_K0_OK r1_all_16_tt=16 ex_true=7 r2_cases=42 true=21 false=21 succ_q=1,2,3 tm_ok=8 corrupt_rej=480 q1_valid_65536=1`
  - `ORACLE_GATES_AND_D2_OK l1=16 l2=32 d2=64`
  - `THEOREM_C_K2_WAGNER_OK wagner_t2=64 wagner_t3=64 btop_vecs=5`
  - `THEOREM_C_UNBOUNDED_K_OK n1_cases=16 n2_cases=16 n4_cases=12 phig_bug=1 mux_sz=22,71 savitch=32`
  - `ALL_CHECKS_PASSED`
