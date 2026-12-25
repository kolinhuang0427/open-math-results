# Counterexample to Remark 5.4 (Uniform Self-Type Exposure)

## Claim Refuted

In Cătălin Hrițcu and Jan Schwinghammer, *"A Step-indexed Semantics of Imperative Objects"*, *LMCS* **5**(4:2):1–48 (2009), `doi:10.2168/LMCS-5(4:2)2009`, Remark 5.4 (p. 28) considers the implication:
$$\Sigma \models a : \alpha \;\Longrightarrow\; \exists \alpha' \in \mathrm{Type}.\; \alpha' \triangleleft \alpha \;\land\; \Sigma \models a : \alpha'$$
for a self type $\alpha = [m_d :^{\nu_d} F_d]_{d \in D}$ (Definition 5.1, p. 23), where $\alpha' \triangleleft \alpha$ is self type exposure (Definition 5.2, p. 26). The authors write *"we do not believe that it holds"* (suggesting an obstruction in taking a limit over $k$).

We prove this implication is **false** — and already fails at finite step index $k \le 3$ for the simplest non-trivial self type, with either invariant ($\circ$) or covariant ($+$) variance.

*(Note: Definition 3.8 defines $\Sigma \models a : \tau$ for general semantic type environments $\Sigma$ and location-free terms $a$ with $\mathrm{fv}(a) \subseteq \mathrm{dom}(\Sigma)$; our counterexample uses $\Sigma = \{x \mapsto \alpha\}$ and $a = x$, which also disproves the claim for every non-empty $D$ containing at least one method $m$ with $\nu_m \in \{\circ, +\}$ and $F_m(\xi) = \top$.)*

---

## 1. Construction

Fix two distinct method names $m \neq n$, two distinct heap locations $l_m \neq l_n$, and two distinct variables $x, y$. Define:

- $D := \{m\}$, $\nu_m \in \{\circ, +\}$, $F_m(\xi) := \top$ (manifestly monotonic and non-expansive),
- $\alpha := [m :^{\nu_m} F_m]$,
- $\beta := [m :^\circ (\lambda \xi.\top),\, n :^\circ (\lambda \xi.\top)]$,
- $\Sigma := \{x \mapsto \alpha\}$,
- $a := x$ (location-free, with $\mathrm{fv}(a) = \{x\} \subseteq \mathrm{dom}(\Sigma)$).

By Definition 3.8 (p. 12) and Definition 3.7 (p. 12), for any $k \ge 0$, $\Psi$, and $\sigma :_{k,\Psi} \Sigma$, we have $\sigma(x) :_{k,\Psi} \alpha$ by definition of $\sigma :_{k,\Psi} \Sigma$. Thus:
$$\Sigma \models x : \alpha.$$

*(Moreover, $\beta \subseteq \alpha$ by `(SemSubObj-Self)` and `(SemSubObjVar-Self)` (Figure 12, p. 23), since $D = \{m\} \subseteq \{m, n\}$, $F_m(\xi) = \top$ matches both fields, and $\circ$ subtypes both $\circ$ and $+$.)*

---

## 2. Two Concrete Witnesses

Let $\mathrm{id} := \lambda(y)\, y \in \mathrm{CVal}$.

First observe that for **every** semantic type $\tau \in \mathrm{Type}$, every $k \ge 0$, and every $\Psi \in \mathrm{HeapTyping}_k$,
$$\langle k, \Psi, \mathrm{id} \rangle \in \tau \to \top.$$
*Proof:* Let $j < k$, $\Psi'$ with $(k, \Psi) \sqsubseteq (j, \Psi')$, and $u \in \mathrm{CVal}$ with $\langle j, \Psi', u \rangle \in \tau$. We need $\{\!\{y \mapsto u\}\!\}(y) = u :_{j,\Psi'} \top$. For any $i < j$ and $h, h', b$ with $h :_j \Psi'$, $\langle h, u \rangle \to^i \langle h', b \rangle$, and $\langle h', b \rangle \not\to$, since $u \in \mathrm{CVal}$ is already irreducible, $i = 0$, $h' = h$, and $b = u$. Taking $\Psi'' := \Psi'$, we have $(j, \Psi') \sqsubseteq (j, \Psi')$ (Prop. A.1), $h :_j \Psi'$, and $\langle j, \Psi', u \rangle \in \top$. $\square$

