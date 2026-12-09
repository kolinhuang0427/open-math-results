source: Luca Trevisan (FOCS 2003, "List-Decoding Using the XOR Lemma"; STOC 2005, pp. 31–38, "On Uniform Amplification of Hardness in NP"); Impagliazzo, Jaiswal, Kabanets, and Wigderson (SIAM J. Comput. 39(4), 2010, pp. 1637–1665); Hirahara and Shimizu (FOCS 2022 / STOC 2023)
status: reported
owner: attack-256
updated: 2026-12-09T20:05:20Z
identifiers: Trevisan-2003, Trevisan-2005, IJKW-2010, Hirahara-Shimizu-2023, arXiv:2605.10056v2

# Exact Statement

Can worst-case or weak average-case hardness inside $\mathrm{NP}$ be amplified **uniformly** all the way to near-maximal average-case hardness against $\mathrm{BPP}$ without losing the inverse-polynomial advantage bound? Specifically:

> Suppose there exists a language $L_0 \in \mathrm{NP}$ that is weakly hard on average for uniform probabilistic polynomial-time algorithms ($\mathrm{BPP}$), failing on at least a $1/\mathrm{poly}(n)$ fraction of inputs. Does there exist a language $L \in \mathrm{NP}$ that is strongly hard on average for $\mathrm{BPP}$, i.e., every $\mathrm{BPP}$ algorithm fails on at least a $\frac{1}{2} - \frac{1}{\mathrm{poly}(n)}$ fraction of inputs?

*(Non-uniformly against $\mathrm{P/poly}$, `O'Donnell 2002` and `Healy–Vadhan–Viola 2004/2006` reach $\frac{1}{2} - \frac{1}{\mathrm{poly}(n)}$; uniformly against $\mathrm{BPP}$, `Trevisan STOC 2005` stalls at $\frac{1}{2} - \frac{1}{\mathrm{polylog}(n)}$ because uniform list-decoding produces multiple candidate predictors requiring $O(\log(1/\delta))$ non-uniform advice bits to disambiguate, capping uniform enumeration at $\delta = 1/\mathrm{polylog}(n)$.)*

# Origin Year & Connection to $P$ vs $NP$ / Impagliazzo's Five Worlds

- **Origin:** 2003–2005 (`Trevisan FOCS 2003 / STOC 2005`, building on `Yao 1982` & `Impagliazzo 1995` Five Worlds).
- **Complexity Relevance:** Separates **Heuristica** (where `NP` is worst-case / weakly average-case hard for `P`/`BPP` yet lacks strongly unpredictable uniform predicates) from cryptographic / pseudorandom average-case hardness inside `NP`, and clarifies whether uniform reductions without advice can match non-uniform (`P/poly`) hardness amplification (`O'Donnell 2002`, `HVV 2006`) without relying on downward self-reducible `EXP`/`PSPACE` structure (`Trevisan–Vadhan 2002/2007`).

# Gate 1 Novelty & Prior-Resolution Receipt

- **Checked UTC:** `2026-11-29T00:26:12Z`–`2026-11-29T00:27:58Z`
- **Local / Watch / GitHub Checks:**
  - `targets/`: checked `odonnell-2002-np-hardness-amplification` (non-uniform `P/poly` `NP` hardness amplification), `impagliazzo-1995-exclude-pessiland`, `impagliazzo-2001-exp-bpsubexp-prg`, `feigenbaum-1993-adaptive-wc-ac-np`; none covers uniform `NP` amplification against `BPP` beyond $1/2 - 1/\mathrm{polylog}(n)$.
  - `tools/novelty_grep.py` + `tools/arxiv_fetch.py`: 0 prior resolutions for general `NP` uniform amplification.
  - **2005–2026 Literature Audit:**
    - `Trevisan (STOC 2005)` & `IJKW (SICOMP 2010)`: achieved $\frac{1}{2} - \frac{1}{\mathrm{polylog}(n)}$ against $\mathrm{BPP}$ (or $\frac{1}{2} - \frac{1}{\mathrm{poly}(n)}$ against $\mathrm{BPP}/\log$); removing the advice / $\mathrm{polylog}(n)$ cap for arbitrary $\mathrm{NP}$ languages remains open.
    - `Trevisan–Vadhan (2002/2007)`: solved uniform amplification for `PSPACE` / `EXP` (infinitely often) using self-correctable / downward-self-reducible structure unavailable in general `NP`.
    - `Hirahara–Shimizu (FOCS 2022 / STOC 2023)`, `Aggarwal–Gupta–Li (arXiv:2605.10056v2, May 2026)`, and `Couteau–Melissaris–Sajith (arXiv:2611.04680v1, Nov 3, 2026)`: achieved hardness **self-amplification** only for structured algebraic/graph/LPN problems with upward random self-reductions, NOT arbitrary weak-average-case `NP` languages.
- **Verdict on Novelty:** **Genuinely open** as of November 2026.

# Summary of Attempt 01 (`2026-11-29T00:26:22Z` – `2026-11-29T00:27:58Z`)

- **What was run:** Exact finite verification [uniform_xor_check.py](file:///Users/kev/.gemini/antigravity/brain/c9f788f3-2c38-43a4-af2d-579c8d0738fc/scratch/uniform_amp/uniform_xor_check.py) (exit code `0` at `2026-11-29T00:27:58Z`):
  - **Amplification parameter comparison ($n \in \{100, 1000, 10000\}$):** From weak hardness $p_{\mathrm{weak}} = 1/n$, non-uniform `HVV` target $\delta = 1/n$ drops below `Trevisan05` uniform cap $\delta = 1/(\log_2 n)^2$ by $175\times$ at $n=10^4$ (`0.0001` vs `0.0057`), because uniform advice enumeration costs $\exp(O(1/\delta))$ or $\mathrm{poly}(L)$ without a `BPP` tester.
  - **Exact finite Goldreich–Levin / XOR list-decoding ambiguity ($n=6, N=64$):** Evaluating all $64$ linear parities against a balanced noisy oracle built from $4$ planted parity targets `[1, 2, 4, 8]` produces **five** distinct high-bias parity candidates above `0.25`: `[(1, 0.375), (2, 0.3125), (4, 0.25), (8, 0.5625), (11, 0.25)]`. Unlike `PSPACE`/`EXP` (`TV07` self-testing) or non-uniform `O(\log(1/\delta))` advice (`O'Donnell 02`), a uniform `BPP` decider on an arbitrary `NP` language cannot verify which candidate parity computes the original `NP` predicate on random instances.

# Triage Verdict

- **Status:** `screened` — cleanly isolated 2003–2005 uniform `NP` hardness amplification gap (`Trevisan 2003/2005`, `IJKW 2010`); modern 2022–2026 self-amplification (`HS23`, `2605.10056v2`, `2611.04680v1`) still leaves arbitrary `NP` weak-to-strong amplification against `BPP` stalled at $1/2 - 1/\mathrm{polylog}(n)$.
- **Next Angle if Promoted:** Test whether `NP`-verifier witness-checking or `2602.17651v1`-style computational entropy / `MKTP` meta-complexity can break the uniform $1/\mathrm{polylog}(n)$ advice bottleneck, or formalize a relativized/black-box separation against uniform reductions without advice.
