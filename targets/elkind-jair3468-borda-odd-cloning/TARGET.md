---
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-26T12:14:00Z"
title: "Cloning in Elections — Converse of Proposition 5.3 (Borda, odd number of voters)"
authors: "Edith Elkind, Piotr Faliszewski, Arkadii Slinko"
venue: "Journal of Artificial Intelligence Research 42 (2011), pp. 529-573"
year: 2011
identifiers: ["doi:10.1613/jair.3468", "jair:10733", "arxiv:1401.4602"]
source: "Edith Elkind, Piotr Faliszewski, and Arkadii Slinko, Cloning in Elections: Finding the Possible Winners, JAIR 42 (2011), 529-573, Section 5.1, p. 545"
vor_url: "https://www.jair.org/index.php/jair/article/view/10733"
pdf_url: "https://www.jair.org/index.php/jair/article/download/10733/25638"
primary_sha256: "cf0ecccc9b0ba0679f7f4722812d475bdc58f775b3c443d1e30a453abd2e62ae"
location: "Section 5.1, Proposition 5.3 and remark, p. 545 (PDF p. 17); Appendix A, pp. 562-563"
---

# Borda 1-Manipulability by Cloning the Preferred Candidate (Odd $n$) — Elkind, Faliszewski, & Slinko (*JAIR* 42, 2011)

## Problem Statement (Verbatim)

Open remark (*JAIR* **42**, 2011, §5.1, p. 545 / PDF p. 17):

> "Proposition 5.3. *If an election with an odd number of voters can be $1$-manipulated with respect to Borda by cloning the manipulator's preferred candidate $c$, then $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$.*"
>
> "We remark that it is not clear if the converse direction of Proposition 5.3 holds: the condition $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$ is weaker than $\lceil r^+ \rceil \le \lfloor r^- \rfloor$, and we were unable to prove that it is sufficient for $1$-manipulability with respect to Borda."

Setup (pp. 532–535, 544–545): Let $E = (A, R)$ be an election with an **odd** number $n = |R|$ of voters, non-unique winner model, and preferred non-winning candidate $c \in A$ of Borda score $s = \mathrm{Sc}_B(c)$. Put $A^+ = \{a \in A \setminus \{c\} : \mathrm{Sc}_B(a) > s\}$, $A^- = \{b \in A \setminus \{c\} : \mathrm{Sc}_B(b) \le s\}$, $s_a = |\mathrm{Sc}_B(a) - s|$, and $n_a = W(c, a) - W(a, c)$ for $a \in A^+$ (resp. $n_b = W(b, c) - W(c, b)$ for $b \in A^-$). Define $\hat{r}^+ = +\infty$ if $n_a \le 0$ for some $a \in A^+$ and $\hat{r}^+ = \max\{\frac{2s_a - 1}{n_a} \mid a \in A^+\}$ otherwise, and $\hat{r}^- = \min\{\frac{2s_b + 1}{n_b} \mid b \in A^-, n_b > 0\}$ (with $\min \emptyset = +\infty$). Following Theorem 5.2 (p. 545), $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$ entails $\hat{r}^+ < +\infty$.

## Result Summary

**YES (Proved).** Full self-contained proof in `PROOF.md`:

- **Theorem 1 (Exact Characterization for Odd $n$):** An election $E = (A, R)$ with an odd number $n$ of voters can be $1$-manipulated with respect to Borda by cloning the manipulator's preferred candidate $c$ alone if and only if $c$ does not win, $\hat{r}^+ < +\infty$, and $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$.
- **Exact clone-count characterization & algorithm (Corollary 1):** When $1$-manipulable, replacing $c$ with $k = 1 + m$ clones is $1$-successful for *every* integer $m \in [\lceil \hat{r}^+ \rceil, \lfloor \hat{r}^- \rfloor]$; the exact minimum number of clones is $k^* = 1 + \lceil \hat{r}^+ \rceil$, and both the decision problem and optimal clone count are computable in polynomial (linear in profile size) time.
- **Key parity mechanism:** Putting $m = \lceil \hat{r}^+ \rceil \ge 1$ and $k = 1 + m$, the pigeonhole lower bound on the top-scoring clone of $c$ is $s + \lceil nm/2 \rceil$. Since $n$, $n_a$, and $n_b$ are all odd:
  - if $m$ is **odd**, $\lceil nm/2 \rceil = (nm + 1)/2$ absorbs the $-1$ / $+1$ slack in $\hat{r}^+$ and $\hat{r}^-$ directly;
  - if $m$ is **even**, $n_a m$ and $n_b m$ are even, so $n_a m \ge 2s_a - 1$ strengthens automatically to $n_a m \ge 2s_a$ and $n_b m \le 2s_b + 1$ strengthens automatically to $n_b m \le 2s_b$.
- **Strict separation from Theorem 5.2:** Documented explicitly by a $3$-voter, $4$-candidate profile ($R_1: b \succ c \succ a \succ x$, $R_2: c \succ a \succ b \succ x$, $R_3: a \succ x \succ b \succ c$) with $\lceil r^+ \rceil = 2 > 0 = \lfloor r^- \rfloor$ yet $\lceil \hat{r}^+ \rceil = \lfloor \hat{r}^- \rfloor = 1$, where $k^* = 2$ succeeds on all $8/8$ clone orderings (and $k = 3$ fails on Dima Shiryaev's ordering).

## Verification

Pure-integer, zero-float verifier (`verify.py`, AST-audited to forbid floats, complex numbers, `/`, `//`, `%`, `**`, `pow`, shifts, and bitwise ops):

```text
Command: .venv/bin/python -B -W error -u targets/elkind-jair3468-borda-odd-cloning/verify.py
Exit code: 0
ELKIND3468_OK shiryaev=20 sep_k2=8/8 even_m=116 odd_m=184 endpoints=2632 even_prof=(28,31,2,None) ast_nodes=2837
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or another proof assistant.
- Theorem 1 covers $1$-manipulability under **Borda** in the **non-unique winner model** when cloning **only** the preferred candidate $c$ (matching Theorem 5.2 and Proposition 5.3 verbatim), for an **odd** number of voters $n$, under the paper's convention (Theorem 5.2, p. 545) that $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$ entails $\hat{r}^+ < +\infty$ (and $\hat{r}^- = +\infty$ when $\{b \in A^- : n_b > 0\} = \emptyset$).
- We do **not** claim to solve (a) $1$-manipulability under Borda when cloning arbitrary candidates (p. 546), (b) Borda $q$-Cloning in general or for $q \in (0, 1)$, (c) the unique-winner model, or (d) `Plurality q-Cloning` for $q \in (0, 1)$ (p. 537).
- The `verify.py` script tests finite odd-$n$ instances and profiles; it is a sanity check and does not replace the general proof in `PROOF.md`.
