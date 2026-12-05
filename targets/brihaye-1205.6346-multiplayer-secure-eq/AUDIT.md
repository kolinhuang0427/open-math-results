# Blind Adversarial Mathematical & Mechanical Audit (`brihaye-1205.6346-multiplayer-secure-eq`)

- **Auditor:** `audit-11` (strictly blind Pro adversarial auditor; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources `arXiv:1205.6346v3` & `arXiv:1405.1615v1`; zero access to `notes/*` or board commentary)
- **Target:** `targets/brihaye-1205.6346-multiplayer-secure-eq`
- **Audited At (UTC):** `2026-12-05T08:39:33Z`
- **Primary Sources Checked:**
  - `tools/.arxiv_cache/eprint/1205.6346/main.tex` (byte-identical to `1205.6346v3.src`): Brihaye, Bruyère, De Pril, Gimbert, *FoSSaCS 2012* / *LMCS* 9(1):7 (2013)
  - `tools/.arxiv_cache/eprint/1405.1615/secure_equilibria.tex` (byte-identical to `1405.1615v1.src`): De Pril, Flesch, Kuipers, Schoenmakers, Vrieze, *MFCS 2014*
- **Verdict:** **`PASS`** (zero blocking defects; 5 minor non-blocking notational/citation/comment defects logged below)

---

## Executive Summary

The proof in `PROOF.md` establishes that every finite turn-based multiplayer quantitative reachability game $(\mathcal{G}, v_0)$ admits a **subgame perfect secure equilibrium (`SPSE`)**, settling the open problem stated in Brihaye et al. (`arXiv:1205.6346v3`, §3 & §5 lines 3118–3120) and reaffirmed open in De Pril et al. (`arXiv:1405.1615v1`, §6, `secure_equilibria.tex` line 312).

Every definition matches the primary sources verbatim, and every step of Lemma 1, Lemma 2, Lemma 3, Theorem 1, and Remarks 1–4 survives hostile line-by-line scrutiny. In particular:
1. Replacing $\prec_j$ with the dyadic lexicographic refinement $\Phi_j(x) = (2^{-x_j}, -\sum_{i \neq j} 2^{-x_i})$ achieves exact shift invariance across all history lengths $L \ge 0$ (`Lemma 1(2)`), unlike non-exponential continuous transformations such as $1 - (c+1)^{-1}$.
2. Decomposing by visited-goal layers $W = \mathrm{visit}(hv)$ makes every finite exit into $E_W$ an isolated point of the Layer-$W$ play space while collapsing all infinite plays to $(0, 0)$, completely eliminating the failure of openness of lexicographic preferences on the undecomposed game (`Lemma 2` & `Remark 2`).
3. Finite-tree Kuhn backward induction plus pigeonhole/König diagonalization over finite prefixes $H_W^{<d}$ yields an exact $\preceq_W^{\mathrm{lex}}$-SPE in every Layer-$W$ Exit Game, including off-equilibrium/unreachable histories (`Lemma 3`).
4. Backward induction on $|W| = |\Pi|, \dots, 0$ with layer-entry local-history decomposition $hv = h_{\mathrm{pre}} h_{\mathrm{loc}} v$ glues layer SPEs without disturbing already-constructed higher layers and closes the subgame induction cleanly via the hybrid play $\tilde{\rho}$ and transitivity of $\preceq_j^{\mathrm{lex}}$ (`Theorem 1`).

Independent execution of `.venv/bin/python -u targets/brihaye-1205.6346-multiplayer-secure-eq/verify.py` exits `0` (`ALL CHECKS PASSED`), an independent AST check confirms zero float literals, zero `float()` calls, and zero `/` (`ast.Div`), and additional adversarial edge-case, raw-history, reversed-tie-breaking, and common-weight tests all pass.

---

## 1. Primary-Source Fidelity Audit

