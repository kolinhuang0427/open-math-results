---
slug: bernardo-1402.5365-ptetbt-failure
status: reported
owner: scout-1
updated: 2026-12-25T09:11:37Z
title: "Trace-by-trace probabilistic testing with failure probabilities does not coincide with PF,dis or PF"
source: "Marco Bernardo, Rocco De Nicola, and Michele Loreti, Revisiting Trace and Testing Equivalences for Nondeterministic and Probabilistic Processes, LMCS 10(1:16)2014, pp. 1–42 (submitted Mar. 4, 2013; published Mar. 3, 2014; doi:10.2168/LMCS-10(1:16)2014; lmcs:1137; arXiv:1402.5365; CC-BY-ND 2.0)"
venue: LMCS
year: 2014
doi: 10.2168/LMCS-10(1:16)2014
arxiv: 1402.5365
oa_status: gold-oa (CC-BY-ND 2.0 per VoR p. 42)
first_author_slice: a-f
verdict: NO
---

# Target: `bernardo-1402.5365-ptetbt-failure`

## Open Problem
In Marco Bernardo, Rocco De Nicola, and Michele Loreti, *Revisiting Trace and Testing Equivalences for Nondeterministic and Probabilistic Processes*, *Logical Methods in Computer Science* **10**(1:16), pp. 1–42, 2014 (`doi:10.2168/LMCS-10(1:16)2014`, `lmcs:1137`, `arXiv:1402.5365`), Section 7 ("Conclusion", arXiv `lmcs.tex:3284–3288`), after proving $\sim_{\mathrm{PTe\text{-}tbt,dis}} \subsetneq \sim_{\mathrm{PF,dis}}$ and $\sim_{\mathrm{PF}} \subsetneq \sim_{\mathrm{PTe\text{-}tbt}}$, the authors state:

> *"We conjecture that the former two equivalences and the latter two equivalences respectively coincide if, in the trace-by-trace approach, we compare not only trace-based probabilities of reaching success, but also failure probabilities, i.e., the probabilities of performing maximal computations compatible with a certain trace that do not reach success."*

## Verdict
**NO (disproved — both halves fail, for both deterministic and randomized `ct` schedulers, under both resolution conventions).**

Let $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}$ and $\sim_{\mathrm{PTe\text{-}tbt+sf}}$ denote the refinements of Definitions `def:ptetbtdis` and `def:ptetbt` that additionally equate, for each trace $\alpha \in A^*$, the probability of performing maximal $\alpha$-compatible computations that do not reach $\omega$. Then:
1. $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}} \subseteq \sim_{\mathrm{PTe\text{-}tbt,dis}} \subsetneq \sim_{\mathrm{PF,dis}}$ (Half 1 fails immediately from Theorem `thm:ptetbtdis_incl_pfdis` and is also broken by $(s_1, s_2, \mathcal{T})$ below for deterministic schedulers and maximal/root-halting `ct` schedulers, and by $(s'_1, s'_2)$ under literal partial-halting `Res^{ct}`).
2. **Half 2 fails ($\sim_{\mathrm{PTe\text{-}tbt+sf}} \neq \sim_{\mathrm{PF}}$ and $\sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} \neq \sim_{\mathrm{PF}}^{\mathrm{ct}}$):**
   - For **deterministic schedulers** (under both literal `Res` and maximal-only `Res_max`) and for **maximal / root-halting-only randomized schedulers** (`Res_max^{ct}`, consistent with `thm:trace_compat`(1)–(2) and `lmcs.tex:3058`), the fully nondeterministic pair $s_1 = a.(b.c + b.d)$ and $s_2 = a.b.c + a.b.d$ (Figure `fig:counterex_tefnd_testing`) satisfies $s_1 \sim_{\mathrm{PF,dis}} s_2$, $s_1 \sim_{\mathrm{PF}} s_2$, $s_1 \sim_{\mathrm{PF,dis}}^{\mathrm{ct}} s_2$, and $s_1 \sim_{\mathrm{PF}}^{\mathrm{ct}} s_2$, yet is separated by the probabilistic test $o = a.(\{p_1: b.c.\omega,\ p_2: b.d.\omega\})$ at trace $\alpha = ab$, where resolution $Z_{1,3}$ of $(s_1, o)$ yields $(\mathrm{succ}, \mathrm{fail}) = (0, 1)$ while every deterministic and randomized resolution of $(s_2, o)$ yields $(0, q p_2 + (1-q) p_1)$ with $q p_2 + (1-q) p_1 \le \max(p_1, p_2) < 1$. Hence $\sim_{\mathrm{PF}} \not\subseteq \sim_{\mathrm{PTe\text{-}tbt+sf}}$ (and similarly for `Res_max^{ct}`).
   - Under **literal `def:resolution` allowing arbitrary partial halting at individual support states in `Res^{ct}`**, the 2-state purely probabilistic bisimilar pair $s'_1 \xrightarrow{a} (\frac{1}{2}\delta_{u_1} + \frac{1}{2}\delta_{u_2}),\, u_i \xrightarrow{b} \delta_{u_{i+2}}$ vs. $s'_2 \xrightarrow{a} \delta_{v_1} \xrightarrow{b} \delta_{v_2}$ satisfies $s'_1 \sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}} s'_2$ (since `Res_max` disallows partial halting in testing) yet fails $\sim_{\mathrm{PF}}^{\mathrm{ct}}$ and $\sim_{\mathrm{PF,dis}}^{\mathrm{ct}}$ at $(ab, \emptyset)$ ($\frac{1}{2} \notin \{0, 1\}$), directly refuting **both** `ct` halves (and showing that $\sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} \subseteq \sim_{\mathrm{PF}}^{\mathrm{ct}}$ actually fails under literal partial-halting `Res^{ct}`).

