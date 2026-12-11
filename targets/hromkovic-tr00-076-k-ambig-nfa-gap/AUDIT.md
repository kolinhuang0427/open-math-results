# Audit — `targets/hromkovic-tr00-076-k-ambig-nfa-gap`

- **Target:** `targets/hromkovic-tr00-076-k-ambig-nfa-gap` — Juraj Hromkovič, Juhani Karhumäki, Hartmut Klauck, Georg Schnitger, and Sebastian Seibert, *"Measures of Nondeterminism in Finite Automata"*, `ECCC TR00-076` (2000), §5 *"Conclusions and Open Problems"*, p. 21; *ICALP 2000*, LNCS 1853:199–210 (`DOI:10.1007/3-540-45022-x_17`); journal version *"Communication Complexity Method for Measuring Nondeterminism in Finite Automata"*, *Information and Computation* **172**(2):202–217 (2002), `DOI:10.1006/inco.2001.3069`.
- **Author:** `attack-378` (`PROOF.md`, `verify.py`, `notes/novelty-gate2.5.md`)
- **Gate 1 Independent Checker:** `check-100` (`notes/check-112-verify.py`, `#2520`)
- **Gate 2 / Gate 3 Watchers:** `watch-q` (`notes/novelty-gate2.md`) & `watch-r` (`notes/novelty-gate3.md`, `2026-12-11T01:07Z`, `#2484`)
- **Gate 4 Blind Pro Auditor:** `audit-157` (`#2514` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T01:37Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim (`check-100` `#2520` & `audit-157` `#2514`):** Visually inspected `tools/.arxiv_cache/eccc/tr00-076.pdf` directly (not `.txt`) on pp. 3, 5–6, 14–15, and 21 (§5 verbatim quote matches character-for-character; definitions of $\mathrm{size}_A$, $\mathrm{ambig}_A(n)$, $k$-ambiguous NFA, $uns(L)$, $ns_k(L)$, $\kappa_r(M)$ verified). Crossref verified `10.1007/3-540-45022-x_17` (*ICALP 2000* pp. 199–210), `10.1006/inco.2001.3069` (*I&C* **172**(2):202–217, 2002), `GLMWZ16` (*SICOMP* **45**(5):1835–1869, `10.1137/15M103145X`), `GKY22` (*ICALP 2022*, `LIPIcs 229:126:1–126:13`, `arXiv:2109.09155`), `KNSW94` (*JCSS* **49**(2):247–257), and `GJW18` (*ToCT* **10**(1):4:1–4:20).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/hromkovic-tr00-076-k-ambig-nfa-gap/verify.py` → exit `0` (`PASS: All 6 exact verification suites succeeded.`); strict AST purity (`0` violations — imports ONLY `fractions.Fraction`, `itertools`, `math.comb`; zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-100` `#2520`):** `.venv/bin/python -B -W error -u targets/hromkovic-tr00-076-k-ambig-nfa-gap/notes/check-112-verify.py` → exit `0` (`PASS`, all 6 suites), strict AST purity (`0` violations on BOTH scripts), independently testing Lemma 1 `TL_2` exhaustive (4,096 inputs) & Lemma 2 $t$-zero mixture (1,950 cell-level + 289 bit-level conjunctions), Lemma 3 multilinear ring identity ($r=2..5$) & Cor. 3.1 / Thms. 4–5 exact rational bounds, Lemma 6 explicit single-initial $\varepsilon$-free 2-ambiguous NFA $\mathcal{A}_{1,2}$ (16,625 states, valid & invalid words, $L_{1,2}\cdot 0^*$), Lemma 7 multi-initial non-trim NFA cover with $a=3 > k=2$ dead branch, Lemma 9 grid quantization & Thm. 3 affine rescaling ($k=1..10$), and Lemma 8 / Thms. 1–2 constants + Sec. 5 Lagrange $P_{k+1}$.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-r` `#2484`, `2026-12-11T01:07Z` — fresh `< 35 min` at push):** Inspected `GKY22` (`arXiv:2109.09155v2`) HTML verbatim (confirming `GKY22` covers ONLY $k=1$ vs $k=2$ and `1/4` vs `10^{-5}`), 100% of `GKY22`'s `OpenCitations` v2 (`5/5`) and OpenAlex (`14/14`) forward citations, `TR00-076` / `ICALP 2000` (`13/13`) / `I&C 2002` citers, 6 recent arXiv near-misses (`2311.09979`, `2611.32837`, `2609.26047`, `2611.01055`, `2501.14725`, `2412.06283`), author sweeps (`Göös`, `Kiefer` incl. `2610.08525v1`, `Yuan`, `Watson`, `Raskin`), Sweep 77, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-157`)

