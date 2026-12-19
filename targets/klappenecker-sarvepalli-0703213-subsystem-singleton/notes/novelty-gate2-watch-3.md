# Gate 2 Novelty Receipt — `watch-3` (`targets/klappenecker-sarvepalli-0703213-subsystem-singleton`)

- **Verdict:** **`PASS`** (zero prior counterexamples to Klappenecker–Sarvepalli's general subsystem Singleton bound conjecture $k + r \le n - 2d + 2$ from `arXiv:quant-ph/0703213v1` / *Proc. R. Soc. A* **463**:2887–2905, 2007, `subsysProc.tex` L598–604, found through Dec 2026)
- **Checked UTC:** `2026-12-19T21:30Z`–`2026-12-19T21:32Z`
- **Target:** Andreas Klappenecker and Pradeep Kiran Sarvepalli, *"On Subsystem Codes Beating the Hamming or Singleton Bound"*, `arXiv:quant-ph/0703213v1` (`doi:10.1098/rspa.2007.0028`, 19.7 yrs old). Disproves $k + r \le n - 2d + 2$ for additive (non-$\mathbb{F}_q$-linear) Clifford subsystem codes over every non-prime prime power $q = p^m$ ($m \ge 2$) via trace-dual lifting: `[[4, 1, 2, 2]]_4`, `((5, 2, 32, 3))_4`, and CSS-RS `((p, p^{p-2d+2}, p^{(m-1)p}, d))_{p^m}$ with unbounded gap $\frac{m-1}{m}(2d-2) \to \infty$.

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (108 files incl. `lluiseriksson` 1,283 repos & Sweep 8):**
   - Tokens: `"0703213" "Klappenecker" "Sarvepalli" "subsystem code" "n-2d+2" "rspa.2007" "Singleton"`.
   - Result: incidental unrelated `singleton` matches only; `0` competing hits.
2. **`tools/isitsolved_watch.py query`:**
   - `"0703213"`, `"Klappenecker Sarvepalli"`, `"subsystem code Singleton bound"`, `"additive subsystem code"` → **`0` hits on all 4.**
3. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`):**
   - `"0703213"`, `"Klappenecker Sarvepalli"`, `"subsystem code Singleton bound"`, `"additive subsystem code Singleton"`, `"nonadditive subsystem code"` (`0` each), `"subsystem code k+r"` (`2` unrelated). **0 relevant hits.**
4. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (8 queries):**
   - `"0703213"`, `"Klappenecker"`, `"Sarvepalli"`, `"subsystem code"`, `"subsystem Singleton"`, `"additive subsystem"`, `"Clifford subsystem"` → **`0` hits each.**
   - `"quantum Singleton"` → `1` (`hexagon:2612.01318v1`, odd-length distance-2 binary subspace quantum codes beyond Rains LP — unrelated).
5. **Live GitHub Search API + `lluiseriksson` snapshot (clearing Gate 1's 4 `"subsystem" "Singleton"` repos!):**
   - `"0703213"` (`0`), `"klappenecker sarvepalli"` (`0`), `"additive subsystem code"` (`0`).
   - `"subsystem Singleton"` → **`4/4` inspected**: `josiest/Unity-Subsystems`, `Kaboms/UE-ServicesSubsystem`, `UnfairEntity/WavelineBase`, `CrazyDogJ/UserWidgetsReuse` (ALL Unity / Unreal Engine game-dev singletons, unrelated).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,283 repos): **`0` hits.**
