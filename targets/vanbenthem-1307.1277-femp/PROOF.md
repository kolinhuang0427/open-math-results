# Proof: Finite Extended Models for $\mathsf{Ev}, \mathsf{Ev}_u$ and Finite Evidence Model Property for $\mathsf{Ev}_\flat$

**Theorem (Open Questions in `arXiv:1307.1277`, `L1329`, answered YES).** *Over the full signature $\sigma = EBA\peq$:*
1. *(Finite extended model property for $\mathsf{Ev}$ and $\mathsf{Ev}_u$.)* Every $\mathsf{Ev}$-consistent (resp. $\mathsf{Ev}_u$-consistent) formula $\varphi \in \mathcal{L}$ is satisfiable in a finite $\mathsf{Ev}$-model (resp. finite uniform $\mathsf{Ev}_u$-model).
2. *(Finite evidence model property for $\mathsf{Ev}_\flat$.)* Every $\mathsf{Ev}_\flat$-consistent formula $\varphi \in \mathcal{L}$ is satisfiable in $\mathcal{N}^\vartriangle$ for some finite (hence flat) evidence model $\mathcal{N} = \langle W', E', V' \rangle$.

*Non-claim:* This proof does not settle the fourth question on `L1329` (whether $\mathsf{Ev}_{\flat u}$ is strongly complete for its class of evidence models).

---

## Proof

We work with the exact definitions, axiom systems, canonical structures, and truth lemmas of `arXiv:1307.1277` (writing $\Box\psi$ for the evidence modality `nc`, $B\psi$ for belief `nB`, $[\peq]\psi$ for plausibility `nl`, and $A\psi$ for the universal modality `nA`; the duals are $\Diamond\psi := \neg\Box\neg\psi$, $\langle B\rangle\psi := \neg B\neg\psi$, $\langle\peq\rangle\psi := \neg[\peq]\neg\psi$).

---

### Part 1: Corrected Fisher–Ladner Filtration of Canonical Models ($\lambda \in \{\mathsf{Ev}, \mathsf{Ev}_u, \mathsf{Ev}_\flat\}$)

Let $\lambda \in \{\mathsf{Ev}, \mathsf{Ev}_u, \mathsf{Ev}_\flat\}$ and let $\varphi \in \mathcal{L}$ be $\lambda$-consistent. By Lindenbaum's lemma (`L1124–1126`), extend $\{\varphi\}$ to a $\lambda$-type $\Phi$. Let
$$\mathcal{M} := \mathcal{M}_\lambda(\Phi) = \langle W, E, B, \peq, V \rangle$$
be the canonical extended evidence model for $\Phi$ (`L1144–1152`), where $W = \mathrm{type}^A_\lambda(\Phi)$, $E(\Gamma) = \{\mathcal{N}^\Phi_\lambda(\alpha) \mid \Box\alpha \in \Gamma\}$ with $\mathcal{N}^\Phi_\lambda(\alpha) = \{\Psi \in W \mid \alpha, [\peq]\alpha \in \Psi\}$, $\Gamma \mathrel{B} \Delta \iff \Gamma^B \subseteq \Delta$, and $\Gamma \peq \Delta \iff \Gamma^{[\peq]} \subseteq \Delta^{[\peq]}$. By `Lemma \ref{nonempt}` and `Lemma \ref{isunif}`, $\mathcal{M}$ is a $\lambda$-model (uniform if $\lambda = \mathsf{Ev}_u$, flat if $\lambda = \mathsf{Ev}_\flat$), and by `Proposition \ref{truth}` (Truth Lemma), $\psi \in \Gamma \iff \mathcal{M}, \Gamma \models \psi$ for all $\psi \in \mathcal{L}$ and $\Gamma \in W$.

*(Minor paper-typo notes checked before use: `L1147` reads $p \in \mathsf{At}$ rather than $p \in \mathsf{At} \cap \Gamma$; `L1231` cites `Lemma \ref{boxdia}.2` where it uses `Lemma \ref{boxdia}.3`; `L1254` cites `Lemma \ref{boxdia}.3` where it uses `Lemma \ref{boxdia}.2`; all proofs of `Lemma \ref{cons}`, `Lemma \ref{boxdia}`, `Lemma \ref{isunif}`, and `Proposition \ref{truth}` hold verbatim for $\lambda \in \{\mathsf{Ev}, \mathsf{Ev}_u, \mathsf{Ev}_\flat\}$.)*

