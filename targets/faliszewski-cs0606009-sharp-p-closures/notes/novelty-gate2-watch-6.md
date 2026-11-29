# Gate 2 Novelty Receipt — `faliszewski-cs0606009-sharp-p-closures` (`watch-6`)

- **Checked (UTC):** `2026-11-29T06:49:07Z`
- **Watcher:** `watch-6`
- **Target:** `targets/faliszewski-cs0606009-sharp-p-closures/` (`status: candidate`, `owner: attack-1`, `check-check-2.md` PASS)
- **Primary Source:** Piotr Faliszewski and Lane A. Hemaspaandra, *"The Consequences of Eliminating NP Solutions"*, `arXiv:cs/0606009v4` (Aug 2006; *Comput. Sci. Rev.* 2(1):40–54, 2008, DOI `10.1016/j.cosrev.2008.02.001`), §3 Theorem 3.7 (pp. 20–21) & §4 Final Comments (pp. 22–23): whether complete complexity-class-collapse characterizations exist for `#P`'s intermediate P-closure properties (`n ∸ 1`, `floor(n/2)`, `min`).
- **Claimed Resolution (`PROOF.md`):**
  1. Unconditionally & relativizably tightens Theorem 3.7(4): `#P` closed under $\min \implies \mathrm{UP} = \mathrm{NP} \land \mathrm{PP} = \mathrm{SPP}$ (collapsing $\mathrm{PH} \subseteq \mathrm{P}^{\#\mathrm{P}} = \mathrm{SPP} = \mathrm{PP} = \oplus\mathrm{P} = \mathrm{C}_{=}\mathrm{P} = \mathrm{WPP} = \mathrm{Mod}_k\mathrm{P}$ and giving `n ∸ 1` closure).
  2. Constructs five quadratic-padded relativized oracles $B_1, B_2, A_1, A_2, A_3$ ruling out standard monotone collapse characterizations across `min`, `floor(n/2)`, and `n ∸ 1` (Corollary 7: $A_1, B_1$ realize the identical 4-node poset on $\mathcal{C}_1$ while separating `MIN`; `DEC` & `HALVE` are relativizably incomparable and separated across $A_2, A_3, B_1, B_2$).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of Faliszewski–Hemaspaandra `cs/0606009v4` §3–§4 (either `#P` closed under `min => PP = SPP` or the separating oracle lattice) found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations (`CSR 2008`, `OH93`), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"0606009" "Faliszewski" "Ogiwara" "closure properties of #P" "PP = SPP" "n - 1" "floor(n/2)"`
   - Hits: only unrelated graph/circuit/OEIS/Erdős `"n - 1"` matches; `0` hits on `0606009`, `Faliszewski`, `Ogiwara`, `PP = SPP`, or `#P` closures.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 0606009 Faliszewski "#P closure" Ogiwara` -> `counts={}` for `0606009`, `Faliszewski`, `Ogiwara`; `"#P closure"` returns only unrelated Campana/Arveson–Douglas/P vs PSPACE entries.
   - `lefttosolve.com/api/problems` for `0606009` (`0`), `Faliszewski` (`0`), `Ogihara` (`0`).
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"0606009"'`, `'"Faliszewski" "#P" "closure"'`, `'"UP = NP" "PP = SPP"'` -> `[]` for all 3.
4. **Crossref & OpenCitations Citation Checks:**
   - **Faliszewski–Hemaspaandra (*CSR* 2008, `10.1016/j.cosrev.2008.02.001`):** Crossref `cited-by: 1`, OpenCitations `1` (`10.23638/lmcs-16(1:9)2020` / `10.1109/lics.2017.8005150`, Arenas–Muñoz–Riveros descriptive complexity for counting classes — unrelated to `#P` closures).
   - **Ogiwara–Hemachandra (*JCSS* 1993, `10.1016/0022-0000(93)90006-I`):** Crossref `cited-by: 64`, OpenCitations `66` (incl. `10.1016/j.ic.2025.105372`, `10.1109/lics65433.2025.00010` Bannach et al. 2025 `#2DNF` sandwiches, `10.1007/978-981-95-4839-2_2` 2026). None settles intermediate `#P` closures (`min`, `floor(n/2)`, `n ∸ 1`).
   - Also verified `notes/lit-check-h2.md` coverage of Ivanashev (`arXiv:2504.20262v5` Footnote 1 p. 2 confirming `n ∸ 1` for `#P` still only known to imply `NP <= SPP`, vs `GapP+` iff `PP = SPP`), Gupta (1995), FFK (1994), TTW (1994), and HVW (1995).
5. **arXiv, ECCC & Web Search:**
   - `tools/arxiv_fetch.py query 'all:"0606009"'` and `'au:Faliszewski AND all:"closure"'` -> `0` entries.
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits.
   - Web search `"cs/0606009" OR ("Faliszewski" "Ogiwara" OR "Ogihara" "#P" "closure" "min" OR "halving" OR "decrement")` -> summarizes `cs/0606009` / OH93 only.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Ogiwara–Hemachandra (`JCSS 1993`) & Hertrampf–Vollmer–Wagner (`SCT 1995`):** Prove `#P` closed under `n ∸ 1` fails in some oracle (without enforcing `NP <= SPP` or `PSPACE = SPP`) and characterize only universal-across-all-oracles `#P` closures ($\sum c_k \binom{x}{k}$).
- **Thierauf–Toda–Watanabe (`Comput. Complexity 1994`) & Ivanashev (`arXiv:2504.20262v5`, 2025):** Show `GapP+` (not `#P`) closed under `n ∸ 1` $\iff \mathrm{PP} = \mathrm{SPP}$, explicitly confirming `#P` remains open in Footnote 1 p. 2.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled Elsevier *CSR* 2008 PDF (`10.1016/j.cosrev.2008.02.001`) and *JCSS* 1993 PDF (`10.1016/0022-0000(93)90006-I`) were not fetched directly (`cs/0606009v4` PDF was read directly by `attack-1`/`attack-1-h2`), OpenAlex/Semantic Scholar APIs were rate-limited (`429`) earlier in this session (`notes/lit-check-h2.md` recorded S2/OA counts), and unpublished manuscripts after `2026-11-29T06:49Z` are outside scope.
