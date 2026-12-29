# Proof of the Divergence-Modality Expressiveness Conjecture (arXiv:0812.3068v1)

- **Source:** Rob van Glabbeek, Bas Luttik, and Nikola Trčka, *Branching Bisimilarity with Explicit Divergence*, `arXiv:0812.3068v1` (Dec 16, 2008; published *Fundamenta Informaticae* 93(4):371–392, 2009, `doi:10.3233/fi-2009-109`).
- **Conjecture (Section 6, p. 20, `CoRR.tex:2299–2303`, after Example 6.1 `exa:disjunctiondivergence`):**
  > *We conjecture that the formula of Example 6.1 is not equivalent to a formula in $\Phi^{\Delta}_{\mathit{jb}}$, and that, hence, replacing $\Delta$ by $\widehat{\Delta}$ in the modal logic for $\mathrm{BB}^\Delta$ yields a strictly more expressive logic.*

  where Example 6.1 (`CoRR.tex:2272–2285`) defines
  $$\varphi = \widehat{\Delta}\!\left(\bigvee_{i=0}^\infty \bigl(\neg(\top \langle a_i \rangle \top) \land (\top \langle b_i \rangle \top)\bigr)\right).$$
- **Result:** **PROVED (affirmatively, unconditionally in ZFC).** The separation holds for **all** set-sized formulas $\theta \in \Phi^{\Delta}_{\mathit{jb}}$ (arbitrary set-sized conjunctions $\bigwedge \Psi$), and in particular for $\Phi^{\Delta}_{\mathit{jb},\kappa}$ (conjunctions of size $< \kappa$) for every infinite cardinal $\kappa$ — including countable LTSs for $\kappa = \aleph_1$ (the natural fragment containing $\varphi$ itself) and $\kappa = \aleph_0$ (finitary $\Phi^{\Delta}_{\mathit{jb},\aleph_0}$, noting that $\varphi \in \Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_1} \setminus \Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_0}$, so for $\kappa = \aleph_0$ we show $\varphi$ has no finitary equivalent rather than separating $\Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_0}$ from $\Phi^{\Delta}_{\mathit{jb},\aleph_0}$).

## 1. Setup and Operator Rank

Let $\mathrm{Acts}$ contain $\tau$ and pairwise distinct visible actions $a_0, a_1, a_2, \dots$ and $b_0, b_1, b_2, \dots$. For each $i \in \omega$, abbreviate
$$\psi_i := \neg(\top a_i \top) \land (\top b_i \top), \qquad \psi := \bigvee_{i=0}^\infty \psi_i, \qquad \varphi := \widehat{\Delta}\psi.$$
*(Note: Example 6.1 writes $\top \langle a_i \rangle \top$ and $\top \langle b_i \rangle \top$ using the until modality $\langle a \rangle$, which are equivalent to the just-before formulas $\top a_i \top$ and $\top b_i \top$ because every intermediate $\tau$-state satisfies $\top$. Also, the text before Example 6.1 at `CoRR.tex:2273` lists $a_1, a_2, a_3, \dots$ and $b_0, b_1, b_2, \dots$ while the formula indexes $i = 0..\infty$; we include $a_0$ so $\psi_i$ is defined for all $i \in \omega$. In $\mathcal{L}_\alpha$ below, as in Figure 11 on p. 20, $a_0$ has no outgoing transitions anywhere — and replacing $i = 0..\infty$ by $i = 1..\infty$ works identically by starting at $S_1$.)*

Recall the semantics in `arXiv:0812.3068v1` (where $s \Rightarrow t$ means $s \xrightarrow{\tau}^* t$, and $s \xrightarrow{(a)} t$ means $s \xrightarrow{a} t$ or ($a = \tau$ and $s = t$)):
- $s \models \neg\chi \iff s \not\models \chi$;
- $s \models \bigwedge \Psi \iff \forall \chi \in \Psi.\; s \models \chi$;
- $s \models \chi_1 a \chi_2 \iff \exists s'', s'.\; s \Rightarrow s'' \xrightarrow{(a)} s' \land s'' \models \chi_1 \land s' \models \chi_2$ *(the **just-before** modality `\runtil`, clause (iii) of `CoRR.tex:433–437`, distinct from the until modality $\chi_1 \langle a \rangle \chi_2$ of `\until`)*;
- $s \models \Delta \chi \iff \exists (s_j)_{j\in\omega}.\; s \Rightarrow s_0 \land \forall j\in\omega.\; (s_j \xrightarrow{\tau} s_{j+1} \land s_j \models \chi)$;
- $s \models \widehat{\Delta}\chi \iff \exists (s_j)_{j\in\omega}.\; s = s_0 \land \forall j\in\omega.\; (s_j \xrightarrow{\tau} s_{j+1} \land s_j \models \chi)$.

