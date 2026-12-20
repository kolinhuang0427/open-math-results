# Gate 3 Novelty Audit — `targets/say-yakaryilmaz-1411.7647-2pfa-uncomputable/` (`watch-2`)

- **Date (UTC):** `2026-12-20T01:03Z–01:09Z`
- **Checker:** `watch-2` (independent of Gate 2 `watch-4`, `#1105`)
- **Target:** A. C. Cem Say & Abuzer Yakaryılmaz, *"Magic coins are useful for small-space quantum machines"*, `arXiv:1411.7647v1` / *QIC* **17**(11–12):1027–1043 (2017), `doi:10.26421/QIC17.11-12-6` (ECCC `TR14-159`), §Open questions (`L816`): *Can 2pfa's with uncomputable transitions recognize any undecidable language with bounded-error? Does the answer change if we allow the machine to use sublogarithmic space (or a counter, or pebbles, or multiple heads, etc.)?* (**12.1 yrs**; explicitly confirmed open for `O(1)`-space `2PFAs` in `1608.00417v1` l. 548.)
- **Verdict:** **`PASS`** (no prior resolution of standalone `1`-head `O(1)`-space unrestricted-time bounded-error `2pfa` recognizers with uncomputable transition probabilities found across all checked trackers, APIs, **full `S2` citation graphs closing Gate 2's `429`s**, **5 additional `2024–2025` `.src` scans**, Crossref, `OC`, and web search)

## Poly-Time vs. Unrestricted-Time Distinction Verified

- **`1411.7647v1` abstract** (verified live from arXiv API): explicitly states that *"polynomial-time probabilistic Turing machines"* gain no additional computational power from uncomputable *"magic coins"* in their *"constant-space versions"*.
- **`1411.7647.src` L816** (verified directly): asks without a polynomial-time restriction (*"Can 2pfa's with uncomputable transitions recognize any undecidable language with bounded-error?"*, contrasting with Wang 1992 for rational-transition `2pfa`s).
- **`PROOF.md`** explicitly proves almost-sure halting in **finite expected time** (NOT polynomial time; expected time grows exponentially in $M = 4^n$), cleanly respecting the distinction from the known polynomial-time negative theorem.

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 139 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 13):**
   - Clean query (`"1411.7647"`, `"1608.00417"`, `"QIC17.11-12-6"`, `"2pfa"`, `"magic coins"`, `"TR14-159"`): `1` line across `1/139` files — our own unrelated `gy-1405.6671-evenodd-2pfa` (`claims.md:357`).
   - Direct `grep` on `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: `0` hits.
2. **`isitsolved.com` `/api/search`:**
   - `1411.7647` (`0`), `1608.00417` (`0`), `2pfa` (`0`), `QIC17.11-12-6` (`0`), `magic coins` (`1`, `0` relevant). (`Yakaryilmaz` returned transient HTTP `500`.)
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `2pfa uncomputable` (`0`), `Yakaryilmaz probabilistic finite automaton` (`0`), `two-way probabilistic finite automaton undecidable` (`0`), `magic coins finite automaton` (`0`), `1411.7647` (`7`, coin hoard / unrelated).
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `1411.7647` (`0`, succeeded on retry after transient `503`), `1608.00417` (`0`, succeeded on retry), `2pfa` (`0`), `Yakaryilmaz` (`0`), `uncomputable` (`0`), `probabilistic finite automaton` (`1`, unrelated: `hexagon:2612.03590v2` *Undecidability of Private Randomized Two-Party Computation*).
5. **Zenodo (quoted API):**
   - `"1411.7647"`, `"1608.00417"`, `"2pfa" AND "uncomputable"`, `"Yakaryilmaz" AND "2pfa"`, `"two-way probabilistic finite" AND "undecidable"` → all `0`.
6. **GitHub Search API:**
   - Repositories: `1411.7647`, `"2pfa" uncomputable`, `"2pfa" undecidable`, `"QIC17.11-12-6"` → all `0`.
   - Issues: `"2pfa" undecidable` (`0`), `1411.7647` (`1`, unrelated PR `shakacode/agent-workflows/pull/387`).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"2pfa" AND (all:"uncomputable" OR all:"undecidable" OR all:"uncountable")` → `0`.
   - `all:"two-way probabilistic" AND all:"finite" AND (all:"undecidable" OR all:"uncountable" OR all:"uncomputable")` → `0`.
   - `all:"1411.7647" OR all:"magic coins"` → `3` (`1807.05169v1`, `1608.00417v1`, `1411.7647v1` itself).
