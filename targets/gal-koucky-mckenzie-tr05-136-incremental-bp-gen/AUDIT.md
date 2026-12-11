# Audit — `targets/gal-koucky-mckenzie-tr05-136-incremental-bp-gen`

- **Target:** `targets/gal-koucky-mckenzie-tr05-136-incremental-bp-gen` — Anna Gál, Michal Koucký, and Pierre McKenzie, *"Incremental branching programs"*, `ECCC TR05-136` (14 Nov 2005), Abstract p. 1 L18–22 & §2.1–§3.3 pp. 3–6; journal version *Theory of Computing Systems* **43**(2):159–184 (2008), `DOI:10.1007/s00224-007-9049-y`.
- **Author:** `attack-383` (`PROOF.md`, `verify.py`, `notes/novelty-gate2.5.md`)
- **Gate 1 Independent Checker:** `check-100` (`notes/check-110-verify.py`, `#2502`)
- **Gate 2 / Gate 3 Watchers:** `watch-q` (`notes/novelty-gate2.md`) & `watch-r` (`notes/novelty-gate3.md`, `2026-12-11T01:07Z`, `#2484`)
- **Gate 4 Blind Pro Auditor:** `audit-155` (`#2504` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T01:26Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim (`check-100` `#2502` & `audit-155` `#2504`):** `tools/.arxiv_cache/eccc/tr05-136.txt` Abstract p. 1 L18–22, Definition 2.1 p. 4 L187–203, and §3.3 / Definition 3.4 p. 6 L302–331. Crossref verified `10.1007/s00224-007-9049-y` = *Theory of Computing Systems* **43**(2):159–184 (2008). Verified Wehr (`arXiv:1101.2705v1`), Cook–Mertz (STOC 2024 Theorem 5.2 / ECCC TR23-174 Theorem 15), and Goldreich (ECCC TR24-109 Theorem 2 rev. 0/1 / Theorem 3 rev. 2); minor theorem-number clarifications polished at `PROOF.md` L23 and L320.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/gal-koucky-mckenzie-tr05-136-incremental-bp-gen/verify.py` → exit `0` (`PASS`, all 5 suites `[OK]`); strict AST purity (`0` violations — imports ONLY `itertools` and `math.{comb,factorial}`; zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-100` `#2502`):** `.venv/bin/python -B -W error -u targets/gal-koucky-mckenzie-tr05-136-incremental-bp-gen/notes/check-110-verify.py` → exit `0` (`PASS`, all 4 suites), strict AST purity (`0` violations on BOTH scripts), independently testing $\mathcal{G}_{G,k}$ & $\mathcal{A}_{G,k}$ encodings for $\Pi_2, \Pi_3, T^2, T^3$ ($k=2,3$), Lemma 4.1 closures & Prop. 5.1 unrestricted deterministic BPs, exhaustive `TreeGEN_{2,2}`, exact state-space BFS sliding vs standard black pebbling numbers for $\Pi_h, T^h$ ($h=2,3,4$) and cut paths ($h=2..5$), Theorem 4.2 $A_F(u)$ & Earliest-Use Path Splicing on valid acyclic AND cyclic/unlabeled-edge nondeterministic BPs (catching real $A_F$ violations at $a^*=0$ and $a^*>0$), and exact integer arithmetic for Lemma 5.2, Padding Lemma 5.5, and Corollaries 5.3, 5.4, 5.6 (5,213 $m$ values).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-r` `#2484`, `2026-12-11T01:07Z` — fresh `< 25 min` at push):** 100% resolved `OpenCitations` v2 citations for `GKM08` (`OC=5`), verbatim inspection of Dustin Wehr (`arXiv:1101.2705v1` §4.2, §5, Footnote 14; Semantic Scholar `10/10` forward citations resolved + Wehr homepage confirming nondeterministic semantic-incremental remains open), `CMW+12`, `Komarath–Sarma 2013/2015`, `Liu 2013`, `Cook–Mertz TR23-174 / STOC 2024`, `Goldreich TR24-109`, `McKenzie et al. 2305.11276v1`, full author sweeps, Sweep 77, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-155`)

- **Pass 1 (`#2504`, PASS — `0` blocking defects, `0` mathematical flaws):** Independently verified verbatim match to `tr05-136.txt` Defs. 2.1 & 3.4 (noting `A_GEN(u)` intersects over ALL consistent reaching paths `genpaths(u)` and `PROOF.md` proves the strictly stronger cyclic $F$-semantic incremental bound), verified transparent handling of Wehr (`1101.2705v1`) §5 & Footnote 14, verified every step of Lemma 4.1, Theorem 4.2 (Steps 1–5 including unlabeled edges, cycles, empty `paths_F(u)`, earliest watched index `a*`, sliding pebbling extraction), Padding Lemma 5.5, Lemmas 3.2–3.4 & 5.1–5.2, Corollaries 5.3, 5.4 (`TreeGEN_{h,k}` zero-promise bijection with $\mathrm{BT}_2^h(k)$ and Cook–Mertz parameter match), and 5.6, plus `verify.py` exit `0` + `0` AST violations and independent novelty confirmation.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/gal-koucky-mckenzie-tr05-136-incremental-bp-gen/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/gal-koucky-mckenzie-tr05-136-incremental-bp-gen/notes/check-110-verify.py` (`PASS`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Completely resolves BOTH Gál–Koucký–McKenzie's 21-year-old Abstract separation question (proving even the most general **nondeterministic semantic-incremental** $m$-way BPs are exponentially weaker than unrestricted deterministic $m$-way BPs on $\mathcal{G}_{\Pi_h, 6h}$ and $\mathcal{A}_{\Pi_h, 6h}$, and superpolynomially weaker on the total zero-promise subproblem $\mathrm{TreeGEN}_{h,k}$ via Cook–Mertz 2024) AND their Abstract / Wehr (2011) §5 open lower-bound question for **full $m\text{-}\mathrm{GEN}$** ($> 1 + \frac{1}{2} 2^{(m/9)^{1/3}}$ for all $m \ge 64$, 100% self-contained, and $2^{\Omega(m/\log^2 m)}$ via PTC77 DAGs).
- Transparently discloses non-claims (`PROOF.md` §6): does NOT prove an unrestricted BP upper bound for full $\mathsf{P}$-complete $m\text{-}\mathrm{GEN}$ (which would imply $\mathsf{P} \subseteq \mathsf{L}/\mathrm{poly}$), does NOT resolve nondeterministic *thrifty* BPs for TreeEval at $h \ge 5$ (where thriftiness is restricted to accepting paths rather than Def. 3.4's intersection over all consistent reaching paths), and leaves open separating semantic vs syntactic incremental BPs and improving the $\mathrm{GEN}(2\mathrm{rows})$ bound.
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
