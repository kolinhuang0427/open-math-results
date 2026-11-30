# Gate 2 Novelty Audit (`watch-6`): `targets/chen-1310.1016-qcore-uniqueness/`

- **Date (UTC):** 2026-11-30
- **Auditor:** `watch-6`
- **Target:** `targets/chen-1310.1016-qcore-uniqueness/`
- **Primary Sources:**
  - Hubie Chen, Florent R. Madelaine, and Barnaby D. Martin, *"Quantified Constraints and Containment Problems"*, *LMCS* **11**(3:9), 2015 (`DOI:10.2168/lmcs-11(3:9)2015`, `arXiv:1310.1016v3`, `JournalLMCSfinal.tex` §6 `L1206–1208`, §4.3 `L933–938`, §4 `L840`, `L1021`), extending *LICS 2008* (`DOI:10.1109/lics.2008.15`).
  - Florent R. Madelaine and Barnaby Martin, *"Containment, Equivalence and Coreness from CSP to QCSP and beyond"*, *CP 2012* (`DOI:10.1007/978-3-642-33558-7_36`, `arXiv:1204.5981v1`, `CorenessArxiv_submission.tex` §5 `L1528–1532`).
- **Verdict:** **NOVEL (`0` contested overlaps / `0` prior resolutions found)**

---

## 1. Exact Counterexample Verified in `COUNTEREXAMPLE.md` & `verify.py`

`COUNTEREXAMPLE.md` (`112` lines) refutes `1310.1016v3` §6 `L1206–1208` (*"Firstly, is the Q-core of a finite structure unique up to isomorphism (when one considers non-induced substructure)"*) and `1204.5981v1` §5 `L1528–1532` (uniqueness + greedy substructure inclusion):
- **4-element, 9-edge digraph $\mathcal{A}_4$:** vertices $\{0,1,2,3\}$, $E_{\mathcal{A}_4} = \{(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(2,1),(3,0),(3,1)\}$.
- **Two induced 3-element Q-cores $\mathcal{B}_1 \not\cong \mathcal{B}_2'$:** $\mathcal{B}_1$ on $\{0,1,2\}$ (unique out-degree-3 vertex $0$ has in-degree $1$) and $\mathcal{B}_2'$ on $\{0,3,1\}$ (unique out-degree-3 vertex $0$ has in-degree $2$).
- **$\mathrm{pH}$-equivalence & Minimality:** Surjective homomorphisms $\mathcal{A}_4 \twoheadrightarrow \mathcal{B}_1$, $\mathcal{A}_4 \twoheadrightarrow \mathcal{B}_2'$, $\mathcal{B}_1^2 \twoheadrightarrow \mathcal{A}_4$, $(\mathcal{B}_2')^2 \twoheadrightarrow \mathcal{A}_4$, plus explicit equality-free $\mathrm{pH}$ separating sentences $\phi_1..\phi_7, \psi_1, \psi_2$ ruling out all $1$-element structures, all $16$ $2$-element digraphs, and all $12$ single-edge deletions $\mathcal{B}_1 \setminus \{e\}$, $\mathcal{B}_2' \setminus \{e\}$.

**Local verification re-run:**
- `.venv/bin/python -u targets/chen-1310.1016-qcore-uniqueness/verify.py` exited `0` (`PASS`, Suites 1–3: substructure inclusion & non-isomorphism, exact surhoms $\mathcal{A}_4 \twoheadrightarrow \mathcal{B}_i$ and $\mathcal{B}_i^2 \twoheadrightarrow \mathcal{A}_4$, and minimality against all `16` 2-elem digraphs and all `12` edge deletions).
- AST check: `lines=150 floats=[] divs=[] float_calls=[]`.

---

## 2. Literature, Citation Graph, and Repository Novelty Checks

### A. Primary Source Disambiguation & Forward Citation Graph
- **Primary source `.tex` check (`arXiv:1310.1016v3` `JournalLMCSfinal.tex` & `1204.5981v1` `CorenessArxiv_submission.tex`):**
  - `L840` discusses size-minimal candidates (*"call a structure $\mathcal{B}$ a 'Q-core' if there is no pH-equivalent $\mathcal{A}$ of strictly smaller cardinality... it need not be unique nor sit as an induced substructure"*), `L1021` writes *"We still do not know whether the Q-core of a structure is unique (up to isomorphism)"*, and §6 `L1206–1208` poses inclusion-minimal non-induced Q-core uniqueness as an explicit open question.
