# Proof: Neither Monotonic Modal Saturation Nor Neighbourhood Modal Saturation Implies the Other

**Target:** Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *"Neighbourhood Structures: Bisimilarity and Basic Model Theory"*, *LMCS* **5**(2:2):1–38 (2009), `doi:10.2168/LMCS-5(2:2)2009` (`arXiv:0901.4430v4`, `CC-BY-ND 2.0`), **§4.1, Remark 4.8 (VoR pp. 19–20)**.

We construct two monotonic neighbourhood models $\mathcal{M}_1$ and $\mathcal{M}_2$ over the fixed language $\mathrm{At} = \{p_j \mid j \in \omega\}$ (§2.2, Def. 2.4, VoR pp. 4–5) confirming both intuitions in Remark 4.8 (VoR p. 20):
- **Theorem 1:** $\mathcal{M}_1$ is monotonic and (neighbourhood) modally saturated, but **not** monotonic modally saturated (it violates `(m2-mon)`).
- **Theorem 2:** $\mathcal{M}_2$ is monotonic and monotonic modally saturated, but **not** (neighbourhood) modally saturated (the complement of a modally coherent neighbourhood fails to be modally compact).

---

## 1. Common Base Structure and Modal Compactness Lemma

Let $\mathbb{N} = \{0, 1, 2, \dots\}$. Set
$$C := \{c_k : k \in \mathbb{N}\} \cup \{c_\omega\}, \qquad S := \{a\} \cup C,$$
where all elements are pairwise distinct. Define the valuation $V : \mathrm{At} \to \mathcal{P}(S)$ by
$$V(p_k) := \{c_k\} \qquad \text{for all } k \in \mathbb{N}.$$
In particular, neither $a$ nor $c_\omega$ satisfies any proposition $p_k$. Both models $\mathcal{M}_1 = (S, \nu_1, V)$ and $\mathcal{M}_2 = (S, \nu_2, V)$ share $S$ and $V$, and satisfy $\nu_i(x) = \emptyset$ for all $x \in C$ ($i = 1, 2$).

**Lemma 1 (Stabilization and modal compactness of sets containing $c_\omega$).** *For any model $\mathcal{M} = (S, \nu, V)$ with $\nu(x) = \emptyset$ for all $x \in C$:*
1. *For every $\varphi \in \mathcal{L}$, letting $m_\varphi \in \mathbb{N}$ be strictly larger than every index $j$ such that $p_j$ occurs in $\varphi$ (e.g., $m_\varphi = 0$ if none), we have $\mathcal{M}, c_k \models \varphi \iff \mathcal{M}, c_\omega \models \varphi$ for all $k \ge m_\varphi$.*
2. *Every subset $A \subseteq S$ containing $c_\omega$ is modally compact in $\mathcal{M}$.*

*Proof.*
**(1)** By structural induction on $\varphi$:
- $\varphi = \bot$: false at both $c_k$ and $c_\omega$.
- $\varphi = p_j$ (so $j < m_\varphi \le k$): both $c_k$ and $c_\omega$ refute $p_j$ (since $V(p_j) = \{c_j\}$ and $c_k, c_\omega \neq c_j$).
- $\varphi = \neg\psi$ or $\varphi = \psi_1 \wedge \psi_2$: immediate from the induction hypothesis (any strict upper bound $m_\varphi$ on atomic indices in $\varphi$ is also a strict upper bound for $\psi$, respectively for both $\psi_1$ and $\psi_2$).
- $\varphi = \Box\psi$: since $\nu(c_k) = \emptyset = \nu(c_\omega)$, both $c_k$ and $c_\omega$ refute $\Box\psi$.

