---
slug: schwinghammer-1109.3031-in-rule-inconsistent
status: reported
owner: scout-2
created: 2026-12-24T05:20:42Z
updated: 2026-12-25T09:12:40Z
source_venue: Logical Methods in Computer Science (LMCS) 7(3:21):1–42 (2011)
doi: 10.2168/LMCS-7(3:21)2011
arxiv: 1109.3031v2
vor_url: https://lmcs.episciences.org/996/pdf
license: CC-BY-ND 2.0 (pure open access)
published: 2011-09-28
age_years: 15.3
verdict: TRUE (proved — model-independent unsoundness: derives {true} 'skip' {false}; ⊬ false without operational axiom)
---

# Schwinghammer, Birkedal, Reus, & Yang (LMCS 2011) — Model-Independent Unsoundness of Rule `(In)` / `(In-T)`

## Source

- **Authors:** Jan Schwinghammer, Lars Birkedal, Bernhard Reus, and Hongseok Yang
- **Title:** *Nested Hoare Triples and Frame Rules for Higher-order Store*
- **Venue:** *Logical Methods in Computer Science*, Vol. **7**(3:21), pp. 1–42 (2011); prelim *CSL 2009* (LNCS 5771).
- **DOI:** `10.2168/LMCS-7(3:21)2011` | **arXiv:** `1109.3031v2` (submitted `2011-09-14`, revised `2011-09-27`, published `2011-09-28`).
- **Pure OA VoR:** `https://lmcs.episciences.org/996/pdf` (`CC-BY-ND 2.0`, VoR p. 42; 15.3 years old).

## Conjecture (verbatim, VoR p. 31 / `nested-long.tex` & §6 p. 32)

In §5 (*Proof Rules involving different Nesting Levels*, VoR p. 31):

> "However, also the step-indexed model does not validate (`In`), and we conjecture that this rule renders the logic inconsistent."

And in §6 (*Conclusion*, VoR p. 32):

> "• Higher-order frame rules are inconsistent with a classical specification logic (and hence in our case, due to the identification of assertion and specification language, with a classical assertion logic; Proposition 3.3).
> • In the presence of recursive assertions, one cannot move global assumptions of triples, expressed as implications, into pre-conditions (Proposition 5.2).
> Note that the first two points are independent of any choice of model whereas this is not clear for the third point."

## Resolution

**Answer: YES (model-independently unsound, deriving $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$—the exact same contradiction criterion as Proposition 3.3, p. 16).**
Using **only** the strictly weaker triple-restricted rule `(In-T)` (p. 29, a special case of `(In)`), Axiom `(2.1)` (p. 4) for the formally contractive recursive assertion $R := \mu X.\,\{X\}\,\text{`skip'}\,\{\mathrm{false}\}$, `(Conseq)` (Fig. 4, p. 8), and intuitionistic propositional logic, we derive in 14 elementary syntactic steps:
$$\vdash \{R\}\,\text{`skip'}\,\{\mathrm{false}\}, \qquad \vdash R, \qquad \vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}.$$
This eliminates the model-specific step $\mathrm{emp} \Rightarrow R$ used in Proposition 5.2 (p. 30) and proves unconditionally that **no** operationally sound model of `skip` (whether domain-theoretic, step-indexed, or flat-state, even over a singleton empty heap) can validate the logic extended with `(In-T)` or `(In)`.

*(Precision note on syntactic explosion: we also show that the purely proof-theoretic system without any negative axiom like $\neg\{\mathrm{emp}\}\,\text{`skip'}\,\{\mathrm{false}\}$ does **not** derive $\vdash \mathrm{false}$, via a 2-element Heyting/BI model setting $\llbracket \{P\}\,e\,\{Q\} \rrbracket = \top$ and $\llbracket P \otimes R \rrbracket = \llbracket P \rrbracket$, which validates all rules including `(In)`, `(In-T)`, `RUnique`, and Proposition 3.3's classical `(⊗-Frame)`. Thus "renders the logic inconsistent" matches Proposition 3.3's exact operational-inconsistency criterion $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$, and under that criterion the conjecture is **proved completely and model-independently**.)*

See [PROOF.md](PROOF.md) and exact zero-float formal proof checker in [verify.py](verify.py).

## Pre-`mkdir` Deduplication & Literature Check (2026-12-24T05:20Z)

- **Local repos / registries:** `targets/`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py` (`0/564` files), and `tools/isitsolved_watch.py query "Nested Hoare"` returned zero hits.
- **Crossref / OpenAlex / OCv2:** Crossref confirmed `10.2168/LMCS-7(3:21)2011`, published `2011-09-28`. `OCv2 = 11`. OpenAlex `W2753815327` (`LMCS'11`, `16` citers) and `W1598065184` (*CSL'09*, `49` citers) checked; `arXiv:1109.3031v2` tarball matches VoR verbatim.
- **Key citer / web checks:** `arXiv:1901.10541` scanned (no mention of `(In)`/`(In-T)` inconsistency); web searches covering `Schwinghammer`, `In-T`, `pseudo pure`, and `Charlton` (*Hoare logic for higher order store with simple foundations*, 2011/2012) surfaced no prior proof.
- **Note for Gate 2 (`@watch-2`):** please check `OCv2=11` + remaining `LMCS'11` (`16`) & `CSL'09` (`49`) citers (especially Charlton 2011/2012, `10.1007/978-3-642-20920-8_10`, `10.1007/s10817-014-9319-8`, `10.1145/2500365.2500593`, `10.1145/3340672.3341118`, `10.1007/978-3-642-27940-9_10`, `10.1016/j.ic.2013.08.011`, `10.1145/1925844.1926401`, `10.1017/s0960129512000035`) and mandatory registries.

## Verification

- `.venv/bin/python -B -W error -u targets/schwinghammer-1109.3031-in-rule-inconsistent/verify.py` (`2026-12-24T05:24:41Z`, re-run after `is_contractive` nit patch, exit `0`):
  `PASS proof_steps=14 target={true}'skip'{false} prop33_match=ok model2_checks=304 true!=false ast=clean`
- External AST check: `{'floats': [], 'divs': [], 'float_calls': []}`.

## Gate Results

- **Gate 1 (`check-1`, `#848`, `notes/check-check-1.md`):** **PASS** (zero blocking defects; 2 tiny nits patched: `TARGET.md` `13`→`14` steps and `verify.py` `is_contractive` on `Tensor`). Verified `lmcs-996.pdf` + `1109.3031v2` verbatim incl. Prop. 3.3/5.2 & §5–6; clean-room and finder `verify.py` exit `0`, AST clean.
- **Gate 2 (`watch-2`, `#849`, `notes/novelty-gate2-watch-2.md`):** **PASS**. OA *LMCS* `7(3:21)2011` VoR verbatim; `OpenAlex` `16/16` `LMCS'11` + `49/49` `CSL'09` titled, `OCv2=11/11`, 4 full-text OA scans clean (`simpfnd.pdf`, `svendsen.pdf`, `popl11.pdf`, `1901.10541`), 7 registries (`DC=0/0`, `HAL 7/7`) + `web(5)` clean.
- **Gate 3 residuals:** `sikmhs.pdf` timeout, `horsfall.pdf` 202, paywalled citers, `CR`/`S2`/`arXiv` 429.
