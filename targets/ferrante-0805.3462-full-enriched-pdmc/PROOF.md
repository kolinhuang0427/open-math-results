# Complete Settlement of the Four Open Pushdown Model-Checking Problems in Ferrante–Murano–Parente (`arXiv:0805.3462v2`, *LMCS* 2008)

## Problem Statement

In Alessandro Ferrante, Aniello Murano, and Mimmo Parente, *"Enriched $\mu$-Calculi Module Checking"*, `arXiv:0805.3462v2` (*Logical Methods in Computer Science* **4**(3:1), 2008, `doi:10.2168/LMCS-4(3:1)2008`; preliminary version *FOSSACS 2007*, LNCS 4423, pp. 183–197, `doi:10.1007/978-3-540-71389-0_14`), Section 8 (`\section{Notes on Fully Enriched $\mu$-calculus Model Checking}`, Figure 1 `tab:ModelChecking`) leaves four entries marked `?` in the **Pushdown Model Checking (`PDMC`)** column:

| $\mu$-calculus extension | `PDMC` in `0805.3462v2` | `SPMC` in `0805.3462v2` | `FSMC` in `0805.3462v2` | **Result proved here** |
| :--- | :---: | :---: | :---: | :--- |
| propositional | `EXPTIME`-complete [Wal96] | `EXPTIME`-complete | `UP ∩ coUP` [Wil01] | `EXPTIME`-complete / `UP ∩ coUP` |
| hybrid | `EXPTIME`-complete | `EXPTIME`-complete | `UP ∩ coUP` | `EXPTIME`-complete / `UP ∩ coUP` |
| graded | `2EXPTIME` | `2EXPTIME` | `EXPTIME` | `PDMC`,`SPMC`: **`EXPTIME`-complete**; `FSMC`: **`UP ∩ coUP`** |
| **full** (inverse) | **`?`** | `EXPTIME`-complete | `UP ∩ coUP` | **`PDMC`: `EXPTIME`-complete** |
| hybrid graded | `2EXPTIME` | `2EXPTIME` | `EXPTIME` | `PDMC`,`SPMC`: **`EXPTIME`-complete**; `FSMC`: **`UP ∩ coUP`** |
| **full hybrid** | **`?`** | `EXPTIME`-complete | `UP ∩ coUP` | **`PDMC`: `EXPTIME`-complete** |
| **full graded** | **`?`** | `2EXPTIME` | `EXPTIME` | **`PDMC`,`SPMC`: `EXPTIME`-complete**; `FSMC`: **`UP ∩ coUP`** |
| **Fully enriched** | **`?`** | `2EXPTIME` | `EXPTIME` | **`PDMC`,`SPMC`: `EXPTIME`-complete**; `FSMC`: **`UP ∩ coUP`** |

## Main Theorem

**Theorem 1.**
1. For the **full**, **full hybrid**, **full graded**, and **Fully enriched** $\mu$-calculi — and also for the **graded** and **hybrid graded** $\mu$-calculi — the pushdown model-checking problem (`PDMC`, and hence also `SPMC`) is **`EXPTIME`-complete** (even with binary-encoded grading bounds and arbitrary push lengths in $\Delta$).
2. For the **graded**, **hybrid graded**, **full graded**, and **Fully enriched** $\mu$-calculi, the finite-state model-checking problem (`FSMC`) belongs to **$\mathrm{UP} \cap \mathrm{coUP}$**.

This resolves all four open `?` entries in Figure 1 of `0805.3462v2` — noting prior work by Hague & Ong (`arXiv:1006.5906v1`, 2010), who already gave an `EXPTIME` saturation algorithm for the unlabelled `full` sub-row (propositional $\mu$-calculus with backwards modalities, without `Prog` action labels, nominals, or graded modalities) — tightens `graded` and `hybrid graded` `PDMC` (and all four graded `SPMC` rows) from `2EXPTIME` to `EXPTIME`-complete, and tightens all four binary-encoded graded `FSMC` rows from `EXPTIME` to `UP ∩ coUP` (cf. Hausmann & Schröder, *CONCUR 2019*, who obtained `NP ∩ coNP` for unary-coded graded/coalgebraic $\mu$-calculus local model checking).

---

## Definitions (matching `0805.3462v2` §2.2 & §3.1)

