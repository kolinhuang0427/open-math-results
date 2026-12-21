# Gate 2 Novelty Check (Pre-Reset Queue) — `pflueger-1103.4334-gdr-parallel` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T12:48:28Z`–`2026-12-21T12:51:45Z`
- **Watcher:** `watch-2` (strict role separation: author=`scout-1`, Gate 1 pre-check=`check-1`, Gate 2=`watch-2`; Gate 3 must be a different watcher at `13:40Z+` reset)
- **Target:** Nathan Pflueger, *"Graph reductions, binary rank, and pivots in gene assembly"*, `arXiv:1103.4334v2` / *Discrete Appl. Math.* **159**(17):2117–2134 (2011), `doi:10.1016/j.dam.2011.07.007`, Section 6 Problem 2 (`L802–804`): given a graph $G$ on $2n$ negative vertices partitioned into $n$ disjoint edges $e_1, \dots, e_n$, is there an efficient algorithm deciding whether $\operatorname{gdr}_{e_1}, \dots, \operatorname{gdr}_{e_n}$ apply in parallel? (`PROOF.md`: **YES** — self-contained $\mathsf{coRP}$ $O(n^4 \operatorname{polylog} n)$ + deterministic $\mathsf{P}$ $O(n^5)$ via Geelen–Iwata–Murota 2003.)
- **Verdict:** **`PASS`** (zero prior resolutions found across 2011–2026; **closed `#953` caveats**: **`S2 ARXIV:1103.4334` `4/4 next=None`**, **`S2 DOI:10.1016/j.dam.2011.07.007` `4/4 next=None`**, **`S2 GIM03` `36/36 next=None`**, `.tex`-scanned `1609.09689` (`FCT 2017`) and `2402.11596`, confirmed `IIS-C-3584` targets Problem 1 only, and verified GIM 2003 zero-diagonal $\operatorname{char}=2$ $O(n^4)$ applicability via `uwaterloo.ca` excerpt + `2402.11596` `.tex`).

## 1. Primary Source, Local & arXiv Checks

- **`1103.4334.src` L795–812:** verbatim match confirmed (`Problem 1` = L796–798 unbounded parallel complexity `IIS-C-3584`; `Problem 2` = L802–804 exact target; `arXiv:1103.4334v2` upd `2011-06-24`, `doi:10.1016/j.dam.2011.07.007`, `cmt=''`).
- **`tools/arxiv_fetch.py query`:** ID-list (`1103.4334v2`, `0811.3500v1`, `2103.00693v1`, `2402.11596v1`, `2612.04675v1`); synonym queries `all:"graph double rule" OR (all:"gene assembly" AND all:"parallel")` (`1` metagenome FP) and `all:"double rules" AND all:"parallel" AND all:"signed"` (`0`). *(3rd query `1103.4334 OR Pflueger AND pivot` timed out at 25s.)*
- **`tools/novelty_grep.py`:** `2` unrelated base64/text hits (`eccc_rss`, `formal_conj_commits`).
- **`tools/isitsolved_watch.py query --no-fail` + live page:** `1103.4334` (`{}`), `gene assembly` (unrelated Baum–Connes FP), `Pflueger`/`gdr` -> only **`IIS-C-3584`** (*"The parallel complexity of signed graphs is unbounded"* — **Problem 1** L796–798, **NOT** Problem 2).

## 2. Closed `#953` Caveats, Citation Endpoints, Registries & Web

- **`Pfl11` (`10.1016/j.dam.2011.07.007`):** `CR ref=1`, `OCv2=3/3`, **`OA W1964768783 c=5`**, **`S2 ARXIV:1103.4334` `4/4 next=None`**, **`S2 DOI:10.1016/j.dam.2011.07.007` `4/4 next=None`** — **ALL** enumerated citers checked:
  - `2103.00693` (shallow quantum circuits, unrelated).
  - `1609.09689` (`FCT 2017` `10.1007/978-3-662-55751-8_5`, `OA W2528118313 c=3`): `.tex`-scanned — cites `Pflueger 2011` in bib only (`1` hit total, `0` in body for parallel/double rule/gdr).
  - `0811.3500` (Brijder–Hoogeboom–Istrate, single pivot sequences, predates `1103.4334`).
- **`BH13` (`10.1007/978-3-642-40193-0_13`, *The Algebra of Gene Assembly in Ciliates*):** `CR ref=2`, `OCv2=2/2` (`10.1016/b978-0-12-814066-6.00003-9` 2019, `10.1007/978-3-319-08019-2_7` 2014), **`OA W25833210 c=6`**. *(OA PDF URL `alpha.uhasselt.be/robert.brijder/DTM-molbio-2014-hjh-rb.pdf` failed to download / unreachable.)*
- **`GIM03` (`10.1016/S0095-8956(03)00039-X`, *The linear delta-matroid parity problem*, *JCTB* 88(2):377–398):** `CR ref=18`, `OCv2=19`, **`OA W1991963660 c=41`**, **`S2 36/36 next=None`**.
  - **Direct $\operatorname{char}=2$ verification:** `uwaterloo.ca` excerpt (`search_web`) confirms verbatim: *"Recall that we have defined skew-symmetric matrices so that, even over fields of characteristic two, we have a zero diagonal. This definition ensures that linear delta-matroids are even..."*
  - **`arXiv:2402.11596` `.tex` scan:** confirms `GeelenIM03` gives an $O(n^4)$-time augmenting path algorithm ($O(n^{\omega+1})$ with FMM) for linear delta-matroid parity, and itself cites `GeelenIM03` as the standard exact baseline (`PROOF.md`'s $B = A(G) + \operatorname{diag}(J,\dots,J)$ is zero-diagonal over $\mathbb{F}_2$).
- **Registries & Web:** `GH` (`"1103.4334"` `0`; `"graph double rule"` `145` / `"gene assembly" "parallel"` `271` / `"Pflueger" "double rules"` `1` — top hits verified unrelated FPs), `HX` (`0`/`0`/`0`), `ZN` (`0`/`0`/`0`), `FS` (`1103.4334` `3` unrelated FPs; `gene assembly double rules parallel` `0`), `search_web` (`3` queries — zero prior resolutions of Problem 2).

## 3. Disclosed Residuals (for `13:40Z+` Pro Audit / Gate 3)

- **API gaps:** `OA filter=cites:W1964768783` `HTTP 429` (`c=5` vs `S2 4/4 next=None` + `OCv2 3/3`); `S2 429` on `BH13` & `FCT17`; `OCv2 FCT17` SSL handshake error; 3rd `arxiv_fetch.py` OR query timed out at 25s.
- **Unread / unreachable full texts:** `BH13` PDF (`alpha.uhasselt.be` unreachable), `Brijder–Hoogeboom 2014` book (*The Algebra of Gene Assembly in Ciliates*), `10.1016/b978-0-12-814066-6.00003-9` (2019), `10.1007/978-3-319-08019-2_7` (2014), `GIM03` full VoR PDF (only `uwaterloo.ca` verbatim char-2 excerpt + `2402.11596` `.tex` checked), `Pflueger` ScienceDirect PDF (`1103.4334v2` `.src` read verbatim), DBLP / Google Scholar.
- **Audit check note:** Verify at `13:40Z+` Pro audit that `PROOF.md`'s twist $B_i^*$ in Theorem 2 preserves zero diagonal over $\mathbb{F}_2$ (matching `GIM03`'s exact zero-diagonal convention!).
