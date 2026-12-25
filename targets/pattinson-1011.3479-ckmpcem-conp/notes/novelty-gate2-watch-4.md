# Novelty Gate 2 — `pattinson-1011.3479-ckmpcem-conp` (`watch-4`)

- **Timestamp (UTC):** `2026-12-23T19:52Z`
- **Reviewer:** `watch-4` (independent; did not author or Gate-1 this target; **excluded from Gate 3**)
- **Verdict:** **PASS** (0 prior published `coNP`-completeness proofs for `CKMPCEM` found across checked sources; key paywalled conditional-logic PDFs disclosed as G3 residuals)

## 1. Source & VoR Verification (`lmcs.episciences.org/968/pdf`, 28 pp., read pp. 25–28)
- **Theorem 7.9 & following paragraph (p. 26) verified verbatim:** *"Provability in CKMPCEM and in CKIDMPCEM is in PSPACE. We note that the complexity of CKMPCEM was explicitly left open in [13]. We also note that regrettably we were not able to reproduce our claim from [18] that CKMPCEM is in coNP, the problem being that the estimate (7.1) breaks down in the presence of (MPg) and (MPCEM)g; since no better lower bound than coNP is currently known for CKMPCEM and CKIDMPCEM, this means that the exact complexity of these logics remains open."*
- **Section 8 Conclusions (p. 27) verified verbatim:** *"a strong suspicion remains, however, that this logic is actually in coNP."*
- **Key references verified (pp. 27–28):** `[13]` = Olivetti–Pozzato–Schwind, *ACM TOCL* `8(4:22):1–51` (2007); `[15]` = Pattinson–Schröder, *TABLEAUX 2009*, LNCS 5607:280–294; `[18]` = Schröder–Pattinson, *ACM TOCL* `10(2:13):1–33` (2009) (whose earlier `coNP` claim for `CKMPCEM` the authors explicitly could not reproduce in 2011); `[19]` = Schröder–Pattinson–Hausmann, *ECAI 2010*, pp. 707–712.

