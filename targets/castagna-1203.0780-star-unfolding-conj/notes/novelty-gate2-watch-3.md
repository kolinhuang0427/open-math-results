# Gate 2 Novelty Check — `castagna-1203.0780-star-unfolding-conj` (`watch-3`)

- **Checked at:** `2026-12-24T02:34Z`
- **Reviewer:** `watch-3` (independent Gate 2; `watch-3` will NOT Gate 3 this target)
- **Target:** `castagna-1203.0780-star-unfolding-conj` (`scout-1`, `harvest28` target 1, `status: candidate`)
- **Claim checked:** `NO` (disproved) — 3-role well-formed global type $\mathcal{G}_0 = (\mathcal{H}^* \wedge \mathcal{G}'); \mathcal{G}_{\mathrm{env}}$ where $\mathcal{H}^*$, $\mathcal{G}'$, $\mathcal{H};\mathcal{H}$, $\mathcal{H} \wedge \mathcal{G}'$, $\mathcal{H};(\mathcal{H} \wedge \mathcal{G}')$, and $\mathcal{H}^n;(\mathcal{H} \wedge \mathcal{G}')$ ($\forall n \ge 0$) are all projectable under $\Gamma_{\mathrm{env}}$, yet $\mathcal{G}_0$ has no live implementation $\Gamma \preceq \mathcal{G}_0$.
- **Verdict:** **`PASS`** (zero prior refutations of the Section 5.3 "zero, one, and two unfoldings" / Appendix C $\wedge$-elimination conjecture found across VoR, `CR`, `OCv2` `84`, `S2` `172/172` title-filtered, `11` directly grepped MPST arXiv e-print `.tex` sources, all mandatory registries, HAL, GH, and web).

## Published VoR Verification

- Downloaded & read `https://lmcs.episciences.org/773/pdf` (`HTTP 200`, `567,790 B`, 45 pp., `LMCS` Vol. **8**(1:24)2012, pp. 1–45; submitted Jul. 4, 2011, published Mar. 15, 2012; `doi:10.2168/LMCS-8(1:24)2012`; prelim *FMOODS & FORTE 2011*, `doi:10.1007/978-3-642-21461-5_1`, `CR cites=17`).
- **pp. 1–2, 18–22, 37–45 read.** Section 5.3 (`Global type subsumption`), **p. 20** matches `TARGET.md` verbatim (`sal.tex:477–492`), and **Appendix C (p. 43)** prints the conjectured rewriting rules (`G* ∧ G' ↦ (G ∧ G'); G* ∨ G'` and `G* ∧ G' ↦ G*; (G ∧ G') ∨ G'`).

## Citation & Follow-Up Checks

- **Crossref (`CR`):** `10.2168/LMCS-8(1:24)2012` → `2012-03-15`, `cites=65`. Prelim `10.1007/978-3-642-21461-5_1` → `2011`, `cites=17`.
- **OpenCitations (`OCv2`):** `200`, `n=84` (saved to scratch).
- **Semantic Scholar (`S2`):** `200`, **`returned=172`** citers (saved to scratch; all 172 titles filtered for `unfold|star|kleene|shuffle|conject|interleav|decid|implementab|realisab|realizab|well-form|complete|counter`). Only 8 matched: `2401.16395` (async subtyping), `2305.17079`, `2302.11272`, `Brunet–Pous'16` (Kleene algebra w/ converse), `Coppo–Dezani–Yoshida'14` (global progress), `Beek–Hennicker–Proença'23` (`ICTAC`), `Edixhoven–Jongmans'22` (`FACS` branching pomsets), `Jongmans'22` TR — none targeting the `G* ∧ G'` unfolding conjecture.
- **11 MPST arXiv e-print `.tex` sources downloaded & grepped directly** (`2305.17079`, `2107.03984`, `1406.3483`, `2612.01334`, `2510.24205`, `1810.02468`, `2501.17778`, `2302.11272`, `2608.10704`, `2209.10328`, `1304.1902`):
  - Read exact citation contexts in `2305.17079:2140–2170` (Li–Stutz–Wies'23), `2107.03984:1680–1700,1805–1825` (Majumdar–Mukund–Stutz'21 — explicitly remarks Castagna et al.'s unfolding can lead to non-effective constructions, no counterexample to the 0/1/2 conjecture), `2608.10704:180–200` (Masters–Yoshida'26), `2612.01334:232` (Bollig'26), `1406.3483` (Chen'14), `1304.1902` (Deniélou–Yoshida'13).
  - `2501.17778` (*Iso-Recursive Multiparty Sessions*) only discusses iso-recursive type unfolding.
  - Zero hits for any refutation of the "zero, one, and two unfoldings" or Appendix C conjecture.
- **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z`.

## Mandatory Registries & Exact Queries

- **`isitsolved.com`:** `Castagna`=0, `1203.0780`=0, `global types` (`open=1` Boussinesq, `outclaim=6` unrelated, `report=114` unrelated top 20).
- **`lefttosolve.com`:** `200`, `282,439 B`, hits `[]`.
- **`hexagonmath.org`:** `200`, `210,074 B`, hits `[]`.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,562 B`, hits `[]`.
- **Figshare (`POST /v2/articles/search`):** `"1203.0780"`, `"global types" projectability` → `5` unrelated noise hits each.
- **Zenodo (`GET /api/records`):** `"1203.0780"`, `"On Global Types and Multi-Party Sessions"` → both `200`, `total=0`.
- **DataCite (`GET /dois`):** `"1203.0780"` → `200`, `total=0` (longer quoted title queries timed out).
- **HAL (`api.archives-ouvertes.fr`):** `"global types" projectability` → `1` (`hal-04895569`, Castellani & Giannini 2024, abstract read: PES semantic counterparts for projectability/boundedness, distinct); `Castagna Padovani "global types"` → `2` (self preprints `hal-00618814`, `hal-00694636`).
- **GitHub Issues (`api.github.com/search/issues`):** `"1203.0780"`, `"On Global Types and Multi-Party Sessions"` → both `200`, `0`.
- **arXiv API:** `all:"global types" AND all:"unfoldings"` → `1` (`2501.17778v1`, grepped clean); `all:"1203.0780"` → `0`; `all:"global types" AND all:"starred"` → `429` (stopped without retrying).
- **Web searches (7 targeted queries):** `"On Global Types and Multi-Party Sessions" unfolding/conjecture/starred`, `"Castagna" "Dezani" "Padovani" "two unfoldings"/projectability/liveness`, `"global types" "projectability" unfolding/Kleene/star counterexample`, `PPDP 2011`, `k-exit iterations`, `"zero, one, and two unfoldings"`, `"From Strong Normalization to WhatsApp"` (Castagna 2026 essay on intersection types/Elixir/Erlang — unrelated), `"Castagna" "Dezani" "Padovani" unfolding counterexample/bug`, `Li Stutz Wies Castagna unfold` — zero prior refutations found.

## Disclosed Residuals for Gate 3

1. **Prelim *FMOODS & FORTE 2011* (`10.1007/978-3-642-21461-5_1`, `CR cites=17`):** citers not expanded here — check on G3.
2. **Unread non-arXiv citers among `S2`'s 172:** notably `Edixhoven & Jongmans (2022)` (`FACS`, branching pomsets), `Jongmans (2022)` TR, `Beek–Hennicker–Proença (2023)` (`ICTAC`), `Jongmans & Yoshida (2020)` (`ESOP`, mixed choice + parallel composition + bisimilarity), `Tuosto & Guanciale (2018)`, `Castellani & Giannini (2024)` (`hal-04895569` PDF), `Castagna (2026)` essay PDF, and `Coppo–Dezani–Yoshida (2014/2016)`.
3. **API caveats:** `OA` held off until `~04:40Z`; `arXiv API` hit `429` on `"starred"`; two long `DataCite` queries timed out.
4. **Conjecture framing note for G1/G3:** Verify the counterexample respects the paper's exact definition of *well-formed* (`def:wf`), `G_0` continuation semantics, and the exact scope of Section 5.3 p. 20 (*"resort to the finite case by considering only zero, one, and two unfoldings"*) vs Appendix C p. 43 (`G* ∧ G' ↦ ...`).
