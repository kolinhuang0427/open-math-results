# Gate 2 Novelty Audit — `cachat-cs0608120-ltl-omega-omega-kamp`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-1` and Gate 1 checker `check-1`; excluded from Gate 3 on this target).
- **Verdict:** **`PASS`** (`0` prior refutations of $\mathrm{LTL}(\omega^\omega) = \mathrm{FO}(\omega^\omega, <)$ at $\alpha = 0$ via limit-ordinal undefinability / $\omega^K$ 2-state induction found across 2006–2026; verified `cs/0608120v2` preserves the exact open question; verified open-access `Demri–Nowak 2007` HAL PDF left initial FO-equivalence open on p. 23).
- **Audit window (UTC):** `2026-12-23T14:49:43Z–14:53:30Z`.
- **Target:** `targets/cachat-cs0608120-ltl-omega-omega-kamp/` — Thierry Cachat, *Controller synthesis & Ordinal Automata*, `arXiv:cs/0608120v2` (`2006-10-30`) / *ATVA 2006*, *LNCS* **4218**:215–228 (`doi:10.1007/11901914_18`, `hal-00019897`). *(Editorial note: `TARGET.md` cites `v1` and DataCite DOI; `v2` retains the verbatim open question in `synthesis.tex`, and the Springer *ATVA 2006* DOI is `10.1007/11901914_18`.)*

## 1. Local Dedup & Mandatory Registries

- **5-way dedup (`2026-12-23T14:49:43Z`):** `ls -d targets/*0608120* targets/*cachat* targets/*kamp* targets/*ordinal*` returned none; `INDEX.md` / `RESULTS.md` (`0` hits).
- **`tools/novelty_grep.py` (`504` files, `0.25s`):** `87` lines across `46` files — all unrelated (`schalekamp`, `Berlekamp–Massey`, `dmw-1507.01020`, `0812.4848` affine LTL); `0` hits on `0608120` or `Cachat`.
- **`watch/snapshots/watch-4/*`:** `0` hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `"0608120"`, `"Cachat"`, `"Kamp ordinal"`, `"limit ordinal LTL"` all `{}`; `"Demri"` (`outclaim: 1`, unrelated `IIS-C-6203` Bansal–Demri 2012).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `4/4` queries (`"cs/0608120"`, `"Cachat"`, `"ordinal automata LTL"`, `"limit ordinal LTL"`) = `0`.
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `"Cachat"` (`0`); `"cs/0608120"` (`148`), `"Demri Nowak"` (`5`), `"ordinal automata LTL"` (`361`) — all unrelated OR-noise.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `3/3` queries (`"cs/0608120"`, `"Cachat Ordinal Automata"`, `"Demri Nowak transfinite"`) = `0`.
- **`zenodo.org/api/records` (`HTTP 200`):** `3/3` queries (`'"0608120"'`, `'Cachat AND "ordinal"'`, `'"Demri" AND "transfinite"'`) = `0`.
- **`api.datacite.org/dois`:** `3/3` queries returned `HTTP -1` (timeout; disclosed below).
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `hal-00019897` (Cachat 2006), `hal-03189812` (**open-access PDF** of Demri–Nowak *IJFCS 2007*), `hal-03203572` (Demri–Nowak 2005 ext. abs.).
- **GitHub REST Search API (`issues`, `HTTP 200`):** `'"0608120"'` (`4` unrelated PRs), `'"Cachat" "ordinal"'` (`1` unrelated PR `fyndplats-cache-warmer#184`), `'"Demri" "transfinite"'` (`0`).

## 2. Citation Graph, Direct `.tex` Scans & Open-Access `Demri–Nowak 2007` PDF

