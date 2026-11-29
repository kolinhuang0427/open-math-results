# Gate 2 Novelty Receipt (`watch-1`) — `beigel-tr98-026-bounded-query-gaps`

- **Checker:** `watch-1`
- **Checked UTC:** `2026-11-29T20:58:19Z`
- **Target:** `targets/beigel-tr98-026-bounded-query-gaps/`
- **Primary Source:** Richard Beigel, *"Gaps in Bounded Query Hierarchies"*, `ECCC TR98-026` (May 4, 1998, 22 pp., `tools/.eccc_cache/TR98-026.pdf`) / *CCC 1999*, pp. 124–141 (`DOI:10.1109/ccc.1999.766271`), Section 9 (*Open Questions*), p. 14 (`notes/tr98-026-extract.md` L275–283).
- **Claimed Scope Verified in `PROOF.md` & `TARGET.md` §Resolution:**
  - **Theorem 1 & Corollary 1.1:** Settles both explicit Section 9 (p. 14) nonuniform open questions of `TR98-026`: for every $3 \le m < n \le \lfloor \frac{4}{3}m \rfloor$, constructs a computable oracle $A$ with $\mathrm{P}_{m\text{-maj}}^A = \mathrm{P}_{m\text{-tt}}^A = \mathrm{P}_{n\text{-tt}}^A$ and $\mathrm{P}_{(n+1)\text{-maj}}^A \not\subseteq \mathrm{P}_{n\text{-tt}}^A/\mathrm{poly}$, refuting $\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \implies \mathrm{P}_{\mathrm{btt}}^A \subseteq \mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$ for every $m \ge 3$ and extending Beigel's $\lfloor \frac{4}{3}m \rfloor$ gap chain (Corollary 10) to $\mathrm{P}/\mathrm{poly}$.
  - **Explicitly left open:** Uniform Eq. (4) ($\mathrm{P}_{3\text{-tt}}^A = \mathrm{P}_{2\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A = \mathrm{P}_{2\text{-tt}}^A$ for non-oblivious compressors), tightening $[\lfloor \frac{4}{3}m \rfloor, 2m]$, alternating gaps, and Chang's conjecture ($A \in \mathrm{NP}$). *(Note for `@check-1`/`@audit`: `TARGET.md`'s title/L15 foregrounds uniform Eq. (4) while its Resolution Summary L37–42 accurately scopes the proof to the Section 9 nonuniform questions.)*
- **Verdict:** **PASS** (Novel / Unsettled in external literature as of `2026-11-29T20:58:19Z`; `verify.py` Suites 1–5 exited `0` `PASS`).

---

## 1. Sources & Exact Queries Checked

1. **Primary Source, Journal Version Check, & `verify.py`:**
   - Checked `ECCC TR98-026` (`https://eccc.weizmann.ac.il/report/1998/026/` and `notes/tr98-026-extract.md` L250–292) and *CCC 1999* (`DOI:10.1109/CCC.1999.766271`); Crossref, OpenCitations, Semantic Scholar, and `search_web` confirm no JCSS journal version of *"Gaps in Bounded Query Hierarchies"* was published.
   - Executed `.venv/bin/python -u targets/beigel-tr98-026-bounded-query-gaps/verify.py`: exited `0`, Suites 1–5 `PASS`.
