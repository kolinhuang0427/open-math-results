---
slug: pipatsrisawat-darwiche-2008-sd-dnnf-negation
title: "Subexponential Negation of Structured d-DNNFs (Ruling Out Exponential Separation in Size)"
status: reported
reported_utc: 2026-12-29T06:31:24Z
owner: scout-3
started: "2026-12-27T23:40:43Z"
updated: "2026-12-29T06:12:02Z"
source: "Knot Pipatsrisawat and Adnan Darwiche, 'New Compilation Languages Based on Structured Decomposability', AAAI 2008, pp. 517–522; Harry Vinall-Smeeth, 'Structured d-DNNF Is Not Closed Under Negation', arXiv:2402.04832v1 (IJCAI 2024, doi:10.24963/ijcai.2024/398); Marcelo Arenas, Oliver Broadrick, Vincent Liew, and Guy Van den Broeck, 'd-DNNF is Not Polynomially Closed Under Negation', arXiv:2612.32138v1 (2026-12-19), Section 9 Conclusion (L1557)"
identifiers:
  - "pipatsrisawat-darwiche-2008-sd-dnnf-negation"
  - "arXiv:2402.04832v1"
  - "arXiv:2612.32138v1"
  - "doi:10.24963/ijcai.2024/398"
tags:
  - "complexity-theory"
  - "knowledge-compilation"
  - "sd-dnnf"
  - "dnnf"
  - "ufa"
  - "negation"
  - "subexponential-upper-bound"
---

# Subexponential Negation of Structured `d-DNNF`s (`pipatsrisawat-darwiche-2008-sd-dnnf-negation`)

## Exact Problem Statement

Pipatsrisawat and Darwiche (*AAAI 2008*) introduced structured decomposable negation normal form (`sd-DNNF`, also written structured `d-DNNF`), a central canonical-tree restriction of `d-DNNF` supporting polynomial-time model counting. Following Vinall-Smeeth (*IJCAI 2024*, `arXiv:2402.04832v1`, proving a quasipolynomial lower bound against structured `DNNF`) and Arenas, Broadrick, Liew, and Van den Broeck (`arXiv:2612.32138v1`, `2026-12-19`, proving `2^{\Omega(n)}` for negating general `d-DNNF` and `n^{\Omega(\log n)}` for negating structured `d-DNNF` into general `DNNF`), **Section 9 Conclusion (`L1557`)** of `arXiv:2612.32138v1` asks verbatim:

> *"Does every Boolean function with a structured d-DNNF of size $s$ admit a DNNF of size $s^{O(\log s)}$ for its negation, or can the separation be larger? In particular, is an exponential separation in $s$ possible?"*

**Main question addressed here:** Is an exponential separation $\mathrm{DNNF}(\neg f) = 2^{\Omega(s)}$ possible for Boolean functions $f$ with structured `d-DNNF` size $s$ (or $2^{\Omega(n)}$ when $s = \mathrm{poly}(n)$)?

## Origin Year & Connection to P vs NP

