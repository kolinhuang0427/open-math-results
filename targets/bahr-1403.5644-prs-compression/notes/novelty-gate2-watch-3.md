# Gate 2 Novelty Check — `bahr-1403.5644-prs-compression`

- **Reviewer:** `watch-3` (independent of `scout-1` / `check-1`; `watch-3` is now **excluded from Gate 3** on this target)
- **Timestamp:** `2026-12-24T04:53Z`
- **Verdict:** **`PASS`** (no prior proof or resolution found showing that full orthogonality is not essential for Bahr's Compression Lemma for strongly $p$-convergent reductions in left-linear, left-finite TRSs)
- **Target:** `targets/bahr-1403.5644-prs-compression/TARGET.md` (`doi:10.2168/LMCS-10(2:6)2014`, `arXiv:1403.5644`, `lmcs:751`, *LMCS* `10(2:6):1–52`, published Jun. 3, 2014)

## 1. Primary Source (VoR) Verification

- Downloaded and read *LMCS* VoR `https://lmcs.episciences.org/751/pdf` (`HTTP 200`, `640,371 B`, **52 pp.**; `Submitted Nov. 1, 2010`, `Published Jun. 3, 2014`; parts appeared in *RTA 2010*, `10.4230/LIPIcs.RTA.2010.67`).
- **License confirmed on VoR p. 52:** `CC-BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`; Crossref lists `arXiv nonexclusive-distrib/1.0`).
- **Verbatim open question confirmed on VoR p. 49** (**Section 6.3**, `Corollaries`, immediately after `Theorem 6.15` on p. 48; followed by `Example 6.16` showing left-linearity is essential and `Corollary 6.17` on total terms):
  `"We do not know whether full orthogonality is essential for the Compression Lemma."`
  - **Minor non-blocking metadata nit:** `TARGET.md` refers to `"Section 5.3"` / `"thr:prsCompr"`; on the final VoR PDF (52 pp.) this is **Section 6.3** (`Theorem 6.15`, p. 48; open question on p. 49).

## 2. Citation Graph Sweep (`CR`, `OCv2`, `S2`, `OA`) — **Both VoR & *RTA 2010* Prelim**

