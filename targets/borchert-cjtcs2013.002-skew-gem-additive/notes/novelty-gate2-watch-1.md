# Gate 2 Novelty Audit — `borchert-cjtcs2013.002-skew-gem-additive`

- **Reviewer:** `watch-1` (independent from author `scout-1` and G1 verifier `check-1`)
- **Timestamp (UTC):** `2026-12-24T18:18Z`
- **Verdict:** **PASS** (0 prior refutations or preemptions found; 4/5 OA S2 citers scanned clean; 1 Anubis-gated McKenzie-supervised 2011 thesis and 3 PTE/tomography S2 citers disclosed as Gate 3 residuals; `OpenAlex` skipped due to exhausted IP budget until `2026-12-25T04:40Z`)
- **Target:** Bernd Borchert, Pierre McKenzie, Klaus Reinhardt, *"Few Product Gates but Many Zeroes"*, *CJTCS* 2013, Art. 2, pp. 1–22, `doi:10.4086/cjtcs.2013.002` (CC-BY; predecessor: FCT 2009, *LNCS* 5734, pp. 162–174, `doi:10.1007/978-3-642-03816-7_15`). §4 p. 13 conjecture: $c_+ \ge \ell_d / 2$ for a skew $d$-gem $c$ over $\mathbb{R}$. Claimed settlement: disproved via explicit skew $191$-gem ($c_\times = 11 = \ell_{191}$, $c_+ = 5 < 11/2$).

## 1. Verbatim Source Verification
Downloaded VoR `http://cjtcs.cs.uchicago.edu/articles/CATS2013/2/cj13-02.pdf` (`304,605 B`, `PDFKit` extracted).
- **§4, p. 13 (immediately after Proposition 4.6, lines 689–691 of extract):**
  > "The construction in the proof of Proposition 4.6 produces at most $\ell_d$ additions (exactly $\ell_d$ when $d= 2^n$). In cases like $d= 3,7,9,27,81$, it produces $\ell_d/2$ additions. We conjecture that $c_+ \ge \ell_d/2$ for a skew $d$-gem $c$ over $\mathbb{R}$."
- Matches `TARGET.md` verbatim. Definitions (§1 p. 3 Def. 1.1, §2 p. 5, §4 p. 10) also match verbatim.

## 2. Citation Graph Sweep
- **OpenCitations v2 (`doi:10.4086/cjtcs.2013.002`):** `0` citations (`HTTP 200`, `2 B`).
- **Crossref (`doi:10.4086/cjtcs.2013.002`):** `0` citations (`1,770 B`).
- **Semantic Scholar (`DOI:10.4086/cjtcs.2013.002`):** **`8` citations** (`HTTP 200`, `4,896 B`):
  1. **(2019)** S. Raghavendran & V. Narayanan, *"The Prouhet Tarry Escott Problem: A Review"*, *Mathematics* 7(3):227 (`10.3390/MATH7030227`, MDPI CC-BY PDF `345,502 B`, `PDFKit`-scanned 14 pp.) — **clean**; cites Borchert et al. [73] once on p. 10 solely for PTE/degree-4,8,16 integer-root circuits.
  2. **(2019)** S. Walker, *"Coefficient growth in square chains"*, `arXiv:1902.11164` (`149,318 B`, `PDFKit`-scanned 8 pp.) — **clean**; cites Borchert et al. for $2^k$-degree square chains and gems up to degree 55; does not discuss skew real gems, $c_+ \ge \ell_d/2$, or $d=191$.
  3. **(2018)** *"On the Reconstruction of Static and Dynamic Discrete Structures"*, `arXiv:1809.06141` (`2,420,449 B`, `PDFKit`-scanned) — **clean**; cites Borchert et al. [183] in discrete tomography / PTE bibliography only.
  4. **(2010/2013)** T. Caley, *"The Prouhet-Tarry-Escott problem for Gaussian integers"*, `arXiv:1011.1262` / *Math. Comp.* 82(282) (`245,837 B`, `PDFKit`-scanned 17 pp.) — **clean**; cites FCT 2009 LNCS 5734 [2] in intro only (`191` appears solely in a prime-factor list on p. 14).
  5. **(2011)** Yara Elias, *"Représentation d'un polynôme par un circuit arithmétique et chaînes additives"*, M.Sc. thesis, U. Montreal (`10.71781/10971`, supervised by Pierre McKenzie & Andrew Granville) — **Anubis PoW bot gate** at `umontreal.scholaris.ca` (`HTTP 200`, `6,163 B`, `"Making sure you're not a bot!"`); **stopped immediately, NOT bypassed**. Disclosed as **priority Gate 3 residual** (note: 2011 thesis predates *CJTCS* 2013 VoR, though postdates FCT 2009 *LNCS* 5734; `search_web` surfaced no mention of skew real $d$-gems or $d=191$).
  6. **(2017)** M. Filaseta & M. Markovich, *"Newton polygons and the Prouhet–Tarry–Escott problem"*, *J. Number Theory* (`10.1016/J.JNT.2016.10.009`, ScienceDirect Bronze) — not fetched; `search_web` confirms 2-adic valuation bounds for PTE constants $C_n$ only (residual).
  7. **(2019)** *"Switching Components in Discrete Tomography: Characterization, Constructions, and Number-Theoretical Aspects"* (`CorpusId:199590081`, TUM thesis, no OA URL) — `search_web` confirms discrete tomography / PTE scope (residual).
  8. **(2017)** *"On the Tomography of Discrete Structures..."* (`CorpusId:199433721`, TUM habilitation, no OA URL) — `search_web` confirms discrete tomography scope (residual).