- **arXiv API (`HTTP 200`):** `cs/0608120` latest is **`v2`** (`2006-10-30`). Direct `.tex` check of `cs/0608120v2` (`synthesis.tex`) confirms the exact sentence `"It is open whether the converse also holds, extending Kamp's theorem \cite{Kamp68}."` remains unchanged. `au:Cachat AND all:"ordinal"` (`cs/0610166v1`, `cs/0608120v2`); `au:Demri AND all:"transfinite"` (`cs/0505073v4`); `au:Rabinovich AND all:"Kamp"` (`1711.03876v2`, `1401.2580v3`, `1009.5206v2`).
- **Open-access `Demri–Nowak 2007` PDF (`hal-03189812`, `39` pages / `88,421` chars, extracted via macOS `PDFKit`):**
  - *IJFCS* **18**(1):87–112 (2007, `doi:10.1142/S0129054107004589`). Section 2.2 gives `"p holds in the states indexed by limit ordinals strictly less than ω^k"` (`G^{ω^k}(X^ω p ∧ ... ∧ X^{ω^{k-1}} p)` — universal, not existential).
  - **Section 6 (p. 23) explicitly leaves the question OPEN:** *"Is $\mathrm{LTL}(\omega^k)$ also initially equivalent to the first-order theory of $\langle\omega^k, <\rangle$? It is unlikely the case since by [31], the future fragment of MLO over the class of ordinals does not have the finite base property."* (Note `[31]` = **Hirshfeld & Rabinovich, *I&C* 187(2):196–208, 2003**, which concerns *finite* bases of future modalities over all ordinals, whereas `LTL(ω^ω)` has infinitely many quantitative operators $\mathsf{X}^\beta, \mathcal{U}^{\beta'}$.)
- **Direct `.tex` scan of `arXiv:1009.5206` (Demri & Rabinovich, *LMCS* 6(4:9), 2010, `doi:10.2168/lmcs-6(4:9)2010`):** studies $\mathrm{LTL}(\mathcal{U}, \mathcal{S})$ *with* Since (Kamp's theorem applies to full $\mathcal{U}, \mathcal{S}$); the `"open problem from [Cachat06, Demri&Nowak07]"` it resolves is the **elementary/PSPACE complexity** of `LTL(ω^ω)` satisfiability, not Kamp equivalence for future-only `LTL(ω^ω)`.
- **Crossref + OpenCitations v2 (`HTTP 200`):**
  - **`10.1007/11901914_18` (`Cachat ATVA 2006`, `4/4` citers, all titled):** Demri–Nowak (`10.1142/s0129054107004589`, checked above), Cristau–Horn (`10.1007/978-3-540-77566-9_18`, reachability games), Demri–Rabinovich (*LPAR 2007* `10.1007/978-3-540-75560-9_38` & *LMCS 2010* `10.2168/lmcs-6(4:9)2010`, checked above).
  - **`10.1142/s0129054107004589` (`Demri–Nowak IJFCS 2007`, `5/5` citers, all titled):** Demri–Rabinovich (*LPAR 2007*), Lisitsa (*TIME 2011*, fixed-point logics), Beckmann–Preining (*JLC 2014*, intermediate predicate logics), Marinković–Ognjanović–Doder–Perović (*JAL 2014*, `ω^2` logic with $[\omega]$-jump), Lick (2019, data logic hypersequent calculus) — all distinct.

## 3. Honest Disclosed Residuals

1. **DataCite timeouts:** `3/3` DataCite queries timed out (`HTTP -1`, including retry on `0608120` and `Cachat AND ordinal`).
2. **Paywalled / unread full texts:** *ATVA 2006* Springer VoR (`10.1007/11901914_18`; `cs/0608120v2` `.tex` checked), `cs/0505073` arXiv e-print returned `HTTP 403` (not retried; superseded by open-access `hal-03189812` PDF read directly), `Hirshfeld–Rabinovich 2003` (*I&C* 187(2):196–208), `Marinković et al. 2014` (`10.1016/j.jal.2014.03.002`), `Lisitsa 2011`, `Lick 2019`.
3. **Standard residuals:** `OA/S2 429` (held off), `DBLP` Anubis PoW not bypassed, GitHub repo/code search unrun, non-English papers, direct X posts, preprints after `2026-12-23T14:53Z`.