*(Note on why the paper's `L1261–1276` filtration needs tightening: `L1270` does not take the transitive closure of the filtered $\peq$, `L1270`/`L1272` do not close $B$ and neighborhoods $X \in E$ upward under the filtered $\peq$ as required by Constraints 2–3 of Definition `\ref{ev-model}`, and `L1266` omits $[\peq]\psi$ for $\Box\psi, B\psi \in \operatorname{sub}(\varphi)$. Below we supply all three closures and verify every condition from scratch.)*

Define the finite **Fisher–Ladner closure**
$$\Sigma := \operatorname{sub}(\varphi) \cup \big\{[\peq]\psi \;\big|\; \Box\psi \in \operatorname{sub}(\varphi) \text{ or } B\psi \in \operatorname{sub}(\varphi)\big\},$$
where $\operatorname{sub}(\varphi)$ is the set of all subformulas of $\varphi$ (including $\varphi$). Observe that $|\Sigma| \le 2|\operatorname{sub}(\varphi)| < \infty$, and that whenever $[\peq]\psi \in \Sigma$, we also have $\psi \in \Sigma$ (either $[\peq]\psi \in \operatorname{sub}(\varphi)$, so $\psi \in \operatorname{sub}(\varphi) \subseteq \Sigma$; or $\Box\psi$ or $B\psi \in \operatorname{sub}(\varphi)$, so $\psi \in \operatorname{sub}(\varphi) \subseteq \Sigma$).

Define an equivalence relation $\equiv_\Sigma$ on $W$:
- If $\lambda \in \{\mathsf{Ev}, \mathsf{Ev}_\flat\}$: $\Gamma \equiv_\Sigma \Delta :\iff \Gamma \cap \Sigma = \Delta \cap \Sigma$.
- If $\lambda = \mathsf{Ev}_u$: $\Gamma \equiv_\Sigma \Delta :\iff (\Gamma \cap \Sigma = \Delta \cap \Sigma) \text{ and } (\Gamma \text{ is } \peq\text{-maximal} \iff \Delta \text{ is } \peq\text{-maximal})$.

*(Here $\Gamma \in W$ is $\peq$-maximal iff for all $\Delta \in W$, $\Gamma \peq \Delta \implies \Delta \peq \Gamma$.)*

Write $[\Gamma]$ for the $\equiv_\Sigma$-class of $\Gamma \in W$, and for $Y \subseteq W$ write $[Y]_\Sigma := \{[\Delta] \mid \Delta \in Y\}$. Define $\mathcal{M}^* = \langle W^*, E^*, B^*, \peq^*, V^* \rangle$ by:
1. $W^* := \{[\Gamma] \mid \Gamma \in W\}$. Since $\Phi \in W$ and $\Sigma$ is finite, $1 \le |W^*| \le 2^{|\Sigma|+1} < \infty$.
2. Define $[\Gamma] \peq_0 [\Delta] :\iff \exists \Gamma' \equiv_\Sigma \Gamma,\, \exists \Delta' \equiv_\Sigma \Delta$ such that $\Gamma' \peq \Delta'$. Let $\peq^*$ be the **transitive closure** $\peq_0^+$ of $\peq_0$ (i.e., $u \peq^* v$ iff there exist $k \ge 1$ and $w_0, \dots, w_k \in W^*$ with $u = w_0 \peq_0 w_1 \peq_0 \dots \peq_0 w_k = v$).
3. Define $[\Gamma] B_0 [\Delta] :\iff \exists \Gamma' \equiv_\Sigma \Gamma,\, \exists \Delta' \equiv_\Sigma \Delta$ such that $\Gamma' \mathrel{B} \Delta'$. Define
   $$u \mathrel{B^*} v :\iff \exists z \in W^*,\ u \mathrel{B_0} z \text{ and } z \peq^* v.$$
4. For $Z \subseteq W^*$, write ${\uparrow_{\peq^*}} Z := \{v \in W^* \mid \exists z \in Z,\ z \peq^* v\}$. Define
   $$[\Gamma] \mathrel{E^*} X :\iff \exists \Gamma' \equiv_\Sigma \Gamma,\, \exists Y \in E(\Gamma'),\ X = {\uparrow_{\peq^*}} [Y]_\Sigma.$$
5. For $p \in \mathsf{At}$, set $V^*(p) := \{[\Gamma] \in W^* \mid p \in \Gamma\}$ if $p \in \Sigma$, and $V^*(p) := \emptyset$ otherwise. (Well-defined because membership in $\Sigma$ is preserved by $\equiv_\Sigma$.)

#### Claim 1.1 ($\Sigma$-preservation along $\peq^*$)
*For all $\Gamma, \Delta \in W$ and every formula $[\peq]\psi \in \Sigma$, if $[\Gamma] \peq^* [\Delta]$ and $[\peq]\psi \in \Gamma$, then $[\peq]\psi \in \Delta$ and $\psi \in \Delta$.*