**(2)** Let $A \subseteq S$ with $c_\omega \in A$, and let $\Psi \subseteq \mathcal{L}$ be finitely satisfiable in $A$. If $\mathcal{M}, c_\omega \models \psi$ for all $\psi \in \Psi$, then $\Psi$ is satisfied at $c_\omega \in A$. Otherwise, pick $\psi^* \in \Psi$ with $\mathcal{M}, c_\omega \not\models \psi^*$. By part (1), $\mathcal{M}, c_k \not\models \psi^*$ for all $k \ge m_{\psi^*}$, so
$$F := A \cap \llbracket \psi^* \rrbracket^{\mathcal{M}} \subseteq \{a\} \cup \{c_0, \dots, c_{m_{\psi^*} - 1}\}$$
is finite. If no $x \in F$ satisfied all of $\Psi$, then for each $x \in F$ we could choose $\psi_x \in \Psi$ with $\mathcal{M}, x \not\models \psi_x$; the finite subset $\Psi_0 := \{\psi^*\} \cup \{\psi_x : x \in F\} \subseteq_\omega \Psi$ would have no satisfying state in $A$ (any state satisfying $\psi^*$ lies in $F$ and hence fails $\psi_x$; if $F = \emptyset$, then $\{\psi^*\}$ itself fails in $A$), contradicting finite satisfiability of $\Psi$ in $A$. Hence some $x \in F \subseteq A$ satisfies all of $\Psi$. $\square$

---

## 2. Theorem 1: Neighbourhood Modal Saturation $\not\Rightarrow$ Monotonic Modal Saturation

Define $\mathcal{M}_1 = (S, \nu_1, V)$ by setting $\nu_1(x) := \emptyset$ for all $x \in C$ and
$$\nu_1(a) := \{U \subseteq S : c_\omega \in U \text{ and } C \setminus U \text{ is finite}\}.$$

*Monotonicity:* For $x \in C$, $\nu_1(x) = \emptyset$ is trivially upward-closed. If $U \in \nu_1(a)$ and $U \subseteq U' \subseteq S$, then $c_\omega \in U \subseteq U'$ and $C \setminus U' \subseteq C \setminus U$ is finite, so $U' \in \nu_1(a)$.

*Neighbourhood modal saturation:* Let $s \in S$ and $U \in \nu_1(s)$. Then necessarily $s = a$. Since $c_\omega \in U$, Lemma 1(2) implies $U$ is modally compact. Moreover, $S \setminus U \subseteq \{a\} \cup (C \setminus U)$ is finite, hence modally compact (§4.1, Def. 4.4, VoR p. 19). Thus $\mathcal{M}_1$ is (neighbourhood) modally saturated (for *every* neighbourhood, not merely modally coherent ones).

*Failure of `(m2-mon)`:* Consider $\Psi := \{\neg p_k : k \in \mathbb{N}\} \subseteq \mathcal{L}$.
- For every finite subset $\Psi_0 \subseteq_\omega \Psi$, let $K_0 := \{k \in \mathbb{N} : \neg p_k \in \Psi_0\}$ (finite). Then $U_0 := \llbracket \bigwedge \Psi_0 \rrbracket^{\mathcal{M}_1} = S \setminus \{c_k : k \in K_0\}$ contains $c_\omega$ and satisfies $C \setminus U_0 = \{c_k : k \in K_0\}$ (finite), so $U_0 \in \nu_1(a)$ and $U_0 \subseteq \llbracket \bigwedge \Psi_0 \rrbracket^{\mathcal{M}_1}$.
- However, $\llbracket \bigwedge \Psi \rrbracket^{\mathcal{M}_1} = \{a, c_\omega\}$. Any $U \subseteq \{a, c_\omega\}$ satisfies $C \setminus U \supseteq \{c_k : k \in \mathbb{N}\}$ (infinite), so $U \notin \nu_1(a)$.

Therefore `(m2-mon)` fails at $s = a$, so $\mathcal{M}_1$ is not monotonic modally saturated. $\square$

---

## 3. Theorem 2: Monotonic Modal Saturation $\not\Rightarrow$ Neighbourhood Modal Saturation

