# Proof of Conjecture `conj:SPOA` (`arXiv:1611.04159`): Linear Lower Bound on $\mathrm{SPoA}$ for Two Unrelated Machines Without Tie-Breaking

We unconditionally prove Conjecture~\ref{conj:SPOA} of Chen, Giessler, Mamageishvili, Mihalák, and Penna (*"Sequential Solutions in Machine Scheduling Games"*, `arXiv:1611.04159v1` / `v4`, `main.tex` L668–670; published in *Journal of Scheduling* 27(4):363–373, 2024):

> **Theorem.** For two unrelated machines and strictly positive integer processing times with **no tie-breaking assumptions** (every decision in the inductive proof is strictly preferred regardless of tie-breaking rules), the sequential price of anarchy satisfies $\mathrm{SPoA}(n) = \Omega(n)$. Specifically:
> 1. For every integer $k \ge 2$ and $n = 3k - 1$, there exists an explicit strictly positive integer instance $I_k$ on $n$ jobs with $\mathrm{OPT}(I_k) \le M$ whose unique subgame-perfect equilibrium (for *any* tie-breaking rules) achieves makespan $L_2 > \bigl(k + 2 - \frac{1}{1000}\bigr)M$, so $\mathrm{SPoA}(3k - 1) \ge k + 2 - \frac{1}{1000} = \frac{n + 7}{3} - \frac{1}{1000}$ (and letting $M \to \infty$ gives $\mathrm{SPoA}(3k - 1) \ge k + 2$).
> 2. Scaling $I_k$ by $10$ and prepending $r \in \{0, 1, 2\}$ jobs of processing time $(1, 1)$ yields $\mathrm{SPoA}(n) \ge \frac{n + 5}{3} - \frac{1}{500}$ for **every** integer $n \ge 5$ (for arbitrary tie-breaking rules, with zero ties in the $10 \cdot I_k$ suffix).

---

## 1. Explicit Construction

Fix an integer $k \ge 2$ (so $n = 3k - 1$). Define positive geometric weights and integer offsets:
$$w_h := 20^{h - 2} \quad (2 \le h \le k), \qquad S := \sum_{h=2}^k 50 w_h,$$
$$a_1(1) := -2S - 26, \qquad a_1(h) := a_1(h - 1) - S - 18 w_h \quad (2 \le h \le k),$$
$$c_2 := 18, \qquad c_h := 18 w_{h - 1} \quad (3 \le h \le k).$$
Set the base scale $M := 10000 k^2 S$ (any integer $M \ge 10000 k^2 S$ works).

For $h = k, k - 1, \dots, 2$, let block $B_h$ consist of three consecutive jobs with processing times $(p_{1,j}, p_{2,j})$:
$$\begin{aligned}
J_{1, h} &= \bigl((h + 1) M + a_1(h),\;\; 50 w_h\bigr), \\
J_{2, h} &= \bigl(20 w_h,\;\; h M + a_1(h - 1) - c_h\bigr), \\
J_{3, h} &= \bigl(30 w_h,\;\; h M + a_1(h - 1) + 6 w_h\bigr).
\end{aligned}$$
The instance $I_k$ is the sequence $B_k, B_{k-1}, \dots, B_2, X, Y$, where the last two jobs are
$$X = \bigl(M - S,\;\; M - S - 2\bigr), \qquad Y = \bigl(2M - 2S - 5,\;\; M - S\bigr).$$
For $1 \le r \le k$, let $I_r$ denote the suffix $B_r, \dots, B_2, X, Y$ (with $I_1 = (X, Y)$), and define the prefix sums
$$D(h) := \sum_{s=h+1}^k 50 w_s \quad (1 \le h \le k), \qquad \Sigma_r := \sum_{s=2}^r 50 w_s \quad (1 \le r \le k),$$
so $D(h) + \Sigma_h = S$ (with $D(k) = 0$ and $\Sigma_1 = 0$).

We record three elementary numerical facts used repeatedly:
- **(F1) Geometric tail bound:** For every $h \ge 2$, $\Sigma_{h-1} = \sum_{s=2}^{h-1} 50 \cdot 20^{s-2} = 50 \frac{20^{h-2} - 1}{19} < \frac{50}{19} w_h < 3 w_h$ (and $\Sigma_1 = 0 < 3 w_2$).
- **(F2) Positivity & lexicographic dominance:** For every $2 \le h \le k$, since $\sum_{s=2}^h 18 w_s \le \frac{18}{50} S$ and $S \ge 50$, $|a_1(h)| = 2S + 26 + (h - 1)S + \sum_{s=2}^h 18 w_s \le (k + 1)S + \frac{18}{50} S + 26 < 2kS$ (at $k = 2$, $(2k - k - 1 - \frac{18}{50})S = \frac{32}{50} S \ge 32 > 26$). Hence every processing time $p_{ij}$ is strictly positive. Moreover, the sum of absolute values of all perturbation terms (i.e., the remainders after subtracting the integer multiples of $M$) across all $3k - 1$ jobs is bounded by
  $$\sum_{h=2}^k \bigl(|a_1(h)| + 100 w_h + 2|a_1(h - 1)| + c_h + 6 w_h\bigr) + 5S + 7 \le 6 k^2 S + 3S + 7 < \frac{M}{2}.$$
  Consequently, at every node of the game tree, if two outcomes have distinct integer $M$-coefficients, the one with the smaller $M$-coefficient is **strictly** smaller regardless of perturbations; we write $\mathrm{mp}(L) \in \mathbb{Z}_{\ge 0}$ for the integer $M$-coefficient of a load $L$.
