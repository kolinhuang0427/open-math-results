# Gate 2 Novelty Audit — `hirschkoff-0806.3849-al-sep-barbed` (`watch-1`)

- **Verdict:** **PASS** (0 prior refutations found; `S2` partial `429`, `DC_hir` timeout, & unread citers disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-3` and Gate 1)
- **Timestamp (UTC):** `2026-12-23T22:12Z`
- **Target:** `targets/hirschkoff-0806.3849-al-sep-barbed/` (`arXiv:0806.3849v2`, *LMCS* `4(3:4):1–44` 2008, `doi:10.2168/lmcs-4(3:4)2008`, conf. *LICS 2002* `doi:10.1109/lics.2002.1029850`)
- **Claimed settlement:** **NO** — $P = \mathrm{in}\,n.\,!\mathrm{in}\,n.\,0$ vs $Q = !\mathrm{in}\,n.\,0$ satisfies $P \approx Q$, $P \neq_L Q$, and separates $\approx$ from $=_L \cup \{(1),(2),(3)\}$ plus all finite distribution laws of `[22]`.

## 1. VoR & Version Verification
- **arXiv versions (`https://arxiv.org/abs/0806.3849`):** `[v1]` and `[v2]`.
- **Published *LMCS* `4(3:4)2008` VoR PDF (`https://lmcs.episciences.org/682/pdf`, 44 pp., 490 KB):** Read directly via `PDFKit`.
  - **p. 4 (Section 1):** verbatim match (*"We do not know whether they are complete, that is, if they exactly describe the difference between the two relations on MA."*).
  - **p. 27 (Section 5.1.1, Theorem 5.1):** verbatim match for `(1)–(3)`, `[22]` finite distribution law, and remark *"Probably the above are not the only laws that make $=_L$ finer than $\approx$, but a complete axiomatization of $\approx$ over $=_L$ is out of the scope of this paper."*
  - **p. 43 (`[22]`):** confirmed as `D. Hirschkoff and D. Pous, A distribution law for ccs and a new congruence result for the pi-calculus, FoSSaCS'07, LNCS 4423:228–242, 2007`.

## 2. Local 5-Way Dedup
- `ls targets/*0806.3849* targets/*hirschkoff* targets/*ambient*`: only `hirschkoff-cs0608059-uccs-repl-subst` (*LMCS* `4(2:4)2008`, sibling `[22]` journal paper — `screened`, distinct).
- `grep -iE "0806\.3849|hirschkoff|mobile ambient|barbed" INDEX.md RESULTS.md watch/logs/watch-*.md`: `hirschkoff-cs0608059-uccs-repl-subst` only.
- `tools/isitsolved_watch.py`: `0806.3849` → `{}`, `Hirschkoff` → `{}`, `Lozes` → `1` unrelated report (`d2415b504a2f`).
- `tools/novelty_grep.py`: `0` lines across `0/532` files.

## 3. Citation Graph (`Crossref`, `OpenCitations v2`, `S2`)
- **`LMCS 4(3:4)2008` (`10.2168/lmcs-4(3:4)2008`, `CR cited=1`, `OCv2=1`):**
  - `2010 10.1007/s00446-010-0112-6` — Lozes & Villard, *A spatial equational logic for the applied $\pi$-calculus* (distinct calculus).
- **`S2` (`ARXIV:0806.3849`):** first call returned **`HTTP 200`, `citationCount: 7`** (first entry printed: `2015 10.1016/j.nancom.2015.04.004` Aman & Ciobanu, *Behavioural observations of cell movements with timing aspects*, unrelated); follow-up call to print remaining 6 hit **`HTTP 429`** (stopped immediately).
- **`LICS 2002` (`10.1109/lics.2002.1029850`, `CR cited=13`, `OCv2=19`):** resolved post-2008 DOIs via Crossref (`2010 10.1007/978-3-642-12032-9_11` Acciai–Boreale–Zavattaro *On the Relationship between Spatial Logics and Behavioral Simulations*, `2021 10.1007/s00165-020-00524-1` Zhang–Xu–Yin–Long *Higher-order Processes*, `Blanco–Alencar` *Process Algebras for Locality*, `2008 10.1109/tase.2008.36` Kitamura–Lin *Modular Pi-Calculus*, plus pre-2008 TCS/ENTCS/LMCS'06/`LMCS'08`).
- **`Crossref` search (`Hirschkoff Separability Ambient Logic`, `rows=8`):** `0` follow-up completeness/incompleteness papers on `MA` barbed congruence vs $=_L$.

## 4. Mandatory Registries
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `0806.3849`, `Hirschkoff`, `Lozes` | `0` relevant hits |
| `lefttosolve.com` (`/api/problems`) | `0806.3849` (`16` fuzzy `arxiv-2306.08065` etc.) | `0` relevant hits |
| `hexagonmath.org` | `Hirschkoff` | `total: 0` |
| `figshare` (`POST /v2/articles/search`) | `"0806.3849"`, `"Hirschkoff ambient logic"` | unrelated UK IPOs; `[]` |
| `zenodo` (`-L`) | `0806.3849`, `Hirschkoff "ambient logic"` | `total: 0`; fuzzy hits (top `345838` unrelated) |
| `datacite` (`curl -g`) | `0806.3849`, `Hirschkoff "ambient logic"` | `total: 0`; `DC_hir` **timed out** |
| `hal` | `0806.3849` (`5` unrelated DNA), `Hirschkoff "ambient logic"` (`4` docs) | only own papers (`hal-00009279`, `hal-01905191`, `hal-01905180`, `hal-02101816`) |

## 5. Exact `search_web` Queries
1. `"0806.3849" OR "LMCS-4(3:4)2008" "Hirschkoff"`
2. `"Hirschkoff" "Lozes" "Sangiorgi" "barbed congruence" OR "separability" OR "ambient logic" "in n" OR "replication"`
3. `"complete axiomatization" "barbed congruence" "ambient logic" OR "Mobile Ambients"`
4. `"three axiom" OR "distribution law" "Hirschkoff" "Lozes" "Sangiorgi"`
5. `"A distribution law for ccs" "Hirschkoff" "Pous" "in n" OR "ambient" OR "replication" OR "0806.3849"`
6. `"in n.!in n.0" OR "M.!M" OR "a.!a.0" "Hirschkoff" "Lozes" OR "Pous" OR "Sangiorgi"`

## 6. Disclosed Residuals (for Gate 3)
1. **`S2` partial `429`:** `ARXIV:0806.3849` has `citationCount: 7` on `S2` (vs `OCv2` `1`); only 1 of 7 (`Aman–Ciobanu 2015`) was retrieved before `S2` hit `429`. Re-check remaining 6 `S2` citers (plus `OA` after `~2026-12-24T04:40Z`).
2. **Unread related works:** `Hirschkoff–Pous` (`[22]` / *LMCS* `4(2:4)2008` `arXiv:cs/0608059` — verify whether any replicated/infinite distribution law appears in passing), `Lozes–Villard 2010` (`10.1007/s00446-010-0112-6`), `Acciai–Boreale–Zavattaro 2010` (`10.1007/978-3-642-12032-9_11`), `Zhang–Xu–Yin–Long 2021`, `Blanco–Alencar`, `Kitamura–Lin 2008`.
3. **Other:** `DC_hir` timeout, `GH` search API held off (`403` earlier), `export.arxiv.org/api/query` (`429`), `DBLP` Anubis PoW; note also p. 27 already remarks *"Probably the above are not the only laws that make $=_L$ finer than $\approx$"* (significant note on modesty of refutation for G3).
