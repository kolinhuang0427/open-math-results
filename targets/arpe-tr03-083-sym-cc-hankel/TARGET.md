---
source: Jan Arpe, Andreas Jakoby, and Maciej Liśkiewicz, "One-Way Communication Complexity of Symmetric Boolean Functions", ECCC Report TR03-083 (21 Nov 2003; RAIRO - Theor. Inform. Appl. 39(4):687–706, 2005, DOI:10.1051/ita:2005037), §7 Conclusions and Open Problems (p. 21)
status: reported
owner: attack-399
started: 2026-12-10
updated: 2026-12-11T04:05:00Z
identifiers:
  - ECCC:TR03-083
  - doi:10.1051/ita:2005037
  - communication-complexity
  - symmetric-boolean-functions
  - hankel-matrices
  - obdd
scout: scout-30
---

# Target: Communication Complexity of Symmetric Boolean Functions via Hankel Matrices (Arpe–Jakoby–Liśkiewicz 2003)

## Exact Problem Statement

From Jan Arpe, Andreas Jakoby, and Maciej Liśkiewicz, *"One-Way Communication Complexity of Symmetric Boolean Functions"*, ECCC Report TR03-083 (21 November 2003; `tools/.arxiv_cache/eccc/tr03-083.txt`, §7, p. 21; also *RAIRO-ITA* 39(4):687–706, 2005, `DOI:10.1051/ita:2005037`):

> "**7 Conclusions and Open Problems**
>
> In this paper we have investigated one-way communication complexity of functions for which the corresponding communication matrices are Hankel matrices. We have established some structural properties of such matrices. As a direct application, we have obtained a complete solution to the problem of how the communication direction in deterministic one-way communication protocols affects the communication complexity of symmetric Boolean functions. One possible direction of future research is to study other kinds of one-way communication such as nondeterministic and randomized for the class of symmetric functions.
>
> Another interesting extension of the topic is to drop the restriction to one-way protocols and consider the deterministic two-way communication complexity of symmetric Boolean functions for both a bounded and an unbounded number of communication rounds. This particularly involves results about the computation of the rank of Hankel matrices. In addition, consequences for word combinatorics and OBDD theory may be of interest."

### Primary Definitions (`TR03-083`, §2–§5; journal `ITA 2005`)

- **Symmetric Boolean function & Hankel communication matrix:** A symmetric function $F : \{0,1\}^{m+n} \to \{0,1\}$ depends only on the Hamming weight $|x| + |y|$ of Alice's input $x \in \{0,1\}^m$ and Bob's input $y \in \{0,1\}^n$, i.e., $F(x, y) = f(|x| + |y|)$ for some $f : \{0, 1, \dots, m+n\} \to \{0, 1\}$. The reduced communication matrix $H \in \{0,1\}^{(m+1)\times(n+1)}$ with $H_{i,j} = f(i+j)$ is a **Boolean Hankel matrix**.
- **One-way communication size & complexity:** $S^{A\to B}(f) = \#\mathrm{row}(H)$, $S^{B\to A}(f) = \#\mathrm{col}(H)$, and $C^{A\to B}(f) = \lceil \log_2 \#\mathrm{row}(H) \rceil$.
- **What `TR03-083` proves (deterministic one-way):** For $m \le n$ and any Hankel matrix $H \in \{0,1\}^{(m+1)\times(n+1)}$:
  1. If $\#\mathrm{row}(H) < m + 1$, then $\#\mathrm{row}(H) = \#\mathrm{col}(H)$ (hence $C^{A\to B}(F) = C^{B\to A}(F)$).
  2. If $\#\mathrm{row}(H) = m + 1$, then $\#\mathrm{col}(H) \ge m + 1$ (hence $C^{A\to B}(F) \le C^{B\to A}(F)$ always).
  3. Section 5 constructs a symmetric Boolean function with maximal one-way *and* two-way deterministic CC, and a symmetric Boolean function with an exponential gap between one-way and two-way deterministic CC.

### Concrete Open Goals