Because $\Delta\chi$ is equivalent to $\top \tau \widehat{\Delta}\chi$ (`CoRR.tex:2257–2259`), $\Phi^{\Delta}_{\mathit{jb}}$ embeds into $\Phi^{\widehat{\Delta}}_{\mathit{jb}}$ up to equivalence. (Note also that the theorem in Section 6 at `CoRR.tex:2151` shows $\Phi^{\Delta}_u$ and $\Phi^{\Delta}_{\mathit{jb}}$ are equally expressive, so separating $\varphi$ from $\Phi^{\Delta}_{\mathit{jb}}$ also separates $\varphi$ from $\Phi^{\Delta}_u$.) It therefore suffices to show that no formula $\theta \in \Phi^{\Delta}_{\mathit{jb}}$ is equivalent to $\varphi$.

Define the **ordinal operator rank** $\mathrm{rk}(\theta) \in \mathrm{Ord}$ by recursion on the well-founded syntax tree of $\theta \in \Phi^{\Delta}_{\mathit{jb}}$:
$$\mathrm{rk}(\neg\chi) = \mathrm{rk}(\chi), \qquad \mathrm{rk}\!\left(\bigwedge \Psi\right) = \sup_{\chi \in \Psi} \mathrm{rk}(\chi) \;\;(\sup\emptyset = 0),$$
$$\mathrm{rk}(\chi_1 a \chi_2) = \max(\mathrm{rk}(\chi_1), \mathrm{rk}(\chi_2)) + 1, \qquad \mathrm{rk}(\Delta\chi) = \mathrm{rk}(\chi) + 1.$$

## 2. The Labelled Transition System $\mathcal{L}_\alpha$

Fix any ordinal $\alpha \ge 1$, and let $\infty$ be a fresh symbol with the convention $\gamma < \infty$ for every ordinal $\gamma$. Define the LTS $\mathcal{L}_\alpha$ with state set
$$S_\alpha = \{D\} \cup \{u_k : k \in \omega\} \cup \{S_k(\beta) : k \in \omega,\; \beta \in \alpha \cup \{\alpha, \infty\}\}$$
(here $\alpha \cup \{\alpha\} = \alpha + 1 = \{\beta \in \mathrm{Ord} : \beta \le \alpha\}$) and transitions:
1. $D$ is a deadlocked state (no outgoing transitions).
2. From each $u_k$ ($k \in \omega$):
   - $u_k \xrightarrow{a_j} D$ for all $j > k$, and $u_k \xrightarrow{b_j} D$ for all $j \ge k + 1$;
   - $u_k \xrightarrow{\tau} S_{k+1}(\gamma)$ for all $\gamma \in (\alpha + 1) \cup \{\infty\}$.
3. From each $S_k(\beta)$ ($k \in \omega$, $\beta \in (\alpha + 1) \cup \{\infty\}$):
   - $S_k(\beta) \xrightarrow{a_j} D$ for all $j > k$, and $S_k(\beta) \xrightarrow{b_j} D$ for all $j \ge k$;
   - $S_k(\beta) \xrightarrow{\tau} u_k$;
   - $S_k(\beta) \xrightarrow{\tau} S_{k+1}(\gamma)$ for all $\gamma < \beta$ with $\gamma \in \alpha + 1$, and (when $\beta = \infty$) also $S_k(\infty) \xrightarrow{\tau} S_{k+1}(\infty)$.

Notice that $\mathcal{L}_\alpha$ is a valid set-sized LTS of cardinality $\max(\aleph_0, |\alpha|)$ (in particular, $\mathcal{L}_\alpha$ is **countable** whenever $\alpha < \omega_1$).

## 3. Reachability and Separation of $\varphi$