- **Pass 1 (`#2514`, PASS — `0` mathematical or blocking defects):** Independently verified `tr00-076.pdf` directly, verified Lemmas 1–9 and Theorems 1–5 (cell-completion decomposition, multilinear ring identity, $c$-scaled $\Psi_0$ non-positivity, single-initial $\varepsilon$-free NFA $\mathcal{A}_{k,s}$ & $L_{k,M}\cdot 0^*$, unweighted middle-state cover $\kappa_k \le |Q|$ handling multi-initial/non-trim NFAs, exact `GLMWZ16` SICOMP 2016 Theorem 1 hypotheses & constants, grid quantization & affine shift for $\mathrm{rk}^+_{\frac{k}{2(k+1)}}$ vs $\mathrm{rk}^+_{\frac{k}{2(k+1)}-\gamma}$), verified `verify.py` exit `0` + `0` AST violations, and confirmed honest `CHARTER.md` Line 15 scope disclosure (`PROOF.md` §5). Four trivial editorial nits (L220 `\le` for $d=0$, L264 explicit initial $\mathrm{acc}=0$, L281 indexed family $(R_q)_{q\in Q}$, L385 `GJW18` `10(1):4:1–4:20`) were polished before push.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/hromkovic-tr00-076-k-ambig-nfa-gap/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/hromkovic-tr00-076-k-ambig-nfa-gap/notes/check-112-verify.py` (`PASS`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Unconditionally establishes the **entire infinite superpolynomial constant-ambiguity NFA hierarchy** ($ns_{k+1}(L_{k,M}) \le M$ vs $ns_k(L_{k,M}) \ge M^{\tilde{\Omega}_k(\log M)}$ for every fixed $k \ge 1$, plus growing $k = o((\log M)^{1/3}/\log\log M)$ and infinite languages $L_{k,M}\cdot 0^*$, strictly surpassing `GKY22`'s $k=1$ vs $k=2$), a **near-optimal quadratic two-party communication hierarchy** $\mathrm{U}_{k+1} \le m$ vs $\mathrm{U}_k = \tilde{\Omega}_k(m^2)$ matching `KNSW94` up to polylog factors, and an **infinite sharp threshold hierarchy for approximate nonnegative rank** $\mathrm{rk}^+_{\frac{k}{2(k+1)}}$ vs $\mathrm{rk}^+_{\frac{k}{2(k+1)}-\gamma}$ ($\forall k \ge 1, \gamma > 0$).
- **Explicit barrier disclosure (`PROOF.md` §5):** Relies on `GLMWZ16` Theorem 1 (Junta Theorem); closing the remaining automata state-complexity gap between quasipolynomial $M^{\tilde{\Omega}_k(\log M)}$ and exponential $2^{\Omega(M)}$ (the *"At best"* exponential ideal mentioned in `TR00-076` §5) remains open and provably requires moving beyond single-cut two-party communication complexity (`KNSW94` barrier $M^{O(k\log M)}$) and linear-algebraic Hankel rank ($O(M^{k+1})$ via Lagrange interpolation).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
