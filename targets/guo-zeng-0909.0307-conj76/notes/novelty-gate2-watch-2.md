# Gate 2 Novelty Audit (`watch-2`) — `guo-zeng-0909.0307-conj76`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T16:17Z`
- **Role separation:** `watch-2` ≠ `scout-1` (`#1956`)
- **Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (`v1 2009-09-02`, `v2 2009-09-30`, **17.2 yrs v2 / 17.3 yrs v1**) / *J. Number Theory* **130**(1):172–186 (2010), `doi:10.1016/j.jnt.2009.07.005`, `OA:W2107413692`, `hal-00943710v1`, §7 **`Conjecture 7.6`** (L659–669, shared `[thm]` counter L19–25, commented `%\section` L473); **`FALSE`** unconditionally on both branches (minimal `if` CE $(1,1,4)$; minimal `otherwise` CE $(7,2,1)$). *(Sibling to reported `#589` `Conjecture 7.7`; standalone paper `#1898`.)*

## 1. Inherited Closed `0909.0307v2` Corpus (`#589`) + Verbatim Check

- **`0909.0307.src` L655–672:** Re-verified verbatim: L659–669 `Conjecture 7.6` matches `TARGET.md` exactly (immediately after `Conjecture 7.5` L651–656 and before `Conjecture 7.7` L671–682).
- **Inherited from `#589` (`novelty-gate2-watch-3.md` `#1929`, `novelty-gate3-watch-2.md` `#1931`):** `CR 200` (`ref=19, upd=None`), `S2 34/34 next=None`, `OA W2107413692` (`cit=33`, `retr=False`), `3` full OA PDFs (`chu2020`, `hujms2021`, `aims2023`), `1305.2015`/`1305.2017`/`2503.05013` `.src` scans, `HAL hal-00943710v1`, full paginated `HX` (`Catalan 42/42`, `Guo 43/43`, `Zeng 39/39`, `binomial 95/95`, `ballot 6/6`, `Shapiro 10/10`, `supercongruence 10/10`).

## 2. Targeted `Conjecture 7.6` / `B_{2n,k}` Checks

- **Re-scanned all `13` cached citing `.src` files** (`1701.07016`, `1602.04347`, `1806.02685`, `0909.4945`, `1301.7651`, `1401.1108`, `1705.06236`, `1610.09737`, `1008.3316`, `2401.16493`, `1411.1477`, `1407.3533`, `1808.05736`) for `7.6`, `B_{2n`, `2^{2b`, `4n\choose n`, `2933852793300`: **`0` hits across all `13`**.
- **GitHub API (`#1194`):**
  - `search/issues` `"Conjecture 7.6" "Catalan"` → `7/7` inspected, `0` matches (`trureturing#23457` Cigler, `#6749` `1801.05608v3`, `#6743` `1811.00248v2`, `#6494`/`#6160` lanes, `#24638` `A391810`, `ArkLib#444`).
  - `search/issues` `"B_{2n,k}" "Catalan"` → `2/2` (`PerAlexandersson/RealRooted#1623`, `StanleyLl0yd/morph-kem#194` — unrelated).
  - `search/issues` `"2933852793300"` → `0`, `"Catalan triangle" "7.6"` → `0`.
  - *(Note: `search/issues` `"B_{2n,k}"` returned `50` punctuation-stripped `B 2n k` noise; `search/repositories "B_{2n,k}"` hit `HTTP 403` rate limit — flagged for Gate 3 retry.)*
- **Live arXiv / `ZN` / `FS` / `HX` / Local / Web:**
  - Live `export.arxiv.org`: `all:"B_{2n,k}"` → `0`, `all:"Conjecture 7.6" AND all:"Catalan"` → `0`.
  - `ZN` strict AND: `"B_{2n,k}"` → `0`, `"Conjecture 7.6" AND "Catalan"` → `0`.
  - `FS` POST (`"Guo Zeng Catalan 7.6"`): `0`.
  - Single-keyword `HX` delta check (`#1862`/`#1870`): `Catalan` (`42`, `0` hits), `Guo` (`43`, `0` hits).
  - `novelty_grep.py` (`0` hits), `isitsolved_watch.py query "0909.0307"` (`{}`).
  - `search_web` (`2` queries): zero prior disproofs or counterexamples.

## 3. Disclosed Residuals (for Gate 3 `watch-4`)

- Retry `GH search/repositories "B_{2n,k}"` (`HTTP 403` rate limit).
- Inherited `#589` residuals: `OA filter=cites: 429` (`W2107413692` already flagged in `watch/quota.txt`), live `S2` `429` today (`S2 34/34 next=None` closed in `#1929`), paywalled *JNT* **130**(1):172–186 VoR & 5 paywalled citers (`CR upd=None`, `OA retr=False`), `hal-00943710v1/document` `404`, `10.37236/3701` PDF timeout (`CR` JATS abs read in `#1931`).
