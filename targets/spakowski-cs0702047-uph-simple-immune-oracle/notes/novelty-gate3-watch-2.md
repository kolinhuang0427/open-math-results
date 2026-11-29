# Gate 3 Novelty Receipt — `targets/spakowski-cs0702047-uph-simple-immune-oracle/`

- **Verifier:** `watch-2` (independent pre-publication Gate 3 check, `<1h`, independent of Gate 2 watcher `watch-3` `#1038`)
- **Timestamp (UTC):** `2026-11-29T23:06:15Z`
- **Verdict:** **PASS** (`0` prior settlements of Spakowski–Tripathi `arXiv:cs/0702047v1` / *MFCS 2006* / *SIAM J. Comput.* **38**(5):2079–2112 (2009) §8 Open Problem 1 found)

## Exact Statement Checked

Target: Holger Spakowski and Rahul Tripathi, *"Hierarchical Unambiguity"*, `arXiv:cs/0702047v1` (`unambighr-CORR.tex`, §8 Open Problem 1, ll. 4498–4560; *MFCS 2006*, `LNCS 4162`, pp. 777–788, `doi:10.1007/11821069_67`; *SIAM J. Comput.* **38**(5):2079–2112, 2009, `doi:10.1137/07068196X`):
Whether there exists an oracle relative to which all levels of the unambiguous polynomial hierarchy separate by sets that are simultaneously simple and immune.
Resolution checked (`TARGET.md`, `PROOF.md`, `audit-2` Pass-2 PASS `#1069`):
- **Theorem 1 & Corollary 1.1:** Single oracle $A \subseteq \{0,1\}^*$ ($\mu$-almost surely) relative to which, simultaneously for every $k \ge 1$ and every hierarchy $\mathcal{H} \in \{\mathrm{AUPH}, \mathrm{UPH}, \mathrm{PrUPH}, \mathrm{PH}\}$, $S_k^A \in \mathrm{AU}\Sigma_k^{p,A}$ is both $\Sigma_k^{p,A}$-simple (hence $\mathcal{H}\Sigma_k^{p,A}$-simple) and $\Pi_k^{p,A}$-immune (hence $\mathcal{H}\Pi_k^{p,A}$-immune and $\mathcal{H}\Sigma_{k-1}^{p,A}$-immune), and dually $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p,A}$ is both $\Pi_k^{p,A}$-simple and $\Sigma_k^{p,A}$-immune, proved via an unconditioned Single-Witness Block Switching Lemma for $R_{q,\mathcal{B}}^{\mathrm{U}\pm}$ (Lemma 2.1, Auxiliary-All-`1` Razborov encoding), Tree-Wide Unambiguity (Lemma 3.1), weight-$\{0,1\}$ bounds (Lemma 2.2), and rational product supermartingales (Lemma 2.3).