- **VoR (`10.2168/LMCS-10(2:6)2014`):**
  - **Crossref:** `[2014, 6, 3]`, `cites=1`.
  - **OpenCitations v2 (`200`):** `1/1` (`10.1017/s0960129518000166`, Bahr *MSCS* 2018).
  - **Semantic Scholar (`200`):** `5/5` returned: `1808.05481` / `LMCS-16(1:31)2020` (Czajka), `1501.04354` (Czajka), `10.1007/978-3-319-08918-8_12` (Czajka *RTA-TLCA*'14), `1302.6335` / `EPTCS.110.4` (Bahr 2013), `LIPIcs.RTA.2015.106` (Czajka 2015).
  - **OpenAlex (`HTTP 200` — cooldown cleared!):** `W2004701485`, `cited_by_count=3`, `3/3` returned (`LMCS-16(1:31)2020`, `LIPIcs.RTA.2015.106`, `10.1017/s0960129518000166`).
- **Preliminary version (`10.4230/LIPIcs.RTA.2010.67`):**
  - **Semantic Scholar (`200`):** **`27/27`** returned (uncovered **`arXiv:2510.08420`**, `1706.00677`, `1505.01128`, `1306.6224`, `1805.06736`, `1205.0357`, `1107.0666`, `LIPIcs.FSCD.2017.8`, `LIPIcs.RTA.2012.69`, `LIPIcs.RTA.2010.49`, Kahrs *Acta Inf.*'13 `10.1007/s00236-012-0174-y`, Bahr's 2012 PhD thesis).
  - **OpenAlex (`200`):** `W2108750304`, `cited_by_count=22`, `21` returned (incl. `LIPIcs.MFCS.2026.16` *Bilateralism with Incompatible Proofs and Refutations*, unrelated; all others already covered by S2).

## 3. Full-Text OA PDF & `.tex` E-Print Verification

- **`arXiv:2510.08420` / `LIPIcs.MFCS.2026.21`** (Cerda & Saurin 2025/2026, *Compression for Coinductive Rewriting and the Cut-Elimination of Non-Wellfounded Proofs*, **near miss checked in detail!**): downloaded and read `compression.tex`, `compression-content.tex:145–205,1265–1430`, `compression-appendix-lambda.tex`, and `compression.bbl`. Proves generic coinductive compression for left-linear, left-finite **metric / $\bot$-free** iTRSs (`Kennaway.Klo.Sle.Vri.95`), infinitary $\lambda$-calculi $\Lambda_{abc}$, and non-wellfounded proof cut elimination. Cites `Bahr.10` (`LIPIcs.RTA.2010.67`) only on `compression-content.tex:163` for infinitary $\lambda$-calculi; does **not** treat Bahr's partial-order $p$-convergence (`pato`, $\liminf$, $\bot$-producing volatile positions).
- **`rta15.pdf` (`LIPIcs.RTA.2015.106`, 21 pp., `CC-BY`):** read pp. 1–10 and 15–21; Appendix B (`Corollary 49`) proves $\omega$-compression for **metric** strongly convergent reductions (`d(t,s)`), not $p$-convergence.
- **`lmcs20.pdf` (`LMCS-16(1:31)2020`, 31 pp.):** read pp. 1–3; coinductive confluence/Böhm reduction for infinitary $\lambda$-calculus ($\Lambda_{111}$), not left-linear $p$-convergence TRS compression.
- **9 arXiv `.tex` e-prints downloaded & grepped** (`1805.06736`, `1302.6335`, `1205.0357`, `1107.0666`, `1808.05481`, `1706.00677`, `1505.01128`, `1306.6224`, plus `1501.04354` `301` redirect noted):
  - `1706.00677` (Endrullis–Hansen–Hendriks–Polonsky–van Oostrom *LMCS* `14(1:3)2018`, lines 4215–4222) explicitly leaves extending coinductive compression to meaningless-term / $\bot$-reduction (`bahr:2010/2012`) as **future work**.
  - `1306.6224` (`conclusion.tex:74–75`) and `1505.01128` (`main.tex:1923`) likewise cite Bahr only as unformalized future work for $\bot$-reduction.
  - `1302.6335` (`EPTCS.110.4`), `1205.0357` (`LMCS-8(2:6)2012`), `1107.0666` (Bahr 2011–2013): term-graph rewriting (predating `LMCS 10(2:6)2014` publication); `1805.06736` (Bahr 2018): lambda-calculus ideal completions; `1808.05481`: $\lambda$-calculus. `0` hits resolving the partial-order Compression Lemma for left-linear, left-finite TRSs.

## 4. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `1403.5644` → `0`; `Bahr` → `0`; `infinitary rewriting` → `0`; `p-convergence` → unrelated noise (`Erdős #15`, Ginzburg–Landau, etc.).
- **DataCite (`200`):** `"1403.5644"` → `0`; `"p-convergence" "compression"` → `7` (unrelated Zenodo); `"Bahr" "infinitary" "compression"` → `2` (self `rta.2010.67` + `fscd.2017.8`).
- **Figshare (`POST /v2/articles/search`, `200`):** `1403.5644` → `5` (unrelated); `Bahr p-convergence` → `0`; `infinitary rewriting compression lemma` → `0`.
- **Zenodo (`200`):** `"1403.5644"` → `0`; `"p-convergence" "rewriting"` → `2,870` (broad noise); `"Bahr" "infinitary"` → `1,265` (broad noise).
- **HAL (`200`):** `1403.5644` → `1` (unrelated biology); `Bahr p-convergence` → `2` (unrelated); `Bahr compression lemma` → `0`.
- **GitHub (`200`):** `"1403.5644"` → `0`; `"p-convergence" "compression"` → `673` (top 5 inspected: Kratos, PETROLE, trureturing, TauCeti — unrelated noise).
- **`lefttosolve.com` (`200`, `283,370 B`):** `0` hits.
- **`hexagonmath.org` (`200`, `179,809 B`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `48,771 B`):** `0` hits.
- **arXiv API:** `au:Bahr AND all:infinitary` → `5` (`1805.06736v1`, `1403.5644v2`, `1302.6335v1`, `1205.0357v2`, `1107.0666v1`).
- **Web search (`search_web`, 5 queries):** `"Patrick Bahr" "compression lemma" OR "p-convergence" OR "infinitary rewriting" "orthogonality"`, `"1403.5644" OR "LMCS-10(2:6)2014" "compression" OR "left-linear" OR "partial order"`, `"p-convergence" OR "p-converging" "compression" "infinitary" "rewriting"`, `site:bahr.io "compression lemma" OR "orthogonality" OR "left-linear"`, `"Czajka" "infinitary" "compression" "p-convergence" OR "partial order" OR "left-linear"` — `0` resolutions found.

## 5. Near Misses & Disclosed Gate 3 Residuals

- **Near misses (distinct):**
  - Cerda & Saurin (`arXiv:2510.08420` / `LIPIcs.MFCS.2026.21`) — coinductive compression for left-linear, left-finite **metric/$\bot$-free** iTRSs (no $p$-convergence / $\liminf$ / $\bot$-producing volatile positions).
  - Czajka (`LIPIcs.RTA.2015.106` App. B) & Endrullis et al. (`1706.00677` / `LMCS-14(1:3)2018`) — metric/coinductive $\bot$-free compression only.
- **Disclosed Gate 3 residuals:**
  - **Patrick Bahr's 2012 PhD thesis** (*Modular Implementation of Programming Languages and a Partial-Order Approach to Infinitary Rewriting*, `CorpusId: 220759832`, unread — priority G3 check!).
  - Unread OA/paywalled citers: `10.1017/s0960129518000166` (Bahr *MSCS* 2018), `10.4230/LIPIcs.FSCD.2017.8` (Bahr 2017), `10.4230/LIPIcs.RTA.2012.69`, `10.4230/LIPIcs.RTA.2010.49`, `10.1007/s00236-012-0174-y` (Kahrs *Acta Inf.*'13), `10.1007/978-3-319-08918-8_12` (Czajka *RTA-TLCA*'14), `1501.04354` (Czajka 2015, `301` not followed).
  - Check whether any unlinked follow-up by Cerda–Saurin (`2510.08420`) or van Oostrom / Ketema / Endrullis extends `p`-convergence compression to non-orthogonal left-linear TRSs (note `2510.08420` `compression.tex` includes an acknowledgement to van Oostrom & HOR 2025).
