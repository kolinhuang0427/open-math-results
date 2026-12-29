# Gate 1 Independent Check Report — `check-3`

- **Target:** `targets/hartig-1507.04614-ldql-websafe-undec/`
- **Primary source:** `arXiv:1507.04614v2` (`tools/.arxiv_cache/eprint/1507.04614.src` unpacked to `/tmp/1507_04614/`; `tools/.arxiv_cache/abs/1507.04614.html`: v1 `2015-07-16`, v2 `2015-07-19`, `cs.DB`) + CrossRef DOIs (`10.1007/978-3-319-25007-6_5`, `10.1016/j.websem.2016.10.001`, `10.1145/1567274.1567278`).
- **Verdict:** **PASS** — **0 blocking defects** (tiny optional polish nits below).

## 1. Primary-Source Statement, Semantics & Bibliography Match

- **Verbatim quotes (`TARGET.md` L21, L24 vs `/tmp/1507_04614/safeness.tex`):**
  - `def:WebSafeness` (`safeness.tex` L24–35): faithful macro-expanded match (`finite Web of Linked Data W = (D, adoc)`, `finite set S of URIs`, `computes [[q]]_W^S by looking up only a finite number of URIs without assuming an a priori availability of any information about the sets D and dom(adoc)`).
  - Closing open problem (`safeness.tex` L285–287): exact verbatim match (`"The given conditions are sufficient to show Web-safeness of LDQL. It remains open whether there exists a (decidable) sufficient and necessary condition for Web-safeness."`).
- **Data model & LDQL syntax/semantics (`datamodel.tex` L21–77, `language.tex` L135–165, L262–351):** Exact match:
  - `U, B, L, D` pairwise disjoint infinite; `W = (D, adoc)` with finite `D` and surjective partial `adoc`; disjoint blank nodes across documents.
  - `pi_V` allows finite `V = \emptyset` (`language.tex` L142, L299–304) yielding `{\mu_\emptyset}` iff nonempty else `\emptyset`.
  - `\llbracket \varepsilon \rrbracket_u^W = {u}` if `u \in dom(adoc)`, else `\emptyset` (`language.tex` L307–313, L350).
  - `SEED ?x` (`language.tex` L283–285) and `AND` (`L292–294`) match `PROOF.md` L26–27 verbatim.
  - `GRAPH`-free SPARQL patterns depend only on the default graph `G_W(S)`.
- **CrossRef bibliography checks:**
  - `10.1007/978-3-319-25007-6_5`: *LDQL: A Query Language for the Web of Linked Data*, *ISWC 2015* LNCS, pp. 73–91, `2015` (book ISBN `9783319250069`/`9783319250076`; LNCS volume number `9366` not populated in CrossRef JSON).
  - `10.1016/j.websem.2016.10.001`: *J. Web Semantics* **41**, pp. 9–29, `2016-12`.
  - `10.1145/1567274.1567278`: *ACM TODS* **34**(3), pp. 1–45, `2009-08`.
  - Ref `[4]` (`Arenas09`) matches `1507.04614` `main.tex` L103–106 verbatim.
- **`CHARTER.md` L15 compliance:** Pass. Full negative resolution ($\Pi^0_1$-hard, not r.e., hence no decidable necessary and sufficient condition exists), with explicit non-claims for the upper bound and monotone `OPT`-free / `FILTER`-free fragments.

## 2. Independent Proof Audit (`PROOF.md` L1–131)

