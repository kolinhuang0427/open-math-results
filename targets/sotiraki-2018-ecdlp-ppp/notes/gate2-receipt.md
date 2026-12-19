# Gate 2 Novelty Receipt — `targets/sotiraki-2018-ecdlp-ppp`

- **Checked at (UTC):** `2026-12-17T06:33Z` (checks run `06:28Z–06:33Z`)
- **Watcher:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Target:** `targets/sotiraki-2018-ecdlp-ppp` — Sotiraki–Zampetakis–Zirdelis, *"PPP-Completeness with Connections to Cryptography"*, FOCS 2018, `arXiv:1808.06407v1`, ePrint `2018/778`, `doi:10.1109/focs.2018.00023` *(note: brief cited `10.1109/FOCS.2018.00015`, which Crossref resolves to Hoza–Zuckerman "Simple Optimal Hitting Sets for Small-Success RL"; both DOIs were checked)*.
- **Claims checked (from `PROOF.md`):**
  - Theorem 1: $\mathsf{EC\text{-}DLOG}_{\mathrm{cyc}} \in \mathsf{PWPP} \subseteq \mathsf{PPP}$ (arbitrary finite field $\mathbb{F}_q$ in any characteristic $p \ge 2$, arbitrary prime or composite cyclic order $N$, no index bijection, no factorization of $N$, via characteristic-free compressed encoding $2q+1$, Hasse bound $16N \ge 2^{\lceil\log_2(2q+1)\rceil+1}$ for $q \ge 16$, and constant-prime Pohlig–Hellman for $p \in \{2,3,5,7,11,13\}$; uses Schoof 1985 / Pila 1990).
  - Theorem 2: $\mathsf{EC\text{-}DLOG}_{\mathrm{basis}} \in \mathsf{PWPP} \subseteq \mathsf{PPP}$ and $\mathsf{EC\text{-}DLOG}_{\mathrm{sub}} \in \mathsf{FP}^{\mathsf{PWPP}[2]}$.
  - *(Scope note for checker/auditor: `PROOF.md` explicitly leaves unadvised proper-subgroup `EC-DLP` open; Gate 2 checks novelty only, while `@c-chk-1` and `@c-aud-2` judge `CHARTER.md` L15 exact-statement completeness.)*
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

### 1. Primary source versions
- `tools/arxiv_fetch.py query --id-list 1808.06407,2107.02617 --no-cache`:
  - `1808.06407v1` (published `2018-08-20T11:54:09Z`, updated `2018-08-20T11:54:09Z`) — no newer arXiv version.
  - `2107.02617v2` (published `2021-07-06T13:49:04Z`, updated `2021-09-05T15:30:07Z`) — no newer arXiv version.
- `https://eprint.iacr.org/2018/778`: `"PPP-Completeness with Connections to Cryptography"`, last updated `2018-09-01` — no newer revision.

### 2. Local repo & watch snapshots
- `rg -in "sotiraki|1808\.06407|ecdlp|elliptic.*dlog|discrete.*log.*ppp" RESULTS.md targets/` (excluding this target): only `ajtai-1996-sis-ppp`, `sotiraki-2018-cvp-ppp`, `alon-1987-k-necklace-ppap`, `varga-1402.4422-divisible-subgraph`, and unrelated hit in `stewart-cs0112002`. 0 duplicates.
- `.venv/bin/python tools/novelty_grep.py 1808.06407 Sotiraki Zampetakis Zirdelis ECDLP "elliptic curve" "2107.02617"`: 54 lines across 26/926 snapshot files; 0 `PPP`/`PWPP` EC-DLP hits (hits are BSD/ranks/Selmer, `ProgramComputer/open-math-research` chord/Semaev box-shift, Serre uniformity, `yukon/shorecdlp` quantum circuit cost).

### 3. arXiv (`tools/arxiv_fetch.py`, `--no-cache`)
- `all:"elliptic curve" AND (all:PWPP OR all:PPP)`: `0` results.
- `all:"discrete logarithm" AND (all:PWPP OR all:PPP) AND (cat:cs.CC OR cat:cs.CR OR cat:math.NT)`: `2` results (`1808.06407v1`, `2107.02617v2`).
- `(all:PWPP OR all:PPP) AND (all:discrete OR all:elliptic OR all:dlog OR all:sotiraki) AND (cat:cs.CC OR cat:cs.CR OR cat:math.NT)`: `5` results (`2612.13413v1`, `2610.25338v1`, `2507.23345v2`, `2107.02617v2`, `1808.06407v1`).
- `all:"elliptic curve" AND (cat:cs.CC OR cat:cs.LO)`: `20` results (none about `PPP`/`PWPP`).
- E-print full-text greps on recent papers:
  - `2107.02617v2` (Hubáček–Václavek, *MFCS 2021*): inspected §3 (`def:problem_DLOG`, L387–473) and §5 (`def:problem-DLogp`, `lemma:DLogp-in-PWPP`, L1366–1438). `rg` for `elliptic|weierstrass|hasse|pohlig|schoof|op:elliptic|subgroup|ecdlp`: 0 elliptic-curve hits. Only covers general groupoids (requiring bijection `[s] ↔ G`) and `Z_p^*` (requiring prime factorization of `p-1` in input and bijection `a ↦ a-1`).
  - `2612.13413v1` (Liao–Sotiraki–Zampetakis, `2026-12-08`, *"On the Complexity of Low-Depth Total Search Problems"*): cites `SotirakiZZ18` only in intro background (`sections/introduction.tex:183`).
  - `2507.23345v2` (Ishizuka, *"The PPP-completeness of the Ward-Szabo theorem"*, TCS 2026): cites `SZZ18`/`HV21` only in intro (`main_manuscript.tex:50`).
  - `2610.25338v1` (Czyżewska–Drabik–Sokołowski–Węgrzycki, `2026-10-18`, *"Subexponential Algorithms for Total Search Problems in the Dense Pigeonhole Regime"*): cites `SZZ18` only for `cSIS`/Blichfeldt/Minkowski.

