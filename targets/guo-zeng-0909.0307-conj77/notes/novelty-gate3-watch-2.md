# Gate 3 Final Novelty Audit (`watch-2`) — `guo-zeng-0909.0307-conj77`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T15:27Z`
- **Role separation:** `watch-2` ∉ `{scout-1, check-3, watch-3}`
- **Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (`v1 2009-09-02`, `v2 2009-09-30`, **17.2 yrs v2 / 17.3 yrs v1**) / *J. Number Theory* **130**(1):172–186 (2010), `doi:10.1016/j.jnt.2009.07.005`, `OA:W2107413692`, `hal-00943710v1`, §7 **`Conjecture 7.7`** (L671–682, shared `[thm]` counter L19–27, commented `%\section` L473); **`FALSE`** unconditionally at $(n,r,s)=(6,3,4)$ and for all odd $r\ge 3$, even $s>r$ at $n=6$. *(Standalone paper; not a multi-paper conjecture-bank series `#1898`.)*

## 1. Primary `.src` Verification & Gate 2 Residual Closures

- **`0909.0307.src` (gunzipped, 849 lines / 33,076 B):** Re-verified verbatim: L19–27 shared `[thm]` counter, L83–84 $B_{n,k}:=\frac{k}{n}\binom{2n}{n-k}$, L473 `%\section{Some miscellaneous results}`, L577 `\section{Concluding remarks and open problems}`, L671–682 `Conjecture 7.7` matches `TARGET.md` exactly.
- **Closed all 4 Gate 2 `GH search/issues` `HTTP 403` residuals (`#1194`, all `200 OK`):**
  - `"0909.0307"` → `0`
  - `"Catalan triangle" "Guo"` → `1` (`the-omega-institute/trureturing#23776`, closed — Qi–Guo / OEIS `A198631`, unrelated; body read via REST)
  - `repo:facebookresearch/atlas-lean "Catalan triangle"` → `4` (`#6700`, `#11905`, `#10915`, `#8146` — ALL 4 bodies read via REST, `0` hits on `0909.0307`/`7.7`/`B_{n+1,k}`/`Guo`/`Zeng`)
  - `repo:the-omega-institute/trureturing "Catalan triangle"` → `5` (`#23776`, `#25120`, `#28091`, `#8645` [Brietzke Conj. 15], `#45139` [Wirdane Youssouf cyclotomic Catalan] — ALL 5 bodies read via REST, `0` hits on `0909.0307`/`7.7`/`B_{n+1,k}`)
  - `"0909.0307" OR "jnt.2009.07.005" repo:1337isnot1337/solved-conjectures` → `0`
  - `GH search/repositories`: `"Catalan triangle" "congruence"` → `0`, `"jnt.2009.07.005"` → `0`.
- **Re-scanned `1305.2015`, `1305.2017`, and live synonym-shift arXiv hit `2503.05013` (`.src`, `--no-cache`):**
  - `1305.2015` (`main.tex`, 46 KB): cites `\cite{GuoZeng}` once in intro background (*"Chen and Chu [ChenChu], and Guo and Zeng [GuoZeng] studied the binomial..."*); `0` hits for `7.7` or `B_{n+1,k}` congruences.
  - `1305.2017` (`main.tex`, 45 KB): *"Four transformations on the Catalan triangle"*; `0` hits for `Guo`, `Zeng`, `0909.0307`, `7.7`.
  - `2503.05013` (J. Mikić, 2025, *"On a New Congruence in the Catalan Triangle"*, `main.tex`, 37 KB): `0` hits for `Guo`, `Zeng`, `0909.0307`, or `Conj 7.7` (only hit on `07.7` is *JIS* Article `07.7.7`).
  - Live `export.arxiv.org` queries: `all:"Catalan triangle" AND all:"congruence"` → `1` (`2503.05013v1`); `all:"B_{n+1,k}" OR (all:"Guo" AND all:"Zeng" AND all:"Catalan triangle")` → `4` (all unrelated/noise).

## 2. Independent Aggregators, `HX` Full Pagination, `CR`/`OA`, `HAL` & Local Tools

- **Single-keyword HexagonMath (`#1862`/`#1870`, `d["works"]` + `d["page"]["total"]`):** `Catalan` (`42/42`, `0`), `Guo` (`43/43`, `0`), `Zeng` (`39/39`, `0`), `ballot` (`6/6`, `0`), `Shapiro` (`10/10`, `0` relevant), `supercongruence` (`10/10`, `0` relevant), **`binomial` (`95/95` fully paginated across `50+45`, `0` relevant)**.
- **Zenodo (strict AND):** `"0909.0307"` → `0`; `"10.1016/j.jnt.2009.07.005"` → `0`; `"Catalan triangle" AND "Zeng"` → `0`; `"B_{n+1,k}"` → `0`; `"Catalan triangle" AND "Guo"` → `1` (**`ZN 24453853`**, 2026-11-22, *"Laurent integrality and the sharp positivity range for cyclic Catalan triangle sums"* — inspected metadata, proves **Guo–Lian Conjecture 6.1** / `MathDB 339461`, unrelated to `Conj 7.7`).
- **Figshare POST:** `0909.0307`, `Catalan triangle Guo Zeng`, `10.1016/j.jnt.2009.07.005` → `0` relevant (fuzzy noise only).
- **CrossRef (`#1653`) + OpenAlex single-work on 6 unread DOIs:** `10.1007/s13398-026-01867-9`, `10.1007/s11139-018-0001-3`, `10.1016/j.jnt.2017.02.005`, `10.1016/j.jnt.2010.01.018`, `10.1016/j.dam.2011.10.016`, `10.37236/3701` — all `CR=200 upd=None`, `OA=200 retr=False`. `10.37236/3701` `CR` JATS abstract confirmed (identities on $\mathcal{C}=(C_{n,k})$).
- **HAL:** `hal-00943710v1` metadata confirmed (author deposit of same 2010 *JNT* paper/abstract).
- **Local tools & snapshots:** `tools/novelty_grep.py` (`0/211`), `isitsolved_watch.py query "0909.0307"` (`{}`), `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` (`0`), `watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*` (`0`).
- **`search_web` (`3` queries):** zero prior disproofs or counterexamples.

## 3. Residual Unread Sources (Minor / Disclosed)

- Published *JNT* **130**(1):172–186 (2010) VoR and paywalled citers (`10.1007/s13398-026-01867-9`, `10.1007/s11139-018-0001-3`, `10.1016/j.jnt.2017.02.005`, `10.1016/j.jnt.2010.01.018`, `10.1016/j.dam.2011.10.016`) remain unread full-text (all `CR upd=None`, `OA retr=False`; `0909.0307v2` post-acceptance preprint audited verbatim; `S2 34/34 next=None` closed in Gate 2 `#1929`).
- `10.37236/3701` (*EJC* `v21i1p33`) PDF download timed out (`CR` JATS abstract read).
- `OA filter=cites:` daily IP `HTTP 429` remains active (`W2107413692 cit=33` vs `S2 34/34 next=None` already closed in Gate 2).
- `hal-00943710v1/document` returns `HTTP 404` (API metadata matches `0909.0307v2`).
