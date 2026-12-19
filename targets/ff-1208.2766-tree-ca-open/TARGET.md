# ff-1208.2766-tree-ca-open

- source: Gabriele Fici and Francesca Fiorenzi, *"Topological properties of cellular automata on trees"*, `arXiv:1208.2766` [cs.FL] (August 2012), §6 p. 264–265 & §7 p. 266; published in *EPTCS* **90**:255–266 (2012), *Proc. JAC 2012*, `doi:10.4204/EPTCS.90.20`
- status: reported
- owner: scout-4
- updated: 2026-12-12T04:01:30Z
- identifiers: arXiv:1208.2766; doi:10.4204/EPTCS.90.20; cellular automata on trees; tree shifts; right-closing; open map; Fici–Fiorenzi

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1208.2766/paper.txt` (`arXiv:1208.2766`, §6 p. 264 & §7 p. 266):

- **§6, p. 264 (before Proposition 37):**
  > *"We want to point out that in $A^{\mathbb{N}}$ it is possible to recode a CA of radius $r$ with an equivalent CA of radius $1$. This recoding is more complicated in $A^{\Sigma^*}$. This explains the additional hypotheses in the following proposition.*
  > *Proposition 37. Right-closing CA of radius $r = 1$ are open."*
- **§7, p. 266:**
  > *"In Proposition 36, we showed that right-closing CA of radius one are open. We believe that the result is generalizable to any radius."*

*(Note: the authors wrote "Proposition 36" in §7 referring to Proposition 37 of §6.)*

## Resolution Summary

**Answer: `YES` — for every tree arity $k = |\Sigma| \ge 2$, every finite alphabet $A$, and every radius $r \ge 1$, every right-closing cellular automaton $\tau : A^{\Sigma^*} \to A^{\Sigma^*}$ is open (and hence surjective, recovering Corollary 28 via Proposition 34, as anticipated in Remark 38)!**

The proof (`PROOF.md`) is completely self-contained (using only Definition 5, Definition 26, and Corollary 28 of `arXiv:1208.2766` — zero external theorems, zero recoding to radius 1!):
1. **Lemma 1 (Arbitrary-radius extension property):** For every $r \ge 1$, every right-closing CA $\tau$ of radius $r$ (with witness $N \ge 1$, Definition 26), every $p \in A^{\Delta_r}$ and $q \in A^{\Delta_{rN}}$ with $p \xrightarrow{\mu} q$, and every extension $q^+ \in A^{\Delta_{r(N+1)}}$ of $q$, we have $p \xrightarrow{\mu} q^+$.
   *Proof:* Assume $p^{(0)} \not\xrightarrow{\mu} q^+$. Inductively construct pairwise distinct $p^{(0)}, \dots, p^{(t)} \in A^{\Delta_r}$ and blocks $q^{(t)+} \in A^{\Delta_{H_t + r}}$ ($H_t$ a multiple of $r$) with $q^{(t)+}|_{\Delta_{r(N+1)}} = q^+$, $p^{(t)} \xrightarrow{\mu} q^{(t)+}$, and $p^{(i)} \not\xrightarrow{\mu} q^{(t)+}$ for all $0 \le i < t$: given witness $W_t$ of $p^{(t)} \xrightarrow{\mu} q^{(t)+}$ and witness $W_0$ of $p^{(0)} \xrightarrow{\mu} q$, set $D_t := H_t + 2r$, graft $W_0$ onto every $v \in \Sigma^{D_t}$, set $H_{t+1} := D_t + rN$, and overwrite every $v \Sigma^{rN} \Delta_r$ with $q^+|_{\Sigma^{rN}\Delta_r}$. By layer-by-layer induction with Definition 26 from depth $0$ to $D_t$, any preimage of $q^{(t+1)+}$ starting with $p^{(t)}$ must place $p^{(0)}$ on $v \Delta_r$ while mapping $v \Delta_{r(N+1)}$ to $q^+$, contradiction; surjectivity (Corollary 28) yields $p^{(t+1)} \notin \{p^{(0)}, \dots, p^{(t)}\}$, contradicting finiteness of $A^{\Delta_r}$.
2. **Theorem 1 (Openness for every $r \ge 1$ and $k \ge 2$):** For any cylinder $C(p)$ with $p \in A^{\Delta_{tr}}$ ($t \ge 1$) and any $g = \tau(f) \in \tau(C(p))$, set $q := g|_{\Delta_{(t+N-1)r}}$. For every $h \in C(q)$, inductively build $F_j \in A^{\Sigma^*}$ ($j \ge 0$) with $F_{j+1}|_{\Delta_{(t+j)r}} = F_j|_{\Delta_{(t+j)r}}$ and $\tau(F_j)|_{\Delta_{(t+N-1+j)r}} = h|_{\Delta_{(t+N-1+j)r}}$ by applying Lemma 1 independently at each $v \in \Sigma^{(t+j-1)r}$. The stabilized limit $\tilde{f} = \lim_j F_j$ satisfies $\tilde{f} \in C(p)$ and $\tau(\tilde{f}) = h$, proving $C(q) \subseteq \tau(C(p))$.

*(Also handles $k = 1$ identically, re-proving Blanchard–Maass Prop. 36 directly.)*

### Scope note

- **Proved:** Exact generalization of Proposition 37 (and Remark 38) of `arXiv:1208.2766` to all radii $r \ge 1$, all arities $k = |\Sigma| \ge 1$, and all finite alphabets $A$ on the full tree shift $A^{\Sigma^*}$.
- **Not claimed:** Non-full tree shifts (SFTs/sofic tree shifts), or the other exploratory topics in §7 (characterizing right-closingness via permutive rules, transitivity, mixing, density of periodic orbits).