*Proof.* First suppose $[\Gamma] \peq_0 [\Delta]$ and $[\peq]\psi \in \Gamma$. Pick $\Gamma' \equiv_\Sigma \Gamma$ and $\Delta' \equiv_\Sigma \Delta$ with $\Gamma' \peq \Delta'$. Since $[\peq]\psi \in \Sigma$, we have $[\peq]\psi \in \Gamma'$. By definition of $\peq$ (`L1150`: $\Gamma'^{[\peq]} \subseteq \Delta'^{[\peq]}$), we get $[\peq]\psi \in \Delta'$, and since $[\peq]\psi \in \Sigma$, we get $[\peq]\psi \in \Delta$. By induction on chain length $k \ge 1$, $[\Gamma] \peq^* [\Delta]$ and $[\peq]\psi \in \Gamma$ imply $[\peq]\psi \in \Delta$. Finally, the $\mathsf{S4}_\peq$ axiom $T$ ($[\peq]\psi \to \psi$) gives $\psi \in \Delta$. $\square$

#### Claim 1.2 ($\mathcal{M}^*$ is a finite $\lambda$-model)
*Proof.*
- **Preorder $\peq^*$:** For every $\Gamma \in W$, $\Gamma \peq \Gamma$ (`Lemma \ref{nonempt}.3`), so $[\Gamma] \peq_0 [\Gamma]$, hence $[\Gamma] \peq^* [\Gamma]$ (reflexive). Transitivity holds by definition of $\peq_0^+$.
- **Constraint 1 ($\emptyset \notin E^*(u)$ and $W^* \in E^*(u)$):** Let $u = [\Gamma] \in W^*$. Every $X \in E^*(u)$ has the form ${\uparrow_{\peq^*}} [Y]_\Sigma$ for some $Y \in E(\Gamma')$; since $Y \neq \emptyset$ (`Lemma \ref{nonempt}.2`) and $\peq^*$ is reflexive, $X \neq \emptyset$. Moreover, $W \in E(\Gamma)$ (`Lemma \ref{nonempt}.1`), so ${\uparrow_{\peq^*}} [W]_\Sigma = {\uparrow_{\peq^*}} W^* = W^* \in E^*(u)$.
- **Constraint 2 ($v_1 \peq^* v_2$ and $v_1 \in X \in E^*(u) \implies v_2 \in X$):** Since $X = {\uparrow_{\peq^*}} [Y]_\Sigma$, $v_1 \in X$ gives $z \in [Y]_\Sigma$ with $z \peq^* v_1$; by transitivity of $\peq^*$, $z \peq^* v_2$, so $v_2 \in X$.
- **Constraint 3 ($u \mathrel{B^*} v_1$ and $v_1 \peq^* v_2 \implies u \mathrel{B^*} v_2$):** From $u \mathrel{B^*} v_1$, there exists $z \in W^*$ with $u \mathrel{B_0} z$ and $z \peq^* v_1$; by transitivity of $\peq^*$, $z \peq^* v_2$, so $u \mathrel{B^*} v_2$.
- **If $\lambda = \mathsf{Ev}_u$, then $\mathcal{M}^*$ is uniform:**
  - *Constancy of $E^*$ and $B^*$:* In $\mathcal{M}_{\mathsf{Ev}_u}(\Phi)$, `Lemma \ref{isunif}.1` guarantees that $E(\Gamma) = \mathcal{E}$ and $B(\Gamma) = B_c$ are independent of $\Gamma \in W$. Hence $E^*([\Gamma]) = \{{\uparrow_{\peq^*}}[Y]_\Sigma \mid Y \in \mathcal{E}\}$ and $[\Gamma] \mathrel{B_0} [\Theta] \iff \exists \Theta' \equiv_\Sigma \Theta,\, \Theta' \in B_c$ are both independent of $[\Gamma]$, so $B^*$ is also constant.
  - *Maximality of $B^*$-points:* Suppose $u \mathrel{B^*} [\Delta]$. Pick $[\Theta] \in W^*$ with $u \mathrel{B_0} [\Theta]$ and $[\Theta] \peq^* [\Delta]$. From $u \mathrel{B_0} [\Theta]$, there exists $\Theta' \in B_c$ with $\Theta' \equiv_\Sigma \Theta$. By `Lemma \ref{isunif}.1`, $\Theta'$ is $\peq$-maximal in $\mathcal{M}$; by the second clause of $\equiv_\Sigma$, $\Theta$ is $\peq$-maximal in $\mathcal{M}$. Now let $[\Delta] \peq^* [Z]$ be arbitrary, giving a chain $[\Theta] = [w_0] \peq_0 [w_1] \peq_0 \dots \peq_0 [w_k] = [\Delta] \peq_0 \dots \peq_0 [w_m] = [Z]$ ($1 \le k \le m$). We prove by induction on $j \in \{0, \dots, m\}$ that $w_j$ is $\peq$-maximal in $\mathcal{M}$ and (for $j \ge 1$) $[w_j] \peq_0 [w_{j-1}]$. Base $j = 0$: $w_0 = \Theta$ is $\peq$-maximal. Step $j \to j+1$: from $[w_j] \peq_0 [w_{j+1}]$, choose $a \equiv_\Sigma w_j$ and $b \equiv_\Sigma w_{j+1}$ with $a \peq b$. By the induction hypothesis and $\equiv_\Sigma$, $a$ is $\peq$-maximal, so $b \peq a$. This immediately witnesses $[w_{j+1}] \peq_0 [w_j]$. Moreover, $b$ is $\peq$-maximal (if $b \peq c$, then $a \peq b \peq c$ gives $c \peq a$ by maximality of $a$, hence $c \peq b$ by transitivity), so $w_{j+1}$ is $\peq$-maximal by $\equiv_\Sigma$. Reversing the tail of the chain gives $[Z] = [w_m] \peq_0 \dots \peq_0 [w_k] = [\Delta]$, so $[Z] \peq^* [\Delta]$. Thus $[\Delta]$ is $\peq^*$-maximal.
- **If $\lambda = \mathsf{Ev}_\flat$, then $\mathcal{M}^*$ is flat:** Suppose $[\Gamma] \mathrel{E^*} X$, so $X = {\uparrow_{\peq^*}}[Y]_\Sigma$ for some $\Gamma' \equiv_\Sigma \Gamma$ and $Y \in E(\Gamma')$. Since $\mathcal{M}_{\mathsf{Ev}_\flat}(\Phi)$ is flat (`Lemma \ref{isunif}.2`), there exists $\Delta \in Y$ such that $\Gamma' \mathrel{B} \Delta$. Then $[\Delta] \in [Y]_\Sigma \subseteq {\uparrow_{\peq^*}}[Y]_\Sigma = X$, and since $\Gamma' \equiv_\Sigma \Gamma$, $\Delta \equiv_\Sigma \Delta$, and $[\Delta] \peq^* [\Delta]$, we have $[\Gamma] \mathrel{B_0} [\Delta]$ and hence $[\Gamma] \mathrel{B^*} [\Delta]$. $\square$

