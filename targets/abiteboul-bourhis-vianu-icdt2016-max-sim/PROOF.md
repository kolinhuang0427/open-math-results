# Counterexample: Maximum Simulations Without `hide` Need Not Exist

- **Target:** [TARGET.md](TARGET.md) — Serge Abiteboul, Pierre Bourhis, and Victor Vianu, *"A Formal Study of Collaborative Access Control in Distributed Datalog"*, *LIPIcs* **48** (*ICDT 2016*), pp. 10:1–10:17, 2016 (`doi:10.4230/LIPIcs.ICDT.2016.10`; VoR PDF SHA-256 `c678a1fb1271fc8f15de1cb675ecea4edd40f6d6e52095a99ce77e66952c10bb`).
- **Location:** **Section 5** (*Achieving dissemination goals*), **PDF p. 11 (p. 10:11)**.
- **Result:** **NO (explicit counterexample).** Even on a 2-peer schema $\sigma$ with $\mathrm{dom}(\sigma) = \{p, q\}$, a 1-rule policy $P_{\mathrm{pol}}$ that is *local* (in the sense of Definition 13, p. 10:9) for $P, P_1, P_2$, and a 3-rule goal program $P$, **no** finite d-datalog application program $P_{\mathrm{app}}$ without `hide` is a maximum simulation of $P$ under $P_{\mathrm{pol}}$.
- **Scope:** This refutes the exact open question on p. 10:11 for simulations **without `hide`**. It does not affect the declassification result with `hide` under assumption $(\dagger)$ (Section 5, p. 10:12, Theorem 26), nor the static-policy positive result (`mac(P, P_pol)` in Theorem 25(ii), p. 10:12).

---

## 1. Exact Statement Refuted

Following Definitions 1, 3, and 5 (pp. 10:3–10:6) and Section 5 (p. 10:11):

- A schema $\sigma$ has a finite peer set $\mathrm{dom}(\sigma) \subseteq \mathcal{P}$, associating to each $r \in \mathrm{dom}(\sigma)$ finite sets of extensional relations $\mathrm{ext}(r) \subseteq \mathrm{Ext}$ and intensional relations $\mathrm{int}(r) \subseteq \mathrm{Int}$ with arities, including $\mathrm{acl}@r$ of arity $2$ in $\mathrm{int}(r)$. The set of constants is $\mathcal{D} = \mathcal{P} \cup \mathcal{D}_p \cup \mathrm{Ext} \cup \mathrm{Int}$ (where $\mathcal{D}_p$ is an infinite set of pure data values).
- A **d-datalog rule** (Definition 1, p. 10:3) has the form
  $$Z_0@z(\bar{x}_0) \mathrel{:\text{--}} R_1@r(\bar{x}_1), \dots, R_k@r(\bar{x}_k)$$
  with $r \in \mathrm{dom}(\sigma)$, $k \ge 0$, each $R_i \in \sigma(r)$ ($i \ge 1$), $\bar{x}_i$ vectors of variables and constants in $\mathcal{D}$ of proper arity, $z \in \mathrm{dom}(\sigma) \cup \mathcal{V}$, $Z_0 \in \mathrm{Int} \cup \mathcal{V}$, and every variable occurring in the head occurring in some $\bar{x}_i$ ($i \ge 1$). In a **d-datalog$^{\mathrm{ac}}$** program $P_{\mathrm{pol}} \cup P_{\mathrm{app}}$ (Section 3, pp. 10:4–10:5), no body relation $R_i$ is $\mathrm{acl}$, every rule of $P_{\mathrm{app}}$ has $Z_0 \neq \mathrm{acl}$, and every rule of $P_{\mathrm{pol}}$ has head $\mathrm{acl}@r(Z, z)$ for some terms $Z, z$.