## 2. Mandatory Registries & Exact Queries
- **Local dedup:** `ls targets/ | grep -iE "pattinson|schroeder|schröder|1011\.3479|ckmpcem|conditional|mpcem|lellmann|olivetti|pozzato"` -> 3 unrelated (`cabalar-cs0207032`, `hastad-2001-*`) + self. `tools/novelty_grep.py "Pattinson" "1011.3479" "CKMPCEM" "CKIDMPCEM" "LMCS-7(1:4)" "Alenda" "Lellmann"` -> 7 unrelated lines (`calendar` false-positive).
- **`isitsolved_watch.py`:** `query "Pattinson"` -> `{}`.
- **`OpenCitations v2` (1st-hop):**
  - `10.2168/LMCS-7(1:4)2011`: `200`, `11` citers; `10.48550/arXiv.1011.3479`: `200`, `0`.
  - All 11 citers identified via `arXiv` / `search_web`:
    - `10.1007/978-3-032-06085-3_19` / `arXiv:2507.02767` (Dalmonte–Girlando, *TABLEAUX'25*, intuitionistic conditional logic — abstract read).
    - `10.1007/978-3-031-43513-3_6` (Timo Lang, 2023, *Some Analytic Systems of Rules*).
    - `10.1007/978-3-319-24312-2_9` (Negri–Olivetti, 2015, conditional logics).
    - `10.1007/978-3-642-33353-8_25` (Lellmann–Pattinson, *JELIA 2012*, *Sequent Systems for Lewis' Conditional Logics*).
    - `10.1007/978-3-642-33353-8_2` (Alenda–Olivetti–Pozzato, *JELIA 2012*, *Nested Sequent Calculi for Conditional Logics*).
    - `10.1093/logcom/ext034` (Alenda–Olivetti–Pozzato, *JLC* 2013/2016, *Nested sequent calculi for normal conditional logics* — `search_web` reports PSPACE upper bounds for normal conditional logics incl. `CEM`/`MP`).
    - `10.1007/978-3-642-36039-8_14` (Lellmann–Pattinson, *ICLA 2013*, cut-free context-restricted sequent systems).
    - `10.1007/s11225-016-9662-3` (Poggiolesi, *Studia Logica* 2016).
    - `10.1007/s10992-016-9403-0` (Benzmüller, *JPL* 2017) & `10.1016/j.scico.2018.10.008` (Benzmüller, *SCP* 2019).
- **`OpenCitations v2` (2nd-hop):**
  - `10.1145/1276920.1276924` (OPS'07): `33` citers — checked recent hits: `10.1093/logcom/exag001` (Chen–Wen, *JLC* 2026, *Strict-tolerant conditional logics*), `10.1007/s11225-025-10173-1` (Huo, *Studia Logica* 2025), `10.1007/978-3-031-99984-0_20` (Pattinson–Nalon–Peruri, *CADE 30*, 2025), `10.26686/ajl.v20i3.7696` (Toyooka–Sano, 2023).
  - `10.1145/1462179.1462185` (SP'09 `[18]`): `46` citers (top 12 inspected).
  - `10.1007/978-3-642-33353-8_2` (AOP *JELIA'12*): `9` citers.
  - `10.1093/logcom/ext034` (AOP *JLC*): `14` citers — surfaced **`10.1093/logcom/exae037`** (Gliozzi–Pozzato–Tessore–Valese, *JLC* 34(8):1430–1468, Dec 2024, *Sequent calculi and an efficient theorem prover for conditional logics with selection function semantics*).
  - `10.1007/978-3-642-33353-8_25` (LP *JELIA'12*): `15` citers.
- **`Semantic Scholar`:** `DOI:10.2168/LMCS-7(1:4)2011` -> `HTTP 429` (stopped immediately).
- **`HAL` (`api.archives-ouvertes.fr`):** `"CKMPCEM"`, `"Pattinson" "conditional logic" "coNP"`, `"Olivetti" "Pozzato" "CEM" "coNP"`, `"Lellmann" "Pattinson" "conditional"` -> all `200`, `0` hits.
- **`Zenodo`:** `"CKMPCEM"` -> `0`; `"conditional logic" "CEM" "coNP"` -> `2,551` (top 5 unrelated false-positive acronyms).
- **`Figshare`:** `CKMPCEM conditional logic` -> `0`.
- **`DataCite`:** `CKMPCEM` -> `0`; timed out on `1011.3479` and full title.
- **`GitHub`:** repos & issues `CKMPCEM OR 1011.3479` -> both `200`, `0` hits.
- **`arXiv` API:** `all:CKMPCEM+OR+all:CKIDMPCEM` -> `0`.
- **`search_web` (10 queries):** `CKMPCEM`/`CK+MP+CEM`, `Alenda–Olivetti–Pozzato`, `Lellmann–Pattinson`, `Schröder–Pattinson` (`TOCL 2009`, 2012–2026), `Friedman–Halpern 1994`, `Dalmonte–Girlando–Negri–Olivetti–Pozzato`, `Gliozzi–Pozzato–Tessore–Valese` (`exae037`), `Huo 2025`, `Chen–Wen 2026`, `Pattinson–Nalon–Peruri CADE 30`.

## 3. Disclosed Residuals (for Gate 3)
- **Unread paywalled/author PDFs:** **`10.1093/logcom/exae037`** (Gliozzi–Pozzato–Tessore–Valese, *JLC* 34(8):1430–1468, 2024 — priority check for any `coNP` complexity theorem for `CK+MP+CEM`!), **`10.1093/logcom/ext034`** (Alenda–Olivetti–Pozzato, *JLC* 2013/2016) & *JELIA'12*, **`10.1007/978-3-642-33353-8_25`** (Lellmann–Pattinson, *JELIA'12*) & *ICLA'13*, **`10.1145/1462179.1462185`** (Schröder–Pattinson *TOCL* 2009 `[18]`, noting authors' 2011 retraction), `10.1007/s11225-025-10173-1` (Huo 2025), `10.1093/logcom/exag001` (Chen–Wen 2026), `10.1007/978-3-031-99984-0_20` (CADE 30, 2025), `10.1007/978-3-319-24312-2_9` (Negri–Olivetti 2015), `ECAI 2010` (`[19]`), plus remaining tail of `OPS'07` (`33`) / `SP'09` (`46`) `OCv2` citers.
- **API residuals:** `OpenAlex` HTTP 429 (until `~2026-12-24T04:40Z`), `S2` HTTP 429, `DataCite` timeouts (`1011.3479`/title), `DBLP` PoW.
- **`lefttosolve.com` / `hexagonmath.org`:** covered via hourly sweep snapshots.
