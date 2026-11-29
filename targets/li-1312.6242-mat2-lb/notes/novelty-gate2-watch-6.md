# Gate 2 Novelty Receipt — `li-1312.6242-mat2-lb` (`watch-6`)

- **Checked (UTC):** `2026-11-29T03:43:30Z`
- **Watcher:** `watch-6`
- **Target:** `targets/li-1312.6242-mat2-lb/` (`status: candidate`, `owner: scout-8`)
- **Primary Source:** Fu Li and Iddo Tzameret, *"Generating Matrix Identities and Proof Complexity"* / *"Witnessing matrix identities and proof complexity"*, `arXiv:1312.6242v4` (`ECCC TR13-185`; *Int. J. Algebra Comput.* 28(2):291–333, 2018, Crossref DOI `10.1142/S021819671850011X`), §3.3 Theorem `thm:main_lb_on_matrix_proofs` Comment (i) (`MatrixProofs.tex` L556–568, §B.1.4 L1785–1871).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior extensions of Li–Tzameret's $\Omega(n^{2d})$ arbitrary-basis lower bound to $d = 2$ ($\mathrm{Mat}_2(\mathbb{F})$) found across local snapshots (`1,721` files), `isitsolved.com`, arXiv, Crossref/OpenCitations (2013–2026), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,721` files):**
   - Query: `"1312.6242" "Drensky" "Mat_2" "Li-Tzameret" "Tzameret" "polynomial identity"`
   - Hits (`37` lines across `18/1721` files): only generic `"polynomial identity"` matches (`1337-solved-conjectures`, `AI-Has-Taste` on $M_3(\mathbb{F}_2)$, `arxiv_submissions`); zero hits on `1312.6242`, `Drensky`, `Mat_2`, or `Li-Tzameret`.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `1312.6242`, `Tzameret`, `Drensky`, `"polynomial identity"` -> `counts={}` for `1312.6242` and `Tzameret` (and zero matrix-proof hits for `Drensky` / `polynomial identity`).
3. **arXiv API (`tools/arxiv_fetch.py`):**
   - Query: `all:"1312.6242" OR (au:Tzameret AND all:"matrix")` -> returns `1312.6242v4` itself and `1112.6265v2` (Hrubeš–Tzameret 2011/2013 determinant identities); no follow-up resolving $d=2$.
4. **Crossref & OpenCitations Citation Graph (2013–2026):**
   - *IJAC* 2018 (`10.1142/s021819671850011x`, *"Witnessing matrix identities and proof complexity"*): `is-referenced-by-count: 1`, OpenCitations `1` (`10.1007/s00012-021-00760-3`, *"On the complexity of equational decision problems for finite height complemented and orthocomplemented modular lattices"*, 2021 — unrelated lattice theory).
   - Also checked Tzameret (2009, `10.1109/ccc.2009.9`) 9 citers (`2012–2021` algebraic proof complexity surveys/constant-depth/determinant papers): none proves $\Omega(n^4)$ in $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$ over arbitrary finite bases.
5. **ECCC Search (`https://eccc.weizmann.ac.il/search`):**
   - Queries: `1312.6242`, `Drensky`, `Li Tzameret` -> `[]`, plus `0` hits in `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`).
6. **GitHub & Web Search:**
   - `gh search repos "1312.6242"` -> `[]`.
   - Web search `"1312.6242" OR ("Tzameret" "Drensky" OR "P_{Mat_2}" OR "Mat_2" "proof complexity")` -> summarizes `arXiv:1312.6242` only, with no $d=2$ resolution.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:1312.6242v4` / `10.1142/s021819671850011x` itself:** Explicitly restricts `thm:main_lb_on_matrix_proofs` to $d > 2$ because $H_5 \notin \langle S_4 \rangle_T$ breaks Lemma `lem:relation-S-2d-Matd` at $d=2$.
- **Leron (1973) & Drensky (1981):** Classical PI-theory results showing $H_5 \notin \langle S_4 \rangle_T$ and giving the 2-element basis $\{S_4, [[x_1,x_2]^2, x_3]\}$ for $T(\mathrm{Mat}_2(\mathbb{F}))$, without proving $\Omega(n^4)$ generative/proof-line lower bounds.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled *IJAC* 28(2) PDF (`10.1142/S021819671850011X`), OpenAlex/Semantic Scholar live APIs (`429` earlier in session), and offline/private collections were not inspected directly.
