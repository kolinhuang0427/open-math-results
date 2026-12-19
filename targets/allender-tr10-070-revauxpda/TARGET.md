---
source: Eric Allender and Klaus-Jörn Lange, "Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary Pushdown Automata", ECCC TR10-070 (May 2010) / Proc. 25th IEEE CCC (2010), pp. 172–180 / Theory of Computing 10(8):199–215 (2014, doi:10.4086/toc.2014.v010a008), §4 ("Remarks on reversibility", pp. 210–211)
status: reported
owner: scout5b
updated: 2026-12-12T06:59:00Z
tags:
  - complexity-theory
  - reversible-computation
  - auxiliary-pushdown-automata
  - LogDCFL
  - CROW-PRAM
  - OROW-PRAM
  - PPM
  - ECCC
---

# `RevAuxPDA-TIME(n^{O(1)}) = Log(DCFL)` with $O(\log^2 n)$ Pushdown Height — Allender & Lange (2010/2014)

## Exact Source Problem (12–16 yrs open)
In Eric Allender and Klaus-Jörn Lange, *"Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary Pushdown Automata"*, `ECCC TR10-070` (2010; cached `tools/.eccc_cache/TR10-070.pdf`) / *Theory of Computing* **10**(8):199–215 (`doi:10.4086/toc.2014.v010a008`, Sept 2014; cached `tools/.eccc_cache/toc_v010a008.pdf`), §4 (*"Remarks on reversibility"*, pp. 210–211) defines $\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$ as languages accepted by polynomial-time logspace deterministic AuxPDAs that are also backdeterministic ($\forall C,\; |\{D : D \vdash C\}| \le 1$), recalls `ReachFewL` $\subseteq \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) \subseteq \mathsf{DAuxPDA\text{-}TIME}(n^{O(1)}) = \mathsf{Log(DCFL)} = \mathsf{CROW\text{-}TIME}(\log n)$ (citing Dymond–Ruzzo, *JACM* **47**(1):16–45, 2000), and poses:
1. Headline (§1 p. 203 & §4 p. 210): *"Since deterministic and reversible computation have equivalent computational power both in the setting of space complexity [21] and time complexity [5], one might be tempted to expect that this would hold for time-bounded auxiliary push-down automata as well."*
2. Bullet 1 (p. 210): *"Is there a relationship between $\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$ and $\mathsf{OROW\text{-}TIME}(\log n)$?"*
3. Bullet 2 (p. 211): *"Is there a relationship between $\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$ and $\mathsf{PPM\text{-}Time}(\log n)$?"*
4. Bullet 3 (p. 211): *"We were able to show that symmetric AuxPDAs running for polynomial time are able to compute with a pushdown of polylogarithmic height. Is this possible for reversible machines as well?"*
5. Bullet 4 (p. 211): Whether the $\mathsf{Log(DCFL)}$ algorithms for one-input-face Monotone Planar Circuit Value (`[24, 8]`) and One-Dimensional Sandpile (`[25]`) can be implemented on reversible AuxPDAs.

## Results Established (`PROOF.md`)
We prove a single, completely elementary **1-page recursive Bennett-uncomputation theorem** collapsing `RevAuxPDA` all the way up to `CROW-TIME(log n)` (and hence `Log(DCFL)`!) with simultaneously **polylogarithmic ($O(\log^2 n)$) pushdown height**:

- **Theorem 1 (`CROW-TIME(log n)` $\subseteq \mathsf{RevAuxPDA\text{-}SST}(O(\log n), O(\log^2 n), n^{O(1)})$):**
  For any logspace-uniform `CROW-PRAM` $\mathcal{P}$ (in the standard Greenlaw–Hoover–Ruzzo [GHR95, pp. 22–25] / Dymond–Ruzzo [DR00] model: $P(n) \le n^{c_P}$ processors, $O(\log n)$-bit signed integer words, $T(n) \le d \log_2 n$ steps, `SIMDAG` activation register `act` and `HALT`, optional unbounded local memory, addressing modes `{R_i, RR_i, C_i, CR_i}`, `L`-computable `owner(n, addr)` and local arithmetic/logic ops), there is a globally reversible (backdeterministic on **every** configuration, reachable or not) AuxPDA $R_{\mathcal{P}}$ deciding $L(\mathcal{P})$ using:
  - worktape space $O(\log n)$ bits,
  - pushdown height $O(\log^2 n)$ symbols over a fixed finite alphabet $\Gamma$,
  - running time $14^{T(n)} \cdot n^{O(1)} \le n^{d \log_2 14 + O(1)} = n^{O(1)}$.
  The proof uses a $S = 7$-subcall recursive evaluator `RevEval(kind, p, addr, t)` with exact reverse-order uncomputation (`v_1, …, v_7` computed, `out` XORed, `v_7, …, v_1` uncomputed via `RevEval^{-1}`), disjoint call-site tags in $\Gamma$ ensuring global indegree $\le 1$ and outdegree $\le 1$, Lange–McKenzie–Tapp (2000) Theorem 1.3 for all worktape involutions, and Allender–Lange Proposition 1.4 for reversible input-length/input-bit/buffer-push/buffer-pop primitives.