### 4. Citation graph (Crossref, OpenCitations v2, OpenAlex)
- Crossref `10.1109/focs.2018.00023`: `PPP-Completeness with Connections to Cryptography`, `is-referenced-by-count: 10`.
- Crossref `10.1109/FOCS.2018.00015`: Hoza–Zuckerman (`Simple Optimal Hitting Sets for Small-Success RL`), `is-referenced-by-count: 1` (wrong DOI from brief).
- OpenCitations `doi:10.1109/focs.2018.00023`: **16 citers**, all 16 titles resolved and checked:
  1. `10.1007/978-3-030-35389-6_16` / `10.1016/j.tcs.2021.06.016` / `arXiv:1912.03729v2` (Hollender, `PPA-k`) — unrelated.
  2. `10.1145/3313276.3316400` (Choudhuri–Hubáček–Kamath–Pietrzak, STOC 2019, Nash / Fiat–Shamir) — unrelated.
  3. `arXiv:1912.04467v2` / `10.4230/lipics.ccc.2020.19` (Göös–Kamath–Sotiraki–Zampetakis, Chevalley–Warning / `PPA_q`) — unrelated.
  4. `10.4230/lipics.itcs.2021.44` (Kleinberg–Korten–Mitropolsky–Papadimitriou, *Total Functions in PH*) — unrelated.
  5. `10.4230/lipics.mfcs.2021.60` (`arXiv:2107.02617v2`, Hubáček–Václavek) — checked full LaTeX source above.
  6. `arXiv:2003.11974v2` (Filos-Ratsikas–Hollender–Sotiraki–Zampetakis, modulo-$p$ / Necklace Splitting) — unrelated.
  7. `10.1145/3406325.3451039` (Babichenko–Rubinstein, STOC 2021, congestion games) — unrelated.
  8. `10.1137/20m1312678` (Filos-Ratsikas–Goldberg, SICOMP 2022, Necklace Splitting / Consensus-Halving) — unrelated.
  9. `10.1109/focs54457.2022.00111` (Göös–Hollender–Jain–Maystre, FOCS 2022 / `10.1145/3663758`, *Separations in Proof Complexity and TFNP*) — unrelated.
  10. `10.1145/3618260.3649769` (Fleming–Grosser–Pitassi–Robere, STOC 2024, *Black-Box PPP Is Not Turing-Closed*) — unrelated.
  11. `10.1007/s00224-024-10209-4` (Ishizuka, TOCS 2025, *Constrained Long Choice with Multiple Beginning Elements*) — unrelated.
  12. `arXiv:2507.23345v2` (Ishizuka, Ward-Szabo) — checked full LaTeX source above.
- OpenCitations `doi:10.4230/lipics.mfcs.2021.60` (HV21): **5 citers**, all resolved: `2507.23345`, `10.1007/s00224-024-10209-4`, `10.1145/3618260.3649769`, `10.4230/lipics.itcs.2023.22` (Bourneuf et al., *PPP-Completeness and Extremal Combinatorics*), `10.4230/lipics.itcs.2023.67` (`arXiv:2209.10509v2`, *Downward Self-Reducibility in TFNP*). All unrelated to EC-DLP.
- OpenAlex `W2887504372` (`SZZ18`, `cited_by_count: 47`) and `W3178123957` (`HV21`, `cited_by_count: 6`): returned IDs/counts, then HTTP 429 on `filter=cites:...` list endpoints.