#### Claim 1.3 (Filtration Truth Lemma)
*For every $\psi \in \Sigma$ and every $\Gamma \in W$, $\mathcal{M}^*, [\Gamma] \models \psi \iff \psi \in \Gamma$.*

*Proof.* By structural induction on $\psi \in \Sigma$ (note that every proper subformula of a formula in $\Sigma$ also lies in $\Sigma$):
- **Atoms $p \in \Sigma$:** Immediate from the definition of $V^*(p)$.
- **Booleans $\neg\psi, \psi_1 \wedge \psi_2$:** Immediate from the induction hypothesis and maximality/consistency of $\Gamma$.
- **Universal modality $A\psi$:** $\mathcal{M}^*, [\Gamma] \models A\psi \iff \forall [\Delta] \in W^*,\, \mathcal{M}^*, [\Delta] \models \psi \iff \forall \Delta \in W,\, \psi \in \Delta$ (by IH) $\iff \forall \Delta \in W,\, \mathcal{M}, \Delta \models \psi$ (by `Proposition \ref{truth}`) $\iff \mathcal{M}, \Gamma \models A\psi \iff A\psi \in \Gamma$ (by `Proposition \ref{truth}`).
- **Plausibility $[\peq]\psi \in \Sigma$:**
  - ($\Leftarrow$) Suppose $[\peq]\psi \in \Gamma$, and let $[\Delta] \in W^*$ satisfy $[\Gamma] \peq^* [\Delta]$. By Claim 1.1, $\psi \in \Delta$, so by IH $\mathcal{M}^*, [\Delta] \models \psi$. Hence $\mathcal{M}^*, [\Gamma] \models [\peq]\psi$.
  - ($\Rightarrow$) Contrapositively, suppose $[\peq]\psi \notin \Gamma$. Then $\langle\peq\rangle\neg\psi \in \Gamma$. By `Lemma \ref{boxdia}.2` (for $X = \peq$), there exists $\Delta \in W$ with $\Gamma \peq \Delta$ and $\neg\psi \in \Delta$. Then $[\Gamma] \peq_0 [\Delta]$, so $[\Gamma] \peq^* [\Delta]$, and since $\psi \in \Sigma$ and $\psi \notin \Delta$, IH gives $\mathcal{M}^*, [\Delta] \not\models \psi$. Hence $\mathcal{M}^*, [\Gamma] \not\models [\peq]\psi$.