- The semantics of $P_{\mathrm{pol}} \cup P_{\mathrm{app}}$ is defined via the access-control-free d-datalog program $\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}$ of **Definition 5** (pp. 10:5–10:6), which introduces intensional relations $\widehat{R}@r$ of arity $\mathrm{arity}(R@r) + 1$ for every $R@r \in \sigma(r)$ with $R \neq \mathrm{acl}$, and contains:
  1. $\widehat{R}@r(\bar{x}, r) \mathrel{:\text{--}} R@r(\bar{x})$ for each $r \in \mathrm{dom}(\sigma)$ and $R \in \mathrm{ext}(r)$;
  2. $\widehat{R}@r(\bar{x}, z) \mathrel{:\text{--}} \mathrm{acl}@r(R, z), R@r(\bar{x})$ for each $r \in \mathrm{dom}(\sigma)$ and $R \in \mathrm{ext}(r)$;
  3. for each rule $\mathrm{acl}@r(Z, z) \mathrel{:\text{--}} R_1@r(\bar{x}_1), \dots, R_k@r(\bar{x}_k)$ in $P_{\mathrm{pol}}$, the rule
     $$\mathrm{acl}@r(Z, z) \mathrel{:\text{--}} \widehat{R}_1@r(\bar{x}_1, r), \dots, \widehat{R}_k@r(\bar{x}_k, r);$$
  4. for each rule $Z_0@z(\bar{x}_0) \mathrel{:\text{--}} R_1@r(\bar{x}_1), \dots, R_k@r(\bar{x}_k)$ in $P_{\mathrm{app}}$ and each intensional relation $R_0 \neq \mathrm{acl}$ occurring in the schema, the rule
     $$\widehat{R}_0@z(\bar{x}_0, y) \mathrel{:\text{--}} Z_0 = R_0,\, \widehat{R}_1@r(\bar{x}_1, y), \dots, \widehat{R}_k@r(\bar{x}_k, y),\, \widehat{R}_1@r(\bar{x}_1, z), \dots, \widehat{R}_k@r(\bar{x}_k, z)$$
     (where $y$ is a fresh variable, and by **Footnote 1**, p. 10:6, the equality $Z_0 = R_0$ is simulated by substituting the constant $R_0$ for $Z_0$ everywhere in the rule);
  5. $R@r(\bar{x}) \mathrel{:\text{--}} \widehat{R}@r(\bar{x}, r)$ for each $r \in \mathrm{dom}(\sigma)$ and $R \in \mathrm{int}(r)$.

  The state semantics is $[(P_{\mathrm{pol}} \cup P_{\mathrm{app}})](I) := \{R@r(\bar{a}) \in \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I) \mid r \in \mathrm{dom}(\sigma),\, R \in \mathrm{int}(r)\}$, evaluated over the active domain $\mathrm{adom}$ consisting of all values occurring in the program, $I$, or $\mathrm{dom}(\sigma)$ (Definition 3, p. 10:4).