Also note that for any object type $\gamma = [m_e :^{\mu_e} (\lambda\xi.\top)]_{e \in E}$, any $k \ge 0$, any locations $\{l_e\}_{e \in E} \subseteq \mathrm{dom}(\Psi)$ (not necessarily distinct), and any $\Psi \in \mathrm{HeapTyping}_k$ with $\lfloor \Psi(l_e) \rfloor_k = \lfloor \gamma \to \top \rfloor_k$ for all $e \in E$, we have
$$\langle k, \Psi, \{m_e = l_e\}_{e \in E} \rangle \in \gamma.$$
*Proof by complete induction on $k$:* Choose $\alpha'' := \gamma \in \mathrm{Type}$ (Prop. 3.21 / §5.1). Condition `(Obj-1)` ($\lfloor \gamma \rfloor_k \subseteq \lfloor \gamma \rfloor_k$) is trivial. Condition `(Obj-2-self)` holds because $\lfloor \Psi(l_e) \rfloor_k = \lfloor \gamma \to \top \rfloor_k$ gives $\langle k, \Psi, l_e \rangle \in \mathrm{ref}_\circ(\gamma \to \top) \subseteq \mathrm{ref}_{\mu_e}(\gamma \to \top)$ (Defs. 3.16–3.18). For `(Obj-3)`, let $j < k$, $(k, \Psi) \sqsubseteq (j, \Psi')$, and $\{m_e = l'_e\}_{e \in E}$ satisfy $\lfloor \Psi' \rfloor_j(l'_e) = \lfloor \Psi \rfloor_j(l_e)$ for all $e \in E$. Then $\lfloor \lfloor \Psi' \rfloor_j(l'_e) \rfloor_j = \lfloor \Psi(l_e) \rfloor_j = \lfloor \lfloor \gamma \to \top \rfloor_k \rfloor_j = \lfloor \gamma \to \top \rfloor_j$, so the induction hypothesis gives $\langle j, \lfloor \Psi' \rfloor_j, \{m_e = l'_e\}_{e \in E} \rangle \in \gamma$. $\square$

Now define:

1. **Witness 1 (at $k = 1$):**
   $$v_1 := \{m = l_m\}, \qquad \Psi_1 := \lfloor \{l_m \mapsto \alpha \to \top\} \rfloor_1, \qquad h_1 := \{l_m \mapsto \mathrm{id}\}.$$
   - $h_1 :_1 \Psi_1$ (Def. 3.5): $\mathrm{dom}(\Psi_1) = \{l_m\} = \mathrm{dom}(h_1)$, and for the unique $j < 1$ ($j = 0$), $\langle 0, \lfloor \Psi_1 \rfloor_0, \mathrm{id} \rangle \in \lfloor \alpha \to \top \rfloor_1 = \Psi_1(l_m)$ (since $\langle 0, \lfloor \Psi_1 \rfloor_0, \mathrm{id} \rangle \in \alpha \to \top$ and $0 < 1$).
   - $\langle 1, \Psi_1, v_1 \rangle \in \alpha$ by the lemma above applied to $\gamma = \alpha$, since $\lfloor \Psi_1(l_m) \rfloor_1 = \lfloor \alpha \to \top \rfloor_1$.
   - Hence $v_1 :_{1, \Psi_1} \alpha$ by Proposition A.3(1) (p. 36).

