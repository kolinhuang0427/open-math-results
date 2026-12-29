# Counterexample to Conjecture 2 of Petrosyan & Khachatrian (`arXiv:1608.00904`)

## Disproved Statement
In *Further results on the deficiency of graphs* (`arXiv:1608.00904`, Section 4, `main.tex:L830–834`; *Discrete Appl. Math.* 226 (2017) 117–126, `doi:10.1016/j.dam.2017.04.005`), Petrosyan and Khachatrian conjecture:

> For any $q \in \mathbb{Z}_+$,
> $$w_{\mathrm{def}}\!\left(K_{2^{q+1}+1}\right) = W_{\mathrm{def}}\!\left(K_{2^{q+1}+1}\right) = 3 \cdot 2^q.$$

We disprove this conjecture at **$q = 2$** ($2 \in \mathbb{Z}_+$ under both $\{0,1,2,\dots\}$ and $\{1,2,\dots\}$ conventions), where $K_{2^{q+1}+1} = K_9$ and $3 \cdot 2^2 = 12$:

$$W_{\mathrm{def}}(K_9) \ge 13 > 12 = 3 \cdot 2^2.$$

## Proof

1. **Exact deficiency of $K_9$.**
   By the theorem of Giaro, Kubale, and Małafiejski (*Discrete Math.* 236 (2001) 131–143, cited in `arXiv:1608.00904`, `main.tex:L482–484`), $\mathrm{def}(K_{2n+1}) = n$ for every $n \in \mathbb{N}$ (the lower bound $\mathrm{def}(K_{2n+1}) \ge n$ also follows immediately from `Theorem 3.1` of Borowiecka-Olszewska, Drgas-Burchardt, and Hałuszczak, *Discrete Appl. Math.* 201 (2016) 24–37, quoted in `main.tex:L584–590`: for any odd-order graph $G$, $\mathrm{def}(G) \ge (2|E(G)| - (|V(G)|-1)\Delta(G))/2 = (2n(2n+1) - 4n^2)/2 = n$).
   For $n = 4$, this gives $\mathrm{def}(K_9) = 4$.

   *(Cross-check: in our explicit coloring below, $\mathrm{def}(K_9, \alpha) = 4$, confirming $\mathrm{def}(K_9) \le 4$ directly as well.)*

2. **Explicit proper $13$-edge-coloring $\alpha$ of $K_9$ with $\mathrm{def}(K_9, \alpha) = 4$.**
   Label $V(K_9) = \{0, 1, 2, 3, 4, 5, 6, 7, 8\}$ and define $\alpha : E(K_9) \to \{1, 2, \dots, 13\}$ by the symmetric matrix:

   |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | $S(v,\alpha)$ | $[\underline{S}, \overline{S}]$ | missing | $\mathrm{def}(v,\alpha)$ |
   |---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---|:---:|:---:|---:|
   | **0** | · | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | $\{1,2,3,4,5,6,7,8\}$ | $[1,8]$ | $\emptyset$ | 0 |
   | **1** | 1 | · | 5 | 4 | 2 | 9 | 3 | 8 | 7 | $\{1,2,3,4,5,7,8,9\}$ | $[1,9]$ | $\{6\}$ | 1 |
   | **2** | 2 | 5 | · | 7 | 3 | 10 | 4 | 9 | 6 | $\{2,3,4,5,6,7,9,10\}$ | $[2,10]$ | $\{8\}$ | 1 |
   | **3** | 3 | 4 | 7 | · | 8 | 6 | 9 | 5 | 10 | $\{3,4,5,6,7,8,9,10\}$ | $[3,10]$ | $\emptyset$ | 0 |
   | **4** | 4 | 2 | 3 | 8 | · | 7 | 5 | 6 | 9 | $\{2,3,4,5,6,7,8,9\}$ | $[2,9]$ | $\emptyset$ | 0 |
   | **5** | 5 | 9 | 10 | 6 | 7 | · | 8 | 11 | 13 | $\{5,6,7,8,9,10,11,13\}$ | $[5,13]$ | $\{12\}$ | 1 |
   | **6** | 6 | 3 | 4 | 9 | 5 | 8 | · | 10 | 11 | $\{3,4,5,6,8,9,10,11\}$ | $[3,11]$ | $\{7\}$ | 1 |
   | **7** | 7 | 8 | 9 | 5 | 6 | 11 | 10 | · | 12 | $\{5,6,7,8,9,10,11,12\}$ | $[5,12]$ | $\emptyset$ | 0 |
   | **8** | 8 | 7 | 6 | 10 | 9 | 13 | 11 | 12 | · | $\{6,7,8,9,10,11,12,13\}$ | $[6,13]$ | $\emptyset$ | 0 |

3. **Verification of all conditions:**
   - **Symmetry / well-definedness:** Every unordered pair $\{i,j\}$ ($0 \le i < j \le 8$) receives a unique color $\alpha(ij) \in \{1, \dots, 13\}$ (all 36 edges colored).
   - **Properness:** Every row contains 8 distinct integers in $\{1, \dots, 13\}$, so no two incident edges share a color.
   - **Surjectivity (proper $13$-edge-coloring):** Every color $c \in \{1, \dots, 13\}$ appears at least once (color counts across the 36 edges: `1:1, 2:2, 3:3, 4:3, 5:4, 6:4, 7:4, 8:4, 9:4, 10:3, 11:2, 12:1, 13:1`; sum $= 36$). In particular, color $1$ appears on $\{0,1\}$, color $12$ appears on $\{7,8\}$, and color $13$ appears on $\{5,8\}$.
   - **Total deficiency:**
     $$\mathrm{def}(K_9, \alpha) = \sum_{v=0}^{8} \mathrm{def}(v, \alpha) = 0 + 1 + 1 + 0 + 0 + 1 + 1 + 0 + 0 = 4 = \mathrm{def}(K_9).$$
   - **Conclusion:** Since $K_9$ admits a proper $13$-edge-coloring of minimum deficiency $\mathrm{def}(K_9) = 4$, by definition of $W_{\mathrm{def}}$ (`main.tex:L210–212`),
     $$W_{\mathrm{def}}(K_9) \ge 13 > 12 = 3 \cdot 2^2.$$
     This refutes the conjecture for $q = 2$.

4. **Note on `pendant edges` reformulation:** Attaching one pendant edge at each of vertices $1$ (color $6$), $2$ (color $8$), $5$ (color $12$), and $6$ (color $7$) yields a graph $H$ with $4 = \mathrm{def}(K_9)$ attached pendant edges admitting a proper interval $13$-edge-coloring (all 13 colors used, every vertex spectrum an unbroken interval).

5. **Machine verification:** [verify.py](verify.py) independently checks well-definedness, symmetry, properness, surjectivity onto $\{1,\dots,13\}$, exact color counts, per-vertex spectra and deficiencies, the pendant-edge interval-coloring reformulation, the lower-bound formula from `Theorem 3.1` for $K_9$, and negative controls (mutating an edge color to break properness, surjectivity, or deficiency is rejected). Runs with zero floats and standard library only.