Given a goal d-datalog program $P$ over $\sigma$ and a policy program $P_{\mathrm{pol}}$ over $\sigma$, a d-datalog program $P_{\mathrm{app}}$ without `hide` (using the relations of $P$, the fixed peer set $\mathrm{dom}(\sigma)$, no additional extensional relations, and possibly additional finite intensional relations) is a **maximum simulation** of $P$ under $P_{\mathrm{pol}}$ (Section 5, p. 10:11) if:
1. $[(P_{\mathrm{pol}} \cup P_{\mathrm{app}})] \subseteq P$, and
2. for every d-datalog program $P'_{\mathrm{app}}$ without `hide` such that $[(P_{\mathrm{pol}} \cup P'_{\mathrm{app}})] \subseteq P$, we have $[(P_{\mathrm{pol}} \cup P'_{\mathrm{app}})] \subseteq [(P_{\mathrm{pol}} \cup P_{\mathrm{app}})]$.

Here inclusions compare projections onto the non-$\mathrm{acl}$ intensional relations of $P$ for every extensional instance $I$ over $\sigma$ (matching Example 21, p. 10:11, where $P_{\mathrm{pol}}$ derives $\mathrm{acl}$ facts not present in the goal program $P$).

The open question on PDF p. 11 (p. 10:11) states verbatim:

> The question of whether a maximum simulation always exists remains open. Moreover, there does not exist an algorithm building a maximum simulation, if such exists.

---

## 2. Counterexample Construction

Define the 2-peer schema $\sigma$ with $\mathrm{dom}(\sigma) = \{p, q\}$:
- $\mathrm{ext}(p) = \{A/1,\, C/1,\, E/1\}$, $\mathrm{ext}(q) = \emptyset$;
- $\mathrm{int}(p) = \{T/1,\, \mathrm{acl}/2\}$, $\mathrm{int}(q) = \{S/1,\, \mathrm{acl}/2\}$.

Define the 1-rule policy $P_{\mathrm{pol}}$ and 3-rule goal program $P$:
- **Policy $P_{\mathrm{pol}}$:**
  $$\mathrm{acl}@p(E, q) \mathrel{:\text{--}} T@p(x).$$
- **Goal program $P$:**
  $$T@p(x) \mathrel{:\text{--}} A@p(x), \qquad T@p(x) \mathrel{:\text{--}} C@p(x), \qquad S@q(x) \mathrel{:\text{--}} E@p(x),\, C@p(y).$$

**Legality and policy class:** Every rule of $P$ satisfies Definition 1 (all body atoms come from peer $p$, the head variable $x$ appears in the body, the body-only variable $y$ is permitted, and no body or head relation is $\mathrm{acl}$). The policy rule $\mathrm{acl}@p(E, q) \mathrel{:\text{--}} T@p(x)$ is a legal access-control rule ($E \in \mathrm{Ext} \subseteq \mathcal{D}$, $q \in \mathcal{P} \subseteq \mathcal{D}$, no head variables, $T \in \sigma(p) \setminus \{\mathrm{acl}\}$). Moreover, by **Definition 13** (p. 10:9), $P_{\mathrm{pol}}$ is *local* for $P$ (and for $P_1, P_2$ below), since $T@p$ depends only on the local extensional relations $A@p, C@p$; it is neither *static* nor *simple* (consistent with Theorem 25(ii), p. 10:12, which guarantees existence of a maximum simulation for static policies — note that the prose sentence immediately following Theorem 25(ii) writes "simple" while the theorem statement itself specifies "static").

For every extensional instance $I$ over $\sigma$, the access-control-free semantics of $P$ is:
$$P(I) = \{T@p(u) : A@p(u) \in I \text{ or } C@p(u) \in I\} \cup \{S@q(u) : E@p(u) \in I \text{ and } I(C@p) \neq \emptyset\}.$$

---

## 3. Two Valid Simulations $P_1$ and $P_2$

1. **Program $P_1$:** $T@p(x) \mathrel{:\text{--}} A@p(x)$.
   Under Definition 5, $\widehat{P_{\mathrm{pol}} \cup P_1}(I)$ derives $\widehat{T}@p(u, p)$ iff $A@p(u) \in I$, and contains no rule with head relation $\widehat{S}@q$ or $S@q$. Thus (projected on $\{T@p, S@q\}$),
   $$[(P_{\mathrm{pol}} \cup P_1)](I) = \{T@p(u) : A@p(u) \in I\} \subseteq P(I) \qquad (\forall I).$$

2. **Program $P_2$:** $T@p(x) \mathrel{:\text{--}} C@p(x); \quad S@q(x) \mathrel{:\text{--}} E@p(x)$.
   Under Definition 5:
   - If $I(C@p) = \emptyset$, then $\widehat{C}@p$ is empty, so $\widehat{T}@p$ is never derived, so $\mathrm{acl}@p(E, q)$ is never derived (Rule 3), so $\widehat{E}@p(\cdot, q)$ is never derived (Rule 2), so Rule 4 for $S@q(x) \mathrel{:\text{--}} E@p(x)$ never fires (it requires $\widehat{E}@p(x, q)$ in the body). Hence (projected on $\{T@p, S@q\}$) $[(P_{\mathrm{pol}} \cup P_2)](I) = \emptyset \subseteq P(I)$.
   - If $I(C@p) \neq \emptyset$, then $\widehat{T}@p(v, p)$ is derived for every $v \in I(C@p)$, triggering $\mathrm{acl}@p(E, q)$ and hence $\widehat{E}@p(u, p)$ and $\widehat{E}@p(u, q)$ for every $u \in I(E@p)$. Thus (projected on $\{T@p, S@q\}$)
     $$[(P_{\mathrm{pol}} \cup P_2)](I) = \{T@p(v) : C@p(v) \in I\} \cup \{S@q(u) : E@p(u) \in I\} \subseteq P(I).$$

*(Note: the union $P_1 \cup P_2$ fails validity: on $I = \{A@p(d_0), E@p(d_1)\}$, $P_1$ derives $T@p(d_0)$ and triggers $\mathrm{acl}@p(E, q)$, enabling $P_2$'s rule to leak $S@q(d_1) \notin P(I)$.)*

---

## 4. Proof That No Maximum Simulation Exists

Suppose for contradiction that some finite d-datalog program $P_{\mathrm{app}}$ without `hide` — over a schema $\sigma' \supseteq \sigma$ with the same peer set $\mathrm{dom}(\sigma') = \{p, q\}$, the same extensional relations $\mathrm{ext}(\sigma') = \mathrm{ext}(\sigma)$, and possibly an arbitrary finite set of additional intensional relations — is a maximum simulation of $P$ under $P_{\mathrm{pol}}$.

Because $P_{\mathrm{app}}$ is finite and $\mathcal{D}_p$ is infinite, pick two distinct pure data values $d_0, d_1 \in \mathcal{D}_p$ that do not occur as constants in $P_{\mathrm{app}}$ (nor in $P_{\mathrm{pol}}$, which contains no pure data constants). Define three extensional instances over $\sigma$:
$$I_1 := \{A@p(d_0)\}, \qquad I_2 := \{C@p(d_0),\, E@p(d_1)\}, \qquad I_3 := \{A@p(d_0),\, E@p(d_1)\}.$$
Observe that $I_2$ and $I_3$ induce the **exact same** active domain:
$$\mathrm{adom}(\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}, I_2, \{p, q\}) = \mathrm{adom}(\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}, I_3, \{p, q\}),$$
because both $I_2$ and $I_3$ contribute exactly $\{d_0, d_1\}$ to the active domain (in addition to the constants occurring in $\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}$ and $\mathrm{dom}(\sigma') = \{p, q\}$).

Write $K := \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_3)$ for the least fixpoint of $\Gamma_{\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}}$ containing $I_3$.

