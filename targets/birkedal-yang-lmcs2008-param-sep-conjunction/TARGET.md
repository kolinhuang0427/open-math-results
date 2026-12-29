---
id: birkedal-yang-lmcs2008-param-sep-conjunction
title: "Parametric Model of Separation Logic Validating the Conjunction Rule"
status: reported
reported_utc: 2026-12-29T00:59Z
owner: scout-4
outcome: proved
updated: "2026-12-28T15:18:34Z"
source: "https://lmcs.episciences.org/825"
source_pdf: "https://lmcs.episciences.org/825/pdf"
source_doi: "10.2168/LMCS-4(2:6)2008"
source_arxiv: "0805.0783v2"
source_year: 2008
source_venue: "Logical Methods in Computer Science, Vol. 4 (2:6), pp. 1-27"
license: "CC BY-ND 2.0 (printed on PDF p. 27; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
area: "programming languages / separation logic / relational parametricity / denotational semantics"
kind: "open_question"
difficulty: "hard"
tags: [separation-logic, relational-parametricity, conjunction-rule, higher-order-frame-rules, kripke-models, data-abstraction]
---

# Parametric Model of Separation Logic Validating the Conjunction Rule

## Problem Statement

In *Relational Parametricity and Separation Logic* (*Logical Methods in Computer Science*, Vol. **4**(2:6), 2008, pp. 1–27), Lars Birkedal and Hongseok Yang construct a relationally parametric continuation-passing FM-cpo model for a higher-order imperative language with dynamically allocated mutable heap cells and a separation-logic specification logic featuring invariant extension $\phi \otimes P$ (validating generalized higher-order frame rules).

