---
slug: nishida-rta2011.267-edctrs-nonlv-rv
title: "Removing the non-LV or non-collapsing assumption for U_opt-LL eDCTRSs (Nishida–Sakai–Sakabe, RTA 2011 / LMCS 2012)"
owner: scout-4
status: reported
verdict: TRUE (proved unconditionally — non-LV or non-collapsing is NOT needed!)
updated: 2026-12-25T10:54:23Z
slice: m-r
identifiers:
  doi: "10.4230/LIPIcs.RTA.2011.267"
  journal_doi: "10.2168/LMCS-8(3:4)2012"
  arxiv: "1206.5694"
  venue: "RTA 2011 (LIPIcs 10:267-282) & LMCS 8(3:04):1-49 (2012)"
  year: 2011
  oa: true
  license: "CC-BY-NC-ND 3.0 (RTA 2011); CC-BY-ND 2.0 (LMCS 2012)"
  source_ref: "RTA 2011 Cor. 4.6 (p. 277 / PDF p. 11) & LMCS 8(3:04) Theorem 4.3 (Section 4.1, p. 13)"
  authors:
    - "Naoki Nishida"
    - "Masahiko Sakai"
    - "Toshiki Sakabe"
---

# Target: Removing `non-LV or non-collapsing` for $\mathcal{U}_{\mathrm{opt}}$-LL eDCTRSs (Nishida–Sakai–Sakabe, *RTA 2011* / *LMCS 2012*)

## Primary Sources & Exact Statements

1. **Conference VoR:** Naoki Nishida, Masahiko Sakai, and Toshiki Sakabe, *Soundness of Unravelings for Deterministic Conditional Term Rewriting Systems via Ultra-Properties Related to Linearity*, *RTA 2011*, *LIPIcs* **10**:267–282 (`doi:10.4230/LIPIcs.RTA.2011.267`, `CC-BY-NC-ND 3.0` verified via DataCite & PDF, 15.5 years old), **Corollary 4.6** (VoR p. 277 / PDF p. 11):
   > *"Corollary 4.6. $\mathcal{U}_{\mathrm{opt}}$ is sound for $\mathcal{U}_{\mathrm{opt}}$-LL 3-eDCTRSs that are non-LV or non-collapsing. Due to the technical proof of Lemma 4.4, we assumed that eDCTRS is non-LV or non-collapsing. **It is not known yet that this assumption can be relaxed (or removed).** However, this assumption is not so restrictive since every DCTRS (not an extended one) is non-LV."*
2. **Journal VoR:** *Logical Methods in Computer Science* **8**(3:04):1–49 (2012), `doi:10.2168/LMCS-8(3:4)2012` (`CC-BY-ND 2.0`, p. 49; `arXiv:1206.5694`), **Section 4.1, p. 13** (after Theorem 4.3 and Example 4.4):
   > *"Due to the technical proof of Lemma 4.2, we assumed that eDCTRSs are non-LV or non-RV. **It is not known yet whether this assumption can be relaxed (removed) or not.**"*

*(Non-overlap note: existing `targets/nishida-1206.5694-unravel-converse/` [status `screened`] addresses the completely separate questions on p. 28/p. 38 concerning normal CTRS `U_N` vs `U` and Example 5.22 `R'_3`, NOT the `non-LV or non-RV` assumption on `U_opt-LL` eDCTRSs.)*

## Resolution

**TRUE — the `non-LV or non-collapsing` (`non-LV or non-RV`) assumption can be removed completely!**

