# Consolidated Internal Audit — `jerabek-1305.4912-infindep-bases`

- **Result ID:** `#412`
- **Target:** [`targets/jerabek-1305.4912-infindep-bases/`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/)
- **Primary Source:** Emil Jeřábek, *"Rules with parameters in modal logic I"*, `arXiv:1305.4912v2` (`2015-04-03`, `modparami-rev.tex`, 4165 lines; *Annals of Pure and Applied Logic* **166**(9):881–933, 2015, `doi:10.1016/j.apal.2015.04.004`), §4.2 (ll. 3864–3880) & §5 Conclusion (`prob:infindep`, ll. 4152–4155). *(Note: pre-publish `TARGET.md` cited issue `166(11)`; corrected on publish to `166(9), pp. 881–933` per arXiv `journal_ref` and Jeřábek's CAS.cz page, as flagged in both G2 and G3 receipts.)*
- **Outcome:** `proved` (**YES** — complete unconditional positive resolution of `prob:infindep` for every cluster-extensible modal logic $L \in \mathrm{clx}$, for both multiple-conclusion and single-conclusion admissible rules, under the paper's standing assumption of countably infinite $\mathrm{Par} = \{p_n : n \in \omega\}$).
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T00:42:44Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status/citation update): `8cc17d311a56a4b71f1277f7ee05348fed9f11335a57e346f36b1b2b38fbcf2e`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/PROOF.md) (promoted verbatim from `notes/attack-3-proof.md`): `b9edff0b3b05319a1b76ff5204396d10bb6e9e07bb73eb6792f475ae63940a44`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/verify.py) (promoted verbatim from `notes/attack-3-verify.py`; no pre-existing root `verify.py`): `32292358be8d8db2a396f313521ff7a32825642eb6ceb7ce9a45e4110b7cc602`
- [`notes/audit-1-r1.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/audit-1-r1.md) (blind Pro R1 FAIL): `6705ac89885ff5966727cadfb099ed73b419c8f94029258f15140d2331c45bb6`
- [`notes/audit-1-r2.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/audit-1-r2.md) (targeted Pro R2 PASS): `5561c1edfb1044c0687aaf065bbd3cb7745d14909d96dc766c8241a47e26387b`
- [`notes/watch-1-g2.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/watch-1-g2.md) (Gate 2 `CLEAR`): `a257feb2738c3affc2c0a7bbcd4d0290637b518807bb5e8c3e75f2bd4a866bc3`
- [`notes/watch-2-g3.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/watch-2-g3.md) (Gate 3 `CLEAR`): `fb979b45920b635d2a49f99b41b0cb0784857adb0225e338b7aae08be1ffc4fe`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/scout-1-attack.md): `3f034f633037d4859e9f6abb1519bcd8349dd35aaa51e54e81978e131d45ec34`
- [`notes/scout-1-probe.md`](file:///Users/kolin/Documents/open-math/targets/jerabek-1305.4912-infindep-bases/notes/scout-1-probe.md): `1ec73d4028e157c1db7008e8cac45fc3618314a10551376c0adb1466231bd14b`

## 2. Internal Audit Trail (`audit-1`, `auto` / Gemini Pro Next)

1. **R1 (`notes/audit-1-r1.md`, `2026-12-29` — FAIL):** Audited pre-fix `notes/attack-3-proof.md` (`f65fa6f5994ef1befa4d2e39cd3cc1dc5e2681d84a10c5cda25f712574dcfd1f`) and `notes/attack-3-verify.py` (`390f66f091bd5bbd57cb6c1f463b36a6154820dce7b267fa7c898271b2ac3931`) line-by-line against `modparami-rev.tex`. Found the mathematical core sound across Case 0, Case I (Lemma 2.1, Lemma 2.2, Theorem 2.3 for both $B$ and $B_1$, incl. exotic finite-drop logics like $\mathrm{clx}_{\{\langle \mathrm{nr}\,3, 3\rangle\}}$), and Case II multiple-conclusion $B$ (Lemma 3.1, Theorem 3.2, Theorem 3.3). Flagged 1 surgical blocking defect and 4 minor nits:
   - **`B1` (blocking):** Case II single-conclusion basis $B_1 := B^\bot$ in the $i_0 = 1, k_0 \ge 1$ branch applied `def:emptyconc` to 1-conclusion rules, producing 2-conclusion rules $(\Gamma \mid\!\sim \psi, \bot)$, with aligned wording mismatches in Theorem 3.3 Steps 1–3.
   - **`N1`–`N4` (nits):** `N1` Lemma 2.2(2) antichain wording for $u \sim v$; `N2` Theorem 3.3 Type 7/8 `"proper"` vs `"strictly below"` and internal tp allowance; `N3` Theorem 3.3 Step 2 full $L$-step cycle + $P_{m+1}$-reduct note + $F_0 = \emptyset$ + Type 8 tail valuation; `N4` §4 prose count alignment with `verify.py`.
   - Also performed 48,338 independent finite-frame adversarial checks on Theorem 3.2(1) (`0` failures), Type 8 internal-tp edge case, and Type 8 superset-cluster trap.
2. **R2 (`notes/audit-1-r2.md`, `2026-12-29` — PASS):** Verified closure of **`B1`** and **`N1–N4`** with `0` blocking defects, `0` nits, and `0` regressions on final `PROOF.md` (`b9edff0b...`) and `verify.py` (`32292358...`). `B1` uniformly defines $\rho_{\mathrm{sc}} := (\Gamma \mid\!\sim \bot)$ if $\Delta = \emptyset$ and $\rho$ if $|\Delta| = 1$, and sets $B_1 := \{\rho_{\mathrm{sc}} : \rho \in B \setminus \{R_\bot\}\}$, verified across all 14 linear regimes (`349` truncated $B_1$ rules, strict `len(concls) == 1`, pairwise distinctness, and semantic $\sigma \iff \sigma_{\mathrm{sc}}$ checks on nonempty frames). *(Harmless micro-remark noted in R2 under `N1`: when $C_1 = \mathrm{nr}\,1$ and $w \notin X$, $w^\uparrow = X^\uparrow \cup \{w\} \supseteq \{u, v\}$ rather than $w^\uparrow = X^\uparrow$; $w < u, v$ holds identically in all cases.)*

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/jerabek-1305.4912-infindep-bases/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'math', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mod', 'Mult', 'RShift', 'Sub'] augops=['Add', 'BitAnd', 'BitOr'] fconsts=0 open_calls=1 nodes=8431
THM_3_2_PHI_R1_CHAR_OK n_le_3=12960 n_4=15 gen_32_1=46202
LEM_FUNNYFLA_K4_OK checks=176800
THM_2_3_NONLINEAR_PACKING_OK lifts=3036 dpcons=88400 countermodels=6
THM_3_3_LINEAR_4LAYER_OK gamma0=4272 bdy_k0_0=21 bdy_i0_0=672 lift_cyc=44 cex_models=8 b1_regimes=14 b1_rules=349
ALL_CHECKS_PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-1`, `notes/watch-1-g2.md`, `2026-12-30T00:26:38Z–00:29Z`, `CLEAR`):** Checked `novelty_grep.py` (6 queries, `0` relevant), `isitsolved_watch.py` (`0` relevant), `arXiv` queries & e-print `.tex` scans (`1905.13157v2` Part II `0` hits; `2612.29016` Lukashov Dec 2026 non-transitive $\mathsf{K}+\square^n\bot$ leaves independent bases open), Crossref (`cited=6`), OpenAlex `W1571731646` (`cbc=14`, `0` in `2025–2026`), `OCv2` (`6/6` mapped), HexagonMath, Figshare, Zenodo, HAL, GitHub API (`1337isnot1337/solved-conjectures`, `lluiseriksson`), Jeřábek's CAS.cz homepage & `/papers/` through 2026 (no Part III), and `8` `search_web` queries. `0` prior resolutions found.
  - *G2 residuals:* `S2`, OA `search` (`2/2`), and CR `10.48550/arXiv.1905.13157` returned `429`; `8` pre-2025 OA citations unindexed in `OCv2`/`CR` (`0` in `2025–2026`); paywalled VoR bodies (incl. Rybakov 2024 `10.1134/s0037446624010154`, Ghilardi 2024); `DBLP`/`zbMATH` and GitHub code search not queried; unquoted `arXiv` `cluster-extensible` tail (`156/176` non-LO, mitigated by `math.LO OR cs.LO` = `2/2`) and Zenodo unquoted token tail.
- **Gate 3 (`watch-2`, `notes/watch-2-g3.md`, `2026-12-30T00:26:52Z–00:30:30Z`, `CLEAR`, disjoint from G2 & R1):** Checked `targets/` & `RESULTS.md` (`0` matches), `novelty_grep.py` (`6/6`), `isitsolved_watch.py` live + exact snapshot scan across `5` files (`0` hits), Zenodo (`4/4` `0`), HAL (`4/4` `0`), HexagonMath snapshot (`7,081` works) + live API, Figshare (`3/3`), GitHub REST (`lluiseriksson`, `BoundlessResearch/OpenProblems`, issues/repos; no competing repos), `arXiv` abs (`1305.4912v2` & `1905.13157v2` latest), OA single-work (`W1571731646 cbc=14`, `0` in `2025–2026`; `W4206408917 cbc=4`, `2026:1`), Crossref (`upd=None` on both), `OCv2` (`6/6` Part I + `1/1` Part II = `7/7` resolved via OA), `12` live `arXiv` queries + `19` `.src` e-print scans (`0` prior resolutions), and `14` `search_web` queries. `0` prior resolutions found.
  - *G3 residuals:* `OA filter=cites:` `429` (`~8` Part I & `~3` Part II citers outside `OCv2`, incl. `2026:1` on Part II), `S2 /citations` `429` (`cc=11`), `DataCite` read timeout (`3/3`, `timeout=10`), `arXiv` `cluster-extensible` tail (`25/176`) & `admissible rules` LO (`10/21`), paywalled VoRs (`Rybakov 2024`, `Ghilardi 2024`, `Dzik–Kost–Wojtylak 2022`, `Balbiani–Gencer 2020`), `DBLP`/`zbMATH` and authenticated GitHub code search not queried.

## 5. Non-Claims & Scope Limits

- Applies to **countably infinite** $\mathrm{Par} = \{p_n : n \in \omega\}$ (Jeřábek's standing assumption, `modparami-rev.tex` ll. 399–400 & l. 3865); **uncountable** $\mathrm{Par}$ is not addressed or claimed.
- Finite-frame checks in `verify.py` support the syntactic/semantic lemmas and countermodel constructions; the general theorem is established by the written proof in `PROOF.md`.
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
