# Proof of Kurz–Tautenhahn's Classification Conjecture for Weighted Type Compositions (`arXiv:1401.1330v1`, Conjecture 1)

## Statement (Verbatim, `arXiv:1401.1330v1`, §3, L443–470)
> **Conjecture 1 (`\label{main_conj}`).** Each type composition $\widehat{n}$ is either weighted or there exists a type composition $\widehat{m}$, contained in the list of Lemma 10, with $\widehat{n} \ge \widehat{m}$.
>
> *(Lemma 10 list $\mathcal{M}$: $(2,4)$, $(2,2,2)$, $(1,1,5)$, $(1,2,3)$, $(1,3,2)$, $(2,1,4)$, $(2,4,1)$, $(1,1,1,3)$, $(1,1,3,1)$, $(2,1,2,1)$, $(2,3,1,1)$, $(1,2,2,1)$, $(1,2,1,2)$, $(1,1,2,2)$, $(1,2,1,1,1)$, $(1,1,2,1,1)$, $(1,1,1,2,1)$, $(1,1,1,1,2)$.)*
>
> **Corollary 2 (of Conjecture 1).** $(\star)$, $(1,\star)$, $(\star,1)$, $(\star,2)$, $(\star,3)$, $(\star,1,1)$, $(\star,1,2)$, $(\star,1,3)$, $(\star,2,1)$, $(\star,3,1)$, $(1,\star,1)$, $(1,1,4)$, $(1,2,2)$, $(\star,1,1,1)$, $(\star,1,1,2)$, $(\star,2,1,1)$, $(1,\star,1,1)$, $(1,1,2,1)$, and $(\star,1,1,1,1)$ are weighted.

*(Note: $\widehat{n} \ge \widehat{m}$ means same length $t$ and coordinatewise $n_j \ge m_j$ for all $j$; $\star$ ranges over all positive integers $\mathbb{N}_{>0}$. A complete simple game with type composition $\widehat{n} = (n_1, \dots, n_t) \in \mathbb{N}_{>0}^t$ is given by Theorem `thm_characterization_cs` with $t$ strictly separated Isbell-desirability equivalence classes $N_1 \succ N_2 \succ \dots \succ N_t$, $|N_j| = n_j$, and is weighted iff there exist $w_1 \ge \dots \ge w_t \ge 0$ and $q > 0$ such that a coalition vector $a \in \prod_{j=1}^t \{0,\dots,n_j\}$ is winning iff $\sum_{j=1}^t w_j a_j \ge q$.)*

## Theorem
Conjecture 1 (and hence Corollary 2) is **TRUE** for all $t \ge 1$ and all type compositions $\widehat{n} \in \mathbb{N}_{>0}^t$.

## Proof Structure
The proof has five self-contained parts, with every finite computation verified with exact integer arithmetic (zero floating point) in [`verify.py`](verify.py) using [`certificates.json`](certificates.json):

1. **Case $t \ge 6$ and minimal non-weighted compositions $\mathcal{M}$.**
   - Every $\widehat{n}$ with $t \ge 6$ is non-weighted by Lemma 11 (`\label{lemma_many_types}` in `1401.1330v1`) and Lemma 8 (`\label{lemma_non_weighted_extension}`). In fact, writing $u_t = (1,0,1,0,\dots)$ and $\bar{u}_t = (0,1,0,1,\dots)$ of length $t-6$, the 5 SMW rows $S_0=(1,1,0,0,0,0,u_t)$, $S_1=(1,0,1,0,0,1,\bar{u}_t)$, $S_2=(1,0,0,1,1,0,u_t)$, $S_3=(0,1,1,1,0,0,\bar{u}_t)$, $S_4=(0,0,1,1,1,1,u_t)$ satisfy Theorem 2(a)(i)–(iv) for every $t \ge 6$ (pairwise incomparable already on the first $6$ coordinates; adjacent pairs $1,\dots,5$ separated on the first $6$ coords, $6 \succ 7$ by $S_1$, odd $j \ge 7$ by $S_0$, even $j \ge 8$ by $S_1$), while $L_1=(0,1,1,0,1,0,u_t)$ and $L_2=(1,0,0,1,0,1,u_t)$ are losing (each strictly fails a prefix sum $\le 6$ against every $S_i$), and $S_0 + S_4 = (1,1,1,1,1,1,2u_t) = L_1 + L_2$ certifies non-weightedness directly for all $t \ge 6$.
   - Every $\widehat{m} \in \mathcal{M}$ is non-weighted (exact integer Farkas certificates $(x, y)$ with $x, y \ge 0$, $\|x\|_1 = \|y\|_1 > 0$, $x\tilde{S} \le y\tilde{L}$ as in Lemma 7 are verified for all 18 games in `verify.py`), so every $\widehat{n} \ge \widehat{m}$ is non-weighted by Lemma 8 (`\label{lemma_non_weighted_extension}`).

