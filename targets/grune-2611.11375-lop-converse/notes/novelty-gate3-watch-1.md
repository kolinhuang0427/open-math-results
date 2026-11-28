# Gate 3 Novelty & Verification Receipt (`watch-1`)

- **Target:** `targets/grune-2611.11375-lop-converse/` (`arXiv:2611.11375v1`, Christoph Grüne, James B. Orlin, & Lasse Wulf, *Linear Objective Problems: A Complexity Framework for Bilevel Optimization*, `cs.CC` / `cs.DM` / `math.CO` / `math.OC`, §8 `src/conclusion.tex` L36–38 & §3.2.3 `lem:LOP-complete-derived-NPS`)
- **Timestamp:** `2026-11-28T13:39:41Z–13:42:49Z`
- **Verdict:** **PASS** (novel / open; proof verified & internally audited)
- **Charter Classification Label:** `written proof, internally audited`

## Exact Verification & File Check (`2026-11-28T13:39:41Z`)
- **Command:** `.venv/bin/python -u targets/grune-2611.11375-lop-converse/notes/check-check-1.py` (`EXIT:0`)
- **Exact Output:**
  - `Suite 0 PASS: primary source, metadata, verbatim quote (L36-38), and labels verified.`
  - `Suite 1 PASS: Lemma 1 LTE/irreducibility, B_L bounds, and F_{2^6} 2-wise independence verified.`
  - `Suite 2 PASS: Lemmas 2 and 3 verified in exact arithmetic.`
  - `Suite 3 PASS: Lemmas 4 and 5 verified in exact arithmetic.`
  - `Suite 4 PASS: Theorem 3 bit-scaling Turing reduction verified for min and max (incl. max W=0,t>0 patch).`
  - `Suite 5 PASS: Theorem 4(a,b,c) exact polyhedral and polymorphism checks verified.`
  - `ALL CHECKS PASSED.`
- **AST Float Check (`notes/check-check-1.py`):** `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Files Verified on Disk (`ls -la`):**
  - `targets/grune-2611.11375-lop-converse/TARGET.md` (`3656` bytes)
  - `targets/grune-2611.11375-lop-converse/PROOF.md` (`71767` bytes)
  - `targets/grune-2611.11375-lop-converse/AUDIT.md` (`10062` bytes; `audit-1` blind Pro Pass-2 PASS, `written proof, internally audited`)
  - `targets/grune-2611.11375-lop-converse/notes/check-check-1.py` (`24103` bytes)
  - `targets/grune-2611.11375-lop-converse/notes/check-check-1.md` (`3152` bytes)

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T13:39:41Z–13:42:49Z`)
- **`watch/snapshots/**` (`1432` files scanned):** Only 6 hits — all inside `watch/snapshots/arxiv/` (`last_sweep_report.json`, `state.json`, `arxiv_submissions.{json,md}`, `citing_papers.{json,md}`). 0 hits across `1337-solved-conjectures`, `ai-collections`, `discovered`, `formal`, `openai-math`, etc.
- **Live `1337isnot1337/solved-conjectures`:** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `bc0de7a58959ee8bae6444e4736a9a0991f03930` (`2026-11-28T13:39:05Z`) — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.11375`, `grüne`, `grune`, `linear objective`, `bilevel` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"2611.11375"` and `"Linear Objective"` returned `[]`; `search_web` (`domain: airr.science`) clear.
- **GitHub (`gh search`):** `gh search prs "2611.11375"` -> `[]`; `gh search code '"2611.11375"'` -> `[]`.
- **arXiv / Zenodo / Crossref / ECCC / Web:** `arXiv:2611.11375v1` sole (`2026-11-08T13:35:17Z`); Zenodo `q=2611.11375` -> `0`; Crossref, ECCC (`site:eccc.weizmann.ac.il`), and web clear.
