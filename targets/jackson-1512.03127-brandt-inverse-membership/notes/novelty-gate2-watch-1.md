# Gate 2 Novelty Receipt — `targets/jackson-1512.03127-brandt-inverse-membership/`

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-11-30T19:16:30Z`
- **Verdict:** **PASS (Gate 2 Novelty Clear)**
- **Target & Primary Source:** Marcel Jackson, *"Flexible constraint satisfiability and a problem in semigroup theory"*, `arXiv:1512.03127` (`RevisedPositive1in3SAT_May2025.tex` §6 `prob:kadourek` `L1362–1393`) / *Internat. J. Algebra Comput.* **35**(6), 771–821 (Sept 2025, `DOI:10.1142/S0218196725500225`), citing Jiří Kaďourek, *"On varieties of combinatorial inverse semigroups. I."*, *Semigroup Forum* **43** (1991), 305–330 (`DOI:10.1007/BF02574274`).
- **Open Problem Audited:** `prob:kadourek` (`L1391–1393`): *"Is membership in $\mathsf{V}_{\mathrm{fin}}(\langle B_2^1, \cdot, {}^{-1}\rangle)$ `NP`-complete?"* (Candidate `PROOF.md` settles **YES** via logspace many-one reduction from `3SAT` to finite combinatorial inverse semigroups + self-contained proof of Kaďourek 1991 Theorem 2.3; explicitly leaves companion plain-semigroup and semiring problems `prob:B21NP`, `problem:A21`, `prob:B21NPsemiring`, `prob:dualkadourek` open.)

---

## 1. Sources & Exact Queries Checked

1. **Primary Source Verification (`RevisedPositive1in3SAT_May2025.tex` `L1355–1405`):**
   - Verified verbatim `prob:kadourek` (`L1391–1393`), `pro:kadourek` (`L1363–1385`, `NP` upper bound via Kaďourek 1991 Theorem 2.3), and Jackson's explicit explanation (`L1387–1389`) that inversion proliferates tuples in $\mathbf{T}$ and blocks the plain-semigroup `NP`-hardness gadget.
   - Crossref confirms published journal version: `DOI:10.1142/S0218196725500225`, *IJAC* **35**(6):771–821 (`is-referenced-by-count: 2`), and `DOI:10.1007/BF02574274`, *Semigroup Forum* **43**(1):305–330 (`is-referenced-by-count: 5`).
2. **Local Competing-Repo & Snapshot Index (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "10.1142/S0218196725500225" "1512.03127" "Kadourek" "Kaďourek" "B_2^1" "pseudovariety membership"` across `2,182` snapshot files.
   - Result: `13` lines across `4/2,182` files, strictly `watch/snapshots/arxiv/` citation-sweep logs noting `1512.03127` citing `bulin-1406.6413` / `fortnow-2009`. Zero hits in `1337isnot1337/solved-conjectures`, `mathesis-papers/*`, or tracked competing repos.
   - Also ran `novelty_grep.py` on `"Brandt"` (`56` lines across `28/2,182` files — all unrelated graph/number-theory Brandt conjectures such as Erdős #1182, Erdős #128, Tunnell–Brandt).
3. **Live `isitsolved.com` Index (`tools/isitsolved_watch.py`):**
   - Queries: `"1512.03127"` (`{}`), `"Kadourek"` (`{}`), `"Brandt"` (`6` Erdős #1182 conjectures), `"inverse semigroup"` (`IIS-O-1379` finite identity bases, `IIS-C-0650` unrelated physics). Zero matches for `B_2^1` pseudovariety membership.
4. **Citation Graph Checks (OpenCitations & Semantic Scholar, 1991–Nov 2026):**
   - **Jackson (`10.1142/S0218196725500225`):** OpenCitations `1` citer (`10.1112/blms.70158` = `2411.05101`); Semantic Scholar `4` citers:
     1. Marcel Jackson (June 2026), *"Even harder pseudovariety membership problem"* (`arXiv:2606.23723v1`) — full `.tex` inspected: proves `DP`-hardness of plain semigroup $\mathsf{V}_{\mathrm{fin}}(\mathbf{B}_2^1 \times \mathbf{J}_k)$ ($k \ge 4$); `0` inverse-semigroup / Kaďourek results.
     2. Ham & Jackson (Nov 2026 v5), *"Finite model theory for pseudovarieties and universal algebra"* (`arXiv:2212.02653`) — full `.tex` inspected (`FOMembership8_final_final.tex` L188): explicitly still cites Jackson–Volkov's **26-element** involuted semigroup (with `1512.03127` noted at 10 elements in `PROOF.md`) as the smallest known `NP`-hard involuted-semigroup variety, confirming 6-element $\langle B_2^1, \cdot, {}^{-1}\rangle$ remains open.
     3. Alsulami & Jackson (*Bull. LMS* 2024, `arXiv:2411.05101`) — hypergraph equational decidability.
     4. Jackson & Zhang (*Semigroup Forum* 2021, `arXiv:2012.14513`) — subvariety continuum in $[\mathbf{B}_2^1, \mathbf{A}_2^1]$.
     *(Also checked S2 citer `arXiv:2602.18805v2` Drensky Feb 2026 — FBP survey.)*
   - **Kaďourek (`10.1007/BF02574274`, 1991):** OpenCitations `5` citers, Semantic Scholar `14` citers (`1995–2026`), including Gusev & Volkov (`arXiv:2312.01770`, May 2026 *IJAC*, `10.1142/S0218196726400084` — full `.tex` inspected: recalls Kaďourek's criterion in §3 to study FBP for $\mathrm{End}(\mathbf{C}_m)$ ai-semirings, not complexity of `V_fin(<B_2^1, ., ^-1>)`).
5. **arXiv, Zenodo, ECCC, GitHub & Web Search:**
   - arXiv API (`all:"pseudovariety membership"` -> only `2606.23723v1`; `all:"Brandt inverse monoid" OR all:"Brandt monoid"` -> 6 papers `math/0612498..2601.07116`, all verified unrelated; `all:"Kadourek" AND all:"Brandt"` -> `0`).
   - Zenodo API (`"pseudovariety membership"`, `"Brandt inverse"`, `"Kadourek"`): `0` hits.
   - ECCC (`Brandt+monoid`, `pseudovariety+membership`, `1512.03127`): `0` hits.
   - GitHub `gh search repos` (`"pseudovariety membership"`, `"Brandt monoid"`, `"1512.03127"`): `0` repos (`[]`).
   - Web Search: returns only `1512.03127` (plain semigroup `B_2^1` `NP`-hardness) and `2606.23723` (`DP`-hardness of $\mathbf{B}_2^1 \times \mathbf{J}_k$). Zero resolutions of `prob:kadourek`.

---

## 2. Near-Misses & Why None Settle `prob:kadourek`

- **Jackson (`arXiv:1512.03127` / *IJAC* 2025):** Proves `NP`-hardness only for the **plain semigroup** $\mathsf{V}_{\mathrm{fin}}(\langle B_2^1, \cdot\rangle)$ and membership in `NP` (`pro:kadourek`) for the inverse semigroup $\mathsf{V}_{\mathrm{fin}}(\langle B_2^1, \cdot, {}^{-1}\rangle)$, explicitly leaving `NP`-hardness of the inverse signature open (`prob:kadourek`, `L1387–1393`).
- **Jackson–Volkov (2010) / Ham–Jackson (`arXiv:2212.02653v5`, Nov 2026):** Establish `NP`-hardness for a 26-element (or 10-element) involuted semigroup pseudovariety, strictly larger than 6-element $\mathbf{B}_2^1$ and not combinatorial inverse `B_2^1`.
- **Jackson (`arXiv:2606.23723`, June 2026):** Proves `DP`-hardness of plain-semigroup pseudovariety membership for $\mathbf{B}_2^1 \times \mathbf{J}_k$ ($k \ge 4$), orthogonal to the inverse semigroup $\langle B_2^1, \cdot, {}^{-1}\rangle$.
- **Gusev–Volkov (`arXiv:2312.01770` / *IJAC* May 2026):** Applies Kaďourek's Theorem 2.3 structurally to finite basis questions for ai-semirings $\mathrm{End}(\mathbf{C}_m)$, not computational complexity of $\mathsf{V}_{\mathrm{fin}}(\langle B_2^1, \cdot, {}^{-1}\rangle)$.

---

## 3. Coverage Limits

- S2 `ARXIV:1512.03127` and `ARXIV:2212.02653` returned `HTTP 429` (mitigated via S2 `DOI:10.1142/S0218196725500225`, S2 `DOI:10.1007/BF02574274`, OpenCitations, Crossref, arXiv API, and direct `.tex` downloads of `2606.23723`, `2212.02653`, `2312.01770`).
- Paywalled publisher PDFs (*IJAC* 2025, *Semigroup Forum* 1991) were not opened directly; `RevisedPositive1in3SAT_May2025.tex` and Crossref metadata were verified directly.
- Does not cover unindexed offline/non-English manuscripts or private venues.
