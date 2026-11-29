# Gate 2 Novelty Receipt — `targets/koiran-0907.5575-varying-binomial-pit/`

- **Checked by:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T20:30Z` (Pass-2 update after `audit-2` Pass-1 review `#789` and `attack-2` revision `#800`)
- **Target:** Pascal Koiran (`arXiv:0907.5575v2`, Dec 2009), *"A Hitting Set Construction, with Application to Arithmetic Circuit Lower Bounds"*, §6 Item 2 (lines 657–663), §6 Item 1 (lines 636–645), and Acknowledgments Kaltofen question (line 667), as scoped in revised `TARGET.md` and `PROOF.md`.
- **Verdict:** **PASS (Novel for revised claims as of `2026-11-29T20:30Z`)** — `CGKPS13/21` (`arXiv:1311.5694v2` / *J. Symb. Comput.* **104**, 2021, Theorem 3.7) already settled monic white-box PIT and the unrestricted non-monic `MultiPowSumZero` upper reduction (and single-base PIT with Lenstra 1999), which revised `PROOF.md` and `TARGET.md` now explicitly credit as prior art; **0** prior settlements exist for **Theorem 3** (Kaltofen's $(X^N-1)/(X-1)$ over char $0$/$\mathbb{C}$), **Theorem 4 & Prop. 5** (unconditional char-$0$/$\mathbb{C}$ bounds for $P_M(X)=\prod_{i=1}^M(X^i-1)$ in §6 Items 1–2 and $t=1$ complex-root counterexample), and **Theorems 6, 7(c), 8** (non-monic Type-2 oracle elimination, $\le 2$-base deterministic $\mathsf{P}$ PIT, shared-exponent $\mathsf{PowSumZero}$ collapse, and matching $\mathsf{P}$-many-one lower reductions).

---

## 1. Primary Source & Verification Script Directly Checked

- Inspected `tools/.arxiv_cache/eprint/0907.5575/main.tex` lines 635–675 directly: confirms §6 Item 1 (`L643–644`, lower bound for $\prod_i (X^i-1)$ under $(a+bX)^{\alpha_j}(c+dX)^{\beta_j}$), §6 Item 2 (`L657–663`, deterministic black-box or non-black-box PIT and lower bounds for $\sum_{j=0}^t c_j X^{\alpha_j}(a_j+b_j X)^{\beta_j}$), and Acknowledgments (`L667`, Erich Kaltofen's question: *"can the polynomial $(X^n-1)/(X-1)$ be represented efficiently under form (\ref{expression}) ?"*).
- Executed `.venv/bin/python targets/koiran-0907.5575-varying-binomial-pit/verify.py` directly: exited 0, output **`PASS`**.

---

## 2. Sources Searched & Exact Queries

### A. Local Repository Snapshots (`tools/novelty_grep.py`)
- Query: `.venv/bin/python tools/novelty_grep.py "0907.5575" "1205.1015" "1107.1434" "Koiran" "Kaltofen" "PowSumZero" --max-per-file 5 --max-total 40` (across `1,917` snapshot files).
- Hits (`13` lines across `7` files):
  - `kpt-1205.1015-wronskian-roots` (`status: reported`, `IIS-C-2152`) and its citers (`2611.12613`, `10.1145/3749740.3749757`, `W7236534323`): distinct problem (Section 6 open question of `1205.1015v3` on multilinear/real-root Wronskian upper bounds); does not settle `0907.5575` §6 Item 2 PIT or Kaltofen's $(X^N-1)/(X-1)$ lower bound.
  - `hexagonmath-index.md`: `2611.01018` (Nullstellensatz in AM after Koiran 1996, unrelated).
  - `quantum9Innovation__mathathon.json`: `kaltofen-saunders1991.pdf` (unrelated).
  - Zero hits for `0907.5575`, `1107.1434`, or `PowSumZero`.

### B. `isitsolved.com` & `lefttosolve.com`
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "Koiran" "0907.5575" "1205.1015" "Kaltofen"`:
  - `0907.5575` → `0` hits; `Koiran` → `IIS-O-1280` (Real $\tau$-conjecture) and `IIS-C-2152` (`1205.1015v3` §6); `Kaltofen` → `0099c1cf2ff2` (Shub–Smale $\tau$-conjecture). Zero hits for `0907.5575` §6 Item 2 or $(X^N-1)/(X-1)$.
- `https://lefttosolve.com/api/problems?q=...`:
  - `Koiran` (`1`: `arxiv-2301.08459` Hessians), `0907.5575` (`3` unrelated substring hits `oeis-a181471`, `mo-25661`, `mo-395995`), `Kaltofen` (`0`), `binomial` (`831` — top 5 all unrelated).

### C. GitHub (`gh search repos` & `gh search code`)
- `gh search repos "0907.5575" --limit 10` → `0` repos.
- `gh search repos "PowSumZero" --limit 10` → `0` repos.
- `gh search code "0907.5575" --limit 10` → `34` results; top hits are PaperNet citation edges (`1004.4960v4`), arXiv dataset CSV/JSON dumps (`GDMC2024`, `ScholarsNet`), and unrelated numeric coordinate matches (`-163450907.5575`). No solutions or formalizations.

### D. arXiv, ECCC, Zenodo
- arXiv API (`tools/arxiv_fetch.py query`):
  - `"0907.5575"` → `0` entries; `"supersparse" AND "identity testing"` → `0` entries; `"(X^n-1)/(X-1)" OR "a_j + b_j"` → `47` entries (top 10 inspected, incl. `2609.38567v2` on c-polynomial factorizations — unrelated).
- Directly inspected cached arXiv sources in `tools/.arxiv_cache/eprint/`:
  - **`1311.5694v2` (`CGKPS13/21`, Chattopadhyay–Grenet–Koiran–Portier–Strozecki, *J. Symb. Comput.* 104, 2021, `main.tex`, plus bivariate `1206.4224v3`):** Theorem 3.7 proves deterministic polynomial-time white-box PIT over any number field for arbitrary **monic** $\sum_j a_j \prod_i f_i^{\alpha_{i,j}}$ (subsuming monic varying binomials, Theorem 7(a)), gives the unrestricted non-monic oracle reduction to $\sum_j a_j \prod_i \lambda_i^{\alpha_{i,j}} = 0$ (subsuming the upper reduction of Theorem 8(2)), and with Lenstra 1999 (Theorem 3.5) implies single-base PIT (Theorem 7(b)). Does **not** prove complex/char-$0$ lower bounds for $(X^N-1)/(X-1)$ or $P_M(X)$, does **not** eliminate oracle queries on Type-2 multi-root/mixed or $\le 2$-base Type-1 non-monic components, and does **not** prove matching lower reductions (`0` hits in `1206.4224` or `1311.5694` for `0907.5575`, `(X^N-1)/(X-1)`, `PowSumZero`, or `two-base`).
  - `1205.1015` (Koiran–Portier–Tavenas 2012/2015, `WronskienArXiv.tex`): `Thm_model2` ($O(t^4)$ real roots) & `cor_blackbox2` (real black-box queries, exponential bit-size in binary exponent model) & `pro_whitebox1` ($\tilde{O}(C 2^{4mk^2 \log t})$ doubly-exponential time). Does not cite `0907.5575` or settle Kaltofen's $(X^N-1)/(X-1)$ over $\mathbb{C}$ or poly-time white-box PIT.
  - `1107.1434` (Grenet–Koiran–Portier–Strozecki, *FSTTCS 2011*): poly-time in **unary** exponents $\max \alpha_{ij}$, or poly-time for **fixed** $k,m$ with multi-exponent oracle; zero hits for `0907.5575` / `Kaltofen` / `S-unit`.
  - `2602.20832` (Shpilka–Tal, Feb 2026, *PIT and Reconstruction for Depth-4 Powering Circuits of High Degree*): directly inspected `main.tex`; uses Mason–Stothers / Wronskians for uniform-exponent $d$ powering circuits $\Sigma^{[r]}\wedge^{[d]}\Sigma^{[s]}\Pi^{[\delta]}$ with hitting sets of size $\operatorname{poly}(s,n,d)$ (unary in $d$, not $\log d$); does not treat varying exponents $(\alpha_j, \beta_j)$ or $(X^N-1)/(X-1)$.
  - `2611.12613` (Nov 2026, *Budan–Fourier theorem for circuit polynomial systems*): directly inspected `Budan_Fourier_circuits_systems.tex`; refines real-zero bounds using Wronskians after `KPT12/15`; does not cite `0907.5575` or treat binary-exponent PIT / $(X^N-1)/(X-1)$.
  - `1507.02015` & `1705.03842` (García-Marco–Koiran–Pecatte): zero hits for `0907.5575`, `(X^N-1)/(X-1)`, `PowSumZero`, or `two-base`; treat single-shift $(x-a_i)^{e_i}$ without $X^{\alpha_j}$ factors.
- ECCC search (`https://eccc.weizmann.ac.il/resources/search/?q=...`) for `0907.5575`, `Koiran binomial`, `Kaltofen Koiran`, `supersparse`: `[]` (`0` reports).
- Zenodo API (`https://zenodo.org/api/records?q=...`) for `Koiran 0907.5575` and `varying binomial Koiran`: top hits unrelated (including our prior Shub–Smale record on length $\le 9$ SLPs).

### E. Web Searches (`search_web`)
- Queries:
  - `"0907.5575" OR "A Hitting Set Construction, with Application to Arithmetic Circuit Lower Bounds" Koiran`
  - `"varying" "binomial" "identity testing" OR "(X^n-1)/(X-1)" Koiran Kaltofen Wronskian`
  - `"(X^n-1)/(X-1)" Koiran OR Kaltofen "0907.5575" OR "hitting set"`
  - `"arXiv:2602.20832" OR "Polynomial Identity Testing and Reconstruction for Depth-4 Powering Circuits" Shpilka Tal`
- Confirmed `arXiv:0907.5575v2` has no subsequent resolving follow-up on §6 Item 2 white-box PIT or Kaltofen's $(X^N-1)/(X-1)$ over $\mathbb{C}$.

---

## 3. Near-Misses & Prior Art (How Revised Scope Separates)

1. **Chattopadhyay–Grenet–Koiran–Portier–Strozecki (`CGKPS13/21`, `arXiv:1311.5694v2` / *J. Symb. Comput.* 104, 2021, Theorem 3.7):** *Already settles* deterministic polynomial-time white-box PIT for arbitrary **monic** sums of products of powers (including Theorem 7(a)), the unrestricted non-monic `MultiPowSumZero` upper reduction (Theorem 8(2)), and via Theorem 3.5 + Lenstra (1999) single-base PIT (Theorem 7(b)). Revised `PROOF.md` and `TARGET.md` explicitly credit these to `CGKPS13/21` (offering Lemma 4 only as a factor-free elementary rational proof for Theorem 7(b)) and restrict claimed PIT novelty strictly to Type-2 oracle elimination, $\le 2$-base Type-1 `P` PIT, shared-exponent `PowSumZero` collapse, and matching $\mathsf{P}$-many-one lower reductions (`Theorems 6, 7(c), 8`), none of which appear in `CGKPS13/21`.
2. **Koiran–Portier–Tavenas (`arXiv:1205.1015v3` / *J. Symb. Comput.* 2015):** Resolves real-root counting ($Z_{\mathbb{R}}(f) = O(t^4)$) and unit-cost real query count, leaving binary-exponent bit-model white-box PIT doubly exponential ($\tilde{O}(C 2^{4mk^2 \log t})$) and giving no lower bounds for complex-root polynomials such as $(X^N-1)/(X-1)$ over $\mathbb{C}$.
3. **Grenet–Koiran–Portier–Strozecki (`arXiv:1107.1434` / *FSTTCS* 2011):** Requires unary exponents (`poly(t, \max \alpha_{ij})`) or bounded $(k,m)$ with a multi-exponent oracle; does not give Kaltofen lower bounds or non-monic Type-2 oracle elimination.
4. **Shpilka–Tal (`arXiv:2602.20832`, Feb 2026) & García-Marco–Koiran (`1507.02015`) & Kayal–Koiran–Pecatte–Saha (*ICALP* 2015):** Address uniform-degree $d$ (with complexity polynomial in $d$) or single-term powers $Q_i(x)^{e_i}$ without mixed $X^{\alpha_j}(a_j+b_j X)^{\beta_j}$ factors; none establish $\Omega(N^{1/4})$ / $\Omega(N^{1/3})$ / $\Omega(N^{1/2})$ complex lower bounds for $(X^N-1)/(X-1)$ or $P_M(X)$.
5. **Prior `attack-2-h6` helper receipt (`notes/lit-check-h6.md`) & Pass-1 `audit-2` report (`AUDIT.md`):** Independently cross-checked; `CGKPS13/21` (`arXiv:1311.5694v2`) flagged by `audit-2` has now been directly verified from `tools/.arxiv_cache/eprint/1311.5694/main.tex`.

---

## 4. What Was NOT Covered

- **Semantic Scholar API** (`ARXIV:0907.5575`, `ARXIV:1205.1015`) and **OpenAlex API** both returned `HTTP 429 Too Many Requests` during this check (`Crossref` returned `404` for `10.48550/arXiv.0907.5575`, `10.1016/j.jsc.2014.07.001`, and `10.4230/LIPIcs.FSTTCS.2011.127`).
- **`dblp.org`** direct queries (blocked by Anubis proof-of-work anti-bot challenge; not bypassed per policy).
- Full PDF bodies of non-arXiv papers (`KKPS` ICALP 2015, *J. Complexity* 2018) beyond abstracts/web searches.
