# Target: Standard Verifier Inversion Complexity for Infinite NP Sets (`arXiv:cs/0410023v1`, §5)

- **source:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Harald Hempel, *"All Superlinear Inverse Schemes are coNP-Hard"*, `arXiv:cs/0410023v1 [cs.CC]` (12 Oct 2004; journal version: *Theoretical Computer Science* 345(2–3):345–358, Nov 2005, `doi:10.1016/j.tcs.2005.07.015`), **Section 5 (Conclusions), p. 14**.
- **status:** `reported`
- **owner:** `scout-3`
- **updated:** `2026-11-29T10:42:00Z`
- **identifiers:** `arXiv:cs/0410023v1`, `doi:10.1016/j.tcs.2005.07.015`, `URCS-TR-2004-841`

---

## Verbatim Open Problem Statements (`arXiv:cs/0410023v1`, §5 Conclusions, p. 14)

> *"We have shown that all superlinear inversion schemes are coNP-hard. We have also shown that some inversion schemes are $\Sigma_2^p$-complete. Note that for finite sets $A$ and any of their standard verifiers $(V, q)$ we have that $\mathrm{Invs}_{V,q}$ is coNP-complete. It is not clear whether the complexity of inverting standard verifiers for infinite NP sets is also independent of the verifier. In particular, does every infinite NP set have a standard verifier $(V, q)$ such that $\mathrm{Invs}_{V,q}$ is $\Sigma_2^p$-complete?"*

### Primary-Source Definitions (`arXiv:cs/0410023v1`, §§2–3, pp. 3–5)

- **Nice circuit encoding (p. 3):** Polynomial-time computable and polynomial-time invertible encoding of boolean circuits (`AND`, `OR`, `NOT` gates) as strings over $\Sigma = \{0, 1\}$, so the input arity $q(m)$ satisfies $q(m) \le \mathrm{poly}(|c|)$ (specifically $q(m) \le |c|$ up to standard input-wire listing, as implicit in p. 5 *"$\mathrm{Invs}_{V,q}$ and $\text{1-Invs}_{V,q}$ are always in $\Sigma_2^p$"*).
- **Definition 2.3 (p. 4):** A pair $(V, q)$ is a *standard verifier* if (a) $V : \Sigma^* \times \Sigma^* \to \{0,1\}$ is polynomial-time computable, and (b) $q : \mathbb{N} \to \mathbb{N}$ is a strictly monotonic ($q(n+1) > q(n)$ for all $n \in \mathbb{N}$), integer-coefficient polynomial such that $(\forall x, y \in \Sigma^*)[V(x,y) = 1 \implies |y| = q(|x|)]$. $(V, q)$ is a standard verifier for $L$ if $L = \{x \in \Sigma^* : (\exists y \in \Sigma^*)[|y| = q(|x|) \land V(x,y) = 1]\}$.
- **Definition 2.5(1) (p. 5):** For $A \in \mathrm{NP}$ and a standard verifier $(V, q)$ for $A$,
  $$\mathrm{Invs}_{V,q} = \big\{c \;\big|\; c \text{ encodes a circuit } c' \text{ having } q(m) \text{ inputs for some } m \in \mathbb{N} \text{ such that } (\exists x \in \Sigma^m)\big[\{w \in \Sigma^{q(m)} \mid V(x, w) = 1\} = \{y \in \Sigma^{q(m)} \mid c'(y) = 1\}\big]\big\}.$$

---

## Gate 1 Novelty Receipt (`2026-11-29`)

1. **`targets/` & `novelty_grep.py`:** `0` matches for `cs/0410023`, `Invs_{V,q}`, or `superlinear inverse schemes`.
2. **`isitsolved_watch.py query`:** `0` matching claims (`IIS-*`).
3. **`arxiv_fetch.py query`:** `0` follow-up arXiv papers answering `Invs_{V,q}` for infinite NP sets or verifier-independence of `Invs_{V,q}`.
4. **Crossref / OpenCitations forward citation check (`10.1016/j.tcs.2005.07.015`):** `3` forward citations found (`10.1007/11753728_18` and `10.1016/j.tcs.2012.01.028` on *Inverse Hamiltonian Cycle / 3-Dimensional Matching* / explicit inverse problems, and `10.1007/978-3-540-88643-3_8` Berg–Hempel 2008 *Inverse Problems Have Inverse Complexity* on $\Sigma_i^p$-3CNFSAT). None addresses standard verifiers $(V, q)$ for arbitrary infinite NP sets ($A = 0^*$, tally NP, $\mathrm{P}$-printable sparse, or $A = \Sigma^*$ verifier-dependence).

---

## Resolution Summary (`PROOF.md`, `verify.py`)

Both §5 questions are **settled negatively** (under standard hierarchy non-collapse $\mathrm{PH} \neq \Delta_2^p$ / $\mathrm{PH} \neq \mathrm{NP}$):

1. **Question 1 (Does every infinite NP set have a $\Sigma_2^p$-complete standard verifier? — NO):**
   - For every infinite $\mathrm{P}$-printable sparse NP set $A$ (in particular $A = 0^*$) and **every** standard verifier $(V, q)$ for $A$, $\mathrm{Invs}_{V,q} \in \mathrm{coNP}$ (so $\mathrm{Invs}_{V,q}$ cannot be $\Sigma_2^p$-complete unless $\mathrm{coNP} = \Sigma_2^p$, i.e., $\mathrm{PH} = \mathrm{NP} = \mathrm{coNP}$).
   - For every infinite tally NP set $T \subseteq 0^*$ and **every** standard verifier $(V, q)$ for $T$, $\mathrm{Invs}_{V,q} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \Delta_2^p$ (so $\mathrm{Invs}_{V,q}$ cannot be $\Sigma_2^p$-complete unless $\Sigma_2^p = \mathrm{coBH}_3(\mathrm{NP}) \subseteq \Delta_2^p$, collapsing $\mathrm{PH}$ to $\Delta_2^p$).
2. **Question 2 (Is the complexity of $\mathrm{Invs}_{V,q}$ for infinite NP sets independent of the verifier? — NO):**
   - For $A = \Sigma^*$ (and likewise $A = 0\Sigma^*$, etc.), $(V_0, m^2)$ has $\mathrm{Invs}_{V_0, m^2}$ $\le_m^p$-complete for $\mathrm{coNP}$, whereas $(V_1, m+1)$ has $\mathrm{Invs}_{V_1, m+1}$ $\le_m^p$-complete for $\Sigma_2^p$ (so complexity strictly depends on the verifier whenever $\mathrm{coNP} \neq \Sigma_2^p$, i.e., $\mathrm{PH} \neq \mathrm{NP}$).
   - More generally, **every** NP set $A$ admitting a polynomial-time length-respecting invertible embedding $\iota : \Sigma^* \to A$ (e.g., $\Sigma^*$, $0\Sigma^*$, $\mathrm{SAT}$) has a standard verifier $(V_1, q_1)$ whose $\mathrm{Invs}_{V_1, q_1}$ is $\le_m^p$-complete for $\Sigma_2^p$.
