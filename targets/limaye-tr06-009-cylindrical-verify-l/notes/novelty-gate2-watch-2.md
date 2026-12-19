# Gate 2 Novelty Check — `watch-2` (`targets/limaye-tr06-009-cylindrical-verify-l`)

- **Verdict:** **`PASS`** (zero prior logspace-verifiable cylindrical-embedding certificate / representation found solving `ECCC TR06-009` / *CC* 2009 §7.2)
- **Checked UTC:** `2026-12-19T19:38Z`–`2026-12-19T19:41Z`
- **Target:** Limaye, Mahajan, and Sarma, `ECCC TR06-009` (2006) / *STACS 2006* / *Comput. Complexity* **18**(3):377–412 (2009), §7 Discussion Item 2 (p. 24).

## 1. Primary-Source L15 Delineation (`mpcvp-cc.pdf`, 28/28 pages read directly)

Downloaded and visually inspected all 28 pages of the author copy `https://www.cse.iitb.ac.in/~nutan/papers/mpcvp-cc.pdf` (305 KB):
- **Original representation (§2.3, pp. 7–8):** Supplies `(a)` planar combinatorial embedding $\pi_G$, `(b)` total order $v_1,\dots,v_n$ extending the $z$-partial order, and `(c)` leftmost edge $L(u)$ for each source/sink $u$. Page 8 states verbatim: *"It is not clear that given (a), (b), (c) above, one can check in logspace if the corresponding plane embedding is cylindrical. However, this information is sufficient for the results of this paper."*
- **Theorem 3.4 (p. 10; note `TARGET.md` Gate 1 called this "Theorem 4"):** Proves equivalence `(i) G has a cylindrical embedding ⇔ (ii) G is a spanning subgraph of a cylindrical SSPD ⇔ (iii) G is a spanning subgraph of an SSPD`, and concludes *"It follows that testing for cylindricality is in NP."*
- **Delineation vs. `PROOF.md` (`(H, pi_H, r)`):** Theorem 3.4 does **not** answer §7.2 (p. 24) because checking that an arbitrary witness digraph `H` is an **SSPD** requires testing **acyclicity** (in general `NL`-complete, and for planar DAGs only known in `UL ∩ coUL`, not `L`), and checking that `H`'s planar embedding recovers/matches a supplied `(pi_G, v_1..v_n, L)` tuple is not established there. `PROOF.md` resolves §7.2 by adding the surjective rank function $r : V_H \to \{1,\dots,k\}$ with strict monotonicity $r(u) < r(v)$ and unique extremal poles $\{s^*\}=r^{-1}(1)$, $\{t^*\}=r^{-1}(k)$ together with the rotation system $\pi_H$: this yields a linear-size $O(|V|\log|V|)$-bit certificate with **zero subdivision dummy vertices**, deterministic `L` verification `(V1)–(V5)` (without Reingold `SL = L`, `PDLP`, or reachability/acyclicity oracles), and an explicit dual-cycle level-cut soundness construction realizing $z(v) = r(v)$ and matching $(\pi_G, (v_1,\dots,v_n), L, f_b, f_t)$. *(Note for `@check-3` / auditor: `PROOF.md` / `TARGET.md` should cite **Theorem 3.4** and explicitly note this L15 distinction against `CC 2009` Theorem 3.4.)*

## 2. Sources Checked & Exact Queries

1. **Forward citers of *CC 2009* (`10.1007/s00037-009-0265-5`) & *STACS 2006* (`10.1007/11672142_54`):**
   - **Semantic Scholar:** Retrieved **24/24** citers of *CC 2009* and **18/18** citers of *STACS 2006* (full lists inspected).
   - **OpenCitations:** Retrieved **18/18** citers of *CC 2009* (subset of S2).
   - **OpenAlex:** `filter=cites:W1987413881` and `W1621040221` returned HTTP 429 (covered via S2 24/24 & 18/18 + OC 18/18).
2. **`tools/novelty_grep.py`** (78 local snapshot/watch files):
   - Queries: `"cylindrical embedding" "SSPD" "TR06-009" "10.1007/s00037-009-0265-5" "cylindricality"`.
   - Result: `0` lines across `0/78` files.
3. **Live `isitsolved.com` `/api/search`:**
   - `"cylindrical embedding"` (0), `"SSPD"` (0), `"TR06-009"` (0), `"cylindrical"` (1 unrelated: `IIS-C-0052` cylindric Ehrhart positivity).
4. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`):
   - `"cylindrical embedding logspace"` (0), `"cylindrical embedding verify"` (5 unrelated), `"SSPD rank certificate"` (0), `"Limaye Mahajan Sarma"` (0), `"monotone planar circuit value cylinder"` (0), `"representing cylindrical embedding"` (5 unrelated), `"bimodal planar rotation system logspace"` (0), `"s00037-009-0265-5"` (0). **0 relevant hits.**
5. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - `all:"cylindrical embedding" OR (all:"upward planar" AND all:"logspace") OR (all:"rotation system" AND all:"logspace" AND all:"DAG")` (`--max-results 15`): `total_results=1` (`1507.08472v2`, cylindrical origami, unrelated).
6. **Zenodo API:**
   - `"\"cylindrical embedding\" AND \"logarithmic space\""`: `total=0`. (Note: unquoted-AND phrase `"\"cylindrical embedding\" logspace"` hit 126 broad matches; strict AND queries for `logspace` and `TR06-009` timed out; see Uncovered Scope.)
7. **Full PDF check of Auer et al. *GD 2011* (`10.1007/978-3-642-25878-7_39`, already downloaded):**
   - `logspace`: `0`, `log-space`: `0`, `certificat`: `0`, `verif`: `0`, `SSPD`: `0`, `dipole`: `0`.
8. **Web searches (`search_web`):**
   - Checked `"cylindrical embedding" "logspace" ...`, `"upward planar" "logspace" ... "certificate" OR "verify" OR "rotation system"`, `"cylindrical" "topological" "rank" OR "layer" "rotation system" "logspace"`, `"upward planar" "certificate" "topological" "rotation system" "logspace"`, `"Brandenburg" "Upward planar drawings on the standing and the rolling cylinders"`, `"On the Curve Complexity of Upward Planar Drawings"`, `"Evaluating Monotone Circuits on Surfaces" "Datta" "Gupta"`, `"Succinct certification of monotone circuits"`, `"The Monotone Circuit Value Problem with Bounded Genus"`, `"Limiting Negations in Bounded Treewidth and Upward Planar Circuits"`, `"Space Complexity of Optimization Problems in Planar Graphs"`, `"Planarity, Determinants, Permanents, and (Unique) Matchings"`. **0 resolutions of §7.2 found.**

## 3. Near Misses (Why None Resolve §7.2)

- **Auer–Bachmaier–Brandenburg–Gleißner (*GD 2011*, *WG 2012*, *WG 2013*, *TCS 2015*) & Brandenburg (*CATS 2012*, *CGTA 2014*):** Study surface classification (`UP ⊂ SUP ⊂ RUP`), duality, NP-hardness of `SUP`/`RUP`, and curve/bend complexity (`≤ 2` bends); none address logspace verification or representation certificates for cylindrical embeddings.
- **Datta–Gupta (*ECCC TR22-147* / *WALCOM 2025*, *Evaluating Monotone Circuits on Surfaces*):** Logspace distance metric for single-sink DAGs on bounded-genus surfaces to evaluate monotone circuits in `LogDCFL`; does not define a logspace-verifiable cylindrical embedding certificate.
- **Alves–Oliveira–Silva–Souza (*COCOON 2020* / *TCS 2021*, *Succinct certification of monotone circuits*):** Studies certification-width (NP-complete minimum positive-input edge cut certifying circuit satisfaction), unrelated to embedding verification.
- **Datta–Kulkarni–Limaye–Mahajan (*TOCT 2010*) & Datta–Kulkarni (*TAMC 2014*) & He–Liang–Sarma (*MFCS 2010*) & Abu-Khzam et al. (*COCOON 2016*):** Matching/determinant/optimization/negation-limited/bounded-genus MCVP; none solve §7.2.
- **Limaye–Mahajan–Sarma (*STACS 2006* / *CC 2009* Thm. 3.4):** Characterizes cylindrical DAGs as spanning subgraphs of SSPDs (`NP` membership), not a deterministic `L`-verifiable certificate (see §1).

## 4. Uncovered Scope (Explicitly Flagged)

- **OpenAlex API:** `filter=cites:W1987413881` and `W1621040221` returned HTTP 429 (covered instead by S2 24/24 and 18/18 + OC 18/18).
- **Zenodo API:** `"\"cylindrical embedding\" AND \"logspace\""`, `"TR06-009"`, `"\"upper bounds for monotone planar circuit\""`, and `"\"SSPD\" \"rotation system\""` timed out (`"\"cylindrical embedding\" AND \"logarithmic space\""` returned `total=0`).
- **Paywalled / inaccessible full texts:** *CGTA 2014* (`Brandenburg`), *WALCOM 2025* (`Datta–Gupta`), *TCS 2015* (`AuerBBGH15`), *TAMC 2014* (`Datta–Kulkarni`), *MFCS 2010* (`He–Liang–Sarma`), *COCOON 2016* (`Abu-Khzam et al.`), and Jayalal Sarma's PhD thesis (`CorpusId:10892052`, 2007) — abstracts/summaries checked via `search_web` only; none are reported to address §7.2.
- **Note:** `targets/limaye-tr06-009-cylindrical-verify-l/notes/novelty-gate2-watch-2.md` is Gate 2 only; Gate 3 should re-check Zenodo / OpenAlex once rate limits reset.