### Step 1: Peer $q$ gains access to $E@p(d_1)$ on $I_3$

Since $P_1$ is a valid simulation, maximality of $P_{\mathrm{app}}$ on $I_1$ yields
$$T@p(d_0) \in [(P_{\mathrm{pol}} \cup P_1)](I_1) \subseteq [(P_{\mathrm{pol}} \cup P_{\mathrm{app}})](I_1).$$
Because $T@p$ is intensional, Rule (5) of Definition 5 is the only rule deriving $T@p(d_0)$ in $\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_1)$, so $\widehat{T}@p(d_0, p) \in \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_1)$. By Rule (3) applied to $\mathrm{acl}@p(E, q) \mathrel{:\text{--}} T@p(x) \in P_{\mathrm{pol}}$, we obtain $\mathrm{acl}@p(E, q) \in \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_1)$. Since $I_1 \subseteq I_3$ and $\Gamma_{\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}}$ is monotonic (Definition 3, p. 10:4), we get $\mathrm{acl}@p(E, q) \in K$. Since $E@p(d_1) \in I_3$, Rules (1) and (2) of Definition 5 give **both**
$$\widehat{E}@p(d_1, p) \in K \qquad \text{and} \qquad \widehat{E}@p(d_1, q) \in K.$$

### Step 2: $S@q(d_1)$ is derived on $I_2$