6. **Live Zenodo API (tight quoted queries, clearing Gate 1's Zenodo `403`!):**
   - `"\"0703213\""` (`1` unrelated: archaeoastronomy), `"\"Klappenecker\" \"Sarvepalli\""` (`59` noise: *Sarvapalli Radhakrishnan*, etc.), `"\"subsystem code\" \"Singleton\""` (`2432` noise), `"\"subsystem codes\" \"Singleton\""` (`2434` noise). **0 relevant hits observed.**
7. **Primary Follow-up `.src` Audit — Sarvepalli PhD Thesis (`arXiv:0810.2574.src`, clearing Gate 1 flag!):**
   - Scanned all `.tex` files of *"Quantum stabilizer codes and beyond"*: **`chSubsys2.tex` L401** explicitly **re-states** `\begin{conjecture} Any [[n,k,r,d]]_q Clifford subsystem code satisfies k+r \leq n-2d+2. \end{conjecture}`, and **L812** explicitly writes *"Proving this for all additive subsystem codes will be an interesting problem."* `0` counterexamples.
8. **Citation Lineage & Erratum Check (Crossref / OpenAlex / OC / S2):**
   - **Crossref `10.1098/rspa.2007.0028`:** `is-referenced-by-count=19`, **`update-to=None`**, **`updated-by=None`**.
   - **OpenAlex `W2044740152`:** `cited_by_count=37`, **`is_retracted=False`**. (`filter=cites:W2044740152` HTTP `429`.)
   - **OpenCitations `doi:10.1098/rspa.2007.0028`:** `19/19` retrieved.
   - **Semantic Scholar `DOI:10.1098/rspa.2007.0028/citations`:** `33/33` (`next=None`, matching Gate 1's full scan).
   - **Recent 2025–2026 paywalled subsystem papers (metadata verified):** `10.1007/s11128-025-05046-4` (*QIP* 25:21, Jan 2026, Liu–Hu–Liu, *"New subsystem codes from matrix-product codes"*) and `10.1016/j.disc.2026.115200` (*Discrete Math.* 349(10), Oct 2026, Li–Liu, *"Subsystem codes derived from the non-chain rings"*).
9. **Live `tools/arxiv_fetch.py query --no-cache` (8 queries):**
   - `all:"subsystem code" AND all:"Singleton"` → `3` (`0803.1495v2`, `0803.0764v1`, `quant-ph/0703213v1` — unrelated/target).
   - `all:"subsystem codes" AND (all:"additive" OR all:"nonadditive" OR all:"nonlinear" OR all:"non-linear") AND all:"Singleton"` → `0`.
   - `all:"subsystem" AND all:"k+r" AND all:"2d"` → `0`.
   - `all:"0703213" OR (all:"Klappenecker" AND all:"Sarvepalli" AND all:"subsystem")` → `7` (`2311.18003v2`, `0806.4954v1`, `0710.4271v1`, `0705.1252v1` unrelated, `0703213v1`, `0610153v1`, `0604161v2` — all reviewed, `0` counterexamples).
   - `all:"trace-dual" AND all:"subsystem"` → `0`.
   - `all:"operator quantum error" AND all:"Singleton"` → `0`.
   - `all:"subsystem" AND all:"Singleton" AND (all:"violat" OR all:"counterexample" OR all:"false" OR all:"beat" OR all:"exceed")` → `1` (`quant-ph/0703213v1` itself).
   - `all:"subsystem codes" AND all:"GF(4)"` → `0`.
10. **Web searches (`search_web`, 5 queries):**
    - Confirmed the subsystem Singleton bound $k + r \le n - 2d + 2$ is universally stated as proved for $\mathbb{F}_q$-linear/prime-alphabet codes (while Bacon–Shor beats the *Hamming* bound); **0** counterexamples found.

## 2. Near Misses (Why None Refute the Conjecture)

- **Klappenecker–Sarvepalli (`quant-ph/0703213v1`, `0710.4271v1`) & Sarvepalli thesis (`0810.2574`):** Impure Bacon–Shor codes beat the quantum *Hamming* bound, NOT the Singleton bound; `0810.2574` re-states $k + r \le n - 2d + 2$ as open for additive codes.
- **Liu–Tantivasadakarn–Albert (`arXiv:2311.18003v2`, *Quantum* 2024):** Subsystem CSS doubling / Goursat's Lemma (preserves $k+r$ and $n$ ratio; no Singleton violation).
- **`hexagon:2612.01318v1` (Dec 2026):** Odd-length distance-2 binary subspace quantum codes beyond Rains LP (not subsystem codes / non-prime $q$).
- **Liu–Hu–Liu (`10.1007/s11128-025-05046-4`, Jan 2026) & Li–Liu (`10.1016/j.disc.2026.115200`, Oct 2026):** Matrix-product / non-chain-ring subsystem code constructions (paywalled VoR PDFs; flagged for Gate 3 check if OA preprints exist).

## 3. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex `filter=cites:W2044740152`:** HTTP `429` (`cited_by=37` vs S2 `33`, leaving 4 OA-only entries unenumerated).
- **Paywalled VoR PDFs not read byte-for-byte:** *Proc. R. Soc. A* **463**:2887–2905 (2007) VoR (checked against `quant-ph/0703213v1` `subsysProc.tex`), `10.1007/s11128-025-05046-4` (2026), and `10.1016/j.disc.2026.115200` (2026; check whether any non-chain-ring code exceeds $k + r > n - 2d + 2$!).
- **Noisy broad Zenodo queries (`59`/`2432`/`2434`):** Top hits only inspected.