- **(F3) Optimum bound:** Assigning $J_{1, h} \to M_2$, $J_{2, h} \to M_1$, $J_{3, h} \to M_1$ for all $2 \le h \le k$, $X \to M_1$, and $Y \to M_2$ yields loads $(S + M - S,\; S + M - S) = (M, M)$. Hence $\mathrm{OPT}(I_k) \le M$.

We call assigning $J_{1, s} \to M_2$, $J_{2, s} \to M_1$, $J_{3, s} \to M_1$ the **$0$-$M$ choice** for block $B_s$. Note that taking the $0$-$M$ choice on $B_s$ adds $50 w_s$ to both $M_1$ and $M_2$.

---

## 2. Three Short Subgame Lemmas

All comparisons below are for *arbitrary* tie-breaking rules, since every decision shown to be taken is **strictly** better than the alternative. Throughout, $\ell_1, \ell_2$ denote arbitrary perturbations arising from prior jobs, so $|\ell_1|, |\ell_2|$ plus any suffix perturbations remain strictly less than $M/2$ by (F2).

**Lemma 1 (Zero-$M$ Lemma).** *Let $1 \le r \le h - 1 \le k - 1$. If $I_r$ starts from loads $\bigl((h + 1)M + \ell_1,\; hM + \ell_2\bigr)$, then in every SPE of $I_r$, every job in $B_r, \dots, B_2$ strictly takes its $0$-$M$ choice. Consequently, $X$ and $Y$ arrive at $\bigl((h + 1)M + \ell_1 + \Sigma_r,\; hM + \ell_2 + \Sigma_r\bigr)$, and:*
- *if $\ell_1 - S < \ell_2 - 2S - 2$ (equivalently $\ell_1 < \ell_2 - S - 2$), then $X \to M_1, Y \to M_2$ strictly, yielding final loads $\bigl((h + 2)M + \ell_1 + \Sigma_r - S,\; (h + 1)M + \ell_2 + \Sigma_r - S\bigr)$;*
- *if $\ell_2 - S - 2 < \ell_1 - S$ (equivalently $\ell_2 - S - 2 < \ell_1$), then $X \to M_2, Y \to M_2$ strictly, yielding final loads $\bigl((h + 1)M + \ell_1 + \Sigma_r,\; (h + 2)M + \ell_2 + \Sigma_r - 2S - 2\bigr)$.*

*Proof.* First analyze $I_1 = (X, Y)$ from $\bigl((h + 1)M + \ell_1',\; hM + \ell_2'\bigr)$ with $\ell_i' = \ell_i + \Sigma_r$:
- If $X \to M_1$ ($M$-parts $(h+2, h)$), then $Y$ compares $h + 4$ on $M_1$ vs $h + 1$ on $M_2$, so $Y \to M_2$ strictly, giving final loads $\bigl((h+2)M + \ell_1' - S,\; (h+1)M + \ell_2' - S\bigr)$ and cost $(h+2)M + \ell_1' - S$ to $X$.
- If $X \to M_2$ ($M$-parts $(h+1, h+1)$), then $Y$ compares $h + 3$ on $M_1$ vs $h + 2$ on $M_2$, so $Y \to M_2$ strictly, giving final loads $\bigl((h+1)M + \ell_1',\; (h+2)M + \ell_2' - 2S - 2\bigr)$ and cost $(h+2)M + \ell_2' - 2S - 2$ to $X$.

Thus $X$ strictly picks $M_1$ or $M_2$ according to the sign of $\ell_1' - (\ell_2' - S - 2) = \ell_1 - (\ell_2 - S - 2)$, and in either case the final $M$-loads are in $\{(h+2, h+1), (h+1, h+2)\}$ (both $\le h + 2$).