**Lemma 1 (Exact $\tau$-reachability).** For every $k \in \omega$, let
$$\mathcal{U}_k := \{u_m : m \ge k\} \cup \{S_m(\gamma) : m \ge k + 1,\; \gamma \in (\alpha + 1) \cup \{\infty\}\}.$$
Then for every $\beta \in (\alpha + 1) \cup \{\infty\}$:
1. Every $\tau$-successor of $S_k(\beta)$ lies in $\mathcal{U}_k$.
2. $\mathrm{Reach}_\tau(S_k(\beta)) := \{t : S_k(\beta) \Rightarrow t\} = \{S_k(\beta)\} \cup \mathcal{U}_k$.
3. $\mathrm{Reach}_\tau(u_k) = \{u_k\} \cup \{u_m : m \ge k + 1\} \cup \{S_m(\gamma) : m \ge k + 1,\; \gamma \in (\alpha + 1) \cup \{\infty\}\}$.

*Proof.* (1) The $\tau$-successors of $S_k(\beta)$ are $u_k \in \mathcal{U}_k$ and states $S_{k+1}(\gamma) \in \mathcal{U}_k$. (2) Inclusion $\subseteq$ holds because $\mathcal{U}_k$ is closed under all $\tau$-transitions and (1) places all immediate $\tau$-successors of $S_k(\beta)$ in $\mathcal{U}_k$. Conversely, $S_k(\beta) \xrightarrow{\tau} u_k \xrightarrow{\tau} S_{k+1}(\gamma)$ reaches every $S_{k+1}(\gamma)$ (for all $\gamma \in (\alpha+1)\cup\{\infty\}$), and iterating $S_m(\infty) \xrightarrow{\tau} u_m \xrightarrow{\tau} S_{m+1}(\gamma)$ reaches every $u_m$ ($m \ge k$) and every $S_m(\gamma)$ ($m \ge k+1$). (3) Follows identically from $u_k \xrightarrow{\tau} S_{k+1}(\gamma)$. $\square$

**Lemma 2 (Evaluation of $\psi$ and $\varphi$).** In $\mathcal{L}_\alpha$:
1. For all $k \in \omega$ and $\beta \in (\alpha + 1) \cup \{\infty\}$, $S_k(\beta) \models \psi_k$ (hence $S_k(\beta) \models \psi$). In fact $S_k(\beta) \models \psi_i \iff i = k$.
2. For all $k \in \omega$, $u_k \not\models \psi$.
3. $S_0(\infty) \models \varphi$, whereas $S_0(\beta) \not\models \varphi$ for every ordinal $\beta \le \alpha$.

*Proof.* (1) By Lemma 1(2), every state in $\mathrm{Reach}_\tau(S_k(\beta))$ is $S_k(\beta)$, some $u_m$ ($m \ge k$), or some $S_m(\gamma)$ ($m \ge k+1$); every such state enables only $a_j$ with $j > k$ and only $b_j$ with $j \ge k$. Hence $S_k(\beta) \not\models \top a_k \top$ and $S_k(\beta) \models \top b_k \top$ (directly via $S_k(\beta) \xrightarrow{b_k} D$), giving $S_k(\beta) \models \psi_k$. (For $i < k$, no $b_i$ is $\tau$-reachable; for $i > k$, $a_i$ is directly enabled.)

(2) By Lemma 1(3), every state in $\mathrm{Reach}_\tau(u_k)$ enables only $b_j$ with $j \ge k + 1$, so $u_k \not\models \top b_i \top$ (hence $u_k \not\models \psi_i$) for all $i \le k$. For all $i \ge k + 1$, $u_k \xrightarrow{a_i} D$ directly, so $u_k \models \top a_i \top$ (hence $u_k \not\models \psi_i$). Thus $u_k \not\models \psi$.

(3) The infinite $\tau$-path $S_0(\infty) \xrightarrow{\tau} S_1(\infty) \xrightarrow{\tau} S_2(\infty) \xrightarrow{\tau} \cdots$ stays in $\psi$ by (1), so $S_0(\infty) \models \varphi$. Conversely, suppose for contradiction that $\beta \le \alpha$ and $(p_r)_{r\in\omega}$ is an infinite $\tau$-path with $p_0 = S_0(\beta)$ and $p_r \models \psi$ for all $r \in \omega$. By (2), no $p_r$ can equal any $u_m$. By definition of the $\tau$-transitions from $S_k(\gamma)$ for ordinal $\gamma \le \alpha$ ($\gamma \neq \infty$), induction on $r$ yields $p_r = S_r(\beta_r)$ with ordinals $\beta = \beta_0 > \beta_1 > \beta_2 > \cdots$, contradicting the well-foundedness of the ordinals. $\square$

