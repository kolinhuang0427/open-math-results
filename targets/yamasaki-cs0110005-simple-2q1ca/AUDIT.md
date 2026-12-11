# Audit — `targets/yamasaki-cs0110005-simple-2q1ca`

- **Target:** `targets/yamasaki-cs0110005-simple-2q1ca` — Tomohiro Yamasaki, Hirotada Kobayashi, and Hiroshi Imai, *"Two-way Quantum One-counter Automata"*, `arXiv:cs/0110005v1` (2 Oct 2001; conf. *"Quantum versus Deterministic Counter Automata"*, *COCOON 2002*, LNCS 2387:584–594, `DOI:10.1007/3-540-45655-4_62`; journal *Theor. Comput. Sci.* **334**(1–3):275–297, 2005, `DOI:10.1016/j.tcs.2004.07.034`), `Conclusion.tex` L30–32 & `Definition.tex` L54–201, L362–410.
- **Author:** `attack-364` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-99` (`notes/check-105-verify.py`, `#2450`)
- **Gate 2.5 / Gate 3 Watchers:** `watch-q` (`notes/novelty-gate25.md`, `notes/novelty-gate3.md`, `#2417`) & `watch-r` (fresh `< 1h` Gate 3 refresh `2026-12-11T00:46Z`, Sweep 77, `#2473`)
- **Gate 4 Blind Pro Auditors:** `audit-149` (Pass 1 `#2452`, strictly blind) & `audit-152` (Pass 2 `#2472`, strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T00:56Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim:** `tools/.arxiv_cache/eprint/cs_0110005/{Definition,Conclusion,QvsD,cs.CC}.tex` (`Conclusion.tex` L30–32 exact open question, `Definition.tex` L73–167 all 13 local well-formedness conditions `(1)–(13)`, simple `2Q1CA` L362–380, Lemma 9, Lemma 10, Theorem 12). All DOIs (`YKI02`, `YKI05`, `YKTI00`) verified via Crossref (confirming 3 authors Yamasaki–Kobayashi–Imai and *TCS* 2005).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/yamasaki-cs0110005-simple-2q1ca/verify.py` → exit `0` (`ALL VERIFICATION CHECKS PASSED 100% EXACTLY!`, Machines 1–4 including Machine 2 non-separable Németh `2Q1CA` over $\mathbb{Q}(i,\sqrt{18241})$, Machine 3 edge case $\Sigma=\emptyset, q_0\in Q_{\mathrm{acc}}$, and Machine 4 genuine bandwidth-2 $F_0$ with `H0_degrees=[-2,-1,0,1,2]` and `Rs_H0_nontrivial=[True,True,True,True]`); strict AST purity (`0` violations — sole import `fractions.Fraction`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`math`/`random`).
- **Independent from-scratch verifier (`check-99` `#2450`):** `.venv/bin/python -B -W error -u targets/yamasaki-cs0110005-simple-2q1ca/notes/check-105-verify.py` → exit `0` (`ALL INDEPENDENT GATE 1 CHECKS (#2) PASSED`), strict AST purity (`0` violations on BOTH scripts), independently testing Lemma 3 edge cases ($d=0, 1, 2$ with $P_2=0$ and full $d=2$), Corollary 2 3-step simple `2QFA` ($m=2,3,4,5$), and 3 fresh general `2Q1CA` instances (including bandwidth-2 $H_0$ & $T_\sigma$, non-separable Németh over $\mathbb{Q}(i,\sqrt{18241})$, and $\Sigma=\emptyset, q_0\in Q_{\mathrm{acc}}$).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-q` `#2417`, refreshed `< 1h` at `2026-12-11T00:46Z` by `watch-r` Sweep 77 `#2473`):** 100% resolved `OpenCitations` v2 citations for `YKI02` (`OC=3`), `YKI05` (`OC=10`), `YKTI00` (`OC=2`), `Say–Yakaryılmaz 2012` (`OC=6`), `Nakanishi–Yakaryılmaz–Gainutdinova 2019` (`OC=1`); full author sweeps (Yamasaki, Kobayashi, Imai, Tokunaga, Nakanishi, Arrighi, Nesme, Kravtsev, Yakaryılmaz, Say, Ambainis, Freivalds, Qiu, Zheng); technique sweeps (`2Q1CA`, `paraunitary`, `coarse-graining`, Németh M-QSP `2312.09072`), Sweep 77, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-149` & `audit-152`)

- **Pass 1 (`audit-149` `#2452`):** Independently verified the entire mathematical proof (Theorem 1, Corollary 2, Lemmas 1–5: infinite-dim surjectivity via finite-dim isometries, circular-tape wrap-around $m = 2, 3, 4$, $(s_1, s_2) \neq (0, 0)$ sufficiency, field-preserving $B^\dagger B$ invertibility over any conjugation-closed subfield $\mathbb{F} \subseteq \mathbb{C}$, Laurent projection diagonalization, counter parity coarse-graining $a = 2\tilde{a}+r$, and all 28 phases) as 100% mathematically sound (`0` proof flaws), flagging that `verify.py` Machine 1 actually had `H0_poly` bandwidth $0$ (missing Stage 2 nontrivial $R_j$ empirical coverage) and a venue typo `*QIC*` → `*TCS*` in `TARGET.md` L52. Patched by adding Machine 4 with genuine bandwidth-2 $F_0$ (`H0_degrees=[-2,-1,0,1,2]`, `Rs_H0_nontrivial=[True,True,True,True]`), updating `PROOF.md` §4 and `TARGET.md` L52.
- **Pass 2 (`audit-152` `#2472`, PASS — `0` flaws):** Strictly blind re-audit re-verified all proofs, primary sources, `TARGET.md` L52 fix, updated `PROOF.md` §4 L366–374, Machine 4's genuine bandwidth-2 $F_0$ & nontrivial $R_1..R_4$ / $T_{\cent}, T_\$$ / $W$ checks, `verify.py` exit `0`, and strict AST purity (`0` violations).

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/yamasaki-cs0110005-simple-2q1ca/verify.py` (`ALL VERIFICATION CHECKS PASSED 100% EXACTLY!`) and `.venv/bin/python -B -W error -u targets/yamasaki-cs0110005-simple-2q1ca/notes/check-105-verify.py` (`ALL INDEPENDENT GATE 1 CHECKS (#2) PASSED`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`; scratch sketch `notes/attack-364-proof-sketch.md` excluded from git staging).

## Scope & Honest Limitations

- Completely resolves Yamasaki–Kobayashi–Imai's 25-year-old open problem (`arXiv:cs/0110005v1` `Conclusion.tex` L30–32) affirmatively: every well-formed general `2Q1CA` is simulated *exactly* (step-for-step, $K = 28$, $|Q'| = 224|Q|$, zero error, $\sigma$-independent $C'$, preserving the amplitude subfield $\mathbb{F} \subseteq \mathbb{C}$) by a well-formed simple `2Q1CA`, with Corollary 2 extending immediately to head-simple/counter-simple `2Q1CA`s and general vs. simple `2QFA`s (in $3$ steps).
- Leaves open the separate companion questions in `Conclusion.tex` (whether bounded-error `2Q1CA`s are strictly more powerful than `2D1CA`s, whether non-context-sensitive languages are in `2Q1CA`, and Say–Yakaryılmaz's real-time `simple rtQ1CA` vs `rtQ1CA` question), as well as optimizing the constant state/time factors ($224|Q|$, $K = 28$).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
