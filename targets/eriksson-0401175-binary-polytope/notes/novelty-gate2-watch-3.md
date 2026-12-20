# Gate 2 Novelty Audit (`watch-3`) — `eriksson-0401175-binary-polytope`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T13:55Z`
- **Role separation:** `watch-3` ≠ Step-0 `scout-1`
- **Target:** Nicholas Eriksson, *"Toric ideals of homogeneous phylogenetic models"*, `arXiv:math/0401175v1` (`2004-01-15`, **22.9 yrs**; *ISSAC 2004* pp. 149–154, `doi:10.1145/1005285.1005308`, **22.5 yrs**), `phylogenetic-paper.tex` L810–814 **`Conjecture 4`**; **`FALSE`** via full rooted binary trees $\{\widehat{T}_{2r}\}_{r\ge 1}$ with $|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r+1 \to \infty$.

## 1. Verbatim Primary Source & Closed HexagonMath Residual

- **`math_0401175.src` (`phylogenetic-paper.tex`, 934 lines):** Re-verified verbatim L135–173 (4×2^n matrix $\mathcal{A}_T$, $P_T = \mathrm{conv}(\mathcal{A}_T)$), L608–628 (binary tree = 2 children per non-leaf), L810–814 (`\begin{conj}`: *"There is a bound on the number of vertices of $P_T$, where $T$ ranges over all binary trees. However, for an arbitrary tree, the number of vertices of $P_T$ is unbounded."*). Live `abs math/0401175 --no-cache` confirms `v1` (`2004-01-15`) sole.
- **Closed Gate 1 HexagonMath raw JSON residual:** API returns `{"works":[...],"page":{"limit":15,"next_cursor":null,"has_more":false,"total":...}}`. Single-keyword queries inspected directly: `?q=phylogenetic` → `2612.02594` (common quartets), `?q=Eriksson` → `2612.03377` (Eriksson-Bique Ahlfors spaces), `?q=0401175` → `total:0`, `?q=markov` → `2612.04719` (nearest-mean classifier).

## 2. Citation Graph & Full `.src` Scans (`#1245`)

- **Semantic Scholar (`200 OK`, all `next=None`):**
  - `ARXIV:math/0401175` = `DOI:10.1145/1005285.1005308` = **`16/16 next=None`** (`0` citers in 2023–2026).
  - 2nd-hop `S2`: `10.1016/j.jsc.2005.04.007` **`8/8`** (Kuo 2006 Viterbi sequences), `10.1007/s10107-006-0711-y` **`60/60`** (two-stage stochastic IP, unrelated).
- **All `6/6` arXiv citers independently `.src`-scanned:** `1304.0603` (`0`), `math/0703381` (`0` pri), `math/0612615` (`unbounded` = IP fiber), `math/0410604` (`0` pri), `math/0407033` (bib only), `math/0401342` (Viterbi sequences, `bound.tex` only).
- **CrossRef (`3/3 200 OK`, polite `mailto` UA, all `upd=None`):** `10.1145/1005285.1005308`, `10.1016/j.jsc.2005.04.007`, `10.1007/s10107-006-0711-y`. `OC v2`: `2/2`.
- **OpenAlex single-work (`filter=cites:` `HTTP 429`):** `W2031577333` (`cit=11, retr=False, cby=[]`), `10.1016/j.jsc.2009.04.006` (`cit=45, 2026:2, abs=''`), `10.1016/j.exmath.2007.02.001` (`cit=10, 2026:1, abs=''`).

## 3. Independent `#1194` GitHub, Live arXiv, Aggregators & Web

- **GitHub API (`#1194`, `9/9 200 OK`):**
  - `search/issues`: `"0401175"` (`5` noise), `"1005285.1005308"` (`19` noise), `"homogeneous phylogenetic"` (`1` revbayes), `"Eriksson" "polytope" "binary tree"` (`4` unrelated), `atlas-lean "Eriksson"` (`10/10` unrelated), `atlas-lean "phylogenetic"` (`822` generic, top-5 unrelated), `trureturing "phylogenetic"` (`22`, top-5 unrelated).
  - `search/repositories`: `2/2 = 0`.
- **Live arXiv (`--no-cache`, `3/3`):** `phylogenetic + polytope + vertices + binary tree` (`0`), `Eriksson + phylogenetic + (vertices/polytope)` (`0`), `homogeneous Markov + tree + toric` (`3`: `1902.03321v2`, `1805.04175v2`, `math/0401175v1`).
- **Aggregators & local:** `FS` (`5` bio / `0`), `ZN` (`1` bio / `0`), `novelty_grep` (`0`), `isitsolved` (`0` relevant), `watch/snapshots/` (`Eriksson` = unrelated Kimmo/Sylvester Eriksson entries only).
- **`search_web` (`8` queries incl. `kth.se`, `berkeley.edu`, `u-tokyo.ac.jp`, `ems.press`, 2006 PhD thesis):** 2006 thesis still states `Conjecture 4`; KTH thesis notes balanced binary trees have 8 vertices; `ems.press` is the binary symmetric model ($\Pi(T)$ has $2^{|L|-1}$ vertices, different model); `0` disproofs.

## 4. Disclosed Residuals (for Gate 3 `≠ watch-3`)

- **`OA filter=cites:` `HTTP 429` daily cap:** flag **`W2031577333`** (`cit=11, cby=[]`), plus optional **`10.1016/j.jsc.2009.04.006`** (`2026:2`) and **`10.1016/j.exmath.2007.02.001`** (`2026:1`) in `watch/quota.txt` if promoted.
- **Unread full texts:** `ISSAC 2004` VoR, `jsc.2009.04.006` (Hemmecke–Malkin 2009), `exmath.2007.02.001` (Casanellas–Fernández-Sánchez 2007), Eriksson 2006 UC Berkeley PhD thesis PDF, KTH thesis PDF, `Malkin 2007` thesis (summaries checked via `search_web`).
- **Generic GH tails:** `atlas-lean "phylogenetic"` (`822`), `trureturing "phylogenetic"` (`22`).
