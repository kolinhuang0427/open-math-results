# Gate 2 Novelty Receipt — `watch-3` (`targets/yamakami-1007.3021-1cequallin-regrn`)

- **Verdict:** **`PASS`** (zero prior proofs of $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$ or of `Equal` vs constant-width ROBP Hamming-slice separation with $L = \mathrm{lcm}(1, \dots, w)$ found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:47Z`–`2026-12-19T20:50Z`
- **Target:** Tomoyuki Yamakami, *"The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata"*, `arXiv:1007.3021v1` (*IJFCS* **21**(6):941–962, 2010, `doi:10.1142/s0129054110007659`), §7 *Brief Discussion* L1182–1184 (16.4 years old) — 3rd of the 4 listed separations: $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$ via $\mathrm{Equal} = \{x : \#_1(x) = \#_0(x)\}$, 6-state 1PFA, `minmax-average`, $\mu_n = \frac{1}{2}\mathrm{Unif}(H_m) + \frac{1}{2}\mathrm{Unif}(H_{m+L})$ ($L = \mathrm{lcm}(1, \dots, w)$), and a Pigeonhole Fourier Contraction Lemma on $1^s 0^{w-s}$.
- **Builds on:** Report `#496` Gate 3 receipt (`targets/yamakami-1007.3021-1plin-regrn-cfl-1cequallin/notes/novelty-gate3-watch-3.md`, `2026-12-19T20:42Z`, 7 minutes prior), which cleared S2 `18/18` citers (both `ARXIV:1007.3021` and `DOI:10.1142/S0129054110007659`), OC `17/17`, and full OA PDF/`.tex` audits of `ICTCS 2021` CEUR Vol-3072 `paper21.pdf`, `2611.20999v1`, `1208.6092`, and `2310.18965`.

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (99 files, incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`):
   - Tokens: `"1-C_=LIN" "REG/Rn" "1007.3021" "Hamming slice" "lcm(1" "Pigeonhole Fourier" "Exact_k"`.
   - Result: 3 unrelated hits (`lcm(1` matched Erdős #1063 / `problems.yaml`). `0` relevant hits.
2. **Primary source check (`tools/.arxiv_cache/eprint/1007.3021.src`):**
   - `Equal` appears only as `Equal_6` (L723, proving `Equal_6 ∉ CFL/n` via `Yam08a`); `0` hits for `slice`, `lcm`, or `Fourier`.
3. **`tools/isitsolved_watch.py query`:**
   - `"1-C_=LIN"`, `"1-C_=LIN/lin"` (`0` rel; broad token noise), `"constant-width branching program Hamming"` (`0`), `"Equal REG/Rn"` (4 unrelated: cube counts / tree transversals), `"exact majority branching program"` (2 unrelated: `iis:2611.00306` recurrences), `"Hamming slice"` (1 unrelated: `iis:2612.00967`, verified via `arxiv_fetch.py abs 2612.00967` to be an LLM reward-gaming paper). **0 relevant hits.**
4. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`):**
   - `"1-C_=LIN REG/Rn"`, `"constant-width branching program Hamming weight"`, `"read-once branching program slice"`, `"exact counting finite automata advice"`, `"Yamakami Equal REG/Rn"`, `"ROBP Hamming slice Fourier"` → **`0` hits each.**
5. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (8 queries):**
   - `"Hamming slice"`, `"Hamming weight branching"`, `"read-once branching program"`, `"constant-width ROBP"`, `"exact majority ROBP"`, `"Equal REG/Rn"`, `"C_=LIN"`, `"Yamakami Equal"` → **`0` hits each.**
6. **Live GitHub Search API + `lluiseriksson` full sweep (per `#672`/`#676`):**
   - REST Search: `"1-C_=LIN"` (9 unrelated: `RS-COMET`, `Kerninghan-Lin-`, `owonscope`, etc.), `"REG/Rn yamakami"` (`0`), `"ROBP Hamming slice"` (`0`), `user:lluiseriksson` + `yamakami`/`reg-rn`/`plin`/`robp` (`0` each), `lin` (`23`, top 5 unrelated), `branching` (`5`, SU(N)/reversible/XXZ/NPT/XY — unrelated). (Last 4 REST queries hit `10/min` `403`.)
   - Zero-quota HTML `github.com/lluiseriksson?tab=repositories&q=...` across 10 keywords (`automata`, `hamming`, `equal`, `exact`, `majority`, `finite`, `turing`, `advice`, `slice`, `complexity`): `0` relevant hits.
   - Full snapshot scan of all **1,283** `lluiseriksson` repos (`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`): `40` substring hits on `robp`/`branching`/`automata`/`yamakami`/`reg-rn`/`cequallin`/`plin`/`turing`/`majority`/`hamming`/`1007.3021`/`1-c`/`finite-state`/`dfa`/`pfa`/`1pfa` — **0** relevant to `1-C_=LIN`, `REG/Rn`, `Equal`, or constant-width ROBP Hamming slices.
7. **Live Zenodo API:**
   - `"\"1-C_=LIN\""` (`0`), `"\"1007.3021\""` (`0`), `"\"REG/Rn\""` (`2` botany *Croton*). Broad multi-word quoted queries (`"read-once branching program" "Hamming"` `1352`, `"constant-width" "Hamming" "Fourier"` `15758`, `"1-C_=LIN" OR "C_=LIN"` `1041`, `"exact counting" "finite automata" "advice"` `12155`) returned unrelated top hits (medical/biology/texturing/code).
8. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries, `max-results=20`):**
   - `all:"read-once branching" AND all:"Hamming"` → `1` (`2101.01151v3`, Šíma–Žák width-3 ROBP hitting set, unrelated).
   - `all:"constant-width" AND all:"branching program" AND (all:"slice" OR all:"majority" OR all:"exact" OR all:"Hamming")` → `1` (`2611.06608v1`, monotone ABP width hierarchy, unrelated).
   - `all:"exact majority" AND (all:"branching" OR all:"finite automata" OR all:"ROBPs" OR all:"ROBP")` → `2` (`2612.14818v1`, Osipov Dec 2026 worst-case query lower bound for adaptive BPs; `2612.00999v1`, Sheshadri arithmetic/AC-like circuits — both distinct from `1-C_=LIN/lin ⊈ REG/Rn`).
   - `all:"probabilistic finite automata" AND (all:"Hamming" OR all:"slice" OR all:"exact")` → `5` (`2509.10034v2`, `2311.18220v1`, `2112.03746v2`, `1507.01346v2`, `1404.2761v1` — all distinct).
   - `all:"1-C=" OR (all:"one-tape" AND all:"exact" AND all:"counting")` → `1819` broad matches (top entries unrelated hep-th/cs.IT/math.CO/etc. — `1-C=` tokenized loosely by arXiv).
9. **ECCC snapshot grep (`watch/snapshots/watch-3/eccc-2026-index.md`, cached through `TR26-380`):**
   - 11 BP hits (`TR26-314`, `225`, `210`, `184`, `131`, `123`, `115`, `065`, `064`, `043`, etc.) — PRGs/HSGs/mABPs/read-once parity BPs; **`0` hits** for `1-C_=LIN`, `REG/Rn`, `Yamakami`, `Hamming slice`, or `Equal` vs constant-width ROBP.
10. **Web searches (`search_web`, 7 queries):**
    - Queries covering symmetric Boolean functions on constant-width ROBPs, distinguishing Hamming weight `m` vs `m+k`/`lcm`, Fourier entropy on ordered BPs & Hamming slice, Cohen–Ganor–Raz (2014) coin theorem, Tadaki–Yamakami–Lin `1-C_=LIN`, `REG/Rn` / `1-BPLIN/Rlin`, and `Equal`. **0 resolutions found.**
11. **Citation lineage (from Report `#496` Gate 3 receipt `2026-12-19T20:42Z`):**
    - S2 `ARXIV:1007.3021` & `DOI:10.1142/S0129054110007659` (`18/18` identical citers), OC `17/17`, full `.src`/PDF scans of `1208.6092`, `2310.18965`, `ICTCS 2021` CEUR Vol-3072 `paper21.pdf`, `2611.20999v1`, and 8 other arXiv citers — `0` hits proving `1-C_=LIN/lin ⊈ REG/Rn` or `Equal ∉ REG/Rn`.

## 2. Near Misses (Why None Resolve the Target)

- **Kirill Osipov (`arXiv:2612.14818v1`, 2026-12-09):** Worst-case query lower bound $N + \lfloor N/(8W)\rfloor$ for deterministic adaptive BPs computing exact majority with width $\le W$ through layer $\lfloor N/4\rfloor$ — distinct model & worst-case metric (not average-case / `REG/Rn` / `1-C_=LIN/lin`).
- **Šíma–Žák (`arXiv:2101.01151v3`, *Fund. Inform.* 2022):** Polynomial-time hitting set for width-3 ROBPs (extended by strings within Hamming distance 3) — HSG construction, not `Equal` / Hamming-slice separation.
- **Cohen–Ganor–Raz (*APPROX/RANDOM 2014*) & Steinberger (*CCC 2013*, `1906.03743v2`):** Coin theorem for constant-width ROBPs distinguishing $\mathrm{Ber}(\frac{1}{2}\pm\delta)^{\otimes n}$ (used for `MAJ` in Report `#496`; this target bypasses it completely via Hamming slices $H_m$ vs $H_{m+L}$).
- **Ben Lee Volk (`ECCC TR26-115`, July 2026) & Gonen Krak (`ECCC TR26-225`, Oct 2026):** Read-once parity BP lower bound and width-4 ROBP HSG — distinct models/problems.
- **Yamakami (`arXiv:1208.6092v3`, *I&C* 2014):** States `1-BPLIN/Rlin = REG/Rn` and separates `1RFA/Rn` from `CFL/n`; does NOT prove `1-C_=LIN/lin ⊈ REG/Rn`.

## 3. Uncovered Scope (Flagged for Gate 3)

- **Close arXiv/ECCC abstracts not opened in `.src`/PDF:** `2612.14818v1` (Osipov, Dec 2026), `2101.01151v3` (Šíma–Žák), and `ECCC TR26-115`/`TR26-225` (distinct by abstract/title).
- **OpenAlex `W1658955675` (`cited_by=25` vs S2 `18`, OC `17`):** `filter=cites:` still HTTP `429` (from Report `#496` receipt, 7 min prior).
- **Paywalled PDFs (from Report `#496` receipt):** *IJFCS* 21:941–962 VoR, Freivalds 2012 (LU PDF `404`) & 2014, Uçan *LATA 2020* & *IJFCS 2025*, Yamakami *DLT 2017* & *DLT 2022*.
- **Broad `arXiv` `1-C=` (`1819` hits) & noisy Zenodo multi-word queries:** Not paginated beyond top results; Weizmann ECCC live site in maintenance (`TR26-380` cached).
