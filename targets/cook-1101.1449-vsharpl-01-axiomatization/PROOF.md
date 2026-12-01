# Equivalence of `0-1` and Binary Matrix-Powering Axioms for $V\#L$ over $VTC^0$

**Resolution:** **YES** — $VTC^0$ together with the `0-1` matrix-powering axiom ($V\#L_{01}$) proves the general binary-integer matrix-powering axiom of $V\#L$ (`arXiv:1101.1449v1`, Section 6 `conclusion.tex` `L69–79`). Thus $V\#L$ and $V\#L_{01}$ are identical $\mathcal{L}_A^2$-theories.

---

## 1. Setup and Exact Axiomatizations

Following `arXiv:1101.1449v1` (`old_theories.tex` `L450–506` and `new_theories.tex` `L271–359`):

- **Binary integers & matrices:** A signed binary integer $x$ is encoded by a string $U$ whose bit $U(0)$ is the sign ($1$ iff $x < 0$) and whose tail $\operatorname{intsize}(U)$ ($= \BinaryPart(U)$, bit $i \mapsto U(i+1)$) is the least-significant-bit-first unsigned binary representation of $|x|$, with canonical $0 = \varnothing$ and canonical representation of $1$ equal to `"01"` (i.e., $U(1)=1$, $U(j)=0$ for $j \neq 1$; written `"10"` MSB-first / $U=\{1\}$ in `interpret.tex` `L780–781`). An $n \times n$ integer matrix $X$ has entries $X^{[i][j]} = \Rowtwo(i, j, X)$ for $0 \le i,j < n$.
- **$\overline{VTC^0}$ (`Proposition p:bar`, `old_theories.tex` `L480–506`; `new_theories.tex` `L289–339`):** $\overline{VTC^0}$ is a universally axiomatized conservative extension of $VTC^0$ whose vocabulary $\mathcal{L}_{FTC^0}$ contains symbols for all $FAC^0$ and $FTC^0$ functions—in particular $\Row$, $\Rowtwo$, $\intsize$, canonical binary integer operations $+_\Z, -_\Z, \times_\Z$, iterated integer sum $\Sum_\Z$, identity matrix $ID_\Z(n)$, and integer matrix product $\ProdZ(n, A, B)$—and admits both $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ and $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-COMP}$. Furthermore, as noted in `interpret.tex` `L895–902`, $\overline{VTC^0}$ proves the commutative, associative, and distributive ring laws for $+_\Z$ and $\times_\Z$ (extending Section IX.3.6 of Cook–Nguyen 2010).
- **Binary vs. `0-1` axioms (`new_theories.tex` `L330–346`):**
  Let $\delta_{\PowSeqZ}(n, k, X, Y)$ be the $\Sigma_0^B(\mathcal{L}_{FTC^0})$ formula asserting that $Y$ encodes a sequence $[Y^{[0]}, Y^{[1]}, \dots, Y^{[k]}]$ of $n \times n$ canonical binary integer matrices (with all non-entry padding bits $0$) satisfying
  $$Y^{[0]} = ID_\Z(n) \;\wedge\; \forall r < k \;\big( Y^{[r+1]} = \ProdZ(n, X, Y^{[r]}) \big),$$
  and let $\delta'_{\PowSeqZ}(n, k, X, Y)$ be its $\overline{VTC^0}$-equivalent $\Sigma_1^B(\LtwoA)$ translation. Let $t(n, k, X)$ be a polynomial $\LtwoA$-bounding term for the canonical matrix-power sequence (Section 3, Lemma 4 below).
  - $V\#L$ is $VTC^0 + \forall n,k,X\;\exists Y \le t(n,k,X)\;\delta'_{\PowSeqZ}(n,k,X,Y)$.
  - $V\#L_{01}$ is $VTC^0$ plus the same axiom restricted to `0-1` matrices $M$ (every entry $M^{[u][v]}$ equals $0 = \varnothing$ or $1 = \{1\}$):
    $$\mathrm{Ax}_{01} \;:\equiv\; \forall N, K, M \;\big( \mathrm{is01Mat}(N, M) \supset \exists W \le t(N, K, M)\;\delta'_{\PowSeqZ}(N, K, M, W) \big).$$

Clearly $V\#L \vdash \mathrm{Ax}_{01}$. By Proposition `p:bar`(1) (conservativity of $\overline{VTC^0}$ over $VTC^0$) and `Theorem 9.33(b)` of Cook–Nguyen (`new_theories.tex` `L337–339`), to prove $V\#L_{01} \vdash V\#L$ it suffices to work inside $\overline{VTC^0} + \forall N,K,M\,(\mathrm{is01Mat}(N,M) \supset \exists W \le t(N,K,M)\,\delta_{\PowSeqZ}(N,K,M,W))$ and construct, for any given $n, k, X$, a string $Y \le t(n,k,X)$ provably satisfying $\delta_{\PowSeqZ}(n,k,X,Y)$.

---

## 2. Elementary Matrix-Product Algebra in $\overline{VTC^0}$

All induction formulas below use only terms in $\mathcal{L}_{FTC^0}$ and bounded number quantifiers, hence are $\Sigma_0^B(\mathcal{L}_{FTC^0})$ formulas.

**Lemma 1 (Iterated Sum & $\ProdZ$ Ring Laws in $\overline{VTC^0}$).**
Using $+_\Z, \times_\Z$ ring laws (which hold for canonical equality $=_\Z$, agreeing with string equality $=$ on canonical outputs of $+_\Z, \times_\Z, \Sum_\Z, \ProdZ$) and Cook–Nguyen's $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ characterization $\Sum_\N(0, A) = 0$ and $\Sum_\N(r+1, A) = \Sum_\N(r, A) +_\N A^{[r]}$ (`parityLnumberL.tex` `L514–541`), $\overline{VTC^0}$ proves for all lengths $N, R \in \mathbb{N}$:
1. *(Unrolling $\Sum_\Z$)* $\Sum_\Z(0, A) = 0$ and $\Sum_\Z(r+1, A) = \Sum_\Z(r, A) +_\Z A^{[r]}$ (splitting on the sign of $A^{[r]}$ into `PosList`/`NegList`).
2. *(Linearity & Scalar Distributivity)* $\Sum_\Z(N, (A^{[u]} +_\Z B^{[u]})_{u<N}) = \Sum_\Z(N, A) +_\Z \Sum_\Z(N, B)$ and $c \times_\Z \Sum_\Z(N, A) = \Sum_\Z(N, (c \times_\Z A^{[u]})_{u<N})$, each by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on the prefix length $r \le N$.
3. *(Double-Sum Swap / Fubini)* For any $R \times N$ integer array $Z$,
   $$\Sum_\Z\Big(R,\; \big(\Sum_\Z(N, Z^{[u]})\big)_{u < R}\Big) = \Sum_\Z\Big(N,\; \big(\Sum_\Z(R, (Z^{[u][v]})_{u < R})\big)_{v < N}\Big),$$
   by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $r \le R$ using (1) and (2).
4. *(Matrix Identity & Associativity)* For any $N \times N$ integer matrices $A, B, C$:
   - $\ProdZ(N, ID_\Z(N), A) =_\Z A =_\Z \ProdZ(N, A, ID_\Z(N))$ (all off-diagonal terms in the sum vanish by $0 \times_\Z a = 0$);
   - $\ProdZ(N, A, \ProdZ(N, B, C)) = \ProdZ(N, \ProdZ(N, A, B), C)$, by expanding the $(i, j)$-entry and applying (2), associativity of $\times_\Z$, and (3) to swap $\sum_{u < N} \sum_{v < N}$ to $\sum_{v < N} \sum_{u < N}$. $\square$

*(Equality note: $\ProdZ$ always writes canonical binary integers into all $(i,j)$ slots and $0$ in non-entry slots, so $=_\Z$ on entries implies literal string equality $=$ between $\ProdZ$ outputs.)*

---

## 3. Explicit `AC^0` Layered `0-1` Reduction and Proof in $\overline{VTC^0}$

Handle trivial bounds first in $V^0 \subseteq \overline{VTC^0}$: if $n = 0$ then $Y = \varnothing$ (no entries) satisfies $\delta_{\PowSeqZ}$; if $k = 0$ then $Y = [ID_\Z(n)]$ is $FAC^0$-definable and satisfies $\delta_{\PowSeqZ}(n, 0, X, Y)$. Assume henceforth $n \ge 1, k \ge 1$.

Let $m := |X| + 1 \ge 1$ (an $\LtwoA$ number term; by axiom **L1**, every entry bit satisfies $\intsize(X^{[i][j]})(b) = 0$ for all $b \ge m$). Let $L := m + 1 \ge 2$ and $K := k \cdot L$.

### Step 1: Signed $2n \times 2n$ Nonnegative Split $\widetilde{X}$
Define in $FAC^0$ the $2n \times 2n$ nonnegative $m$-bit matrix $\widetilde{X}$ by decomposing each entry of $X$ into nonnegative magnitude parts $X^+_{ij}, X^-_{ij}$:
$$X^+_{ij} := \begin{cases} \intsize(X^{[i][j]}) & \text{if } \neg X^{[i][j]}(0), \\ 0 & \text{otherwise}, \end{cases}
\qquad
X^-_{ij} := \begin{cases} \intsize(X^{[i][j]}) & \text{if } X^{[i][j]}(0), \\ 0 & \text{otherwise}, \end{cases}
\qquad
\widetilde{X} := \begin{pmatrix} X^+ & X^- \\ X^- & X^+ \end{pmatrix}.$$
(Concretely, we store $\widetilde{X}$ as an array of canonical nonnegative integers with bit $b \in \{0,\dots,m-1\}$ of $\widetilde{X}_{p,q}$ written $\widetilde{x}_{p,q}^{(b)} \in \{0,1\}$.) By definition of $-_\Z$, $\overline{VTC^0}$ proves $X^{[i][j]} =_\Z X^+_{ij} -_\Z X^-_{ij}$. Moreover, letting $E_b$ be the $FAC^0$ string representing $2^b$ (bit $0$ is $0$, bit $b+1$ is $1$, all others $0$), $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $s \le m$ proves $E_0 = 1$, $E_s +_\Z E_s = E_{s+1}$, and
$$\widetilde{X}_{p,q} = \Sum_\Z\Big(m,\; \big(\widetilde{x}_{p,q}^{(b)} \cdot E_b\big)_{b < m}\Big).$$

### Step 2: Explicit `FAC^0` `0-1` Directed Graph $M$ of Period $L = m + 1$
Set $N := 6nm$. Partition $\{0, \dots, N-1\}$ explicitly (via $FAC^0$ index arithmetic) into three families across layers $0, 1, \dots, m \pmod{m+1}$:
- **Layer $0$ (`S`-nodes, $2n$ vertices):** $S_p$ for $0 \le p < 2n$.
- **Layers $1, \dots, m$ (`D`-ladder nodes, $4nm$ vertices):** $D_{p, t, c}$ for $0 \le p < 2n$, $1 \le t \le m$, $c \in \{0, 1\}$.
- **Layers $2, \dots, m$ (`T`-tail nodes, $2n(m-1)$ vertices; empty if $m=1$):** $T_{q, s}$ for $0 \le q < 2n$, $2 \le s \le m$.

Note $2n + 4nm + 2n(m-1) = 6nm = N$. Define the `0-1` matrix $M$ ($N \times N$) in $FAC^0$ by setting $M^{[u][v]} = 1$ (string `"01"`, LSB-first) iff one of the following holds (and $0 = \varnothing$ otherwise):
1. $u = S_p$ and $v = D_{p, 1, c}$ ($0 \le p < 2n$, $c \in \{0,1\}$);
2. $u = D_{p, t, c}$ and $v = D_{p, t+1, c'}$ ($0 \le p < 2n$, $1 \le t \le m-1$, $c, c' \in \{0,1\}$);
3. $u = T_{q, s}$ and $v = T_{q, s+1}$ ($0 \le q < 2n$, $2 \le s \le m-1$, when $m \ge 2$);
4. $u = T_{q, m}$ and $v = S_q$ ($0 \le q < 2n$, when $m \ge 2$);
5. **Cross-edges (reading bits $\widetilde{x}_{p,q}^{(b)}$ for $0 \le b \le m-1$):**
   - if $b < m-1$ and $\widetilde{x}_{p,q}^{(b)} = 1$: $u = D_{p, b+1, 0}$ and $v = T_{q, b+2}$;
   - if $b = m-1$ and $\widetilde{x}_{p,q}^{(m-1)} = 1$: $u = D_{p, m, 0}$ and $v = S_q$.

Since $\mathrm{is01Mat}(N, M)$ holds, $\mathrm{Ax}_{01}$ produces a witness string $W \le t(N, K, M)$ satisfying $\delta_{\PowSeqZ}(N, K, M, W)$:
$$W^{[0]} = ID_\Z(N), \qquad \forall u < K \; \big( W^{[u+1]} = \ProdZ(N, M, W^{[u]}) \big).$$

### Step 3: Block-Composition and Exact Single-Period Evaluation
**Lemma 2 (Left/Right Commutation and Power Composition).** In $\overline{VTC^0}$:
1. By $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $u \le K$ using Lemma 1(4), $W^{[u]} = \ProdZ(N, W^{[u]}, ID_\Z(N))$ and for all $u < K$,
   $$W^{[u+1]} = \ProdZ(N, M, W^{[u]}) = \ProdZ(N, W^{[u]}, M).$$
   *(Base $u=0$: $M \cdot ID = M = ID \cdot M$; inductive step: $W^{[u+1]} \cdot M = (M \cdot W^{[u]}) \cdot M = M \cdot (W^{[u]} \cdot M) = M \cdot W^{[u+1]} = W^{[u+2]}$.)*
2. For every $r < k$, by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $t \le L$ using Lemma 1(4),
   $$W^{[rL + t]} = \ProdZ(N, W^{[t]}, W^{[rL]}).$$
   In particular, $W^{[(r+1)L]} = \ProdZ(N, W^{[L]}, W^{[rL]})$. $\square$

**Lemma 3 (One-Period Value $W^{[L]}_{S_p, \cdot}$).** For every $0 \le p < 2n$:
1. By $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $t \in \{1, \dots, m\}$, using $W^{[t+1]} = \ProdZ(N, W^{[t]}, M)$ (Lemma 2(1)) and Lemma 1(1), row $S_p$ of $W^{[t]}$ satisfies:
   - $W^{[t]}_{S_p, D_{p', t, c}} = [p' = p] \cdot E_{t-1}$ for all $0 \le p' < 2n, c \in \{0,1\}$ (step $t \to t+1$ adds the two incoming edges from $D_{p, t, 0}$ and $D_{p, t, 1}$ giving $E_{t-1} +_\Z E_{t-1} = E_t$);
   - $W^{[t]}_{S_p, T_{q, t}} = \Sum_\Z(t-1, (\widetilde{x}_{p,q}^{(b)} \cdot E_b)_{b < t-1})$ for all $2 \le t \le m$ and $0 \le q < 2n$ (step $t \to t+1$ sums the single edge from $T_{q,t}$ and the cross-edge from $D_{p,t,0}$ of weight $E_{t-1} \cdot \widetilde{x}_{p,q}^{(t-1)}$);
   - $W^{[t]}_{S_p, v} = 0$ for every vertex $v$ outside layer $t$.
2. Taking one further step $t = m \to L = m+1$ yields, for all $0 \le q < 2n$ (whether $m=1$ with no $T$-nodes, or $m \ge 2$ summing $T_{q,m} \to S_q$ and $D_{p,m,0} \to S_q$):
   $$W^{[L]}_{S_p, S_q} = \Sum_\Z\Big(m,\; \big(\widetilde{x}_{p,q}^{(b)} \cdot E_b\big)_{b < m}\Big) = \widetilde{X}_{p,q}, \qquad \text{and } W^{[L]}_{S_p, v} = 0 \text{ for all } v \notin \{S_0, \dots, S_{2n-1}\}. \quad \square$$

### Step 4: Extraction of $Y = \PowSeqZ(n, k, X)$ and Polynomial Bound
For each $0 \le r \le k$, define the $2n \times 2n$ submatrix $Z^{[r]}_{p, q} := W^{[rL]}_{S_p, S_q}$. By Lemma 2(2) and Lemma 3(2), since row $S_p$ of $W^{[L]}$ vanishes outside $\{S_0, \dots, S_{2n-1}\}$, we have
$$Z^{[0]} = ID_\Z(2n), \qquad \forall r < k \;\big( Z^{[r+1]} = \ProdZ(2n, \widetilde{X}, Z^{[r]}) \big).$$
By $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $r \le k$, the block symmetry of $\widetilde{X} = \begin{pmatrix} X^+ & X^- \\ X^- & X^+ \end{pmatrix}$ propagates to $Z^{[r]}$:
$$Z^{[r]}_{i, j} = Z^{[r]}_{n+i, n+j} \quad \text{and} \quad Z^{[r]}_{i, n+j} = Z^{[r]}_{n+i, j} \qquad (\forall 0 \le i, j < n).$$
Define $Y$ by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-COMP}$ as the canonical array of $k+1$ matrices of dimension $n \times n$ (with all non-entry bits $0$) whose entries are
$$Y^{[r]}_{ij} := Z^{[r]}_{i,j} -_\Z Z^{[r]}_{i, n+j} \qquad (0 \le r \le k,\; 0 \le i, j < n).$$
Then $Y^{[0]}_{ij} = ID_\Z(2n)_{i,j} -_\Z ID_\Z(2n)_{i, n+j} = ID_\Z(n)_{ij}$, and for every $r < k$, using $+_\Z, \times_\Z$ ring laws and Lemma 1(2):
$$\begin{aligned}
Y^{[r+1]}_{ij} &= \sum_{s=0}^{n-1} \Big( X^+_{is} Z^{[r]}_{s,j} + X^-_{is} Z^{[r]}_{n+s,j} \Big) -_\Z \sum_{s=0}^{n-1} \Big( X^+_{is} Z^{[r]}_{s,n+j} + X^-_{is} Z^{[r]}_{n+s,n+j} \Big) \\
&= \sum_{s=0}^{n-1} \big(X^+_{is} -_\Z X^-_{is}\big) \times_\Z \big(Z^{[r]}_{s,j} -_\Z Z^{[r]}_{s,n+j}\big)
= \sum_{s=0}^{n-1} X^{[i][s]} \times_\Z Y^{[r]}_{s,j} = \ProdZ(n, X, Y^{[r]})_{ij}.
\end{aligned}$$
Hence $\delta_{\PowSeqZ}(n, k, X, Y)$ holds.

**Lemma 4 (Polynomial Length Bound $|Y| \le t(n,k,X)$).** Since $+_\Z$ produces canonical minimal-length strings without trailing redundant zeros, an explicit $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $r \le k$ shows every entry satisfies $|\intsize(Y^{[r]}_{ij})| \le 1 + r \cdot (m + |n|)$: for $r=0$, $ID_\Z(n)$ entries are $0$ or $1$ with bit-length $\le 1$; for the step $r \to r+1$, $|X^{[i][s]}| < 2^m$, $n < 2^{|n|}$, and $|Y^{[r]}_{sj}| < 2^{1 + r(m+|n|)}$ imply $|Y^{[r+1]}_{ij}| \le \sum_{s=0}^{n-1} |X^{[i][s]}|\cdot|Y^{[r]}_{sj}| < 2^{|n|} \cdot 2^m \cdot 2^{1 + r(m+|n|)} = 2^{1 + (r+1)(m+|n|)}$. Therefore $|Y|$ is bounded by a polynomial $\LtwoA$-term $t(n, k, X)$ matching `Definition d:VNumL`, completing the proof that $V\#L_{01} \vdash V\#L$. $\square$

---

## 4. Verification Summary

`verify.py` (strictly integer arithmetic; AST-verified zero floats, zero `/`, zero `random`) independently checks:
- **Suite 1:** Bit-string encodings (`+_\Z`, `-_\Z`, `\times_\Z`, `\Sum_\Z`, `\ProdZ`, `ID_\Z`), ring laws, Fubini double-sum swap, and associativity of $\ProdZ$ directly on LSB-first signed bit-strings.
- **Suite 2:** Exact `0-1` matrix construction $M$ ($N = 6nm$), `Ax_{01}` power-sequence recurrence, Lemma 2 left/right and block-period identities, Lemma 3 layer-by-layer invariant checks across all `t = 1..m+1`, and extracted $Y^{[r]} = X^r$ across edge cases (`n=0`, `k=0`, zero matrix `X=0`, non-canonical `-0` input, `m=1`, and signed multi-bit matrices up to `n=3, k=4`).
- **Suite 3:** Canonical entry bit-length bound $|\intsize(Y^{[r]}_{ij})| \le 1 + r(m + |n|)$ across all tested matrices and powers.
