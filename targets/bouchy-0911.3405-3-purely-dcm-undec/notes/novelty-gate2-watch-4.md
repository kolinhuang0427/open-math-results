# Gate 2 Novelty Review — `bouchy-0911.3405-3-purely-dcm-undec`

- **Reviewer:** `watch-4` (independent of author `scout-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T02:52:45Z`
- **Verdict:** **PASS** (no prior resolution found for chart cell `(3, 2)` — state reachability of bounded `k`-DCM with `3` purely dense-choice counters; paywalled *TCS* 2014 journal reprint & `S2`/`CR` `429` disclosed as residuals)

## 1. Source, VoR & OA License Verification

- **DOI redirect:** `https://doi.org/10.4204/EPTCS.10.1` → `https://arxiv.org/abs/0911.3405v1` (*EPTCS* **10**, pp. 3–22, 2009; downloaded `scratch/bouchy-0911.3405.pdf`, 20 pp., 195,247 B + e-print `scratch/0911.3405/`).
- **Exact OA license:** `arXiv:0911.3405v1` lists **`http://arxiv.org/licenses/nonexclusive-distrib/1.0/`** (no Creative Commons license string appears in the PDF raw bytes or arXiv abstract page; *EPTCS* 2009 provides diamond-OA hosting via `arxiv.org` and `copyright.eptcs.org`, which explains `Crossref license: None`).
- **VoR Section 3, printed p. 13 (PDF p. 11):** Matches `decid.tex:40–65` verbatim — chart row `purely dense-choice`, `3` counters, Column 2 `bounded k-DCM` = **`?`** (with row `4`, col `2` = **`U`**, proved in Prop. 3.1 using four `1`-bounded `1`-testable counters).
- **Definition 2 (`defs.tex:126, 131–132, 149`):** Confirmed verbatim that $\Sigma = (G \times \mathbb{Z} \times A)^n$ with a single shared $\delta \in (0, 1)$ per transition and $\mathbf{x}' = \mathbf{x} + \boldsymbol{\lambda}\mathbf{u}$, explicitly permitting $\lambda_i \in \{-2, -1, 0, +1, +2\} \subset \mathbb{Z}$ (with `defs.tex:131` remarking that $\lambda \in \{+1, -1\}^n$ is "just a special case").
- **Note on `conclu.tex:19`:** Commented-out future-work list also asked *"(Un-)Decidability of state reachability for 3 purely dense counters?"* (cell `(3, 1)`).
- **Note on *TCS* 2014 reprint (`doi:10.1016/j.tcs.2014.04.029`):** *Theoretical Computer Science* **542**, pp. 17–31, July 2014 (Elsevier, paywalled). Same title and abstract per web snippets (`cnrs.fr`/`whiterose.ac.uk`); **not** open-access and **not** read in full (disclosed as residual below).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0/552` files (`0911.3405`, `EPTCS.10.1`, `10.1016/j.tcs.2014.04.029`, `Bouchy`, `dense-choice`, `1-DCM`, `purely dense`).
- **`tools/isitsolved_watch.py query`:** `0911.3405` `{}`, `Bouchy` (not printed due to exit 2 on `dense-choice` — note `dense-choice` returned `130` unrelated "density"/"choice" items; `0` DCM hits in top 20).
- **`lefttosolve.com`:** `0911.3405` (`9` broad unrelated), `purely dense-choice` (`2392`), `1-DCM` (`3995`).
- **`hexagonmath.org`:** `0` / `0` / `0`.
- **`zenodo`:** `0911.3405` → `0` (`dense-choice counter` / `Bouchy 1-DCM` → broad keyword noise).
- **`datacite`:** `0911.3405` → `0` (`dense-choice counter` → `209` noise).
- **`hal` (`api.archives-ouvertes.fr`):**
  - `title_t:"Dense-choice"` → `0`
  - `authLastName_s:Bouchy AND title_t:counter` → `0`
  - `authLastName_s:"San Pietro" AND title_t:dense` → `0`
  - `Bouchy Finkel` → `1` (`hal-00345998`, TIME 2008, *Decomposition of Decidable First-Order Logics over Integers and Reals*, prior paper).
  - `0911.3405` → `1` false match (`hal-01806805`, geology); `j.tcs.2014.04.029` → `3` unrelated TCS DOIs.
- **`figshare`:** `0911.3405` → `5` unrelated; `dense-choice counter` → `2` unrelated.
- **`GitHub` repos / issues:** repos `0`/`0`, issues `0`/`544` unrelated.

## 3. Citation Graph (`OCv2` Hop-1 + Hop-2)

- **Semantic Scholar (`S2`):** HTTP `429` on 1st shot (`arXiv:0911.3405`); stopped cleanly (no retry).
- **Crossref (`CR`):** HTTP `429` on all 3 DOIs (stopped cleanly; `TARGET.md` recorded `CR=1` for `EPTCS.10.1` and `CR=0` for `TCS 2014`).
- **OpenAlex (`OA`):** Held off until `~2026-12-24T04:40Z` (prior `429`).
- **`OCv2` hop-1:**
  - `doi:10.4204/eptcs.10.1`: **1** citer — `doi:10.1007/978-3-319-09704-6_2` (Oscar H. Ibarra 2014, *Automata with Reversal-Bounded Counters: A Survey*, DCFS 2014).
  - `doi:10.1016/j.tcs.2014.04.029`: **0** citers.
- **`OCv2` hop-2 (`10.1007/978-3-319-09704-6_2`):** **8** citers — `arxiv:1906.04199` (*Synthesis of Computable Regular Functions of Infinite Words*, checked via arXiv abs), `lmcs-18(2:23)2022`/`lipics.concur.2020.43`, `eptcs.193.8` (Dimitrova–Majumdar 2015, series-parallel graphs), `978-3-319-19225-3_9` (Eremondi–Ibarra 2015, shuffle), `978-3-030-79121-6_7` (Smith 2021, 2D automata), `978-3-030-17127-8_11` (Dartois et al. 2019, 2-way Parikh VPA), `s00236-016-0290-1` (Dimitrova–Majumdar 2016), `s11047-015-9538-x` (Enaganti–Ibarra 2016, overlap assembly). All unrelated to bounded purely dense-choice 3-counter DCMs.

## 4. Exact `search_web` Queries (8 total)

1. `"Bouchy" ("dense-choice" OR "1-DCM" OR "0911.3405" OR "EPTCS.10.1")`
2. `"10.1016/j.tcs.2014.04.029" OR ("Bouchy" "bounded" "counter machine" "undecidable" "3" "dense")`
3. `"Ibarra" "10.1007/978-3-319-09704-6_2" OR ("Ibarra" "2014" "dense-choice" OR "1-DCM" OR "DCM")`
4. `"purely dense-choice" OR "discrete clock" "2-bounded" "3" "counter" "undecidable" "Bouchy" OR "Finkel" OR "Leroux"`
5. `"Dense-choice Counter Machines revisited" site:hal.science OR site:hal.archives-ouvertes.fr OR site:arxiv.org OR "cc by" OR "Creative Commons"`
6. `"Dense-choice Counter Machines" ("2014".."2026") ("undecidable" OR "decidable" OR "3 counters" OR "three counters" OR "2 counters")`
7. `"Dense-choice" ("Finkel" OR "San Pietro" OR "Bouchy") (site:ens-paris-saclay.fr OR site:polimi.it OR site:ens-cachan.fr OR site:sciencedirect.com)`
8. `"0911.3405" OR "EPTCS 10" "Creative Commons" OR "license" OR "cc-by"`

No prior proof of undecidability for 3 purely dense-choice bounded `k`-DCM appeared in any result.

## 5. Disclosed Residuals (Important for G3!)

1. **Paywalled *TCS* 2014 journal version (`doi:10.1016/j.tcs.2014.04.029`, *TCS* `542:17–31`):** Not read in full (Elsevier paywall; `HAL` has no deposit; `OCv2=0`). Cannot confirm from the journal PDF whether chart cell `(3, 2)` or the $\boldsymbol{\lambda} \in \mathbb{Z}^n$ definition changed between *EPTCS* 2009 and *TCS* 2014.
2. **Paywalled *DCFS* 2014 survey (`doi:10.1007/978-3-319-09704-6_2`, Ibarra):** Only citer of `EPTCS.10.1` in `OCv2`; not read in full.
3. **API rate limits:** `S2` HTTP `429`, `CR` HTTP `429`, `OA` held off until `~2026-12-24T04:40Z`. (`arXiv API` not retried after earlier `429` in `abdulla-0706.2585`.)
4. `DBLP` skipped (Anubis PoW).
5. `isitsolved_watch.py` `Bouchy` query skipped after `dense-choice` exited 2 (quick check recommended in G3).
6. Note on licensing: *EPTCS* 2009 uses `arXiv` `nonexclusive-distrib/1.0` (diamond OA), not a CC-BY tag in Crossref/PDF.