- **Corollary 1 (Exact Collapse):** Combining Theorem 1 with Dymond–Ruzzo (`Log(DCFL) = DAuxPDA-TIME(n^{O(1)}) = CROW-TIME(log n)`, cited in `ToC 2014` p. 200 & p. 210):
  $$\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) \;=\; \mathsf{DAuxPDA\text{-}TIME}(n^{O(1)}) \;=\; \mathsf{Log(DCFL)} \;=\; \mathsf{CROW\text{-}TIME}(\log n).$$
- **Corollary 2 (All 4 §4 Bullets):**
  1. $\mathsf{OROW\text{-}TIME}(\log n) \subseteq \mathsf{CROW\text{-}TIME}(\log n) = \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$ (also directly via Theorem 1).
  2. $\mathsf{PPM\text{-}Time}(\log n) \subseteq \mathsf{CROW\text{-}TIME}(\log n) = \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$.
  3. **YES** to polylogarithmic pushdown height: $\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) = \mathsf{RevAuxPDA\text{-}SST}(O(\log n), O(\log^2 n), n^{O(1)})$.
  4. **YES** to one-input-face MPCVP and One-Dimensional Sandpile: both lie in $\mathsf{RevAuxPDA\text{-}SST}(O(\log n), O(\log^2 n), n^{O(1)}) \subseteq \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$.

- **Bonus Remark (Fortune–Wyllie `FORK` Variant):** Also extends identically to explicit binary `FORK` activation (at most `O(1)` extra sub-call).

## What Is NOT Established
- Reverse inclusions $\mathsf{Log(DCFL)} \subseteq \mathsf{OROW\text{-}TIME}(\log n)$ and $\mathsf{Log(DCFL)} \subseteq \mathsf{PPM\text{-}Time}(\log n)$ remain open (note `OROW-TIME(log n) ⊆ PPM-Time(log n)` is also open).
- Whether one-input-face MPCVP and One-Dimensional Sandpile are in $\mathsf{L}$ or are $\mathsf{Log(DCFL)}$-complete remains open.
- Whether `RevAuxPDA` achieves $o(\log^2 n)$ (e.g., $O(\log n)$) pushdown height for all of `Log(DCFL)`, or whether `RevAuxPDA-TIME(n^{O(1)})` separates from `Log(DCFL)` relative to an oracle (note Theorem 1 *relativizes* for any `CROW-PRAM` model with oracle access, or wait — not claiming relativized `DAuxPDA = RevAuxPDA` since we didn't formalize oracle-`CROW`!).
- **Dependency transparency:** Theorem 1 itself is 100% self-contained given `LMT 2000` (Theorem 1.3 in `toc_v010a008.pdf`) and `Prop. 1.4` (`toc_v010a008.pdf`). Corollary 1–2(4) rely on the published theorem $\mathsf{Log(DCFL)} = \mathsf{DAuxPDA\text{-}TIME}(n^{O(1)}) = \mathsf{CROW\text{-}TIME}(\log n)$ of Dymond–Ruzzo (*JACM* **47**(1):16–45, 2000, `doi:10.1145/331605.331607`, paywalled full PDF — cross-checked against Ruzzo's co-authored textbook *Limits to Parallel Computation* [GHR95, pp. 22–25], cached at `tools/.eccc_cache/ghr95.pdf`).

## Gate 1 Novelty Screen
- `targets/` & `RESULTS.md`: `0` matches for `RevAuxPDA`, `TR10-070`, `v010a008`, `OROW-TIME`, `PPM-Time`.
- `tools/novelty_grep.py`: `0` hits.
- Semantic Scholar API (`DOI:10.4086/toc.2014.v010a008`): only `3` citers total (`Kintali 2010`, `Allender–Gál–Mertz 2015`, `Cheng–Huang–Wu 2026`), `0` addressing `RevAuxPDA` (CCC 2010 DOI lookup returned not found; full S2/OA citation check of `CCC 2010` / `TR10-070` flagged for Gate 2).
- arXiv API (`RevAuxPDA`, `reversible + AuxPDA`, `reversible + LogDCFL`, `reversible + CROW + PRAM`): `0` relevant hits (`2203.08592` is Thompson group `V` word problem in `logDCFL`).
- Web search (`Bennett`/`uncomput`/`reversible` + `CROW`/`OROW`/`PPM`/`DAuxPDA`/`RevAuxPDA`/`LogDCFL`): `0` prior resolutions.
- **Note for Gate 2:** Check all citers of `CCC 2010` (`10.1109/CCC.2010.24`), `TR10-070`, `ToC 2014`, and `gh` / `isitsolved`!
