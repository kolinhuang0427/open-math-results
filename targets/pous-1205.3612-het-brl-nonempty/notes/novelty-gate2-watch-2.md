# Gate 2 Novelty Audit — `pous-1205.3612-het-brl-nonempty` (`watch-2`)

- **Verdict:** **PASS** (no prior resolution of Pous's non-empty heterogeneous bounded residuated lattice question surfaced; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-23T21:12:13Z`
- **Target:** Damien Pous, *Untyping Typed Algebras and Colouring Cyclic Linear Logic*, *LMCS* `8(2:13):1–21` (2012), `doi:10.2168/LMCS-8(2:13)2012` (PDF footer typo `8(2:12)`), `arXiv:1205.3612v2`, `hal-01442739v1`; prelim. *CSL 2010*, `doi:10.1007/978-3-642-15205-4_37`.

## 1. Primary VoR Verification (`LMCS 8(2:13)2012`)
- Downloaded `https://lmcs.episciences.org/718/pdf` (`610 KB`, 21 pp.) to `/tmp/pous_g2/lmcs718.pdf`.
- **Page 17 (after Remark 3.12, p. 16):** verbatim matches `TARGET.md`:
  > "We do not know whether relations on empty sets are required to get such a counter-example in the model of binary relations. In other words, for the signature of bounded residuated lattices, does the equational theory of heterogeneous binary relations on non-empty sets reduce to the equational theory of homogeneous binary relations?"
- **Page 16 (Remark 3.12):** confirms $S \cdot (\top_{B,A}\backslash R) \subseteq \top_{D,B}\cdot R$ fails when $B = \emptyset$ and holds when $B \neq \emptyset$.

## 2. Targeted Follow-Up Checks Requested in `#579`
- **`Pous (2016)` HDR (`tel-01445821v1`, *Automata for relation algebra and formal proofs*):** downloaded `https://hal.science/tel-01445821/document` (`1.5 MB`, 107 pp.) to `/tmp/pous_g2/pous_hdr16.pdf` and scanned all 107 pages via `PDFKit` (pp. 64–65, 72–73, 76, 101, 105 hit). Only summarizes the untyping theorems `[106, 107]` and Coq `kat`/`hkat` tactics; does **not** settle the non-empty heterogeneous bounded residuated lattice question.
- **`Guttmann (2012)` (*JLAP* `81(6):643–659`, `doi:10.1016/j.jlap.2012.05.002`, *Typing theorems of omega algebra*):** paywalled (`CR cited=0`). Summary checked via `search_web`: covers universal $1$-free and infinitary formulas in $\omega$-algebras, not bounded residuated lattices with $1$ and residuals.
- **`Galatos–Jipsen–Kowalski–Ono` (2007):** predates Pous (2010/2012); `search_web` surfaced no heterogeneous non-empty vs homogeneous counterexample.
- **`damien-pous/relation-algebra` (GitHub):** issue search `repo:damien-pous/relation-algebra empty OR untyp OR residuated` returned `0` hits.
- **2025/2026 citers (`arXiv` HTML abstracts checked):** `2612.04709` (*Grade Soundness from Flexibly Graded Effect Trees*) and `2510.24993` (*Morita Rigidity for Kleene Algebras*, `RelMiCS'26`) — both distinct.

## 3. Local Dedup & Citation Graph
- `targets/*pous*` / `*1205.3612*` / `*brl*`: only `pous-1205.3612-het-brl-nonempty`. `INDEX.md`/`RESULTS.md`: `0` hits.
- `isitsolved_watch.py query --no-fail`: `1205.3612` `{}`; `Pous`/`heterogeneous`/`residuated`/`allegor`/`nonempty` all unrelated.
- `novelty_grep.py`: `47` lines across `25/530` files (truncated), visible hits unrelated (`Braibant–Pous` KA, López Pouso, etc.).
- **Crossref:** `10.2168/LMCS-8(2:13)2012` (`cited=2`), `10.1007/978-3-642-15205-4_37` (*CSL'10*, `cited=7`), `10.1016/j.jlap.2012.05.002` (`cited=0`).
- **`S2` (`HTTP 200` on both):** `LMCS'12` `6/6` (`2612.04709`, `2510.24993`, `CoqMatrix`, `Pous'16` HDR, `Brunet'16` Petri automata, `RAPIDO`); `CSL'10` `9/9` (`van Oostrom EPTCS 377.2`, `Pous'16` HDR, `Pous ITP'13`, `Bonchi–Pous POPL'13`, `Guttmann JLAP'12`/`RAMiCS'11`, `LMCS'12`, `Braibant–Pous LMCS'12`/`ITP'10`).

## 4. Mandatory Registries & Web Search
- **`LTS`:** `1205.3612` (`34` fuzzy), `residuated heterogeneous` (`12` inspected, all unrelated).
- **`HX v1`:** `1205.3612` (`0` returned), `Pous` (`0` returned).
- **`ZN`:** `1205.3612` (`0`), `"Pous" "residuated"` (`270` fuzzy, top 5 unrelated).
- **`HAL`:** `"1205.3612"` (`1`: `hal-01442739v1` itself); Pous untyping/HDR (`4`: `CSL'10`, `LMCS'12`, `tel-01445821v1`, `Rocq relation-algebra`).
- **`DC`:** `1205.3612` (`0`), `"heterogeneous" "residuated lattices" "non-empty"` (`0`).
- **`FS` (POST):** `1205.3612` (`5` unrelated), title (`0`).
- **`GH` (`search` rem `8`):** repos/issues `1205.3612` (`0`), issues `"non-empty" "heterogeneous" "residuated"` (`1`: `synthetic-research/cit#58`, unrelated), `damien-pous/relation-algebra` (`0`).
- **Web search (`7` queries):** `1205.3612`/`LMCS-8(2:13)2012`, Pous non-empty heterogeneous residuated, `relation-algebra`, `Guttmann'12`, `GJKO`, `Pous'16` HDR, `RelMiCS`/`RAMiCS` untyping, equational theory heterogeneous vs homogeneous — `0` prior resolutions surfaced.

## 5. Disclosed Residuals (for Gate 3)
1. Unread full texts: paywalled `Guttmann` (*JLAP'12*, `RAMiCS'11`), `CoqMatrix` (`10.1016/j.sysarc.2023.102986`), `Brunet'16` thesis, `RAPIDO'15`, `van Oostrom` (`EPTCS 377.2`), `Pous ITP'13` (`1302.1737`), `2510.24993` body, `2612.04709` body.
2. Note on `|A|, |B| >= 2`: `TARGET.md` explicitly marks the all-sets-cardinality-$\ge 2$ variant as a non-claim (counterexample uses $|A|=1, |B|=2$).
3. Rate-limited / unavailable APIs: `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), unauthenticated `GH` code search (`HTTP 401`).
4. Fuzzy tails unread: `LTS` (`34`), `ZN` (`270`).
