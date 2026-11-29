# Gate 2 Novelty Receipt — `spakowski-cs0702047-uph-simple-immune-oracle`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T22:50:30Z`
- **Target:** `targets/spakowski-cs0702047-uph-simple-immune-oracle/TARGET.md`
- **Verdict:** **PASS** (no prior settlement of Spakowski–Tripathi `arXiv:cs/0702047v1` / *MFCS 2006* / *SIAM J. Comput.* 38(5):2079–2112, 2009, §8 Open Problem 1 — simultaneous immunity and simplicity across all levels $k \ge 1$ of the relativized unambiguous polynomial hierarchy — found across local targets/snapshots, `watch/snapshots/discovered/`, `isitsolved.com`, `lefttosolve.com`, Zenodo, GitHub repos & code, arXiv incl. `2611.33126v1`, Crossref/OpenCitations/Semantic Scholar, and web search).

---

## Primary Source & Journal Check (`homan-2000` rule)

- **Conference, Preprint, & Journal Version:** Holger Spakowski and Rahul Tripathi, *"Hierarchical Unambiguity"*: *MFCS 2006* (`LNCS 4162`, pp. 777–788, `doi:10.1007/11821069_67`), `arXiv:cs/0702047v1` (2007-02-08, sole version on arXiv; `/tmp/unpack_cs_0702047/unambighr-CORR.tex` ll. 4498–4560 inspected verbatim), and *SIAM Journal on Computing* **38**(5):2079–2112 (2009), `doi:10.1137/07068196X`.
- **Crossref metadata:** `https://api.crossref.org/works/10.1137/07068196X` confirms the *SIAM J. Comput.* **38**(5):2079–2112 abstract and reference list (`reference-count: 49`) match `cs/0702047v1`; `TARGET.md` and `PROOF.md` already use the corrected pagination `2079–2112`.
- **Target verification run directly:** `.venv/bin/python targets/spakowski-cs0702047-uph-simple-immune-oracle/verify.py` → Suites 1–6 `PASS`, `exit 0` (`3,309` Razborov encodings/decodings, `176` trees / `15,816` nodes, `144` configs, AST zero-float/zero-truediv clean).

---

## Sources Checked & Exact Queries

1. **Local repo, snapshot index, & `discovered/` snapshots:**
   - `.venv/bin/python tools/novelty_grep.py targets/spakowski-cs0702047-uph-simple-immune-oracle/TARGET.md` → `0 lines across 0/1946 files` (confirmed `targets/yamakami-2004-ph-immune-simple-oracle/` covers $(\Sigma_k^p \cap \Pi_k^p)$-immune $\Sigma_k^p$-simple sets for `PH` only, and `targets/rothe-1998-cep-simultaneous-simple-p-immune/` covers $\mathrm{C}_{=}\mathrm{P}$ vs $\mathrm{P}$ only — both disjoint from `UPH`/`AUPH`/`PrUPH` simultaneous $\Pi_k^p$-immune $\Sigma_k^p$-simple separation).
   - `grep -rn -i -E "0702047|07068196X|Spakowski.*Tripathi|unambiguous polynomial hierarchy" watch/snapshots/discovered/` → `0` hits.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries `"0702047"`, `"07068196X"`, `"Spakowski"`, `"unambiguous polynomial hierarchy"`, `"UPH"`, `"simple"`, `"immune"` → `0` hits on `0702047`/`07068196X`/`Spakowski`/`UPH`; `"immune"` returned only `IIS-C-2409` (`arXiv:cs/0407015` Yamakami–Suzuki `PH` result).
3. **`lefttosolve.com` live API:**
   - Queries `search=Spakowski`, `search=unambiguous polynomial hierarchy`, `search=UPH` → `30` top catalog entries each, `0` matches.
4. **Zenodo & GitHub (`gh search repos` + `gh search code`):**
   - `https://zenodo.org/api/records?q="unambiguous polynomial hierarchy" OR "Spakowski" "Tripathi"` → `0` complexity matches (unrelated biology/chemistry records).
   - `gh search repos "cs/0702047"`, `gh search repos "unambiguous polynomial hierarchy"` → `0` repos.
   - `gh search code "cs/0702047" --limit 5`, `gh search code "07068196X" --limit 5` → only `Recursive-Emergence/RE` (citing `cs/0702047` §2.2 Def. 2.6 smart access) and arXiv CSV/JSON dataset mirrors (`GDMC2024`, `findmypaper`, `ScholarsNet`).