Let $U_{\min} := \{c_{2k} : k \in \mathbb{N}\} \cup \{c_\omega\} \subseteq C$. Define $\mathcal{M}_2 = (S, \nu_2, V)$ by setting $\nu_2(x) := \emptyset$ for all $x \in C$ and
$$\nu_2(a) := \{U \subseteq S : U_{\min} \subseteq U\}.$$

*Monotonicity:* Clearly upward-closed for every $s \in S$.

*Monotonic modal saturation:*
- **`(m1-mon)`:** For $x \in C$, $\nu_2(x) = \emptyset$ is vacuous. For $s = a$, every $U \in \nu_2(a)$ contains $U_{\min}$ and hence contains $c_\omega$; by Lemma 1(2), $U$ is modally compact, so every $\Psi \subseteq \mathcal{L}$ finitely satisfiable in $U$ is satisfiable in $U$.
- **`(m2-mon)`:** For $x \in C$, taking $\Psi_0 = \emptyset$ shows there is no $X \in \nu_2(x) = \emptyset$, so the hypothesis is vacuous. For $s = a$, suppose that for every finite $\Psi_0 \subseteq_\omega \Psi$, there exists $X_0 \in \nu_2(a)$ with $X_0 \subseteq \llbracket \bigwedge \Psi_0 \rrbracket^{\mathcal{M}_2}$. In particular, for each $\psi \in \Psi$ (taking $\Psi_0 = \{\psi\}$), there is $X_\psi \in \nu_2(a)$ with $U_{\min} \subseteq X_\psi \subseteq \llbracket \psi \rrbracket^{\mathcal{M}_2}$. Hence $U_{\min} \subseteq \bigcap_{\psi \in \Psi} \llbracket \psi \rrbracket^{\mathcal{M}_2} = \llbracket \bigwedge \Psi \rrbracket^{\mathcal{M}_2}$ (and if $\Psi = \emptyset$, $U_{\min} \subseteq S = \llbracket \top \rrbracket^{\mathcal{M}_2}$). Since $U_{\min} \in \nu_2(a)$, `(m2-mon)` holds.

*Failure of neighbourhood modal saturation:* Consider $U_{\min} \in \nu_2(a)$.
- *$U_{\min}$ is modally coherent:* Each $c_k$ ($k \in \mathbb{N}$) is uniquely defined by $p_k$, and $a$ is separated from all states in $C$ by $\Box\top$ (since $S \in \nu_2(a)$ whereas $\nu_2(x) = \emptyset$ for all $x \in C$). Hence every state of $S$ forms a singleton modal equivalence class, so every subset of $S$ — in particular $U_{\min}$ — is modally coherent.
- *$S \setminus U_{\min}$ is not modally compact:* We have $S \setminus U_{\min} = \{a\} \cup \{c_{2k+1} : k \in \mathbb{N}\}$. Consider
  $$\Psi := \{\neg\Box\top\} \cup \{\neg p_{2k+1} : k \in \mathbb{N}\} \subseteq \mathcal{L}.$$
  Every finite subset $\Psi_0 \subseteq_\omega \Psi$ contains $\neg p_{2k+1}$ for only finitely many $k$; choosing $j \in \mathbb{N}$ larger than all such $k$, the state $c_{2j+1} \in S \setminus U_{\min}$ satisfies $\neg\Box\top$ (since $\nu_2(c_{2j+1}) = \emptyset$) and every $\neg p_{2k+1} \in \Psi_0$ (since $V(p_{2k+1}) = \{c_{2k+1}\}$ and $j \neq k$). Thus $\Psi$ is finitely satisfiable in $S \setminus U_{\min}$. Yet no state of $S \setminus U_{\min}$ satisfies all of $\Psi$: $a$ fails $\neg\Box\top$ (since $S \in \nu_2(a)$), and each $c_{2k+1}$ fails $\neg p_{2k+1}$.

Hence $S \setminus U_{\min}$ is not modally compact, so $\mathcal{M}_2$ is not (neighbourhood) modally saturated. $\square$
