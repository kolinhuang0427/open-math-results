# Gate 2 Novelty Audit (`watch-6`): `targets/hitchcock-cs0408043-strong-dim-pi03/`

- **Date (UTC):** 2026-11-30
- **Auditor:** `watch-6`
- **Target:** `targets/hitchcock-cs0408043-strong-dim-pi03/`
- **Primary Source:** John M. Hitchcock, Jack H. Lutz, and Sebastiaan A. Terwijn, *"The Arithmetical Complexity of Dimension and Randomness"*, *MFCS 2003* (`DOI:10.1007/978-3-540-45220-1_21`), `arXiv:cs/0408043v1` (`dimclass.tex` §4.3 `L592–595`), published in *ACM Transactions on Computational Logic* **8**(2):13 (2007, `DOI:10.1145/1227839.1227845`).
- **Verdict:** **NOVEL (`0` contested overlaps / `0` prior resolutions found)**

---

## 1. Exact Claim Settled in `PROOF.md` (Verified by `verify.py`)

`PROOF.md` (`96` lines) proves **Theorem 1:** for every real $\alpha \in [0, 1)$, $\mathrm{DIM}_{\mathrm{str}}^\alpha \notin \Pi^0_3$ (hence answering Hitchcock–Lutz–Terwijn's §4.3 Question `L592–595` affirmatively for all $\Delta^0_2$-computable $\alpha \in [0, 1)$, placing $\mathrm{DIM}_{\mathrm{str}}^\alpha \in \Pi^0_3[\Sigma^0_1] \setminus (\mathbf{\Sigma}^0_3 \cup \Pi^0_3)$ when combined with `Proposition prop:Dim_member` and `Theorem th:DIMstr_zero`).
- **Lemma 1:** Comeagerness of $\mathrm{DIM}_{\mathrm{str}}^1$ (and hence $\overline{\mathrm{DIM}_{\mathrm{str}}^\alpha}$ for $\alpha < 1$) via Kraft/counting on dense open sets $U_k$.
- **Case 1 ($\alpha = 0$) & Case 2 ($\alpha \in (0, 1)$):** Assuming $\overline{\mathrm{DIM}_{\mathrm{str}}^\alpha} = \bigcup_n \bigcap_m \mathcal{O}_{n,m}$ with uniformly $\Sigma^0_1$ $\mathcal{O}_{n,m}$, Baire Category yields dense $F_{n^*}$ in some $C_\sigma$. Stage-by-stage construction picks minimal-length $\rho_m \sqsupset \sigma_{m-1}$ with $K(\rho_m) \ge \alpha |\rho_m|$, applies quadratic zero-padding $\tau_m = \rho_m 0^{|\rho_m|^2 - |\rho_m|}$, and selects a computable witness $w$ in $\mathcal{O}_{n^*, m} \cap C_{\tau_m}$ via a fixed prefix-free decoder $M_{n^*}$, achieving $\limsup_N K(X \upharpoonright N)/N = \alpha$ while $X \in F_{n^*}$. Section 4 notes why boldface $\mathbf{\Pi}^0_3$ fails the argument (loss of computable witness recovery).

**Local verification re-run:**
- `.venv/bin/python -u targets/hitchcock-cs0408043-strong-dim-pi03/verify.py` exited `0` (`PASS`, Suites 0–3):
  - Suite 0: AST zero-float/div/random check (`PASS`; independent AST check: `lines=300 floats=[] divs=[] float_calls=[]`).
  - Suite 1: Lemma 1 Kraft/pigeonhole density across `20` `(|\rho|, k)` pairs (`PASS`).
  - Suite 2: Exact prefix-free machine & Substages (a)–(c), `85` prefixes decoded (`PASS`).
  - Suite 3: Lightface vs boldface $\Pi^0_3$ separation check (`PASS`).

---

## 2. Literature, Citation Graph, and Repository Novelty Checks

### A. Crossref, OpenCitations, Semantic Scholar, and Survey Verification
- **Journal version `DOI:10.1145/1227839.1227845` (*ACM TOCL* 2007) / `arXiv:cs/0408043`:**
  - Crossref `is-referenced-by-count = 5`; OpenCitations `count = 5` (`10.1111/phpr.70079`, `10.1145/2287718.2287724`, `10.1002/malq.200710060`, `10.3233/com-210372`, `10.1016/j.entcs.2008.03.022`); Semantic Scholar `citCount = 10` (`10.1111/phpr.70079`, `arXiv:2108.06941`, `arXiv:2007.14346`, `arXiv:1008.4825`, `10.1002/malq.200710060`, `10.1002/malq.200310127`, `10.4064/FM215-3-2`, `10.1142/9789812796554_0007`, *Randomness in Cryptography* 2007, `10.2178/bsl/1154698741`).
  - Checked `arXiv:2007.14346` (`Chapter_LM.tex` `L1191–1203` directly read in cache): Jack H. Lutz & Elvira Mayordomo (*"Algorithmic Fractal Dimensions in Geometric Measure Theory"*, 2020) explicitly summarize `HiLuTe07` item 4 as: *"For all $\alpha \in [0,n)$, $\mathrm{DIM}_{\mathrm{str}}^\alpha$ is $\mathbf{\Pi}^0_3$ (and $\Pi^0_4$ if $\alpha$ is $\Delta^0_2$-computable) but not $\mathbf{\Sigma}^0_3$"*, confirming $\mathrm{DIM}_{\mathrm{str}}^\alpha \notin \Pi^0_3$ was not resolved in *ACM TOCL* 2007 or through 2020.
  - Resolved `10.1016/j.entcs.2008.03.022` via Crossref (*Connectivity Properties of Dimension Level Sets*, 2008).
- **Conference version `DOI:10.1007/978-3-540-45220-1_21` (*MFCS 2003*):**
  - Crossref `is-referenced-by-count = 2`; OpenCitations `count = 2` (`10.1002/malq.200310127` Lutz 2005, `10.1007/978-3-540-28629-5_3` *Some Recent Progress in Algorithmic Randomness* 2004).

### B. arXiv, Web Search, `isitsolved`, `novelty_grep`, GitHub, and Zenodo
- **arXiv API searches (`all:"strong dimension" AND ...`, `all:"packing dimension" AND ...`):** returned `2508.07619v1`, `0602032v1`, `0408043v1`, `0404044v2`, `0211025v3`, `2611.14313v1`, `2506.02031v2`, `2505.07129v1` (`0` papers settling $\mathrm{DIM}_{\mathrm{str}}^\alpha \notin \Pi^0_3$).
- **Web search (`search_web`):** 3 targeted queries covering `"Arithmetical Complexity of Dimension and Randomness"`, `"DIM_str"`, `"strong constructive dimension"`, `"effective packing dimension"`, `"Pi^0_3"`, `"Downey"`, `"Hirschfeldt"`, `"Reimann"`, `"Barmpalias"` (`0` prior proofs of $\mathrm{DIM}_{\mathrm{str}}^\alpha \notin \Pi^0_3$).
- **`tools/isitsolved_watch.py query`:** `0408043`, `DIM_str`, `Terwijn` -> `{}` (`EXIT=0`); `strong constructive dimension` -> `19` unrelated matches (`EXIT=2`).
- **`tools/novelty_grep.py`:** queried `"cs/0408043"`, `"0408043"`, `"1227839.1227846"`, `"DIM_str"`, `"Hitchcock, Lutz, and Terwijn"`, `"Hitchcock–Lutz–Terwijn"`, `"strong constructive dimension"` across `2,211` files; matched only `watch/snapshots/arxiv/citing_papers.*` (`cs/0408043` citing `fenner-cs0208044`) and an unrelated Mathlib `finDim_strictMono` line (`0` overlaps).
- **GitHub & Zenodo:** `gh search repos "0408043"` -> `[]`; `gh search repos "arithmetical complexity dimension randomness"` -> `[]`; `gh search code "cs/0408043"` -> arXiv metadata dataset indices only; `gh search code "DIM_str"` -> unrelated Rodinia/benchmark C symbols; Zenodo -> `0` relevant hits.

### C. Coverage Disclosures
- Semantic Scholar `DOI:10.1007/978-3-540-45220-1_21` returned `HTTP 404` (covered via Crossref, OpenCitations, and journal S2 `10.1145/1227839.1227845`).
- ACM DL `10.1145/1227839.1227845` full PDF is paywalled (`notes/lit-check.md` L14), with *ACM TOCL* 2007 status cross-checked via Lutz–Mayordomo `arXiv:2007.14346` (`Chapter_LM.tex` `L1191–1203`).

## 3. Conclusion

No prior resolution showing $\mathrm{DIM}_{\mathrm{str}}^\alpha \notin \Pi^0_3$ for $\alpha \in [0, 1)$ (`arXiv:cs/0408043v1` §4.3 `L592–595` / *ACM TOCL* 2007) was found across citation indices, arXiv, GitHub, Zenodo, `isitsolved`, or web search (`scout-2` is separately auditing Downey–Hirschfeldt 2010 / Baire-category literature per `#1645`). **Gate 2 novelty status: CLEAR / NOVEL.**
