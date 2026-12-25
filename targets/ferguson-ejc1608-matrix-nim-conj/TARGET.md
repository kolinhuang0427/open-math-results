---
status: reported
owner: scout-2
created: "2026-12-25T15:18:00Z"
updated: "2026-12-25T15:32:00Z"
source: "Thomas S. Ferguson, \"Another Form of Matrix Nim\", The Electronic Journal of Combinatorics 8(2) (2001), #R9, pp. 1–9"
doi: "10.37236/1608"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v8i2r9"
license: "Diamond Open Access (The Electronic Journal of Combinatorics; author-retained copyright; no paywalled journal extension)"
identifiers:
  doi: "10.37236/1608"
  journal: "Electron. J. Combin."
  volume: "8(2)"
  article: "#R9"
  year: 2001
---

# Ferguson (2001) *E-JC* 8(2) #R9 — Partizan $2 \times 2$ Matrix Nim Conjecture

## Source

- **Paper:** Thomas S. Ferguson, *"Another Form of Matrix Nim"*, *The Electronic Journal of Combinatorics*, vol. **8**, no. **2** (2001, The Fraenkel Festschrift volume), **`#R9`**, pp. 1–9.
- **Landing page / VoR PDF:** [`v8i2r9`](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v8i2r9) / [PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v8i2r9/pdf) (`doi:10.37236/1608`).
- **Header dates (compiled VoR PDF p. 1):** Submitted February 28, 2000; Accepted February 6, 2001.
- **External metadata dates:** *E-JC* landing page `DC.Date.issued`: `2001-02-06`; Crossref `published-online`: `2000-02-06` (year discrepancy relative to the VoR PDF acceptance date February 6, 2001).

## Problem Statement (Verbatim)

From **Section 2 (*The Rules of the Game*), p. 2**:

> The positions are $m \times n$ matrices of nonnegative integers where $m$ and $n$ are fixed positive integers. A move consists of choosing a row or column and subtracting some positive integer $k$ from each integer of the chosen row or column. The terminal positions are the matrices with at least one zero in every row and column. Last to move wins.
>
> ...
>
> The above is the impartial version of the game. There is also the partizan version in which Left is restricted to choosing a coLumn and Right is restricted to choosing a Row.

From **Section 7 (*An Investigation into Values of Partizan $2 \times 2$ Nim*), p. 7**:

> Note that since $\begin{pmatrix} a & b \\ c & d \end{pmatrix} = -\begin{pmatrix} a & c \\ b & d \end{pmatrix}$, we may assume $b \ge c$ without loss of generality.

From **p. 9 (following Theorem 5 on pp. 7–8)**:

> Conjecture: For $a < c$ and for $b$ and $d$ sufficiently large (say, $d > 2c$ and $b > a + c$), we have $v = \min\{b - c, a + d - 2c\} \pm a$. From such a position, Left can move to $\begin{pmatrix} 0 & b \\ c - a & d \end{pmatrix}$ which has value $\min\{b - c, a + d - 2c\} + a$ from Theorem 5, while right can move to $\begin{pmatrix} 0 & b - a \\ c & d \end{pmatrix}$ with value $\min\{b - c, a + d - 2c\} - a$.

*(Here $v$ denotes the combinatorial game value of $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$, with $a \ge 1$ — for $a = 0$, Theorem 5 Part 4 already yields $v = \min\{d - 2c, b - c\} = \min\{b - c, a + d - 2c\} \pm 0$ — and $m \pm a$ denotes the switch $\{m + a \mid m - a\}$.)*

## Verdict

**`NO` (`DISPROVED`)** — see [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

For **every** integer triple $(c, b, d)$ with $c \ge 3$, $b > c + 2$, and $d > 2c$, setting $a = 2$ and $m = \min\{b - c, 2 + d - 2c\}$, the game value $G = \begin{pmatrix} 2 & b \\ c & d \end{pmatrix}$ is **confused with** (neither $\le$ nor $\ge$, hence strictly unequal to) the conjectured switch $m \pm 2$:

- Left wins moving first in $G - (m \pm 2) = G + \{-m + 2 \mid -m - 2\}$ by moving Column 1 ($k = 1$) to $G_1 = \begin{pmatrix} 1 & b \\ c - 1 & d \end{pmatrix}$;
- Right wins moving first in $G + \{-m + 2 \mid -m - 2\}$ by moving Row 1 ($k = 1$) to $H_1 = \begin{pmatrix} 1 & b - 1 \\ c & d \end{pmatrix}$.

In particular, the conjecture fails for arbitrarily large $b$ and $d$ (for instance, $\begin{pmatrix} 2 & 6 \\ 3 & 7 \end{pmatrix}$ with $m = 3$ and conjectured value $3 \pm 2 = \{5 \mid 1\}$, and every $\begin{pmatrix} 2 & b \\ 3 & d \end{pmatrix}$ with $b \ge 6, d \ge 7$).

## Literature Check

- Crossref (`10.37236/1608`): `is-referenced-by-count = 2`, `update-to = None`.
- OpenCitations v2 (`doi:10.37236/1608`): 2 citing chapters — Richard A. Epstein (2010), *"Games of Pure Skill and Competitive Computers"*, *The Theory of Gambling and Statistical Logic* (`doi:10.1016/b978-0-12-374940-6.00010-3`), and *"Combinatorics Games"* (2025), *Concepts, Applications, and Simulations in Combinatorics* (`doi:10.4018/979-8-3373-3089-1.ch009`).
- Semantic Scholar (`doi:10.37236/1608`): `citationCount = 0`.
- HAL, GitHub repositories, arXiv (`"matrix nim"`), and web searches found no prior refutation of the p. 9 conjecture.

## Scope and Non-Claims

- This disproof refutes the p. 9 conjecture for **all** $a = 2, c \ge 3, b > c + 2, d > 2c$ (and thus for arbitrarily large $b, d$); it is not restricted to small boundary values.
- It does **not** prove whether the conjecture holds for all $a = 1$ with $1 < c, b > c + 1, d > 2c$ (exact game-tree checks confirm equality on the finite grid tested in [verify.py](verify.py), but no general proof for $a = 1$ is claimed).
- It does **not** compute the canonical form of $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ for general $a \ge 2$, nor does it analyze $m \times n$ boards with $\max(m, n) \ge 3$ or the impartial game of Sections 4–5.
- Note that Ferguson's own "Counterexample" immediately following the conjecture on p. 9 exhibits $\begin{pmatrix} 1 & 2 \\ 2 & 2 \end{pmatrix}$ (where $b = d = 2$ does not satisfy $b > a + c$ or $d > 2c$) solely to show that moving to a matrix with a zero is not always optimal; it does not address the asymptotic conjecture for $b > a + c, d > 2c$.
- Internal proof and exact integer verification in [verify.py](verify.py) are not external peer review or a Lean formalization.