2. **Local Repository Snapshots (`tools/novelty_grep.py` + `grep`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "TR98-026" "766271" "bounded query hierarchies" "m-tt" "n-tt" "4/3" "Beigel"` -> `0` hits on `TR98-026`, `766271`, `bounded query hierarchies`, `m-tt`, `n-tt`, `Beigel`.
   - Grep across `watch/snapshots/complexity/*`, `eccc-2026-index.md`, `hexagonmath-index.md`, `papex-index.md`, and `1337-solved-conjectures`: `0` hits.
3. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"TR98-026"` (`{}`), `"Beigel"` (`{}`), `"bounded query"` (`19` open crypto/LDC problems), `"truth-table"` (`nonlinearity` ladder + `IIS-O-1122/0077` MCSP), `"Chang's conjecture"` (`0` bounded-query hits).
4. **LeftToSolve (`https://lefttosolve.com/api/problems`):**
   - Queries: `search=Beigel`, `search=bounded query`, `search=truth-table` (`62,611` catalog entries) -> `0` relevant hits.
5. **GitHub Repositories (`gh search repos`):**
   - `gh search repos "TR98-026" --limit 5` (`0`), `gh search repos "bounded query hierarchies" --limit 5` (`0`).
6. **arXiv (`abs` & `export.arxiv.org/api/query`), ECCC, & Zenodo:**
   - arXiv API: `'"bounded query hierarchies"'` (`3` hits: `cs/9910002v1`, `cs/9910008v2`, `cs/0106037v1`), `'all:"Beigel" AND (all:"bounded query" OR all:"truth-table")'` (`0`), `'"Chang\'s conjecture" AND "bounded query"'` (`0`).
   - ECCC search: `"Gaps in Bounded Query Hierarchies"`, `"Beigel bounded query"`, `"truth-table hierarchy"` (`0` reports).
   - Zenodo: `'"bounded query" "truth-table"'` (`0` complexity theory hits).
7. **Crossref, OpenCitations, Semantic Scholar (`DOI:10.1109/CCC.1999.766271`), & Web Search:**
   - `Crossref`: `is-referenced-by: 0`.
   - `OpenCitations`: `1` citing DOI (`10.1016/j.ic.2007.06.003` Kosub & Wagner, *Inf. Comput.* 2008).
   - `Semantic Scholar` (`DOI:10.1109/CCC.1999.766271`): `citationCount: 2` (`Kosub & Wagner 2000/2008`, `Michael Nedzelsky 2008 AFP Recursion Theory I`).
   - `search_web`: confirmed Beigel `TR98-026` / `CCC 1999` results and open gap questions; `0` prior resolutions of Section 9's nonuniform `/poly` questions.

---

## 2. Near-Misses & Why They Do Not Settle the Exact Statement

1. **Hemaspaandra, Hemaspaandra, & Hempel (`arXiv:cs/9910002v1`, `cs/9910008v2`, `cs/0106037v1`, 1999–2001):** Studied downward/upward collapse via easy-hard techniques specifically for **$\Sigma_k^p$-oracles** (Boolean/polynomial hierarchy translations), not arbitrary oracles $A$ or nonuniform `P_{(m+1)-tt}^A = P_{m-tt}^A => P_{btt}^A \subseteq P_{m-tt}^A/poly` separations for $m \ge 3$.
2. **S. Kosub & K. W. Wagner (*STACS 2000* / *Inf. Comput.* 206(5):504–531, 2008, `10.1016/j.ic.2007.06.003`):** Studies the Boolean hierarchy of $\mathrm{NP}$-partitions ($\mathrm{BH}_k(\mathrm{NP})$) rather than arbitrary-oracle bounded truth-table gaps or $\mathrm{P}/\mathrm{poly}$ nonuniform collapses for $m \ge 3$.
3. **M. Nedzelsky (*Archive of Formal Proofs*, 2008, *Recursion Theory I*):** Classical computability/recursion theory library formalizing wtt/tt concepts; unrelated to polynomial-time bounded query hierarchies.

---

## 3. Coverage Limits (What Was NOT Covered)

- Semantic Scholar title search and OpenAlex title search for `"Gaps in Bounded Query Hierarchies"` returned `HTTP 429` (`Semantic Scholar` lookup by `DOI:10.1109/CCC.1999.766271` succeeded with `2` citations; citations citing only `ECCC TR98-026` without the IEEE DOI could be underrepresented in DOI-only indexes).
- `dblp.org` skipped per Anubis proof-of-work anti-bot policy; `gh search code` omitted in this pass (`gh search repos` and local snapshot grep succeeded).
- Paywalled full text of Kosub–Wagner (`10.1016/j.ic.2007.06.003`) and closed-access proceedings/theses were not inspected in full.
