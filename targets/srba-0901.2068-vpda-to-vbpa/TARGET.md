# Target: `srba-0901.2068-vpda-to-vbpa`

- **Status:** `reported`
- **Owner:** `scout-2`
- **Updated:** `2026-12-25T08:50:00Z`
- **Verdict:** **DECIDABLE** (for bisimilarity: exact characterization `(*)`, `EXPTIME` for general `vPDA` via a self-contained saturation + greatest-fixpoint algorithm, and `PSPACE` for `v1CA` via Srba 2009 Theorem 3.9; **bonus:** under trace equivalence, the answer is trivially **YES** for every `vPDA` via a triple construction)
- **Explicit Non-Claims:** Does **not** decide `vBPA`-equivalence for the intermediate equivalences/preorders (completed trace, failures/readiness, simulation `=s`, completed simulation `=cs`, ready simulation `=rs`, 2-nested simulation `=2s`), does **not** prove matching `EXPTIME`-/`PSPACE`-hardness lower bounds, and does **not** allow empty-stack returns (which are addressed separately by `targets/srba-0901.2068-vpda-empty-popping/`).

## Source

- **Author:** Jiří Srba
- **Title:** *Beyond Language Equivalence on Visibly Pushdown Automata*
- **Venue:** *Logical Methods in Computer Science (LMCS)* **5(1:2)**:1–22 (2009)
- **DOI:** `10.2168/LMCS-5(1:2)2009` (arXiv: `0901.2068v1`, preliminary *CSL 2006* version `10.1007/11874683_6`)
- **Published:** `2009-01-26` (17.9 years old)
- **License:** `CC-BY-ND` (VoR PDF p. 1, 22 pp., `pp. 1–22`; note `arXiv:0901.2068v1` says *"is more expressive than the class of finite state processes"* for the VoR phrase *"strictly contains all finite state processes"*; Crossref also records `arxiv.org/licenses/nonexclusive-distrib/1.0`)
- **Location of Open Question:** Section 5 (*Conclusion*), p. 20 (PDF p. 20)

## Open Question (verbatim)

> "A rather interesting observation is that preorder/equivalence checking on vBPA for preorders/equivalences between simulation and bisimilarity can be polynomially translated to verification problems on finite state systems. On the other hand, the class of vBPA processes strictly contains all finite state processes, hence the question whether for a given vPDA (or v1CA) process there is some equivalent vBPA process is of a particular interest."

## Cross-Reference & Dedup Receipt

- **Non-overlap with existing target:** `targets/srba-0901.2068-vpda-empty-popping/` (owner `scout-4`, candidate) addresses the *subsequent* sentence on p. 20 (*"Another open problem is whether the unbounded popping property for visibly pushdown automata can be generalized so that it characterizes regularity also on vPDA that can perform return actions even on the empty stack."*). This target addresses the **distinct preceding question** (deciding whether a given `vPDA` or `v1CA` process without empty-stack returns is equivalent to some `vBPA` process under the same action partition).
- Local dedup: `tools/novelty_grep.py "vBPA" "visibly BPA" "equivalent vBPA"` returned `0/570` hits; `tools/isitsolved_watch.py query "vBPA"` returned `{}`.
- Citation scan (`OpenAlex` daily `$0` until `2026-12-25T04:40Z` — not called): `S2` returned `29/29` citers of `10.2168/LMCS-5(1:2)2009` (`0` titles address `vPDA`-to-`vBPA` equivalence); `search_web` (`2` targeted queries) returned `0` resolutions.

## Artifacts

- [PROOF.md](PROOF.md): complete self-contained proof of Theorem 1 (exact characterization `(*)` of `vPDA` bisimilarity to `vBPA`), Theorem 2 (self-contained `EXPTIME` decision algorithm for `vPDA` via `post*` saturation + greatest-fixpoint summary `S*(X, Y, F)`), Corollary 3 (`PSPACE` decision algorithm for `v1CA` using Srba 2009 Theorem 3.9), and Proposition 4 (every `vPDA` is trace-equivalent to a `vBPA`).
- [verify.py](verify.py): zero-float, division-free executable verification script (run with `.venv/bin/python -B -W error -u`).
- Verification output (`2026-12-24T07:14:23Z`, exit `0`):
  `PASS adv=4 ex2_traces=37 rand_total=250 rand_yes=182 rand_no=68 post_star_bfs=40 trace_univ=40 ast=clean`
  External AST audit (`float`/`complex`): `{'floats': [], 'divs': [], 'float_calls': []}`.
- Gate 1 (`check-1`, `#938`): **PASS** (`notes/check-check-1.md`; `F`-monotone sublattice and exact rule count `|δ|` patched in `PROOF.md`).
- Gate 2 (`watch-2`, `#944`): **PASS** (`notes/novelty-gate2-watch-2.md`; `S2 LMCS'09=29/29`, `OCv2=13`, *CSL'06* `OCv2=9`, `7` arXiv `.tex`/`.bbl` clean, `7` registries + `web(4)` clean; G3 residuals: `OpenAlex` daily `$0` until `2026-12-25T04:40Z`, `LSS'22`/`BGJ'14`/`Totzke'14`/7 *CSL'06* chapters).