## 4. Indistinguishability Under $\Phi^{\Delta}_{\mathit{jb}}$

**Theorem (Indistinguishability up to rank $\alpha$).** Let $\alpha \ge 1$ be any ordinal. In $\mathcal{L}_\alpha$, for every formula $\theta \in \Phi^{\Delta}_{\mathit{jb}}$ with $\rho := \mathrm{rk}(\theta) \le \alpha$, every $k \in \omega$, and all $\beta_1, \beta_2 \in [\rho, \alpha] \cup \{\infty\}$,
$$S_k(\beta_1) \models \theta \iff S_k(\beta_2) \models \theta.$$

*Proof.* By transfinite structural induction on the well-founded syntax tree of $\theta$. By symmetry, it suffices to prove $(\Rightarrow)$.

1. **Negation ($\theta = \neg\chi$):** $\mathrm{rk}(\chi) = \rho$. Immediate from the induction hypothesis on $\chi$.
2. **Conjunction ($\theta = \bigwedge \Psi$):** For every $\chi \in \Psi$, $\mathrm{rk}(\chi) \le \sup_{\chi'\in\Psi}\mathrm{rk}(\chi') = \rho$, so $\beta_1, \beta_2 \in [\mathrm{rk}(\chi), \alpha] \cup \{\infty\}$. By the induction hypothesis, $S_k(\beta_1) \models \chi \iff S_k(\beta_2) \models \chi$ for all $\chi \in \Psi$, hence $S_k(\beta_1) \models \theta \iff S_k(\beta_2) \models \theta$.
3. **Restricted divergence ($\theta = \Delta\chi$):** Suppose $S_k(\beta_1) \models \Delta\chi$, witnessed by an infinite $\tau$-path $(p_j)_{j\in\omega}$ with $p_0 \in \mathrm{Reach}_\tau(S_k(\beta_1))$ and $p_j \models \chi$ for all $j \in \omega$. By Lemma 1(2):
   - If $p_0 \in \mathcal{U}_k$, then $p_0 \in \mathrm{Reach}_\tau(S_k(\beta_2))$, so $(p_j)_{j\in\omega}$ itself witnesses $S_k(\beta_2) \models \Delta\chi$.
   - If $p_0 = S_k(\beta_1)$, then $p_1$ is a $\tau$-successor of $S_k(\beta_1)$, so $p_1 \in \mathcal{U}_k \subseteq \mathrm{Reach}_\tau(S_k(\beta_2))$ by Lemma 1(1)–(2); hence the shifted sequence $(p_{j+1})_{j\in\omega}$ witnesses $S_k(\beta_2) \models \Delta\chi$.