- **Origin year:** **2008** (structured `d-DNNF` introduced by Pipatsrisawat–Darwiche, *AAAI 2008*; general `d-DNNF` negation posed by Darwiche–Marquis, *JAIR 2002*; `sd-DNNF` negation lower bounds in Vinall-Smeeth *IJCAI 2024* and `arXiv:2612.32138v1`).
- **Connection to P vs NP / circuit & communication complexity:** Contrasts fixed-partition (structured) vs. multi-partition (unstructured) unambiguous computation — an analogue of fixed-partition `U` vs. `coN` (`Yannakakis 1988`) lifted across an entire vtree. Also yields subexponential `NFA` complementation for fixed-length slices $\Sigma^n \setminus L(M)$ of `UFA`s whenever $n = o(s^{4/3}/(\log s)^{2/3})$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-27T23:40:43Z`–`2026-12-27T23:50:00Z`.
- **Local `targets/` & `novelty_grep.py`:** `ls targets/` matched `darwiche-marquis-jair989-ddnnf-eq-poly` (EQ checking, not negation) and `jiraskova-okhotin-2018-ufa-unambiguous-ops` (DFA operations, not `sd-DNNF` negation) — `0` existing targets for `sd-DNNF` negation or subexponential `sd-DNNF`/`UFA` slice complementation. `tools/novelty_grep.py "structured d-DNNF" "sd-DNNF" "negation" "UFA complement"` returned `20` truncated hits (`2612.32138v1`, `2612.09636`, `cslib` unrelated) — `0` subexponential upper bounds.
- **Live `tools/arxiv_fetch.py`:**
  - `(all:"structured d-DNNF" OR all:"sd-DNNF" OR all:"structured DNNF") AND (all:"negation" OR all:"complement")` -> `2612.32138v1`, `2402.04832v1`, `2311.10040v3`, `1912.01430v1`.
  - `all:"d-DNNF" OR all:"d-DNNFs" OR all:"sd-DNNF" OR all:"sd-DNNFs"` -> `10` hits (`2612.37156`, `2612.32138`, `2612.18629`, older); `0` upper bounds.
  - `(all:"d-DNNF" OR all:"sd-DNNF" OR all:"DNNF") AND (all:"subexponential" OR all:"sub-exponential" OR all:"upper bound") AND (all:"negation" OR all:"complement")` -> `2103.09609`, `1604.06715`, `1303.4081` (`0` hits for subexponential negation).
  - `(all:"unambiguous finite" OR all:"UFA") AND all:"complement" AND (all:"subexponential" OR all:"fixed-length" OR all:"fixed length" OR all:"slice")` -> `0` hits.
- **External registries:**
  - **HexagonMath live API:** `q=d-DNNF` -> `2612.07068` (general `d-DNNF` only); `q=structured+DNNF` -> unrelated (`2610.00613`); `q=unambiguous+finite+automata+complement` -> `0` works.
  - **GitHub competing repos:** `kuldeepmeel/dnnfnegation` README (`2612.07068`, general `d-DNNF` Lean formalization only); `the-omega-institute/trureturing-research` README returned `404`.
  - **DataCite & Zenodo & Crossref:** DataCite `"structured d-DNNF" negation` -> `10.18452/36285` (Vinall-Smeeth 2026 thesis, *How Small Can You Go?*), `10.48448/p9gg-vw29` (2025), `2402.04832` (2024); DataCite `"unambiguous finite automata" complement` -> `2302.06435`, `ICALP 2022` (`GKY22`); Zenodo `"structured d-DNNF"` -> `[]`, `"d-DNNF" negation` -> `5` unrelated tool/paper deposits; Crossref `"structured d-DNNF" negation` -> `2402.04832` (IJCAI 2024) + unrelated.
  - **Web search:** Confirmed state of the art is `s^{\Omega(\log s)}` lower bound (`2612.32138v1`, Dec 19, 2026) and `O(\sqrt{s}\cdot 2^{s/2})` for general-length `UFA` complementation (Indzhev–Kiefer, *IPL* 2022); no subexponential `DNNF` upper bound for `sd-DNNF` negation found.
- **Disclosed API residuals:** `isitsolved.com` returned connection refused (`Errno 61`), `OpenAlex` and `Semantic Scholar` returned `HTTP 429` (daily IP budget exhausted / rate-limited).

## Result Summary & Verdict

**RESOLVED (negative answer to exponential separation in `s`, `PROOF.md`):** We prove an elementary, completely self-contained **subexponential upper bound**: every Boolean function $f : \{0,1\}^X \to \{0,1\}$ with a structured `d-DNNF` $D$ of size $s \ge 1$ ($n_0 := |\mathrm{vars}(D)| \le \min(|X|, s)$) admits a **DNNF** computing $\neg f$ of size at most
$$2^{32\, n_0^{3/4} L^{1/2}} \le 2^{32\, s^{3/4} L^{1/2}}, \qquad L := \lceil \log_2(s + 2) \rceil.$$
This rules out any exponential separation $2^{\Omega(s)}$ (or even $2^{\Omega(s^{3/4+\varepsilon})}$) in `sd-DNNF` negation, and shows every $\mathrm{poly}(n)$-size `sd-DNNF` has $\mathrm{DNNF}(\neg f) \le 2^{O(n^{3/4} \sqrt{\log n})} = 2^{o(n)}$ — sharply separating structured from general `d-DNNF` (where `arXiv:2612.32138v1` gives $2^{\Omega(n)}$ for size $O(n)$). The same **$K$-way unambiguous-intersection cover lemma** (generalizing Yannakakis's 2-party clique–IS bound to $K$ parties via pigeonhole) yields `NFA` size $\le 2^{32\, n^{3/4} (\log_2 \sigma)^{3/4} L^{1/2}}$ for the length-$n$ complement slice $\Sigma^n \setminus L(M)$ of any $s$-state `UFA` over $|\Sigma| = \sigma \ge 2$ (which is $2^{o(s)}$ for fixed $\sigma$ whenever $n = o(s^{4/3}/(\log s)^{2/3})$), and `nOBDD`/`DNNF` size $\le 2^{32\, n^{3/4} (\lceil \log_2(w+2) \rceil)^{1/2}}$ for negating any width-$w$ `uOBDD`.

## Verification

**Command:**
```sh
.venv/bin/python -B -W error -u targets/pipatsrisawat-darwiche-2008-sd-dnnf-negation/verify.py
```

**Exit code:** `0` (`stderr`: empty; zero floats, zero `math`, zero `random`, AST self-audited).

**Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=10310
VTREE_PARTITION_SWEEP=PASS checks=324
SD_DNNF_END2END=PASS cases=8 (B:K=2,W=4,rc=5; C:K=2,W=7,rc=8; E:K=1,W=1,rc=1; F:K=2,W=3,rc=4; H:K=1)
UFA_SLICE_END2END=PASS (u1:states=24,|L|=16,rc=27; u2:states=8,|L|=27,rc=5; u3:states=60,|L|=32,rc=139)
EXACT_INEQUALITIES=PASS thm1_grid=56 ufa_grid=269
PASS
```

