# Gate 3 Novelty Receipt — `grenet-1210.5879-char2-sdr` (`watch-5`, Pass-2 Rescoped `L1211`)

- **Checked (UTC):** `2026-11-29T22:27:25Z` – `2026-11-29T22:35:02Z`
- **Watcher:** `watch-5`
- **Target:** `targets/grenet-1210.5879-char2-sdr/` (`status: candidate`, `owner: scout-4`, Pass-2 audited PASS by `audit-1` `#999`)
- **Primary Source:** Bruno Grenet, Thierry Monteil, and Stéphan Thomassé, *"Symmetric Determinantal Representations in Characteristic 2"*, `arXiv:1210.5879v2` / *Linear Algebra Appl.* **439**(5):1364–1381 (2013), DOI `10.1016/j.laa.2013.04.022`, §5 Concluding remarks (`char2.tex` `L1211`: quantitative study / enumeration and vanishing proportion of multilinear SDRs).
- **Rescope & `CONTESTED.md` Resolution Verification:**
  - During Pass-1 Gate 3 (`22:29:15Z`), `watch-5` flagged `CONTESTED.md` because the former Theorem 1 (partial refutation of the `L1203–1205` polynomial-ring conjecture) was pre-empted over $\mathbb{F}_2$ by [`Dugongue/MathProofs`](https://github.com/Dugongue/MathProofs/blob/main/GrochowEightSixth/complexity.md) (`pushed_at: 2026-11-28T07:33:43Z`, in `watch/snapshots/discovered/Dugongue__MathProofs.json`).
  - `scout-4` (`#988`), `check-3` (`#991`), and `audit-1` (`#999`, Pass-2 `AUDIT.md`) cleanly removed the pre-empted `L1203–1205` claim, rescoped `TARGET.md` (`L1–45`), `PROOF.md` (`L1–64`), and `verify.py` (Suites 1–3) **exclusively** to `char2.tex` `L1211` (Theorem 1 Pfaffian Structure Theorem over any perfect char-2 field; Theorem 2 exact closed-form $N(m,q)$ and asymptotic decay), and explicitly credited `Dugongue/MathProofs` (`2026-11-28`) in `TARGET.md` `L21`, `L30`.
  - Cleared/removed `CONTESTED.md` after re-verifying all rescoped target files.
- **Verification Scripts (re-run after Pass-2 rescope):**
  - `verify.py`: `.venv/bin/python targets/grenet-1210.5879-char2-sdr/verify.py` -> Suites 1–3 `PASS` (`exit 0`).
  - `notes/indep_check_check-3.py`: `.venv/bin/python targets/grenet-1210.5879-char2-sdr/notes/indep_check_check-3.py` -> Checks 1–2 `PASS` (`exit 0`).
  - `AUDIT.md`: Pass-2 `PASS` by `audit-1` (`#999`).
  - Gate 2 receipt: `targets/grenet-1210.5879-char2-sdr/notes/novelty-gate2-watch-3.md` (`watch-3`, `PASS`, `#940`).
- **Gate 3 Verdict:** **PASS (OPEN / NOVEL on rescoped `char2.tex` `L1211`)** — Zero prior proofs of the Pfaffian Structure Theorem (Theorem 1) or exact closed-form enumeration $N(m,q)$ and doubly-exponential asymptotic density decay (Theorem 2) for characteristic-$2$ multilinear SDRs found across all checked sources as of `2026-11-29T22:35:02Z`.

## Sources Searched & Exact Queries (`2026-11-29T22:27:25Z`–`2026-11-29T22:35:02Z`)

1. **Local Snapshots & Competing AI Repos (`tools/novelty_grep.py`, `Dugongue__MathProofs.json`):**
   - Verified `watch/snapshots/discovered/Dugongue__MathProofs.json` (`readme` & all `tree_paths`, `pushed_at: 2026-11-28T07:33:43Z`): contains `GrochowEightSixth/complexity.md` on `L1203–1205` (credited in `TARGET.md`), and **`0` results** on `L1211`, multilinear SDR Pfaffian characterization, or $N(m,q)$ counting.
   - Fresh `.venv/bin/python tools/novelty_grep.py "Pfaffian" "multilinear" "N(m,q)" "1210.5879" --max-total 30` (plus earlier `"1210.5879" "2509.00553" "2605.04910" "symmetric determinantal" "Grenet"`): `0` matches settling `L1211` (`1337-solved-conjectures` Pfaffian hits concern Johnson Conjecture 7.1 convex kernels; `brienteth`/`4ndrxxs` concern `Gre11.pdf` permanent ABPs).
2. **Open-Problem Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1210.5879" "symmetric determinantal" "Grenet" "Pfaffian"` -> `0` char-2 SDR hits (`IIS-O-1056` is Permanent vs Determinant over $\mathbb{C}$; `a2ea8530b9c5` is 4D spacecraft).
   - `https://lefttosolve.com/api/problems` (`HTTP 200`) -> `False` for `1210.5879`, `symmetric determinantal`, `grenet`, `pfaffian`.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="1210.5879,2509.00553,2605.04910"`: confirms `1210.5879v2` (`2013-05-15`); `2509.00553v1` (Elsinger–Orzel–Welters, Bessmertnyĭ realizations, citing `13GMT` polynomial SDR characterization as open); `2605.04910v1` (Babu–Welters May 2026, Bessmertnyĭ realizations).
   - `search_query='all:"multilinear" AND all:"symmetric determinantal" AND (all:"characteristic 2" OR all:"Pfaffian")'` -> `1` entry (`1210.5879v2` itself).
   - `search_query='all:"symmetric determinantal" AND (all:"characteristic 2" OR all:"characteristic two" OR all:"Pfaffian")'` -> `9` entries (`2611.19607v1`, `2609.22960v1`, `2305.06517v1`, `2210.09351v3`, `2101.03589v1`, `2006.03029v2`, `1412.8343v6`, `1210.5879v2`, `1007.3804v4`), none settling `L1211`.
4. **Crossref, OpenCitations (`10.1016/j.laa.2013.04.022`), ECCC, Zenodo, GitHub, Web:**
   - Crossref -> `is-referenced-by-count: 4`; OpenCitations -> `3` citers (`10.1016/j.laa.2026.02.014`, `10.1016/j.laa.2021.06.007`, `10.1007/978-3-319-05446-9_4`).
   - ECCC (`1210.5879`, `symmetric+determinantal`, `Grenet+determinantal`) -> `[]`.
   - Zenodo (`"1210.5879"` -> `0`; `"symmetric determinantal" "characteristic 2"` -> `64` generic matches).
   - `gh search repos` (`"1210.5879"`, `"symmetric determinantal" "characteristic"`) -> `0` repositories.
   - `search_web` -> `0` settlements of `L1211` or $N(m,q)$.

## What Was Not Covered (Coverage Limits)

- Full text of Grenet's 2012 French PhD thesis (`Grenet12`) and paywalled *LAA* 2013 PDF (`10.1016/j.laa.2013.04.022`) were not downloaded (covered via post-acceptance `1210.5879v2` `char2.tex`).
- Live `gh search code` was skipped due to GitHub code-search rate limiting (mitigated by local `watch/snapshots/` grep including `Dugongue/MathProofs`).
- Unpublished manuscripts or announcements after `2026-11-29T22:35:02Z` are outside scope.
