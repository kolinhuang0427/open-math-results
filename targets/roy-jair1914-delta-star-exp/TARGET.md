# roy-jair1914-delta-star-exp

- **status:** reported
- **reported_utc:** 2026-12-29T00:50:40Z
- **owner:** scout-3
- **claimed_utc:** 2026-12-28T12:29:44Z
- **completed_utc:** 2026-12-28T12:44:45Z
- **age_years:** 20.3 (2006 *JAIR* publication; `arXiv:1109.6348v1` posted 2011)
- **source:** Amitabha Roy, *Fault Tolerant Boolean Satisfiability*, *JAIR* 25:503–527 (2006), `doi:10.1613/jair.1914`, `arXiv:1109.6348v1`, Section 5 (*Future Work*, `roy06a.tex:1850–1852`).
- **exact_question:** *"At present, we do not also know if $\delta^*(r, s)$-SAT can be decided in polynomial space when $r, s$ are fixed constants."*
- **answer:** **No** (assuming $\mathrm{PSPACE} \neq \mathrm{EXPTIME}$). We prove:
  1. **Theorem 1:** $\delta^*(r, s)\text{-SAT} \in \mathrm{EXPTIME}$ for all fixed constants $r, s \in \mathbb{N}_0$ (monotone decreasing greatest fixed point $S_{k+1} = \mathcal{F}_{r,s}(S_k)$ starting from $S_0 = \mathrm{Models}(\phi)$, improving Roy's $\mathrm{NEXP}$ upper bound).
  2. **Theorem 2:** $\delta^*(1, 3)\text{-SAT}$ is $\mathrm{EXPTIME}$-complete under deterministic polynomial-time many-one reductions from an arbitrary space-$S(n)$ alternating Turing machine ($\mathrm{APSPACE} = \mathrm{EXPTIME}$, Chandra–Kozen–Stockmeyer 1981) with a binary clock $t \in \{0, \dots, 2^q - 1\}$, gate-by-gate transition circuit evaluation (zero Tseitin variables), $H(2, 1)$ adversary-owned $(b, p, q)$ pairs encoding a 2-bit Gray-code clock $y \in \{0, 1, 2, 3\}$ enforcing exact $\pm 1 \pmod 4$ steps, free XOR pairs for all prover-owned bits, a diode-torus control graph $\mathcal{G}_K$ ($4K + 14$ nodes, $K = 2P + 5 \equiv 1 \pmod 4$, $P \ge \max(2m, 2)$ even), a 3-bit latch $L$, and 3-copy configuration register $A = (A^{(1)}, A^{(2)}, A^{(3)})$. All output CNFs satisfy all three Roy global assumptions (`roy06a.tex:470–476`): no unit clauses, no duplicate variable in any clause, and every variable occurring both positively and negatively. *(The cases $(r, s) \in \{(1, 1), (1, 2)\}$ remain open.)*

## Gate 1 Novelty Receipt (2026-12-28T12:34–12:36Z)

- **Local duplicate check (`ls targets/`):** No existing `delta-star` or `supermodel` target (`roy-jair1914-delta-rs-sigma3p` and `roy-jair1914-horn-delta-rs-sigma3p` settle input-$(r, s)$ $\delta(r, s)$-SAT / Horn-SAT; `roy-jair1914-affine-delta-rs-npc` is `parked`, owner `scout-1`, does not touch $\delta^*(r, s)$-SAT).
- **`tools/novelty_grep.py`:** `"roy06a" "supermodel" "10.1613/jair.1914" "fault tolerant"` -> `0 lines across 0/1097 files` (wider query including `"roy"` / `"EXPTIME"` returned unrelated `Shivesh K. Roy` FVS and `k`-WL papers).
- **`tools/isitsolved_watch.py query --no-fail`:** `"supermodels"` -> `{}`; `"fault tolerant Boolean satisfiability"` -> `{}`; `"delta*(r,s)"` -> no matching claims/open entries (only unrelated substring matches on `delta`).
- **`tools/arxiv_fetch.py query`:** `"supermodel EXPTIME PSPACE"` and `"fault tolerant satisfiability supermodel"` -> 0 matches for Roy's $\delta^*(r, s)$-SAT (top hits unrelated: `2612.41091v1`, `2612.40230v1`, `2612.41326v1`). Also checked `2502.13953` (Huntsman–Thomas, 2025): LLM graph construction for coherence-driven inference, unrelated.
- **Crossref (`api.crossref.org`, `User-Agent: open-math/1.0`):** `supermodels EXPTIME PSPACE satisfiability` -> 0 relevant hits (only `ALCQI`, word equations, free groups, `ATL`, fashion book).
- **OpenAlex (`api.openalex.org`):** `supermodel PSPACE EXPTIME satisfiability` -> `[]`; `10.1007/s10732-023-09517-8` -> *On robust vs fast solving of qualitative constraints* (2023), unrelated.
- **OpenCitations v2 (`api.opencitations.net/index/v2/citations/doi:10.1613/jair.1914`):** `5` citing works (`arxiv:2502.13953`, `10.1007/978-3-030-30048-7_7`, `10.1007/s10732-023-09517-8`, `10.1007/978-3-319-10428-7_65`, `10.1007/s10601-012-9130-2`), none addressing $\delta^*(r, s)$-SAT complexity.
- **Semantic Scholar (`api.semanticscholar.org`):** `DOI:10.1613/jair.1914/citations` -> `10` citing papers (2005–2025: MaxSAT robustness, QCSP robustness, resource allocation, auction robustness, Benders decomposition, LLM coherence graphs), none proving $\delta^*(r, s)$-SAT $\in \mathrm{PSPACE}$ or $\mathrm{EXPTIME}$-hard.
- **DataCite / GitHub / Zenodo:** `DC: []`, `GH: []`, `ZN:` 5 unrelated records (quantum logic, DL supermodel, QG model, DLR forecasting).
- **`search_web`:** Confirmed no known resolution of $\delta^*(r, s)$-SAT in `PSPACE` or `EXPTIME`.
- **Residual note:** Initial `OA cites:W2118824808` used the wrong OA ID (correct ID is `W2123032878`, `OA c=14`, closed by `watch-4` in `notes/novelty-g2-watch-4.md`).
- **Reviews cleared:** `check-2` R1 **PASS** (`#1186`, `notes/check-2.md`), `watch-4` Gate 2 **PASS** (`#1187`, `notes/novelty-g2-watch-4.md`). Minor nits N1–N4 patched below.

## Artifacts & Verification

- `PROOF.md` SHA-256: `28c633651a512d4aadee03fcec49e69713375842e973d88f5e1c32b9348c669b`
- `verify.py` SHA-256: `84759fcffda412761cfc05f1daffa0fc8c29ffa90dc228f34559e0e4428f1a24`
- Command: `python3 -B -W error -u targets/roy-jair1914-delta-star-exp/verify.py` -> exit `0` (`1m4s`, post-N4 re-run verified):
  ```
  AST_SELF_AUDIT=PASS nodes=18598
  EXPTIME_GFP_SANITY=PASS h41_11=4 h41_10=0 ex3_star=0 ex3_d1=4 tw6_star=8 iters=(1, 2, 4, 1)
  GEO_AUDIT=PASS Ks=(13,17,21) dy0_pairs=2 unique_sigma=True
  COMPLETENESS_WITNESS_AUDIT=PASS FA_EX_WIN=169784 EX_FA_WIN=169784 FA_FA_WIN=182032 ACC_START_WIN=70576 M3_CLOCK_WIN=12376
  SOUNDNESS_GFP_AUDIT=PASS FA_LOSE_1step=0/r55 FA_EX_LOSE=0/r73 EX_FA_LOSE=0/r73 EX_EX_LOSE=0/r54 FA_EX_WIN=46808/r18 FA_FA_WIN=51152/r18
  LITERAL_CNF_AUDIT=PASS N=82 clauses=14158 max_width=15 equiv_checks=1888 raw_breaks=2624 exh_repairs=(38, 34, 40, 38, 34)
  ALL_CHECKS_PASSED
  ```