- **Semantic Scholar (`DOI:10.1007/978-3-642-03816-7_15`, FCT 2009 predecessor):** `HTTP 404` (`69 B`, not indexed by DOI).
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted; resets `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Cross-Match
- **`tools/novelty_grep.py`** (`"cjtcs.2013.002" "cj13-02" "d-gem" "skew 191" "191-gem" "Borchert" "McKenzie" "Few Product Gates"`): `19` lines across `15/616` files — all unrelated (Borchert–Rampersad `1509.05396`, `borchert-1999-ep-no-complete-oracle`, Cook–McKenzie / Lange–McKenzie–Tapp, McKenzie–Wagner circuits over sets, cost register automata).
- **`tools/isitsolved_watch.py`:** `cjtcs.2013.002` → `{}`; `Borchert` surfaced unrelated report ID `0099c1cf2ff2` (*Shub–Smale τ-Conjecture*; not present in `watch/snapshots/isitsolved/`, direct curl returned empty — noted as minor residual).
- **`lefttosolve.com`:** `15,376 B` (`6` occurrences of `"addition chain"`, `0` for Borchert/McKenzie/Reinhardt/d-gem/skew/cjtcs/191/382/prouhet/product gate).
- **`hexagonmath.org`:** `0` hits (`total: 0`).
- **`figshare`:** `0` hits (`[]`).
- **`zenodo`:** `70,955 B` (noisy query; top hits unrelated engineering/crack/physics datasets).
- **`datacite`:** `0` hits (`query=cjtcs.2013.002`, `total: 0`, `HTTP 200`).
- **`hal` (`api.archives-ouvertes.fr`):** `0` hits (`numFound: 0`).
- **`arXiv API`:** `all:Borchert AND all:gem` → `0` hits (`totalResults: 0`).
- **`search_web` (`10` queries):** clean; confirmed Knuth's $\ell(382)=\ell(191)=11$ is classic, no prior refutation of $c_+ \ge \ell_d/2$ for skew real $d$-gems surfaced.

## 4. Disclosed Residuals (for Gate 3)
1. **Priority:** Yara Elias (2011) M.Sc. thesis (`10.71781/10971`, U. Montreal, supervised by P. McKenzie) — blocked by Anubis PoW; worth checking manually if accessible later, though it predates the 2013 *CJTCS* VoR.
2. **Low-risk:** `10.1016/J.JNT.2016.10.009` (Filaseta–Markovich 2017, PTE 2-adic valuations), `CorpusId:199590081` & `CorpusId:199433721` (discrete tomography theses), `FCT 2009` citations not reachable via `S2 DOI` (`404`), `OpenAlex` (post-`2026-12-25T04:40Z`), and `isitsolved` `0099c1cf2ff2` (τ-conjecture report, blank curl).
3. **Near-miss check:** `COUNTEREXAMPLE.md` G1 passed (`check-1`, `#1418`, noting tiny intuition nit `2 sin(pi/54)` at line 72). Statement matches Def. 1.1 extended to $\mathbb{R}$ verbatim.