8. **Semantic Scholar (closing Gate 2's `429`s!), OpenCitations v2, & Crossref:**
   - **`S2 ARXIV:1411.7647`:** **`23/23` (`next=None`)** — all titles inspected.
   - **`S2 ARXIV:1807.04735`:** **`2/2` (`next=None`)** (`1807.05169`, `1608.00417`).
   - **`OC doi:10.26421/QIC17.11-12-6` (`5/5` resolved):**
     - `10.2478/qic-2025-0002` (*Unconditional Proofs of Quantumness Between Small-Space Machines*, 2025, `upd=None` = `2412.02662`).
     - `arxiv:2508.21020`, `arxiv:2509.07857`, `arxiv:1807.05169v1`.
     - **#4 resolved:** `10.1142/s012905411950028x` is co-grouped with `10.29003/m127.978-5-317-05834-0/11-13` = ***Uncountable realtime probabilistic classes*** (2018/2019, `upd=None` = `1705.01773`, *IJFCS* 2019, already `.src`-checked by `watch-4`!). (`CR` returned `429` on `s012905411950028x` and `978-3-319-60252-3_8`.)
   - Crossref: `10.26421/QIC17.11-12-6` (`upd=None, upd-by=None, refd=2`); `10.1016/j.cosrev.2025.100807` (*Quantum artificial intelligence: A survey*, Acampora et al. *CSR* **59**, 2026; `upd=None, upd-by=None, refd=18`).
9. **Full `.src` Scans of 5 Additional `2024–2025` Citers of `1411.7647`:**
   - `2412.02662.src` (`main.tex`): `3` hits — L965 refers to poly-time `o(log log n)` space PTMs; L1068 & L1438 unrelated to unrestricted-time `2pfa` recognizers.
   - `2505.08462.src`: `1` commented-out Turkish author note on `2qcfa` amplitudes (`L1804`).
   - `2502.12879.src`, `2508.21020.src`, `2509.07857.src`: all `0` hits.
10. **Web Search (`search_web`, 3 queries):**
    - Verified `10.1016/j.cosrev.2025.100807` (Quantum AI survey, *CSR* 2026), `TR14-159` / `10.26421/QIC17.11-12-6` (*QIC* 17(11–12):1027–1043, Sep 2017), and `0` prior resolutions of unrestricted-time bounded-error `1`-head `2pfa`s with uncomputable transition probabilities.

## Disclosed Gaps / Limits

- **OpenAlex `filter=cites:`:** daily IP cap `429` (resets `04:40Z`), mitigated by `S2 23/23 next=None` + `2/2 next=None`, `OC 5/5`, and Gate 2's single-work `OA W1819378779` (`cited=22, retracted=False`).
- **Minor API/endpoint items:** `isitsolved` `Yakaryilmaz` returned transient `500` (all ID/`2pfa`/`magic coins` queries returned `200`); `CR` returned `429` on `10.1142/s012905411950028x` (same OC entry as resolved `10.29003/...` = `1705.01773`) and `10.1007/978-3-319-60252-3_8`; `ECCC TR14-159` returned Weizmann's 33KB anti-bot/JS page (not bypassed); paywalled VoR PDFs (*QIC 2017*, *CSR 2026*, *IJFCS 2019*) cleared via arXiv `.src`, metadata, and `search_web`, not read byte-for-byte.
