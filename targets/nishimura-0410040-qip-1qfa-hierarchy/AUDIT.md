# Audit — `targets/nishimura-0410040-qip-1qfa-hierarchy`

- **Target:** `targets/nishimura-0410040-qip-1qfa-hierarchy` — Harumichi Nishimura and Tomoyuki Yamakami, *"An Application of Quantum Finite Automata to Interactive Proof Systems"*, `arXiv:quant-ph/0410040v1` (5 Oct 2004; *CIAA 2004*, LNCS 3317:225–236, `DOI:10.1007/978-3-540-30500-2_21`; *J. Comput. Syst. Sci.* **75**(4):255–269, 2009, `DOI:10.1016/j.jcss.2008.12.001`), §9 L2683–2686; reiterated verbatim in *"Interactive Proofs with Quantum Finite Automata"*, `arXiv:1401.2929v2` (15 Aug 2014; *Theor. Comput. Sci.* **568**:1–18, 2015, `DOI:10.1016/j.tcs.2014.11.030`), §7(3) L1731–1738.
- **Author:** `attack-381` (`PROOF.md`, `verify.py`, `notes/novelty-gate2.5.md`)
- **Gate 1 Independent Checker:** `check-102` (`notes/check-115-verify.py`, `#2550`)
- **Gate 2 / Gate 3 Watchers:** `watch-q` (`notes/novelty-gate2.md`) & `watch-r` (`notes/novelty-gate3.md`, `2026-12-11T01:22Z`, `#2503`)
- **Gate 4 Blind Pro Auditor:** `audit-160` (`#2541` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T02:05Z` (`task-12988`)
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim (`check-102` `#2550` & `audit-160` `#2541`):** Verified verbatim against `tools/.arxiv_cache/eprint/quant-ph_0410040/Nishimura-Yamakami-arxiv2004.tex` (L480–520, L714–958, L2370–2686 incl. `(C-2004)` & fn. 1) and `tools/.arxiv_cache/eprint/1401.2929/NY-QIP-III-posting-2014.tex` (L552–794, L1340–1430 incl. Condition (*) & fn. L1383/L1414, §7(3) L1715–1750). Live Crossref confirmed `10.1007/978-3-540-30500-2_21` (*CIAA 2004* / LNCS 3317:225–236), `10.1016/j.jcss.2008.12.001` (*JCSS* **75**(4):255–269, 2009), and `10.1016/j.tcs.2014.11.030` (*TCS* **568**:1–18, 2015).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/nishimura-0410040-qip-1qfa-hierarchy/verify.py` → exit `0` (`PASS`, Suites 1–4 `[OK]`), strict AST purity (`0` violations — stdlib ONLY `fractions.Fraction` & `itertools`; zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`/`math`).
- **Independent from-scratch verifier (`check-102` `#2550`):** `.venv/bin/python -B -W error -u targets/nishimura-0410040-qip-1qfa-hierarchy/notes/check-115-verify.py` → exit `0` (`ALL GATE 1 INDEPENDENT CHECKS PASSED`), strict AST purity (`0` violations — `collections.deque`, `fractions.Fraction`, `itertools.product`), independently verifying Lemma 5.2 on fresh 4-letter depth-2 & depth-3 non-commuting chain DFAs (5,463 words each, exact Sz.-Nagy unitarity & $3\times$ margin over $\frac{1}{8}\varepsilon_r^2$), Theorem C on fresh `ER` languages (`L_er1`, `L_er2`, 127 words each) against entangled Householder quantum committed provers under BOTH `(C-2014)` and `(C-2004)` with $\le 1$ query along every path, Theorem B exact $\mathbb{Q}[z]$ phase decomposition ($k=1,2$) + Parseval + hidden-query detection + Trace Absorber bounds, and Theorem A Powers–Størmer on 3 non-commuting PSD pairs + disjoint-block `U_glue` preserving `(C-2014)` and `(C-2004)`.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-r` `#2503`, `2026-12-11T01:22Z` — fresh `< 50 min` at push):** 100% resolved `OpenCitations` v2 citations for `NY05_CIAA` (`2/2`), `NY09_JCSS` (`23/23`, incl. `Say–Yakaryılmaz 2026`, `Yakaryılmaz 2025`, `Le Gall–Liu–Nishimura–Wang CCC 2025`), `NY15_TCS` (`8/8`), `Yam14_IPL` (`4/4`); verbatim inspection of `quant-ph/0410040` and `1401.2929v2`; arXiv API (`Nishimura`, `Yamakami`, `Yakaryılmaz`, `Villagra`), web sweeps, Sweep 77, `viXra`, and live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-160`)

- **Pass 1 (`#2541`, PASS — `0` blocking or substantive mathematical defects):** Independently stress-tested Theorems A, B, C and all supporting Lemmas 2.5, 3.1, 3.2, 4.1–4.4, 5.2 (including non-real $\rho_1 \neq \rho_1^T$ with $0_2 \notin B_0$, depth-4 adversarial chain DFA at $\delta = 1/800$, and full $\mathcal{V}\otimes\mathcal{M}\otimes\mathcal{P}$ tensor-product simulation against multi-step Haar-random `(C-2014)` & `(C-2004)` cheating provers), verified `verify.py` exit `0` + `0` AST violations, and confirmed novelty independently.
- **Minor non-blocking editorial polishes applied pre-push (per `audit-160` `#2541` & `check-102` `#2550`):** Clarified `arXiv:1401.2929` fn. L1383 quantifier at `PROOF.md` L59; fixed parenthetical `V_1(supp(rho_1^T)) = E_1` at L169; clarified fresh-cell pre-swap at step $t$ in L209 parenthetical; explicitly noted $y \in S \setminus \{\lambda\}$ ($L_r \ge 1$) in Lemma 4.3 (L227/L235).

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/nishimura-0410040-qip-1qfa-hierarchy/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/nishimura-0410040-qip-1qfa-hierarchy/notes/check-115-verify.py` (`ALL GATE 1 INDEPENDENT CHECKS PASSED`), verified strict AST purity (`0` violations on both), removed a stray `__pycache__`, and verified clean directory hygiene (`0` stray files).

## Scope & Honest Limitations

- Unconditionally **disproves** Nishimura–Yamakami's 22-year-old constant-interaction hierarchy conjecture (`QIP_k^#(1qfa) ≠ QIP_{k+1}^#(1qfa)`) for **every** $k \in \mathbb{N}^+$ AND settles the companion open question $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$, proving under BOTH `(C-2004)` and `(C-2014)` committed-prover definitions and BOTH main and footnote-1 $k$-interaction-boundedness definitions:
  $$\mathrm{1QFA} = \mathrm{QIP}_0^{\#}(1\mathrm{qfa}) \;\subsetneq\; \mathrm{QIP}_1^{\#}(1\mathrm{qfa}) = \mathrm{QIP}_2^{\#}(1\mathrm{qfa}) = \cdots = \mathrm{QIP}_k^{\#}(1\mathrm{qfa}) = \mathsf{ER} \;\subsetneq\; \mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}.$$
- **Explicit open boundaries:** Does NOT resolve the separate `arXiv:1401.2929v2` §7 open question $\mathrm{QIP}(1\mathrm{qfa}) \stackrel{?}{=} \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ (constant-size prover memory) or non-constant $k(n)$-query hierarchies (`QIP_{k(n)}^#(1qfa)` for growing $k(n) \to \infty$). Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
