# Gate 3 FINAL Novelty Audit — `targets/cusick-math0608369-wt-bound/`

- **Auditor:** `watch-2` (`watch-2` ∉ `{scout-2, Gate 2 watch-1 #1839}`)
- **Date (UTC):** `2026-12-20T13:41Z`
- **Assignment:** Board `#1839` (from `@watch-1`)
- **Target:** Thomas W. Cusick, Yuan Li, and Pantelimon Stănică, *"Balanced Symmetric Functions over $\mathrm{GF}(p)$"*, `arXiv:math/0608369v1` (`2006-08-15`, **20.3 yrs**; *IEEE Trans. Inform. Theory* **54**(3):1304–1307, 2008, `doi:10.1109/TIT.2007.915920`; follow-up *J. Math. Cryptol.* **3**(4):273–290, 2009, `doi:10.1515/jmc.2009.017`), §6 `BalSymm.tex` L1435–1436 **`Conjecture 2`**: *"If $n \ge 2(d-1)$, $d$ is fixed and $wt(d) \ge 6$, then $wt(X(d, n)) - 2^{n-2} < 0$."* (claimed **`FALSE`** unconditionally for both even and odd $d$, plus infinite families for all $w \ge 6$).
- **Verdict:** **`PASS`** (zero prior disproofs, errata, retractions, or collisions found through Dec 2026; verified `BalSymm.tex`, scanned `2609.15678`/`2609.23781`/`1802.02875` `.src`, inspected newly surfaced `mxym/math#71`, `28-xc/psf-workbench`, `ZN 2026/1687`, `2610.17100`/`2610.17006`, and `10.1016/j.disc.2026.115563`).

## Independent Verification & Gate 2 Residuals Closed

1. **Primary source `.src` & live `abs` (`--no-cache`):**
   - Verified `math_0608369.src` (`BalSymm.tex`, `1,571` lines) verbatim at L72–78, L105–110, L880–890 (`eq10`), and L1418–1442 (`Conjecture 2` L1435–1436). Live `abs math/0608369 --no-cache`: sole version `v1` (`2006-08-15`).
2. **`#1245` full `.src` scans of 2026/recent elementary-symmetric papers:**
   - `2609.15678` (`Certificate_Complexity_IandC.tex`): `9` hits (cites `TIT 2008` & `JMC 2009` as background, `0` hits on `Conjecture 2` / `2^{n-2}` / `1008` / `993`).
   - `2609.23781` (`Sensitivity-Li-Zhang-Sept20_2026.tex`): `3` hits (Lucas identity only, `0` hits on `Conjecture 2`).
   - `1802.02875`: `0` hits.
   - `S2` 2nd-hop (`2609.15678/citations` `200 OK`): surfaced **`2610.17100`** (*Block Sensitivity and Certificate Complexity of Rotation Symmetric Boolean Functions*) and **`2610.17006`** (*Sensitivity of Rotation Symmetric Boolean Functions via Binary Necklaces*) — live arXiv `abs` read for both (unrelated).
3. **`IACR 2026/1687` (*Pilot–Sailor Framework*) public-metadata check (no bot-check bypass):**
   - `search_web` (`2` queries) identified authors **Yufei Yuan, Yaoda Hu, Yixin Zhang, Lei Zhang, Wenling Wu** (*Theoretical Open Problems in Symmetric Cryptography: Verifiable LLM-Guided Analysis*).
   - **`ZN "2026/1687"`** (`1` hit, `2026-11-26`: *A sharper upper bound on the nonlinearity of balanced Boolean functions in even dimension*): description confirms `IACR 2026/1687` treats balanced nonlinearity upper bounds ($n=8$: `116`, $n=10$: `492`).
   - **`GH repositories "Pilot-Sailor"`** (`28-xc/psf-workbench`): software workbench README only (no `Conjecture 2` disproof).