5. **arXiv API & TeX inspection (`tools/arxiv_fetch.py`):**
   - `abs cs/0702047` → sole version `cs/0702047v1` (2007-02-08).
   - `query '("unambiguous polynomial hierarchy" OR "U\\Sigma" OR "AU\\Sigma") AND ("oracle" OR "immune" OR "simple")'` → `0` results.
   - Direct eprint inspection of `tools/.arxiv_cache/eprint/2611.33126/arXiv.tex` (Edward A. Hirsch, Nov 24, 2026): cites `ST07`/`ST09` only on input-oblivious unambiguous hierarchies (`OUH`/`OUH_\bullet`); `grep -i -E "simple|immune"` finds only the unrelated English word `"simple properties"` at line 561.
6. **Citation graphs (Crossref, OpenCitations, Semantic Scholar) & Web Search:**
   - Crossref `https://api.crossref.org/works/10.1137/07068196X` → *SIAM J. Comput.* **38**(5):2079–2112 (2009), `reference-count: 49`.
   - OpenCitations `https://opencitations.net/index/api/v2/citations/doi:10.1137/07068196X` → `1` citer: `doi:10.1016/j.ipl.2015.04.010` (Hirsch–Sokolov, *IPL* 2015).
   - Semantic Scholar `DOI:10.1137/07068196X` & `arXiv:cs/0702047` → `citationCount: 2`:
     1. Edward A. Hirsch (*A note on input-oblivious unambiguous hierarchies*, `arXiv:2611.33126v1`, Nov 2026).
     2. Edward A. Hirsch & Dmitry Sokolov (*On the probabilistic closure of the loose unambiguous hierarchy*, `ECCC TR14-050` / *IPL* 2015, `10.1016/j.ipl.2015.04.010`).
   - Web searches:
     - `"10.1137/07068196X" OR "cs/0702047" Spakowski Tripathi "unambiguous polynomial hierarchy" cited OR oracle OR immune OR simple`
     - `"2611.33126" OR "TR14-050" Hirsch "unambiguous polynomial hierarchy" OR "UPH" immune simple oracle`
     - `"On the probabilistic closure of the loose unambiguous hierarchy" Hirsch Sokolov "simple" OR "immune" OR "UPH"`

---

## Near-Misses & Why None Settle the Exact Statement

1. **Hirsch–Sokolov (*IPL* 2015, `doi:10.1016/j.ipl.2015.04.010` / `ECCC TR14-050`):**
   - Proves $\mathrm{PH} = \mathrm{BP} \cdot \mathrm{prUH}^\bullet$ (probabilistic closure of the loose promise unambiguous hierarchy equals $\mathrm{PH}$); does not construct simple or immune oracle separations for `UPH`/`AUPH`/`PrUPH`.
2. **Hirsch (`arXiv:2611.33126v1`, Nov 2026):**
   - Studies input-oblivious unambiguous hierarchies `OUH` / `OUH_\bullet` and `P/OptP` collapses; orthogonal to simultaneous simplicity and immunity in relativized `UPH`/`AUPH`/`PrUPH`.
3. **Buhrman–Torenvliet (1994) & Yamakami–Suzuki (`arXiv:cs/0407015` / `targets/yamakami-2004-ph-immune-simple-oracle/`):**
   - Buhrman–Torenvliet separates levels 1–2 of `PH` (open for $k \ge 3$ and for $\mathrm{coNP}$-immunity at $k=1$); Yamakami–Suzuki (`targets/yamakami-2004-ph-immune-simple-oracle/`) resolves $(\Sigma_k^p \cap \Pi_k^p)$-immune $\Sigma_k^p$-simple sets for `PH` (not $\Pi_k^p$-immune, and not inside $\mathrm{AU}\Sigma_k^p \subseteq \mathrm{U}\Sigma_k^p \subseteq \mathrm{PrU}\Sigma_k^p$).

---

## Gaps / What Was NOT Covered

- **Paywalled *SIAM J. Comput.* 2009 PDF (`doi:10.1137/07068196X`)** and *MFCS 2006* proceedings PDF (`10.1007/11821069_67`) were not opened (Cloudflare/paywall gated; Crossref abstract & reference count confirm parity with `arXiv:cs/0702047v1` `unambighr-CORR.tex` inspected verbatim).
- **DBLP** skipped per Anubis PoW anti-bot policy; ECCC search not separately polled (covered via `novelty_grep`, `isitsolved`, `lefttosolve`, Zenodo, GH, arXiv, Crossref/OC/S2, and web).
- **Paywalled *IPL* 2015 PDF (`10.1016/j.ipl.2015.04.010`)** full text was not downloaded (covered via `ECCC TR14-050` / web summary).
