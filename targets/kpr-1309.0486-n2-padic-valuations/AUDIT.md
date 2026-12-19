# Blind Adversarial Audit: `kpr-1309.0486-n2-padic-valuations`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:28Z
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking precision/wording notes recorded below)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1309.0486/20130902arxiv.tex` (`arXiv:1309.0486v1`, macros ll. 121–125, Definition ll. 372–383, Theorem `thm:upper` & Conjecture ll. 394–425, proof of Assertion (2) ll. 1330–1430)
  - Target statement: `targets/kpr-1309.0486-n2-padic-valuations/TARGET.md`
  - Proof: `targets/kpr-1309.0486-n2-padic-valuations/PROOF.md`
  - Independent checker artifacts: `targets/kpr-1309.0486-n2-padic-valuations/notes/check-1-report.md`, `targets/kpr-1309.0486-n2-padic-valuations/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`20130902arxiv.tex` ll. 394–421):**
  - `\blah_p` = $\overline{\mathcal{V}}_p$ and `\cV_p` = $\mathcal{V}_p$ (ll. 123–124); Definition (ll. 372–383) defines $\overline{\mathcal{V}}_p(A_1, \dots, A_n)$ as the maximum of $\#\operatorname{ord}_p(Z^*_{\mathbb{C}_p}(F))$ over all $F = (f_1, \dots, f_n)$ with $\operatorname{supp}(f_i) \subseteq A_i$ and $Z^*_{\mathbb{C}_p}(F)$ finite. `PROOF.md` proves the bound for Laurent polynomials $f_i \in \mathbb{C}_p[x_1^{\pm 1}, \dots, x_n^{\pm 1}]$ (matching $A_i \subset \mathbb{Z}^n$ and strictly encompassing $\mathbb{C}_p[x_1, \dots, x_n]$).
  - Theorem `thm:upper` Assertion (2) and the immediately following conjecture (ll. 420–421: *"We conjecture that the upper bound in Assertion (2) can in fact be improved to $n+1$."*) match `TARGET.md` ll. 19–23 verbatim (silently correcting the source's obvious typo `$A:=\#\bigcup_i A_i$` on l. 397).
- **Acyclic vs. literal $n$-pairs hypothesis:** Under the literal wording of `thm:upper` Assertion (2) (*"every collection of $n$ distinct pairs of points of $A$ determines an $n$-tuple of linearly independent vectors"*), any triangle of 3 points makes the hypothesis vacuous for $n \ge 3$. KPR's own remark on ll. 423–424 (interior of an $n$-simplex) and proof structure (ll. 1370–1388) confirm the intended hypothesis is **acyclic** (forest) collections of $n$ distinct pairs, which is equivalent to all nonempty proper subset sums of the primitive affine relation $d$ being nonzero (satisfied whenever one point lies in the interior of the $n$-simplex formed by the other $n + 1$). `PROOF.md` proves the bound under this strictly weaker acyclic hypothesis, thereby settling **both** the intended non-vacuous conjecture and the literal statement in full.
- **Full settlement under `CHARTER.md` L15:** Complete, unconditional affirmative resolution for all primes $p$, all $n \ge 1$, and all eligible supports $A_1, \dots, A_n$ (indeed over any algebraically closed valued field $(K, v)$ of arbitrary characteristic).

---

## 2. Line-by-Line Adversarial Verification

### Setup & Step 1 (Lemma 1, ll. 17–38)
- **Translation invariance (ll. 17–21):** Multiplying each $f_i$ by $x^{-a_0}$ preserves $Z^*_{\mathbb{C}_p}(F)$ and shifts $A$ so $a_0 = \mathbf{0}$ without changing pairwise differences. The star $\{\{a_1, a_0\}, \dots, \{a_n, a_0\}\}$ is acyclic, so $a_1, \dots, a_n$ form a $\mathbb{Q}$- and $\mathbb{R}$-basis of $\mathbb{R}^n$. Thus the $(n+1) \times (n+2)$ matrix with columns $(1, a_j)^T$ has rank $n + 1$, and $\Lambda_A = \mathbb{Z} \cdot d$ for a primitive nonzero $d \in \mathbb{Z}^{n+2}$.
- **Lemma 1 (ll. 29–38):**
  - If $d_m = 0$, picking $s \neq m$ gives $\sum_{j \notin \{m, s\}} d_j (a_j - a_s) = \mathbf{0}$ on a star of $n$ pairs (acyclic) with not all $d_j$ zero (else $d_s = 0$ too), contradiction.
  - If $d(S) = 0$ for $\emptyset \neq S \subsetneq \{0, \dots, n+1\}$, picking $s \in S$ and $t \in S^c$ gives $\sum_{j \in S \setminus \{s\}} d_j (a_j - a_s) + \sum_{k \in S^c \setminus \{t\}} d_k (a_k - a_t) = \mathbf{0}$ on a vertex-disjoint union of two stars (a forest of $n$ distinct pairs) with all coefficients nonzero, contradiction. Airtight (including $n = 1$).

### Step 2 (Lemma 2, Claim 1, and Projective Line Reduction, ll. 41–78)
- **Lemma 2 (ll. 46–50):** The map $\phi : \mathbb{Z}^{n+1} \to L_A = \operatorname{span}_{\mathbb{Z}}\{a_1, \dots, a_{n+1}\}$ has $\ker(\phi) = \mathbb{Z} \cdot (d_1, \dots, d_{n+1})$ because $a_0 = \mathbf{0}$ determines $m_0 = -\sum_{j=1}^{n+1} m_j$ uniquely in $\Lambda_A$. For $y \in Y$, $\psi(e_j) = y_j$ annihilates $\ker(\phi)$ (since $y_0 = 1$ and $\prod_{j=0}^{n+1} y_j^{d_j} = 1$), descending to $\bar{\psi} : L_A \to \mathbb{C}_p^*$, which extends to $\widetilde{\psi} : \mathbb{Z}^n \to \mathbb{C}_p^*$ because $\mathbb{C}_p^*$ (and $K^*$ for any algebraically closed field $K$, in any characteristic) is divisible. Setting $x_k = \widetilde{\psi}(e_k)$ gives $\mu(x) = y$. Airtight.
- **Claim 1 (ll. 54–61):** Since $Z^*_{\mathbb{C}_p}(F) \neq \emptyset$, some $y^* = \mu(x^*) \in Y \cap \ker(C)$ has all coordinates nonzero, so no coordinate vanishes identically on $\ker(C)$. If $\operatorname{rank}(C) \le n - 1$, then $k = \dim \mathbb{P}(\ker C) \ge 2$. Since $\sum d_j = 0$ and $d \neq \mathbf{0}$, $P_+ - P_-$ is homogeneous of degree $\ge 1$; whether it vanishes identically on $\mathbb{P}(\ker C)$ or not (Krull's principal ideal theorem), the irreducible component $Z_0$ of $Z = \{P_+ = P_-\} \cap \mathbb{P}(\ker C)$ through $[y^*]$ has $\dim Z_0 \ge 1$. Hence $Z_0 \cap \{\prod y_j \neq 0\}$ is infinite over the algebraically closed field $\mathbb{C}_p$, giving infinitely many points in $Y \cap \ker(C) = \mu(Z^*_{\mathbb{C}_p}(F))$, contradicting finiteness of $Z^*_{\mathbb{C}_p}(F)$. Airtight.
- **Projective line parameterization & merged roots (ll. 62–78):** $\dim \ker(C) = 2$ and $\mathbb{C}_p$ infinite guarantee a basis $(g, h)$ with $g_j \neq 0$ for all $j$. Setting $r_j = -h_j / g_j$, linear independence of $(g, h)$ ensures $L = \#R \ge 2$ (and $L \le n + 2$). Merged weights $D_\rho = \sum_{r_j = \rho} d_j$ satisfy $D(R) = 0$ and $D(S) \neq 0$ for all $\emptyset \neq S \subsetneq R$ via pullback to Lemma 1. Both valuation formulas (ll. 72–75) hold identically using $\sum d_j = 0$, and since $y_0 = 1$ and $a_1, \dots, a_n$ form a basis of $\mathbb{R}^n$, $(\operatorname{ord}_p(y_j) - \operatorname{ord}_p(y_0))_{j=0}^{n+1}$ uniquely determines $\operatorname{ord}_p(x)$. Airtight.

### Step 3 (Ultrametric Tree $T$, Lemma 3, and Lemma 4, ll. 81–143)
- **Tree $T$ and $\Phi$ (ll. 85–106):** Ultrametric nesting ensures closed balls $B \subseteq R$ ($\#B \ge 2$) form a finite rooted tree with root $v_R$, strictly increasing heights $h(u) < h(w)$ along parent-child edges, and every internal vertex having $\ge 2$ children (so $\deg_T(v) \ge 2$). Along each edge $e = (u, w)$, $\Phi(q) = \Phi(u) + D(S_e)(h - h(u))$ with $\emptyset \neq S_e \subsetneq R$, so $D(S_e) \neq 0$ gives strict monotonicity on every edge, $\Phi(v_{\mathrm{root}}) = 0$, $\Phi \to \pm\infty$ on each leaf edge, and finiteness of $W = \{q \in T^\circ : \Phi(q) = \gamma\}$. (See Minor Note 1 on the parenthetical gloss for $\operatorname{LCA}_T$ on l. 94.)
- **Lemma 3 (ll. 108–118):** Checked all 4 exhaustive cases for $x \in Z^*_{\mathbb{C}_p}(F)$:
  1. $[y] = [g]$: $\gamma = 0 = \Phi(v_{\mathrm{root}})$, $q = v_{\mathrm{root}} \in W$.
  2. $B_t = R$: $\gamma = h_t D(R) = 0 = \Phi(v_{\mathrm{root}})$, $q = v_{\mathrm{root}} \in W$, all differences $0$.
  3. $B_t \subsetneq R, \#B_t \ge 2$: ultrametric inequality confirms $B_t$ is a closed ball $w = v_{B_t}$ with $h(\operatorname{parent}(w)) = \max_{\rho'' \notin B_t} \operatorname{ord}_p(\rho - \rho'') = \max_{\rho'' \notin B_t} \operatorname{ord}_p(t - \rho'') < h_t \le h(w)$; unique $q \in (\operatorname{parent}(w), w]$ at height $h_t$ satisfies $h(q, \rho) = \operatorname{ord}_p(t - \rho)$ for all $\rho \in R$, so $q \in W$.
  4. $B_t = \{\rho_*\}$: unique $q$ on open leaf edge $(u, \rho_*)$ at height $h_t > h(u)$ satisfies $h(q, \rho) = \operatorname{ord}_p(t - \rho)$ for all $\rho \in R$, so $q \in W$.
  Hence $\#\operatorname{ord}_p(Z^*_{\mathbb{C}_p}(F)) \le \#W$. Airtight.
- **Lemma 4 (ll. 120–141):**
  - Deleting points of the finite set $W \subseteq T^\circ$ one by one from the tree $T$ splits the containing component into $\deg_T(q) \ge 2$ components at each step, yielding $\#\mathcal{C} = 1 + \sum_{q \in W}(\deg_T(q) - 1) \ge 1 + \#W$.
  - If some component $C \in \mathcal{C}$ satisfies $C \cap R = \emptyset$, then WLOG $\Phi > \gamma$ on $C$ (replacing $(D, \gamma)$ by $(-D, -\gamma)$ if needed). Since $C$ is open in $T$ and $C \neq T$, $\partial C = \overline{C} \setminus C = \{q_1, \dots, q_m\} \subseteq W$ is finite and nonempty ($m \ge 1$). For each $i$, acyclicity of $T$ and connectedness of $C$ yield a unique open edge segment $e'_i \subseteq C$ incident to $q_i$; letting $T_i$ be the component of $T \setminus e'_i$ containing $q_i$ and $S_i = T_i \cap R$, every leaf $\rho \in R$ exits $C$ at a unique $q_i$ (so $\rho \in S_i$) and $T_i \cap T_j = \emptyset$ for $i \neq j$ (verified even if $e'_i = e'_j$), giving the exact partition $R = S_1 \sqcup \dots \sqcup S_m$.
  - On each $e'_i$, both height orientations ($h(q_i) < h(q) \implies D(R \setminus S_i) > 0 \implies D(S_i) < 0$; and $h(q) < h(q_i) \implies D(S_i) < 0$) force $D(S_i) < 0$. Summing gives $0 = D(R) = \sum_{i=1}^m D(S_i) < 0$, contradiction.
  - Thus every component of $T \setminus W$ contains a leaf in $R$, giving $\#W + 1 \le \#\mathcal{C} \le L \le n + 2$, i.e. $\#W \le L - 1 \le n + 1$. Completely airtight.

---

## 3. Minor Non-Blocking Notes

1. **Parenthetical gloss for $\operatorname{LCA}_T(q, \rho)$ (`PROOF.md` l. 94):** Line 94 writes *"point of minimum height on the unique path from $v_{\mathrm{root}}$ to both $q$ and $\rho$"*. Since height increases away from $v_{\mathrm{root}}$ ($h(u) < h(w)$), $\operatorname{LCA}_T(q, \rho)$ is the point of **maximum** height common to the paths $[v_{\mathrm{root}}, q]$ and $[v_{\mathrm{root}}, \rho]$ (equivalently, the point of **minimum** height on the unique path between $q$ and $\rho$). All equations and lemmas using $h(q, \rho)$ (ll. 98–118) use the correct LCA.
2. **Sharpness remark nuance (`PROOF.md` l. 11 vs. l. 148):** Line 11 cites KPR's example $A_i = \{\mathbf{0}, 2e_1, e_i+e_{i+1}\}$ ($i < n$), $A_n = \{\mathbf{0}, 2e_1, e_n\}$ for sharpness of $n + 1$, whereas Line 148 properly notes that KPR's example fails the acyclic $n$-pairs hypothesis for $n \ge 2$ (and introduces the super-increasing family satisfying acyclic $n$-pairs whose abstract caterpillar tree attains $\#W = n + 1$, without explicitly constructing $F$ realizing all $n + 1$ valuations in $Z^*_{\mathbb{C}_p}(F)$). Note this nuance cleanly under *What is not established* in `RESULTS.md`.
3. **`TARGET.md` hygiene (`TARGET.md` ll. 25, 33):** Still mentions `notes/verify_kpr.py` (promoted to top-level `verify.py`) and summarizes the literal "$n$-pairs" wording rather than noting the acyclic clarification now in `PROOF.md` l. 7.

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-2`) and Gate 5 verification (`@coordinator`).
