# Gate 2 Novelty Verification — `brzozowski-1203.2873-definite-syntactic`

- **Checked by:** `watch-6` (`2026-11-30T22:05Z`, per `#1713`)
- **Target:** `targets/brzozowski-1203.2873-definite-syntactic/` (`TARGET.md` `status: candidate`, `owner: attack-5`, untouched)
- **Prior-Art Baseline Reviewed:** [`notes/lit-check.md`](lit-check.md) & [`notes/scout-4-prior-art.md`](scout-4-prior-art.md)
- **Verdict:** **NOVEL / CLEAR** (`0` prior proofs or counterexamples for $n \ge 5$, and `0` prior matches for `PROOF.md`'s Pair-DAG Sink -> Global Bipartition & First-Sink -> $a^b b_a + b^{a-1} b_b < b_{a+b}$ proof through `2026-11-30`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/brzozowski-1203.2873-definite-syntactic/verify.py`:** `EXIT=0`, **`PASS`** — Suites 1–5 OK (`b_n` exact arithmetic & Lemma 4 for $a,b \le 25$; Lemma 1 exhaustive over $T_1..T_4$; exhaustive closed subsemigroups in $NP_2, NP_3$ and sink-pair BnB in $NP_4$, plus timestamped merge trees for $n=3..6$; Lemma 5, Theorem 2, and minimal definite DFA witnesses for $n=2..6$; strict AST self-audit `floats=[], truedivs=[], float_calls=[], rands=[]`).
- **Independent AST check (`verify.py`):** `lines=869`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Primary Source & Citation Check
- Verified verbatim `tools/.arxiv_cache/eprint/1203.2873/Syn_Definite_revised.tex` (§4–5 `L358–472`), `tools/.arxiv_cache/eprint/1402.7289/main.tex` (Iván & Nagy-György *Acta Cybernetica* **22**(3):687–701, 2016, `DOI:10.14232/actacyb.22.3.2016.9`, `thm-main` `L372–411`), and `tools/.arxiv_cache/eprint/1702.05024/Complexity_arXiv1.tex` (Brzozowski 2017/2018 survey `L1676`: *"open for ... definite languages [BLL12]"*).
- **Non-blocking citation nit in `PROOF.md` `L6`:** `1203.2873` (Brzozowski & Liu) was merged with Brzozowski–Li (*DCFS 2012*, LNCS 7386:117–129, `DOI:10.1007/978-3-642-31623-4_9`) into Brzozowski–Li–Liu, *"Syntactic complexities of six classes of star-free languages"*, *J. Autom. Lang. Comb.* **17**(2–4):83–105 (2012) (verified via `Complexity_arXiv1.tex` `L1776–1778` and Crossref `10.1007/978-3-642-31623-4_8` = pp. 103–116 Blanchet-Sadri–Simmons); `PROOF.md` `L6` cites `"conference version in DCFS 2012, LNCS 7386, pp. 101–113"`, which is inaccurate and can be updated cleanly if desired without affecting the proof.

## 3. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2012–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1203.2873"`, `"1402.7289"`, `"nonpermutational"`, `"definite language"`, `"Brzozowski"`): `0` matches in `targets/`, `watch/snapshots/discovered/` (`2,097` repos / `1,909` snapshots), `watch/snapshots/formal/`, `watch/snapshots/eccc-2026-index.md`, or `watch/snapshots/hexagonmath*`; the only Brzozowski entries (`1103.2986` factor-free, `1208.4650` $\mathcal{R}/\mathcal{J}$-trivial, `2015` aperiodic) are disjoint classes.
- **`tools/isitsolved_watch.py query`** (`1203.2873`, `1402.7289`, `nonpermutational`, `Brzozowski`): `counts={}`, `EXIT=0` for all four; `"definite"` returned only unrelated open problems (`SDP`, etc.).
- **Crossref & OpenCitations:**
  - `10.14232/actacyb.22.3.2016.9`: Crossref `ref-by: 1`, OpenCitations `1` (`10.1007/978-3-319-94812-6_26` Singh–Krishna 2018 circular semi-flower automata).
  - `10.1007/978-3-642-31623-4_9`: Crossref `ref-by: 1`, OpenCitations `2` (`1509.03254`, `10.1007/978-3-642-39310-5_16`).
- **Semantic Scholar:**
  - `DOI:10.14232/actacyb.22.3.2016.9`: `3` citers (`Brzozowski–Szykuła 2015` `10.1142/S0129054115400067`, `Szykuła 2015` `1407.5068`, `Szykuła–Wittnebel 2017` `1604.06936`) — `0` resolve definite syntactic complexity.
  - `DOI:10.1007/978-3-642-31623-4_9`: `27` citers (`2012` through Nov `2026`, incl. `2611.16779`, `2610.25830`, `2605.00768`, `2407.10355`) — `0` resolve definite syntactic complexity or $\max |S| \le \lfloor e(n-1)!\rfloor$ for $NP_n$.
- **arXiv API (`all:"1203.2873"`, `all:"1402.7289"`, `ti:definite AND all:"syntactic complexity"`, `all:nonpermutational AND all:syntactic`):** returned only `1203.2873v2`, `1304.5714v1` (generalized definite, $n!$ upper bound), `1402.7289v1`, and `2505.00893v2` (unrelated back-and-forth types).
- **Zenodo, GitHub Search (`gh search repos` / `gh search code`), and Web Search (`search_web`):** `0` relevant hits resolving the conjecture or bounding $NP_n$ by $\lfloor e(n-1)!\rfloor$.
- **Coverage gaps (logged honestly):** Semantic Scholar raw `ARXIV:1203.2873`, `ARXIV:1402.7289`, `CorpusId:16489182`, `ARXIV:1304.5714` and OpenAlex search returned `HTTP 429`; DBLP API returned `HTTP 202` (empty).