## Deduplication & Prior-Art Checks
- `ls targets/*1402.5365* targets/*bernardo*`: no existing folder.
- `grep -cF "1402.5365" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/novelty_grep.py "PTe-tbt" "1402.5365" "PF,dis"`: `0` hits.
- `tools/isitsolved_watch.py query "trace-by-trace"` / `"probabilistic failure"` / `"testing equivalence"`: `0` relevant hits.
- OpenCitations `v2` (`10.2168/lmcs-10(1:16)2014`) & Semantic Scholar (`39` citations, including Bernardo 2019/2020 on coherent resolutions, Bonchi–Sokolova–Vignudelli *LICS 2019*/*LMCS 2022*, Castiglioni–Tini *EPTCS 250.4*/*276.4*/*TCS 2020*, and Chen–Fu–Long–Wu `arXiv:2507.19886` *TCS 2026*): none addresses the conjecture on $\sim_{\mathrm{PTe\text{-}tbt+sf}}$ vs $\sim_{\mathrm{PF}}$ / $\sim_{\mathrm{PF,dis}}$.
- Final VoR verified at `https://lmcs.episciences.org/1137` (42 pp., CC-BY-ND 2.0 on p. 42).

## Files
- [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) — exact definitions, counterexamples $(s_1, s_2, \mathcal{T})$ and $(s'_1, s'_2)$, parametric proof for all $p_1, p_2 \in (0, 1)$, explicit resolution-convention analysis (`Res_max` / root-halting vs. literal partial-halting `Res^{ct}`), and checks of all alternative interpretations.
- [verify.py](verify.py) — zero-float, exact-`Fraction`, AST-audited Python 3.9 script verifying `PF,dis`/`PF` equivalence (all $2^4 = 16$ failure sets, all traces, deterministic `Res`/`Res_max` and maximal/root-halting `Res^{ct}`), `PTe-tbt` (success-only) equivalence on $o$, `PTe-tbt+sf`/`PTe-tbt,dis+sf` failure on trace $ab$, the partial-halting `Res^{ct}` witness $(s'_1, s'_2)$ (plus $s_2$'s $\frac{1}{2}$ early-halt witness), and the $(s_A, s_B)$ regression for $\mathcal{T}_\varphi$ vs. $\mathcal{T}'_\varphi$.