2. **Exact complement check for $t \in \{1, 2, 3, 4, 5\}$.**
   Every $\widehat{n} \in \mathbb{N}_{>0}^t$ with $t \le 5$ that does not dominate any $\widehat{m} \in \mathcal{M}$ belongs to one of the 19 families in Corollary 2:
   - $t = 1$: $(\star)$.
   - $t = 2$: $(1,\star)$, $(\star,1)$, $(\star,2)$, $(\star,3)$.
   - $t = 3$: $(1,1,4)$, $(1,2,2)$, $(\star,1,1)$, $(\star,1,2)$, $(\star,1,3)$, $(\star,2,1)$, $(\star,3,1)$, $(1,\star,1)$.
   - $t = 4$: $(1,1,2,1)$, $(\star,1,1,1)$, $(\star,1,1,2)$, $(\star,2,1,1)$, $(1,\star,1,1)$.
   - $t = 5$: $(\star,1,1,1,1)$.
   *(Indeed: for $t=2$, excluding $n_1 \ge 2 \land n_2 \ge 4$ leaves $n_1 = 1$ or $n_2 \le 3$. For $t=3$, if $n_1 \ge 2$ then $(2,2,2)$ forces $n_2 = 1$ or $n_3 = 1$, and $(2,1,4),(2,4,1)$ force $n_3 \le 3$ or $n_2 \le 3$; if $n_1 = 1$, then $(1,1,5)$ forces $n_3 \le 4$ when $n_2 = 1$ [giving $(1,\star,1), (1,1,4)$ or inside $(\star,1,n_3)$], while $n_2 \ge 2$ and $(1,2,3),(1,3,2)$ force either $n_3 = 1$ [giving $(1,\star,1)$] or $(n_2, n_3) = (2,2)$ [giving $(1,2,2)$]. For $t=4$, if $n_1 \ge 2$ then $(2,3,1,1),(2,1,2,1),(1,2,1,2),(1,1,1,3)$ force $(n_2,n_3,n_4) \in \{(1,1,1),(1,1,2),(2,1,1)\}$ [since $n_2\ge 3 \Rightarrow \ge (2,3,1,1)$, $n_3\ge 2 \Rightarrow \ge (2,1,2,1)$, $n_2\ge 2 \land n_4\ge 2 \Rightarrow \ge (1,2,1,2)$, $n_4\ge 3 \Rightarrow \ge (1,1,1,3)$]; if $n_1 = 1$, $(1,2,2,1),(1,2,1,2),(1,1,2,2),(1,1,3,1),(1,1,1,3)$ force either $n_3=n_4=1$ [giving $(1,\star,1,1)$] or $(n_2,n_3,n_4) \in \{(1,1,2),(1,2,1),(2,1,1)\}$ [giving $(\star,1,1,2), (1,1,2,1), (\star,2,1,1)$]. For $t=5$, the four vectors $(1,2,1,1,1),(1,1,2,1,1),(1,1,1,2,1),(1,1,1,1,2)$ force $n_2=n_3=n_4=n_5=1$, i.e. $(\star,1,1,1,1)$.)*

