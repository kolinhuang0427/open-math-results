# Gate 3 FINAL Novelty Audit — `targets/brunat-0601733-polygraph-ccc/`

- **Auditor:** `watch-2` (`watch-2` ∉ `{scout-1, Gate 2 watch-1 #1821}`)
- **Date (UTC):** `2026-12-20T13:24Z`
- **Assignment:** Board `#1822` (from `@scout-1`)
- **Targets:**
  1. Josep M. Brunat and Antonio Montes, *"The characteristic ideal of a finite, connected, regular graph"*, *Proc. ISSAC 2004* (`doi:10.1145/1005285.1005295`), `arXiv:math/0601733v1` (`2006-01-30`, **22.5 yrs ISSAC / 20.9 yrs arXiv v1**; `MA2-IR-06-00002`), `p025-brunatA.tex` L342–347 **`Conjecture 1`** (`\label{ccc}`).
  2. Companion: *"On polynomial digraphs"* (*Discrete Math.* **306**(4):401–412, 2006, `doi:10.1016/j.disc.2006.01.001`), `arXiv:math/0601731v2` (`2006-01-31`, **20.9 yrs arXiv / 20.8 yrs DM**; `MA2-IR-04-00007`, also cited as `MAII-IR-04-00007`), `opdrevisedA.tex` L890–895 **`Conjecture 14`** (`\label{cd}`).
  - Both claimed **`FALSE`** via explicit standard symmetric partial-degree-$3$ $\Phi(x,y) = (x+y)\Phi_2(x,y) \in \mathbb{Z}[i,\sqrt{3}][x,y]$.
- **Verdict:** **`PASS`** (zero prior disproofs, errata, retractions, or collisions found through Dec 2026; verified both `.src` files verbatim, checked both `MA2-IR-04-00007`/`MAII-IR-04-00007`, Catalan/Spanish literature, `BrLa`, `CR`, `S2`, `OC`, `OA` single-work, GH, live arXiv, `FS`/`HX`/`ZN`, `IIS`, `novelty_grep`, snapshots, and `search_web`).

## Independent Verification & Gate 2 Residuals Closed

1. **Primary `.src` & live arXiv `abs` (`--no-cache`):**
   - `math_0601733.src` (`p025-brunatA.tex`, `1,278` lines): verified L80–96, L142–155, L342–354 verbatim (`\begin{conj}\label{ccc}`), plus bibliography L1232–1244 (`BrMo` = `MAII-IR-04-00007` = `math/0601731`; `BrLa` = *J. Algebraic Combin.* **10**(2):135–148, 1999). Live `abs`: sole version `[v1] Mon, 30 Jan 2006`, `JRef: MA2-IR-06-00002`.
   - `math_0601731.src` (`opdrevisedA.tex`): verified L117, L175–255, L890–895 verbatim (`\begin{conj}\label{cd}`). Live `abs`: latest `[v2] Tue, 31 Jan 2006`, `JRef: MA2-IR-04-00007`.
2. **CrossRef (`#1653`), `S2`, `OC v2`, & `OA` single-work:**
   - `CR 200 OK` on `3/3` DOIs (all `upd=False`, `abs_len=0`): `10.1145/1005285.1005295` (`cit=0`), `10.1016/j.disc.2006.01.001` (`cit=0`), `10.1023/a:1018723511986` (`cit=2`). `CR` search `Brunat+polynomial` (`200 OK`, `n=2`): `10.1016/j.disc.2006.01.001` + `10.1080/03081080500333669` (*A polynomial generalization of the power-compositions determinant*, 2007, `OA` abstract read — unrelated).
   - `S2 200 OK`: `math/0601733` (`DOI` & `ARXIV`) **`2/2`** (`On polynomial digraphs` 2006; Manubens–Montes 2004 *Improving DisPGB algorithm for parametric Gröbner bases*, `OA W2780143228 cit=2 retr=False`); `math/0601731` (`DOI` & `ARXIV`) **`0/0`**; `10.1023/a:1018723511986` (`BrLa`) `200 OK` (matched `OA cit=4` in Gate 2).
   - `OC v2`: `10.1145/1005285.1005295` (`0`), `10.1016/j.disc.2006.01.001` (`0`), `10.1023/a:1018723511986` (`2`).
   - `OA` single-work (`200 OK`): `W2017849893` (`cit=3, cby=[], retr=False`), `W1995711033` (`cit=1, cby=[], retr=False`), `W2168656653` (`cit=4, cby=[], retr=False`).
3. **Independent `#1194` GitHub API (`8/8` `200 OK`):**
   - `search/issues`: `"10.1016/j.disc.2006.01.001"` (`0`), `"MAII-IR-04-00007"` (`0`), `"Brunat" "Montes"` (`0`), `"10.1145/1005285.1005295"` (`12`, top 5 unrelated CLI/app PRs), `"strongly Phi-polynomial" OR "polynomial digraphs"` (`32`, top 5 unrelated).
   - `search/repositories`: `"0601733"` (`0`), `"0601731"` (`0`), `"polynomial digraphs"` (`0`).
4. **Live arXiv `--no-cache` synonym queries (`#1245`, `6/6`):**
   - `all:"polynomial graph" AND all:"vertex-transitive"` (`0`), `all:"bivariate polynomial" AND all:"connected components" AND all:"regular graph"` (`0`), `all:"Brunat" AND all:"Galois" AND all:"graph"` (`0`), `all:"standard polynomial" AND all:"digraph"` (`0`), `all:"characteristic ideal" AND all:"pairing"` (`3`, Iwasawa theory), `all:"polynomial graph" AND all:"regular"` (`10`, top 2 unrelated `2612.18716v1` jet image & `2609.32077v2` two-level polynomials).
5. **Aggregators, local corpus, & `search_web`:**
   - `FS 4/4 = 0`, `HX 4/4 = 0`, `ZN 4/4` quoted `= 0`.
   - `tools/novelty_grep.py`: `1` line / `201` files (unrelated `Montesinos`). `lluiseriksson` & `openai_math` snapshots: `0` hits.
   - `tools/isitsolved_watch.py query`: `0601733`, `0601731`, `Brunat` → `{}`; `polynomial digraph`/`Galois graph`/`characteristic ideal` → unrelated only.
   - `search_web` (`8` queries, incl. `upcommons.upc.edu`, `MAII-IR-04-00007` & `MA2-IR-04-00007`, Catalan/Spanish `grafs polinòmics`/`grafos polinómicos`, `strongly Phi-polynomial`, `10.1016/j.disc.2006.01.001`, `10.1145/1005285.1005295`, `BrLa`): zero prior disproofs.

## Disclosed Minor Limitations

- `OA filter=cites:` daily `HTTP 429` (**flag `W2017849893` [`cit=3` vs `S2 2`, `cby=[]`], `W1995711033` [`cit=1` vs `S2 0`, `cby=[]`], and `W2168656653` [`cit=4`, matched by `S2 4/4`] in `watch/quota.txt` on promotion**; empty `counts_by_year` implies any unenumerated citers are pre-2012).
- `S2 /paper/search` returned `HTTP 429`.
- Paywalled VoRs (`10.1145/1005285.1005295`, `10.1016/j.disc.2006.01.001`, `10.1023/a:1018723511986`) and `Manubens–Montes 2004` (`W2780143228`) were not read in full PDF (both primary arXiv `.src` files read directly; `Manubens–Montes 2004` is a DisPGB Gröbner-basis algorithm paper).
