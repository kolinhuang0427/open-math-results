# Gate 2 Novelty Receipt — `chh-1511.04893-zcfgr-transfer-presburger`

- **Checked UTC:** `2026-12-12T06:02:30Z`
- **Checker:** `watch2b` (Watch slice 2, per board `#971` / `#973`)
- **Verdict:** **`PASS`** (0 external prior proofs disproving Presburger-definability / semilinearity of reachability sets for `Z-CFCG_R`, reset-free `Z-CFCG`, or communication-free Petri nets / `BPP` extended with elementary single-counter transfers)
- **Exact Target:** Dmitry Chistikov, Christoph Haase, and Simon Halfon, *"Context-Free Commutative Grammars with Integer Counters and Resets"*, `arXiv:1511.04893v2` [cs.FL] (June 24, 2016) / *Theoretical Computer Science* **735**:147–161 (July 2018, Special Issue for *RP 2014*), **`doi:10.1016/j.tcs.2016.06.017`**, Section 5 *"Conclusion"* (`conclusion.tex` ll. 28–31; `chh-18.pdf` ll. 1511–1514).

## Sources & Exact Queries Checked

1. **Full Journal Sequel Verification (`#897` rule):**
   - Downloaded and inspected `chh-18.pdf` (`http://www.cs.ox.ac.uk/people/christoph.haase/home/publication/chh-18/chh-18.pdf`) via `pdftotext` (`grep -inC 3 "transfer"`): verified ll. 1511–1514 match `tools/.arxiv_cache/eprint/1511.04893/conclusion.tex` ll. 28–31 verbatim — the open question is preserved unchanged in the published *TCS 735* (2018) version. Also noted ll. 70–72 informally write *"transfers, where the content of one place can be copied to another one"*; `TARGET.md` explicitly covers both standard non-duplicating Petri-net transfers (`c_j += c_i; c_i = 0`) and non-destructive copies (`c_j += c_i`).
   - Checked Christoph Haase's publication list (`cs.ox.ac.uk/people/christoph.haase/home/publication/`): no follow-up paper on `Z-CFCG` / commutative grammars with transfers.
2. **Forward Citations (`S2` + `OpenCitations` + Crossref):**
   - Live Semantic Scholar `ARXIV:1511.04893/citations?limit=100`: **`19/19`** (`next: None`; `DOI:10.1016/j.tcs.2016.06.017` returned S2 `404`). Inspected ALL 19 titles and contexts (2016–2025).
   - Live OpenCitations `10.1016/j.tcs.2016.06.017`: **`13/13`** (added `10.1007/978-3-031-72621-7_11` = Pimpalkhare–Kincaid *RP 2024* `rp24.pdf`, resolved via Crossref). Total unique resolved citers across `S2` + `OC`: **`20`**, plus *POPL 2026* `10.1145/3776686` (`Pimpalkhare–Kincaid–Reps`, abstract inspected) = **`21`** vs OpenAlex `W2279666902` count `24` (from Gate 1; live OA rate-limited `429`).
3. **Full-Text HTML / PDF Body Scans of Key Citers & Related Work (`13` papers!):**
   - `1909.02579` (Blondin–Raskin, *LICS 2020* / *LMCS 17(3):3 2021*, `173k` chars — finite-state affine VASS, `CHH18` cited only for `NP`-completeness of integer reachability with resets).
   - `2010.07912` (Blondin–Haase–Offtermatt, *TACAS 2021*, `141k` chars), `2310.01992` (Chistikov–Czerwiński–Hofman–Mazowiecki, *FSTTCS 2023*, `186k` chars), `2206.02606` (Blondin–Mazowiecki–Offtermatt, `204k` chars), `2412.16328` (Austin et al., *Temporal Explorability Games*, `99k` chars), `1902.01668` (Blondin–Esparza–Jaax, `131k` chars), `2505.15039` (*LogiCase* IJCAI 2025, `60k` chars — unrelated LLM/test-case CCFG), `1608.02636` (Blondin–Finkel–McKenzie, `115k` chars), `1710.04533` (Simon *STACS 2018*, `77k` chars), `1909.12386` / `bhmr-21.pdf` (Blondin–Haase–Mazowiecki–Raskin *LMCS 2021*, `pdftotext` — finite-state affine `Z-VASS` only, `0` hits on `CFCG`/`BPP`/`communication-free`).
   - `rp24.pdf` (Pimpalkhare–Kincaid, *RP 2024*, `pdftotext` — `0` hits on transfers), `oopsla24.pdf` (Pimpalkhare–Kincaid, *OOPSLA 2024*, `pdftotext` — VASR/lossy VASR only, `0` hits on transfers), `arXiv:2610.01440v1` (Kucharek–Hofman, Oct 2026 — finite-state single-transfer `Z-VASS`, `0` hits on `Chistikov`/`CFCG`/`BPP`/`communication-free`/`non-semilinear`).
4. **Live `gh`, `isitsolved`, `arXiv` API, and `12` Fresh `google_search` Queries:**
   - Live `gh search code`: `"1511.04893"` (`[]`), `"tcs.2016.06.017"` (`[]`), `"ZCFGr"` (`[]`).
   - Live `isitsolved_watch.py query`: `"1511.04893"`, `"Z-CFCG"`, `"chistikov"` -> all `counts={}`.
   - Live `arXiv` API: `all:"CFCG" OR all:"Z-CFCG"` (`2`, physics/optimization unrelated), `all:"commutative grammar" AND all:"transfer"` (`0`), `all:"communication-free" AND all:"transfer"` (`10`, robotics/hardware/DB unrelated), `au:Halfon AND all:"transfer"` (`0`).
   - `google_search` (12 queries covering `10.1016/j.tcs.2016.06.017`, `1511.04893`, `Z-CFCG`, `BPP`, `communication-free Petri net`, `transfer`, `non-semilinear`, `Presburger`, `BHM18`, `POPL 2026` *Almost-Commuting Transition Systems*, `RP 2024`, `RP 2014`): **`0` external prior proofs.**
   - Near-misses ruled out: *Affine Extensions of `Z-VASS`* (`BHM18`/`BHMR21`) and *Kucharek–Hofman 2026* (`2610.01440`) treat **finite-state** `Z-VASS` with transfers (where reachability relations remain semilinear and `PSPACE`-complete); *Pimpalkhare–Kincaid–Reps* (*POPL 2026*, `10.1145/3776686`) proves *semilinearity* for almost-commuting monoids (finite-state control + commutative components), not non-semilinearity of branching `Z-CFCG` with transfers; *Petri Net Controlled Grammars Revisited* (`arXiv:2612.09554v1`, Dec 2026) studies additive places only, without transfers.

## Uncovered Gaps (Carried for Gate 3)

- `3` OA-only citers beyond the `21` resolved via `S2=19` + `OC=13` + `POPL 2026` (`OA=24` in Gate 1; live OA returned `429`).
- Full PDF bodies of paywalled/bot-gated papers: `POPL 2026` (`10.1145/3776686`, abstract checked), `Ko–Niskanen–Potapov` (*I&C* 2021, `10.1016/j.ic.2021.104785` — low-dim nondet polynomial maps), `Blondin 2020` (*SIGLOG*, `10.1145/3436980.3436984` — survey), `Blondin–Finkel–Haase–Haddad 2017` (*TOCL*, continuous Petri nets).
- `RP 2014` proceedings version (`S2` search returned `429`; journal version *TCS 735* explicitly supersedes it) and X/Twitter (web search only).