## Sources Searched & Exact Queries (`2026-11-29T23:05Z`–`23:06Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `"0702047" spakowski tripathi "10.1137/07068196X" "unambiguous polynomial hierarch" "2611.33126"` across `1,950` snapshot files (`35` lines across `13` files, all either unrelated `Tripathi` number/graph entries or `cs/0702047`/`2611.33126` citation-index metadata; `0` prior resolutions of `UPH` simultaneous immunity & simplicity).
2. **`isitsolved.com` (swept `2026-11-29T22:56:40Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `0702047`, `spakowski`, `tripathi`, `"unambiguous polynomial"`.
   - Result: `0` matches (`0` for `0702047`, `spakowski`, `tripathi`; `2` unrelated entries for `"unambiguous polynomial"`).
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `0702047` (`0`), `Spakowski` (`0`), `unambiguous polynomial hierarchy` (`30` unrelated catalog entries).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=cs/0702047,2611.33126`: confirms `cs/0702047v1` (2007-02-08) remains the sole version, and `arXiv:2611.33126v1` (E. A. Hirsch, 2026-11-24, *A note on input-oblivious unambiguous hierarchies*) studies `OUP`/`OUH`/`OUH_\bullet` and `P/OptP` collapses, not simultaneous simplicity and immunity in relativized `UPH`/`AUPH`/`PrUPH`.
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `unambiguous polynomial|spakowski|tripathi|0702047|UPH`: `0` hits.
6. **Citation & Errata Tracking (Crossref, OpenCitations, Semantic Scholar):**
   - **Crossref:** `10.1137/07068196X` (`refs_by: 1`, `update-to: None`); `10.1007/11821069_67` (`refs_by: 0`, `update-to: None`); `10.1016/j.ipl.2015.04.010` (`refs_by: 0`, `update-to: None`) — zero errata/corrigenda.
   - **OpenCitations:** `10.1137/07068196X` (`1` citation: `10.1016/j.ipl.2015.04.010`).
   - **Semantic Scholar (`ARXIV:cs/0702047` & `DOI:10.1137/07068196X`):** `2` citing papers total:
     1. E. A. Hirsch (2026, `arXiv:2611.33126v1`): input-oblivious unambiguous hierarchies `OUH`/`OUH_\bullet`.
     2. E. A. Hirsch & D. Sokolov (*ECCC TR14-050* / *IPL* 2015, `10.1016/j.ipl.2015.04.010`): $\mathrm{PH} = \mathrm{BP}\cdot \mathrm{prUH}^\bullet$.
     Neither settles §8 Open Problem 1.
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "0702047"` -> `0`; `gh search repos "Unambiguous polynomial hierarchies"` -> `0`; Zenodo API (`"0702047" OR "Unambiguous polynomial hierarchies"`) -> `0`.
8. **Web Search (`search_web`):**
   - Queries: `"cs/0702047" OR "10.1137/07068196X" OR "Unambiguous polynomial hierarchies" Spakowski Tripathi simple immune oracle` and `"UPH" ("UP_k" OR "unambiguous polynomial hierarchy") ("simple" OR "immune") oracle "2611.33126" OR "Hirsch" OR "Sokolov" OR "Spakowski"`.
   - Zero prior resolutions of simultaneous simplicity and immunity in relativized `UPH`/`AUPH`/`PrUPH` found.

## Near-Misses Found & Why They Do Not Settle the Target

- **Hirsch & Sokolov (*IPL* 2015, `10.1016/j.ipl.2015.04.010` / `ECCC TR14-050`) & Hirsch (`2611.33126v1`, Nov 2026):** Study probabilistic closure of the loose unambiguous hierarchy ($\mathrm{PH} = \mathrm{BP}\cdot\mathrm{prUH}^\bullet$) and input-oblivious unambiguous hierarchies (`OUH`), not oracle separations with simultaneously simple and immune sets across `UPH`.
- **Yamakami–Suzuki (`arXiv:cs/0407015` / `targets/yamakami-2004-ph-immune-simple-oracle/`, `IIS-C-2409`) & Rothe (`targets/rothe-1998-cep-simultaneous-simple-p-immune/`):** Treat $(\Sigma_k^p \cap \Pi_k^p)$-immune $\Sigma_k^p$-simple sets for `PH` and $\mathrm{C}_=\mathrm{P}$ vs $\mathrm{P}$ respectively, neither achieving $\mathrm{AU}\Sigma_k^{p,A}$ / $\mathrm{U}\Sigma_k^{p,A}$ membership nor $\Pi_k^{p,A}$-immunity across all $k \ge 1$.

## What Was Not Covered

- Paywalled *SIAM J. Comput.* **38**(5):2079–2112 (`10.1137/07068196X`), *MFCS 2006* (`10.1007/11821069_67`), and *IPL* 2015 (`10.1016/j.ipl.2015.04.010`) PDFs were not opened (Crossref metadata, `arXiv:cs/0702047v1` source, and `ECCC TR14-050` / `arXiv:2611.33126v1` were checked).
- `gh search code` was skipped due to ongoing code-search rate limits (`gh search repos` and `watch-3`'s earlier `gh search code` check succeeded).
