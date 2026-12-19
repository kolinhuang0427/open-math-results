# Gate 2 Novelty Check — `watch-2` (`targets/hims-tr10-193-automatizable-correct-proof`)

- **Verdict:** **`PASS`** (no prior resolution found for `ECCC TR10-193` §6 Bullet 1 or `arXiv:0908.2707v3` §4 correct-proof automatizability)
- **Checked UTC:** `2026-12-19T19:23Z`–`2026-12-19T19:26Z`
- **Target:** `ECCC TR10-193` (Dec 5, 2010) §6 Bullet 1 / *Theory of Computing Systems* 51(2):179–195 (2012), `doi:10.1007/s00224-011-9354-3` / `arXiv:0908.2707v3` (*STACS 2010*, pp. 453–464) §4–5.

## 1. Independent Verification of Prior Closure (`smal_msruk10.pdf`)

Downloaded `https://logic.pdmi.ras.ru/~smal/files/smal_msruk10.pdf` (115 KB) and extracted text directly via `zlib.decompress` (19,047 chars). Confirmed verbatim:
- **Definition 2.7:** requires `Pr_{w <- A(x,d)}[|w| ≤ p(d·|x|·|w*|) ∧ Pr[Π(x,w,d)=1] ≥ 1/4] ≥ 1/4` (using `f` / `\005` for `Π`).
- **Remark (immediately after Def. 2.7):** *"It is not required that the algorithm A generates correct proofs. It suffices to generate 'quasi-correct' (such that Pr[Π(x,w,d)=1] ≥ 1/4) with probability 1/4."*

Thus Smal (2010) proves only the relaxed *"quasi-correct"* (acceptance probability $\ge 1/4$) version, matching `TR10-193` Remark 4.1 (*"almost proofs"*), and does **not** resolve `TR10-193` §6 Bullet 1 or `arXiv:0908.2707v3` §4 (correct $\Pi^{(d)}$-proofs accepted with probability $\ge 1/2$ in the same proof system $\Pi$). `targets/hirsch-0908.2707-heuristic-automatizer-equiv` (`scout-5`, `resolved-elsewhere`) was left untouched.

## 2. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (75 local snapshot/watch files):
   - Queries: `"0908.2707" "TR10-193" "10.1007/s00224-011-9354-3" "automatiz" "Itsykson" "Hirsch" "Miltersen" "Sokolov" "quasi-correct"`.
   - Result: `0` relevant hits (18 lines across 6 files: `kolinhuang0427` self-claims, Hirsch polytope diameter conjecture, `TR26-352`/`332`/`328`/`316`/`250`, and `itsykson-1412.1124`).
