# Counterexample to Seamone–Stevens (DMTCS 2013) Conjectures 3 and 4

**Claim refuted** (*DMTCS* `15:1`, 2013, pp. 15–28, `doi:10.46298/dmtcs.635`, `arXiv:1211.0463v1`, §3, journal p. 25 / PDF p. 11):

- **Conjecture 3:** If $G$ is a nice graph, then $\mathrm{s}^e_\sigma(G) = M_G$.
- **Conjecture 4:** If $G$ is a nice graph, then $\mathrm{ls}^e_\sigma(G) = M_G$.

## Primary Counterexample: $G = C_4$

Let $G = C_4$ with vertex set $V(C_4) = \{0, 1, 2, 3\}$ and edge set
$$E(C_4) = \{e_1, e_2, e_3, e_4\}, \qquad e_1 = \{0, 1\},\; e_2 = \{1, 2\},\; e_3 = \{3, 0\},\; e_4 = \{2, 3\}.$$

1. **Admissibility.** $C_4$ is simple, loopless, connected, and 2-regular. Its only component has 4 vertices, so no component is isomorphic to $K_2$; hence $C_4$ is **nice**.
2. **Value of $M_{C_4}$.** We have $n_1 = 0$, $n_2 = 4$, and $\Delta(C_4) = 2$. Thus
   $$M_{C_4} = \max\bigl\{\lceil n_1^{1/1} \rceil,\, \lceil n_2^{1/2} \rceil\bigr\} = \max\{0,\, \lceil 4^{1/2} \rceil\} = 2.$$
3. **Obstruction for $k = 2$.** Consider the total order on $E(C_4)$:
   $$e_1 \prec e_2 \prec e_3 \prec e_4.$$
   Under any edge weighting $w : E(C_4) \to \{1, 2\}$ (writing $w_i := w(e_i)$), the induced vertex sequences are:
   $$\begin{aligned}
   c(0) &= (w_1, w_3), \\
   c(1) &= (w_1, w_2), \\
   c(2) &= (w_2, w_4), \\
   c(3) &= (w_3, w_4).
   \end{aligned}$$
   Suppose for contradiction that $c(0), c(1), c(2), c(3)$ are pairwise distinct. Then $\{c(0), c(1), c(2), c(3)\} = \{1, 2\}^2$, so each value in $\{1, 2\}$ must appear as the **first** coordinate of **exactly two** vertex sequences. Since $c(0)$ and $c(1)$ both have first coordinate $w_1$, the remaining two sequences $c(2)$ and $c(3)$ must both have first coordinate $3 - w_1$, forcing $w_2 = w_3 = 3 - w_1$. That gives $c(0) = (w_1, w_3) = (w_1, w_2) = c(1)$, a contradiction.

   Hence no edge $2$-weighting distinguishes all vertices of $C_4$ under $e_1 \prec e_2 \prec e_3 \prec e_4$, so
   $$\mathrm{s}^e_\sigma(C_4) \ge 3 > 2 = M_{C_4}.$$

4. **Exact value $\mathrm{s}^e_\sigma(C_4) = 3$ and list consequence.**
   - Under the bad ordering $e_1 \prec e_2 \prec e_3 \prec e_4$, $(w_1, w_2, w_3, w_4) = (1, 1, 2, 3)$ yields $c(0) = (1, 2)$, $c(1) = (1, 1)$, $c(2) = (1, 3)$, $c(3) = (2, 3)$, all distinct.
   - Exhaustive check in [verify.py](verify.py) confirms that across all $4! = 24$ edge orderings of $C_4$, exactly $8$ fail for $k = 2$, $16$ succeed for $k = 2$ (hence $\mathrm{s}^e_{\sigma^*}(C_4) = 2 = M_{C_4}$), and all $24$ succeed for $k = 3$ (hence $\mathrm{s}^e_\sigma(C_4) = 3 > 2 = M_{C_4}$).
   - Because assigning every edge the identical list $\{1, 2\}$ specializes the list version to ordinary $2$-weightings,
     $$\mathrm{ls}^e_\sigma(C_4) \ge \mathrm{s}^e_\sigma(C_4) = 3 > 2 = M_{C_4},$$
     refuting **Conjecture 4** as well.

