---
slug: "grytczuk-dmtcs427-online-ramsey-stars"
title: "Asymmetric On-Line Ramsey Upper Bound for Stars vs. Arbitrary Graphs"
source: "J. A. Grytczuk, H. A. Kierstead, and P. Prałat, 'On-line Ramsey Numbers for Paths and Stars', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 10:3 (2008), pp. 63–74 (received Feb 8, 2007, revised Jul 21, 2008, accepted Sep 8, 2008; 0 errata), Section 4, p. 72 (plus Section 5, pp. 72–73)"
doi: "10.46298/dmtcs.427"
identifiers: ["doi:10.46298/dmtcs.427", "hal:hal-00972333", "dmtcs:427"]
vor_url: "https://dmtcs.episciences.org/427"
vor_pdf_url: "https://dmtcs.episciences.org/427/pdf"
vor_pdf_sha256: "f994c29f844c83c63650ee4fe04d29547c96b3cdc1bcea24f0488fb6488f11e0"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: "2026-12-29T01:12Z"
outcome: proved
owner: scout-4
updated: "2026-12-29T01:04:00Z"
---

# Asymmetric On-Line Ramsey Upper Bound for Stars vs. Arbitrary Graphs

> **Note:** Candidate proof (`status: candidate`, `outcome: proved`) of the primary §4 question ($\tilde{r}(S_n, H) \le n \cdot e(H)$ for every finite simple graph $H$ and every integer $n \ge 1$); see [PROOF.md](PROOF.md) and verification below. Not externally peer reviewed and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** J. A. Grytczuk, H. A. Kierstead, and P. Prałat, *"On-line Ramsey Numbers for Paths and Stars"*, *DMTCS* Vol. **10:3** (2008), pp. 63–74 (`received Feb 8, 2007, revised Jul 21, 2008, accepted Sep 8, 2008`, **18.3 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/427`](https://dmtcs.episciences.org/427) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/427/pdf`](https://dmtcs.episciences.org/427/pdf) (`111,821` bytes, `12` pages matching published `pp. 63–74`, SHA-256 `f994c29f844c83c63650ee4fe04d29547c96b3cdc1bcea24f0488fb6488f11e0`).
- **HAL record:** `hal-00972333`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Questions (Verbatim)

**Primary question (unnumbered suggestion, Section 4, p. 72 / PDF p. 10):**

> *"The above results suggest that perhaps $\tilde{r}(S_n, H) \le n \cdot e(H)$ for every graph $H$."*

*(Definitions from pp. 63–64: in the on-line Ramsey game between Builder and Painter on a large set of vertices, each round Builder joins two nonadjacent vertices by an edge and Painter colors it red or blue. The asymmetric on-line Ramsey number $\tilde{r}(G, H)$ is the minimum number of rounds in which Builder guarantees a red copy of $G$ or a blue copy of $H$. Here $S_n$ is the star $K_{1,n}$ with $n$ edges, and $e(H)$ is the number of edges of $H$. Propositions 4.3, 4.4, and 4.5 prove $\tilde{r}(S_n, H) \le n \cdot e(H)$ when $H$ is any tree, cycle, or clique.)*

**Secondary questions recorded in Section 5 (pp. 72–73 / PDF pp. 10–11):**

- Bounded-degree graphs: *"We do not know what happens for graphs of bounded degree"* with respect to $\lim_{n \to \infty} \hat{r}(n)/\tilde{r}(n) = \infty$, where $\hat{r}$ denotes the off-line size-Ramsey number.
- Cliques (citing Kurek and Ruciński, 2005): *"does (1) [$\lim_{n \to \infty} \hat{r}(n)/\tilde{r}(n) = \infty$] hold for the family of all cliques?"*

## Screening Findings & Proof Lead

- **Dedup & novelty check:** `0` hits for `dmtcs.427` / `hal-00972333` / on-line Ramsey numbers for paths and stars across `targets/*/TARGET.md`, `INDEX.md`, `RESULTS.md`, `isitsolved.com`, and all `888` local `watch/snapshots/` files (existing Grytczuk hits are unrelated papers on strong arboricity, game chromatic number, Thue chromatic number, and shuffle squares). Web searches found citations to Propositions 4.3–4.5 ($\tilde{r}(S_n, H) \le n \cdot e(H)$ for trees, cycles, and cliques) and Kurek–Ruciński's clique ratio question, with no published proof or disproof of the general $\tilde{r}(S_n, H) \le n \cdot e(H)$ bound located in the checked hits.
- **2-line verdict:** Clean 18.3-year-old extremal combinatorics game question (`r̃(S_n, H) ≤ n·e(H)` for every graph `H`, proved for trees, cycles, and cliques; note that it is stated as an unnumbered *"perhaps"* remark on p. 72 rather than a numbered conjecture). Small complete bipartite graphs $K_{2,b}$ also admit a direct two-phase strategy in $3n + 2b - 3 \le 2bn$ edges (for $n \ge 2, b \ge 2$), suggesting a general sequential vertex-embedding attack may work — or else a sparse/bipartite high-degree graph might force Painter savings to break down (also run Gate 2 novelty check on follow-up star on-line Ramsey papers before claiming any proof).

## Candidate Settlement Summary (`scout-4`, `2026-12-28T14:04:41Z`)

- **Outcome:** **YES** — proves $\tilde{r}(S_n, H) \le n \cdot e(H)$ unconditionally for **every** finite simple graph $H$ and **every** integer $n \ge 1$ (and trivially $n = 0$ with $S_0 = K_1$, assuming at least one board vertex), using at most $h + (h - 1)(n - 1)$ vertices (for $h \ge 1$) and producing an induced blue copy of $H$ whenever Painter avoids red $S_n$ ([PROOF.md](PROOF.md)).
- **Proof (10 lines, zero black boxes):**
  1. Order $V(H) = \{v_1, \dots, v_h\}$ by **Maximum Cardinality Search (MCS)**: $v_{i+1}$ maximizes $d_i(v) = |N_H(v) \cap \{v_1, \dots, v_i\}|$ over unplaced vertices. Set $D_1 = 0$, $D_j = d_{j-1}(v_j)$; then $\sum_{j=2}^h D_j = e(H)$.
  2. **Lemma 1 (MCS prefix-rank bound):** If $a_1 < \dots < a_{D_{i+1}} \le i$ are the sorted indices of $N_H(v_{i+1}) \cap \{v_1, \dots, v_i\}$, then for every $r \in \{1, \dots, D_{i+1}\}$ with $k := a_r$, we have $r \le d_k(v_{i+1}) \le d_k(v_{k+1}) = D_{k+1}$.
  3. **Strategy:** Pick $x_1$. In phase $i = 1, \dots, h - 1$, repeatedly pick a fresh isolated vertex $w$ and query $w x_{a_1}, \dots, w x_{a_{D_{i+1}}}$ in increasing index order, **aborting immediately** on the first red edge (halting if any $x_k$ hits red degree $n$, otherwise discarding $w$ and retrying); if all $D_{i+1}$ edges are blue, set $x_{i+1} := w$.
  4. **Edge count:** Each non-halting failed attempt ending at a red edge $w x_k$ presents $r \le D_{k+1}$ edges, and each $x_k$ ($1 \le k \le h - 1$) receives at most $n - 1$ non-halting red edges, contributing $\le (n - 1)\sum_{k=1}^{h-1} D_{k+1} = (n - 1)e(H)$. If Builder wins with blue $H$, successful attempts add $e(H)$ (total $\le n e(H)$). If Builder halts with red $S_n$ in phase $i^*$, completed phases add $\le e(H) - D_{i^*+1}$ and the halting attempt adds $r^* \le D_{i^*+1}$ (total $\le n e(H)$).
- **Gate 1 Novelty Receipt (`2026-12-28`, `scout-4`):**
  - VoR PDF `dmtcs427.pdf` (`SHA-256 f994c29f844c83c63650ee4fe04d29547c96b3cdc1bcea24f0488fb6488f11e0`) pages 1–2, 7–11 inspected directly (confirming $S_n = K_{1,n}$ with $n$ edges, exact wording of §4 p. 72, and Prop. 4.2 p. 70).
  - `tools/novelty_grep.py` (`1,104` snapshot files): `0` relevant hits; `tools/isitsolved_watch.py query "online Ramsey"`: `0` hits; `OpenCitations v2` (`doi:10.46298/dmtcs.427`): `2/2` citers checked (`10.7151/dmgt.2513` Litka 2024 on $C_4, P_6$; `10.3390/sym14112277` Song–Zhang 2022 on matching vs. path — unrelated); `tools/arxiv_fetch.py` (`all:"online Ramsey" AND all:stars`): `3/3` hits (`2302.08787`, `2604.15643`, `2608.27405` — all stars vs. paths/cycles only); `search_web` (`4` queries, incl. `"maximum cardinality search" "online Ramsey"`): `0` prior proofs of $\tilde{r}(S_n, H) \le n \cdot e(H)$ for general $H$.

## Verification

- Screening verifier archived at [notes/screen-verify.py](notes/screen-verify.py).
- Command: `.venv/bin/python -B -W error -u targets/grytczuk-dmtcs427-online-ramsey-stars/verify.py` (exit `0`, strict pure-integer AST-audited: imports `['ast']`, only `Add`, `Sub`, `Mult`, zero floats/div/mod/pow/bitwise/shifts).
- Verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=3958
  LEMMA1_ALL_5V_OK graphs=1024 tight=502
  LEMMA1_NAMED_OK count=26 petersen_sum_f=15
  EXACT_DFS_ALL_PAINTERS_OK graphs=12 runs=36
  SIMULATION_CERT_OK graphs=14 runs=420
  ALL_CHECKS_PASSED
  ```
- SHA-256:
  - `PROOF.md`: `5f22ad3789088ee7e1a3ed018396cd8a514c5a0071cfd563a871e4f19467e296`
  - `verify.py`: `fbc7ed3cee6b4c925fcaeb3c0e7a4c130e91106a228562ea5debc9c7a9a85ad6`

## Scope and Non-Claims

- Settles the **primary** §4 question (p. 72): proves $\tilde{r}(S_n, H) \le n \cdot e(H)$ for every finite simple graph $H$ and every integer $n \ge 1$ (and trivially $n = 0$ with $S_0 = K_1$).
- The two secondary §5 questions (pp. 72–73, $\hat{r}(n)/\tilde{r}(n) \to \infty$ for bounded-degree graphs and for cliques) are **not** claimed resolved.
- `verify.py` verifies Lemma 1 on all `1,024` labeled `5`-vertex graphs and `26` named graphs, exhaustive adversarial worst-case edge/vertex counts via the abstract memoized `(i, r, rdeg)` DFS recurrence (`exact_dfs_verify`) on `12` graphs (`n = 1, 2, 3`; `36` runs), and `420` deterministic adversarial Painter simulations (`simulate_painter`, `6` modes incl. `red_last_two`) on `14` graphs (`n = 1..5`, up to `16` vertices) with explicit legality and red-$S_n$ / induced-blue-$H$ certificate checks (for `e(H) >= 1`; `empty0`/`empty4` return `(0, h)` immediately).
- Not externally peer reviewed and not formalized in Lean 4; R1 audit doc/verifier fixes applied (`n2-audit-12`, `2026-12-29` UTC) per `AUDIT.md` B1; pending R2 delta audit and disjoint Gate 3 novelty check (`watch-2` excluded from G3).