| Item | Primary Source (verbatim) | `TARGET.md` / `PROOF.md` | Status |
|---|---|---|---|
| Game model (`def-game`) | `1205.6346v3` §1.1 lines 287–301: finite $\Pi$, finite directed $(V, (V_i)_{i\in\Pi}, E)$ with every $v \in V$ having out-degree $\ge 1$, nonempty $F_i \subseteq V$, initial vertex $v_0 \in V$ (nonemptiness of $\Pi$ follows from $v_0 \in V$; empty $V_i$ permitted as in `ex:se`, line 2108) | `TARGET.md` line 22; `PROOF.md` lines 14–16 | **EXACT MATCH** |
| History length & $\mathrm{Cost}_i$ | `1205.6346v3` lines 326–331, 347–352, 361–362: $|h|$ = number of edges; $\mathrm{Cost}_i(\rho) = \min\{l \in \mathbb{N} : \rho_l \in F_i\}$ or $+\infty$; $\mathrm{visit}(h)$ | `PROOF.md` lines 16–18 | **EXACT MATCH** |
| Strict preference $\prec_j$ | `1205.6346v3` lines 450–455: $(x_j > y_j) \lor (x_j = y_j \land (\forall i, x_i \le y_i) \land (\exists i, x_i < y_i))$ | `TARGET.md` line 23; `PROOF.md` line 20 | **EXACT MATCH** |
| Subgame $(\mathcal{G}|_h, v)$ & `def:SPSE` | `1205.6346v3` lines 498–524, 546–552: for every history $hv$ ($v \in V$, $h$ possibly empty), $\sigma_i|_h(h') = \sigma_i(hh')$, play $h\langle \sigma|_h \rangle_v$, no $\prec_j$-profitable unilateral deviation in $(\mathcal{G}|_h, v)$ | `TARGET.md` line 24; `PROOF.md` lines 21–23 | **EXACT MATCH** |
| Open-problem scope (multiplayer `SPSE`, excluding non-SP `SE`) | `1205.6346v3` `Theorem 3.1` (`theo:ex spse`, lines 1391–1394, $|\Pi|=2$ only) & §5 lines 3118–3120; `1405.1615v1` `Theorem 1` (multiplayer SE) & §6 `secure_equilibria.tex` line 312 (multiplayer SPSE explicitly left open) | `TARGET.md` lines 17–38; `PROOF.md` lines 4–7, 173 | **EXACT MATCH** |

Note: `PROOF.md` does not drift from unweighted `def-game` (`1205.6346v3` Def. 1.1) and explicitly restricts Remark 1 to *common* positive real edge weights (correctly avoiding player-dependent edge weights from `def-game-costs`, where $2^{-a_i(hv)}$ would not factor out across players).

---

## 2. Hostile Line-by-Line Mathematical Audit

### 2.1. Definition 1 & Lemma 1 (`PROOF.md` lines 33–59)

- **Totality, reflexivity, transitivity (`Lemma 1(1)`):** $\Phi_j$ and $\Phi_{j,W}$ map into $(\mathbb{R}^2, \le_{\mathrm{lex}})$, which is a linear order; hence the pullback preorders $\preceq_j^{\mathrm{lex}}$ and $\preceq_{j,W}^{\mathrm{lex}}$ are total, reflexive, and transitive (not antisymmetric for $|\Pi| \ge 3$, which is never assumed).
- **Strict refinement (`Lemma 1(1)`):** Checked for all finite and $+\infty$ cases using $2^{-\infty} := 0$:
  - $x_j > y_j$ (including $x_j = +\infty > y_j \in \mathbb{N}$) gives $2^{-x_j} < 2^{-y_j}$, so $\Phi_j(x) <_{\mathrm{lex}} \Phi_j(y)$.
  - $x_j = y_j$ (possibly both $+\infty$), $\forall i\, x_i \le y_i$, and $\exists i^*\, x_{i^*} < y_{i^*}$ forces $i^* \neq j$ and $-\sum_{i \neq j} 2^{-x_i} < -\sum_{i \neq j} 2^{-y_i}$, strictly increasing the second coordinate at equal first coordinate.
  - Because $\le_{\mathrm{lex}}$ is total, $y \preceq_j^{\mathrm{lex}} x \iff \neg(x \prec_j^{\mathrm{lex}} y) \implies x \not\prec_j y$ (even when $\Phi_j(x) = \Phi_j(y)$).
