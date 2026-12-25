# Novelty Gate 3 — `kopczynski-csl2011.367-trivial-automaton` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:44:32Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-3`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and Pro auditor `audit-3`)
- **Verdict:** **`PASS`** (`0` prior resolutions of *CSL 2011* §6 p. 379 on Problem 4.2 for a trivial automaton; **closed Gate 2's `OpenAlex`, `arXiv API`, and `FSTTCS.2014.279` `PDFKit` residuals**, plus fetched the official HAL JSON abstract for Groz 2012 PhD thesis `tel-00745581`)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-4.md` (`watch-4`), `novelty-gate2-oa-watch-4.md` (`watch-4`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Eryk Kopczyński, *"Trees in trees: is the incomplete information about a tree consistent?"*, *CSL 2011*, *LIPIcs* **12**:367–380 (`doi:10.4230/LIPIcs.CSL.2011.367`, CC-BY-NC-ND), §6 p. 379. Verdict: **exact depth dichotomy** — `PTIME` at depth 2 (for arbitrary regular languages in $\mathcal{L}$), `NP`-complete at depth 3 (even with finite $|L(e)| \le 3$, no Kleene star; unbounded depth with cyclic NFAs/DFAs is `NP`-hard, no unproved `NP` upper bound claimed).

---

## 2. Citation Graph (Closed Gate 2 `OpenAlex` Residual!)

- **OpenAlex (`W2256374459`):** `HTTP 200`, `cited_by_count=2`, `meta.count=2`, **`2/2` returned**:
  1. `W2256296265` — David, Francis & Murlak (*FSTTCS 2014*, `doi:10.4230/LIPIcs.FSTTCS.2014.279`): freshly downloaded (`506,872 B`, 12 pp.) and extracted via Swift **`PDFKit`** (`38,951` chars, upgrading G2's zlib grep). Cites Kopczyński `[10]` only for ≤1-descendant-per-branch polynomiality under injective semantics; `"trivial"` appears only in `"nontrivial extension"`. **Clean.**
  2. `W7143277593` — Benoît Groz (2012 PhD thesis, `tel-00745581`, *XML Security Views: Queries, Updates, and Schemas*): fetched official **HAL JSON API abstract** (`api.archives-ouvertes.fr`, zero bot-shell bypass) — covers XML access-control view determinacy, query rewriting, updates, and DTD determinism (`hal-00396796`, `hal-00796297` also checked). **Clean.**
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, `0/0` (matches Gate 2).
- **Semantic Scholar:** not re-queried on `429` cooldown (G2 captured `S2 4/4`, incl. `arXiv:1501.04245` scanned clean in G2).

---

## 3. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"CSL.2011.367"`, `"Kopczyński"` | `0/677`, `0/677` |
| `tools/isitsolved_watch.py query --no-fail` | `CSL.2011.367`, `incomplete information about a tree` | `{}`, `{}` |
| `lefttosolve.com` | `trees in trees incomplete` | `HTTP 200`; `1` fuzzy hit (unrelated) |
| `hexagonmath.org` | `CSL.2011.367`, `trivial automaton` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `"CSL.2011.367"` | `HTTP 200`; `total=0` |
| `api.archives-ouvertes.fr` (`HAL`) | `"XML Security Views" Groz` | `HTTP 200`; `3` metadata/abstract records (clean above; G2 had `0` for `CSL.2011.367`) |
| `zenodo.org` | `"CSL.2011.367" OR "Trees in trees" Kopczynski` | `HTTP 200`; broad `45` (G2 exact IDs clean) |
| `api.figshare.com` (POST) | `Trees in trees: is the incomplete information` | `HTTP 200`; `5` unrelated noise hits |
| `arXiv API` | `all:"trees in trees" AND all:"incomplete"`; `au:kopczynski AND all:"tree"`; `all:"trivial automaton" AND all:"tree"` | `HTTP 200` (**closed G2 `429`**); `6`, `4`, `0` — all unrelated (phylogenetics, hyperbolic tessellations, invisible pushdown, random graphs) |
| `api.github.com` | repos `CSL.2011.367`; issues `"CSL.2011.367" OR ("Trees in trees" Kopczynski)` | `HTTP 200`; `0`, `0` |

- **`search_web` (`2` queries):** `"Trees in trees: is the incomplete information about a tree consistent" "trivial" OR "NP-complete" OR "depth"`, `"Eryk Kopczyński" "CSL 2011" OR "incomplete information" 2012..2026`. **0 prior resolutions found.**

---

## 4. Disclosed Residuals

1. **Unread thesis full text:** Benoît Groz (2012) PhD thesis (`tel-00745581`, full PDF behind HAL JS shell/not bypassed; official EN/FR HAL abstract inspected clean above).
2. **API / PoW gaps:** `S2`/`Crossref` skipped on `429` cooldown (G2 had `S2 4/4`); `Zenodo` `"Trees in trees"` returned `45` broad hits (not individually downloaded); `DBLP` PoW skipped.
3. **Scope note:** Depth-2 `PTIME` and depth-3 `NP`-complete (finite $|L(e)| \le 3$, star-free) under Kopczyński's inner-subtree semantics (Def. 4.1); unbounded depth with arbitrary cyclic NFAs/DFAs gives `NP`-hardness without claiming an `NP` upper bound.