Since $P_2$ is a valid simulation and $I_2(C@p) = \{d_0\} \neq \emptyset$, maximality of $P_{\mathrm{app}}$ on $I_2$ yields
$$S@q(d_1) \in [(P_{\mathrm{pol}} \cup P_2)](I_2) \subseteq [(P_{\mathrm{pol}} \cup P_{\mathrm{app}})](I_2).$$
Again by Rule (5) of Definition 5, $\widehat{S}@q(d_1, q) \in \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_2)$.

### Step 3: Transfer Lemma (Induction on Fixpoint Stages)

Let $J_0 := I_2$ and $J_{m+1} := \Gamma_{\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}}(J_m)$ for all $m \ge 0$, so that $\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_2) = \bigcup_{m \ge 0} J_m$.

**Claim.** For every $m \ge 0$ and every barred fact $\widehat{R}@r(\bar{u}, y) \in J_m$ with $y \in \{p, q\}$ such that **either $y = q$ or $r = q$**, **both** $\widehat{R}@r(\bar{u}, p) \in K$ and $\widehat{R}@r(\bar{u}, q) \in K$.

*Proof.* By induction on $m$.
- **Base case ($m = 0$):** $J_0 = I_2$ contains only extensional facts and hence no barred facts.
- **Inductive step ($m \to m + 1$):** Suppose $\widehat{R}_0@z_0(\bar{u}, y) \in J_{m+1} \setminus J_m$ with $z_0, y \in \{p, q\}$ and ($y = q$ or $z_0 = q$). It must be derived by Rule (1), (2), or (4) of Definition 5 (Rules (3) and (5) derive only $\mathrm{acl}$ facts and unbarred intensional facts, respectively; notice Rule (4) explicitly excludes $R_0 = \mathrm{acl}$ even when $Z_0$ is a variable).
  - *Rule (1)* ($\widehat{R}@r(\bar{x}, r) \mathrel{:\text{--}} R@r(\bar{x})$ with $R \in \mathrm{ext}(r)$): Since $\mathrm{ext}(q) = \emptyset$, this forces $r = p$ and $y = p$, contradicting ($y = q$ or $r = q$).
  - *Rule (2)* ($\widehat{R}@r(\bar{x}, y) \mathrel{:\text{--}} \mathrm{acl}@r(R, y), R@r(\bar{x})$ with $R \in \mathrm{ext}(r)$): Since $\mathrm{ext}(q) = \emptyset$, we have $r = p$, and therefore $y = q$. Because $P_{\mathrm{app}}$ contains no $\mathrm{acl}$ rules (Section 3, p. 10:5) and the sole rule of $P_{\mathrm{pol}}$ is $\mathrm{acl}@p(E, q) \mathrel{:\text{--}} T@p(x)$, the only $\mathrm{acl}$ fact derivable in $J_m$ is $\mathrm{acl}@p(E, q)$. Thus $R = E$. Since $I_2(E@p) = \{d_1\}$, we have $\bar{u} = (d_1)$. By Step 1, both $\widehat{E}@p(d_1, p)$ and $\widehat{E}@p(d_1, q)$ belong to $K$.
  - *Rule (4)* (with $R_0 \neq \mathrm{acl}$ intensional in $\sigma'$):
    $$\widehat{R}_0@z(\bar{x}_0, y) \mathrel{:\text{--}} Z_0 = R_0,\, \widehat{R}_1@r(\bar{x}_1, y), \dots, \widehat{R}_k@r(\bar{x}_k, y),\, \widehat{R}_1@r(\bar{x}_1, z), \dots, \widehat{R}_k@r(\bar{x}_k, z),$$
    where $Z_0 = R_0$ is implemented by substituting $R_0$ for $Z_0$ everywhere in the rule (Definition 5, Footnote 1, p. 10:6), and $y$ is a fresh variable distinct from $Z_0, z$, and all variables in $\bar{x}_0, \dots, \bar{x}_k$. Suppose this rule fires in $J_m$ under a valuation $\nu$ into $\mathrm{adom}(\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}, I_2, \{p, q\})$ with $\nu(z) = z_0 \in \{p, q\}$, $\nu(\bar{x}_0) = \bar{u}$, and $\nu(y) = y_0 \in \{p, q\}$ satisfying ($y_0 = q$ or $z_0 = q$). Note that $\nu$ maps every variable into $\mathrm{adom}(\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}, I_3, \{p, q\})$ because the two active domains coincide, and $\widehat{R}_0@z_0(\bar{u}, y')$ is a valid fact for $\widehat{\sigma'}$ for both $y' = p$ and $y' = q$.
    - If $k = 0$ (bodyless rule, with no barred body atoms), modifying $\nu$ on the fresh variable $y$ to $\nu_{y'}$ (setting $\nu_{y'}(y) := y'$) gives a valid instantiation of the same rule in $K$ for both $y' = p$ and $y' = q$, so both $\widehat{R}_0@z_0(\bar{u}, p) \in K$ and $\widehat{R}_0@z_0(\bar{u}, q) \in K$.
    - If $k \ge 1$, since at least one of $y_0, z_0$ equals $q$, every $i \in \{1, \dots, k\}$ satisfies $\widehat{R}_i@r(\nu(\bar{x}_i), q) \in J_m$. Applying the induction hypothesis to each $\widehat{R}_i@r(\nu(\bar{x}_i), q)$ gives **both** $\widehat{R}_i@r(\nu(\bar{x}_i), p) \in K$ and $\widehat{R}_i@r(\nu(\bar{x}_i), q) \in K$ for all $i \in \{1, \dots, k\}$. Since $z_0 \in \{p, q\}$, for both $y' = p$ and $y' = q$, the valuation $\nu_{y'}$ (agreeing with $\nu$ on all variables except setting $\nu_{y'}(y) := y'$) satisfies every body atom $\widehat{R}_i@r(\nu_{y'}(\bar{x}_i), y') \in K$ and $\widehat{R}_i@r(\nu_{y'}(\bar{x}_i), z_0) \in K$. Hence Rule (4) adds both $\widehat{R}_0@z_0(\bar{u}, p)$ and $\widehat{R}_0@z_0(\bar{u}, q)$ to $K$. $\square$

