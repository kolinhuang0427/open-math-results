---
source: "Jukna & Sergeev, Complexity of Linear Boolean Operators, Foundations and Trends in Theoretical Computer Science 9(1):1–123 (2013), §1 (p. 2–3) & §7 Problem 7.15 follow-up (p. 111 / PDF p. 114)"
status: reported
owner: scout-1
updated: 2026-11-29T20:43:00Z
identifiers:
  doi: "10.1561/0400000063"
  isbn: "978-1-60198-726-6"
---

# Jukna–Sergeev (2013) §7 Problem 7.15 Follow-Up: Explicit Separation of In-Place XOR Complexity from General XOR Complexity

## Verbatim Problem Statement
From Stasys Jukna and Igor Sergeev, *Complexity of Linear Boolean Operators*, Foundations and Trends in Theoretical Computer Science **9**(1):1–123 (2013), §7 (p. 111 / PDF p. 114):

> "Unlike for the case of boolean functions and boolean circuits, each boolean matrix can be computed by an in-place XOR circuit. This can be done, for example, by Gaussian elimination: registers $x_1, \dots, x_n$ correspond to columns, and the addition of the $i$-th column to the $j$-th column means to replace the current content of $x_j$ by $x_i \oplus x_j$. In fact, if the matrix has full rank, then in-place circuit just is a Gaussian elimination procedure.
>
> **Problem 7.15** (Wigderson [110]). Prove an explicit nonlinear lower bound on the in-place XOR complexity.
>
> A related and apparently easier question is to show that matrices $A$ whose in-place complexity is larger than $\mathrm{XOR}(A)$ exist."

## Exact Model Definitions (§1 p. 2 & §7 p. 111)
- **General XOR circuit ($\mathrm{XOR}(A)$):** A directed acyclic graph with $n$ input nodes $x_1, \dots, x_n$ of zero fan-in and $m$ output nodes $y_1, \dots, y_m$ of zero fan-out, where each non-input node computes the $\mathbb{F}_2$-sum ($\oplus$) of its inputs (unbounded fan-in and fan-out). Size is the total number of edges in the DAG.
- **In-place XOR circuit ($\mathrm{XOR}_{\mathrm{in\text{-}place}}(A)$):** Given an $n \times n$ matrix $A$ and $n$ bit registers $R_0, \dots, R_{n-1}$ initialized with $R_i = x_i$, computation proceeds in sequential steps $t = 1, \dots, T$: at step $t$, a register $R_{i_t}$ is overwritten by $\bigoplus_{j \in S_t} R_j$ (for some $S_t \subseteq \{0,\dots,n-1\}$), destroying the previous value of $R_{i_t}$ and contributing $|S_t|$ summands (edges). At termination $t = T$, some permutation of the $n$ registers outputs $Ax$. Complexity is $\sum_{t=1}^T |S_t|$.

## Resolution Summary & Open Scope
- **Resolved (Affirmative):** For every $n \ge 4$, the explicit $n \times n$ cycle incidence matrix $C_n$ (whose $i$-th output is $y_i = x_i \oplus x_{(i+1)\bmod n}$ for $i = 0, \dots, n - 1$) satisfies:
  $$\mathrm{XOR}(C_n) = 2n, \qquad \mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3,$$
  yielding an explicit infinite family with additive separation $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) - \mathrm{XOR}(C_n) = n - 3 \to \infty$ and multiplicative ratio $\frac{3}{2} - \frac{3}{2n} \to 1.5$.
- **Open Scope (Not Claimed):**
  1. Main **Problem 7.15** (proving an explicit superlinear lower bound $\omega(n)$ on $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A)$) remains open.
  2. Whether a separation $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A) > \mathrm{XOR}(A)$ holds for *invertible* matrices $A \in \mathrm{GL}_n(\mathbb{F}_2)$ (note we checked $0$ gaps on all $168$ matrices in $\mathrm{GL}_3(\mathbb{F}_2)$, all $20,160$ in $\mathrm{GL}_4(\mathbb{F}_2)$, and $2,000$ small-DAG samples in $\mathrm{GL}_5(\mathbb{F}_2)$), or whether an unbounded ratio $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A)/\mathrm{XOR}(A) \to \infty$ exists, remains open.

## Gate 1 Novelty Receipt
- `tools/novelty_grep.py "in-place" "Wigderson" "XOR("`: 0 matching targets/claims (`58` unrelated matches).
- `tools/isitsolved_watch.py query "in-place"`: 0 matching complexity problems (`IIS-C-2318`/`IIS-C-1655` are unrelated).
- Jukna & Sergeev's live update page (`https://web.vu.lt/mif/s.jukna/Knizka/`, accessed 2026-11-29) and Igor Sergeev's complete bibliography (`https://igorssergeev.github.io/`, updated `2026-11-25`, items `[1]..[47]` and `[e1]..[e16]`): no resolution of Problem 7.15 or its follow-up gap question.
- OpenCitations on `10.1561/0400000063`: all `20` citing papers inspected (including Kulikov 2018, Boyar–Find 2015, Find–Göös et al. 2016, Alman 2021/2025, Volk–Kumar 2020/2021, Sergeev 2016–2026); symmetric-crypto `s-XOR` vs `g-XOR` papers (e.g., `eprint.iacr.org/2025/1493`, `arXiv:2511.18226`) restrict to 2-input operations $R_i \leftarrow R_i \oplus R_j$ on invertible layers and do not address the unbounded-fanin model of Jukna–Sergeev §7.
- Web & arXiv searches (`"in-place" AND "XOR" AND "circuit"`, `"3n - 3" "in-place" "XOR"`): 0 prior occurrences of the $C_n$ in-place lower bound $3n - 3$ vs $2n$.