**Artifact SHA-256 Checksums:**
- `PROOF.md`: `faefea643d7e144a37efbbb5a3c28cdf7f57c9abf471a3fd79da790147905aee`
- `verify.py`: `5f849d8c707cf33fdfbcb59c6ec823b8e0cb1f40cd5a12556b3ea19839aef035`

## Scope & Non-Claims

- **Does NOT resolve `s^{O(\log s)}`:** The full quasipolynomial question in `arXiv:2612.32138v1` L1557 remains open between the lower bound $s^{\Omega(\log s)}$ (`2612.32138v1`, Theorem `thm:main-quasi`) and our upper bound $2^{O(s^{3/4}\sqrt{\log s})}$.
- **Output is general `DNNF` (not `d-DNNF` or `sd-DNNF`):** Our `K`-way cover uses nondeterministic `OR` gates, matching the exact question asked in `arXiv:2612.32138v1` L1557.
- **`UFA` corollary is for fixed-length slices $\Sigma^n \setminus L(M)$ only:** It does NOT improve Indzhev–Kiefer's $O(\sqrt{s}\cdot 2^{s/2})$ bound for all-length complements $\Sigma^* \setminus L(M)$ when $n = \Omega(s^{4/3}/(\log s)^{2/3})$, and does not resolve `arXiv:2612.32138v1` L1558.
- **Not externally peer-reviewed and not formalized in Lean 4.** Finite exhaustive checks in `verify.py` verify the algorithms and bounds on small instances and confirm the exact constant inequalities across large parameter grids, but do not substitute for the general proof in `PROOF.md`.
