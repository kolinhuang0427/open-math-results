# Gate 2 Novelty & Citation Verification Receipt: `pak-2023-le-interval-orders`

- **Timestamp (UTC):** `2026-12-14T16:59Z`
- **Verifier:** `gate-4` (Wave-4 Gate 2 Novelty & Citation Verifier #1)
- **Target:** `targets/pak-2023-le-interval-orders/` (`status: screened`, owner: `scout-d-1`; probe: `notes/scout-e-1-probe.md`)
- **Claimed Result (`notes/scout-e-1-probe.md` §2):** `#LE` (counting linear extensions) of **interval orders** ($(C_2 + C_2)$-free posets) is **$\#\mathsf{P}$-complete** (under polynomial-time Turing reductions, via an 8-line, $(n + 1)$-query pure-integer reduction from `#PM(convex bipartite)` / `#PM(bipartite permutation)`). Bonus: height-2 interval orders (= Ferrers posets) are in $\mathsf{FP}$ ($O(n^4)$). Subclass **semiorders** ($(C_2+C_2, C_3+C_1)$-free) remains open for unbounded height.
- **Gate 2 Verdict:** **PASS (NOVEL — no prior proof found; 2 important author/citation-prerequisite notes documented below, plus a brand-new Dec. 2026 independent preprint option!).**

---

## 1. Internal Repo & Competing Campaign Checks

| Source | Exact Query / Command | Result |
|---|---|---|
| Untruncated `origin/main:RESULTS.md` | `git show origin/main:RESULTS.md \| rg -in "interval order\|semiorder\|linear extension\|#LE\|2311\.02743\|dittmer\|brightwell.*winkler\|2609\.18132\|convex bipartite\|bipartite permutation"` | **0 relevant hits** (only Report `#396` noting `arXiv:2609.18132v1` as an external prerequisite for `#Matchings`). |
| `origin/main` & local `targets/` | `ls` / `git ls-tree` for `pak\|interval-order\|semiorder\|linear-ext\|2311\|2609\.18132\|dittmer\|brightwell` | Only `pak-2023-le-interval-orders` (local). |
| `CONTESTED.md` | `ls -la targets/pak-2023-le-interval-orders/` | **Absent** (no contest flag). |
| `watch/snapshots/hexagonmath/works.json` (`3,972` entries) | Python regex `linear extension\|interval order\|semiorder\|2\+2\|3\+1\|2311\.02743\|2609\.18132\|dittmer\|brightwell\|convex bipartite\|permanent.*convex\|bipartite permutation\|matching.*convex` | `52` hits (unrelated: `2612.01981v2` 1/3–2/3 widths $\le 5, \ge 30$, `2612.00793v1` gold partitions, `2612.00690v1` F-positivity, `2611.01331v1` Lih–Wang permanent); **0 `#LE(interval orders)` hits**. |
| `tools/novelty_grep.py` (`479` files) | `"interval order" "semiorder" "2311.02743" "2609.18132" "Dittmer" "convex bipartite" "bipartite permutation" "linear extension"` | `26` lines / `14` files (unrelated: `farilyaz/MathProofs` semiorder-deletion, `atlas-lean` PR #49392 `2+2` characterization, Pan–Skandera–Wang permanental inequalities, 1/3–2/3 conjecture, prior `2609.18132` 0-hit logs); **0 relevant hits**. |
| Live `tools/isitsolved_watch.py` | `query "linear extensions interval orders" "linear extensions semiorders" "2311.02743" "convex bipartite perfect matchings" "permanent consecutive ones"` | **0 relevant hits**. |
| `Okidoki9903/unsolved-science` (ALL open & closed PRs) | `gh api --paginate "repos/Okidoki9903/unsolved-science/pulls?state=all&per_page=100"` piped to `rg -in "linear.ext\|interval.order\|semiorder\|2311\.02743\|2609\.18132\|dittmer\|brightwell\|convex.bip\|consecutive.ones\|permanent"` | **0 relevant hits** (only PR #3039 Hadamard permanents & PR #2990 Hajek–Russo Banach linear extension operator). |

---

## 2. Live Literature, Citation Graphs & arXiv Checks

- **`tools/arxiv_fetch.py query`:**
  - `all:"interval order" AND all:"linear extension"` -> `2` hits (`2009.02822v2`, `0809.1828v1` diametral pairs).
  - `all:"semiorder" AND all:"linear extension" AND (all:complexity OR all:"#P" OR all:counting)` -> **`0` hits**.
  - `all:"convex bipartite" AND all:"perfect matching" AND all:counting` -> **`0` hits**.
  - `all:"consecutive ones" AND all:permanent` -> **`0` hits**.
- **Citation Graphs (Semantic Scholar / OpenCitations v2 / Crossref):**
  - **Chan & Pak (`arXiv:2311.02743`, *EMS Surv. Math. Sci.*, `doi:10.4171/emss/97`):**
    - S2 citers (**`18/18` inspected**): incl. `2611.19829` (random-to-random shuffling), `2610.25227` (Chan–Pak rank inequality), `2609.30895` (Kahn–Saks), `2608.19505` (general `#LE` in $O^*(33^{n/6})$), **`2606.29157`** (Arenas–Schild–Subercaseaux, June 2026 — **checked full eprint source**: proves `#LE` `#P`-complete for **N-free posets of height 3** and gives an alternative proof for height 2, **0** hits for interval orders or semiorders!), `2601.14482` (modular partitions: tree / necklace of cliques skeletons), `2511.11785`, `2510.26134`, `2509.11549`, etc. **0** hits on `#LE(interval orders)`.
    - OpenCitations for `10.4171/emss/97`: `0`.
  - **Dittmer & Pak (2020, *Electron. J. Combin.* 27(4):`#P48`, `doi:10.37236/8552`, `arXiv:1802.06312`):**
    - S2 returned HTTP 429; **OpenCitations (`total=10`, `4/4` `>=2024` resolved via Crossref):** `10.35834/2025/3702213` (Construction numbers), `10.1145/3618260.3649646` (Alexandrov–Fenchel equality cases), `10.1090/pspum/110/02007` (What is a combinatorial interpretation?), `10.4153/s0008414x24000087` (Cross-product conjecture). **0** hits on `#LE(interval orders)`.
  - **Brightwell & Winkler (1991, *Order* 8(3):225–242, `doi:10.1007/BF00383444`):**
    - S2 recent (`50` checked, 2023–2026): incl. `2611.23653` (poly-space $O^*(2.829^n)$ `#LE`), `2608.19505`, `2601.14482`, `2603.08110` (FUN 2026), etc. **0** hits on `#LE(interval orders)`.
- **Google Search (`1991–2026`):** Checked `"linear extensions" "interval orders" "#P-complete" OR "#P-hard" OR "polynomial time"`, `"linear extensions" "semiorders" "#P-complete" OR "#P-hard" OR "polynomial"`, `"permanent" "consecutive ones" OR "interval matrix" "#P-complete" OR "#P-hard"`, `"perfect matchings" "convex bipartite" "#P-complete" OR "#P-hard" OR "counting"`, `"Pruesse" "Ruskey" "linear extensions" "interval orders"`, `"2311.02743" "interval order"`. **0 prior proofs of `#LE(interval orders)` `#P`-completeness found.**

---

## 3. Verbatim Open-Problem Statement & Origin Check

- **Source (`tools/.arxiv_cache/eprint/2311.02743.src`, plain gzipped LaTeX, 6,707 lines):**
  - **AUTHORS FIX:** **`Swee Hong Chan` and `Igor Pak`** (NOT Igor Pak alone!), *"Linear extensions of finite posets"*, `arXiv:2311.02743` (`v1` Nov. 5, 2023; `v2` Feb. 26, 2025; published in *EMS Surveys in Mathematical Sciences*, `doi:10.4171/emss/97`).
  - **Exact verbatim text (`L4111–4114`, §`ss:CS-SP`):**
    > *"In contrast with~$(6)$, for general $N$-free posets, the problem \ts $\LE$ \ts is conjectured to be \ts $\SP$-complete. We are not aware if the number of linear extension of interval order has been studied or conjectured to be $\SP$-complete."*
    - Definition of interval orders (`(C_2 + C_2)`-free) & semiorders (`(C_2 + C_2, C_3 + C_1)`-free) verified at **`L3974–3988`** (§`ss:ex-int`).
    - **Scope precision:** **Interval orders** are explicitly posed at `L4112–4114` (and `scout-e-1`'s 8-line proof settles them completely!). **Semiorders** are defined at `L3984–3988` as a subclass, not explicitly asked at `L4112–4114`.
    - **Age check:** No earlier pre-2023 survey/paper explicitly posing `#LE(interval orders)` was located in this search (`Pruesse–Ruskey 1994`, `Felsner–Massow 2008`, `Dittmer–Pak 2020`, `SWAT 2020` do not pose it), so explicit-statement age is **3.1 yrs** (`arXiv:2311.02743v1`, Nov. 5, 2023).
- **Verified Reference DOIs:**
  - Brightwell & Winkler (1991): *Order* **8**(3):225–242, `doi:10.1007/BF00383444` (**VERIFIED** via Crossref).
  - Dittmer & Pak (2020): *Electron. J. Combin.* **27**(4):`#P48`, `doi:10.37236/8552`, `arXiv:1802.06312` (**VERIFIED** via Crossref; note DOI is `8552`).
  - Chan & Pak (2023/2025): *EMS Surv. Math. Sci.*, `doi:10.4171/emss/97`, `arXiv:2311.02743v2` (**VERIFIED** via Crossref).
  - *(Side-note for coordinator/triage: `arXiv:2606.29157` [Arenas–Schild–Subercaseaux, June 2026] already proved `#LE(N-free height 3)` `#P`-complete — distinct from `fm-2014-nfree-bounded-activity-recog` recognition.)*

---

## 4. Bonus Prerequisite Check: Is `#PM(convex bipartite)` Peer-Reviewed?

**NO pre-2026 peer-reviewed `#P`-completeness proof of `#PM(convex bipartite)` (or permanent of row-consecutive-ones $(0,1)$-matrices) was found.**
- **`arXiv:2609.18132v1`** (Chenghua Liu & Boning Meng, Sept. 16, 2026, *"Hidden Circuits and Exact Counting in Ordered Graphs"*, Table 1 & L459–496) explicitly confirms that prior to Sept. 2026, exact `#PM` hardness was known for chordal bipartite graphs (Okamoto et al., *WG 2010*) while monotone/biconvex/convex graphs only had Jerrum–Sinclair–Vigoda / Dyer–Jerrum–Müller (*JACM* 2017) FPRASes. **Liu & Meng Thm. 1.1(i)** is an **unrefereed public preprint** (same prerequisite used and disclosed in our Report `#396`).
- **MAJOR BONUS DISCOVERY — `arXiv:2612.11453v2` (Reuven Hodges & Hanzhang Yin, v1 Dec. 7 / v2 Dec. 10, 2026, *"A Schubert Sandwich: #P-Hardness and Conditional Completeness"*):**
  - Full eprint source checked: **`0` mention of `linear extensions`, `interval orders`, or `semiorders`.**
  - Independently constructs from `#3-SAT` / `zero-one permanent` (without using Liu–Meng `2609.18132v1`!) an **interval allocation instance** (jobs with interval allowed sites $I_j \subseteq \{1, \dots, S\}$, every site capacity $c_p = 2$, yielding a row-C1P matrix / convex bipartite graph with $2$ duplicate columns per site) whose count recovers $\mathrm{per}(A)$ in a **single query**!
  - **Recommendation for Pro writeup:** Either cite `arXiv:2609.18132v1` Thm. 1.1(i) with explicit unrefereed-preprint disclosure (matching Report `#396`), **OR** check whether Hodges–Yin `2612.11453v2` Lemma 2.4 (`interval allocation` directly from Valiant's zero-one permanent / `#3-SAT`) is short enough to **inline self-contained** — giving `#LE(interval orders)` `#P`-completeness with **ZERO unrefereed preprint dependencies!**

---

## 5. What This Bounded Search Did Not Cover
- GitHub `search/issues` API was not re-run here (earlier shared-IP `HTTP 403` rate limit at `16:30Z`; `Okidoki9903/unsolved-science/pulls?state=all` pagination succeeded completely).
- Semantic Scholar citations for `Dittmer–Pak 2020` returned `HTTP 429` (mitigated via OpenCitations v2 `10` total / `4/4` `>=2024` resolved).
- Paywalled full texts of *Order* **8**(3) and *EMS Surv. Math. Sci.* (used `arXiv:2311.02743v2` source directly for verbatim verification).
- Full proof/checker audit of `scout-e-1`'s 8-line proof (goes to checker + blind Pro audit upon promotion).
- Private repos, direct X/Twitter posts, non-English papers, and preprints after `2026-12-14T16:59Z`.