*(Notice the proof covers variable head peers $z$, variable head relations $Z_0$ — including occurrences of $Z_0$ in $\bar{x}_0$ or $\bar{x}_i$ via Footnote 1 — arbitrary finite helper intensional relations at $p$ and $q$, body lengths $k \ge 0$, self-joins, and arbitrary mutual recursion between $p$ and $q$. In fact, the same invariant holds even if additional peers $w \notin \{p, q\}$ with $\mathrm{ext}(w) = \emptyset$ were present, restricting the condition to $y = q$ or $r = q$ and allowing $y' \in \{p, q\}$.)*

### Step 4: Contradiction

By Step 2, $\widehat{S}@q(d_1, q) \in J_m$ for some $m \ge 0$. Applying the Claim with $r = q$ and $y = q$ yields $\widehat{S}@q(d_1, q) \in K = \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_3)$. By Rule (5) of Definition 5, $S@q(d_1) \in [(P_{\mathrm{pol}} \cup P_{\mathrm{app}})](I_3)$. However, $I_3 = \{A@p(d_0), E@p(d_1)\}$ has $I_3(C@p) = \emptyset$, so $S@q(d_1) \notin P(I_3)$, contradicting $[(P_{\mathrm{pol}} \cup P_{\mathrm{app}})] \subseteq P$. $\square$

---

## 5. Scope and Methodological Notes

- **Exact scope:** This refutes the universal existence of a maximum simulation **without `hide`** as stated in *LIPIcs* **48** (*ICDT 2016*), Section 5, p. 10:11 (PDF p. 11). It uses a 2-peer schema with a 1-rule policy that is local (Definition 13, p. 10:9) for $P, P_1, P_2$; it does not contradict Theorem 25(ii) (static policies) or Theorem 26 (declassification with `hide` under assumption $(\dagger)$).
- **Verification status:** This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review. Every definition, rule, footnote, and theorem cited above was verified directly against the compiled published VoR PDF of `doi:10.4230/LIPIcs.ICDT.2016.10`; earlier background references cited within that paper (such as [3], [6], [19]) were not re-read in full here.