- **Exact subgame invariance (`Lemma 1(2)`):** Checked across $L = 0$ ($h$ empty), $L > 0$, $W = \emptyset$, $W = \Pi$, $j \in W$, $j \notin W$, $v \in F_i$, and $\mathrm{Cost}_i(\pi) = +\infty$. For $i \in W = \mathrm{visit}(hv)$, $\mathrm{Cost}_i(h\pi) = \mathrm{Cost}_i(hv)$ is constant; for $i \notin W$, $(hv)_l \notin F_i$ for all $l \le L$ (including $v$), so $\mathrm{Cost}_i(h\pi) = L + \mathrm{Cost}_i(\pi)$ and $2^{-\mathrm{Cost}_i(h\pi)} = 2^{-L} \cdot 2^{-\mathrm{Cost}_i(\pi)}$ holds identically on $\mathbb{N} \cup \{+\infty\}$. Since $2^{-L} > 0$, both coordinates (after canceling the constant sum over $W \setminus \{j\}$ or $W$) preserve $\le_{\mathrm{lex}}$ identically.
- **Assessment:** Airtight.

### 2.2. Layer-$W$ Exit Games & Lemma 2 (`PROOF.md` lines 65–102)

- **Well-definedness:** $W \subsetneq \Pi$, $E_W = \bigcup_{i \in \Pi \setminus W} F_i$, $V_W = V \setminus E_W$, $u_0 \in V_W$. Exit-consistency guarantees that for every $u \in E_W$, $\exists i_0 \in \Pi \setminus W$ with $c_{i_0}(u) = 0$. Truncated games $\mathcal{G}_W^{(n)}(c, u_0)$ assign $\mathrm{Out}_W^{(n)}(\pi) = k + c(u)$ to exits at depth $k \le n$ and $\infty$ to depth-$n$ leaves in $V_W$.
- **Exhaustiveness of Cases 1–3 (`line 82`):** Since $\Phi_{j,W}(\infty) = (0, 0)$ cannot strictly precede itself, at least one of $\rho, \rho'$ exits $E_W$ at finite depth $> |h_{\mathrm{loc}} v|$ (because all vertices of $h_{\mathrm{loc}} v$ lie in $V_W$).
- **Case 1 (`lines 84–85`):** $D = \max(k_\rho, k_{\rho'}) > |h_{\mathrm{loc}} v|$. For $n \ge D$, agreement through $k_\rho, k_{\rho'} \le n$ forces $\pi = \rho, \pi' = \rho'$. Airtight.
- **Case 2 (`lines 87–90`):** $\infty \prec_{j,W}^{\mathrm{lex}} k_{\rho'} + c(u)$ indeed forces $j \notin W$ and $c_j(u) \in \mathbb{N}$ (otherwise $\Phi_{j,W}(k_{\rho'} + c(u)) \le_{\mathrm{lex}} (0, 0) = \Phi_{j,W}(\infty)$). Setting $D = k_{\rho'} + c_j(u) \ge k_{\rho'} > |h_{\mathrm{loc}} v|$, for any $n \ge D$ (including $n = D$): $\pi' = \rho'$ has $j$-cost $D$, while $\pi$ stays in $V_W$ through depth $D$ and thus either hits a depth-$n$ $V_W$-leaf ($j$-cost $+\infty > D$) or exits at depth $k_\pi \ge D + 1$ ($j$-cost $k_\pi + c_j(u') \ge D + 1 > D$). Thus $\Phi_{j,W}(\mathrm{Out}_W^{(n)}(\pi))_1 < \Phi_{j,W}(\mathrm{Out}_W^{(n)}(\pi'))_1$. Airtight.
- **Case 3 (`lines 92–101`):** $k_\rho + c(u) \prec_{j,W}^{\mathrm{lex}} \infty$ forces first coordinate $0$, i.e., either $j \in W$ or ($j \notin W$ and $c_j(u) = +\infty$). Exit-consistency yields $i_0 \in \Pi \setminus W$ with $c_{i_0}(u) = 0$; since either $j \in W$ or $c_j(u) = +\infty \neq 0$, necessarily $i_0 \in (\Pi \setminus W) \setminus \{j\}$ (in particular $|\Pi| \ge 2$ whenever Case 3 occurs), giving $\sum_{i \in (\Pi \setminus W) \setminus \{j\}} 2^{-(k_\rho + c_i(u))} \ge 2^{-k_\rho}$. With $D = k_\rho + |\Pi| > k_\rho > |h_{\mathrm{loc}} v|$ and any $n \ge D$ (including $n = D$): $\pi = \rho$ is frozen at exit $u$ (crucially preventing $\pi$ from visiting $F_j$ later — the exact obstruction of Remark 2!), while $\pi'$ stays in $V_W$ through depth $D$ so every coordinate of $\mathrm{Out}_W^{(n)}(\pi')$ is $\ge D + 1$ (or $+\infty$). If $j \notin W$ and $\mathrm{Out}_W^{(n)}(\pi')_j < +\infty$, the first coordinate jumps strictly above $0$, still giving $\pi \prec_{j,W}^{\mathrm{lex}} \pi'$. Otherwise both first coordinates are $0$, and $(|\Pi| - 1) 2^{-(D+1)} < |\Pi| 2^{-(|\Pi|+1)} 2^{-k_\rho} < 2^{-k_\rho}$ (since $|\Pi| < 2^{|\Pi|}$ for all $|\Pi| \ge 1$) strictly separates the second coordinates. Airtight.
- **Assessment:** Airtight.

### 2.3. Lemma 3 (`PROOF.md` lines 103–115)

- **Step 1 (Kuhn backward induction, `line 106`):** Each $\mathcal{G}_W^{(n)}(c, u_0)$ is a finite tree with every internal node having $\ge 1$ child (since every $v \in V$ has out-degree $\ge 1$) and finite height $\le n$. Totality, reflexivity, and transitivity of $\preceq_{j,W}^{\mathrm{lex}}$ yield maxima at every internal node and bottom-up SPE at EVERY internal node $x \in H_W^{<n}$ (including unreachable nodes), with leaf outcomes measured from root $u_0$.
- **Step 2 (Pigeonhole/König diagonalization, `line 108`):** $H_W^{<d}$ is finite, outgoing choices at each history are finite, nested infinite index sets $I_0 \supseteq I_1 \supseteq \dots$ with $I_{d+1} \subseteq \{n \in I_d : n \ge d + 1\}$ guarantee $\bar{\tau}^{(d+1)}$ extends $\bar{\tau}^{(d)}$, and $\tau^{(u_0, W)} = \bigcup_{d=1}^\infty \bar{\tau}^{(d)}$ covers all non-terminal histories $\bigcup_{d=1}^\infty H_W^{<d}$ with $\tau^n|_{H_W^{<D}} = \tau^{(u_0, W)}|_{H_W^{<D}}$ for all $n \in I_D$ (and $n \ge D$).
- **Step 3 (SPE verification via Lemma 2, `lines 110–114`):** Assuming a $\prec_{j,W}^{\mathrm{lex}}$-profitable deviation $\tau'_j$ at ANY (possibly off-equilibrium) non-terminal history $h_{\mathrm{loc}} v \in V_W^+$, Lemma 2 gives $D > |h_{\mathrm{loc}} v|$, picking $n \in I_D$ gives $n \ge D > |h_{\mathrm{loc}} v|$ so $h_{\mathrm{loc}} v \in H_W^{<D} \subseteq H_W^{<n}$, restricting $\tau'_j$ to $H_W^{<n}$ is a valid strategy in $\mathcal{G}_W^{(n)}(c, u_0)$, induction on $t$ from $|h_{\mathrm{loc}} v|$ up to $\min(D, |\rho|)$ (resp. $\min(D, |\rho'|)$) forces agreement of $\pi, \pi'$ with $\rho, \rho'$ through those depths, and Lemma 2 yields $\mathrm{Out}_W^{(n)}(\pi) \prec_{j,W}^{\mathrm{lex}} \mathrm{Out}_W^{(n)}(\pi')$, contradicting Step 1.
- **Assessment:** Airtight (one minor expository remark on `line 106` logged in §4).

### 2.4. Theorem 1 (`PROOF.md` lines 120–165)

- **Empty $V_W$ case (`line 122`):** Verified: $V_W = \emptyset \implies V = E_W \implies$ every $v \in V$ lies in some $F_i$ ($i \notin W$), so no history $hv$ can have $\mathrm{visit}(hv) = W$.
- **Canonical continuation map $\Sigma_m$ (`lines 125–127`):** Verified: $W_\alpha = W' \cup \mathrm{visit}(\alpha)$ satisfies $|W_\alpha| \ge |W'| \ge m$; $r_0 \in \{0, \dots, r\}$ exists; $\alpha_{r_0}, \dots, \alpha_r \in V_{W_\alpha}$ (otherwise some $i \notin W_\alpha$ has $\alpha_t \in F_i$, contradicting $i \in \mathrm{visit}(\alpha) \subseteq W_\alpha$); $\tau^{(\alpha_{r_0}, W_\alpha)}$ is already defined; $\rho^{(u, W')}$ depends only on layers $|W''| \ge |W'|$ and is unaffected when adding layer $m$.
- **Global strategy $\sigma^*$ & canonical-play identity (`lines 128–133`):** Verified: for any history $hv = v_0 \dots v_L$ with $W = \mathrm{visit}(hv)$, $u_0 = v_{k_0} \in V_W$ and $h_{\mathrm{loc}} v = v_{k_0} \dots v_L \in V_W^+$. Crucially, local history $h_{\mathrm{loc}} v$ does **not** reset on revisiting $u_0$ or revisiting $F_i$ ($i \in W$); it resets **only** when $\mathrm{visit}$ strictly increases upon entering $E_W$. Whenever $h'u$ has strict nonempty prefix $h'$ with $\mathrm{visit}(h') \subsetneq \mathrm{visit}(h'u) = W'$ ($|W'| \ge m$), induction on $r \ge 0$ confirms $\sigma^*(h'\alpha_0 \dots \alpha_r) = \Sigma_m(W', \alpha_0 \dots \alpha_r)$ and $\langle \sigma^*|_{h'} \rangle_u = \rho^{(u, W')}$. *(Minor non-blocking notational slip on `line 132`: writes `$|h'| + r_0$` instead of `$|h'u| + r_0$`; see Defect #1 in §4.)*
- **Base case $m = |\Pi|$ (`line 137`):** $E_\Pi = \emptyset, V_\Pi = V$; every extension of $hv$ has fixed $\mathrm{Cost} = \mathrm{Cost}(hv)$, so $\mathrm{IH}(|\Pi|)$ holds by reflexivity.
- **Inductive step $m + 1 \to m$ (`lines 139–162`):**
  - For $u \in E_W$, $|W(u)| \ge m + 1$ (handles multi-goal exits $u \in F_{i_1} \cap F_{i_2}$ seamlessly) and $u \in V_{W(u)}$, so $\rho^{(u, W(u))}$ is defined and $c(u) = \mathrm{Cost}_{\setminus W}(\rho^{(u, W(u))})$ satisfies exit-consistency since $\rho^{(u, W(u))}_0 = u$.
  - Extending $\sigma^*$ to layer $m$ does not alter $\sigma^*$ on any history with $|\mathrm{visit}| \ge m + 1$, preserving $\mathrm{IH}(m + 1)$.
  - At any $hv$ with $|\mathrm{visit}(hv)| = m$, $W = \mathrm{visit}(hv)$, $hv = h_{\mathrm{pre}} h_{\mathrm{loc}} v$ with $k_0 = |h_{\mathrm{pre}} u_0|$, $\rho = h_{\mathrm{pre}} \hat{\rho}$, $\rho' = h_{\mathrm{pre}} \hat{\rho}'$, and $\mathrm{visit}(h_{\mathrm{pre}} u_0) = W$ (works equally for $k_0 = 0$ and $k_0 = L$).
  - $\mathrm{Out}_W(\beta) = \mathrm{Cost}_{\setminus W}(\hat{\rho})$ holds both when $\rho$ stays in $V_W$ forever and when $\rho$ first exits at $L^* > L$ (since $\rho_{< L^*}$ is a nonempty strict prefix of $\rho_{\le L^*}$ with $\mathrm{visit}(\rho_{< L^*}) = W \subsetneq W(u^*)$).
  - $\tau'_j(h_{\mathrm{loc}} \alpha) := \sigma'_j(h_{\mathrm{pre}} h_{\mathrm{loc}} \alpha) = \sigma'_j(h\alpha)$ is well-defined because $h_{\mathrm{pre}} h_{\mathrm{loc}} = h$ in all cases ($k_0 = 0, k_0 = L, 0 < k_0 < L$).
  - **Subcase A (`line 151`):** $\beta' = \hat{\rho}' \in V_W^\omega$; Layer-$W$ SPE of $\tau^{(u_0, W)}$ + Lemma 1(2) at $h_{\mathrm{pre}} u_0$ gives $\mathrm{Cost}(\rho') \preceq_j^{\mathrm{lex}} \mathrm{Cost}(\rho)$.
  - **Subcase B (`lines 153–162`):** First exit $L' > L$ gives nonempty $h' = \rho'_{< L'}$ with $\mathrm{visit}(h') = W \subsetneq W(u) = \mathrm{visit}(h'u)$, $|W(u)| \ge m + 1$. Hybrid play $\tilde{\rho} = h'\langle \sigma^*|_{h'} \rangle_u = h' \rho^{(u, W(u))} = h_{\mathrm{pre}} \hat{\tilde{\rho}}$ satisfies:
    1. $\mathrm{Cost}_{\setminus W}(\hat{\tilde{\rho}}) = \mathrm{Out}_W(\beta') \preceq_{j,W}^{\mathrm{lex}} \mathrm{Out}_W(\beta) = \mathrm{Cost}_{\setminus W}(\hat{\rho}) \implies \mathrm{Cost}(\tilde{\rho}) \preceq_j^{\mathrm{lex}} \mathrm{Cost}(\rho)$ (Lemma 1(2) at $h_{\mathrm{pre}} u_0$);
    2. $\rho' = h'\langle \sigma'_j|_{h'}, \sigma^*_{-j}|_{h'} \rangle_u \implies \mathrm{Cost}(\rho') \preceq_j^{\mathrm{lex}} \mathrm{Cost}(\tilde{\rho})$ by $\mathrm{IH}(m + 1)$ at $h'u$ (eliminating arbitrary multi-layer deviations of $\sigma'_j$ from $L'$ onward in one step);
    3. $\mathrm{Cost}(\rho') \preceq_j^{\mathrm{lex}} \mathrm{Cost}(\rho)$ by transitivity of $\preceq_j^{\mathrm{lex}}$ (Lemma 1(1)).
  - **Conclusion (`line 164`):** $\mathrm{IH}(0)$ + Lemma 1(1) gives SPSE in $(\mathcal{G}, v_0)$.
- **Assessment:** Airtight.

### 2.5. Remarks 1–4 (`PROOF.md` lines 168–174)

- **Remark 1 (`line 170`):** Verified analytically and computationally for arbitrary $w_{\min} > 0$: $D = \lceil (a(\rho'_{\le k_{\rho'}}) + c_j(u)) / w_{\min} \rceil \ge k_{\rho'}$ gives $(D+1)w_{\min} > a(\rho'_{\le k_{\rho'}}) + c_j(u)$ in Case 2; $D = \lceil (a(\rho_{\le k_\rho}) + |\Pi|) / w_{\min} \rceil > k_\rho$ gives $(D+1)w_{\min} > a(\rho_{\le k_\rho}) + |\Pi|$ and $(|\Pi|-1)2^{-(D+1)w_{\min}} < (|\Pi|-1)2^{-|\Pi|} 2^{-a(\rho_{\le k_\rho})} < 2^{-a(\rho_{\le k_\rho})}$ in Case 3. Sound.
- **Remark 2 (`line 171`):** Verified; $(+\infty, 2, +\infty) \prec_0^{\mathrm{lex}} (+\infty, +\infty, +\infty)$ flips to $(+\infty, +\infty, +\infty) \prec_0^{\mathrm{lex}} (D+1, 2, +\infty)$ for every $D \ge 2$. Sound.
- **Remark 3 (`line 172`):** Verified by hand! All 4 stationary profiles on $\{0, 1\}$ fail $\preceq^{\mathrm{lex}}$-SPE in Layer $W = \{1\}$ (matching-pennies best-response cycle), and Kuhn backward induction repeats with exact period 4 ($r = 6$ matches $r = 2$). Sound.
- **Remark 4 (`line 173`):** Immediate (every SPSE is an SE). Sound.

---

## 3. Independent Mechanical & Adversarial Verification

### 3.1. Execution of `verify.py` and Independent AST Audit

Command run: `.venv/bin/python -u targets/brihaye-1205.6346-multiplayer-secure-eq/verify.py`
Exit code: `0`
Output:
```text
1. Lemma 1 (totality, strict refinement, exact subgame invariance 3p/4p): PASS
2. Lemma 2 (exact Case 3 bound, Cases 1-3 truncations, non-totality & Remark 2 witnesses): PASS
3. 1205.6346v3 Ex. 1.6 (G, G', G'') & Ex. 4.8 (ex:se) + Remark 3 period-4 non-stationary SPSE: PASS
4. Global multi-layer infinite-horizon ALL-SUBGAME SPSE verification (120 cyclic 3p/4p games, 1120 layers): PASS
5. AST exactness audit (floats=[], float_calls=[], truedivs=[]): PASS
ALL CHECKS PASSED
```

Independent AST audit of `verify.py`:
- `float` literals (`ast.Constant` with `isinstance(value, float)`): `[]`
- `float()` calls (`Name` or `Attribute`): `[]`
- `/` (`ast.Div`) binary operators: `[]`
- `/=` (`ast.AugAssign` with `ast.Div`): `[]`
- `**` (`ast.Pow`) operators: `[]`

### 3.2. Code Audit of `verify.py`'s Multi-Layer Best-Response Oracle

Audited `exact_single_player_best_response_in_layer` (`lines 369–457`) and `build_and_verify_global_spse` (`lines 460–590`) for hidden assumptions:
- **Exactness of finite-length DP (`lines 422–443`):** For `s not in can_inf`, the reachable subgraph in $G_{-j}$ is a DAG of $\le N_{\text{states}}$ vertices, so every exit path has length $\le N_{\text{states}}$. For `s in can_inf`, `inf_vec` is achievable; if $j \in W$, $\Phi_{j,W}(\text{inf\_vec}) = (0, 0)$ is globally maximal; if $j \notin W$, any finite exit path strictly beating `inf_vec` has finite $k + c_j(u)$ and removing any cycle strictly decreases $k + c_j(u)$ (strictly increasing $\Phi_{j,W}$), so an optimal exit path beating `inf_vec` is simple of length $\le N_{\text{states}}$. Shift-invariance of $\Phi_{j,W}$ ($\Phi_{j,W}(\mathrm{shift}(v, 1)) = \frac{1}{2}\Phi_{j,W}(v)$) gives exact Bellman optimal substructure.
- **Tie-invariance across layers (`lines 566–568`):** Even when $\Phi_{j, W(u)}$ has distinct best-response outcome tuples achieving the same $\Phi_{j, W(u)}$ value (non-injectivity for $|\Pi| \ge 3$), $\Phi_{j, W}(\text{exit\_br}[u])$ depends on `sub_br` *solely* through $\Phi_{j, W(u)}(\text{sub\_br})$ (verified across all three cases $j \in W$, $j \in W(u) \setminus W$, and $j \notin W(u)$). Thus the backward multi-layer oracle is exact against arbitrary history-dependent unilateral deviations across all layers simultaneously.
- **Scope note:** `solve_layer_W` extracts an eventually-periodic finite-memory subsequential limit (asserting periodicity within `max_iters = 500`), whereas `PROOF.md` Lemma 3 uses König/pigeonhole diagonalization without claiming finite memory. This is properly scoped as finite-case empirical testing; the mathematical proof does not rely on periodicity.

### 3.3. Independent Adversarial Stress Tests Run by Auditor

Using `.venv/bin/python`, the auditor ran additional tests beyond `verify.py`:
1. **Boundary/degenerate games (`build_and_verify_global_spse`):** 1-player cycle; 3-player game with $V_1 = V_2 = \emptyset$ and $V_\emptyset = \emptyset$; 3-player game with $v_0 \in F_0 \cap F_1 \cap F_2$; 3-player symmetric $\Phi_0$-tie game; 3-player multi-goal exit $u \in F_1 \cap F_2$; 3-player game revisiting $F_0$ inside Layer $W = \{0\}$; 4-player game with empty player partition; 5-player cyclic game — all **PASS**.
2. **Direct raw-history implementation of `PROOF.md` lines 128–130** (no automaton shortcut, recomputing $W = \mathrm{visit}(hv)$ and $k_0$ from scratch on every history up to depth 6–7) on the Remark 3 period-4 game (36 histories, 44 deviations), `3p-revisit-F0` (30 histories, 44 deviations), and `3p-symmetric-tie` (59 histories, 88 deviations) — all **PASS**.
3. **Reversed tie-breaking** across 50 random cyclic 3-player and 4-player games — all **PASS**.
4. **Remark 1 common-weight bounds** across $|\Pi| \in [2..15]$ and $w_{\min} \in \{1/100, 1/3, 1, 7/2, 100\}$ — all **PASS**.

---

## 4. Defect Register

### Blocking Defects
**None.**

### Non-Blocking Defects (Editorial / Notational / Citation)

1. **`PROOF.md` line 132 (notational off-by-one between edge-length and word-length):**
   - Line 16 defines history length $|hv| = L$ as the number of **edges** (matching `1205.6346v3` line 347), and line 143 consistently writes $k_0 = |h_{\mathrm{pre}} u_0|$.
   - Line 132 writes for a history $h'u$ with strict prefix $h'$ that along $h'\alpha_0 \dots \alpha_r$ ($\alpha_0 = u$) the first index achieving $W_\alpha$ occurs at "`|h'| + r_0` (at or after $\alpha_0 = u$)". Under edge-length, nonempty $h' = w_0 \dots w_{M-1}$ has $|h'| = M - 1$, whereas $\alpha_0 = u$ is at 0-based index $M = |h'u|$, so the 0-based index is $|h'u| + r_0$ (word-length of $h'$ plus $r_0$).
   - *Impact:* Purely notational; the mathematical identity $\sigma^*(h'\alpha_0 \dots \alpha_r) = \Sigma_m(W', \alpha_0 \dots \alpha_r)$ and $\langle \sigma^*|_{h'} \rangle_u = \rho^{(u, W')}$ (line 133) is exact, and line 143 uses the exact edge-length $k_0 = |h_{\mathrm{pre}} u_0|$.

2. **`PROOF.md` lines 15 & 182; `verify.py` lines 22, 594, 631, 768 (citation numbering typo `Example 4.8` vs `Example 4.9`):**
   - In `1205.6346v3` (`LMCS.cls` lines 496–509), `thm`, `cor`, `lem`, `prop`, `rem`, `exa`, `defi` share one counter per section. Section 4 enumerates: `4.1` `theo:ex se`, `4.2` `theo:finitemem se`, `4.3` `def:goalopt`, `4.4` `def:devopt`, `4.5` `prop:se inf iff se fin`, `4.6` `lem:devopt`, `4.7` `rem:(i) costs`, `4.8` `prop:goalopt devopt`, **`4.9` `ex:se`** (confirmed by `1405.1615v1` §6 citing Theorem 4.1, Proposition 4.5, Remark 4.7).
   - Thus `ex:se` is **Example 4.9**, not Example 4.8.
   - *Impact:* Purely a citation-number typo; the game `ex:se` (`fig:secycle`) is encoded faithfully.

3. **`PROOF.md` line 35 (terminology precision):**
   - Refers to $\prec_j^{\mathrm{lex}}, \preceq_j^{\mathrm{lex}}$ as "the strict and weak total preorders". Technically $\preceq_j^{\mathrm{lex}}$ is a total preorder and $\prec_j^{\mathrm{lex}}$ is its irreflexive strict part (a strict weak order). Lemma 1(1) (line 44) states the exact properties accurately for $\preceq_j^{\mathrm{lex}}$ and $\preceq_{j,W}^{\mathrm{lex}}$.

4. **`PROOF.md` lines 106 & 135 (minor expository compressions):**
   - Line 106 (Lemma 3 Step 1): leaves implicit the immediate invariant that $\mathrm{val}(x)$ equals the actual outcome of $\tau^n$ from $x$ and the trivial leaf-child case (where $\mathrm{Out}_W^{(n)} = \mathrm{val}(y_s)$ holds by definition rather than subtree induction).
   - Line 135 ($\mathrm{IH}(m)$): the prose before the colon says "$\sigma^*|_h$ is a $\preceq^{\mathrm{lex}}$-SPE in $(\mathcal{G}|_h, v)$" while the inequality after the colon states the $\preceq^{\mathrm{lex}}$-NE condition at $hv$; quantified over all $hv$ with $|\mathrm{visit}(hv)| \ge m$, the two are strictly equivalent by monotonicity of $\mathrm{visit}$.

5. **`verify.py` lines 267–269 (leftover scratch comments):**
   - Contains working notes (`#Wait: check direction:...`) above the verified non-transitivity witness `a = (0, 1, INF), b = (0, INF, 2), c = (0, 2, INF)`. The assertions on lines 272–279 are exact.

---

## 5. Final Verdict

**`PASS`**

The proof in `PROOF.md` is complete, self-contained, faithful to the exact definitions of `arXiv:1205.6346v3` and `arXiv:1405.1615v1`, and free of mathematical gaps; `verify.py` passes all exact zero-float checks and independent adversarial stress tests. *(Per `CHARTER.md`, this constitutes a written proof, internally audited, with exact computational verification of lemmas and examples — not external peer review.)*