3. **Threshold-function equivalence and strict-separation criterion.**
   Fix a type composition $\widehat{n}$ and a distinguished position $p \in \{1,\dots,t\}$ of size $n_\star := n_p \ge 1$. Let $F := \prod_{j \neq p} \{0,\dots,n_j\}$ be the finite set of fixed-part count vectors. For any complete simple game $G$ with type composition $\widehat{n}$, define for each $f \in F$:
   $$m(f) := \min\bigl\{a \in \{0,\dots,n_\star\} : (f_{<p}, a, f_{>p}) \text{ is winning}\bigr\},$$
   with the convention $m(f) := n_\star + 1$ if $(f_{<p}, n_\star, f_{>p})$ is losing. By monotonicity, $(f_{<p}, a, f_{>p})$ is winning iff $a \ge m(f)$.

   **Shift-order characterization.** $(f_{<p}, a, f_{>p}) \succeq (f'_{<p}, a', f'_{>p})$ iff every prefix sum before $p$ satisfies $\sum_{j=1}^k f_j \ge \sum_{j=1}^k f'_j$ ($1 \le k < p$) and $a - a' \ge \mathrm{mx}(f', f)$, where
   $$\mathrm{mx}(f', f) := \max_{p-1 \le k \le t-1} \Bigl(\sum_{j=1}^{p-1} (f'_j - f_j) + \sum_{j=p+1}^{k+1} (f'_j - f_j)\Bigr).$$
   Thus $G$ is shift-upper-closed iff for every ordered pair $(f', f)$ satisfying the pre-$p$ prefix inequalities, whenever $m(f') \le n_\star$ we have
   $$m(f) \le \max\bigl(0,\, m(f') + \mathrm{mx}(f', f)\bigr).$$
   In particular, for any $f \in F$ and any coordinate $j > p$ with $f_j < n_j$:
   - $(f_{<p}, a, f_{>p} + e_j) \succeq (f_{<p}, a, f_{>p})$, so $m(f + e_j) \le m(f)$;
   - $(f_{<p}, a+1, f_{>p}) \succeq (f_{<p}, a, f_{>p} + e_j)$, so $m(f) \le m(f + e_j) + 1$ (trivially if $m(f+e_j)=n_\star+1$, and otherwise by choosing $a=m(f+e_j)$).
   Hence $0 \le m(f) - m(f + e_j) \le 1$ for every $j > p$.

   **Equivalence of Theorem 2(a)(iii) and adjacent-swap separation.** For $t \ge 2$ and $1 \le j < t$, there exists an SMW vector $\widehat{s}$ with $s_j > 0$ and $s_{j+1} < n_{j+1}$ iff there exists a winning vector $a$ with $a_j > 0$, $a_{j+1} < n_{j+1}$ such that $a - e_j + e_{j+1}$ is losing.
   - ($\Rightarrow$) Take $a = \widehat{s}$; then $a - e_j + e_{j+1} \prec \widehat{s}$ is losing.
   - ($\Leftarrow$) Choose an SMW vector $\widehat{s} \preceq a$. Since $\widehat{s} \npreceq a' := a - e_j + e_{j+1}$, we must have $\sum_{\ell=1}^j \widehat{s}_\ell = \sum_{\ell=1}^j a_\ell$. If $\widehat{s}_j = 0$, then $\sum_{\ell=1}^j \widehat{s}_\ell = \sum_{\ell=1}^{j-1} \widehat{s}_\ell \le \sum_{\ell=1}^{j-1} a_\ell \le \sum_{\ell=1}^j a_\ell - 1$, contradiction; thus $\widehat{s}_j > 0$. If $\widehat{s}_{j+1} = n_{j+1}$, then since $a_{j+1} \le n_{j+1} - 1$, $\sum_{\ell=1}^{j+1} \widehat{s}_\ell = \sum_{\ell=1}^j a_\ell + n_{j+1} \ge \sum_{\ell=1}^{j+1} a_\ell + 1$, contradicting $\widehat{s} \preceq a$; thus $\widehat{s}_{j+1} < n_{j+1}$.
   Notice also that for $t \ge 2$, the trivial games $W = \emptyset$ and $W = 2^N$ have only $1$ equivalence class, so always $m(0) \ge 1$ and $m(f_{\max}) \le n_\star$.

   *(Note on $(\star)$ and $(1,\star)$: For $(\star)$, every non-trivial game has threshold $m \in \{1,\dots,n_1\}$ represented by $[m; 1]$; $W=\emptyset$ is represented by $[1; 0]$. For $(1,\star)$, a strict game has $1 \le m(0) \le n_2+1$ and $0 \le m(1) \le m(0)-2$ [since $m(1)=m(0)-1$ would make $(m(0),0)$ and $(m(0)-1,1)$ equivalent!], represented by $[m(0);\, m(0)-m(1),\, 1]$ with $m(0)-m(1) \ge 2 > 1$ and $q = m(0) \ge 2 > 0$.)*

4. **Finite Reduction Lemmas for the 11 Infinite One-Parameter Families (and $t=2$).**

   **Lemma A (Prefix-Star Reduction).** Let $\omega = (\star, n_2, \dots, n_t)$ ($t \ge 2$) and set $S := \sum_{j=2}^t n_j$. If every complete simple game with type composition $(n_\star, n_2, \dots, n_t)$ is weighted for all $1 \le n_\star \le S + 1$, then $\omega$ is weighted.

   *Proof.* Let $G$ be a complete simple game with type composition $(n_\star, n_2, \dots, n_t)$ and $n_\star > S + 1$, and let $m : F \to \{0,\dots,n_\star+1\}$ be its threshold function ($p=1$). Since $0 \le m(f) - m(f+e_j) \le 1$ for every $j \ge 2$, summing along a path from $0$ to $f$ gives $0 \le m(0) - m(f) \le S$ for all $f \in F$. Set $n'_\star := S + 1$, and define $c \in \mathbb{N}$ by
   $$c := \begin{cases} 0 & \text{if } m(0) \le S+1, \\ m(0) - (S+1) & \text{if } S+2 \le m(0) \le n_\star, \\ n_\star - (S+1) & \text{if } m(0) = n_\star + 1. \end{cases}$$
   Let $m'(f) := m(f) - c$.
   - In all three cases, $m'(f) \in \{0,\dots,n'_\star+1\}$, $m'(0) \ge 1$, $m'(f_{\max}) \le n'_\star$, and $m'(f) = n'_\star+1 \iff m(f) = n_\star+1$ (indeed, in cases 1 and 2 no $f$ attains $n_\star+1$ or $n'_\star+1$; in case 3, $m'(0) = S+2 = n'_\star+1$ and $m'(f) \ge 2$). Moreover, whenever $c \ge 1$, $m'(f) \ge 1$ for all $f \in F$ (in case 2, $m'(f) \ge m'(0) - S = 1$; in case 3, $m'(f) \ge m'(0) - S = 2$).
   - Shift-upper-closure and all adjacent-swap strict-separation witnesses transfer verbatim between $m$ and $m'$ (since $m$ and $m'$ differ by the constant $c$ and preserve both $m(f) \ge 1$ [when $c \ge 1$; identical when $c=0$] and $m(f) \le n_\star \iff m'(f) \le n'_\star$).
   - Thus $m'$ defines a complete simple game $G'$ with type composition $(S+1, n_2, \dots, n_t)$. By hypothesis, $G'$ admits a weighted representation $[q'; w'_1, w'_2, \dots, w'_t]$ with $w'_1 > w'_2 > \dots > w'_t \ge 0$ and $q' > 0$. Since $w'_1 > w'_2 \ge 0$, we may normalize so that $w'_1 = 1$. Setting $q := q' + c > 0$ and keeping $[q; 1, w'_2, \dots, w'_t]$ represents $G$:
     - For any $f$ with $m(f) \le n_\star$: $m'(f) \le n'_\star$ gives $m'(f) + \sum_{j\ge 2} w'_j f_j \ge q'$; adding $c$ gives $m(f) + \sum_{j\ge 2} w'_j f_j \ge q$.
     - For any $f$ with $m(f) = n_\star + 1$: we are in case 3, so $m'(f) = n'_\star + 1$ gives $n'_\star + \sum_{j\ge 2} w'_j f_j < q'$; adding $c = n_\star - n'_\star$ gives $n_\star + \sum_{j\ge 2} w'_j f_j < q$.
     - For any $f$ with $1 \le m(f) \le n_\star$: either $c=0$ (so $m'(f)=m(f)\ge 1$), or $c \ge 1$ (so $m'(f) \ge 1$ as shown above); either way $(m'(f)-1) + \sum_{j\ge 2} w'_j f_j < q'$, and adding $c$ gives $(m(f)-1) + \sum_{j\ge 2} w'_j f_j < q$.
     - Thus for every $a \in \{0,\dots,n_\star\}$ and $f \in F$, $a + \sum_{j\ge 2} w'_j f_j \ge q \iff a \ge m(f)$. $\square$

   *(Note: Lemma A applies directly to $(\star,1), (\star,2), (\star,3)$ [$S\le 3$], $(\star,1,1), (\star,1,2), (\star,2,1), (\star,1,3), (\star,3,1)$ [$S\le 4$], $(\star,1,1,1), (\star,1,1,2), (\star,2,1,1)$ [$S\le 4$], and $(\star,1,1,1,1)$ [$S=4$], reducing every one of them to $1 \le n_\star \le S+1 \le 5$!)*

   **Lemma B (Middle-Star Reduction).** Let $\omega = (1, \star, n_3, \dots, n_t)$ ($t \ge 3$) and set $S_B := \sum_{j=3}^t n_j$. If every complete simple game with type composition $(1, n_\star, n_3, \dots, n_t)$ is weighted for all $1 \le n_\star \le 3S_B + 3$, then $\omega$ is weighted.

   *Proof.* Let $G$ be a complete simple game with type composition $(1, n_\star, n_3, \dots, n_t)$ and $n_\star > 3S_B + 3$. Write $B := \prod_{j=3}^t \{0,\dots,n_j\}$, $m_s(b) := m(s, b) \in \{0,\dots,n_\star+1\}$ for $s \in \{0,1\}, b \in B$, and set $M_0 := m_0(0)$, $M_1 := m_1(0)$. By the coordinate-step bound above, for each $s \in \{0,1\}$ and all $b \in B$:
   $$M_s - S_B \le m_s(b) \le M_s.$$
   Moreover, $m_1(b) \le m_0(b)$ for all $b$ (and $m_1(b) \le m_0(b) - 1$ whenever $m_0(b) \in [1, n_\star]$), so $\max_{s,b} m_s(b) = M_0$ and $\min_{s,b} m_s(b) = m_1(b_{\max})$. Define two cases:

   - **Case A: $M_0 - M_1 \le 2S_B + 1$.**
     Set $c := \max(0, m_1(b_{\max}) - 1)$, $m'_s(b) := m_s(b) - c$, and $n'_\star := M'_0 - \mathbf{1}_{M_0 = n_\star + 1}$, where $M'_s := M_s - c$.
     - Since $m'_1(b_{\max}) \in \{0,1\}$, we have $M'_1 \le 1 + S_B$ and $M'_0 \le M'_1 + 2S_B + 1 \le 3S_B + 2$, so $n'_\star \le 3S_B + 2$.
     - Check $n'_\star \ge 1$: if $c = 0$ and $M_0 = n_\star + 1$, then $n'_\star = n_\star \ge 1$; if $c = 0$ and $M_0 \le n_\star$, then $n'_\star = M_0 \ge 1$; if $c \ge 1$, then $m'_s(b) \ge 1$ for all $s, b$, and since $m_1(b_{\max}) \le n_\star$, if $M_0 = n_\star + 1$ then $M'_0 \ge 2$ (else $m_s(b) = n_\star+1$ for all $s,b$, impossible), so $n'_\star \ge 1$.
     - Both $m_s(b) \le n_\star \iff m'_s(b) \le n'_\star$ and (when $c \ge 1$) $m'_s(b) \ge 1$ hold for all $s, b$, so $m'$ defines a valid complete simple game $G'$ on $(1, n'_\star, n_3, \dots, n_t)$.
     - Given a representation $[q'; w'_1, 1, w'_3, \dots, w'_t]$ of $G'$ (normalized so $w'_2 = 1$, with $w'_1 > 1 > w'_3 > \dots > w'_t \ge 0$ and $q' > 0$), setting $q := q' + c > 0$ and keeping $[q; w'_1, 1, w'_3, \dots, w'_t]$ represents $G$ identically for all $a \in \{0,\dots,n_\star\}$.

   - **Case B: $M_0 - M_1 \ge 2S_B + 2$.**
     Here $m_0(b) \ge M_0 - S_B \ge S_B + 2 \ge 3$ for all $b$ (no bottom-clipping in $s=0$), and $m_1(b) \le M_1 \le M_0 - 2S_B - 2 \le n_\star - 2S_B - 1 < n_\star$ for all $b$ (no top-clipping in $s=1$). Set:
     $$c_1 := \max(0, m_1(b_{\max}) - 1) \ge 0, \qquad M'_1 := M_1 - c_1 \in [0, S_B + 1],$$
     $$M'_0 := M'_1 + 2S_B + 2 \in [2S_B + 2, 3S_B + 3], \qquad c_0 := M_0 - M'_0 = (M_0 - M_1) - (2S_B + 2) + c_1 \ge c_1 \ge 0,$$
     $$m'_s(b) := m_s(b) - c_s \quad (s \in \{0,1\}), \qquad n'_\star := M'_0 - \mathbf{1}_{M_0 = n_\star + 1}.$$
     - Then $2S_B + 1 \le n'_\star \le 3S_B + 3$ (so $n'_\star \le 6$ for $(1,\star,1)$ and $n'_\star \le 9$ for $(1,\star,1,1)$).
     - For every $b \in B$: $m'_1(b) \in [0, S_B+1] \subseteq [0, n'_\star - 1]$ (with $m'_1(b) \ge 1$ whenever $c_1 \ge 1$), and $m'_0(b) \in [S_B+2, M'_0]$ with $m'_0(b) \le n'_\star \iff m_0(b) \le n_\star$.
     - Shift-upper-closure holds: within each $s \in \{0,1\}$, $m_s$ is shifted by a constant $c_s$; between $s=0$ and $s=1$, every cross-inequality from $(0, b')$ to $(1, b)$ asks $m'_1(b) \le \max(0, m'_0(b') + \mathrm{mx})$, which holds with slack because the $k=1$ prefix term gives $\mathrm{mx}((0,b'), (1,b)) = \max_{k \ge 0}(-1 + \sum_{j=3}^{k+2}(b'_j - b_j)) \ge -1$, so $m'_0(b') + \mathrm{mx} \ge (M'_1 + S_B + 2) - 1 = M'_1 + S_B + 1 > M'_1 \ge m'_1(b)$. (No constraint exists from $s=1$ to $s=0$ since $0 < 1$.)
     - All adjacent-swap strict-separation witnesses transfer verbatim: for $1 \succ 2$, $b_{\max}$ satisfies $m_1(b_{\max}) < m_0(b_{\max})$ with $m_1(b_{\max}) \le n_\star - 1$ in both $G$ and $G'$; for $j \ge 2$, each $s \in \{0,1\}$ is shifted uniformly by $c_s$ preserving $[1, n_\star]$ membership.
     - Thus $m'$ defines a valid complete simple game $G'$ on $(1, n'_\star, n_3, \dots, n_t)$. By hypothesis, $G'$ admits a representation $[q'; w'_1, 1, w'_3, \dots, w'_t]$ with $w'_1 > 1 > w'_3 > \dots > w'_t \ge 0$ and $q' > 0$ (normalized so $w'_2 = 1$). Set
       $$q := q' + c_0 > 0, \qquad w_1 := w'_1 + (c_0 - c_1) \ge w'_1 > 1, \qquad w_j := w'_j \;\;(j \ge 2).$$
       Check every $(s, a, b)$ with $a \in \{0,\dots,n_\star\}$:
       - If $s = 0$ and $m_0(b) \le n_\star$: $m'_0(b) \in [1, n'_\star]$, so $m'_0(b) + w' \cdot b \ge q' > (m'_0(b)-1) + w' \cdot b$; adding $c_0$ yields $m_0(b) + w' \cdot b \ge q > (m_0(b)-1) + w' \cdot b$.
       - If $s = 0$ and $m_0(b) = n_\star + 1$: $M_0 = n_\star + 1$ and $m'_0(b) = n'_\star + 1$, so $n'_\star + w' \cdot b < q'$; adding $c_0 = n_\star - n'_\star$ yields $n_\star + w' \cdot b < q$.
       - If $s = 1$: since $m'_1(b) \le n'_\star$ always, $w'_1 + m'_1(b) + w' \cdot b \ge q'$, and adding $c_0$ gives $w_1 + m_1(b) + w' \cdot b = w'_1 + (c_0 - c_1) + (m'_1(b) + c_1) + w' \cdot b \ge q' + c_0 = q$. If $m_1(b) \ge 1$, then $m'_1(b) \ge 1$ (since $m'_1(b)=0 \iff m_1(b)=0$ by choice of $c_1$), so $w'_1 + (m'_1(b)-1) + w' \cdot b < q'$; adding $c_0$ gives $w_1 + (m_1(b)-1) + w' \cdot b < q$.
       Hence $[q; w_1, 1, w_3, \dots, w_t]$ represents $G$ identically. $\square$

5. **Exhaustive exact integer verification of all remaining finite cases.**
   By Lemmas A and B, it suffices to verify weightedness for the finite list of type compositions:
   - $t = 2$: $(n_\star, 1)$ ($n_\star \le 2$), $(n_\star, 2)$ ($n_\star \le 3$), $(n_\star, 3)$ ($n_\star \le 4$).
   - $t = 3, 4$ finite: $(1,1,4)$, $(1,2,2)$, $(1,1,2,1)$.
   - 9 prefix-star families: $(n_\star, \text{tail})$ for $1 \le n_\star \le \sum \text{tail} + 1$.
   - 2 middle-star families: $(1, n_\star, 1)$ for $1 \le n_\star \le 6$, and $(1, n_\star, 1, 1)$ for $1 \le n_\star \le 9$.

   `verify.py` (pure Python stdlib, zero floats) independently enumerates **every** strict complete simple game in all of these type compositions (yielding **1,644** games across **67** type compositions, **81,890** coalition vectors), cross-checks the enumerator against a completely independent shift-poset upper-set enumerator on **14** representative compositions, and verifies for every single game the exact integer weight vector `[q; w_1, ..., w_t]` in `certificates.json` (checking $q \ge 1$, $w_1 > w_2 > \dots > w_t \ge 0$, and $\sum_j w_j a_j \ge q \iff a$ winning across **all** coalition vectors $a \in \prod_{j=1}^t \{0,\dots,n_j\}$). $\square$

## Verification
Run `.venv/bin/python -B -W error -u targets/kurz-tautenhahn-1401.1330-weighted-types/verify.py`.
