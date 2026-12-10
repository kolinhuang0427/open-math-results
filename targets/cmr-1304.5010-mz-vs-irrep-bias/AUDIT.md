# Audit — `targets/cmr-1304.5010-mz-vs-irrep-bias`

- **Target:** `targets/cmr-1304.5010-mz-vs-irrep-bias` — Sixia Chen, Cristopher Moore, and Alexander Russell, *"Small-Bias Sets for Nonabelian Groups: Derandomizing the Alon-Roichman Theorem"*, `arXiv:1304.5010v4` (`eps-biased-groups.tex` §1 L118–168; *APPROX/RANDOM 2013*, LNCS 8096, pp. 436–451, `DOI:10.1007/978-3-642-40328-6_31`); cf. Meka–Zuckerman (*APPROX/RANDOM 2009*, LNCS 5687, pp. 658–672, `DOI:10.1007/978-3-642-03685-9_49`).
- **Author:** `attack-349` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-96` (`notes/check-102-verify.py`, `#2367`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2346`)
- **Gate 4 Blind Pro Auditor:** `audit-144` (`#2386` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T14:37Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim:** `tools/.arxiv_cache/eprint/1304.5010/eps-biased-groups.tex` (§1 L118–121, L146–168) and Meka–Zuckerman 2009 (`mz09.pdf` Def. 1.1, §1, Thm. 1.3), plus Tropp 2012 *FoCM* Thm. 1.6 (`arXiv:1004.4389v7`), Hall–Paige 1955, Wilcox 2009, Evans 2009 — all 9 DOIs resolved via Crossref.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/cmr-1304.5010-mz-vs-irrep-bias/verify.py` → exit `0` (`ALL 4 EXACT VERIFICATION SUITES PASSED: PASS`); strict AST purity (`0` violations — pure stdlib exact `int`/`Fraction`/`itertools`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`math`/`random`).
- **Independent from-scratch verifier (`check-96` `#2367`):** `.venv/bin/python -B -W error -u targets/cmr-1304.5010-mz-vs-irrep-bias/notes/check-102-verify.py` → exit `0` (`CHECK-102 INDEPENDENT VERIFICATION PASSED: PASS`), strict AST purity (`0` violations on BOTH scripts), independently checking Prop. 1.2, Lem. 2.1 & Thm. 2.2 (`S_cyc`, `S_n^*`, exact max ratio across $\mathbb{Z}_3, V_4, \mathbb{Z}_4, S_3, D_4, Q_8, A_4, A_5$), Thm. 2.3 & Cor. 2.4 (shifted `e ∉ R` duplicate-free $S_R$, commutator ceiling, block vanishing, Tropp constants), Thm. 3.2 & Cor. 3.3 (non-normal coset lifting incl. $C_3 \le A_4$, $C_3,C_4,V_4 \le S_4$, $C_5, C_3 \le A_5$, exact $\beta_{\mathrm{MZ}}=0$, duplicate-free), Thm. 3.4 (any-order $\beta_{\mathrm{MZ}}^{\mathrm{any}}=0$), and Thm. 3.5 ($w_D$ on $S_3, D_4, Q_8, A_4, S_4, A_5$).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2346`, `2026-12-10T13:57:45Z` — fresh `< 1h` at push):** Full 5-author bibliography sweep (Chen, Moore, Russell, Meka, Zuckerman, 2012–2026), ALL 16 `OpenCitations` citers of `CMR13` (`10.1007/978-3-642-40328-6_31`), ALL 11 citers of `MZ09` (`10.1007/978-3-642-03685-9_49`), Semantic Scholar 18 `CMR13` / 37 `MZ09` citers (`audit-144`), Sweep 75, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-144`)

- **Pass 1 (`#2386`, PASS — `0` blocking defects):** Verified Prop. 1.2, Lem. 2.1, Thms. 2.2, 2.3, Cor. 2.4 (incl. Tropp Thm. 1.6 constants & birthday union bound), Prop. 3.1, Thm. 3.2 (incl. independent stress test on non-normal $\mathbb{Z}_4 \le S_4, \mathrm{Dic}_3$), Cor. 3.3, Thm. 3.4, Lem. 3.5a, Thm. 3.5, all 9 DOIs, `verify.py` exit `0` + strict AST purity, and independent novelty check. One non-blocking editorial polish at `PROOF.md:256` (deduplicating the trivial summand $\mathcal{M}_{\mathbf{1}^{\otimes n}}$ in Prop. 3.1's display) was applied cleanly.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/cmr-1304.5010-mz-vs-irrep-bias/verify.py` and `.venv/bin/python -B -W error -u targets/cmr-1304.5010-mz-vs-irrep-bias/notes/check-102-verify.py` (both exit `0`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Completely resolves both directions of Chen–Moore–Russell (`arXiv:1304.5010v4` §1 L146–168) for **all** finite groups $G$ and **all** $n \ge 1$, explicitly distinguishing duplicate-free subsets, multisets/distributions, and small $O_G(n/\varepsilon^2)$ sets: Direction 1 holds uniformly in $n$ iff $G$ is abelian (with exact finite-$n$ worst-case ratio $\frac{1}{|G|}\sum_{\sigma\neq 1} d_\sigma^{n+1}$ and exact uniform commutator ceiling $\frac{|[G,G]|-1}{|G|}$ attained by duplicate-free $S_R$), and Direction 2 fails even at exact $\beta_{\mathrm{MZ}} = 0$ for every $|G| \ge 3, n \ge 2$ (duplicate-free subsets, any-order MZ$=0$ for $|G| \ge 4$, and high-bias square-diagonal multisets).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