*(Bonus note on the typo in §2: p. 17 writes "ordering the elements according to $w(e_i) \prec w(e_j)$ if and only if $e_i \prec e_j$", meaning the weight of $e_i$ precedes the weight of $e_j$ in the sequence iff $e_i \prec e_j$, as unambiguously confirmed by Table 1 and eqs. (1)–(4) on pp. 17–18.)*

## Additional Counterexamples (Verified in `verify.py`)

Both are nice, simple, loopless graphs with $M_G = 2$ that admit no valid edge $2$-weighting under the listed ordering:

1. **Bowtie graph** ($5$ vertices, $6$ edges, degrees $[2, 2, 4, 2, 2]$, $n_2 = 4, n_4 = 1$, $M_G = 2$, connected):
   ordering $(0,1) \prec (1,2) \prec (0,2) \prec (2,3) \prec (2,4) \prec (3,4)$.
   *(Indeed, vertices $0, 1, 3, 4$ have degree $2$ and induced sequences $(w_1, w_3), (w_1, w_2), (w_4, w_6), (w_5, w_6)$: the same first-coordinate parity argument applies — $c(0), c(1)$ share first coordinate $w_1$, forcing $w_4 = w_5 = 3 - w_1$, which forces $c(3) = (w_4, w_6) = (w_5, w_6) = c(4)$, contradiction!)*
2. **$P_3 \cup K_3$** ($6$ vertices, $5$ edges, degrees $[1, 2, 1, 2, 2, 2]$, $n_1 = 2, n_2 = 4$, $M_G = 2$, disconnected, nice):
   ordering $(0,1) \prec (1,2) \prec (3,4) \prec (4,5) \prec (3,5)$.
   *(The degree-1 vertices $0, 2$ give $c(0) = (w_1), c(2) = (w_2)$, forcing $w_2 = 3 - w_1$. The degree-2 vertices have sequences $c(1) = (w_1, 3 - w_1)$, $c(3) = (w_3, w_5)$, $c(4) = (w_3, w_4)$, $c(5) = (w_4, w_5)$, which must exhaust $\{1, 2\}^2$. Since $c(3)$ and $c(4)$ share first coordinate $w_3$, the other two degree-2 sequences $c(1), c(5)$ must both have first coordinate $3 - w_3$, giving $w_1 = w_4 = 3 - w_3$. Since $c(3) \neq c(4)$, we have $w_5 = 3 - w_4 = w_3$. Then $c(1) = (3 - w_3, w_3) = (w_4, w_5) = c(5)$, a contradiction!)*

## Scope and Non-Claims

- **Settled:** Universal Conjectures 3 ($\mathrm{s}^e_\sigma(G) = M_G$) and 4 ($\mathrm{ls}^e_\sigma(G) = M_G$) for nice graphs are **disproved** via the verified finite counterexamples $C_4$, `bowtie`, and $P_3 \cup K_3$ (with exact values $\mathrm{s}^e_{\sigma^*}(C_4) = 2$, $\mathrm{s}^e_\sigma(C_4) = 3$, and $\mathrm{ls}^e_\sigma(C_4) \ge 3$).
- **Not claimed:** This note does not settle whether $\mathrm{s}^e_{\sigma^*}(G) = M_G$ holds for all nice graphs, does not address Conjectures 1–2 of Seamone–Stevens (2013), does not determine the exact value of $\mathrm{ls}^e_\sigma(C_4)$, and does not establish general additive-gap bounds or infinite counterexample families. The result is an internally audited written proof with exact computation, not external peer review and not formalized in Lean 4.

## Verification

Run `.venv/bin/python -B -W error -u targets/seamone-dmtcs635-seq-irreg-conj3/verify.py`.
