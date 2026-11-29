# Gate 3 Novelty Receipt — `beigel-tr98-026-bounded-query-gaps`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T21:10:34Z`
- **Target:** `targets/beigel-tr98-026-bounded-query-gaps/TARGET.md`
- **Verdict:** **PASS** (no prior settlement of Beigel `ECCC TR98-026` §9 p. 14 nonuniform open questions — refuting $\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \implies \mathrm{P}_{\mathrm{btt}}^A \subseteq \mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$ for all $m \ge 3$ and extending the $\lfloor \frac{4}{3}m \rfloor$ oracle gap chain to $\mathrm{P}/\mathrm{poly}$ — found across local snapshots, `isitsolved.com`, `lefttosolve.com`, GitHub repos, arXiv, Zenodo, Crossref/OpenCitations/Semantic Scholar, and web search).

---

## Target Claim & Local Verification Executed

- **Primary source:** Richard Beigel, *"Gaps in Bounded Query Hierarchies"*, `ECCC TR98-026` (May 4, 1998; `tools/.eccc_cache/TR98-026.pdf`, §9 *Open Questions* quoted in `notes/tr98-026-extract.md` L250–292) / *CCC 1999*, pp. 124–141 (`doi:10.1109/CCC.1999.766271`).
- **Claimed scope (`TARGET.md` L37–42, `PROOF.md` Theorem 1 & Corollary 1.1):**
  - For every $3 \le m < n \le \lfloor \frac{4}{3}m \rfloor$, constructs a computable oracle $A \subseteq \{0, 1\}^*$ with $\mathrm{P}_{m\text{-maj}}^A = \mathrm{P}_{m\text{-tt}}^A = \mathrm{P}_{n\text{-tt}}^A$ and $\mathrm{P}_{(n+1)\text{-maj}}^A \not\subseteq \mathrm{P}_{n\text{-tt}}^A/\mathrm{poly}$.
  - Refutes $\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \implies \mathrm{P}_{\mathrm{btt}}^A \subseteq \mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$ for every $m \ge 3$ (proving Eq. (5) / Thm 14 is sharp at $m=2$) and extends Corollary 10's $\lfloor \frac{4}{3}k \rfloor$ gap chain to $\mathrm{P}/\mathrm{poly}$ for all $k \ge 3$.
  - Explicitly leaves open: uniform Eq. (4) ($\mathrm{P}_{3\text{-tt}}^A = \mathrm{P}_{2\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A = \mathrm{P}_{2\text{-tt}}^A$ for non-oblivious compressors), tightening $[\lfloor \frac{4}{3}m \rfloor, 2m]$, alternating gaps, and Chang's conjecture ($A \in \mathrm{NP}$). *(Echoes `watch-1`/`check-1`/`audit-1` non-blocking editorial note that `TARGET.md` L11 title and L2/L15 foreground Eq. (4) while L37–42 accurately scope the proof to §9 nonuniform questions.)*
- **Direct local script execution:**
  - `.venv/bin/python targets/beigel-tr98-026-bounded-query-gaps/verify.py`: Suites 1–5 `PASS`, `exit 0`.
  - `.venv/bin/python targets/beigel-tr98-026-bounded-query-gaps/notes/indep_check_check-1.py`: `PASS`, `exit 0`.

---

## Sources Checked & Exact Queries

1. **Local repo & targets check:**
   - `.venv/bin/python tools/novelty_grep.py targets/beigel-tr98-026-bounded-query-gaps/TARGET.md` → `0 lines across 0/1927 files` (latest AI-collection sweep snapshot at `2026-11-29T20:59:35Z` clean, `0` matches).
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Query `"bounded query" "TR98-026" "Beigel" "P/poly" "Chang"` → `0` hits on `TR98-026`, `Beigel`, or bounded-query `P/poly` gaps (`bounded query` returned `19` unrelated open crypto/LDC/query-complexity items; `P/poly` returned `17` unrelated entries; `Chang` returned `0` bounded-query hits).
3. **`lefttosolve.com` live API:**
   - Queries `search=Beigel`, `search=bounded query`, `search=truth-table` → `30` default top catalog entries each, `0` matching bounded-query hierarchy gaps.
4. **Zenodo & GitHub repositories:**
   - `https://zenodo.org/api/records?q="Gaps in Bounded Query Hierarchies" OR ("bounded query" "truth-table")&size=5` → `0` matching complexity papers.
   - `gh search repos "TR98-026" --limit 5` → `0` repositories; `gh search repos "bounded query hierarchies" --limit 5` → `0` repositories.
5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `'"bounded query hierarchies" OR ("Beigel" AND "truth-table")'` → `3` hits: `cs/0106037v1`, `cs/9910008v2`, `cs/9910002v1` (all Hemaspaandra–Hemaspaandra–Hempel).
   - `'("m-tt" OR "btt" OR "2-tt" OR "3-tt") AND ("Beigel" OR "bounded query" OR "P/poly")'` → `1` hit: `cs/0106037v1`.
6. **Citation graphs (Crossref, OpenCitations, Semantic Scholar) & Web Search:**
   - Crossref `https://api.crossref.org/works/10.1109/CCC.1999.766271` → CCC 1999 proceedings article metadata (`pp. 124-141`), no post-publication retraction/superseded journal DOI.
   - OpenCitations `https://opencitations.net/index/api/v2/citations/doi:10.1109/ccc.1999.766271` → `1` citing DOI: `10.1016/j.ic.2007.06.003` (Kosub–Wagner 2008).
   - Semantic Scholar `DOI:10.1109/CCC.1999.766271` → `citationCount: 2`:
     1. `10.1016/j.ic.2007.06.003` (*The boolean hierarchy of NP-partitions*, 2000/2008).
     2. Michael Nedzelsky (*Recursion Theory I*, *Archive of Formal Proofs*, 2008).
   - Web searches:
     - `"Gaps in Bounded Query Hierarchies" Beigel cited OR follows OR improved OR nonuniform`
     - `"P_{(m+1)-tt}" OR "P_{3-tt}" OR "bounded truth-table" "4/3" Beigel "P/poly"`
     - `"TR98-026" OR "Bounded Query Hierarchies" Beigel "m-tt" "nonuniform" OR "P/poly"`
     - `"The boolean hierarchy of NP-partitions" Kosub Wagner "TR98-026" OR "bounded query"`
     - `"Some connections between bounded query classes and non-uniform complexity" Amir Beigel Gasarch`

---

## Near-Misses & Why None Settle the Exact Statement

1. **Hemaspaandra, Hemaspaandra, & Hempel (`arXiv:cs/9910002v1`, `cs/9910008v2`, `cs/0106037v1`):**
   - Prove downward collapse translations $\mathrm{P}_{m\text{-tt}}^{\Sigma_k^p} = \mathrm{P}_{(m+1)\text{-tt}}^{\Sigma_k^p} \implies \mathrm{DIFF}_m(\Sigma_k^p)\mathrm{coDIFF}_m(\Sigma_k^p) = \mathrm{BH}(\Sigma_k^p)$ specifically for **$\Sigma_k^p$-oracles** ($k \ge 2$); orthogonal to arbitrary computable oracle separations of $\mathrm{P}_{(n+1)\text{-maj}}^A \not\subseteq \mathrm{P}_{n\text{-tt}}^A/\mathrm{poly}$ with $\mathrm{P}_{m\text{-maj}}^A = \mathrm{P}_{n\text{-tt}}^A$.
2. **Kosub & Wagner (*STACS 2000* / *Inf. Comput.* 206(5), 2008, `doi:10.1016/j.ic.2007.06.003`):**
   - Studies the Boolean hierarchy of $\mathrm{NP}$-partitions ($\mathrm{BH}_k(\mathrm{NP})$), not arbitrary-oracle $\mathrm{P}_{m\text{-tt}}^A$ vs. $\mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$ bounded-query gaps.
3. **Amir, Beigel, & Gasarch (*Structure in Complexity Theory* 1990 / *Inf. Comput.* 2003, *"Some Connections between Bounded Query Classes and Non-Uniform Complexity"*):**
   - Precedes `TR98-026` and shows $C_k^A \in \mathrm{FP}_{(k-1)\text{-T}}^X \implies A \in \mathrm{P}/\mathrm{poly}$; this is the earlier technique Beigel adapted for $m=2$ in `TR98-026` Theorem 14, not an extension to $m \ge 3$ or a $\lfloor \frac{4}{3}m \rfloor$ nonuniform gap separation.
4. **Nedzelsky (*Archive of Formal Proofs*, 2008, *Recursion Theory I*):**
   - Computability/recursion-theory formalization of Turing / $wtt$ / $tt$ reductions; unrelated to polynomial-time bounded-query hierarchies.

---

## Gaps / What Was NOT Covered

- **GitHub code search** (`gh search code "TR98-026"`) hit HTTP 429 (`try again in 81.8s`); `gh search repos` succeeded (`0` matches).
- **Semantic Scholar keyword search** (`"bounded query hierarchies"`, `"Gaps in bounded query"`) and **OpenAlex search** hit HTTP 429 (S2 DOI lookup for `10.1109/CCC.1999.766271` succeeded with `citationCount: 2`; works citing only `ECCC TR98-026` without the IEEE DOI may not appear in DOI-keyed S2/OpenCitations).
- **ECCC live search** (`eccc.weizmann.ac.il/search/`) failed with `ConnectionResetError` (`[Errno 54]`); primary `tools/.eccc_cache/TR98-026.pdf` and `notes/tr98-026-extract.md` were checked locally.
- **DBLP** blocked behind Anubis PoW (not bypassed), and paywalled *Information and Computation* (`10.1016/j.ic.2007.06.003`) full text was not downloaded.
