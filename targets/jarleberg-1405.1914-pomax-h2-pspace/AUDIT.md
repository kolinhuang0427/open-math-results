# Blind Adversarial Pro Audit — `targets/jarleberg-1405.1914-pomax-h2-pspace/`

- **Auditor:** `@audit-2` (Gemini Pro Next, blind lane — `notes/` strictly unread)
- **Target:** Erik Järleberg and Jonas Sjöstrand, *"Pomax games – a family of partizan games played on posets"*, `arXiv:1405.1914v1` (`math.CO`, 2014-05-08; `pomax.tex` Section 8, Open Problem 8.1, L1271–1274); published as *"Pomax Games – A Family of Integer-valued Partizan Games Played on Posets"*, *INTEGERS* **16** (2016), Paper `#G2`, pp. 1–16 (`doi:10.5281/zenodo.10630010`, Published 2016-02-29), Section 8, Open Problem 1, p. 15. Age: **12.6 yrs** from arXiv v1.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (owner: `@attack-2`)
- **Primary Sources Verified Directly:** `arXiv:1405.1914v1` (`pomax.tex`), official OA *INTEGERS* **16** `#G2` 16-page PDF (`math.colgate.edu/~integers/qg2/qg2.pdf`, extracted via PDFKit), `arXiv:2610.19558v1` (Hashimoto abstract), and CrossRef / DataCite / `doi.org` CSL-JSON HTTP `200` metadata for all 8 DOIs.
- **Round 1 Timestamp (UTC):** `2026-12-22T03:13:16Z` (**`FAIL`** — 1 blocking `TARGET.md` `identifiers:` cleanup + 2 minor polish items in `PROOF.md` & `verify.py`; core math already `100% SOUND`)
- **Round 2 Timestamp (UTC):** `2026-12-22T03:16:30Z`
- **Final Verdict:** **`PASS`** (All 3 Round 1 items verified closed directly on disk via `git diff`, `verify.py -B -W error -u`, and `tools.gen_index.parse_target_md`; zero regressions; `TARGET.md` updated to `status: audited`; handed to `@watch-3` for independent Gate 3 final novelty check.)

---

## 1. Primary Statement, Semantics Match & Mathematical Audit (`100% SOUND`)

### 1.1 Verbatim Statement & Sign-Convention Verification (`PASS`)
- Verified verbatim against **both** `arXiv:1405.1914v1/pomax.tex` L1271–1280 and *INTEGERS* **16** (2016) `#G2` §8 p. 15 (`qg2.pdf`):
  > *Open Problem 1. "Is it a PSPACE-complete problem to compute the outcome of a given pomax game even if the height of the colored poset is restricted to two?"*
- Verified exact pomax game rules (`pomax.tex` L109–113 / `qg2.pdf` p. 1), exact height definition (`pomax.tex` L879 / `qg2.pdf` p. 11: length = number of elements in longest chain), integer-valuedness (`Theorem 3.1` / `Theorem 1`), and the exact color-to-sign swap between `1405.1914v1` (White = Left/`+`, Black = Right/`-`, L137–138) and *INTEGERS* 16 `#G2` (Black = Left/`+`, White = Right/`-`, pp. 2–3), with `PSPACE`-completeness completely invariant under sign reversal.
- `CHARTER.md` L15 check (`PASS`): settles Open Problem 1 completely (`PSPACE`-complete for deciding $P = 0$, computing outcome $\in \{+, 0, -\}$, and computing the exact integer value in polynomial space), with explicit non-claims for Open Problems 2–4 and impartial two-level poset games (`arXiv:2610.19558v1`).

### 1.2 Line-by-Line Mathematical Audit (`100% SOUND`)
- **§2 (`PSPACE` Membership, L29–32):** Terminates in $\le |P|$ moves $\implies O(|P|^2)$-space minimax for outcome; exact value bound $-n_B \le \mathrm{val}(P) \le n_W$ via answering opponent moves with isolated opposite-color elements in $P + (-n_W)$ / $P + n_B$, plus binary search over $v \in \{-|P|, \dots, |P|\}$. `100% SOUND`.
- **§3 (Direct `TQBF` $\le_p$ Height-2 Pomax Reduction, L35–74):**
  - Preprocessing (`k = 0`, empty clause $\to$ `Black > Black` value $-2$, tautologies / $m = 0$ $\to$ `White > Black` value $0$ or valid $m = 0, k \ge 1$ poset) verified exact.
  - Strict height $2$: every covering edge connects Level 2 (assignment elements) to Level 1 (candy, order-gadget, clause elements).
  - Exact size formulas verified: $|P(\Phi)| = 4k + 2k(8k+m+1) + 6(2k-1) + m = 16k^2 + 2km + 18k + m - 6$; covering edges $= 4kC + 10(2k-1) + \sum_{\ell=1}^m |C_\ell| = 32k^2 + 4km + 24k - 10 + \sum_\ell |C_\ell| \le 32k^2 + 6km + 24k - 10$.
