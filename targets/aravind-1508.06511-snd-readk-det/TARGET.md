---
source: "N. R. Aravind and Pushkar S. Joglekar, 'On the expressive power of read-once determinants' (FCT 2015 / arXiv:1508.06511v1), Section 5 (Discussion and Open Problems), lines 615-616"
status: reported
owner: attack-270
updated: 2026-12-09T20:50:30Z
identifiers:
  - "arXiv:1508.06511v1"
  - "FCT 2015 LNCS 9210 pp. 95-105"
  - "ECCC TR24-125"
---

# Read-$k$ Determinantal Expressibility of Elementary Symmetric Polynomials ($S_n^d$, $k > 1$)

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1508.06511v1.src` (`fct-finaljunenew.tex`, Section 1, lines 97–101, and Section 5, lines 615–616):

Definition (lines 97–101):
> We say that a matrix $M_{m \times m}$ is a *read-$k$ matrix* over $X \cup \mathbb{F}$ if the entries of $M$ are from $X \cup \mathbb{F}$ and for every $x \in X$, there are at most $k$ pairs of indices $(i,j)$ such that $M_{i,j}=x$. We say that a polynomial $f \in \mathbb{F}[X]$ is *read-$k$ projection of $Det_m$* if there exists a read-$k$ matrix $M_{m \times m}$ over $X$ such that $f = \det(M)$.

Open Question (lines 615–616):
> For the elementary symmetric polynomial of degree $d$ on $n$ variables, Shpilka and Wigderson gave an $O(n d^3 \log d)$ arithmetic formula \cite{SW01}. Using universality of determinant, we get an $O(n d^3 \log d)$ upper bound on $dc(S_n^d)$, in fact for non constant $d$ this is the best known upper bound on $dc(S_n^d)$ as noted in \cite{J09}. Answering the following question in either direction is interesting: Is $S_n^d$ expressible as read-$k$ determinant for $k>1$? If the answer is NO, it is a nontrivial non-expressibility result and if the answer is YES, for say $k=O(n^2)$, it gives an $O(n^3)$ upper bound on $dc(S_n^d)$, which is asymptotically better than $O(n d^3 \log d)$ for $d=\frac{n}{2}$.

## Gate 1 Novelty Receipt

- Checked `tools/novelty_grep.py "1508.06511" "read-k determinant" "read-once determinant"`: only 1 snapshot hit (`watch/snapshots/eccc-2026-index.md:323`, `TR26-035` on learning read-once determinants / Principal Minor Assignment Problem).
- Checked `tools/isitsolved_watch.py query "read-k determinant"` and `"1508.06511"`: 0 matching settlements.
- Checked `gh search code "1508.06511"`: only paper metadata indices (`oaustegard`, `GDMC2024`, etc.), no solution repo.
- Checked citing literature (`2015–2026`) via web search and downloaded ECCC `TR24-125` (Hrubeš–Joglekar 2024 / STACS 2025, *"On Read-$k$ Projections of the Determinant"*): `TR24-125` settles Question 1 ($\operatorname{Perm}_n$ requires $k = \Omega(\sqrt{n}/\log n)$) and cites Ikenmeyer–Landsberg (`arXiv:1610.00159`) for Question 3 (rank-1-per-variable $\operatorname{Perm}_n$), leaving Question 2 ($S_n^d$ as a read-$k$ determinant for $k > 1$) untouched.

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)

Deep Gate 2.5 + Gate 3 novelty verification passed (`100% NOVEL`, `2026-12-09T20:28:53Z`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`).

1. **Theorem A (Unconditional $k = \omega(1)$ lower bound over every finite field $\mathbb{F}_q$ and over $\mathbb{Z}, \mathbb{Z}[1/N], \mathcal{O}_K$):**
   For every finite field $\mathbb{F}_q$ and $k \ge 1$, setting $s := \binom{2k}{k}$ and $q' := q^t \in [2s + 2, q(2s + 1)]$, $S_n^d$ admits no rank-$k$ (hence no read-$k$) determinantal representation of any dimension over $\mathbb{F}_q$ whenever $d \ge s + (q' - 2)(q' - 1)$ and $n - d \ge (s - 1)(q')^{2k^2 s} + s + 1$ (and in the fixed-degree regime with zero field extension whenever $d \ge \binom{2k}{k}$ and $n - d \ge (d - 1)q^{2k^2 d} + d + 1$). In particular:
   - At $d = \lfloor n/2 \rfloor$ over any fixed $\mathbb{F}_q$, or over $\mathbb{Z}$, $\mathbb{Z}[1/N]$, or any number-field ring of integers $\mathcal{O}_K$, every rank-$k$/read-$k$ representation requires $k \ge (\frac{1}{2} - o(1))\log_2 \log_2 n = \omega(1)$ (and for fixed $k$, non-expressibility persists for growing $q \le c_k n^{1/(2k^2\binom{2k}{k})}$).
   - For fixed $d \ge 2$ and large $n \ge (d - 1)q^{2d^3} + 2d + 1$, every rank-$k$/read-$k$ representation requires $k > \frac{1}{2}\log_2 d$.
2. **Theorem B (Unconditional $k = 1, 2$ non-expressibility over EVERY field $\mathbb{F}$, including $\mathbb{C}, \mathbb{R}, \mathbb{Q}$, all characteristics):**
   - For all $d \ge 2$ and $n \ge d + 4$ ($n \ge d + 3$ if $\operatorname{char}(\mathbb{F}) = 0$ or $> n$, sharp at $S_4^2$ vs. $S_5^2$ over $\mathbb{C}$), $S_n^d$ has no rank-$1$/read-once determinantal representation over $\mathbb{F}$ (unconditionally settling Remark 13 of `1508.06511` over $\mathbb{C}$ and all fields).
   - For all $d \ge 3$ and $n \ge d + 7$, $S_n^d$ has no rank-$2$/read-$2$ determinantal representation over $\mathbb{F}$. Combined with the exact integer DP-ABP and unimodular tournament constructions (Section 5), this pins down exact optimal read counts $k_{\min}(S_n^1) = 1$ ($n \ge 1$), $k_{\min}(S_n^2) = 2$ ($n \ge 6$, and $n \ge 5$ in char $0$ or $> n$), and $k_{\min}(S_n^3) = 3$ ($n \ge 10$) over every field $\mathbb{F}$ (and $\mathbb{Z}$).
3. **Open Residual (Stated Transparently):** Proving $k = \omega(1)$ (or even excluding $k = 3$, i.e., proving $k \ge 4$, for $d \ge 4$) over infinite fields such as $\mathbb{C}, \mathbb{R}, \mathbb{Q}$ without finiteness or integrality hypotheses remains open.
4. **Verification:** `.venv/bin/python -B -W error -u targets/aravind-1508.06511-snd-readk-det/verify.py` exits `0` (`ALL 7 SUITES PASS`; pure stdlib, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`).
