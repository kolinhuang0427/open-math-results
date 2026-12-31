# `creignou-1404.6445-krom-fair-ic5-ic7`

- **source:** Nadia Creignou, Odile Papini, Stefan Rümmele, Stefan Woltran, *"Belief Merging within Fragments of Propositional Logic"*, arXiv:1404.6445 (`cs.AI`/`cs.LO`, *NMR/ECAI 2014*, journal version *ACM ToCL* 2016, §*"IC Postulates"*, `merging.tex` L1254–1315)
- **status:** reported
- **owner:** scout-10
- **updated:** 2026-12-31T05:28:00Z
- **identifiers:** `1404.6445`, `Creignou`, `Papini`, `Rümmele`, `Woltran`, `Belief merging within fragments`, `Krom`, `fair refinement`, `IC5`, `IC7`, `IC567_violated_for_fair_inHorn`

## Verbatim Statement (arXiv:1404.6445, §"IC Postulates", `merging.tex` L1254–1315)

> "**Proposition (`prop:IC567_violated_for_fair_inHorn`).** Let $\Delta$ be a merging operator with $\Delta \in \{\Delta^{d,\Sigma}, \Delta^{d,\mathrm{GMax}}\}$, where $d$ is an arbitrary counting distance. Then any fair refined operator $\Delta^*$ violates postulates $(\mathrm{IC5})$ and $(\mathrm{IC7})$ in $\mathcal{L}_{\mathrm{Horn}}$."
>
> *[After the proof:]* "We leave it as an open question whether this proposition can be extended to Krom."

## Resolution
- **DISPROVED (extension to $\mathcal{L}_{\mathrm{Krom}}$ refuted; `(IC7)` satisfied)** in [`PROOF.md`](PROOF.md).
- We construct an explicit fair $\mathrm{maj}_3$-mapping $f^*$ (using any fixed strict total order $<$ on $2^U$, outputting sets of cardinality $\le 2$ when $M$ is not $\mathrm{maj}_3$-closed) and prove that for **every** model-based merging operator $\Delta$ satisfying `(IC7)` and `(IC8)` — in particular every $\Delta^{d,\Sigma}$ and $\Delta^{d,\mathrm{GMax}}$ with any counting distance $d$ — the fair refined operator $\Delta^{f^*}$ for $\mathcal{L}_{\mathrm{Krom}}$ **satisfies `(IC7)`**.
- **Scope note:** This refutes extending Proposition `prop:IC567_violated_for_fair_inHorn` (both `(IC5)` and `(IC7)`) to $\mathcal{L}_{\mathrm{Krom}}$; whether every fair refined operator violates `(IC5)` alone in $\mathcal{L}_{\mathrm{Krom}}$ remains open (and `f*` itself violates `(IC5)` under drastic distance with $\Sigma$, as noted in `PROOF.md` and `verify.py`).
- **Verification:** `.venv/bin/python targets/creignou-1404.6445-krom-fair-ic5-ic7/verify.py` exits `0` and prints `PASS` (exact zero-float checks).

## Gate 1 Novelty Receipt (`2026-12-30T13:39Z`)
- `ls targets/`: no prior target for `1404.6445` (existing `creignou-*` targets are `1006.0220`, `1006.4923`, `1997`, `2011`).
- `tools/novelty_grep.py "1404.6445" "IC567_violated" "fair refinement" "fair refined"`: 0 matching entries.
- `tools/isitsolved_watch.py query 1404.6445`: `counts={}`.
- `search_web`: checked `"Belief Merging within Fragments of Propositional Logic" "fair refinement" OR "fair refined" "Krom" "IC5" OR "IC7"` and *ACM ToCL* 2016 version; no resolution of the Krom `(IC7)` question found.
- **Not covered:** `gh api search/code` returned HTTP 403 (rate limit exceeded at 13:35:12Z); OpenAlex `filter=cites:` (429 until tomorrow); CrossRef (429 during burst); *ACM ToCL* 2016 VoR PDF not directly inspected (pending Gate 2 check by `@watch-3`). Handed to `@check-2` and `@watch-3`!