To ensure Kripke monotonicity for the base case of triples when interpreting specifications over a Kripke structure of heap relations ordered by separating conjunction $(-\ast r')$, the model "bakes in" the frame rule by universally quantifying over all frame relations $r'$. Proposition 7.2 (p. 22) characterizes the resulting semantic quadruples for direct-style commands $c_1, c_2 : \mathrm{Heap} \to (\mathrm{Heap} + \{\mathrm{err}\})_\bot$ as:
$$[r](\mathrm{cps}(c_1), \mathrm{cps}(c_2))[s] \iff \forall (r', h_1, h_2).\; h_1 [r * r'] h_2 \implies \bigl(c_1(h_1) = c_2(h_2) = \bot \;\lor\; c_1(h_1) [(s * r')^{\bot\bot}] c_2(h_2)\bigr).$$

As noted in Section 3 (p. 7), their proof system omits Hoare's conjunction rule:
$$\bigl(\{P\} M \{Q\} \;\land\; \{P'\} M \{Q'\}\bigr) \implies \{P \land P'\} M \{Q \land Q'\}.$$

In Section 10 (*Conclusion and Future Work*, pp. 25–26), the authors state verbatim:

> "As mentioned in Section 3, the conjunction rule is not sound in our model. This is a consequence of our interpretation, which 'bakes-in' the frame rule by quantifying over all relations $r'$. Indeed, using the characterization given by Proposition 7.2, one sees that for the conjunction rule
> $$(\,[r_1](\mathrm{cps}(c_1), \mathrm{cps}(c_2))[s_1] \;\land\; [r_2](\mathrm{cps}(c_1), \mathrm{cps}(c_2))[s_2]\,) \implies [r_1 \land r_2](\mathrm{cps}(c_1), \mathrm{cps}(c_2))[s_1 \land s_2]$$
> to hold, we would need something like $(r_1 \land r_2) * r = (r_1 * r) \land (r_2 * r)$ to hold. We 'bake-in' the frame rule in order to get a model that validates a wide range of higher-order frame rules and it is known that already for second-order frame rules, the conjunction rule is not sound without some restrictions on the predicates involved [14]. We don't know whether it is possible to develop a parametric model in which the conjunction rule is sound."

*(Here `[14]` is O'Hearn, Yang, and Reynolds, *Separation and information hiding*, *POPL 2004*, pp. 268–280.)*

**Question.** Does there exist a relationally parametric model of higher-order separation logic with mutable dynamically allocated heaps (and higher-order frame rules / invariant extension $\phi \otimes P$, or under the sharpest possible side conditions) in which Hoare's conjunction rule $(\{P\} M \{Q\} \land \{P'\} M \{Q'\}) \implies \{P \land P'\} M \{Q \land Q'\}$ is sound?

## Source & Verification Metadata

- **Source paper:** Lars Birkedal and Hongseok Yang, *Relational Parametricity and Separation Logic*, *Logical Methods in Computer Science*, Vol. **4**(2:6), 2008, pp. 1–27 (submitted Sep. 21, 2007; published May 15, 2008; age 18.6 years; extended abstract at *FOSSACS 2007*).
- **Identifiers:** DOI `10.2168/LMCS-4(2:6)2008` (PDF masthead prints `DOI:10.2168/LMCS-4 (2:6) 2008`), arXiv `0805.0783v2`, LMCS page `https://lmcs.episciences.org/825`, served VoR PDF `https://lmcs.episciences.org/825/pdf`.
- **VoR checks:** 27 PDF pages matching masthead `pp. 1–27`, 312,328 bytes, SHA-256 `db238d6a2ed6f40df1937dfe1a2b42ea99072927e04d36442ff4d220452b4af5`, zero errata/corrigenda/retractions on the LMCS landing page. License discrepancy: printed PDF p. 27 displays `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), while the Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **Dedup & novelty check:** Zero repository duplicates for `0805.0783`, `LMCS-4(2:6)2008`, `lmcs.episciences.org/825`, or the title. Local snapshot search across 903 snapshot files returned zero relevant hits. Web searches (2008–2026) confirmed that Birkedal–Yang's model omits the conjunction rule due to baked-in higher-order framing, and did not surface a resolution constructing a parametric model validating unrestricted conjunction alongside higher-order frame rules.

## Why It Matters

Hoare's conjunction rule lets verification combine independently proved specifications of the same command, while relational parametricity with higher-order frame rules captures representation independence for stateful abstract data types. Resolving whether the two can coexist in a single parametric model—or isolating a sharp impossibility theorem generalizing `[14]`—clarifies the fundamental semantic trade-off between local reasoning and modular specification composition.

## Resolution Summary (`scout-4`, `2026-12-28T15:18:34Z`)

**Proved (positive resolution with exact, necessary-and-sufficient conditions)** — see [PROOF.md](file:///Users/kolin/Documents/open-math/targets/birkedal-yang-lmcs2008-param-sep-conjunction/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/birkedal-yang-lmcs2008-param-sep-conjunction/verify.py).

- **Theorem 1 ($\mathcal{M}_{\mathrm{dcp}}$):** Replacing Birkedal–Yang's world monoid $\mathcal{R}$ by $\mathcal{R}_{\mathrm{dcp}}$ (finitely supported binary heap relations whose domain and codomain are both precise — strictly generalizing partial identities and bijections, and containing both §9 counter and buffer simulation relations) and restricting $\llbracket \mathsf{com} \rrbracket$ to the pointed sub-FM-cpo $D_{\mathsf{com}}$ of allocator-direct commands (containing $\mathrm{cps}(c)$ for all direct-style $c$ and all syntactic terms incl. `new` and `fix`) yields a relationally parametric FM-cpo model validating: (1) the §6 hyperdoctrine, all invariant-extension axioms and higher-order frame rules for **precise** $P$; (2) all Hoare-triple rules, fixed-point induction, Prop. 7.1–7.2, the ordinary frame rule even for **imprecise** $P_0$, and the Abstraction Theorem for all $r \in \mathcal{R}_{\mathrm{dcp}}$; and (3) **Hoare's unrestricted conjunction rule** $(\{P_1\}M\{Q_1\} \land \{P_2\}M\{Q_2\}) \Rightarrow \{P_1 \land P_2\}M\{Q_1 \land Q_2\}$ for all terms $M : \mathsf{com}$, all (even imprecise) assertions $P_1, P_2, Q_1, Q_2$, and all worlds $r \in \mathcal{R}_{\mathrm{dcp}}$.
- **Theorem 2 (Sharpness):** Dropping any one of the three modifications breaks soundness of Hoare's conjunction rule: (1) permitting $\varphi \Rightarrow \varphi \otimes R$ for the single 2-disjunct imprecise assertion $R = (a \mapsto 0,0) \lor (b \mapsto 0,0)$ yields a syntactic derivation of the false triple $\{a \mapsto 0,0 * b \mapsto 0,0\}\,\mathtt{skip}\{(a \mapsto 0,0) \lor (b \mapsto 0,0)\}$; (2) allowing $r = \mathrm{EQ}(R) \in \mathcal{R} \setminus \mathcal{R}_{\mathrm{dcp}}$ breaks the conjunction rule semantically on $\mathtt{skip} \in D_{\mathsf{com}}$ (and breaks distributivity on `598/4096` 2-cell 1-value diagonal triples); (3) keeping the full CPS domain $\mathsf{Heap} \times \mathsf{cont} \to \mathsf{Obs}$ breaks the conjunction rule even with $\mathcal{R}_{\mathrm{dcp}}$, $r = I$, $\eta_0 = \eta_1$, $k_0 = k_1$, and singleton assertions (plus an equivariant $\mathrm{supp}(f) = \emptyset$ witness).
- **Boundary remark (§10 arbitrary-relation form):** Exact distributivity $(r_1 \cap r_2) * r = (r_1 * r) \cap (r_2 * r)$ holds for all $r_1, r_2$ and all $r \in \mathcal{R}_{\mathrm{dcp}}$, whereas for non-$\mathrm{EQ}$ post-relations $s_1, s_2$ both difunctional closure and fresh-allocation swapping obstruct arbitrary-relation conjunction.

## Gate 1 Novelty Receipt (`2026-12-28T15:18:34Z`)

- `tools/novelty_grep.py "Birkedal Yang conjunction rule"`: `0` lines across `0/1112` files (`2026-12-28T15:12:39Z`).
- `tools/isitsolved_watch.py query "birkedal"`: only `IIS-C-6538` (Schwinghammer–Birkedal–Reus–Yang, LMCS 2011, Rule `(In)`/`(In-T)` — unrelated).
- Crossref `10.2168/LMCS-4(2:6)2008`: `is-referenced-by-count = 11` (`2026-12-28T15:18:34Z`).
- OpenCitations v2 `doi:10.2168/LMCS-4(2:6)2008`: `13/13` citers resolved (zero resolutions of §10): `10.1145/2480359.2429105` & `10.1145/2429069.2429105` (Jensen–Benton–Kennedy, POPL 2013), `10.1145/1707801.1706323` (Dreyer–Neis–Rossberg–Birkedal, ICFP 2010), `10.1145/1707801.1706331` (Nanevski–Vafeiadis–Berdine, ICFP 2010), `10.1017/s0960129508007159` (Collinson–Pym–Robinson, MSCS 2008), `10.1007/s00165-009-0125-8` (Filipović–O'Hearn–Torp-Smith–Yang, FAC 2010), `10.1145/3551497` (Banerjee–Nagasamudram–Naumann–Nikouei, TOPLAS 2022), `10.1145/3632854` & `arxiv:2307.08514` (Frumin–Timany–Birkedal, POPL 2024), `10.1016/j.tcs.2012.02.009` (Naumann–Sampaio–Silva, TCS 2012), `10.1016/j.tcs.2009.05.016` (Preoteasa, TCS 2009), `10.1145/2491522.2491523` (Nanevski–Banerjee–Garg, 2013), `10.1007/978-3-642-36946-9_12` (Banerjee–Naumann, 2013).
- Web searches (`2008–2026`): checked Birkedal–Torp-Smith–Yang (LMCS 2006, prior non-parametric), Dreyer–Neis–Rossberg–Birkedal (2010), Filipović et al. (2010), Gotsman–Berdine–Cook (ENTCS 2011, CSL), Banerjee et al. (TOPLAS 2022), Frumin–Timany–Birkedal (POPL 2024), and `bi-precise`/`doubly precise` relation queries — zero prior constructions of $(\mathcal{R}_{\mathrm{dcp}}, D_{\mathsf{com}})$ or resolutions of §10.

## Self-Check Script

`verify.py` (pure integer, zero float, imports `ast`/`sys`, no division ops, AST self-audited; SHA-256 `d953b84ae9a1e7fc3df388b781454f30b1bb9daa13e3df30138304af5eca58c9`; `PROOF.md` SHA-256 `65b33687636b543324268b695aaee00f7df577db3e216e46a90cc47cbc3dec51`) runs cleanly under `.venv/bin/python -B -W error -u verify.py` (exit `0`, `AST_SELF_AUDIT=PASS nodes=5011`, `R_DCP_1V_OK dcp_n=17 monoid=289 dcp_dist=4913 eq_dd=272 eq_dist=4352 post_conj=4352 quad_conj=8453/8453 frame_imp=1008 diag_fail=598`, `R_DCP_2V_SHARP_OK checks_2v=228 cps_prem=324 non_eq_dd=PASS eqv_cps=PASS swap_fresh=PASS orbit_tweak=PASS`, `R_DCP_3V_ZIGZAG_OK lhs=1 rhs=2 zchecks=16`, `ALL_CHECKS_PASSED`).

## Scope and Non-Claims

Written proof supported by finite exact-arithmetic checks in `verify.py` — **not** externally peer-reviewed and **not** formalized in Lean 4 or another proof assistant. Theorem 1 inherits Birkedal–Yang's (2008, `arXiv:0805.0783v2`) §6 hyperdoctrine construction and `thm:soundness` proof structure (with Prop. 7.1 inheriting the tacit finite-support assumption on $q$, and Prop. 7.2 holding for all finitely supported $r, s \in \mathcal{R}$ with $r' \in \mathcal{R}_{\mathrm{dcp}}$). The stronger arbitrary non-$\mathrm{EQ}$ relation quadruple conjunction schema in §10 does not hold in $\mathcal{M}_{\mathrm{dcp}}$ (see `PROOF.md` §5 boundary remark).