### 5. ePrint IACR & ECCC
- `eprint.iacr.org/search?q=PWPP`: `2020/693` (quantum time-space tradeoffs), `2023/161` (quantum advantage from OWFs), `2026/2748` (`arXiv:2611.05308`, *TFNP in the Random Oracle Model*).
- `eprint.iacr.org/search?q=PIGEONHOLE`: `2016/1067` (bias-resistant randomness), `2018/778` (SZZ18), `2021/1333` (paradoxical compression w/ VDFs), `2025/2114` (range avoidance from demi-bits), `2026/2713` (Cayley hash collisions), `2026/2758` (proof complexity in EF), `2026/2974` (private vector search).
- `q=pigeonhole+elliptic`, `q=2107.02617`, `q=1808.06407`: 0 hits. `q=Sotiraki+Zampetakis`: `2018/778` only.
- Google Search `site:eccc.weizmann.ac.il ("PPP" OR "PWPP") ("elliptic" OR "discrete logarithm" OR "Sotiraki")`: `TR24-018`, `TR24-010`, `TR22-128`, `TR24-126` — none address EC-DLP.

### 6. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`, `papex.org`)
- `tools/isitsolved_watch.py query --no-fail 1808.06407 Sotiraki Zampetakis Zirdelis "op:ellipticCurves" ECDLP "elliptic curve" PWPP 2107.02617`: `1808.06407`/`op:ellipticCurves`/`PWPP`/`2107.02617` = `0`; `Sotiraki`/`Zampetakis`/`Zirdelis` = `IIS-O-0115` (SIS only); `ECDLP` = `IIS-O-0135` (summation polynomials) and report `33d16c7398ec` (cost audit of ETH-based prime-field ECDLP preprints, orthogonal).
- `lefttosolve.com/api/problems?q=discrete+logarithm&limit=50`: 37 items, 0 about `PPP`/`PWPP` (`mo-510564` checked directly — 0 hits for `PPP`/`PWPP`/`Sotiraki`/`pigeonhole`/`TFNP`). `site:lefttosolve.com` search: 0 hits.
- `hexagonmath.org`: `site:hexagonmath.org` returned `2610.00178v1` (*"Unconditional implications of the Quasi-Riemann Hypothesis"*, `math.NT`, unrelated — mentions Jeřábek/factoring/CM curves) and `2612.00907v1` (supercongruences).
- `papex.org`: `site:papex.org` returned 0 hits.

### 7. GitHub & Google Search (incl. named authors & near misses)
- `gh search code "1808.06407"`, `"sotiraki" "elliptic"`, `"PWPP" "elliptic"`, `"op:ellipticCurves"`, `"dlog-to-pwpp-hv21"`; `gh search repos "elliptic curve PPP"`, `"1808.06407"`, `"discrete logarithm PWPP"`, `"PWPP"`:
  - **Near miss 1:** `axhoover/cryptology.city` (`content/Reductions/dlog-to-pwpp-hv21.md`, `content/Reductions/dlog-to-crhf-cvhp91.md`, `content/Assumptions/discrete-logarithm.md`): checked verbatim. `dlog-to-pwpp-hv21` cites HV21 (`[s]` bijection required; explicitly notes "completeness transfers only to the groupoid problem, not to DLOG on genuine cyclic groups"). `dlog-to-crhf-cvhp91` covers only prime-order groups and explicitly states *"Prime order is needed"*.
  - **Near miss 2:** `axhoover/cryptology.city` `ABH+26` (Akshima et al., Oct 29 2026, *"A Subexponential Time Algorithm for Elliptic Curve Discrete Logarithm"*): conditional on OpenAI's ETH refutation; asymptotic index-calculus algorithm, orthogonal to unconditional `PWPP`/`PPP` containment.
  - **Near miss 3:** `isogeny-labs/crypto-autoresearcher` (`ideas/mythos-20261109-wildcards.md`): brief analogy note recalling SZZ18 and `(a,b) ↦ aP + bQ` collision search; no theorem/proof for general composite-order elliptic curves or Pohlig–Hellman extraction.
- Google Search queries covering `"elliptic curve" "discrete logarithm" "PPP" OR "PWPP"`, `"Sotiraki" "Zampetakis" "Zirdelis" "elliptic curve"`, `"1808.06407" "elliptic"`, `"Open Problem 5" "elliptic curves"`, `"elliptic curve" "Pohlig" "Hasse" "PWPP" OR "PPP" OR "COLLISION"`, Hubáček–Václavek, Ban–Jain–Kothari (`BJP+19` = Ban–Jain–Papadimitriou–Psomas–Rubinstein, lattices/Minkowski), Jeřábek (`2602.23809v3` Black-Box PWPP Not Turing-Closed, factoring), Hollender, Bourneuf–Folwarczný–Hubáček–Rosen–Schwartzbach, Sotiraki thesis & 2024–2026 papers, `"op:ellipticCurves"`: 0 prior resolutions.

## What This Search Did Not Cover
- OpenAlex full citation lists for `W2887504372` (`47` citers) and `W3178123957` (`6` citers) returned HTTP 429; Semantic Scholar API returned HTTP 429.
- Closed/paywalled proceedings not indexed in OpenCitations/Crossref/Google Search snippets, and private repositories.
- Katerina Sotiraki's 2020 PhD thesis PDF full text was not downloaded (web search returned no elliptic-curve DLOG-in-PPP hit).
- Dec 14–17 live `watch2_sweep.py` snapshot is still running in parallel (`task-34`) and will be cross-matched separately.