2. **Witness 2 (at $k = 3$):**
   $$v_2 := \{m = l_m,\, n = l_n\}, \qquad \Psi_2 := \lfloor \{l_m \mapsto \beta \to \top,\, l_n \mapsto \beta \to \top\} \rfloor_3, \qquad h_2 := \{l_m \mapsto \mathrm{id},\, l_n \mapsto \mathrm{id}\}.$$
   - $h_2 :_3 \Psi_2$ (Def. 3.5): $\mathrm{dom}(\Psi_2) = \{l_m, l_n\} = \mathrm{dom}(h_2)$, and for each $j \in \{0, 1, 2\}$ and $l \in \{l_m, l_n\}$, $\langle j, \lfloor \Psi_2 \rfloor_j, \mathrm{id} \rangle \in \beta \to \top$, hence $\in \lfloor \beta \to \top \rfloor_3 = \Psi_2(l)$ since $j < 3$.
   - $\langle 3, \Psi_2, v_2 \rangle \in \beta$ by the lemma above applied to $\gamma = \beta$.
   - Since $\beta \subseteq \alpha$, we get $\langle 3, \Psi_2, v_2 \rangle \in \alpha$, and hence $v_2 :_{3, \Psi_2} \alpha$ by Proposition A.3(1).

*(Note: $\Psi_1 \in \mathrm{HeapTyping}_1$ and $\Psi_2 \in \mathrm{HeapTyping}_3$ explicitly satisfy the stratification invariant of §3.1!)*

---

## 3. Proof of Contradiction

Suppose for contradiction that there exists $\alpha' \in \mathrm{Type}$ such that $\alpha' \triangleleft \alpha$ and $\Sigma \models x : \alpha'$.

1. **Membership of Witness 1 in $\alpha'$:**
   Set $\sigma_1 := \{x \mapsto v_1\}$. Since $v_1 :_{1, \Psi_1} \alpha$, we have $\sigma_1 :_{1, \Psi_1} \Sigma$. From $\Sigma \models x : \alpha'$ we obtain $v_1 :_{1, \Psi_1} \alpha'$. Since $1 > 0$ and $h_1 :_1 \Psi_1$, Proposition A.3(2) (p. 36) yields:
   $$\langle 1, \Psi_1, v_1 \rangle \in \alpha'.$$

2. **Membership of Witness 2 in $\alpha'$:**
   Set $\sigma_2 := \{x \mapsto v_2\}$. Since $v_2 :_{3, \Psi_2} \alpha$, we have $\sigma_2 :_{3, \Psi_2} \Sigma$. From $\Sigma \models x : \alpha'$ we obtain $v_2 :_{3, \Psi_2} \alpha'$. Since $3 > 0$ and $h_2 :_3 \Psi_2$, Proposition A.3(2) yields:
   $$\langle 3, \Psi_2, v_2 \rangle \in \alpha'.$$