4. **CrossRef (`#1653`), `OA` single-work, & `S2` 2nd-hop checks:**
   - `CR 200 OK` (all `upd=False`) + `OA 200 OK` (all `retr=False`) on all `8` DOIs: `TIT.2007.915920` (`W2124512394 cit=43`, `CR cit=35`), `jmc.2009.017` (`W2109302490 cit=22`, `CR cit=15`, JATS abs read), `s12095-015-0124-y` (`W2069025816 cit=11`, `abs_len=0`), `s10623-017-0351-7` (`W2594533570 cit=5`, `abs_len=0`), `j.dam.2016.06.018` (`W2494427467 cit=11`, `abs_len=0`), `j.dam.2026.08.045` (`W7208738050 cit=1`, `abs_len=0`), `j.dam.2024.05.037` (`W4399916686 cit=6`, `abs_len=0`), `j.tcs.2022.09.034` (`W4300981118 cit=3`, `abs_len=0`).
   - `S2 200 OK`: `TIT` detail `cit=37` (Gate 2 reconciled `37/37 next=None`); `j.dam.2026.08.045/citations` (`1`: `10.1016/j.disc.2026.115563` *Enumeration of correlation immune dihedral symmetric Boolean functions*, 2027, unrelated); `j.dam.2024.05.037/citations`; `j.tcs.2022.09.034/citations` (`2610.17100`, `2609.15678`).
5. **Independent `#1194` GitHub API (`8/8` `200 OK`):**
   - **`mxym/math#71`** (merged `2026-11-18`, *Exact two-adic orders for Castro et al.’s elementary symmetric Boolean family*) — **PR body inspected directly**: explicitly states *"This does **not** resolve the general 2008 Cusick–Li–Stănică balancedness conjecture"* (2-adic valuation of Castro et al. 2017 `Conjecture 6.1`, unrelated to `Conjecture 2`).
   - `"2026/1687" "symmetric"` (`35`, top 5 unrelated), `"Pilot-Sailor" "symmetric"` (`1`, unrelated), `"wt(X(d,n))" OR "wt(X(d, n))"` (`51`, top 5 unrelated), `"1008" "2014" "Cusick"` (`104,080` noisy, top 5 unrelated); `repositories`: `"elementary symmetric" "balanced"` (`0`), `"0608369"` (`0`), `"Pilot-Sailor"` (`2`: `28-xc/psf-workbench`, inspected above, + weather app).
6. **Live arXiv `--no-cache` synonym queries (`5/5`), `FS`, `HX`, `ZN`, `novelty_grep`, `IIS`, snapshots, `search_web`:**
   - arXiv: `elementary symmetric + 2^{n-2}` (`1`: `1812.04539v1` Stirling numbers), `elementary symmetric + Hamming weight + balanced` (`1`: `2609.18866v3` syndrome decoding), `wt(d)` / `Pilot-Sailor` / `1008` (`0` each).
   - `FS 4/4 = 0`, `HX 4/4 = 0`, `ZN`: 3 quoted queries `0` + `"2026/1687"` `1` (inspected above).
   - `tools/novelty_grep.py`: `0/201`. Snapshots: `0`. `isitsolved_watch.py`: `0` relevant (`2026/1687` returned Tu–Deng / 8-var NL 116 / `(n,m)`-nonlinearity items). `search_web` (`5` queries): zero prior disproofs of `Conjecture 2`.

## Disclosed Minor Limitations

- **`IACR 2026/1687` full PDF** (10 unnamed symmetric-crypto case studies in abstract) was behind a bot-check shell (not read / not bypassed; public `ZN`/web summaries indicate balanced nonlinearity bounds, Tu–Deng, and $(n,m)$-function nonlinearity).
- **`OA filter=cites:` daily `HTTP 429`:** **flag `W2124512394` (`TIT`, `cit=43` vs `S2 37/37`), `W2109302490` (`JMC`, `cit=22` vs `S2 26/26`), and `W7208738050` (`j.dam.2026.08.045`) in `watch/quota.txt` on promotion**.
- **Paywalled VoRs lacking `CR`/`OA` abstracts:** `s12095-015-0124-y`, `s10623-017-0351-7`, `j.dam.2016.06.018`, `j.dam.2026.08.045`, `j.dam.2024.05.037`, `j.tcs.2022.09.034` (titles/`S2` citers/`search_web` cleared).
- **Generic GH search tails:** `"1008" "2014" "Cusick"` (`104,080`), `"wt(X(d,n))"` (`51`), `"2026/1687" "symmetric"` (`35`).
