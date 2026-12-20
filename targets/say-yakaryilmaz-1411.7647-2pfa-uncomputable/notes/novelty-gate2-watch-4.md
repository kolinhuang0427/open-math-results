# Gate 2 Novelty Audit — `targets/say-yakaryilmaz-1411.7647-2pfa-uncomputable/` (`watch-4`)

- **Date (UTC):** `2026-12-20T00:54Z–00:57Z`
- **Target:** A. C. Cem Say & Abuzer Yakaryılmaz, *"Magic coins are useful for small-space quantum machines"*, `arXiv:1411.7647v1` / *QIC* **17**(11–12):1027–1043 (2017), **`doi:10.26421/QIC17.11-12-6`** (also ECCC `TR14-159`), §Open questions (`L816`): *Can 2pfa's with uncomputable transitions recognize any undecidable language with bounded-error? Does the answer change if we allow the machine to use sublogarithmic space (or a counter, or pebbles, or multiple heads, etc.)?*
- **Verdict:** **`PASS` (no prior resolution of standalone `1`-head `O(1)`-space `2pfa` recognizers found across all checked sources)**

## Source-by-Source Receipt

1. **Local `tools/novelty_grep.py` (139 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 12):** `0` relevant hits (`1411.7647` / `yakaryilmaz` matched only unrelated reported targets `1305.3642`, `1309.4767`, `1405.6671`, `1102.3093`, `1105.0165`; `QIC` matched PGP base64 / `lluiseriksson` `LOCC`!). Direct `grep` on `lluiseriksson-2026-12-19.md`: `0` hits.
2. **`tools/isitsolved_watch.py query`:** `"1411.7647"`, `"1608.00417"`, `"2pfa"` → `{}`; `"magic coin"` → `1` unrelated outclaim (`IIS-C-1809`, two-qubit maximal magic).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):** 4 queries (`"magic coins small-space quantum"`, `"2pfa uncomputable"`, `"QIC17.11-12-6"` → `0/0/0`; `"1411.7647"` → `7` unrelated coin/ERP/dehazing datasets).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`):** 5 queries (`"2pfa"`, `"magic coins"`, `"Yakaryilmaz"`, `"1411.7647"`, `"1608.00417"`) → **`total=0` on all 5**.
5. **Zenodo (quoted API):** `"1411.7647"`, `"1608.00417"`, `"QIC17.11-12-6"` → `0/0/0`; `"2pfa" "uncomputable"`, `"magic coins" "quantum"` → top hits unrelated (Hamzah eq., one-tape MCSP, physics/AI uploads).
6. **GitHub Search API (`/search/repositories`, unauth):** `"2pfa" uncomputable`, `"magic coins" quantum`, `"1411.7647"`, `"QIC17.11-12-6"` → **`0/0/0/0`**.
7. **Crossref, OpenAlex single-work, & OpenCitations v2 (`doi:10.26421/QIC17.11-12-6`):**
   - CR: `update-to=None, updated-by=None, refd=2`.
   - `OA W1819378779`: `cited_by_count=22, is_retracted=False` (note `filter=cites:` daily cap `429` resets `04:40Z`, mitigated by full `S2 23/23 next=None` below).
   - `OC v2`: `5/5` (`10.2478/qic-2025-0002` = Say–Gezer *Unconditional Proofs of Quantumness*, `2508.21020`, `2509.07857`, `10.1142/s0129054119...`, `1807.05169v1`).
8. **Semantic Scholar (`next=None` on 3/5; `429` on `ARXIV:1411.7647` & `1807.04735`):**
   - `DOI:10.26421/QIC17.11-12-6`: **`23/23` (`next=None`)** — all inspected (all distinct: affine automata, interactive verifiers, quantumness proofs, `1Q` word problem, surveys, `2611.32633`).
   - `ARXIV:1608.00417`: **`4/4` (`next=None`)** (`1807.05169`, `1807.04735`, `1705.01773`, `1411.7647`).
   - `ARXIV:1705.01773`: **`4/4` (`next=None`)** (`1807.05169`, `1807.04735`, `1608.00417`, `1411.7647`).
9. **Full `.src` scans of ALL close/recent citers:**
   - `1411.7647.src` (`L810–818`): verbatim match (`TR14-159` ECCC mirror noted in `1705.01773.bbl`).
   - `1608.00417.src` (*Uncountable classical and quantum complexity classes*): **explicitly lists `O(1)-space (or equivalently 2PFAs)` as open** (`\item \omega(1)-space 2PCAs (open for O(1)-space (or equivalently 2PFAs))`).
   - `1705.01773.src`: realtime PTMs with space / two counters only.
   - `1807.04735.src`: interactive proof verifiers (`AM`/`IPS`), not standalone `2pfa` recognizers.
   - `1807.05169.src`: `PostPCAs` (extra counter) recognize uncountably many binary languages; `PostPFAs` *verify* unary languages with a prover (not standalone `2pfa`s).
   - `2212.11834.src`: real-valued **affine** automata (non-probabilistic negative weights).
   - `2611.32633.src` (Nov 2026): lower space bounds for poly-time quantum computation (`0` uncountable/magic-coin `2pfa` claims).
10. **Live `tools/arxiv_fetch.py` (`--no-cache`):** `abs 1411.7647` confirms `v1` latest; `2` synonym queries returned `19` entries (incl. `1904.01381v4` = unbounded-error fixed cutpoint, distinct; `0` bounded-error `2pfa` resolutions).
11. **`search_web`:** 4 queries (found exact DOI `10.26421/QIC17.11-12-6`, confirmed *poly-time* constant-space machines gain no power from magic coins whereas unrestricted-time `2pfa` recognition stayed open) → `0` prior resolutions.

## Disclosed Gaps (for Gate 3)
- `OA filter=cites:` daily cap `429` (`04:40Z`); `S2` `429` on `ARXIV:1411.7647` (covered by `DOI:10.26421/QIC17.11-12-6` `23/23 next=None`) and `ARXIV:1807.04735`.
- `OC` #4 (`10.1142/s0129054119...`) and paywalled VoR PDFs (*QIC 2017* `10.26421/QIC17.11-12-6`, *CSR* 2026 `10.1016/j.cosrev.2025.100807`, *IJFCS* 2019) + `ECCC TR14-159` were cleared via metadata/abstracts/arXiv versions, not read byte-for-byte.
- Gate 3 note: check the `QIC 2017` abstract wording (*"constant-space versions of those machines"* = poly-time `2pfa`s vs unrestricted-time `2pfa`s in `L816`) stays cleanly documented in `TARGET.md` / `PROOF.md`.
