---
source: "Amir Shpilka and Amir Yehudayoff, 'Arithmetic Circuits: A Survey of Recent Results and Open Questions', Foundations and Trends in Theoretical Computer Science 5(3–4):207–388 (2010), Section 5 (p. 97, Open Problem 31); Ilya Volkovich, 'A Guide to Learning Arithmetic Circuits', ECCC TR15-115 / JMLR W&CP 49:1–22 (COLT 2016), Section 1.12 (p. 8) & Section 5 (Theorem 5, pp. 13–16)"
status: reported
owner: attack-95
created: 2026-11-30T01:08:00Z
updated: 2026-12-07T14:15:00Z
identifiers:
  - "SY10-OpenProblem31"
  - "doi:10.1561/0400000039"
  - "ECCC:TR15-115"
  - "JMLR:WCP49-volkovich16"
  - sum of two read-once formulas reconstruction
---

# Sub-Exponential Reconstruction for Sums of Two (or $k$) Read-Once Arithmetic Formulas (`shpilka-2010-sum-rof-reconstruction`)

## Primary Source & Verbatim Statement

From Amir Shpilka and Amir Yehudayoff, *"Arithmetic Circuits: A Survey of Recent Results and Open Questions"*, *Found. Trends Theor. Comput. Sci.* **5**(3–4):207–388 (2010), Section 5 (*Reconstruction of Arithmetic Circuits*, p. 97, lines 4798–4801, summarizing Shpilka–Volkovich `STOC 2008` / `APPROX-RANDOM 2009` / *Theory of Computing* 2014):

> *"However, the problem of learning a sum of read-once formulas, even the sum of two read-once formulas, is still open.*
>
> ***Open Problem 31.** Give sub-exponential reconstruction algorithm for the sum of a small number of read-once arithmetic formulas."*

Related algebraic obstruction noted in Ilya Volkovich, *"A Guide to Learning Arithmetic Circuits"*, *JMLR W&CP* **49**:1–22 (COLT 2016 / `ECCC TR15-115`), **Section 1.12 (*Related Work*, p. 8)** (citing **Section 5, Theorem 5**, which proves the square-root extraction lower bound for **proper** / multilinear $\Sigma\Pi\Sigma\Pi(k)$ learners):

> *"Recently, Shpilka & Volkovich (2014) gave a deterministic reconstruction algorithm for read-once formulas with addition and multiplication gates (no division) which has a polynomial dependence on $\log(|\mathbb{F}|)$. This demonstrates that the need for square root extraction is not necessary if we choose to deal with polynomials rather than rational functions. However, using the ideas of Section 5 with the techniques of Anderson et al. (2015); Shpilka and Volkovich (2015), one could show that any reconstruction algorithm for read-twice formulas or even sums of read-once formulas with addition and multiplication gates must compute square roots."*

*(Here a read-once arithmetic formula (ROF) is a formula over $\{+,\times\}$ with field constants in which every variable labels at most one leaf, and a sum of $k$ ROFs is $f = \Phi_1 + \cdots + \Phi_k$, even at $k = 2$ with black-box query access and unbounded formula depth.)*

## Origin Year & Connection to P vs NP

- **Origin year:** **2009 / 2010** (Shpilka–Volkovich `SV09`, formalized as Open Problem 31 in Shpilka–Yehudayoff *FnT TCS* 2010; square-root obstruction for proper / $\Sigma\Pi\Sigma\Pi(k)$ learners highlighted in Section 1.12, p. 8, citing Section 5, Theorem 5 of Volkovich COLT 2016).
- **Connection to P vs NP / VP vs VNP:** By Fortnow–Klivans (2009), Klivans–Kothari–Oliveira (2013), and Volkovich (2016, Theorems 1–4), exact learning / black-box reconstruction algorithms for arithmetic circuit classes directly yield explicit exponential circuit lower bounds (via evaluation-matrix diagonalization) and deterministic black-box PIT (via Kabanets–Impagliazzo). While single ROFs have deterministic polynomial-time PIT and reconstruction (Minahan–Volkovich 2018), and constant top fan-in depth-4 multilinear $\Sigma\Pi\Sigma\Pi(k)$ circuits have deterministic quasi-polynomial reconstruction (Bhargava–Saraf–Volkovich 2020/2025), unbounded-depth sums of even **two** ROFs sit at the critical frontier where depth-4 flattening blows up exponentially and square-root/non-uniqueness obstructions appear.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-30T00:52Z`
- **Local checks:**
  - `ls targets/` -> `shpilka-2007-depth3-reconstruction` targets $\Sigma^{[k]}\Pi\Sigma$ depth-3; `mahajan-1512.04386-sum-of-rops` targets summand-count bounds $\lceil n/2\rceil$ vs $3\cdot 2^{n-4}$; no target covers `SY10 Open Problem 31` or reconstruction of $\Sigma^2\text{-ROF}$ / $\Sigma^k\text{-ROF}$.
  - `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "Open Problem 31" "sum of two read-once" "TR15-115" "3726532"` -> 0 hits.
  - `.venv/bin/python tools/isitsolved_watch.py query "Volkovich" "read-once formula" "Bhargava"` -> 0 hits settling ROF-sum reconstruction.
- **Literature & citers (2010–Nov 2026):**
  - OpenCitations for Shpilka–Volkovich (`10.4086/toc.2014.v010a018` and `10.1007/s00037-014-0083-2`, 5 citers each):
    - **Minahan–Volkovich** (`10.1145/3196836`, CCC 2017 / *ToCT* 2018): deterministic poly-time PIT and reconstruction for a **single** ROF ($k = 1$).
    - **Bhargava–Saraf–Volkovich** (`10.1145/3726532`, SODA 2020 / *ToCT* 2025): deterministic quasi-poly reconstruction for **depth-4** multilinear $\Sigma\Pi\Sigma\Pi(k)$ circuits, inapplicable to unbounded-depth $\Sigma^2\text{-ROF}$ (where flattening to depth 4 blows up to $2^{\Omega(n)}$).
    - **Kaplan–Shpilka** (`ECCC TR26-076`, May 2026) & **Shpilka** (`TR26-314`, Nov 2026): PIT (not reconstruction) for read-4 formulas / multilinear ROABPs.
  - Web search confirms deterministic or randomized sub-exponential reconstruction even for the **sum of two read-once formulas** remains **open** through Nov 2026.

## Screening Summary & Two-Line Verdict

See [`notes/probe_sum_rof_recon.py`](notes/probe_sum_rof_recon.py) and [`notes/scout-4-screen.md`](notes/scout-4-screen.md).

**Triage Verdict:** `screened` (`KEEP` — flagship 2010/2016 Open Problem 31; proves $P_4^{\sqrt{\beta}}$ actually admits a 2-parameter continuous rational $\Sigma^2\text{-ROF}(\mathbb{Q})$ family at $n=4$ while $n=5$ is the exact onset where $P_5^{\sqrt{2}}$ forces $\sqrt{2}$ across all `6,018` $S_5$ orbits, proves $e_2(5) \notin \Sigma^2\text{-ROF}(\mathbb{C})$ unconditionally over all $550$ orbits, and exhibits linear-size $\Sigma^2\text{-ROF}$ families with complete co-occurrence graph $K_n$ and $2^m + 4^m$ monomials).
