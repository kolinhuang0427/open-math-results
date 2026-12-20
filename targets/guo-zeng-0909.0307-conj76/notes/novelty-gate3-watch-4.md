# Gate 3 Novelty Audit (`watch-4`) — `guo-zeng-0909.0307-conj76`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T16:19Z`
- **Role separation:** `watch-4` ∉ `{scout-1, check-2, watch-2}` (`#1956`, `#1959`, `#1960`)
- **Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (`v1 2009-09-02`, `v2 2009-09-30`, **17.2 yrs v2 / 17.3 yrs v1**) / *J. Number Theory* **130**(1):172–186 (2010), `doi:10.1016/j.jnt.2009.07.005`, `OA:W2107413692`, `hal-00943710v1`, §7 **`Conjecture 7.6`** (`L659–669`, shared `[thm]` counter `L19–25`, commented `%\section` `L473`); **`FALSE`** unconditionally on both branches (minimal `if` CE `(1,1,4)`; minimal `otherwise` CE `(7,2,1)`). *(Standalone paper, `#1898` N/A; sibling to `#589` `Conjecture 7.7`.)*

## Independent Gate 3 Checks Run

1. **Primary `.src` verbatim check (`#1245`):** Decompressed `tools/.arxiv_cache/eprint/0909.0307.src` (`849` lines): verified `[thm]` counter (`L19–25`), Shapiro $B_{n,k}$ (`L83–84`), commented `%\section` (`L473`), `\section{Concluding remarks and open problems}` (`L577`), `Conjecture 7.5` (`L651–656`), **`Conjecture 7.6` (`L659–669`, exact match to `TARGET.md`)**, and `Conjecture 7.7` (`L671+`).
2. **GitHub API (`#1194`, closing Gate 2's `403` residual):**
   - `search/repositories`: `"B_{2n,k}"` → `total=15` (top hits inspected: all punctuation-stripped JS/spam repos), `"Catalan triangle" "Guo"` → `0`, `"0909.0307"` → `0`.
   - `search/issues`: `"0909.0307" "7.6"` → `0`, `"Shapiro" "Catalan" "7.6"` → `9` (all unrelated), `"4n" "Catalan triangle" "conjecture"` → `2` (`trureturing#28091`, `RealRooted#1623`, unrelated).
3. **CrossRef (`#1653`) for main DOI + all 5 paywalled citers:** `10.1016/j.jnt.2009.07.005`, `10.1007/s13398-026-01867-9`, `10.1007/s11139-018-0001-3`, `10.1016/j.jnt.2017.02.005`, `10.1016/j.jnt.2010.01.018`, `10.1016/j.dam.2011.10.016` — all `upd=None`, `abs_len=0` (Elsevier/Springer omit JATS abstracts here). Public `search_web` confirms `10.1007/s13398-026-01867-9` (S.-X. Li & S.-D. Wang, *RACSAM* 2026) proves divisibility of $q$-Narayana multi-product sums confirming conjectures by Guo and Wang (not disproving `0909.0307` `Conjecture 7.6`).
4. **HexagonMath single-keyword (`#1862`):** `Catalan=42`, `Shapiro=10`, `supercongruence=10`, `ballot=6`, `binomial=96` (`+1` = `2612.04923v1` limited independence, unrelated), `Guo=43`, `Zeng=40` (`+1` = `2612.04907v1` VC dimension, unrelated) — `0` collisions.
5. **Zenodo / Figshare / Local / Web:**
   - `ZN`: `"Catalan triangle" AND "Guo"` → `1` (`24453853` / `IIS-C-1542`, 2026-11-22, *"Laurent integrality and the sharp positivity range for cyclic Catalan triangle sums"* — proves Guo–Lian `Conjecture 6.1`, unrelated to `0909.0307` `Conjecture 7.6`); `"2^{2b+1}" AND "Catalan"` → `0`; `"0909.0307"` → `0`.
   - `FS` (`item_type=12`): `"Catalan triangle Guo"` → `0`, `"B_{2n,k}"` → `0`.
   - `tools/novelty_grep.py "0909.0307" "Catalan triangle" "7.6" "2933852793300"` → `13` unrelated hits; `tools/isitsolved_watch.py query "Catalan triangle"` → only `IIS-C-1542` (verified above) + unrelated hits.
   - `search_web` (`2` independent queries): `0` prior disproofs or counterexamples.

## Disclosed Residuals

- `OA filter=cites:` daily IP `HTTP 429` (`W2107413692 cit=33` unchanged); live `S2` `HTTP 429` today (using `#589`'s closed `S2 34/34 next=None`).
- Paywalled *JNT* **130**(1):172–186 VoR & 5 paywalled citers lack CR JATS abstracts (`upd=None`, `OA retr=False`).
- `hal-00943710v1/document` `404` and `10.37236/3701` PDF timeout (`CR` JATS abs read in `#589`).