- A **pushdown system** (PDS) over finite disjoint sets $AP, Nom, Prog$ is $\mathcal{S} = \langle Q, \Gamma, \bot, C_0, \Delta, \rho_1, \rho_2 \rangle$, where:
  - $Q$ is a finite set of control states, $\Gamma$ is a finite stack alphabet, $\bot \notin \Gamma$, $\Gamma_\bot = \Gamma \cup \{\bot\}$, and $Conf = Q \times (\Gamma^* \cdot \bot)$.
  - $\Delta : Prog \to 2^{(Q \times \Gamma_\bot) \times (Q \times \Gamma_\bot^*)}$ is a finite family of sets of transition rules preserving the $\bot$-invariant: for every rule $((q, A), (q', \gamma')) \in \Delta(\alpha)$, if $A = \bot$ then $\gamma' \in \Gamma^* \cdot \bot$, and if $A \in \Gamma$ then $\gamma' \in \Gamma^*$.
  - $C_0 \subseteq Conf$ is a finite set of initial configurations, $\rho_1 : AP \to 2^{Q \times \Gamma_\bot}$, and $\rho_2 : Nom \to C_0$.
  - The induced Kripke structure is $\mathcal{K}_{\mathcal{S}} = \langle Conf, C_0, R, L \rangle$ with:
    - $((q, A \cdot v), (q', \gamma' \cdot v)) \in R(\alpha) \iff ((q, A), (q', \gamma')) \in \Delta(\alpha)$ (for $v \in \Gamma^* \cdot \bot$ when $A \in \Gamma$, and $v = \varepsilon$ when $A = \bot$),
    - $R(\alpha^-) = \{(w, w') \in Conf^2 : (w', w) \in R(\alpha)\}$,
    - $L(p) = \{(q, A \cdot v) \in Conf : (q, A) \in \rho_1(p)\}$ for $p \in AP$, and $L(o) = \{\rho_2(o)\}$ for $o \in Nom$.
  - Let the input encoding length be $\|\mathcal{S}\| = |Q| + |\Gamma| + \sum_{\alpha \in Prog} \sum_{((q,A),(q',\gamma')) \in \Delta(\alpha)} (1 + |\gamma'|) + \sum_{(q, w) \in C_0} (1 + |w|) + \sum_{o \in Nom} (1 + |\mathrm{stack}(\rho_2(o))|) + \sum_{p \in AP} |\rho_1(p)|$. (We also deduplicate any repeated rules if presented as a list.)
- **Fully enriched $\mu$-calculus** formulas $\varphi$ are in positive normal form over $\mathbf{true}, \mathbf{false}, p, \neg p, o, \neg o, x, \varphi_1 \vee \varphi_2, \varphi_1 \wedge \varphi_2, \langle n, \beta \rangle \varphi_1, [n, \beta] \varphi_1, \mu y.\varphi_1, \nu y.\varphi_1$, where $\beta \in Prog \cup \{\alpha^- : \alpha \in Prog\}$ and $n \ge 0$ is encoded in binary.
  - Semantics:
    - $(\langle n, \beta \rangle \psi)^{\mathcal{K}}(V) = \{w : |\{w' \in W : (w, w') \in R(\beta) \text{ and } w' \in \psi^{\mathcal{K}}(V)\}| \ge n + 1\}$,
    - $([n, \beta] \psi)^{\mathcal{K}}(V) = \{w : |\{w' \in W : (w, w') \in R(\beta) \text{ and } w' \notin \psi^{\mathcal{K}}(V)\}| \le n\}$,
    - $(\mu y.\psi)^{\mathcal{K}}(V) = \bigcap\{U \subseteq W : \psi^{\mathcal{K}}(V[y \leftarrow U]) \subseteq U\}$,
    - $(\nu y.\psi)^{\mathcal{K}}(V) = \bigcup\{U \subseteq W : U \subseteq \psi^{\mathcal{K}}(V[y \leftarrow U])\}$.
  - By $\alpha$-renaming in linear time, assume $\varphi$ is a sentence in which every fixpoint binder binds a distinct variable $y \in Var$. Let $\mathrm{sub}(\varphi)$ be the set of occurrences/subformulas of $\varphi$ (so $|\mathrm{sub}(\varphi)| \le |\varphi|$), and for each bound variable $y$, let $\theta_y \in \mathrm{sub}(\varphi)$ be the unique subformula $\mu y.\psi_y$ or $\nu y.\psi_y$ binding $y$.
- **Conventions on `PDMC` / `FSMC` acceptance:** Whether the problem asks to decide $c \in \varphi^{\mathcal{K}_{\mathcal{S}}}$ for a single given $c \in C_0$, for all $c \in C_0$, or for some $c \in C_0$, it reduces to at most $|C_0|$ single-configuration checks (which preserves both `EXPTIME` and, as shown in Corollary 1, `UP ∩ coUP`).

---

## Lemma 1 (Distinctness of Matching Rules)

For any $\alpha \in Prog$ and any configuration $w = (q, u) \in Conf$:
1. (**Forward**) Distinct rules $r_1, r_2 \in \Delta(\alpha)$ applicable to $w$ produce distinct $\alpha$-successors of $w$. Conversely, every $\alpha$-successor of $w$ is produced by a unique rule $r \in \Delta(\alpha)$ with source state $q$.
2. (**Backward**) Say a rule $r = ((q', A), (q, \gamma')) \in \Delta(\alpha)$ *matches* $w = (q, u)$ if there exists $v$ such that $u = \gamma' v$ with $v = \varepsilon$ if $A = \bot$, and $v \in \Gamma^* \cdot \bot$ if $A \in \Gamma$; its *induced predecessor* is $\mathrm{pred}_r(w) := (q', A v)$. Then distinct rules $r_1, r_2 \in \Delta(\alpha)$ matching $w$ produce distinct $\alpha^-$-successors (i.e. $\alpha$-predecessors) of $w$, and every $w' \in Conf$ with $(w', w) \in R(\alpha)$ equals $\mathrm{pred}_r(w)$ for a unique matching rule $r \in \Delta(\alpha)$ with target state $q$.

**Proof.**
1. Write $u = A v$ with $A \in \Gamma_\bot$ uniquely determined as the top symbol of $u$. Any rule applicable to $w$ has the form $r = ((q, A), (q_r, \gamma_r))$ and yields $(q_r, \gamma_r v)$. If $(q_{r_1}, \gamma_{r_1} v) = (q_{r_2}, \gamma_{r_2} v)$, then $q_{r_1} = q_{r_2}$ and right-cancellation of $v$ gives $\gamma_{r_1} = \gamma_{r_2}$, so $r_1 = r_2$. Existence follows directly from the definition of $R(\alpha)$.
2. Suppose $r_i = ((q'_i, A_i), (q, \gamma'_i)) \in \Delta(\alpha)$ ($i = 1, 2$) both match $w = (q, u)$ with decompositions $u = \gamma'_i v_i$ and satisfy $\mathrm{pred}_{r_1}(w) = \mathrm{pred}_{r_2}(w)$. Then $q'_1 = q'_2$ and $A_1 v_1 = A_2 v_2$ as words over $\Gamma_\bot$. Comparing first letters yields $A_1 = A_2$, and deleting the first letter yields $v_1 = v_2$. Then $\gamma'_1 v_1 = u = \gamma'_2 v_2$ with $v_1 = v_2$ gives $\gamma'_1 = \gamma'_2$ by right-cancellation. Hence $r_1 = r_2$. Conversely, $(w', w) \in R(\alpha)$ means $w' = (q', A v)$ and $w = (q, \gamma' v)$ for some $r = ((q', A), (q, \gamma')) \in \Delta(\alpha)$ (with $v = \varepsilon$ if $A = \bot$ and $v \in \Gamma^* \cdot \bot$ if $A \in \Gamma$), so $r$ matches $w$ and $w' = \mathrm{pred}_r(w)$. $\square$

---

## Lemma 2 (Polynomial-Size Reduction to a Normal-Form Pushdown Parity Game)

A **normal-form pushdown parity game** is $\mathcal{G} = (P_0, P_1, \Gamma_\bot, \Delta_{\mathcal{G}}, \Omega)$, where $P = P_0 \sqcup P_1$ is a finite set of control states, $\Omega : P \to \{0, 1, \dots, d-1\}$ assigns a priority to each control state, and every rule in $\Delta_{\mathcal{G}}$ on $(p, X)$ ($X \in \Gamma_\bot$) has one of three forms:
- **replace:** $(p, X) \to (p', Y)$, with $Y = \bot$ if $X = \bot$ and $Y \in \Gamma$ if $X \in \Gamma$;
- **push:** $(p, X) \to (p', Z X)$, with $Z \in \Gamma$;
- **pop:** $(p, X) \to (p', \varepsilon)$, allowed only when $X \in \Gamma$.

(These strictly preserve $\Gamma^* \cdot \bot$.) We include two distinguished absorbing states $\mathsf{win}_0 \in P_0$ (priority $0$, self-loops $(\mathsf{win}_0, X) \to (\mathsf{win}_0, X)$) and $\mathsf{win}_1 \in P_1$ (priority $1$, self-loops $(\mathsf{win}_1, X) \to (\mathsf{win}_1, X)$); any state-top pair $(p, X)$ with no outgoing rule is implicitly directed to $\mathsf{win}_1$ if $p \in P_0$ and to $\mathsf{win}_0$ if $p \in P_1$. Player $0$ wins an infinite play $\pi = (p_0, w_0), (p_1, w_1), \dots$ iff $\limsup_{t \to \infty} \Omega(p_t)$ is **even**.

Given a PDS $\mathcal{S}$, a Fully Enriched $\mu$-calculus sentence $\varphi$ (with distinct bound variables), and an initial configuration $c_0 = (q_0, b_1 \cdots b_\ell \bot) \in C_0$, there is a polynomial-time constructible normal-form pushdown parity game $\mathcal{G}_{\mathcal{S},\varphi}$ with initial state $p_{\mathrm{init}}$ (starting from $(p_{\mathrm{init}}, \bot)$) such that:
1. **Equivalence:** Player $0$ has a winning strategy in $\mathcal{G}_{\mathcal{S},\varphi}$ from $(p_{\mathrm{init}}, \bot)$ iff $c_0 \in \varphi^{\mathcal{K}_{\mathcal{S}}}$.
2. **Size:** $|P| \le |\varphi| \cdot \bigl(|Q| + \|\rho_2\|_{\max} + 2(|\Delta|+1)^2 + \|\Delta\| + |\Delta|\bigr) + \ell + 2 = \mathrm{poly}(\|\mathcal{S}\|, |\varphi|)$, where $|\Delta| = \sum_{\alpha \in Prog} |\Delta(\alpha)|$, $\|\Delta\| = \sum_{\alpha, r} (1 + |\gamma'_r|)$, and $\|\rho_2\|_{\max} = \max(\{0\} \cup \{|\mathrm{stack}(\rho_2(o))| + 1 : o \in Nom\})$.
3. **Priorities:** $d \le 2|\varphi| + 2$.

*(Note: $P$ depends only on $|\Delta|$, never on the numerical value of binary-encoded thresholds $n$.)*

### Construction

1. **Priorities (Emerson–Jutla / Stirling numbering).** Order the bound variables of $\varphi$ so that whenever the binder $\theta_y$ properly contains $\theta_z$, we assign $\Omega_{\mathrm{var}}(y) > \Omega_{\mathrm{var}}(z)$; make $\Omega_{\mathrm{var}}(y)$ **even** if $\theta_y = \nu y.\psi_y$ and **odd** if $\theta_y = \mu y.\psi_y$, with all values in $\{0, 1, \dots, 2|\varphi| + 1\}$.
   *(Explicitly: assign heights recursively with $\mathrm{ht}(\theta) = 1 + \max(\{-1\} \cup \{\mathrm{ht}(\theta') : \theta' \text{ strictly inside } \theta\})$, then set $\Omega_{\mathrm{var}}(y) = 2\mathrm{ht}(\theta_y)$ for $\nu$-variables and $2\mathrm{ht}(\theta_y) + 1$ for $\mu$-variables; hence all values lie in $\{0, \dots, 2|\varphi|+1\}$, giving $d \le 2|\varphi|+2$ (with $\mathsf{win}_1$ at priority $1$ covering the case of zero fixpoints), and $\theta_y \supsetneq \theta_z \implies \mathrm{ht}(\theta_y) \ge \mathrm{ht}(\theta_z) + 1 \implies \Omega_{\mathrm{var}}(y) \ge 2\mathrm{ht}(\theta_z) + 2 > 2\mathrm{ht}(\theta_z) + 1 \ge \Omega_{\mathrm{var}}(z)$.)*
   Every state other than variable-jump states and $\mathsf{win}_1$ gets priority $0$.

2. **Initialization.** Add states $s_\ell, s_{\ell-1}, \dots, s_1$ (priority $0$, Player $0$) pushing $b_\ell, b_{\ell-1}, \dots, b_1$ onto $\bot$ in order: $(s_j, X) \to (s_{j-1}, b_j X)$ (with $s_0 = (q_0, \varphi)$ and $p_{\mathrm{init}} = s_\ell$). If $\ell = 0$, simply set $p_{\mathrm{init}} = (q_0, \varphi)$.

3. **Main states** $(q, \psi)$ for $q \in Q, \psi \in \mathrm{sub}(\varphi)$ (evaluating whether $(q, u) \in \psi^{\mathcal{K}_{\mathcal{S}}}$ on current stack $u$):
   - $\psi = \mathbf{true}$: replace-identity to $\mathsf{win}_0$. $\psi = \mathbf{false}$: replace-identity to $\mathsf{win}_1$.
   - $\psi = p$ ($p \in AP$): on top $X \in \Gamma_\bot$, replace-identity to $\mathsf{win}_0$ if $(q, X) \in \rho_1(p)$, else to $\mathsf{win}_1$. (Opposite for $\psi = \neg p$.)
   - $\psi = o$ or $\neg o$ ($o \in Nom$, $\rho_2(o) = (q_o, a_1 \cdots a_s \bot)$ with $a_j \in \Gamma$): let $\mathsf{ok} = \mathsf{win}_0, \mathsf{bad} = \mathsf{win}_1$ if $\psi = o$, and swapped if $\psi = \neg o$. If $q \neq q_o$, replace-identity to $\mathsf{bad}$. If $q = q_o$, transition via an acyclic chain of $s+1$ Player $0$ states $\mathsf{nom}(\psi, 1), \dots, \mathsf{nom}(\psi, s+1)$:
     - for $1 \le j \le s$: on top $a_j$, **pop** to $\mathsf{nom}(\psi, j+1)$; on any $X \in \Gamma_\bot \setminus \{a_j\}$, replace-identity to $\mathsf{bad}$;
     - at $j = s+1$: on top $\bot$, replace-identity to $\mathsf{ok}$; on any $X \in \Gamma$, replace-identity to $\mathsf{bad}$.
     *(This preserves $\bot$ strictly because $a_j \in \Gamma$ for all $j \le s$, and reaches $\mathsf{ok}$ iff $(q, u) = (q_o, a_1 \cdots a_s \bot)$.)*
   - $\psi = \psi_1 \vee \psi_2$: Player $0$ state; replace-identity to $(q, \psi_1)$ or $(q, \psi_2)$.
   - $\psi = \psi_1 \wedge \psi_2$: Player $1$ state; replace-identity to $(q, \psi_1)$ or $(q, \psi_2)$.
   - $\psi = \mu y.\psi_1$ or $\nu y.\psi_1$: Player $0$ state (priority $0$); replace-identity to $(q, \psi_1)$.
   - $\psi = y$ (bound variable): Player $0$ state with **priority $\Omega_{\mathrm{var}}(y)$**; replace-identity to $(q, \theta_y)$.

4. **Graded modality scan gadgets** for $\psi = \langle n, \beta \rangle \psi_1$ (set $\mathsf{picker} = 0$, $\mathsf{verifier} = 1$, $\mathsf{lose} = \mathsf{win}_1$) and $\psi = [n, \beta] \psi_1$ (set $\mathsf{picker} = 1$, $\mathsf{verifier} = 0$, $\mathsf{lose} = \mathsf{win}_0$), where $\beta \in \{\alpha, \alpha^-\}$:
   - Fix an arbitrary ordering $r_1, \dots, r_m$ of the relevant rule set $\Delta_{\beta, q}$:
     - if $\beta = \alpha$, $\Delta_{\alpha, q} = \{r \in \Delta(\alpha) : \mathrm{src}(r) = q\}$;
     - if $\beta = \alpha^-$, $\Delta_{\alpha^-, q} = \{r \in \Delta(\alpha) : \mathrm{dst}(r) = q\}$.
   - Set $t = n + 1$. If $t > m$, replace-identity from $(q, \psi)$ to $\mathsf{lose}$ (since by Lemma 1, a configuration $(q, u)$ has at most $m$ distinct $\beta$-neighbors, so $\langle n, \alpha/\alpha^- \rangle \psi_1$ is identically false and $[n, \alpha/\alpha^-] \psi_1$ is identically true).
   - Otherwise $1 \le t \le m$. Replace-identity from $(q, \psi)$ to $\mathsf{scan}(q, \psi, 1, t)$. For $1 \le i \le m+1$ and $0 \le c \le t$ (all priority $0$):
     - If $c = 0$: replace-identity to $\overline{\mathsf{lose}}$ (i.e. $\mathsf{win}_0$ for $\langle n, \beta \rangle$, $\mathsf{win}_1$ for $[n, \beta]$).
     - If $c \ge 1$ and $i = m + 1$: replace-identity to $\mathsf{lose}$.
     - If $c \ge 1$ and $1 \le i \le m$: $\mathsf{scan}(q, \psi, i, c)$ is owned by $\mathsf{picker}$, with two replace-identity transitions:
       - *Skip:* to $\mathsf{scan}(q, \psi, i+1, c)$;
       - *Pick:* to $\mathsf{br}(q, \psi, i, c)$ (owned by $\mathsf{verifier}$, priority $0$), which has two replace-identity transitions:
         - *Continue:* to $\mathsf{scan}(q, \psi, i+1, c-1)$;
         - *Test $r_i$:* to $\mathsf{apply}(\psi, r_i)$ (a deterministic acyclic gadget on the current stack $u$).

5. **Rule-application gadget** $\mathsf{apply}(\psi, r)$ for rule $r = ((p_{\mathrm{src}}, A), (p_{\mathrm{dst}}, \gamma')) \in \Delta(\alpha)$ (all priority $0$, owned by $\mathsf{picker}$):
   - **Forward** ($\beta = \alpha$, so $p_{\mathrm{src}} = q$):
     - If $A = \bot$ and $\gamma' = a_1 \cdots a_s \bot$ ($a_j \in \Gamma$): on top $X \neq \bot$, replace-identity to $\mathsf{lose}$; on top $\bot$, if $s = 0$ replace $\bot$ by $\bot$ moving to $(p_{\mathrm{dst}}, \psi_1)$, else push $a_s, a_{s-1}, \dots, a_1$ successively onto $\bot$ via $s$ states and enter $(p_{\mathrm{dst}}, \psi_1)$.
     - If $A \in \Gamma$ and $\gamma' = a_1 \cdots a_s$ ($a_j \in \Gamma$): on top $X \neq A$, replace-identity to $\mathsf{lose}$; on top $A$: if $s = 0$, **pop** $A$ moving to $(p_{\mathrm{dst}}, \psi_1)$; if $s \ge 1$, **replace** $A$ by $a_s$, then **push** $a_{s-1}, \dots, a_1$ successively via $s-1$ states, and enter $(p_{\mathrm{dst}}, \psi_1)$.
   - **Backward** ($\beta = \alpha^-$, so $p_{\mathrm{dst}} = q$):
     - If $A = \bot$ and $\gamma' = a_1 \cdots a_s \bot$ ($a_j \in \Gamma$): chain $s+1$ states $\mathsf{rev}(\psi, r, 1), \dots, \mathsf{rev}(\psi, r, s+1)$. For $1 \le j \le s$: on top $a_j$, **pop** to $\mathsf{rev}(\psi, r, j+1)$; on any $X \neq a_j$, replace-identity to $\mathsf{lose}$. At $j = s+1$: on top $\bot$, replace $\bot$ by $\bot$ moving to $(p_{\mathrm{src}}, \psi_1)$; on any $X \in \Gamma$, replace-identity to $\mathsf{lose}$.
     - If $A \in \Gamma$ and $\gamma' = a_1 \cdots a_s$ ($a_j \in \Gamma$, $s \ge 0$): chain $s+1$ states $\mathsf{rev}(\psi, r, 1), \dots, \mathsf{rev}(\psi, r, s+1)$. For $1 \le j \le s$: on top $a_j$, **pop** to $\mathsf{rev}(\psi, r, j+1)$; on any $X \neq a_j$, replace-identity to $\mathsf{lose}$. At $j = s+1$: for every top $X \in \Gamma_\bot$, **push** $A$ (i.e. $X \to A X$) moving to $(p_{\mathrm{src}}, \psi_1)$.

   By inspection, $\mathsf{apply}(\psi, r)$ strictly preserves $\Gamma^* \cdot \bot$, executes zero cycles, transitions to $\mathsf{lose}$ iff $r$ does not apply to/match $(q, u)$, and otherwise transitions to $(w_r, \psi_1)$ where $w_r$ is the unique forward successor (resp. unique induced predecessor $\mathrm{pred}_r(q, u)$).

### Proof of Correctness (Part 1)

**Sub-claim (Scan gadget equivalence).** Fix any valuation $V$ and subformula $\psi = \langle n, \beta \rangle \psi_1$ (resp. $[n, \beta] \psi_1$) with $1 \le t = n+1 \le m$, and assume that Player $0$ wins from $(w', \psi_1)$ iff $w' \in \psi_1^{\mathcal{K}_{\mathcal{S}}}(V)$. Then from $\mathsf{scan}(q, \psi, 1, t)$ on stack $u$ (writing $w = (q, u)$):
- For $\psi = \langle n, \beta \rangle \psi_1$: let $S = \{i \in \{1, \dots, m\} : r_i \text{ matches/applies to } w \text{ and } w_{r_i} \in \psi_1^{\mathcal{K}_{\mathcal{S}}}(V)\}$. By Lemma 1, $|S| \ge t \iff w \in \psi^{\mathcal{K}_{\mathcal{S}}}(V)$.
  - If $|S| \ge t$, pick $S' \subseteq S$ of size $t$. Player $0$ chooses *Pick* iff $i \in S'$ and *Skip* iff $i \notin S'$. Whenever Player $1$ chooses *Continue*, the invariant $|S' \cap \{i, \dots, m\}| = c$ is preserved (and $i$ strictly increases); thus either $c$ reaches $0$ (winning at $\mathsf{win}_0$) or Player $1$ chooses *Test $r_i$* for some $i \in S'$, in which case $\mathsf{apply}(\psi, r_i)$ leads to $(w_{r_i}, \psi_1)$ with $w_{r_i} \in \psi_1^{\mathcal{K}_{\mathcal{S}}}(V)$ (winning for Player $0$).
  - If $|S| \le t - 1$, Player $1$ chooses *Continue* iff $i \in S$ and *Test $r_i$* iff $i \notin S$. If Player $0$ picks $i \notin S$, then either $r_i$ fails to match/apply (hitting $\mathsf{win}_1$) or leads to $(w_{r_i}, \psi_1)$ with $w_{r_i} \notin \psi_1^{\mathcal{K}_{\mathcal{S}}}(V)$ (winning for Player $1$). Otherwise the invariant $|S \cap \{i, \dots, m\}| < c$ holds throughout, so $c$ can never reach $0$ before $i = m + 1$, where Player $1$ wins at $\mathsf{win}_1$.
- For $\psi = [n, \beta] \psi_1$: let $B = \{i \in \{1, \dots, m\} : r_i \text{ matches/applies to } w \text{ and } w_{r_i} \notin \psi_1^{\mathcal{K}_{\mathcal{S}}}(V)\}$. By Lemma 1, $|B| \le n = t - 1 \iff w \in \psi^{\mathcal{K}_{\mathcal{S}}}(V)$. The exact dual argument (with $\mathsf{picker} = 1, \mathsf{verifier} = 0, \mathsf{lose} = \mathsf{win}_0$) shows Player $0$ wins iff $|B| \le t - 1$.

**Fixpoint equivalence.** The game $\mathcal{G}_{\mathcal{S},\varphi}$ is equivalent to the standard Emerson–Jutla (1991) / Stirling (1995) parity game over the Kripke structure $\mathcal{K}_{\mathcal{S}}$ for $\varphi$, with each modal step $\langle n, \beta \rangle$ / $[n, \beta]$ expanded into a finite acyclic gadget whose winning equivalence matches the exact set semantics by the Sub-claim, and each nominal test $o / \neg o$ expanded into a finite acyclic pop-check matching $L(o) = \{\rho_2(o)\}$. Since all intermediate gadget states have priority $0$ and lie in no cycle, every infinite play projects bijectively to an infinite play of the standard $\mu$-calculus parity game on $\mathcal{K}_{\mathcal{S}}$ with the exact same $\limsup$ priority. Therefore, Player $0$ wins $\mathcal{G}_{\mathcal{S},\varphi}$ from $(p_{\mathrm{init}}, \bot)$ iff $c_0 \in \varphi^{\mathcal{K}_{\mathcal{S}}}$.

*(Size check: each $\psi \in \mathrm{sub}(\varphi)$ adds at most $|Q| + \|\rho_2\|_{\max}$ states for literals/Booleans/fixpoints/nominals, and at most $2(|\Delta|+1)^2 + \|\Delta\| + |\Delta|$ states for the scan and rule-application gadgets: restricting the scan-gadget sum to $Q_+ = \{q \in Q : m_{\beta, q} \ge 1\}$ gives $|Q_+| \le \sum_{q \in Q_+} m_{\beta, q} \le |\Delta|$ and $\sum_{q \in Q_+} 2(m_{\beta, q} + 1)^2 = 2\sum_{q \in Q_+} m_{\beta, q}^2 + 4\sum_{q \in Q_+} m_{\beta, q} + 2|Q_+| \le 2|\Delta|^2 + 4|\Delta| + 2|\Delta| \le 2(|\Delta|+1)^2 + 2|\Delta|$ — and without restricting to $Q_+$, trivially $\le 2|Q| + 2(|\Delta|+1)^2$, giving $|P| \le |\varphi| \cdot \bigl(3|Q| + \|\rho_2\|_{\max} + 2(|\Delta|+1)^2 + \|\Delta\| + |\Delta|\bigr) + \ell + 2$, strictly polynomial in $\|\mathcal{S}\| + |\varphi|$!)* $\square$

---

## Lemma 3 (Self-Contained `EXPTIME` Algorithm for Normal-Form Pushdown Parity Games — Walukiewicz 2001)

Every normal-form pushdown parity game $\mathcal{G} = (P_0, P_1, \Gamma_\bot, \Delta_{\mathcal{G}}, \Omega)$ with $|P| = n$, $|\Gamma_\bot| = g$, and priorities in $\{0, \dots, d-1\}$ ($d \ge 1$) can be solved from initial configuration $(p_0, \bot)$ in deterministic time $2^{O(d^2 n)} \cdot g^{O(d)}$. In particular, when $n, g, d = \mathrm{poly}(N)$, the algorithm runs in **`EXPTIME`**.

### Proof

Define a finite parity game $\widehat{\mathcal{G}}$ as follows. Let $\mathcal{T} = (2^P)^d$ be the set of *return-obligation vectors* $\vec{S} = (S_0, \dots, S_{d-1})$ with $S_j \subseteq P$; note $|\mathcal{T}| = 2^{dn}$. Put $\vec{S}_\bot = (\emptyset, \dots, \emptyset)$. The vertices of $\widehat{\mathcal{G}}$ are:
- **Main vertices** $(p, X, \vec{S}, r) \in P \times \Gamma_\bot \times \mathcal{T} \times \{0, \dots, d-1\}$, owned by the owner of $p$, with priority $\Omega(p)$. (Here $r$ records the maximum priority seen in the current stack frame since $X$ was pushed, including $\Omega(p)$.)
- **Push-choice vertices** $\mathsf{push}(p, p', Z, X, \vec{S}, r)$, owned by Player $0$, priority $0$ (one per push rule $(p, X) \to (p', Z X)$).
- **Check vertices** $\mathsf{check}(p', Z, X, \vec{S}, r, \vec{T})$, owned by Player $1$, priority $0$.
- **Jump vertices** $\mathsf{jump}(q, X, \vec{S}, r', j)$, owned by Player $1$ (single forced move), with **priority $j$**.
- Two absorbing sinks $\widehat{\mathsf{win}}_0$ (priority $0$, Player $0$) and $\widehat{\mathsf{win}}_1$ (priority $1$, Player $1$).

Transitions from a main vertex $(p, X, \vec{S}, r)$ mimic the rules of $\Delta_{\mathcal{G}}$ on $(p, X)$ (if none, go to $\widehat{\mathsf{win}}_1$ if $p \in P_0$, else $\widehat{\mathsf{win}}_0$):
- **Replace** $(p, X) \to (p', Y)$: move to $(p', Y, \vec{S}, \max(r, \Omega(p')))$.
- **Pop** $(p, X) \to (p', \varepsilon)$ ($X \in \Gamma$): move to $\widehat{\mathsf{win}}_0$ if $p' \in S_r$, and to $\widehat{\mathsf{win}}_1$ otherwise.
- **Push** $(p, X) \to (p', Z X)$ ($Z \in \Gamma$): move to $\mathsf{push}(p, p', Z, X, \vec{S}, r)$, from which:
  1. Player $0$ picks any $\vec{T} \in \mathcal{T}$ and moves to $\mathsf{check}(p', Z, X, \vec{S}, r, \vec{T})$.
  2. Player $1$ chooses either:
     - *(Enter excursion)* move to $(p', Z, \vec{T}, \Omega(p'))$; or
     - *(Skip excursion)* choose any $j \in \{0, \dots, d-1\}$ and any $q \in T_j$, and move to $\mathsf{jump}(q, X, \vec{S}, \max(r, j, \Omega(q)), j)$, which forces a transition to $(q, X, \vec{S}, \max(r, j, \Omega(q)))$.

**Claim.** Player $0$ wins $\mathcal{G}$ from $(p_0, \bot)$ iff Player $0$ wins $\widehat{\mathcal{G}}$ from $(p_0, \bot, \vec{S}_\bot, \Omega(p_0))$.

- **($\Rightarrow$)** Let $\sigma$ be a winning strategy for Player $0$ in $\mathcal{G}$ from $(p_0, \bot)$. Player $0$ plays $\widehat{\mathcal{G}}$ by maintaining in memory a finite play history $h$ of $\mathcal{G}$ consistent with $\sigma$, ending at $(p, w)$ with top symbol $X$ (initially $h = ((p_0, \bot))$). Whenever a push $(p, X) \to (p', Z X)$ occurs (with $w = X u$), Player $0$ announces the exact achievable return vector $\vec{T}(h)$ defined by:
  $$T_j(h) := \bigl\{ q \in P : \exists \text{ finite play } \rho \text{ from } (p', Z X u) \text{ such that } h \cdot \rho \text{ is consistent with } \sigma \text{ and } \rho \text{ stays at stack height } > |X u| \text{ until its final move pops } Z \text{ into } (q, X u), \text{ with } \max_{v \in \rho \setminus \{\mathrm{last}\}} \Omega(v) = j \bigr\}.$$
  - If Player $1$ enters the excursion, Player $0$ appends $(p', Z X u)$ to $h$ and continues following $\sigma$. If that excursion later pops $Z$ at $q$ with tracked max priority $r_{\mathrm{ex}}$, then by induction $r_{\mathrm{ex}}$ equals the exact maximum priority along the excursion before $(q, X u)$, so $q \in T_{r_{\mathrm{ex}}}(h_0)$ and Player $0$ wins at $\widehat{\mathsf{win}}_0$.
  - If Player $1$ skips with $(j, q)$ ($q \in T_j(h)$), Player $0$ replaces $h$ by $h \cdot \rho_{j,q}$ for a witnessing finite play $\rho_{j,q}$ (so the top symbol is still $X$ and the stack is still $X u$).
  Along any infinite play $\hat{\pi}$ consistent with this strategy, replacing every skip move $(j, q)$ by $\rho_{j,q}$ yields an infinite play $\pi$ of $\mathcal{G}$ consistent with $\sigma$ (since every non-pop segment is preserved verbatim, and each skip replaces a segment of maximum priority $j$ by a jump vertex of priority $j$ followed by the same landing state $q$). Because dummy vertices have priority $0 \le \max$, we have $\limsup \hat{\pi} = \limsup \pi$, which is even since $\sigma$ is winning.

- **($\Leftarrow$)** Since $\widehat{\mathcal{G}}$ is a finite parity game, if Player $0$ wins from $v_0 = (p_0, \bot, \vec{S}_\bot, \Omega(p_0))$, then Player $0$ has a **positional (memoryless)** winning strategy $\hat{\sigma}$ on the winning region $W_0 \ni v_0$ (Emerson–Jutla 1991; Mostowski 1991). Player $0$ plays $\mathcal{G}$ by maintaining a shadow stack of frames $((X_0, \vec{S}_0, r_0), \dots, (X_k, \vec{S}_k, r_k))$ aligned with the real stack $X_k \cdots X_0$ ($X_0 = \bot, \vec{S}_0 = \vec{S}_\bot, r_0 = \Omega(p_0)$), preserving the invariant that at current configuration $(p, X_k \cdots X_0)$:
  1. $(p, X_k, \vec{S}_k, r_k) \in W_0$;
  2. for every $1 \le i \le k$, $r_i$ is the exact maximum priority seen in the real play since frame $i$ was pushed (including $\Omega(p)$);
  3. for every $1 \le i \le k$, every $j \in \{0, \dots, d-1\}$, and every $q \in (S_i)_j$, we have $(q, X_{i-1}, \vec{S}_{i-1}, \max(r_{i-1}, j, \Omega(q))) \in W_0$ (since at the push that created frame $i$, $\hat{\sigma}$ chose $\vec{S}_i$ at $\mathsf{push}$ and Player $1$ may pick any skip-successor $(j, q)$ with $q \in (S_i)_j$ from $\mathsf{check}$, so every such $\mathsf{jump}$ vertex and its landing vertex lie in $W_0$).
  Player $0$ copies $\hat{\sigma}(p, X_k, \vec{S}_k, r_k)$: on replace, update $(X_k, r_k) \mapsto (Y, \max(r_k, \Omega(p')))$; on push, let $\vec{T}$ be the vector chosen by $\hat{\sigma}$ and push $(Z, \vec{T}, \Omega(p'))$ (both (i) and all (ii)-options stay in $W_0$ because $\hat{\sigma}$ wins from the check vertex); on pop, since $(p, X_k, \vec{S}_k, r_k) \in W_0$, we must have $p' \in (S_k)_{r_k}$, so popping frame $k$ lands in $(p', X_{k-1}, \vec{S}_{k-1}, \max(r_{k-1}, r_k, \Omega(p'))) \in W_0$ by invariant (3) (note $r_{k-1}$ remained unchanged during the excursion, and invariant (2) is preserved because $\max(r_{k-1}, r_k, \Omega(p'))$ is the exact maximum priority since frame $k-1$ was pushed!).
  Now take any infinite play $\pi$ consistent with this strategy. Let $h \ge 0$ be the minimum stack height visited infinitely often in $\pi$, and pick a time $t_0$ after which stack height never drops below $h$ and equals $h$ at time $t_0$ (and infinitely often thereafter, so every excursion above height $h$ after $t_0$ returns to height $h$). Shortcutting each excursion above height $h$ (starting at a push $(p, X_h) \to (p', Z X_h)$ with $\vec{T} = \hat{\sigma}(\mathsf{push}(\dots))$ and ending when $Z$ pops to $q$ with exact max excursion priority $j$, so $q \in T_j$) by the skip transition $(j, q)$ produces an infinite play $\hat{\pi}$ in $\widehat{\mathcal{G}}$ starting inside $W_0$ and consistent with the positional strategy $\hat{\sigma}$. The priorities appearing infinitely often satisfy $\limsup \pi = \max(\limsup \text{ at height } h, \limsup \text{ of excursion maxima}) = \limsup \hat{\pi}$, which is even because $\hat{\sigma}$ wins from $W_0$. $\square$

**Running time.** The vertex count of $\widehat{\mathcal{G}}$ satisfies
$$|\widehat{V}| \le n g d \cdot 2^{dn} + n^2 g^2 d \cdot 2^{dn} + n g^2 d \cdot 2^{2dn} + n g d^2 \cdot 2^{dn} + 2 = O(n^2 g^2 d^2 \cdot 2^{2dn}),$$
and $|\widehat{E}| \le |\widehat{V}|^2$ (in fact each vertex has out-degree at most $2^{dn}$). Zielonka's recursive parity-game algorithm satisfies $T(V, d) \le T(V, d-1) + T(V-1, d) + O(|\widehat{E}|)$, so by induction $T(|\widehat{V}|, d) = O\bigl(|\widehat{E}| \cdot \binom{|\widehat{V}| + d}{d}\bigr) \le O\bigl(|\widehat{V}|^2 \cdot (|\widehat{V}| + 1)^d\bigr) = 2^{O(d^2 n)} \cdot (g d)^{O(d)}$. Constructing $\widehat{\mathcal{G}}$ and solving it from $(p_0, \bot, \vec{S}_\bot, \Omega(p_0))$ therefore takes time $2^{O(d^2 n)} \cdot g^{O(d)}$, which is **`EXPTIME`** whenever $n, g, d = \mathrm{poly}(N)$. $\square$

---

## Proof of Theorem 1

### Part 1: `PDMC` and `SPMC` (`EXPTIME`-completeness)
- **Membership in `EXPTIME`:** Given an instance $(\mathcal{S}, \varphi)$ of Fully Enriched $\mu$-calculus `PDMC` (which subsumes `graded`, `hybrid graded`, `full`, `full hybrid`, `full graded`, and `SPMC`), for each required initial configuration $c \in C_0$ (at most $|C_0| \le \|\mathcal{S}\|$ calls), apply Lemma 2 to construct $\mathcal{G}_{\mathcal{S},\varphi}$ of size $|P| = \mathrm{poly}(\|\mathcal{S}\|, |\varphi|)$, $|\Gamma_\bot| \le \|\mathcal{S}\|$, and $d \le 2|\varphi| + 2$, then apply Lemma 3 to decide the winner in time $2^{O(d^2 |P|)} \cdot |\Gamma_\bot|^{O(d)} = 2^{\mathrm{poly}(\|\mathcal{S}\| + |\varphi|)}$. Hence all six problems belong to `EXPTIME`.
- **Hardness for `EXPTIME`:** Every one of the six fragments (`graded`, `hybrid graded`, `full`, `full hybrid`, `full graded`, `Fully enriched`) contains the propositional modal $\mu$-calculus (since $\langle \alpha \rangle \psi \equiv \langle 0, \alpha \rangle \psi$ and $[\alpha]\psi \equiv [0, \alpha]\psi$). By Walukiewicz (1996, *CAV'96*; 2001, *Inf. Comput.* **164**(2):234–263), propositional $\mu$-calculus `PDMC` is `EXPTIME`-hard, and the same proof adapts directly to `SPMC` (as noted in `0805.3462v2` §8, following `Lemma lem:RemovingNominals`). Hence all six are `EXPTIME`-complete.

### Part 2: `FSMC` (`UP ∩ coUP` membership)
Given a finite Kripke structure $\mathcal{K} = \langle W, W_0, R, L \rangle$ (with $|W|$ states) and a Fully Enriched $\mu$-calculus sentence $\varphi$ (with distinct bound variables and binary-encoded grading thresholds):
1. Build a finite parity game $\mathcal{G}_{\mathcal{K}, \varphi}$ using the exact same Emerson–Jutla numbering (Lemma 2, Step 1), direct lookup for $p, \neg p, o, \neg o$ (since $L(o)$ is explicitly listed in $\mathcal{K}$), and the exact same scan gadget (Lemma 2, Step 4) iterating over the ordered list of $\beta$-neighbors of $w \in W$:
   - for $\beta = \alpha$: $\{w' \in W : (w, w') \in R(\alpha)\}$,
   - for $\beta = \alpha^-$: $\{w' \in W : (w', w) \in R(\alpha)\}$.
   Its size is $m_w \le |W|$, so clamping $t = n+1$ at $m_w$ removes all dependence on the binary-encoded magnitude of $n$. Total vertex count is at most $|\varphi| \cdot \bigl(|W| + \sum_{\beta \in Prog \cup Prog^-, w \in W} 2(m_{\beta, w} + 1)^2\bigr) + 2 = O(|\varphi| \cdot |Prog| \cdot |W|^3) = \mathrm{poly}(\|\mathcal{K}\|, |\varphi|)$, with $O(|\varphi| \cdot |Prog| \cdot |W|^3)$ edges.
2. By the Sub-claim of Lemma 2 (now with trivial direct neighbor transition instead of $\mathsf{apply}$), Player $0$ wins from $(w, \varphi)$ iff $w \in \varphi^{\mathcal{K}}$.
3. By Jurdziński (1998, *Inf. Process. Lett.* **68**(3):119–124), deciding the winner of a finite parity game from a given vertex is in $\mathrm{UP} \cap \mathrm{coUP}$.
4. **Multiple initial states $W_0$:** $\mathrm{UP} \cap \mathrm{coUP}$ is closed under finite intersection and finite union: if $L_1, \dots, L_k \in \mathrm{UP} \cap \mathrm{coUP}$ with unambiguous machines $M_i^+$ (for $L_i$) and $M_i^-$ (for $\overline{L_i}$), then:
   - $\bigcap_{i=1}^k L_i$ has unique accepting witness $(u_1, \dots, u_k)$ with $M_i^+$ accepting on $u_i$ (and similarly $\overline{\bigcap_i L_i} = \bigcup_i \overline{L_i}$);
   - $\bigcup_{i=1}^k L_i$ has unique accepting witness $(j, v_1, \dots, v_{j-1}, u_j)$ where $j \in \{1, \dots, k\}$ is the *least* index in $L_j$: $M_i^-$ accepts on $v_i$ for $i < j$ and $M_j^+$ accepts on $u_j$ (exactly one valid witness if some $L_i$ holds, zero if none holds).
   Hence deciding $w \in \varphi^{\mathcal{K}}$ for a single $w \in W_0$, for all $w \in W_0$, or for some $w \in W_0$ all lie in $\mathrm{UP} \cap \mathrm{coUP}$. $\square$

---

## References
- A. Ferrante, A. Murano, and M. Parente, *Enriched $\mu$-Calculi Module Checking*, `arXiv:0805.3462v2`, *LMCS* **4**(3:1), 2008, `doi:10.2168/LMCS-4(3:1)2008`.
- I. Walukiewicz, *Pushdown Processes: Games and Model-Checking*, *CAV 1996* / *Inf. Comput.* **164**(2):234–263, 2001.
- E. A. Emerson and C. S. Jutla, *Tree Automata, Mu-Calculus and Determinacy*, *FOCS 1991*, pp. 368–377.
- A. W. Mostowski, *Games with Forbidden Positions*, Tech. Rep. 78, Univ. Gdańsk, 1991.
- W. Zielonka, *Infinite Games on Finitely Coloured Graphs with Applications to Automata on Infinite Trees*, *Theor. Comput. Sci.* **200**(1–2):135–183, 1998.
- M. Jurdziński, *Deciding the Winner in Parity Games is in $\mathrm{UP} \cap \mathrm{co\text{-}UP}$*, *Inf. Process. Lett.* **68**(3):119–124, 1998.
- M. Hague and C.-H. L. Ong, *A Saturation Method for the Modal Mu-Calculus with Backwards Modalities over Pushdown Systems*, `arXiv:1006.5906v1`, 2010 (prior `EXPTIME` algorithm for the unlabelled `full` sub-row without `Prog`/nominals/graded modalities).
- D. Hausmann and L. Schröder, *Game-Based Local Model Checking for the Coalgebraic $\mu$-Calculus*, *CONCUR 2019*, LIPIcs **140** (contextual prior work: `NP ∩ coNP` for unary-coded graded $\mu$-calculus `FSMC`).
