# Gate 3 Final Novelty Receipt — `crs-0802.1360-codegradable`

- **Checked UTC:** `2026-12-12T04:26:15Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior resolutions of Cubitt–Ruskai–Smith's 3 co-degradable quantum channel questions across all checked sources)
- **Exact Statement:** Toby S. Cubitt, Mary Beth Ruskai & Graeme Smith, *The structure of degradable quantum channels*, *J. Math. Phys.* **49**(10):102104 (Oct 2008, `doi:10.1063/1.2953685`) / `arXiv:0802.1360v2` §2.3 p. 8: Lemma 1 (Stinespring intertwining & automatic symmetry), Theorem 1 (Q1 = `YES`: `(2,2,2)` minimal Choi rank `(2,2)<4` and `(4,4,4)` strictly neither degradable nor anti-degradable), Theorem 2 (Q2 sharp dichotomy at $d_F = 2d$), Corollary 3 (Q3: optimal dimensions with Pass-2 B1 exactness).

## Sources & Exact Queries

1. **Citation Counts & Closed `1407.3942` Gap:**
   - `10.1063/1.2953685`: `CR=109`, `OC=113`, `OA=161` (reusing Gate 2's exhaustive `S2=158/158` title scan + `11` full HTML/PDF scans including `2008.02461` *Quantum 2022*).
   - **`arXiv:1407.3942` (OA metadata):** *Conjugate degradable channels: A new class of quantum channels with a tractable quantum capacity formula* (2014 — orthogonal conjugate-degradability, not co-degradability).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 458 files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `"0802.1360" "2953685" "codegradable" "co-degradable" "Cubitt" "Ruskai"` -> `2` unrelated lines (`HiaiRuskaiRiemannianContraction`). **0 collisions.**
   - `isitsolved`: `"0802.1360"`, `"codegradable"`, `"Cubitt Ruskai"` -> `{}`; `"co-degradable"` -> unrelated (`IIS-O-1390`, `IIS-C-0775`).
   - `ECCC 2026`: `0` hits.
   - `arXiv` live API: `all:"co-degradable" OR all:"codegradable"` -> `2` unrelated LLM papers (`2606.21090v1`, `2508.10059v2`).
3. **Web Search (`google_search`, 2 queries):**
   - Covers `co-degradable`/`codegradable` quantum channels (`Cubitt`/`Ruskai`/`Smith`) and `Smaczyński–Roga–Życzkowski 2016` (self-complementary channels — orthogonal; also `2408.05733v5`, `2102.11168v1`, `10.1103/14j4-6tfc`, `10.1103/s124-z299`). **0 prior resolutions.**

## Uncovered Gaps

- `gh search code '"co-degradable"'` returned HTTP `429` (`retry after ~291s`, cleared in Gate 2 `#727`).
- `S2 CorpusId:125627552` (*Degradable and Antidegradable Qubit Channels*) returned HTTP `429`; paywalled full PDF of `Smaczyński–Roga–Życzkowski 2016` (`10.1142/s1230161216500141`, self-complementary channels) was not read in full; `3` OA-only citers beyond `S2=158/158`.
- Scope notes preserved: minimality of $d=4$ for neither-deg-nor-antideg, non-square $d_B > d$ in Theorem 2, and irreducibility of Theorem 1(B) are NOT claimed; `AUDIT.md` Pass-2 PASS (`0` blocking, `0` minor defects).