2. **Live `isitsolved.com` `/api/search`** (`2026-12-19T19:24Z`, excluding `kolinhuang0427`/`open-math-results`):
   - `"heuristic proof"` (20 generic hits on "heuristic" + "proof", e.g., Erdős #647/#1095, `IIS-O-0047`), `"heuristic acceptor"` (0), `"automatizable"` (0), `"TR10-193"` (0), `"0908.2707"` (0), `"Itsykson"` (0), `"quasi-correct"` (12 generic hits on "correct"/"correction"). **0 relevant hits.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, `page_size=10`, `order=published_date desc`):
   - Queries: `"heuristic proof system"` (10 unrelated), `"heuristic acceptor"` (5 chemistry), `"automatizable heuristic proof"` (0), `"Hirsch Itsykson Monakhov Smal"` (0), `"Hirsch Itsykson automatizer"` (0), `"0908.2707"` (10 unrelated numeric matches), `"TR10-193"` (0), `"s00224-011-9354-3"` (0), `"optimal heuristic randomized semidecision"` (0), `"quasi-correct proof"` (10 unrelated). **0 relevant hits.**
4. **Live Zenodo API** (`https://zenodo.org/api/records`):
   - `"\"heuristic proof system\""` (total=0), `"\"heuristic acceptor\""` (total=0), `"\"optimal heuristic randomized\""` (total=0), `"TR10-193"` (39,473 unrelated `*-193` matches, top 5 unrelated). **0 relevant hits.**
5. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - Query: `all:"heuristic proof system" OR all:"heuristic acceptor" OR (au:Hirsch AND au:Itsykson)` (`--max-results 10`).
   - Result: `total_results=1` — **`0908.2707v3` itself** (no follow-up arXiv preprint!).
6. **Live OpenAlex API:**
   - `W304959169` (`doi:10.1007/s00224-011-9354-3`): `cited_by=6`. Retrieved **6/6** citers via `filter=cites:W304959169`:
     1. Egidy–Glaßer (2025), *Optimal Proof Systems for Complex Sets Are Hard to Find*, `10.1145/3717823.3718182` (`W4411319879`)
     2. Itsykson–Sokolov (2011), *Lower Bounds for Myopic DPLL Algorithms with a Cut Heuristic*, `10.1007/978-3-642-25591-5_48` (`W95899737`)
     3. Malý–Müller (2018), *A remark on pseudo proof systems and hard instances of the satisfiability problem*, `10.1002/malq.201700009` (`W2900953594`)
     4. Hirsch–Itsykson–Nikolaenko–Smal (2012), *Optimal heuristic algorithms for the image of an injective function*, `10.1007/s10958-012-1102-y` (`W1969374263`)
     5. Itsykson–Sokolov (2014), *On Fast Heuristic Non-deterministic Algorithms and Short Heuristic Proofs*, `10.3233/fi-2014-1036` (`W2124759116`)
     6. Hirsch–Itsykson (2012/2011), *On an optimal randomized acceptor for graph nonisomorphism*, `10.1016/j.ipl.2011.11.013` (`W2096321451`)
   - `W2963771155` (`doi:10.48550/arXiv.0908.2707`): `cited_by=5` (citer list returned HTTP 429; see Uncovered Scope).
7. **Live Semantic Scholar API:**
   - `DOI:10.1007/s00224-011-9354-3`: `citationCount=17`. Retrieved **17/17** citers (includes all 6 OpenAlex citers plus):
     - Ilango (2025), *Gödel in Cryptography: Effectively Zero-Knowledge Proofs for NP with No Interaction, No Setup, and Perfect Soundness*, `FOCS 2025` / `ECCC`, `10.1109/FOCS63196.2025.00058`
     - Buss (2012), *Towards NP-P via proof complexity and search*, *APAL*, `10.1016/j.apal.2011.09.009`
     - Beyersdorff–Sadowski (2011), *Do there exist complete sets for promise classes?*, `10.1002/malq.201010021`
     - Beyersdorff–Datta–Krebs–Mahajan–Schickinger–Sarma–Tewari–Vollmer (2011), *Verifying proofs in constant depth*, `10.1145/2462896.2462898`
     - Beyersdorff–Müller (2009/2010), *Speedup for Natural Problems and NP=?coNP*, `arXiv:0906.3765`
     - Mareček (2012), PhD thesis *Exploiting structure in integer programs*
     - *Pseudo proof systems and hard instances of SAT* (2017 preprint of Malý–Müller 2018, `CorpusId:4229337`)
     - *Optimal Algorithms and Proofs* (2015, `CorpusId:6176612`)
     - *Proof complexity (11w5103)* (BIRS 2011 workshop report)
     - *First Russian-Finnish Symposium on Discrete Mathematics* (2011) / *Annals of Pure and Applied Logic* (unlinked venue record)
   - `DOI:10.3233/FI-2014-1036` (Itsykson–Sokolov 2014): `citationCount=1` — Knop (2015), *Circuit Lower Bounds for Average-Case MA*, `10.1007/978-3-319-20297-6_18`.
8. **Live OpenCitations & Crossref:**
   - `OC doi:10.1007/s00224-011-9354-3`: 3 citations (subset of OA/S2: `10.1145/3717823.3718182`, `10.1002/malq.201700009`, `10.1007/978-3-642-25591-5_48`).
   - `OC doi:10.4230/LIPIcs.STACS.2010.2477`: 0 citations.
   - `Crossref 10.1007/s00224-011-9354-3`: `is-referenced-by-count=3`.
9. **Full-source check of `arXiv:2408.07408` (Egidy–Glaßer, *STOC 2025*):**
   - Downloaded `.src` via `tools/arxiv_fetch.py eprint 2408.07408` and grepped all `.tex`/`.bbl`: cites `[HIMS12]` only in `5-conclusion.tex` (*"the difficulty to find optimal heuristic proof systems for complex sets"*); unrelated to automatizability / correct proofs.
10. **Web searches (`search_web`):**
    - `"On optimal heuristic randomized semidecision procedures" "automatizable" OR "almost proofs" OR "quasi-correct"`, `"10.1007/s00224-011-9354-3" OR "TR10-193" OR "0908.2707" cited OR proof OR theorem`, `"Hirsch" "Itsykson" "heuristic proof system" "automatizable" 2012..2026`, `"Hirsch" "Itsykson" "Monakhov" "Smal" "2012" "heuristic"`, `"weakly automatizable heuristic proof" OR "almost proofs" "heuristic proof system"`, `"Itsykson" "Sokolov" "heuristic proof" OR "heuristic acceptor" OR "optimal heuristic"`, `"heuristic proof system" "automatizable" -Smal`, `"quasi-correct" "proof system" OR "heuristic proof" OR "almost proofs" "Hirsch"`, `"optimal heuristic" "proof system" OR "heuristic acceptor" -0908.2707 -TR10-193`, `"Optimal Algorithms and Proofs" "Hirsch" OR "Itsykson" OR "Smal" OR "Sokolov" OR "2015"`, `"2408.07408" ...`, `"pseudo proof systems and hard instances" ...`, `"Gödel in Cryptography" "Ilango" ...`, `"Optimal heuristic algorithms for the image of an injective function" ...`, `"Towards NP-P via proof complexity and search" ...`. **0 resolutions found.**

## 3. Near Misses (Why None Resolve the Target)

- **Smal (2010), `smal_msruk10.pdf` (Def. 2.7 / Thm. 2.2):** Directly verified to cover only *"quasi-correct"* proofs ($\ge 1/4$), not correct $\Pi^{(d)}$-proofs ($\ge 1/2$).
- **Itsykson–Sokolov (2014), `FI` (`10.3233/FI-2014-1036`):** Studies heuristic *non-deterministic* algorithms and short heuristic proofs (not automatizability / correct-proof extraction from heuristic acceptors; Oct 2013 `heuristic.pdf` read in Gate 1 cites `[HIMS12]` only as optimal *weakly* automatizable). Only 1 citer (Knop 2015, average-case MA circuit LBs).
- **Egidy–Glaßer (2025), `arXiv:2408.07408` / *STOC 2025*:** Relativized non-existence of optimal proof systems for complex sets; verified in `.tex` to cite `[HIMS12]` only as a remark in the conclusion.
- **Ilango (2025), *Gödel in Cryptography* (*FOCS 2025*):** Effectively zero-knowledge non-interactive proofs with no setup and perfect soundness, using Krajíček–Pudlák–style non-existence of optimal proof systems; unrelated to heuristic acceptors / correct-proof automatizability.
- **Malý–Müller (2018), *MLQ* (`10.1002/malq.201700009`):** Links Krajíček's pseudo proof systems to hard satisfiable sequences for SAT; unrelated.
- **Hirsch–Itsykson–Nikolaenko–Smal (2012) & Hirsch–Itsykson (2012, *IPL*):** Optimal heuristic algorithms for image of an injective function / optimal randomized acceptor for graph nonisomorphism; neither addresses automatizing correct proofs.
- **Buss (2012), *APAL*:** General survey on proof complexity and search; no resolution of `TR10-193` §6 Bullet 1.

## 4. Uncovered Scope (Explicitly Flagged)

- **OpenAlex rate limits (HTTP 429):** `filter=cites:W2963771155` (5 citers of `arXiv:0908.2707`) and OpenAlex keyword search returned HTTP 429.
- **Semantic Scholar rate limits (HTTP 429):** `ARXIV:0908.2707` and `CorpusId:6176612` (*"Optimal Algorithms and Proofs"*, 2015 — could not fetch authors/abstract directly; web search surfaced only HIMS/HINS/Itsykson–Sokolov) returned HTTP 429.
- **DBLP JSON API:** returned non-JSON body.
- **Zenodo `0908.2707`:** read timeout.
- **`isitsolved.com` `/api/posed?q=`:** does not filter server-side by `q` (returns 60 unfiltered open items); only `/api/search` is query-filtered.
- **Paywalled / unread full texts:** `ToCS 51(2):179-195` (not diffed against `TR10-193`), `FI 2014` journal PDF (only Oct 2013 preprint checked in Gate 1), `Buss 2012` full PDF, `Ilango 2025` full PDF, `Malý–Müller 2018` full PDF.