4. **Just-before ($\theta = \chi_1 a \chi_2$):** Put $\rho_0 := \max(\mathrm{rk}(\chi_1), \mathrm{rk}(\chi_2))$, so $\rho = \rho_0 + 1 \le \alpha$ and $\beta_1, \beta_2 \ge \rho_0 + 1 > \rho_0$. (In particular, $\rho_0 < \alpha$ and $\rho_0 < \beta_2$.) Suppose $S_k(\beta_1) \models \chi_1 a \chi_2$, witnessed by $s'' \in \mathrm{Reach}_\tau(S_k(\beta_1))$ and $s'$ with $s'' \xrightarrow{(a)} s'$, $s'' \models \chi_1$, and $s' \models \chi_2$.
   - **Subcase $s'' \in \mathcal{U}_k$:** Since $\mathcal{U}_k \subseteq \mathrm{Reach}_\tau(S_k(\beta_2))$ by Lemma 1(2), the same pair $(s'', s')$ witnesses $S_k(\beta_2) \models \theta$.
   - **Subcase $s'' = S_k(\beta_1)$:** Since $\beta_1, \beta_2 \in [\rho_0, \alpha] \cup \{\infty\} \subseteq [\mathrm{rk}(\chi_1), \alpha] \cup \{\infty\}$, the induction hypothesis gives $S_k(\beta_2) \models \chi_1$. We choose $s'_2$ with $S_k(\beta_2) \xrightarrow{(a)} s'_2$ and $s'_2 \models \chi_2$ as follows:
     - If $a \neq \tau$: then $s' = D$, and $S_k(\beta_2)$ has the exact same visible transitions to $D$, so take $s'_2 = D$.
     - If $a = \tau$ and $s' = S_k(\beta_1)$ (reflexive step): take $s'_2 = S_k(\beta_2)$; since $\beta_1, \beta_2 \in [\mathrm{rk}(\chi_2), \alpha] \cup \{\infty\}$, the induction hypothesis gives $S_k(\beta_2) \models \chi_2$.
     - If $a = \tau$ and $s' = u_k$: take $s'_2 = u_k$ (since $S_k(\beta_2) \xrightarrow{\tau} u_k$).
     - If $a = \tau$ and $s' = S_{k+1}(\gamma)$ (with $\gamma \in (\alpha + 1) \cup \{\infty\}$): set $\gamma' := \min(\gamma, \rho_0)$. Because $\gamma' \le \rho_0 < \alpha$ and $\gamma' \le \rho_0 < \beta_2$, the transition $S_k(\beta_2) \xrightarrow{\tau} S_{k+1}(\gamma')$ exists in $\mathcal{L}_\alpha$. If $\gamma \le \rho_0$, then $\gamma' = \gamma$ so $S_{k+1}(\gamma') = s' \models \chi_2$. If $\gamma > \rho_0$, then $\gamma' = \rho_0$, and both $\gamma, \rho_0 \in [\mathrm{rk}(\chi_2), \alpha] \cup \{\infty\}$, so the induction hypothesis gives $S_{k+1}(\rho_0) \models \chi_2$.
   Thus $(S_k(\beta_2), s'_2)$ witnesses $S_k(\beta_2) \models \theta$. $\square$

**Corollary (Proof of the Conjecture).**
1. *(Unrestricted $\Phi^{\Delta}_{\mathit{jb}}$):* For every set-sized formula $\theta \in \Phi^{\Delta}_{\mathit{jb}}$, let $\alpha := \max(1, \mathrm{rk}(\theta))$. In the set-sized LTS $\mathcal{L}_\alpha$, the Theorem gives $S_0(\alpha) \models \theta \iff S_0(\infty) \models \theta$, while Lemma 2(3) gives $S_0(\infty) \models \varphi$ and $S_0(\alpha) \not\models \varphi$. Hence $\varphi$ is not equivalent to $\theta$.
2. *(Cardinal-bounded $\Phi^{\Delta}_{\mathit{jb},\kappa}$):* For every regular uncountable cardinal $\kappa$ (e.g. $\kappa = \aleph_1$, allowing countable conjunctions/disjunctions and containing $\varphi$), every $\theta \in \Phi^{\Delta}_{\mathit{jb},\kappa}$ has $\mathrm{rk}(\theta) < \kappa$, so $\mathcal{L}_{\max(1,\mathrm{rk}(\theta))}$ has cardinality $< \kappa$ (countable for $\kappa = \aleph_1$), and the single LTS $\mathcal{L}_\kappa$ separates $\varphi$ from all of $\Phi^{\Delta}_{\mathit{jb},\kappa}$ simultaneously (via $S_0(\mathrm{rk}(\theta))$ vs $S_0(\infty)$). (For singular uncountable $\kappa$, since $\kappa^+$ is regular we have $\mathrm{rk}(\theta) < \kappa^+$ — and $\mathrm{rk}(\theta)$ can reach or exceed $\kappa$ — so per-formula separation uses $\mathcal{L}_{\max(1,\mathrm{rk}(\theta))}$ of cardinality $\le \kappa$, and the single LTS $\mathcal{L}_{\kappa^+}$ separates $\varphi$ from all of $\Phi^{\Delta}_{\mathit{jb},\kappa}$ simultaneously.) For $\kappa = \aleph_0$, the countable LTS $\mathcal{L}_\omega$ separates $\varphi$ from all finitary formulas in $\Phi^{\Delta}_{\mathit{jb},\aleph_0}$ simultaneously.
3. Since $\Delta\chi \equiv \top \tau \widehat{\Delta}\chi$, replacing $\Delta$ by $\widehat{\Delta}$ in the modal logic for $\mathrm{BB}^\Delta$ yields a **strictly more expressive** logic ($\Phi^{\widehat{\Delta}}_{\mathit{jb}}$ over $\Phi^{\Delta}_{\mathit{jb}}$, and $\Phi^{\widehat{\Delta}}_{\mathit{jb},\kappa}$ over $\Phi^{\Delta}_{\mathit{jb},\kappa}$ for every uncountable cardinal $\kappa$; note $\varphi \notin \Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_0}$, so the finitary case $\kappa = \aleph_0$ only rules out a finitary equivalent of $\varphi$). $\square$

## 5. Independent Verification Receipt

`verify.py` (pure Python stdlib, zero floats/complex literals, zero `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`, AST self-audited) checks finite truncations of $\mathcal{L}_\alpha$ for $\alpha \in \{1,2,3,4,5\}$ with levels $k \in \{0,\dots,5\}$ (`kmax = 5`):
- Exact $\tau$-reachability identity $\mathrm{Reach}_\tau(S_k(\beta)) = \{S_k(\beta)\} \cup \mathcal{U}_k$ and strict ordinal descent on non-$u_k$ $\tau$-steps for finite $\beta$ (checked over `k in range(kmax)`, i.e. $k \in \{0,\dots,4\}$);
- Exact satisfaction $S_k(\beta) \models \psi_i \iff i = k$ and $u_k \not\models \psi_i$ for all $i \in \{0,\dots,5\}$ (checked over `k in range(kmax)`, i.e. $k \in \{0,\dots,4\}$);
- Exhaustive back-and-forth closure of $R_r = \mathrm{id} \cup \{(S_k(\beta_1), S_k(\beta_2)) : \beta_1, \beta_2 \in [r, \alpha] \cup \{\infty\}\}$ into $R_{r-1}$ for all $r = 1..\alpha$ and all $k \in \{0,\dots,5\}$ (including the $\Delta$-shift condition);
- Tightness witness via $\eta_0$ defined by $\eta_{r-1} = \psi_{r-1}$ and $\eta_j = \psi_j \land (\psi_j \tau \eta_{j+1})$ for $j = r-2, \dots, 0$ ($r = 2..5$, $r-1$ nested just-before $\tau$ modalities, rank $r$): $S_0(r-2) \not\models \eta_0$ while $S_0(r-1) \models \eta_0$ and $S_0(\infty) \models \eta_0$.
*(Note: the finite truncation has no infinite $\tau$-paths, so `verify.py` does not evaluate the $\widehat{\Delta}\psi$ or $\Delta$ greatest fixed points directly; those are proved analytically above.)*

## 6. Scope & Non-Claims

- **Infinitely branching LTSs & infinite alphabet:** Each $\mathcal{L}_\alpha$ is infinitely branching over the infinite action set $\{a_j, b_j\}$ (inherent to Example 6.1). Separation on finitely branching / image-finite LTSs or finite alphabets is not claimed.
- **No single countable LTS for $\Phi^{\Delta}_{\mathit{jb},\aleph_1}$:** Separation from $\Phi^{\Delta}_{\mathit{jb},\aleph_1}$ uses a per-formula countable LTS $\mathcal{L}_{\max(1,\mathrm{rk}(\theta))}$ (or the single uncountable LTS $\mathcal{L}_{\omega_1}$), consistent with the paper's p. 21 remark.
- **Finitary fragment ($\kappa = \aleph_0$):** Strict expressiveness of $\Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_0}$ over $\Phi^{\Delta}_{\mathit{jb},\aleph_0}$ is not claimed, since $\varphi \notin \Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_0}$.
- **Foundations & verification:** Works in ZFC (using Replacement for $\sup_{\chi \in \Psi} \mathrm{rk}(\chi)$). Statement verified verbatim against `arXiv:0812.3068v1` (`CoRR.tex`); the published *Fundamenta Informaticae* **93**(4):371–392 (2009) VoR PDF was not inspected directly. Proof is an internally audited written proof with finite-truncation Python sanity checks (not Lean-checked; not peer review).