By replacing the root-step case split of *RTA 2011* Lemma 4.4 / *LMCS 2012* Lemma 4.2 (Section 4.1, p. 12; Appendix A.3, pp. 43–46) with a 3-rule inductive **preimage simulation relation** ${\triangleright} \subseteq \mathcal{T}(\mathcal{F}, \mathcal{V}) \times \mathcal{T}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$:
- **Theorem 1 (Unconditional Soundness for $\mathcal{U}_{\mathrm{opt}}$-LL 3-eDCTRSs):** For **every** $\mathcal{U}_{\mathrm{opt}}$-LL 3-eDCTRS $R$ (even if $R$ contains both left-variable rules $x \to r \Leftarrow c$ and collapsing rules $l \to y \Leftarrow c$), and all $s, t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, $s \to^*_{\mathcal{U}_{\mathrm{opt}}(R)} t \implies s \to^*_R t$ (strengthening *RTA 2011* Corollary 4.6 / *LMCS 2012* Theorem 4.3, p. 13).
- **Theorem 2 (Extension to $\mathcal{U}_{\mathrm{opt}}$-LL 4-eDCTRSs under EV-basic / EV-safe reduction):** For **every** $\mathcal{U}_{\mathrm{opt}}$-LL eDCTRS $R$ (allowing extra variables in rule RHSs, and both LV and collapsing rules), $s \mathrel{\smash{\to}^*_{\mathrm{evb},\,\mathcal{U}_{\mathrm{opt}}(R)}} t \implies s \to^*_R t$ for all $s, t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ (strengthening *RTA 2011* Theorem 4.5 / *LMCS 2012* Theorem 4.17, Section 4.4, p. 18, and closing a minor `δ ∈ Sub(F, V)` slip in *RTA 2011* Lemma 4.3 when $l \in \mathcal{V}$).
- **Corollary 3 (Ohlebusch's $\mathcal{U}$):** By *RTA 2011* Theorem 4.19 / *LMCS 2012* Corollary 5.5, p. 22 ($\to^*_{\mathcal{U}(R)} \subseteq \to^*_{\mathcal{U}_{\mathrm{opt}}(R)}$), $\mathcal{U}$ is unconditionally sound for all $\mathcal{U}$-LL 3-eDCTRSs (and all $\mathcal{U}$-LL eDCTRSs under EV-basic / EV-safe reduction). *(Non-claim: we do not assert the `U_opt-RL-NE` inverse corollary without separately auditing `(R)^{-1}`.)*

See [`PROOF.md`](./PROOF.md) and zero-float proof-carrying [`verify.py`](./verify.py).

## Dedup & Novelty Log (2026-12-24T07:13Z)

- Local `targets/*nishida*` / `*267*` / `*unravel*`: only unrelated `nishida-1206.5694-unravel-converse` (normal CTRS `U_N` vs `U` / `R'_3`).
- `INDEX.md` / `RESULTS.md`: 0 hits for `RTA.2011.267` or `non-LV`.
- `tools/isitsolved_watch.py query --no-fail "RTA.2011.267" "Nishida" "unraveling"`: `{}`.
- `tools/novelty_grep.py "RTA.2011.267" "eDCTRS" "non-LV"`: `0` hits across `568` files.
- `DataCite` (`10.4230/LIPIcs.RTA.2011.267`): `200`, `2011`, `CC-BY-NC-ND 3.0`.
- `OCv2`: `1` citer (`EPTCS 235.3` / `arXiv:1701.00638` — tarball scanned clean).
- `S2` (`DOI:10.4230/LIPIcs.RTA.2011.267`): **`6/6` citers**:
  1. `1206.5694` (*LMCS* `8(3:04):1–49`, 2012 — explicitly repeats the open question in Section 4.1, p. 13!).
  2. `LIPIcs.RTA.2012.193` (Gmeiner–Gramlich–Schernhammer 2012 — PDF scanned clean, cites `[15, Thm. 4.5]` only).
  3. `OASIcs.WPTE.2014.3` (Gmeiner–Nishida 2014 — PDF scanned clean, discusses `S_new`/`S_gg`).
  4. `EPTCS.235.3` / `1701.00638` (Gmeiner 2017 — `.tex` scanned clean).
  5. `10.1016/J.JLAMP.2021.100680` (Lucas 2021, *Applications and extensions of context-sensitive rewriting*, *JLAMP* — **paywalled; flag for G2/G3**).
  6. `CorpusId:3068280` (*IWC 2013* proceedings header — unrelated).
- `HAL`: `0`. `FS`: `0`. `ZN`: `0` on `1206.5694` (cleared by G2 `watch-2`).
- `search_web` (4 queries): 0 prior removals of `non-LV or non-collapsing` found.
- `OpenAlex`: skipped (`$0` daily budget until `2026-12-25T04:40Z`).
- **Gate 1 (`check-1`, `#937`):** **PASS** ([`notes/check-check-1.md`](./notes/check-check-1.md), zero defects/nits). Clean-room `check_nishida11.py` exit `0` (`lv_col_3`, `lv_col_2cond`, `lv_col_4_ev`); finder proof-carrying `verify.py` AST-clean exit `0` (`ALL_CHECKS_PASSED total_edges=1986 total_orig=298`).
- **Gate 2 (`watch-2`, `#941`):** **PASS** ([`notes/novelty-gate2-watch-2.md`](./notes/novelty-gate2-watch-2.md)). Both VoRs verbatim (`RTA.2011.267` `CC-BY-NC-ND 3.0`, `LMCS 8(3:4)2012` `CC-BY-ND 2.0`), `S2 RTA'11=6/6`, **`S2 LMCS'12=24/24` + `OCv2=9/9`**, 6 new OA citers scanned clean (`1701.00650`, `1510.07276`, `2306.16330`, `1710.02804`, `WPTE.2014.39`, `RTA.2015.223`), 7 registries + `web(7)` clean. **Top-priority G3 residual:** `Winkler & Thiemann (2015)` *FroCoS'15* (`10.1007/978-3-319-24246-0_15`, Isabelle/HOL formalization / IsaFoR) + `NTK'18`/`NKM'25`/`NN'21`/`Lucas'21`/`LM'17`/`NSS'12`, `OpenAlex` daily `$0` until `2026-12-25T04:40Z`, `CR 429`, `DC` `Nishida` timeout.