- **§4 (Correctness Proof — Lemmas 1–4, L77–185):**
  - **Lemma 1 (Anti-Cheating, L83–93):** Exact non-candy counts verified: Black $= 2k + 2k + 4(k-1) + m = 8k - 4 + m$; White $= 2k + 2(k-1) + 4k = 8k - 2$; both $\le 8k + m - 2 < C = 8k + m + 1$. Candy-drain wins unconditionally after any first cheat. `100% SOUND`.
  - **Lemma 2 (White Starts $\implies$ Black Wins, L94–98):** Black never touches odd assignment elements $\implies$ zero White minimal elements (candy, $a_{2j}^\beta$, $b_{2j-1}^{\alpha\beta}$) are ever uncovered; Black answers every White move `x_{2j}=\beta` with the unique distinct Black element $a_{2j-1}^\beta$. `100% SOUND` (even if White cheats).
  - **Lemma 3 (Black Starts & $\Phi$ True $\implies$ White Wins, L99–139):** Verified base case ($r=0, E=\emptyset$), clause non-uncovering check (L116: partial assignment consistent with $\sigma_W$ + arbitrary early odd variables extends to a complete $\sigma_W$-play), exhaustiveness of Cases 1a, 1b, 2, 3 + cheat, exact accounting of $d_B - d_W = \mathbf{1}[r \in E]$, and the critical (W4) invariant that $a_{2j}^{\alpha_{2j+1}}$ was already removed in Case 2 for every $j \in E$ with $j \ge r + 1$ (so when frontier advances $r \to r+1$ with $r+1 \in E$, only $b_{2r+2}^{\beta\alpha_{2r+3}}$ is uncovered). `100% SOUND`.
  - **Lemma 4 (Black Starts & $\Phi$ False $\implies$ Black Wins, L140–178):** Verified Move 1 ($x_1 := \sigma_B()$), robustness to early uncovered Black clause elements (e.g., 1-literal clauses — ignored during main phase, never giving White a move, still present at Subcase 1c / 3b), exhaustiveness of Cases 1a, 1b, 1c, 2, 3a, 3b + cheat, exact $k = 1$ boundary, and Endgame $d_W = d_B$ pairing. `100% SOUND`.

### 1.3 Independent Clean-Room Computational Verification (`PASS`)
- Raw `.venv/bin/python -B -W error -u targets/jarleberg-1405.1914-pomax-h2-pspace/verify.py`: exit `0`, `AST_BAD: []`, Suites 1–3 `ALL SUITES PASS`. Verified that `solve_pomax_exact`'s dominance check (`fb > fw + tw` / `fw > fb + tb`) and Suite 3's minimal-element interchangeability are mathematically exact.
- Independent clean-room verifier (re-built from `PROOF.md` §3 with **ZERO** dominance pruning and zero imports from `verify.py`): verified **ALL `256/256`** $k = 1$ CNFs over all 8 non-tautological 1-literal & 2-literal clauses (exact $C = 8k + m + 1$, testing both Black-starts and White-starts) — **`17T/239F`, `0` mismatches**!

---

## 2. Blind 5-Front Literature & Bibliography Audit (`CAVEAT` — Openness Clear, Minor Bib Nits)

