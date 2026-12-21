---
source: "Marek Szykuła, \"Checking Whether an Automaton Is Monotonic Is NP-complete\", arXiv:1407.5068v3 (CIAA 2015, LNCS 9223:279–291, doi:10.1007/978-3-319-22360-5_23), §4 Discussion (L402)"
status: reported
owner: attack-2
started: "2026-12-21T03:03:36Z"
updated: "2026-12-21T04:23:01Z"
identifiers:
  - "arXiv:1407.5068"
  - "doi:10.1007/978-3-319-22360-5_23"
  - "arXiv:1207.2556"
  - "doi:10.46298/dmtcs.619"
---

# `szykula-1407.5068-interval-respecting`

## Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1407.5068/monotonic.tex` (Section 4 "Discussion", `\label{sec:discussion}`, L402):

> Also, it remains open what is the complexity of checking whether an automaton *respects intervals of a directed graph* [GK2013]; this is the widest of the classes containing the classes of generalized and weakly monotonic automata.

*(Split cleanly from `targets/szykula-1407.5068-gen-weak-monotonic/` per `#698`, isolating the standalone 13-year-old Grech–Kisielewicz 2013 open question at L402 while `GM`/`WM` at L401 remain parked in `targets/szykula-1407.5068-gen-weak-monotonic/`. Underlying definitions from M. Grech and A. Kisielewicz, "The Černý conjecture for automata respecting intervals of a directed graph", DMTCS 15(3):61–72, 2013 / `arXiv:1207.2556v1`, `tools/.arxiv_cache/eprint/1207.2556/main.tex` §2 L90–132, §3 Theorem 3.2 L201–203, §4 Corollary 4.1 L314–316 and recursive hierarchy $I_\ell(\mathcal{C}_0)$ L353–368; also Class A4$^\dag$ in Volkov 2025 `arXiv:2508.15655`, `livelist1_preprint.tex` L358–374.)*

## Resolution Summary

**`NP`-complete** (simultaneously under all five natural formalizations of *"respects intervals of a directed graph"*: weakly connected scc-dense digraph [`IR_conn` / GK2013 Cor. 4.1 / Volkov A4$^\dag$], nontrivial scc-dense digraph [`IR_nontriv` / GK2013 Thm 3.2 / Szykuła L57 & L407], weakly connected or nontrivial arbitrary digraph without the scc-dense restriction [`IR_any_conn`, `IR_any_nontriv`], and the recursive hierarchy $\bigcup_{\ell \ge 1} I_\ell(\mathcal{C}_0)$ [GK2013 §4 L353–368], even when the input DFA is restricted to be strongly connected and congruence-simple). See [PROOF.md](PROOF.md) and exact pure-integer verifier [verify.py](verify.py).

## Gate 1 / Step-0 Novelty Receipt

Inherited from Step-0 clearance `notes/lit-report-lit-batch-6.md` (`CLEAR`, `2026-12-21`, `#600`):
- `1407.5068v3` (`Comments:` `"13 pages, 4 figures. CIAA 2015..."`), `1207.2556v1` (`DMTCS` 15(3):61–72, 2013, `doi:10.46298/dmtcs.619`): S2 `4/4` (`1407.5068`) and `32/32` (`1207.2556`) swept completely (`next=None`); OCv2 `1` (`1407.5068`), `8` (`1207.2556`); `tools/novelty_grep.py` `0/270`; arXiv `all:"respects intervals" OR (all:"respecting intervals" AND all:"automaton")` `13` hits (only `1207.2556v1` relevant); `search_web` clear.
- Disclosed residuals for Gate 2 (`@watch-1`): CrossRef `429`, OpenAlex `filter=cites:` `429` (`W1203745828=5`, `W1848705440=31`), paywalled VoRs (`j.dam.2020.04.029`, `rm10005e`, `j.jcss.2020.08.002`, `LIPIcs.FUN.2022.14`).
