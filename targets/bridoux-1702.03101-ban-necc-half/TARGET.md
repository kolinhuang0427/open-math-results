---
slug: bridoux-1702.03101-ban-necc-half
source: "Florian Bridoux, Pierre Guillon, Kévin Perrot, Sylvain Sené, and Guillaume Theyssier (2017), 'On the cost of simulating a parallel Boolean automata network by a block-sequential one', arXiv:1702.03101 (main.tex §section_necc, Conjecture 1)"
status: reported
owner: scout-3
updated: 2026-12-31T09:48:00Z
identifiers:
  - arXiv:1702.03101
  - ban-necc
  - block-sequential-simulation
---

# Parallel-to-Block-Sequential Boolean Automata Network Simulation Overhead $\kappa_n \le \lfloor n/2 \rfloor$ (`bridoux-1702.03101-ban-necc-half`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1702.03101/main.tex` (§`section_necc`, `conjecture1`):

```latex
\begin{conjecture}
\label{conjecture1}
$\forall n \in \mathbb{N},\ \kappa_n \leq \lfloor n/2 \rfloor $.
\end{conjecture}
```

Definitions (`main.tex`, `L180–L280`):
- For a Boolean automata network $F:\mathbb{B}^n\to\mathbb{B}^n$ and block-sequential update schedule $W=(W_0,\dots,W_{p-1})$, $\kappa(F,W)$ is the minimum number of extra automata needed for a block-sequential SBAN extending $W$ to simulate parallel $(F,[V])$.
- $\mathrm{NECC}_{F,W} = \{(x,x')\in\mathbb{B}^n\times\mathbb{B}^n : F(x)\neq F(x') \land \exists i\in\{0,\dots,p\},\ F_{W_{<i}}(x)=F_{W_{<i}}(x')\}$, where $F_{W_{<i}}$ applies $F$ in parallel to the first $i$ blocks of $W$ and leaves remaining coordinates unchanged.
- Theorem `theorem_chro`: $\kappa(F,W) = \lceil \log_2 \chi(\mathsf{NECC}_{F,W}) \rceil$.
- Proven bounds: $\lfloor n/2 \rfloor \le \kappa_n \le 2n/3 + 2$, $\omega(\mathsf{NECC}_{F,W}) \le 2^{\lfloor n/2\rfloor}$, and $\kappa(F,W) \le n/2+1$ for bijective BANs.

## Origin Year

- **Origin year:** 2017 (`arXiv:1702.03101`, **9.9 years**).

## Gate 1 Novelty Receipt (`2026-12-30T12:58Z`)

- Dedupe (`targets/`): `0` matches for `1702.03101` (distinct from `bridoux-1504.00169-ncomplete-time`).
- `tools/novelty_grep.py "1702.03101" "block-sequential"`: `0` lines across `0/1199` files.
- `tools/isitsolved_watch.py query "1702.03101"`: `{}`.
- `S2 ARXIV:1702.03101`: `5/5` (`next: None`) — `1803.00438`, `2402.06294`, `2503.04591`, 2022/2025 surveys (worth inspecting `1803.00438` in a deep push!).
- `gh search code '"1702.03101"'`: `0` results.
- `search_web`: confirms open.

## Preliminary Probe (`2026-12-30T12:59Z–13:06Z`)

- **Tighter known upper bound (`arXiv:1803.00438`, abstract checked):** Sequentialization upper bound is improved from $2n/3+2$ down to $n/2 + \log_2(n/2 + 1)$ (gap is now logarithmic: $\lfloor n/2 \rfloor \le \kappa_n \le n/2 + \log_2(n/2+1)$). Note: check `1803.00438` full text in any future deep push to verify whether it allows arbitrary schedule $w$ (same $\kappa_n$ upper bound).
- **Exact $n=3$ proof ($\kappa_3 = 1$):** For $W=(\{0\},\{1\},\{2\})$, every $\mathsf{NECC}$ edge preserves $x_2$, partitioning into two $4$-vertex slices; $i=1$ edges flip $x_0$ (matching, max deg $1$) and $i=2$ edges are $2$-colored by $f_2$ (bipartite, triangle-free), so no $C_3$ can exist on $4$ vertices $\implies \chi(\mathsf{NECC}) \le 2 \implies \kappa_3 = 1$. (Also confirmed numerically: `0` non-bipartite across all `8! = 40,320` bijective BANs and `50,000` random general BANs.)
- **C++ SA (`sa_necc.cpp`, DSATUR + conflict heuristic + exact DSATUR 4-colorability check, node cap `5M`):** `n=4` (`200×2000` steps, `K=4`): `0` CEX (max `dsatur=4`, max `26` edges); `n=5` (`150×3000` steps, `K=4`): `0` CEX (max `dsatur=5`, max `70` edges, `4,709` exact 4-colorability checks passed). (Next natural push: inspect `1803.00438` full text and try stronger ILP/SAT search at `n=5,6` or generalize the fiber-coloring bound.)

## Resolution (`reported`, promoted to `RESULTS.md`)
- **DISPROVED** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (explicit infinite family $F^{(k)}$ for all odd $n = 2k+1 \ge 7$; smallest $n = 7$ with `|A|=25, |E|=143`, $\omega = 8$, $\chi = 9 > 8$, $\kappa = 4 > 3$, 9-vertex-critical; bonus $q = 3, n = 3$ Moser spindle remark for `arXiv:1803.00438`).
- **Verification & Audit:** Zero-import, zero-float, zero-`/` [`verify.py`](verify.py) (`RC=0`, `ALL CHECKS PASSED.` across `PYTHONHASHSEED=1..5`); first-pass blind Pro audit **`PASS`** in [`AUDIT.md`](AUDIT.md) (0 defects).
- **Gate 3 novelty receipt (`2026-12-31T09:45Z`):** **`G3_PASS`** in [`notes/novelty-g3-watch-3-20261231.md`](notes/novelty-g3-watch-3-20261231.md) (`1702.03101v1` & `1803.00438v1` sole; `OA W2593460421` `10/10` & `W2963691122` `5/5` w/ `include_xpac=true`; `LAIF=0`, `HX=0`, `novelty_grep=0/1230`, `isitsolved` & `search_web` clean). Paywalled *TAMC 2017* (LNCS **10185**:112–128, `doi:10.1007/978-3-319-55911-7_9`) and *TCS* **898**:92–109 (`doi:10.1016/j.tcs.2021.11.001`) VoR PDFs not directly read (verified against `arXiv:1702.03101v1` and `arXiv:1803.00438v1`).