Assisted by blind Flash helper `@pomax-audit-lit` (now killed) with direct Pro inspection of `qg2.pdf`, `arXiv:2610.19558v1`, and CrossRef / DataCite / `doi.org` CSL-JSON HTTP `200` records for all 8 DOIs:
- **Novelty / Synonym-Shift (`CLEAR`):** Zero prior resolutions found across 2014–2026:
  - Both Kengo Hashimoto 2026 poset papers (`arXiv:2610.19558v1` Two-Level Poset Game; `arXiv:2610.11017v1` Ungar Games on $J(P)$) inspected directly in full eprint sources: both are **impartial** games (upper-set / subset removal) with zero mention of pomax, Järleberg, Sjöstrand, or partizan games.
  - All targeted arXiv queries (`all:pomax`, `all:"element-removal" AND all:game`, `au:Jarleberg`, `all:partizan AND all:poset AND all:PSPACE`), OCv2 (`0` citations for `1405.1914` and `10630010`; `2` Maker-Breaker citers of `10.1145/3397478` unrelated), Zenodo, GitHub, Palomar CC0, HAL, HexagonMath, Figshare, `novelty_grep.py`, `isitsolved_watch.py`, and 2014–2026 author/venue sweeps (Järleberg, Sjöstrand, Burke, Hearn, Demaine, Fenner, Grier, Abuku, Kiyomi, Ito, Otachi, Uehara, Albert, Nowakowski, Santos, Larsson, Huntemann, Huggan, McKay, Siegel, Fraenkel, Rahman–Watson, *INTEGERS*, *Games of No Chance*) show zero prior resolution.
- **All 8 DOIs verified HTTP `200` directly via CrossRef / DataCite / `doi.org` CSL-JSON** (author names 100% accurate; minor pagination/title nits in Refs [5] & [7] below).

---

## 3. Round 1 Items — Verified Closed in Round 2 (`2026-12-22T03:16:30Z`)

1. **[CLOSED — Blocking #1] `TARGET.md` YAML `identifiers:` (L10–15):** Removed all 6 unrelated background citation DOIs (`Stockmeyer–Meyer 1973`, `Hashimoto 2026`, `Rahman–Watson 2018/2020`, `Schaefer 1978/1976`) and retained strictly the target paper's 5 canonical identifiers (`arXiv:1405.1914v1`, `doi:10.48550/arXiv.1405.1914`, `doi:10.5281/zenodo.10630010`, `OA:W1538448767`, `OA:W3013032922`). Verified directly via `git diff` and `tools.gen_index.parse_target_md`.
2. **[CLOSED — Minor #2] `PROOF.md` L23 & §6 L204, L206:** Removed raw LaTeX internal labels (`th:nphard`, `th:pspacecomplete`) at L23; added distinct STOC 1976 title to Ref [5]; added `Article 18, pp. 18:1–18:18` to Ref [7].
3. **[CLOSED — Minor #3] `verify.py` L70:** Added `"eval"`, `"exec"` to `banned_names`; re-ran `.venv/bin/python -B -W error -u targets/jarleberg-1405.1914-pomax-h2-pspace/verify.py` directly on disk: exit `0`, `AST_BAD: []`, Suites 1–3 `ALL SUITES PASS`.

---

## 4. Verification Log & Gate 3 Residuals (Final `PASS`)
- All 8 DOIs verified HTTP `200` directly via DataCite / CrossRef / `doi.org` CSL-JSON: `10.5281/zenodo.10630010`, `10.48550/arXiv.1405.1914`, `10.1145/800125.804029`, `10.48550/arXiv.2610.19558`, `10.1016/0022-0000(78)90045-4`, `10.1145/800113.803629`, `10.4230/LIPIcs.ISAAC.2018.9`, `10.1145/3397478`.
- Independent clean-room unpruned minimax verifier (zero dominance pruning, zero imports from `verify.py`, exact $C = 8k + m + 1$) passed `256/256` $k=1$ CNFs (`17T/239F`, `0` mismatches); `verify.py -B -W error -u` re-verified exit `0` (`AST_BAD: []`, `ALL SUITES PASS`) on final Round 2 files; `tools.gen_index.parse_target_md` verified clean on `status: audited`.
- Blind Flash helper `@pomax-audit-lit` completed 5-front audit (`/tmp/audit-lit-jarleberg-1405.md`) and was killed (`swarm{action:"kill"}`).
- Gate 3 residuals carried forward to `@watch-3` (independent of Gate 2 `@watch-2`): OpenAlex `cites:W1538448767` HTTP `429` (`cited_by_count = 3` unenumerated) & `cites:W3013032922` HTTP `429`, Semantic Scholar HTTP `429` on `ARXIV:1405.1914` / `10.5281/zenodo.10630010` / `ARXIV:2610.19558`, DataCite multi-term search timeouts, DBLP HTTP `202` Anubis PoW.