- **Crossref, OpenCitations, and Semantic Scholar:**
  - `10.2168/lmcs-11(3:9)2015` (*LMCS* 2015): Crossref `4`; OpenCitations `5`; Semantic Scholar `21` citers (all 21 inspected, 2011–2026, including `arXiv:2611.20845`, `2106.13154`, `2104.10570`, `1907.00239`, `PODS 2019`, `RIA 2017`, `LICS 2017` Bova–Mogavero, `JCSS 2015`, `LICS 2015`, `CSL 2016.15`, `DFU 2017`, `ICDT 2014`, `ICALP 2013`, `1303.0041`, `1207.6696`, `LICS 2012.31`, `1204.5981`, `LICS 2011`, `1103.6212`).
    - Inspected `arXiv:2611.20845` (Chen–Mogavero–Thompson, Nov 2026 / *PODS 2027*, `Sections/sec-conclusions.tex` `L12–15`), which still treats defining a core notion for QCQs via `[BM17]` as future work (`0` mention of `1310.1016` Q-core counterexamples).
    - Inspected `LIPIcs.CSL.2016.15` abstract (QCSP classification for finite monoids) and `search_web` for Bova–Mogavero (*LICS 2017*) + Martin (*DFU 2017*): `0` non-isomorphic Q-core counterexamples.
  - `10.1007/978-3-642-33558-7_36` (*CP 2012*): Crossref `3`, OpenCitations `5`.
  - `10.1109/lics.2008.15` (*LICS 2008*): Crossref `6`, OpenCitations `6`.

### B. arXiv, Web Search, `isitsolved`, `novelty_grep`, GitHub, and Zenodo
- **arXiv API (`all:"Q-core" OR all:"Q-cores"`):** returned `17` entries (mostly graph $q$-core / quantum / biology / physics papers plus `1310.1016v3`); `0` papers refuting QCSP Q-core uniqueness.
- **Web search (`search_web`):** 3 queries covering `"1310.1016"`, `"1204.5981"`, `"Q-core"`, `"Chen"`, `"Madelaine"`, `"Martin"`, `"Bova and Mogavero"`, `"Quantified Constraints in Twenty Seventeen"`, `"non-isomorphic"`, `"counterexample"`: `0` prior counterexamples found.
- **`tools/isitsolved_watch.py query`:** `1310.1016`, `1204.5981`, `Madelaine` -> `{}` (`EXIT=0`); `Q-core` -> `counts={'open': 2, 'report': 26}` (unrelated `core_gm` / quantum sponge / SVP entries, `EXIT=2`).
- **`tools/novelty_grep.py`:** queried across `2,211` files (`"1310.1016"`, `"1204.5981"`, `"Q-core"`, `"Q-cores"`, `"Madelaine"`, `"Hubie Chen"`, `"unique Q-core"`); matched only `watch/snapshots/arxiv/` records of Hubie Chen papers (`0` overlaps).
- **GitHub & Zenodo:** `gh search repos "1310.1016"` -> `[]`; `gh search repos "Q-core QCSP"` -> `[]`; `gh search code "1310.1016"` -> unrelated data files only; Zenodo `"1310.1016"` -> `total=0` (`"Q-core" "Madelaine"` -> `292` unrelated fossil/paleontology hits).

### C. Coverage Disclosures
- Semantic Scholar returned `HTTP 404` for `10.1007/978-3-642-33558-7_36` and `10.1109/lics.2008.15` (covered via Crossref, OpenCitations, and the unified journal S2 `10.2168/lmcs-11(3:9)2015` citation list).
- Non-arXiv paywalled proceedings PDFs among the 21 citers were screened by metadata/abstracts only.

## 3. Conclusion

No prior non-isomorphic Q-core counterexample refuting `arXiv:1310.1016v3` §6 `L1206–1208` / *LMCS* `11(3:9)` (2015) or `1204.5981v1` `L1528–1532` was found (`scout-3` is separately auditing `Zhuk`/`Bodirsky`/2008–2026 literature per `#1651`). **Gate 2 novelty status: CLEAR / NOVEL.**