Focus on the sharpest **exact/structural** sub-questions from §7 (pick one in Gate 2):
1. **Nondeterministic / randomized one-way direction symmetry:** For a symmetric Boolean function $F(x,y) = f(|x|+|y|)$ with $m \le n$, does the nondeterministic (resp. bounded-error randomized) one-way communication complexity satisfy $N^{A\to B}(F) \le N^{B\to A}(F)$ (and $N^{A\to B}(F) = N^{B\to A}(F)$ when non-maximal), and similarly for $R^{A\to B}_\varepsilon(F)$ vs $R^{B\to A}_\varepsilon(F)$? *(Wait: in terms of Boolean Hankel matrices $H \in \{0,1\}^{(m+1)\times(n+1)}$, `N^{A→B}(F)` is $\lceil \log_2 \mathrm{cover}_{\text{row}}(H) \rceil$ — actually the **minimum number of monochromatic 1-rectangles of the form $R \times \{j\}$**, i.e., **minimum number of subsets covering the rows of $H$ as unions of Boolean vectors** = Sperner/Boolean-basis rank of the rows! Compare `#row`-basis vs `#col`-basis of a Boolean Hankel matrix!)*
2. **Log-rank conjecture for symmetric Boolean functions (two-way deterministic CC vs. $\log \mathrm{rank}_\mathbb{R}(H)$):** Since $H \in \{0,1\}^{(m+1)\times(n+1)}$ is a Hankel matrix (hence determined by $m+n+1$ bits, with $\mathrm{rank}_\mathbb{R}(H) \le m+1$), does every symmetric Boolean function $F$ satisfy $D(F) = (\log \mathrm{rank}_\mathbb{R}(H))^{O(1)}$ — or even $D(F) = O(\log \mathrm{rank}_\mathbb{R}(H))$ / $O(\log^2 \mathrm{rank}_\mathbb{R}(H))$?
   *(Note: Since $F$ is symmetric, $D(F) \le \lceil \log_2(m+1) \rceil + 1$ always, and $\mathrm{rank}_\mathbb{R}(H)$ is the **real rank of a binary Hankel matrix**, classically governed by Kronecker's theorem / Berlekamp–Massey linear complexity! Even checking `D(F)` vs `log rank(H)` for small $m=n$ or testing `EQ` vs `MOD` vs `a_i`-periodic predicates — wait: `f` is `λ`-periodic iff `rank` is bounded, and check if `D(F) = O(log rank(H))` or `O(log^2 rank(H))` holds or fails! Remember the **real rank** of a binary Hankel matrix can be tested up to $n=20$ in Python in milliseconds!)*
3. **Bounded-round two-way deterministic CC of symmetric Boolean functions:** Characterize the exact round hierarchy $D_r(F)$ vs $D_{r+1}(F)$ for symmetric Boolean functions $F(x,y) = f(|x|+|y|)$ (note: for `r`-round vs `r+1`-round, can `D_1(F) = \Theta(\log n)` while `D_2(F) = O(1)`? Check!).

### Origin Year & P vs NP Connection

- **Origin year:** **2003** (23 years open; `ECCC TR03-083`, `RAIRO-ITA` 2005).
- **Connection to P vs NP:** Two-way deterministic communication complexity vs. $\log \mathrm{rank}(H)$ for Hankel matrices is the **symmetric-function slice of the Log-Rank Conjecture** (Lovász–Saks 1988), directly relevant to `OBDD` minimization and circuit/branching-program lower bounds!

## Gate 1 Novelty Verification (`2026-12-11T01:46:00Z`)

- `targets/` collision check: `OK` — no matching slug or hit for `TR03-083` or `Hankel` communication complexity.
- `tools/novelty_grep.py "TR03-083" "Hankel"`: `0` hits on `TR03-083` or communication complexity (all `Hankel` hits were number theory / automatic sequences / operator theory).
- `tools/isitsolved_watch.py query "TR03-083"`: `counts={}`.
- `watch/` grep for `TR03-083`: `0` hits.
- Web search (2003–Dec 2026) for `"Arpe" "Jakoby" "Liskiewicz" "Hankel" OR "symmetric Boolean" "communication complexity"`, `"10.1051/ita:2005037"`, and `"two-way" "deterministic" "communication complexity" "symmetric Boolean" "Hankel"`: Found the journal version (*RAIRO-ITA* 39(4):687–706, 2005, `DOI:10.1051/ita:2005037`); **note also** `Zhang–Shi (2009)` / `Stojaković` / `Hambardzumyan–Hatami–Hatami` study *symmetric XOR functions* $f(|x \oplus y|)$ (a *different* class — circulant/XOR matrices, NOT Hankel matrices $f(|x|+|y|)$!). Zero papers resolving the Hankel-matrix direction symmetry for $N^{A\to B}$ / $R^{A\to B}$ or the exact log-rank bound for symmetric Boolean functions $f(|x|+|y|)$.
- **Cached primary source:** `tools/.arxiv_cache/eccc/tr03-083.pdf` (22 pages; extracted text `tr03-083.txt`, §7 read verbatim).
- **Caveat for Gate 2:** Check **Krause–Waack / Zhang–Shi (2009) / Shi–Zhang (2009) / Raz–Wigderson / Kushilevitz–Nisan** and **linear complexity of binary sequences** (Hankel rank over $\mathbb{R}$ vs $\mathbb{F}_2$ — note that for symmetric Boolean functions $f(|x|+|y|)$, the *symmetric* function $F(x,y)$ has matrix $M_F$ whose rank equals $\mathrm{rank}(H)$ because identical rows/columns collapse! Check whether the **real** log-rank conjecture for Hankel matrices is already known via Berlekamp–Massey / periodicity / `TR03-083` §5, and double-check **nondeterministic one-way direction symmetry** $N^{A\to B}(f) = N^{B\to A}(f)$ on small Boolean Hankel matrices using Python!).

## Triage Verdict

**HIGH-YIELD / COMPUTATIONALLY PROBEABLE (2003, 23 yrs).** Every sub-question (nondeterministic one-way direction symmetry, randomized one-way direction symmetry, and real log-rank vs. two-way deterministic CC for binary Hankel matrices!) can be **immediately brute-forced / probed in Python** for $m, n \le 12$ in seconds! Also remember: `f(|x|+|y|)` is strictly about **symmetric** (AND-addition) functions, NOT symmetric XOR functions `f(|x ⊕ y|)`!
