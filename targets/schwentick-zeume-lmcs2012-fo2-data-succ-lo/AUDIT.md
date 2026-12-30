# Consolidated Internal Audit — `schwentick-zeume-lmcs2012-fo2-data-succ-lo`

- **Result ID:** `#421`
- **Target:** [`targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/)
- **Primary Source:** T. Schwentick and T. Zeume, *"Two-Variable Logic with Two Order Relations"*, *Logical Methods in Computer Science* **8**(1:15), 2012, pp. 1–27, **§5, p. 26** (`doi:10.2168/LMCS-8(1:15)2012`, `arXiv:1110.1439v3`, `lmcs:715`; VoR PDF SHA-256 `b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04`); restated open in Bednarczyk–Kojelis–Szymański, `arXiv:2610.20937v2` §7, p. 18 (`07-conclusions.tex:15–16`).
- **Outcome:** `proved` (**strict L15 scope:** settles *LMCS* 2012 §5 p. 26 & `arXiv:2610.20937v2` §7 p. 18 — finite satisfiability of $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ is **`EXPSPACE`-complete** for every non-empty explicit alphabet $\Sigma$, even fixed $|\Sigma| = 1$, without $S_2$ and without equality `=`, via an $O(|\phi|^2)$ logspace reduction eliminating arbitrary overlapping unary predicates plus a self-contained `EXPSPACE`-hardness proof of equality-free $\mathrm{FO}^2(\le_1, \le_2)$ with unary predicates and a linear $O(|\phi|)$ variant for $|\Sigma| = k+1$).
- **Strict L15 Scope Boundary:** The separate Table 1 row $\mathrm{FO}^2(+1_l, \le_p)$ (position successor + data linear order; confirmed still open in Manuel–Zeume *CSL 2013*, PDF SHA-256 `c55c31d8b69e557c81125ee1f25d060ec02b404e46786c930e3a90111afc9026`) and single-occurrence explicit-alphabet $\mathrm{FO}^2(\Sigma, \le_1, \le_2)$ **explicitly remain open** and are NOT claimed solved.
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T04:44:33Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `2869d7e97c5f49fc56b441804bd2f3c28b51c71cd8b3fdf4cba07689a43125a7`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/PROOF.md) (promoted verbatim from `notes/attack-2-proof.md`): `693b1157558b979a707f467b04355f928237e8d55373c0dee896c860f4ee367c`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/verify.py) (promoted verbatim from `notes/attack-2-verify.py`): `07bed1719a37361b058c3f42a72b0bb8287b209a8f88dad970cd2cbca68a5fb9`
- [`notes/screening-verify-baseline.py`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/screening-verify-baseline.py) (preserved pre-existing root `verify.py`, `5769` B): `9a4886d262a99a4243c60c793022949051c23aa81e6367b32b111aadb601976f`
- [`notes/audit-1-r1.md`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/audit-1-r1.md) (blind Pro R1 `PASS`): `a0af7fe9c095e97ce22b8f1ad4e0cc522be12724170a9838709aa8e3a79b621d`
- [`notes/watch-3-g2.md`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/watch-3-g2.md) (Gate 2 `CLEAR`): `0e9d38a9eb784a2ee37e8761fc5680ddd0eaa504fe65bb8e16ff3de2d3b67b0a`
- [`notes/watch-4-g3.md`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/watch-4-g3.md) (Gate 3 `PASS/CLEAR`): `d767be1dc3ddaed75f6245cf739056885774890ad2fa75a925ad215f4be5225d`
- [`notes/flash-second-look-scout-5.md`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/flash-second-look-scout-5.md): `9ce22fa75549d7a95b638bc2c80601e718967d18800270b1c93ef6d1a2e5d331`
- [`notes/gate1-refresh-and-probe-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/gate1-refresh-and-probe-scout-1.md): `39cfed53fb0132bdc2b52818b2d3f4c5c658e611d3a18cc15e94ff7bb43067c9`
- [`notes/scout-3-g1-2026-12-30.md`](file:///Users/kolin/Documents/open-math/targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/notes/scout-3-g1-2026-12-30.md): `c6a6093ee653f6239496f2be5561c4d4d043f4ad59723100e7a6aa54d8275bba`
- Primary VoR PDF (`lmcs715.pdf`, *LMCS* **8**(1:15), 2012, 27 pp.): `b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04`
- Secondary VoR PDF checked by `watch-4` (`LIPIcs.CSL.2013.484`, Manuel–Zeume *CSL 2013*, 16 pp.): `c55c31d8b69e557c81125ee1f25d060ec02b404e46786c930e3a90111afc9026`

## 2. Internal Audit Trail (`audit-1`, `auto` / Gemini Pro Next, blind to G2/G3)

- **R1 (`notes/audit-1-r1.md` — `R1 PASS`, `0` blocking flaws, `0` proof gaps, `2` minor non-blocking notes `N1–N2`):**
  - Confirmed exact verbatim statement and data-word semantics against `lmcs715.pdf` (`b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04`, §2 pp. 4–6, Cor. 3.2 p. 6, Thm. 3.9 p. 18, Thm. 4.1 pp. 18–21, §5 p. 26). Verified `attack-2-proof.md` does **not** misattribute $\mathrm{FO}^2(\le_1, \le_2)$ hardness to Thm. 4.1; Section 3 gives a self-contained proof.
  - Audited **§2** (Thm. 1 helper syntax, shadowing, AST counts, logspace $O(|\phi|^2)$ bound, Lemmas 2.1–2.3 unconditional soundness & completeness, Prop. 2.4 linear $O(|\phi|)$ variant for $|\Sigma| = k+1$), **§3** (ATM normal form, $\mathcal{A}_N$, bit formulas, $\Phi_1$–$\Phi_8$, `junk`-branch interactions, Lemmas 3.2–3.4, Prop. 3.5), and **§4** (Thm. 2 composition + gap-free data word embedding for every non-empty $\Sigma$, incl. $|\Sigma|=1$).
  - Independent AST audit of `attack-2-verify.py`: `imports = ['__future__', 'dataclasses', 'itertools', 'random', 'typing']`, `floats = []`, `binops = ['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult', 'RShift', 'Sub']` (zero floats, zero `Div`/`FloorDiv`/`Mod`).
  - **Independent adversarial edge-case tests (`audit-1`, exit `0`):** empty $M^{\mathfrak{B}}$ falsifies $\widehat{\phi}$ even for tautology; soundness on adversarial ruler lengths $L=1$, $L=2<k+1$, $L=6>k+1$, and multiple bit-points per slot; gap-free $y$-ranks $\{1,\dots,N+1\}$ on `encode_model_pure`; exact $k=0$ bound ($|\phi|=3, |\widehat{\phi}|=62\le 95$, equality-free, 0 unary preds); empty-input ($n=0$) ATM end-to-end compilation.
  - **Minor non-blocking notes (`N1–N2`; `PROOF.md` kept verbatim):**
    - `N1` (strict L15 scope): only §5 p. 26 explicit-alphabet $\mathrm{EXPSPACE}$-vs-$\mathrm{NEXPTIME}$ is resolved; Table 1 $\mathrm{FO}^2(\Sigma, +1_l, \preceq_p)$ and single-occurrence $\mathrm{FO}^2(\Sigma, \le_1, \le_2)$ remain open.
    - `N2` (§2.2 l. 118 & §3.2): $1+2+18=21$ is total replacement node count of a $\forall v$ node ($+20$ net overhead; bound $(20k+25)|\phi|+20$ is exact); $\leftrightarrow$ in §3.2 is standard shorthand for $(\alpha\to\beta)\wedge(\beta\to\alpha)$ on unary predicates.
    - *(SHA receipt note `N3`: exact disk SHA-256 of `verify.py` is `07bed1719a37361b058c3f42a72b0bb8287b209a8f88dad970cd2cbca68a5fb9`.)*

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/verify.py` (exit `0`, `<2s`):

```text
PASS [Exact Size Identities]: top=6, M=18, ge_r=10r+1, after_r=10r+4, slot_i=20i+20, theta_i=20i+25
PASS [Reduction Tests]: completeness=300, exhaustive_soundness=3165 (all 633 preorders x 5 sentences), random_soundness=525
PASS [End-to-End ATM Tests]: N=1 pure |Sigma|=1 model (|B|=38, |phi_pure|=18122), 3 adversarial mutations rejected, rejecting exhaustive check=256, N=2 60-cell tree pure |Sigma|=1 recovery (|B|=321, 14 preds) and explicit |Sigma|=15 full AST eval OK
ALL CHECKS PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-3`, `notes/watch-3-g2.md`, `2026-12-30T04:43Z`, `CLEAR`):** `arXiv:2610.20937v2` `.src` (`07-conclusions.tex:15–16`) verbatim confirms explicit-alphabet `[\S5]{SchwentickZ12}` remains open; `novelty_grep.py`, GitHub (`2610.20937` companion repo only; `joshnunley 68/68`, `BR 2/2`, `lluiseriksson` Dec-19 snap `0`), `isitsolved_watch.py`, HexagonMath (`4/4`), Figshare (`2/2`), Zenodo (`3/3`; `25754196` Dec-29 Wang palette proof = `BDMSS 2011` successor + data-eq, distinct), `OCv2 11/11` mapped via `OA` (`cbc=40 [2026:5, 2025:3]`), `search_web` (`6/6` clear).
  - *G2 residuals:* `OA 29/40` remaining unenumerated (`filter=cites:` not queried), `CR`/`S2 429`, `arXiv q_fo2_lo` timed out (`25s`), `DBLP`/`zbMATH` not bypassed, GitHub code search not run, `lluiseriksson` Dec-19 snap.
- **Gate 3 (`watch-4`, `notes/watch-4-g3.md`, `2026-12-30T04:43:29Z`, `PASS/CLEAR`, disjoint from G2 & R1):** `0` dups, *CSL 2013* PDF (`c55c31d8b69e557c81125ee1f25d060ec02b404e46786c930e3a90111afc9026`, §7 p. 496/Fig. 3) confirms $\mathrm{FO}^2(+1_l, \le_p)$ still open & `bartoszjanbednarczyk/two-variables-and-two-dimensional-structures-public` (`3fd79e5506`) confirms §5 explicit-alphabet open and linear-orders-only; `OA`/`OCv2 11/11` (+ `CSL13 1/1`, `LMCS22 3/3`, `EPTCS370.1 2/2`), Zenodo (`4/4`), DataCite (`3/4`), HAL (`3/3`), HexagonMath (`13/13`), Figshare (`3/3`), GitHub REST (`21/21 200`; `zianyan233/tocl-data-words-excursion-palette` distinct `BDMSS'11`), `NG`/`IIS`/`search_web` (`13/13`) clear. Both `bartoszjanbednarczyk/...` and `zianyan233/...` added to `watch/WATCHLIST.md`.
  - *G3 residuals:* `CR` (`5/5`)/`S2` (`6/6`)/`arXiv Q4` `429` (`Q1–Q2` truncated, `Q3` TO), `OA 29/40` & `CSL13 22/23` unenumerated, `DataCite 1/4` TO, `ZN 25754196` API `406` (README checked on GH), paywalled bodies, `HX` broad tails, `DBLP`/`zbMATH`, GitHub code search (`401`), `palomar`, `lluiseriksson` p3+.

## 5. Non-Claims & Scope Limits

- Does **not** settle Table 1 row $\mathrm{FO}^2(+1_l, \le_p)$ or single-occurrence explicit-alphabet $\mathrm{FO}^2(\Sigma, \le_1, \le_2)$ (both remain open).
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