We now induct on $r = 2, \dots, h - 1$. In block $B_r$:
- Suppose $J_{1, r} \to M_2, J_{2, r} \to M_1, J_{3, r} \to M_1$. By the induction hypothesis on $I_{r-1}$, all remaining blocks take their $0$-$M$ choices and the final $M$-loads lie in $\{(h+2, h+1), (h+1, h+2)\}$.
- If $J_{3, r}$ deviates to $M_2$ (after $J_{1, r} \to M_2, J_{2, r} \to M_1$), the $M$-loads are $(h + 1, h + r)$. For $r \ge 3$, $M_2$ finishes at $\ge h + r \ge h + 3 > h + 2$, strictly worse. For $r = 2$, $X$ and $Y$ arrive at $(h + 1, h + 2)$: if $X \to M_1$ ($(h+2, h+2)$), $Y \to M_2$ ($h + 3$ vs $h + 4$), so $X$ pays $h + 2$ and $M_2$ ends at $h + 3$; if $X \to M_2$ ($(h+1, h+3)$), $Y \to M_1$ ($h + 3$ vs $h + 4$), so $X$ pays $h + 3 > h + 2$. Thus $X \to M_1, Y \to M_2$ strictly, so $J_{3, 2}$ pays $h + 3 > h + 2$, strictly worse.
- If $J_{2, r}$ deviates to $M_2$ (after $J_{1, r} \to M_2$), the $M$-loads are $(h + 1, h + r)$. For $r \ge 3$, $M_2$ ends at $\ge h + r \ge h + 3 > h + 2$, strictly worse. For $r = 2$, at $J_{3, 2}$ taking $M_1$ yields $(h + 2, h + 3)$ as above (cost $h + 2$ to $J_{3, 2}$ and $h + 3$ to $J_{2, 2}$), while taking $M_2$ gives $J_{3, 2}$ cost $\ge h + 4 > h + 2$. Thus $J_{3, 2} \to M_1$ strictly, and $J_{2, 2}$ pays $h + 3 > h + 2$, strictly worse.
- If $J_{1, r}$ deviates to $M_1$, $M_1$ ends at $\ge (h + 1) + (r + 1) = h + r + 2 \ge h + 4 > h + 2$, strictly worse.

Hence $J_{1, r} \to M_2, J_{2, r} \to M_1, J_{3, r} \to M_1$ strictly. $\square$

---

**Lemma 2 (Equal-$M$ Lemma).** *Let $h \ge 3$ and $1 \le r \le h - 1$. If $I_r$ starts from loads $(hM + \ell_1,\; hM + \ell_2)$ with $\ell_1 < \ell_2 - 2$, then in every SPE of $I_r$, every job in $B_r, \dots, B_2$ strictly takes its $0$-$M$ choice, $X \to M_1$, and $Y \to M_2$, yielding final loads $\bigl((h + 1)M + \ell_1 + \Sigma_r - S,\;\; (h + 1)M + \ell_2 + \Sigma_r - S\bigr)$.*

*Proof.* For $r = 1$ ($X, Y$ at $(hM + \ell_1, hM + \ell_2)$ with $\ell_1 < \ell_2 - 2$):
- If $X \to M_1$ ($(h+1, h)$), then $Y \to M_2$ ($h+1$ vs $h+3$) strictly, yielding final loads $\bigl((h+1)M + \ell_1 - S,\; (h+1)M + \ell_2 - S\bigr)$ and cost $(h+1)M + \ell_1 - S$ to $X$.
- If $X \to M_2$ ($(h, h+1)$), then $Y$ compares $(h+2)M + \ell_1 - 2S - 5$ on $M_1$ vs $(h+2)M + \ell_2 - 2S - 2$ on $M_2$; since $\ell_1 < \ell_2 - 2 < \ell_2 + 3$, $Y \to M_1$ strictly, so $X$ pays $(h+1)M + \ell_2 - S - 2 > (h+1)M + \ell_1 - S$.

Thus $X \to M_1, Y \to M_2$ strictly. For $r \ge 2$, taking the $0$-$M$ choice on $B_r$ adds $50 w_r$ to both $\ell_1$ and $\ell_2$, preserving $\ell_1 < \ell_2 - 2$, so by the induction hypothesis every subsequent job yields final $M$-loads $(h + 1, h + 1)$. Any deviation by $J_{1, r}$ to $M_1$ gives $M_1$-part $\ge h + r + 1 \ge h + 3 > h + 1$, and any deviation by $J_{2, r}$ or $J_{3, r}$ to $M_2$ gives $M_2$-part $\ge h + r \ge h + 2 > h + 1$. Thus all three strictly take their $0$-$M$ choices. $\square$

---

**Lemma 3 (Off-Path Bound for $J_{1, h} \to M_2, J_{2, h} \to M_2$).** *Let $3 \le h \le k$. Suppose after $J_{1, h} \to M_2, J_{2, h} \to M_2, J_{3, h} \to M_1$ (from starting loads $(D(h), D(h))$), the suffix $I_{h-1}$ starts from*
$$L_1 = D(h) + 30 w_h, \qquad L_2 = hM + D(h - 1) + a_1(h - 1) - c_h.$$
*Then in every SPE of $I_{h-1}$ from $(L_1, L_2)$, the final loads $(L_1^*, L_2^*)$ satisfy:*
1. *$L_1^* < 2h M$, and*
2. *$L_2^* > hM + S + a_1(h - 1) - 20 w_{h-1}$.*