- **Belief $B\psi \in \Sigma$:** Note $B\psi \in \operatorname{sub}(\varphi)$, so $[\peq]\psi \in \Sigma$ and $\psi \in \Sigma$.
  - ($\Leftarrow$) Suppose $B\psi \in \Gamma$, and let $[\Delta] \in W^*$ satisfy $[\Gamma] \mathrel{B^*} [\Delta]$. Choose $[\Theta] \in W^*$ with $[\Gamma] \mathrel{B_0} [\Theta]$ and $[\Theta] \peq^* [\Delta]$. From $[\Gamma] \mathrel{B_0} [\Theta]$, pick $\Gamma' \equiv_\Sigma \Gamma$ and $\Theta' \equiv_\Sigma \Theta$ with $\Gamma' \mathrel{B} \Theta'$. Since $B\psi \in \Sigma$, we have $B\psi \in \Gamma'$. By the **$B$-monotonicity** axiom ($B\psi \to B[\peq]\psi$, `L618`), $B[\peq]\psi \in \Gamma'$, so by definition of $B$ (`L1149`), $[\peq]\psi \in \Theta'$. Since $[\peq]\psi \in \Sigma$, we have $[\peq]\psi \in \Theta$. By Claim 1.1 and $[\Theta] \peq^* [\Delta]$, $\psi \in \Delta$, so by IH $\mathcal{M}^*, [\Delta] \models \psi$. Hence $\mathcal{M}^*, [\Gamma] \models B\psi$.
  - ($\Rightarrow$) Contrapositively, suppose $B\psi \notin \Gamma$, so $\langle B\rangle\neg\psi \in \Gamma$. By `Lemma \ref{boxdia}.2` (for $X = B$), there exists $\Delta \in W$ with $\Gamma \mathrel{B} \Delta$ and $\neg\psi \in \Delta$. Then $[\Gamma] \mathrel{B_0} [\Delta]$ and (by reflexivity of $\peq^*$) $[\Gamma] \mathrel{B^*} [\Delta]$, while IH gives $\mathcal{M}^*, [\Delta] \not\models \psi$. Hence $\mathcal{M}^*, [\Gamma] \not\models B\psi$.
- **Evidence $\Box\psi \in \Sigma$:** Note $\Box\psi \in \operatorname{sub}(\varphi)$, so $[\peq]\psi \in \Sigma$ and $\psi \in \Sigma$.
  - ($\Leftarrow$) Suppose $\Box\psi \in \Gamma$. Then $Y := \mathcal{N}^\Phi_\lambda(\psi) \in E(\Gamma)$, so $X := {\uparrow_{\peq^*}}[Y]_\Sigma \in E^*([\Gamma])$. Take any $[\Delta] \in X$; then there exists $\Theta \in Y$ with $[\Theta] \peq^* [\Delta]$. By definition of $\mathcal{N}^\Phi_\lambda(\psi)$ (`L1140`), $[\peq]\psi \in \Theta$. Since $[\peq]\psi \in \Sigma$, Claim 1.1 gives $\psi \in \Delta$, so by IH $\mathcal{M}^*, [\Delta] \models \psi$. Thus $X \subseteq \llbracket\psi\rrbracket_{\mathcal{M}^*}$, and $\mathcal{M}^*, [\Gamma] \models \Box\psi$.
  - ($\Rightarrow$) Contrapositively, suppose $\Box\psi \notin \Gamma$, so $\neg\Box\psi \in \Gamma$. Let $X \in E^*([\Gamma])$ be arbitrary. Then $X = {\uparrow_{\peq^*}}[Y]_\Sigma$ for some $\Gamma' \equiv_\Sigma \Gamma$ and $Y = \mathcal{N}^\Phi_\lambda(\alpha) \in E(\Gamma')$ with $\Box\alpha \in \Gamma'$. Since $\Box\psi \in \Sigma$, we have $\neg\Box\psi \in \Gamma'$, which by $E$-monotonicity (`L607`) on $\psi \leftrightarrow \neg\neg\psi$ gives $\Diamond\neg\psi \in \Gamma'$. By `Lemma \ref{boxdia}.1` (applied to $\Box\alpha, \Diamond\neg\psi \in \Gamma'$), there exists $\Theta \in \mathcal{N}^\Phi_\lambda(\alpha) = Y$ with $\neg\psi \in \Theta$. Then $[\Theta] \in [Y]_\Sigma \subseteq {\uparrow_{\peq^*}}[Y]_\Sigma = X$, and since $\psi \notin \Theta$, IH gives $\mathcal{M}^*, [\Theta] \not\models \psi$. Thus $X \not\subseteq \llbracket\psi\rrbracket_{\mathcal{M}^*}$. Since $X \in E^*([\Gamma])$ was arbitrary, $\mathcal{M}^*, [\Gamma] \not\models \Box\psi$. $\square$