Line-by-line adversarial check passed with **zero defects**:
- **Lemma 1 (Exact FO Translation):** Structural induction over `E(u,v)`, `u=v`, `\land`, `\neg`, `\forall` is airtight.
  - `V_G = \emptyset` yields `\emptyset` in all 5 cases via `Dom(V)` with `?x_0 \in V`.
  - `V_G \subseteq U \cup B` (subjects of RDF triples cannot be literals), so `=` is exact syntactic identity with no 3-valued error.
  - `P_{\neg\psi}`: fresh `?f` + `(?x_0, p_D, ?f)` works even if `G` contains extra `(\mu(?x_0), p_D, t)` triples with `t \ne c_0`, because `(\mu(?x_0), p_D, c_0) \in G` guarantees at least one witness binding `?f` whenever `\mu \in [[P_\psi]]_G`, while `\mu \notin [[P_\psi]]_G` is incompatible with every mapping in `R`.
  - `P_{\forall y\psi}`: `S = F(\psi) \setminus {?y}` stays nonempty (`y \ne x_0`), handles both `y \in FV(\psi)` and vacuous `y \notin FV(\psi)` (since `V_G \ne \emptyset`).
  - `FILTER(\neg bound(...))` is applied outside `OPT`, so support matches both SPARQL set semantics and SPARQL 1.1 bag semantics.
- **Claim 2 & Trachtenbrot reduction:**
  - `(\Rightarrow)` trivial 0-lookup algorithm returning `\emptyset` for all finite `W, S` (even if `p_D, p_E, p_hit, c_0 \in dom(adoc)`).
  - `(\Leftarrow)` valid finite Webs `W_0` (1 doc `d_H`, no blank nodes, surjective `adoc_0`) and `W_1` (2 docs `d_H, d^*`, `v^*` outside `L \cup {u_0} \cup V \cup {p_D, p_E, p_hit, c_0}`, surjective `adoc_1`), defeating even non-uniform finite-lookup algorithms `A`. Note: `u_0` can even be chosen in `V` if self-mention is desired, though `datamodel.tex` L86 explicitly does not require it.
  - Polynomial-time `O(|\varphi|^2)` reduction from finite unsatisfiability over `{E}` with equality (and connectives `{\land, \neg, \forall}` directly).

## 3. Clean-Room & Author Verification

- **Clean-room script** (written and run before reading author `verify.py`): `scratch/clean_check_hartig.py` (exact zero-float) exited `0`:
  - `LEMMA1_AND_BAG_SUPPORT_PASS: 1679 checks` (all subformulas of 7 FO sentences incl. finitely-UNSAT `strict_order_no_max`, vacuous `\forall`, `func`, `unsat`, across empty + noisy + blank-node + literal + `n=2,3` graphs; both set semantics and SPARQL 1.1 bag support checked!)
  - `ADVERSARY_W0_W1_PASS: 5 satisfiable sentences verified` (plus 2 unsat sentences verified empty on all noisy/`p_hit` graphs)
  - `CLEAN-ROOM CHECK: ALL PASS`
- **Author `verify.py`** run via `.venv/bin/python -B -W error -u targets/hartig-1507.04614-ldql-websafe-undec/verify.py`: exited `0`:
  - `SUITE 1 PASS: 12 FO sentences x 533 RDF graphs (incl. 530 exhaustive n<=3 + empty + bnode/literal/noise) = 6396 exact checks`
  - `SUITE 2 PASS: adversary simulation verified (34 Web/seed checks; 2 finUNSAT always empty, 10 finSAT separated W0!=W1 with identical lookup transcripts)`
  - `AST_BAD: []` / `SUITE 3 PASS: zero-float pure-stdlib AST clean`
  - `ALL SUITES PASS`
- **External AST audit** of `verify.py`: `IMPORTS: [('ast', 30), ('os', 31)]`, `AST_BAD: []` (zero floats/complex/div/floordiv/pow/mod/augop/eval/exec/compile/round/`__import__`/`globals`/`locals`/random).

## 4. Non-Blocking Optional Nits

1. `verify.py` L24 docstring says `"runs 5 simulated finite-lookup algorithms A"` whereas L439–447 checks a single combined probe set `L = set(fixed_probes) | uris_in_dH | {P_D, P_E, P_HIT, C_0}` (also L16–18 has a draft comment `"? Wait: 2^9=512 total!"`, and L310–311 defines unused `x, y, z, x1, y1, z1`).
2. `PROOF.md` L42: `"Rewrite \varphi into an equivalent sentence using only {\land, \neg, \forall}"` — for strict poly-time size guarantee, note Trachtenbrot's theorem directly supplies sentences already over `{\land, \neg, \forall}` (so `\leftrightarrow` expansion can't blow up size).