*Proof.* Note $D(h) + \Sigma_{h-1} = S - 50 w_h$ and $D(h - 1) + \Sigma_{h-1} = S$.

- **Case $h = 3$ ($I_2$ from $(L_1, L_2)$):** If $J_{1, 2} \to M_1$, loads entering $(J_{2, 2}, J_{3, 2}), X, Y$ are $(3M + \ell_1, 3M + \ell_2)$ with $\ell_1 = D(3) + 30 w_3 + a_1(2) = S - 20 w_3 - 50 w_2 + a_1(2) = S - 450 + a_1(2)$ and $\ell_2 = D(2) + a_1(2) - 18 w_2 = S - 68 + a_1(2)$. If $J_{2, 2}, J_{3, 2} \to M_1$, then $I_1 = (X, Y)$ starts at $(3M + \ell_1',\; 3M + \ell_2)$ with $\ell_1' = \ell_1 + 50 w_2 = S - 400 + a_1(2)$. Since $-400 < -68 - 2 = -70$, Lemma 2 ($r = 1$) gives final loads $(4M + \dots, 4M + \dots)$ (while deviating $J_{2, 2}$ or $J_{3, 2}$ to $M_2$ gives $\ge 5M$). Thus $J_{2, 2}, J_{3, 2} \to M_1$ strictly and $J_{1, 2}$ pays $4M + \dots$. If $J_{1, 2} \to M_2$, then $J_{2, 2}$ and $J_{3, 2}$ must strictly pick $M_1$ (picking $M_2$ gives $\ge 5M$, while picking $M_1$ lands $X, Y$ at $(0, 3)$ in $M$-parts, where $X \to M_1, Y \to M_1$ strictly and gives final $M$-loads $(3, 3)$). Hence $J_{1, 2}$ pays $3M + S + a_1(2) - 18 w_2 < 4M$, so $J_{1, 2} \to M_2$ strictly, yielding $\mathrm{mp}(L_1^*) = 3 < 6 = 2h$ and $L_2^* = 3M + S + a_1(2) - 18 w_2 > 3M + S + a_1(2) - 20 w_2$.

- **Case $h \ge 4$:** We evaluate $J_{1, h-1}$ at $(L_1, L_2)$.
  - **If $J_{1, h-1} \to M_1$:** loads entering $(J_{2, h-1}, J_{3, h-1}), I_{h-2}$ are $(hM + \ell_1',\; hM + \ell_2')$ with $\ell_1' = D(h) + 30 w_h + a_1(h - 1)$ and $\ell_2' = D(h - 1) + a_1(h - 1) - c_h$. If $J_{2, h-1}, J_{3, h-1} \to M_1$, then $I_{h-2}$ starts at $(hM + \ell_1,\; hM + \ell_2)$ with
    $$\ell_1 = \ell_1' + 50 w_{h-1} = S - 20 w_h + a_1(h - 1) - \Sigma_{h-2}, \qquad \ell_2 = \ell_2' = S - 50 w_{h-1} + a_1(h - 1) - c_h - \Sigma_{h-2}.$$
    Since $\ell_1 - \ell_2 = -20 w_h + 50 w_{h-1} + c_h = -332 w_{h-1} < -2$, Lemma 2 applies and yields final loads
    $$\bigl((h + 1)M + a_1(h - 1) - 20 w_h,\;\; (h + 1)M + a_1(h - 1) - 68 w_{h-1}\bigr).$$
    Any deviation by $J_{2, h-1}$ or $J_{3, h-1}$ to $M_2$ yields $M_2$-part $\ge h + (h - 1) = 2h - 1 \ge h + 3 > h + 1$, strictly worse. Thus $J_{2, h-1}, J_{3, h-1} \to M_1$ strictly, and $J_{1, h-1} \to M_1$ costs $J_{1, h-1}$ exactly $(h + 1)M + a_1(h - 1) - 20 w_h$.
  - **If $J_{1, h-1} \to M_2$:** consider $(J_{2, h-1}, J_{3, h-1}), I_{h-2}$ from $(L_1,\; L_2 + 50 w_{h-1})$. First analyze $I_{h-2}$ from $(L_1', L_2') := (L_1 + 50 w_{h-1},\; L_2 + 50 w_{h-1})$:
    - *If $J_{1, h-2} \to M_1$:* after $J_{2, h-2}, J_{3, h-2} \to M_1$, the suffix $I_{h-3}$ starts at $\bigl((h - 1)M + \tilde{\ell}_1,\; hM + \tilde{\ell}_2\bigr)$ with
      $$\tilde{\ell}_1 = D(h) + 30 w_h + 50 w_{h-1} + 50 w_{h-2} + a_1(h - 2) = S - 20 w_h + a_1(h - 2) - \Sigma_{h-3},$$
      $$\tilde{\ell}_2 = D(h - 1) + 50 w_{h-1} + a_1(h - 1) - c_h = S - 50 w_{h-2} + a_1(h - 1) - c_h - \Sigma_{h-3}.$$
      By backward induction on $s = 1, \dots, h - 3$, every block in $I_{h-3}$ strictly takes its $0$-$M$ choice and $X \to M_1, Y \to M_2$ strictly (at $I_1$ from $(h - 1, h)$ in $M$-parts, $X \to M_1, Y \to M_2$ gives $(h, h + 1)$, whereas $X \to M_2$ forces $Y \to M_1$ and costs $X$ at least $h + 1 > h$; for $2 \le s \le h - 3$, deviating $J_{1, s} \to M_1$ gives $M_1$-part $\ge h + s \ge h + 2 > h$, and deviating $J_{2, s}$ or $J_{3, s} \to M_2$ gives $M_2$-part $\ge h + s \ge h + 2 > h + 1$). Thus $J_{2, h-2}, J_{3, h-2} \to M_1$ strictly as well (deviating to $M_2$ gives $\ge (2h - 2)M \ge (h + 2)M > hM$), and $J_{1, h-2} \to M_1$ yields final loads
      $$\bigl(hM + a_1(h - 2) - 20 w_h,\;\; (h + 1)M + a_1(h - 1) - c_h - 50 w_{h-2}\bigr).$$
    - *If $J_{1, h-2} \to M_2$:* let $L_2^{\text{alt}}$ be the resulting final $M_2$-load. If $\mathrm{mp}(L_2^{\text{alt}}) \ge h + 1$, it strictly exceeds $J_{1, h-2} \to M_1$'s cost $hM + a_1(h - 2) - 20 w_h$. If $\mathrm{mp}(L_2^{\text{alt}}) = h$, then no $J_{2, s}, J_{3, s}$ ($s \le h - 2$) took $M_2$ (else $M_2$-part $\ge h + 2$), and neither $X$ nor $Y$ took $M_2$ (else $M_2$-part $\ge h + 1$); only jobs in $\{J_{1, s} : 2 \le s \le h - 3\}$ can be absent from $M_2$, removing at most $\Sigma_{h-3}$ from $D(h - 1) + 50 w_{h-1} + 50 w_{h-2} + \Sigma_{h-3} = S$. Thus $L_2^{\text{alt}} \ge hM + S + a_1(h - 1) - c_h - \Sigma_{h-3}$. Using $a_1(h - 2) - a_1(h - 1) = S + 18 w_{h-1}$, $c_h = 18 w_{h-1}$, $w_h = 20 w_{h-1}$, and $\Sigma_{h-3} < 3 w_{h-2} < w_{h-1}$ by (F1):
      $$\bigl(a_1(h - 2) - 20 w_h\bigr) - \bigl(S + a_1(h - 1) - c_h - \Sigma_{h-3}\bigr) = -20 w_h + 36 w_{h-1} + \Sigma_{h-3} = -364 w_{h-1} + \Sigma_{h-3} < 0.$$
      Hence $J_{1, h-2} \to M_1$ strictly beats $J_{1, h-2} \to M_2$!
    - Finally, at $J_{2, h-1}$ and $J_{3, h-1}$ (given $J_{1, h-1} \to M_2$), deviating to $M_2$ gives $M_2$-part $\ge 2h - 1 \ge h + 3 > h$, whereas taking $M_1$ yields final $M_1$-part $= h$. Thus $J_{2, h-1}, J_{3, h-1} \to M_1$ strictly, so $J_{1, h-1} \to M_2$ costs $J_{1, h-1}$ exactly $(h + 1)M + a_1(h - 1) - c_h - 50 w_{h-2}$.
  - Compare $J_{1, h-1} \to M_1$ vs $J_{1, h-1} \to M_2$: since $c_h = 18 w_{h-1}$, $50 w_{h-2} = \frac{5}{2} w_{h-1}$, and $20 w_h = 400 w_{h-1}$, we have
    $$a_1(h - 1) - 20 w_h \;<\; a_1(h - 1) - c_h - 50 w_{h-2}.$$
    Therefore $J_{1, h-1} \to M_1$ strictly wins, yielding final loads $\bigl((h + 1)M + a_1(h - 1) - 20 w_h,\; (h + 1)M + a_1(h - 1) - 68 w_{h-1}\bigr)$. Since $h + 1 < 2h$ and $h + 1 > h$, both (1) and (2) hold strictly! $\square$

---

## 3. Main Inductive Theorem

**Main Claim.** *For every $h \in \{2, 3, \dots, k\}$, in every SPE of the suffix subgame $I_h$ starting from loads $\bigl(D(h), D(h)\bigr)$, the unique equilibrium path assigns*
$$J_{1, h} \to M_1, \quad J_{2, h} \to M_2, \quad J_{3, h} \to M_1, \quad (J_{1, s} \to M_2,\; J_{2, s} \to M_1,\; J_{3, s} \to M_1)_{s=h-1}^2, \quad X \to M_2, \quad Y \to M_2,$$
*every decision along the inductive derivation is strict (independent of tie-breaking rules), and the resulting final loads are*
$$\begin{aligned}
L_1(h) &= (h + 1) M + S + a_1(h) - 20 w_h, \\
L_2(h) &= (h + 2) M + a_1(h - 1) - c_h - 50 w_h - S - 2.
\end{aligned}$$

*Proof.* By induction on $h = 2, 3, \dots, k$. First check the **common $J_{1, h} \to M_1$ analysis** (valid for *all* $h \ge 2$!):

Suppose $J_{1, h} \to M_1$ from $(D(h), D(h))$, giving loads $\bigl((h + 1)M + D(h) + a_1(h),\; D(h)\bigr)$.
- **Case 2 ($J_{2, h} \to M_2, J_{3, h} \to M_1$):** $I_{h-1}$ starts at $\bigl((h + 1)M + D(h) + a_1(h) + 30 w_h,\; hM + D(h) + a_1(h - 1) - c_h\bigr)$. By Lemma 1 (with $\ell_1 = D(h) + a_1(h) + 30 w_h$ and $\ell_2 = D(h) + a_1(h - 1) - c_h$), all blocks $B_{h-1}, \dots, B_2$ strictly take their $0$-$M$ choices, and $X$'s comparison is between $\ell_1 - S$ and $\ell_2 - 2S - 2$:
  $$(\ell_2 - 2S - 2) - (\ell_1 - S) = \bigl(a_1(h - 1) - a_1(h)\bigr) - c_h - 30 w_h - S - 2 = -12 w_h - c_h - 2 < 0$$
  (using $a_1(h - 1) - a_1(h) = S + 18 w_h$). Thus $X \to M_2, Y \to M_2$ strictly, yielding final loads $\bigl(L_1(h), L_2(h)\bigr)$ (since $D(h) + \Sigma_{h-1} = S - 50 w_h$, so $\ell_1 + \Sigma_{h-1} = S + a_1(h) - 20 w_h$ and $\ell_2 + \Sigma_{h-1} - 2S - 2 = a_1(h - 1) - c_h - 50 w_h - S - 2$).
- **Case 1 ($J_{2, h} \to M_1, J_{3, h} \to M_2$):** $I_{h-1}$ starts at $\bigl((h + 1)M + D(h) + a_1(h) + 20 w_h,\; hM + D(h) + a_1(h - 1) + 6 w_h\bigr)$. By Lemma 1, all blocks $B_{h-1}, \dots, B_2$ strictly take their $0$-$M$ choices, and $X$'s comparison is:
  $$(\ell_2 - 2S - 2) - (\ell_1 - S) = \bigl(a_1(h - 1) - a_1(h)\bigr) + 6 w_h - 20 w_h - S - 2 = 4 w_h - 2 > 0.$$
  Thus $X \to M_1, Y \to M_2$ strictly, yielding final loads
  $$\bigl((h + 2)M + a_1(h) - 30 w_h,\;\; (h + 1)M + a_1(h - 1) - 44 w_h\bigr).$$
- **All-$0$ ($J_{2, h} \to M_1, J_{3, h} \to M_1$):** By monotonicity of $M_1$, $J_{3, h}$ pays at least
  $$(h + 1)M + D(h) + a_1(h) + 50 w_h = (h + 1)M + S - \Sigma_{h-1} + a_1(h) = (h + 1)M + a_1(h - 1) - 18 w_h - \Sigma_{h-1}.$$
  Since $\Sigma_{h-1} < 3 w_h$ by (F1), this is $> (h + 1)M + a_1(h - 1) - 21 w_h > (h + 1)M + a_1(h - 1) - 44 w_h$ (margin $> 23 w_h$). Hence $J_{3, h} \to M_2$ strictly!
- **Decision of $J_{2, h}$ (given $J_{1, h} \to M_1$):** $J_{2, h}$ compares Case 2's $M_2$-load $(h + 2)M + a_1(h - 1) - c_h - 50 w_h - S - 2$ against Case 1's $M_1$-load $(h + 2)M + a_1(h) - 30 w_h$. Their difference is:
  $$\bigl(a_1(h - 1) - a_1(h)\bigr) - c_h - 20 w_h - S - 2 = -2 w_h - c_h - 2 < 0.$$
  Hence $J_{2, h} \to M_2$ strictly!
- **Decision of $J_{3, h}$ (given $J_{1, h} \to M_1, J_{2, h} \to M_2$):** Picking $M_2$ gives $M_2$-load $\ge 2h M$, whereas Case 2 gives $M_1$-load $(h + 1)M + \dots < 2h M$ (since $h \ge 2$). Hence $J_{3, h} \to M_1$ strictly!

Thus, for **every** $h \ge 2$, if $J_{1, h} \to M_1$, the unique SPE yields $\bigl(L_1(h), L_2(h)\bigr)$, costing $J_{1, h}$ exactly $L_1(h) = (h + 1)M + a_1(h - 1) - 38 w_h$.

---

### Now evaluate $J_{1, h} \to M_2$ (base $h = 2$, then step $h \ge 3$):

**Base case $h = 2$ ($w_2 = 1$, $c_2 = 18$, $D(2) = S - 50$, $a_1(1) = -2S - 26$).** Suppose $J_{1, 2} \to M_2$, giving loads $(S - 50, S)$.
1. *If $J_{2, 2} \to M_1, J_{3, 2} \to M_1$:* $X, Y$ arrive at $(S, S)$. If $X \to M_1$ ($(M, S)$), then $Y \to M_2$ strictly ($M < 3M$), costing $X$ load $M$. If $X \to M_2$ ($(S, M - 2)$), then $Y$ compares $2M - S - 5$ on $M_1$ vs $2M - S - 2$ on $M_2$, so $Y \to M_1$ strictly and $X$ pays $M - 2 < M$. Thus $X \to M_2, Y \to M_1$ strictly, and $J_{3, 2}$ pays $2M - S - 5$.
2. *If $J_{2, 2} \to M_1, J_{3, 2} \to M_2$:* $X, Y$ arrive at $(S - 30,\; 2M + S + a_1(1) + 6) = (S - 30,\; 2M - S - 20)$. If $X \to M_1$ ($(M - 30,\; 2M - S - 20)$), $Y$ compares $3M - 2S - 35$ on $M_1$ vs $3M - 2S - 20$ on $M_2$, so $Y \to M_1$ strictly and $X$ pays $3M - 2S - 35$. If $X \to M_2$, $Y \to M_1$ ($2M < 4M$), so $X$ pays $3M - 2S - 22 > 3M - 2S - 35$. Thus $X \to M_1, Y \to M_1$ strictly, giving $J_{2, 2}$ cost $3M - 2S - 35$ and $J_{3, 2}$ cost $2M - S - 20 < 2M - S - 5$. Hence $J_{3, 2} \to M_2$ strictly!
3. *If $J_{2, 2} \to M_2$:* $J_{3, 2}$ picks $M_1$ strictly (picking $M_2$ gives $\ge 4M$, while $M_1$ gets $\le 3M$), so $X, Y$ arrive at $(S - 20,\; 2M + S + a_1(1) - 18) = (S - 20,\; 2M - S - 44)$. If $X \to M_1$ ($(M - 20,\; 2M - S - 44)$), $Y$ compares $3M - S - 25$ on $M_1$ vs $3M - 2S - 44$ on $M_2$, so $Y \to M_2$ strictly (as $-S - 44 < -25$), costing $X$ load $M - 20 < 3M$ (if $X \to M_2$, $Y \to M_1$, costing $X$ load $\approx 3M$). Thus $X \to M_1, Y \to M_2$ strictly, and $J_{2, 2}$ pays $3M - 2S - 44 < 3M - 2S - 35$. Hence $J_{2, 2} \to M_2$ strictly!
4. Therefore $J_{1, 2} \to M_2$ costs $J_{1, 2}$ exactly $3M - 2S - 44$. Meanwhile $J_{1, 2} \to M_1$ costs $L_1(2) = 3M + a_1(1) - 38 = 3M - 2S - 64 < 3M - 2S - 44$. Hence $J_{1, 2} \to M_1$ strictly!

**Inductive step ($3 \le h \le k$).** Suppose $J_{1, h} \to M_2$ from $(D(h), D(h))$, giving loads $(D(h),\; D(h - 1))$.
1. *If $J_{2, h} \to M_1, J_{3, h} \to M_1$:* $I_{h-1}$ starts from $(D(h - 1), D(h - 1))$, so by the induction hypothesis $M_1$ finishes at
   $$L_1(h - 1) = hM + S + a_1(h - 1) - 20 w_{h-1}$$
   and $M_2$ finishes at
   $$L_2(h - 1) = (h + 1)M + a_1(h - 2) - c_{h-1} - 50 w_{h-1} - S - 2.$$
2. *If $J_{2, h} \to M_1, J_{3, h} \to M_2$:* by monotonicity of $M_2$, $J_{3, h}$ pays at least
   $$hM + D(h - 1) + a_1(h - 1) + 6 w_h = hM + S - \Sigma_{h-1} + a_1(h - 1) + 6 w_h.$$
   Since $\Sigma_{h-1} < 3 w_h$ by (F1), this is $> hM + S + a_1(h - 1) + 3 w_h > L_1(h - 1)$. Hence $J_{3, h} \to M_1$ strictly!
3. *If $J_{2, h} \to M_2$:* at $J_{3, h}$, choosing $M_2$ gives $\ge 2h M$, whereas choosing $M_1$ gives $L_1^* < 2h M$ by Lemma 3(1), so $J_{3, h} \to M_1$ strictly; then by Lemma 3(2), $J_{2, h}$ pays $L_2^* > hM + S + a_1(h - 1) - 20 w_{h-1} = L_1(h - 1)$. Hence $J_{2, h} \to M_1$ strictly!
4. Therefore $J_{1, h} \to M_2$ costs $J_{1, h}$ exactly $L_2(h - 1) = (h + 1)M + a_1(h - 2) - c_{h-1} - 50 w_{h-1} - S - 2$. Compare with $J_{1, h} \to M_1$'s cost $L_1(h) = (h + 1)M + S + a_1(h) - 20 w_h$:
   $$L_1(h) - L_2(h - 1) = \bigl(a_1(h) - a_1(h - 2)\bigr) + 2S - 20 w_h + c_{h-1} + 50 w_{h-1} + 2.$$
   Using $a_1(h) - a_1(h - 2) = -2S - 18 w_h - 18 w_{h-1}$, $w_h = 20 w_{h-1}$, and $c_{h-1} \le 18 w_{h-1}$ (for $h = 3$, $c_2 = 18 = 18 w_2$; for $h \ge 4$, $c_{h-1} = 18 w_{h-2} < 18 w_{h-1}$), this equals
   $$-38 w_h + 32 w_{h-1} + c_{h-1} + 2 = -728 w_{h-1} + c_{h-1} + 2 \le -710 w_{h-1} + 2 < 0.$$
   Hence $J_{1, h} \to M_1$ strictly, completing the induction! $\square$

---

## 4. Proof of the Theorem

Setting $h = k$ in the Main Claim (with $D(k) = 0$), the unique SPE of $I_k$ (for *every* tie-breaking rule) has makespan
$$L_2(k) = (k + 2)M + a_1(k - 1) - c_k - 50 w_k - S - 2.$$
Since $|a_1(k - 1)| < (k + 1)S + 26$, $c_k < S$, $50 w_k \le S$, and $M = 10000 k^2 S$, we have
$$|a_1(k - 1) - c_k - 50 w_k - S - 2| < (k + 4)S + 28 < 10 k^2 S = \frac{M}{1000}.$$
Combined with $\mathrm{OPT}(I_k) \le M$ from (F3), this gives
$$\frac{\mathrm{SPE}(I_k)}{\mathrm{OPT}(I_k)} > k + 2 - \frac{1}{1000} = \frac{n + 7}{3} - \frac{1}{1000}$$
for all $n = 3k - 1 \ge 5$ (and taking $M \to \infty$ yields $\mathrm{SPoA}(3k - 1) \ge k + 2$).

Finally, for any $n \ge 5$, write $n = 3k - 1 + r$ with $k \ge 2$ and $r \in \{0, 1, 2\}$. Form $I_{k, r}$ by scaling every processing time of $I_k$ by $10$ and prepending $r$ jobs of processing time $(1, 1)$. Regardless of how those $r$ jobs are assigned, the loads $(\delta_1, \delta_2)$ entering $10 \cdot I_k$ satisfy $\delta_1, \delta_2 \in \{0, 1, 2\}$ and $|\delta_1 - \delta_2| \le 2$. Because every single strict inequality in Lemmas 1–3 and the Main Claim holds with integer margin at least $2$ in $I_k$ (the tightest margin is $2$, in $X$'s choice in Case 1 of Lemma 1 and in base case step 1), multiplying by $10$ inflates every strict margin to at least $20 > 2$. Hence every decision of $10 \cdot I_k$ remains strictly identical, $\mathrm{SPE}(I_{k, r}) \ge 10 L_2(k)$, and assigning the $r \le 2$ prepended jobs to distinct machines gives $\mathrm{OPT}(I_{k, r}) \le 10M + 1$. Therefore
$$\frac{\mathrm{SPE}(I_{k, r})}{\mathrm{OPT}(I_{k, r})} \ge \frac{10(k + 2 - 1/1000)M}{10M + 1} > k + 2 - \frac{1}{500} \ge \frac{n + 5}{3} - \frac{1}{500}$$
for every $n \ge 5$ (with zero tie-breaking assumptions). $\square$