3. **Applying self type exposure $\alpha' \triangleleft \alpha$ to Witness 2:**
   Since $\alpha' \triangleleft \alpha$, $D = \{m\} \subseteq \{m, n\}$, and $\langle 3, \Psi_2, v_2 \rangle \in \alpha'$, condition `(Obj-2-self)` of Definition 5.2 (p. 26) gives:
   $$\langle 3, \Psi_2, l_m \rangle \in \mathrm{ref}_{\nu_m}(\alpha' \to F_m(\alpha')) = \mathrm{ref}_{\nu_m}(\alpha' \to \top).$$
   By Definition 3.16 (if $\nu_m = \circ$) or Definition 3.17 (if $\nu_m = +$), we obtain:
   $$\lfloor \beta \to \top \rfloor_3 = \lfloor \Psi_2(l_m) \rfloor_3 \subseteq \lfloor \alpha' \to \top \rfloor_3.$$
   *(For $\nu_m = \circ$, equality holds; for both $\circ$ and $+$, the inclusion $\subseteq$ holds.)*

4. **Separating procedure $f := \lambda(y)\, y.n \in \mathrm{CVal}$:**
   Consider the triple $\langle 2, \emptyset, f \rangle$ (note $\emptyset \in \mathrm{HeapTyping}_2$ and $2 < 3$).

   - **Claim A:** $\langle 2, \emptyset, f \rangle \in \beta \to \top$.
     *Proof:* Let $j < 2$, $\Psi' \in \mathrm{HeapTyping}_j$ with $(2, \emptyset) \sqsubseteq (j, \Psi')$, and $u \in \mathrm{CVal}$ with $\langle j, \Psi', u \rangle \in \beta$. We must show $u.n :_{j, \Psi'} \top$ (Def. 3.13, p. 14).
     Let $i < j$, $h, h', b$ satisfy $h :_j \Psi'$, $\langle h, u.n \rangle \to^i \langle h', b \rangle$, and $\langle h', b \rangle \not\to$ (Def. 3.6, p. 12).
     - If $j = 0$, no $i < 0$ exists (vacuous).
     - If $j = 1$, then $i = 0$, so $h' = h$ and $b = u.n$ must be irreducible in $h$. However, $\langle 1, \Psi', u \rangle \in \beta$ entails $u = \{m_e = l'_e\}_{e \in E}$ with $n \in E$ and $\langle 1, \Psi', l'_n \rangle \in \mathrm{ref}_\circ(\dots)$, so $l'_n \in \mathrm{dom}(\Psi') \subseteq \mathrm{dom}(h)$ (Def. 3.5). Therefore rule `(Red-Inv)` (Fig. 3, p. 5) applies:
       $$\langle h, u.n \rangle \longrightarrow \langle h, h(l'_n)\, u \rangle,$$
       contradicting $\langle h, u.n \rangle \not\to$.
     Hence $u.n :_{j, \Psi'} \top$ holds vacuously for all $j < 2$. $\square$

   - By step 3 and $2 < 3$, Claim A implies $\langle 2, \emptyset, f \rangle \in \lfloor \beta \to \top \rfloor_3 \subseteq \lfloor \alpha' \to \top \rfloor_3$, so:
     $$\langle 2, \emptyset, f \rangle \in \alpha' \to \top.$$

   - **Claim B:** $\langle 2, \emptyset, f \rangle \notin \alpha' \to \top$.
     *Proof:* Instantiate Definition 3.13 at $j = 1 < 2$, $\Psi' = \Psi_1 \in \mathrm{HeapTyping}_1$, and $u = v_1$. We have $(2, \emptyset) \sqsubseteq (1, \Psi_1)$ (since $1 \le 2$ and $\mathrm{dom}(\emptyset) = \emptyset \subseteq \{l_m\}$) and $\langle 1, \Psi_1, v_1 \rangle \in \alpha'$ (by step 1). Thus $\langle 2, \emptyset, f \rangle \in \alpha' \to \top$ would require:
     $$v_1.n :_{1, \Psi_1} \top.$$
     Unfolding Definition 3.6 at $i = 0 < 1$ and $h = h_1$ (where $h_1 :_1 \Psi_1$): $\langle h_1, v_1.n \rangle \to^0 \langle h_1, v_1.n \rangle$, and since $v_1 = \{m = l_m\}$ does not contain method $n$ (and $v_1 \in \mathrm{CVal}$), no rule of Figure 3 or `(Red-Ctx)` applies, so $\langle h_1, v_1.n \rangle \not\to$. Hence $v_1.n :_{1, \Psi_1} \top$ would require some $\Psi''$ with $\langle 1, \Psi'', v_1.n \rangle \in \top$, which is impossible because $v_1.n \notin \mathrm{CVal}$ (by definition $\top = \{\langle j, \Psi, v \rangle \mid v \in \mathrm{CVal}\}$, p. 13). $\square$

Claims A and B contradict each other. Therefore no $\alpha' \in \mathrm{Type}$ satisfies $\alpha' \triangleleft \alpha$ and $\Sigma \models x : \alpha'$. $\square$

---

## 4. Remarks on Sharpness & Double-Check

1. **Direct verification of Prop. A.3(2) without black-boxing:** Even if one unpacks `v_1 :_{1,Ψ_1} α'` directly from Def. 3.6 at $j = 0$, $h = h_1$: it yields $\Psi'_1$ with $(1, \Psi_1) \sqsubseteq (1, \Psi'_1)$, $h_1 :_1 \Psi'_1$, and $\langle 1, \Psi'_1, v_1 \rangle \in \alpha'$. Since $\mathrm{dom}(\Psi_1) \subseteq \mathrm{dom}(\Psi'_1) \subseteq \mathrm{dom}(h_1) = \{l_m\}$, we get $\mathrm{dom}(\Psi'_1) = \{l_m\}$ and $\lfloor \Psi'_1 \rfloor_1 = \Psi_1$, so closure under state extension (Def. 3.4) with $(1, \Psi'_1) \sqsubseteq (1, \Psi_1)$ gives $\langle 1, \Psi_1, v_1 \rangle \in \alpha'$. The identical argument on $h_2$ gives $\mathrm{dom}(\Psi'_2) = \{l_m, l_n\}$ and $\lfloor \Psi'_2 \rfloor_3 = \Psi_2$, hence $\langle 3, \Psi_2, v_2 \rangle \in \alpha'$.
2. **Exactness of $\nu_m \in \{\circ, +\}$:** If instead $\alpha = [m :^- (\lambda\xi.\top)]$, then $\alpha \triangleleft \alpha$ holds trivially (for any $\langle k, \Psi, v \rangle \in \alpha$, Def. 5.1 gives $\alpha''$ with $\lfloor \alpha'' \rfloor_k \subseteq \lfloor \alpha \rfloor_k$ and $\langle k, \Psi, l_m \rangle \in \mathrm{ref}_-(\alpha'' \to \top)$; contravariance of $\to$ gives $\lfloor \alpha \to \top \rfloor_k \subseteq \lfloor \alpha'' \to \top \rfloor_k \subseteq \lfloor \Psi(l_m) \rfloor_k$, so `(Obj-2-self)` holds for $\alpha' = \alpha$, and `(Obj-3)` follows because Def. 5.1's `(Obj-3)` yields $\langle j, \lfloor \Psi' \rfloor_j, \{m_e = l'_e\}_{e \in E} \rangle \in \alpha''$ for $j < k$, which lies in $\lfloor \alpha'' \rfloor_k \subseteq \lfloor \alpha \rfloor_k \subseteq \alpha$ by `(Obj-1)`). Thus $\nu_m \in \{\circ, +\}$ is necessary for the failure.
3. **Remark on Remark 5.4's heuristic:** The authors' remark attributes the failure to an inability to take a limit of a sequence $\alpha'_k$ as $k \to \infty$. Our counterexample shows the failure is even stronger: no single $\alpha' \triangleleft \alpha$ works even for $\alpha$ truncated to $k = 3$, because $\alpha' \triangleleft \alpha$ forces $\lfloor \alpha' \to \top \rfloor_3$ to contain functions that rely on methods absent from other objects in $\lfloor \alpha' \rfloor_2$.
4. **Why `(Obj-2-self)` works for `⟨k, Ψ, l_m⟩`:** Notice that in Definition 5.2 (p. 26), `(Obj-2-self)` requires $\langle k, \Psi, l_d \rangle \in \mathrm{ref}_{\nu_d}(\alpha' \to F_d(\alpha'))$ for **every** $d \in D$, and in Definition 3.16–3.17, $\mathrm{ref}_\circ(\tau)$ compares $\lfloor \Psi(l) \rfloor_k = \lfloor \tau \rfloor_k$ while $\mathrm{ref}_+(\tau)$ requires $\lfloor \Psi \rfloor_k(l) \subseteq \lfloor \tau \rfloor_k$ — both with index $k$ (not $k - 1$). And even if the index were $k - 1$, taking Witness 2 at $k = 4$ gives the exact same contradiction at $\langle 2, \emptyset, f \rangle$ since $2 < 3 = k - 1$!
5. **Executable check:** [verify.py](verify.py) (zero-float, AST-clean) checks every predicate, reduction step, state extension, variance case ($\circ$, $+$, and contrast $-$), and index inequality directly.