Since $\varphi \in \Sigma$ and $\varphi \in \Phi$, Claims 1.2–1.3 give $\mathcal{M}^*, [\Phi] \models \varphi$. For $\lambda = \mathsf{Ev}$ and $\lambda = \mathsf{Ev}_u$, this establishes **Theorem (1)**.

---

### Part 2: Self-Contained Representation of Finite Flat Models (Finite Evidence Model Property for $\mathsf{Ev}_\flat$)

To establish **Theorem (2)** without relying on any unfixed typos in Section 4 of `arXiv:1307.1277` (specifically: `L886` omits $w \in X$ in the definition of $X^f(v)$, `L894` omits $v \in Y$ in the definition of $E^v(w,x,f)$, and `L937`/`L942`/`L984` swap parameter names in the proofs of `Lemma \ref{peqlemm}` and `Lemma \ref{scenariolemm}`), we prove directly that every finite flat $\sigma$-model $\mathcal{M} = \langle W, E, B, \peq, V \rangle$ is a surjective $p$-morphic image of $\mathcal{N}^\vartriangle$ for a finite flat evidence model $\mathcal{N} = \langle W', E', V' \rangle$.

Given a finite flat $\sigma$-model $\mathcal{M} = \langle W, E, B, \peq, V \rangle$:
- For each $w \in W$, write $B(w) := \{v \in W \mid w \mathrel{B} v\}$ and ${\uparrow w} := \{u \in W \mid w \peq u\}$.
- Since $W \in E(w)$ (Constraint 1) and $\mathcal{M}$ is flat, $B(w) \neq \emptyset$ for every $w \in W$. Since $W \neq \emptyset$, $B[W] := \bigcup_{w \in W} B(w)$ is non-empty and finite.

Define $\mathcal{N} = \langle W', E', V' \rangle$ by:
- $W' := W \times B[W] \times \{0, 1\}^W$ (finite and non-empty: $|W'| = |W| \cdot |B[W]| \cdot 2^{|W|} \ge 1$).
- $\pi \colon W' \to W$ by $\pi(w, x, f) := w$ (surjective because $B[W] \neq \emptyset$ and $\{0, 1\}^W \neq \emptyset$).
- $V'(p) := \pi^{-1}(V(p))$ for all $p \in \mathsf{At}$.
- For $v \in W$, $f \colon W \to \{0, 1\}$, and $Y \subseteq W$, define
  $$Y^f(v) := \big\{(w, x, g) \in W' \;\big|\; w \in Y,\ x = v,\ \text{and } g \upharpoonright {\uparrow w} = f \upharpoonright {\uparrow w}\big\}.$$
- For $(w, x, f) \in W'$ and $v \in B(w)$, define
  $$E^v(w, x, f) := \big\{Y^g(v) \;\big|\; w \mathrel{E} Y,\ v \in Y,\ g \colon W \to \{0, 1\},\ \text{and } g \upharpoonright {\uparrow v} = f \upharpoonright {\uparrow v}\big\}.$$
- Define
  $$E'(w, x, f) := \{W'\} \cup \bigcup_{v \in B(w)} E^v(w, x, f).$$

We verify every required property:

1. **$\mathcal{N}$ is a finite (hence flat) evidence model:** $W' \in E'(w, x, f)$ by definition. For every $Y^g(v) \in E^v(w, x, f)$, we have $v \in Y$ and $v \in B(w) \subseteq B[W]$, so $(v, v, g) \in Y^g(v)$, hence $\emptyset \notin E'(w, x, f)$. Since $W'$ is finite, every collection with the finite intersection property has a non-empty intersection, so $\mathcal{N}$ is flat.

2. **Derived plausibility order $\peq_{E'}$:** Define $(w, x, f) \peq' (v, y, g) :\iff (w \peq v) \land (x = y) \land (f \upharpoonright {\uparrow v} = g \upharpoonright {\uparrow v})$. We show $\peq_{E'} = \peq'$:
   - ($\peq' \subseteq \peq_{E'}$.) Suppose $(w, x, f) \peq' (v, y, g)$ and $(w, x, f) \in Z \in E'(u, z, h)$. If $Z = W'$, then $(v, y, g) \in Z$ trivially. Otherwise $Z = Y^k(u')$ for some $u' \in B(u)$, $u \mathrel{E} Y$, $u' \in Y$, and $k \upharpoonright {\uparrow u'} = h \upharpoonright {\uparrow u'}$. From $(w, x, f) \in Y^k(u')$, we get $w \in Y$, $x = u'$, and $f \upharpoonright {\uparrow w} = k \upharpoonright {\uparrow w}$. Since $w \peq v$: Constraint 2 of $\mathcal{M}$ gives $v \in Y$; $y = x = u'$; and transitivity of $\peq$ gives ${\uparrow v} \subseteq {\uparrow w}$, so $g \upharpoonright {\uparrow v} = f \upharpoonright {\uparrow v} = k \upharpoonright {\uparrow v}$. Hence $(v, y, g) \in Y^k(u') = Z$.
   - ($\peq_{E'} \subseteq \peq'$.) Suppose $(w, x, f) \not\peq' (v, y, g)$. Since $x \in B[W]$, pick $u \in W$ with $u \mathrel{B} x$. Note $u \mathrel{E} W$ and $x \in W$.
     - *Case $w \not\peq v$:* Then $v \notin {\uparrow w}$. Define $h \colon W \to \{0, 1\}$ to agree with $f$ everywhere except $h(v) := 1 - g(v)$. Then $Z := W^h(x) \in E^x(u, x, h) \subseteq E'(u, x, h)$ contains $(w, x, f)$ (since $h \upharpoonright {\uparrow w} = f \upharpoonright {\uparrow w}$) and omits $(v, y, g)$ (since $v \in {\uparrow v}$ and $g(v) \neq h(v)$).
     - *Case $x \neq y$:* Then $Z := W^f(x) \in E^x(u, x, f) \subseteq E'(u, x, f)$ contains $(w, x, f)$ and omits $(v, y, g)$ (since $y \neq x$).
     - *Case $w \peq v$, $x = y$, $f \upharpoonright {\uparrow v} \neq g \upharpoonright {\uparrow v}$:* Then $Z := W^f(x) \in E^x(u, x, f) \subseteq E'(u, x, f)$ contains $(w, x, f)$ and omits $(v, y, g)$ (since $g \upharpoonright {\uparrow v} \neq f \upharpoonright {\uparrow v}$).

   In all cases $(w, x, f) \not\peq_{E'} (v, y, g)$.

3. **Scenarios and derived belief relation $B_{E'}$:** Fix $(w, x, f) \in W'$. For each $v \in B(w)$, set $\mathcal{X}_v := \{W'\} \cup E^v(w, x, f)$.
   - For every $u \in {\uparrow v}$ and every $Y^g(v) \in E^v(w, x, f)$: since $v \in Y$ and $v \peq u$, Constraint 2 of $\mathcal{M}$ gives $u \in Y$; and since ${\uparrow u} \subseteq {\uparrow v}$, $f \upharpoonright {\uparrow u} = g \upharpoonright {\uparrow u}$. Thus $(u, v, f) \in Y^g(v)$, showing $\{(u, v, f) \mid u \in {\uparrow v}\} \subseteq \bigcap \mathcal{X}_v$. In particular (taking $u = v$), $\bigcap \mathcal{X}_v \neq \emptyset$, so $\mathcal{X}_v$ has the FIP.
   - Note $W^f(v) \in E^v(w, x, f) \subseteq \mathcal{X}_v$ (since $w \mathrel{E} W$ and $v \in W$). Any $Z \in E'(w, x, f) \setminus \mathcal{X}_v$ belongs to $E^{v'}(w, x, f)$ for some $v' \in B(w) \setminus \{v\}$, so every element of $Z$ has second coordinate $v' \neq v$, whence $Z \cap W^f(v) = \emptyset$. Therefore $\mathcal{X}_v$ is maximal with the FIP, i.e., a $(w, x, f)$-scenario.
   - Conversely, let $\mathcal{X}$ be any $(w, x, f)$-scenario. Because $B(w) \neq \emptyset$, $\{W'\}$ is not maximal (picking any $v \in B(w)$, $\{W', W^f(v)\}$ has FIP since $(v, v, f) \in W^f(v)$), so $\mathcal{X}$ contains some $Z \in E^v(w, x, f)$ with $v \in B(w)$. Disjointness across distinct second coordinates forces $\mathcal{X} \subseteq \{W'\} \cup E^v(w, x, f) = \mathcal{X}_v$, so $\mathcal{X} = \mathcal{X}_v$ by maximality.
   - Finally, we show $\pi(\bigcap \mathcal{X}_v) = {\uparrow v}$. The inclusion ${\uparrow v} \subseteq \pi(\bigcap \mathcal{X}_v)$ was established above. For the reverse, let $u \in W \setminus {\uparrow v}$ and let $(u, u', g) \in \pi^{-1}(u)$. Define $h \colon W \to \{0, 1\}$ to agree with $f$ everywhere except $h(u) := 1 - g(u)$. Since $u \notin {\uparrow v}$, we have $h \upharpoonright {\uparrow v} = f \upharpoonright {\uparrow v}$, so $W^h(v) \in E^v(w, x, f) \subseteq \mathcal{X}_v$; yet $(u, u', g) \notin W^h(v)$ because $u \in {\uparrow u}$ and $g(u) \neq h(u)$. Hence $u \notin \pi(\bigcap \mathcal{X}_v)$.

4. **$\pi \colon \mathcal{N}^\vartriangle \to \mathcal{M}$ is a surjective $p$-morphism:**
   - *Surjective:* Given $w \in W$, pick any $x \in B[W]$ and $f \equiv 0$; then $\pi(w, x, f) = w$.
   - *$\mathsf{atoms}$:* $V'(p) = \pi^{-1}(V(p))$ by definition.
   - *$\mathsf{forth}_\peq$:* $(w, x, f) \peq_{E'} (v, y, g) \iff (w, x, f) \peq' (v, y, g) \implies w \peq v$.
   - *$\mathsf{back}_\peq$:* If $w \peq v$, then ${\uparrow v} \subseteq {\uparrow w}$, so $(w, x, f) \peq' (v, x, f)$ (hence $(w, x, f) \peq_{E'} (v, x, f)$) and $\pi(v, x, f) = v$.
   - *$\mathsf{forth}_B$:* If $(w, x, f) \mathrel{B_{E'}} (u, y, g)$, then by (3) there exists $v \in B(w)$ with $(u, y, g) \in \bigcap \mathcal{X}_v$, so $u \in \pi(\bigcap \mathcal{X}_v) = {\uparrow v}$, i.e., $v \peq u$. Since $w \mathrel{B} v$ and $v \peq u$, Constraint 3 of $\mathcal{M}$ yields $w \mathrel{B} u$.
   - *$\mathsf{back}_B$:* If $w \mathrel{B} u$, then $u \in B(w)$ and $u \in {\uparrow u}$, so by (3), $(u, u, f) \in \bigcap \mathcal{X}_u$ for the $(w, x, f)$-scenario $\mathcal{X}_u$. Thus $(w, x, f) \mathrel{B_{E'}} (u, u, f)$ and $\pi(u, u, f) = u$.
   - *$\mathsf{forth}_E$:* Suppose $(w, x, f) \mathrel{E'} Z$. If $Z = W'$, pick $Y = W \in E(w)$; by surjectivity, $W \subseteq \pi[W']$. Otherwise $Z = Y^g(v) \in E^v(w, x, f)$ for some $w \mathrel{E} Y$ (with $v \in Y$). For every $u \in Y$, $(u, v, g) \in Y^g(v)$ (since $u \in Y$, $v = v$, and $g \upharpoonright {\uparrow u} = g \upharpoonright {\uparrow u}$), so $Y \subseteq \pi[Z]$.
   - *$\mathsf{back}_E$:* Suppose $w \mathrel{E} Y$. By flatness of $\mathcal{M}$, pick $v \in Y$ with $w \mathrel{B} v$. Then $Z := Y^f(v) \in E^v(w, x, f) \subseteq E'(w, x, f)$, and every $(u, v, g) \in Y^f(v)$ satisfies $u \in Y$, so $\pi[Z] \subseteq Y$.

By the standard $p$-morphism truth-preservation lemma (structural induction over $\mathsf{At}, \neg, \wedge, \Box, B, [\peq], A$, using surjectivity for $A$), for every $w' \in W'$ and every formula $\psi \in \mathcal{L}$, $\mathcal{N}^\vartriangle, w' \models \psi \iff \mathcal{M}, \pi(w') \models \psi$.

Combining Part 1 (with $\lambda = \mathsf{Ev}_\flat$) and Part 2: given any $\mathsf{Ev}_\flat$-consistent $\varphi \in \mathcal{L}$, Part 1 produces a finite flat $\mathsf{Ev}_\flat$-model $\mathcal{M}^*$ with $\mathcal{M}^*, [\Phi] \models \varphi$, and Part 2 produces a finite (hence flat) evidence model $\mathcal{N}$ and a state $w' \in \pi^{-1}([\Phi])$ with $\mathcal{N}^\vartriangle, w' \models \varphi$. This establishes **Theorem (2)**. $\blacksquare$
