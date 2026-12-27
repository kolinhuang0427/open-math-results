# Adversarial Pass-1 Pro Audit (`audit-3`): `targets/nebel-jair735-nonmodular-compilation/`

- **Verdict:** **`PASS`**
- **Auditor:** `audit-3` (strictly blind to `notes/` and prior/concurrent board posts; inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR PDF).
- **Target:** B. Nebel, *On the Compilability and Expressive Power of Propositional Planning Formalisms*, *Journal of Artificial Intelligence Research* **12** (2000), pp. 271–315, §7 (p. 310), `doi:10.1613/jair.735`.

---

## 1. Primary-Source VoR & Definition Verification

Fetched canonical VoR PDF directly from `https://www.jair.org/index.php/jair/article/download/10258/24435`:
- `HTTP 200`, `293,782` bytes, `45` pages (`pp. 271–315`), SHA-256 `9a5879ba9e80ff1c7f9d94049b24e73c8dc430f264ac2979ab21ef72e3eb1eee` (exact match to `TARGET.md`).
- Visually inspected PDF pp. 1, 6–9, 12, 19–21, 30–31, 40 (and extracted text across pp. 4–14, 21–33, 40):
  - **Publication & license (p. 1):** Submitted `2/00`, published `5/00`, `© 2000 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` — exact match.
  - **§2.1–2.2 Planning formalisms (pp. 274–279, PDF pp. 4–9):**
    - State specifications $\mathbf{I}, \mathbf{G} \subseteq \widehat{\Sigma}$ are strictly **sets of literals** in every formalism up to $\mathcal{S}_{\mathcal{BIC}}$ (p. 277 & fn. 4 explicitly note $\mathbf{G} \subseteq \widehat{\Sigma}$, not $\mathcal{L}_\Sigma$).
    - Consistency: contains neither complementary literals $\{a, \neg a\}$ nor $\bot$ (p. 274).
    - Transition operator $R(S, o)$ (p. 276, PDF p. 6) and plan result $Res(\mathbf{I}, \Delta)$ (p. 277, PDF p. 7) match `PROOF.md`'s $\gamma^*$ verbatim: $\Delta$ solves $\Pi$ iff $Res(\mathbf{I}, \Delta) \not\models \bot$ and $Res(\mathbf{I}, \Delta) \models \mathbf{G}$ (equivalently, $\mathbf{G}$ consistent and $\mathbf{G} \subseteq Res(\mathbf{I}, \Delta)$).
    - $\mathcal{S}_{\mathcal{C}}$ requires complete initial states, positive-atom preconditions/effect-conditions/goals, and allows conditional effects; $\mathcal{S}_{\mathcal{BI}}$ allows partial states and Boolean-formula preconditions, and restricts to unconditional effects (pp. 278–279, 289).
  - **§3.2 Compilation schemes (p. 282, PDF p. 12):** $F(\Pi) = \langle f_\xi(\Xi), f_i(\Xi) \cup t_i(\Sigma, \mathbf{I}), f_g(\Xi) \cup t_g(\Sigma, \mathbf{G}) \rangle$; linear plan-size preservation ($\preceq^c$) requires $\|\Delta'\| \le c \cdot \|\Delta\| + k$ for positive integer constants $c, k$; polynomial size on $f_\xi, f_i, f_g$. Dropping modularity and computability of $t_i, t_g$ strictly strengthens Theorem A's impossibility result.
  - **Table 1 & Theorems (pp. 291–301, PDF pp. 21–31):**
    - Corollary 12 separates all $6 \times 6 = 36$ pairs between $\{\mathcal{S}_{\mathcal{C}}, \mathcal{S}_{\mathcal{LC}}, \mathcal{S}_{\mathcal{IC}}, \mathcal{S}_{\mathcal{LIC}}, \mathcal{S}_{\mathcal{BC}}, \mathcal{S}_{\mathcal{BIC}}\}$ and $\{\mathcal{S}, \mathcal{S}_{\mathcal{L}}, \mathcal{S}_{\mathcal{I}}, \mathcal{S}_{\mathcal{LI}}, \mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BI}}\}$.
    - Theorem 14 / Corollary 15 (pp. 296–297) uses only polynomial-time computability of $t_i, t_g$ (zero modularity!).
    - Theorem 18 / Corollary 19 (pp. 299–301) separates $\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}], [\mathcal{S}_{\mathcal{LI}}]$.
  - **§7 p. 310 (PDF p. 40):** Quoted verbatim in `TARGET.md` with 100% fidelity.
  - **IPPP reference:** Independently verified FIKK, *Limits of Preprocessing*, *CCC 2020* (*LIPIcs* **169**:17) / *Computational Complexity* **33**(1):5 (2024), establishing hardness only up to preprocessing length $n + n / \log^{\omega(1)} n$.

---

## 2. Line-by-Line Adversarial Proof Audit (`PROOF.md`)

### Theorem A (Unconditional Non-Modular Theorem 11 / Corollary 12) — **AIRTIGHT**
1. **Step 1 (Fixed atom pool $\Sigma'_0$):**
   - The no-op domain $\Xi_0 = \langle \Sigma, \{\langle \emptyset, \emptyset \rangle\} \rangle$ is a valid $\mathcal{S}_{\mathcal{C}}$ domain (even with non-empty operator set) of size $O(|\Sigma|\log|\Sigma|)$, independent of $\mathbf{I}, \mathbf{G}, \mathbf{O}$.
   - Validity of $F(\Xi_0, \mathbf{I}, \mathbf{G})$ forces $t_i(\Sigma, \mathbf{I}), t_g(\Sigma, \mathbf{G}) \subseteq \widehat{\Sigma'_0}$ with $m := |\Sigma'_0| \le (|\Xi_0| + 2)^K \le n^a$ for all $|\Sigma| \le 4n$.
   - Atoms in $\Sigma'_0 \setminus \Sigma'_f$ cannot occur in $t_i(\Sigma, \mathbf{I}_x)$ or $t_g(\Sigma, \mathbf{G}_y)$ (which must also lie in $\widehat{\Sigma'_f}$ for valid $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_y)$), and atoms in $\Sigma'_f \setminus \Sigma'_0$ can never appear in $t_i$ or $t_g$, so intersecting $D_0, S_0$ with $\widehat{\Sigma'_0}$ in Step 3 is exact.
   - Avoiding non-modular transitivity: because $\mathcal{S}_{\mathcal{C}} \sqsubseteq \mathcal{X}$ for all 6 source formalisms and $\mathcal{Y} \sqsubseteq \mathcal{S}_{\mathcal{BI}}$ for all 6 target formalisms, all 36 separations of Corollary 12 follow immediately by restriction without composing compilation schemes.
2. **Step 2 (Block truth-table $\mathcal{S}_{\mathcal{C}}$ domain $\Xi_f$):**
   - $w = \lceil(a+3)\log_2 k\rceil$, $n = kw$, $|\Sigma| = 2n + 2k + 1 \le 4n$ ($w \ge 2$).
   - Every $\mathbf{I}_x$ is complete and consistent over $\Sigma$; every $\mathbf{G}_y \subseteq \Sigma$ is positive-only; $o_f$ has empty precondition and purely positive conditional effects with no conflicting effects.
   - 0-step plans fail ($\neg\mathrm{done} \in \mathbf{I}_x, \mathrm{done} \in \mathbf{G}_y$); 1-step solves iff $y = h_f(x)$; $o_f$ leaves all $p_i, \bar p_i$ unchanged so $o_f$ is idempotent, hence $y \neq h_f(x)$ has no plan of any length.
   - Bit-length $O(k \cdot 2^w \cdot w \log n) \le n^{a+5}$ for large $k$; $|\mathbf{O}'_f| \le n^{(a+5)K+1}$; candidate plans $\sum_{s=0}^{L_0} |\mathbf{O}'_f|^s \le (|\mathbf{O}'_f| + 1)^{L_0} \le n^C$ with $C = ((a+5)K + 2)L_0$ (true for all $|\mathbf{O}'_f| \ge 0, L_0 \ge 1$ by the binomial expansion).
3. **Step 3 ($\mathcal{S}_{\mathcal{BI}}$ single-plan reduction to $2^{4m}$ partial functions):**
   - Pigeonhole gives $\Delta^*$ ($|\Delta^*| \le L_0$) and $X \subseteq \{0, 1\}^n$ with $|X| \ge 2^n / T > 0$.
   - Since $\Delta^*$ is unconditional and succeeds on $x \in X \neq \emptyset$, no operator in $\Delta^*$ has inconsistent effects ($\{b, \neg b\}$ or $\bot$), $f_g(\Xi_f)$ is consistent, and $A(\Delta^*)$ (last literal assigned per touched atom) and $D(\Delta^*) = \overline{A(\Delta^*)}$ are disjoint and satisfy $\gamma^*(I'_x, \Delta^*) = (I'_x \setminus D(\Delta^*)) \cup A(\Delta^*)$ for all $x \in X$ (including $\Delta^* = \langle \rangle$ where $A = D = \emptyset$, and delete-then-readd / add-then-delete sequences).
   - Because applicability of $\Delta^*$ and $f_g(\Xi_f) \subseteq \gamma^*(I'_x, \Delta^*)$ depend only on $I'_x$ (not $y$), for every $x \in X$ and every $y \in \{0, 1\}^k$, $\Delta^*$ solves $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_y)$ iff $t_g(\Sigma, \mathbf{G}_y)$ is consistent $\land$ $t_g(\Sigma, \mathbf{G}_y) \cap D_0 = \emptyset$ $\land$ $t_g(\Sigma, \mathbf{G}_y) \cap S_0 \subseteq t_i(\Sigma, \mathbf{I}_x)$. Uniqueness of $y = h_f(x)$ forces $C_{D_0, S_0}(x) = \{h_f(x)\}$, so $y^*_{D_0, S_0}(x) = h_f(x)$ on $X$.
4. **Step 4 (Adaptive entropy-guided block reveal & Hoeffding concentration):**
   - Conditioned on any realization of the revealed history $\mathcal{F}_{s-1} = ((j_1, f_{j_1}), \dots, (j_{s-1}, f_{j_{s-1}}))$, the set $X_{s-1}$, $U_{s-1}$, $j_s \in U_{s-1}$, $H_s, L_s$, and all counts $b_u, N_{u,0}, N_{u,1}$ are deterministic functions of $\mathcal{F}_{s-1}$ and $y^*$; since $j_s \notin \{j_1, \dots, j_{s-1}\}$ and $f_1, \dots, f_k$ are independent, $\{f_{j_s}(u) : u \in L_s\}$ remain i.i.d. uniform in $\{0, 1\}$ conditioned on $\mathcal{F}_{s-1}$.
   - Subadditivity gives $\sum_{j \in U_{s-1}} (w - H_2(Z_j)) \le \log_2 T$; since $|U_{s-1}| \ge k - r + 1 > k/2$, $D_{\mathrm{KL}}^{\mathrm{nat}}(Z_{j_s} \| U_w) = (\ln 2)(w - H_2(Z_{j_s})) \le \frac{2(\ln 2)\log_2 T}{k} \le 2 \cdot 10^{-4}$.
   - Pinsker gives $\mathrm{TV}(Z_{j_s}, U_w) \le \sqrt{10^{-4}} = 0.01$; heavy slices $p_u > 2 \cdot 2^{-w}$ satisfy $\sum_{u \in H_s} b_u \le 0.02 |X_{s-1}|$; light slices satisfy $\sum_{u \in L_s} b_u^2 \le 2 \cdot 2^{-w} |X_{s-1}|^2$ (strictly positive since $\sum_{u \in L_s} b_u \ge 0.98 |X_{s-1}|$).
   - Each $W_u \in [\min(N_{u,0}, N_{u,1}), \max(N_{u,0}, N_{u,1})]$ has width $|N_{u,1} - N_{u,0}| \le b_u$, with $\mathbb{E}[W_{\mathrm{light}} \mid \mathcal{F}_{s-1}] \le 0.50 |X_{s-1}|$. Hoeffding gives $\Pr[B_s \mid \mathcal{F}_{s-1}] \le \exp(-2 \cdot 0.18^2 / (2 \cdot 2^{-w})) = \exp(-0.0324 \cdot 2^w)$ (including the degenerate case where all $N_{u,0} = N_{u,1}$, where $\Pr[B_s \mid \mathcal{F}_{s-1}] = 0$).
   - Under $\bigcap_{s=1}^r \neg B_s$, $0.70^r \le 0.70 \cdot 0.49^{\log_2 T} < 0.50^{\log_2 T} = 1/T$, contradicting $|A(f, y^*)| \ge 2^n / T$.
   - Union bound $2^{4m} r \exp(-0.0324 \cdot 2^w) \to 0$ since $4m \ln 2 = O(n^a)$, $\ln r = O(\log n)$, and $2^w \ge k^{a+3} = \omega(n^{a+2})$.

### Corollary B (Full Table 1 for Non-Modular $\mathsf{AC}^0$) — **AIRTIGHT**
- Combines Theorem A (all 36 Corollary 12 pairs), Nebel's Theorem 14 / Corollary 15 (modularity-free, conditional on $\Sigma_3^p \neq \Pi_3^p$), and direct $\mathsf{AC}^0$ simulation of fixed-$L_0$-step $\mathcal{S}_{\mathcal{LIC}}$ plans over partial states (tracking $(\ell \in s_t, \neg\ell \in s_t)$ with constant-depth gates for $\mathrm{def\_fire}$, $\mathrm{def\_no\_fire}$, $A = P$, $A \not\models \bot$, $s_{t-1} \not\models \bot$, precondition, update, and goal checks) fed by the non-modular $\mathsf{AC}^0$ circuit for $t_i$, contradicting $\mathrm{PARITY}_n \notin \mathsf{AC}^0$ (using $O(n^2)$-size balanced XOR-tree preconditions in $\mathcal{S}_{\mathcal{B}}$). Zero reliance on non-modular transitivity.
- Scope is accurate and honest: Theorem 18 / Corollary 19 for arbitrary non-modular $\mathsf{P}$ is cleanly left open via the IPPP reduction.

### Minor Non-Blocking Editorial Nits
1. `PROOF.md:69–70`: defines $T := \sum_{s=0}^{L_0} |\mathbf{O}'_f|^s \le n^C$ and then writes *"Write $T = \lfloor n^C \rfloor$"*; phrasing this directly as setting the $f$-independent upper bound $T := n^C$ (already an integer) makes $f$-independence of $r = \lceil 2\log_2 T \rceil + 1$ transparent.
2. `PROOF.md:120`: Hoeffding bound uses upper-bound widths $b_u \ge |N_{u,1} - N_{u,0}|$ (valid even when every $N_{u,0} = N_{u,1}$, where the deviation event has probability $0$).
3. `PROOF.md:142–147`: Corollary B's direct $\mathcal{S}_{\mathcal{LIC}}$ partial-state $\mathsf{AC}^0$ simulation leaves the 1-line depth-2 checks $A(s_{t-1}, post(o)) = P(s_{t-1}, post(o))$, $A(s_{t-1}, post(o)) \not\models \bot$, and $s_{t-1} \not\models \bot$ implicit (all trivially constant-depth and independently verified below).

---

## 3. Verifier Execution & Independent Clean-Room Checks

### Repository `verify.py` Execution
Command: `.venv/bin/python -B -W error -u targets/nebel-jair735-nonmodular-compilation/verify.py` (exit code `0`, `0` `__pycache__`):
```text
AST_SELF_AUDIT=PASS nodes=3370 imports=['ast', 'sys'] | SC_BLOCK_DOMAIN_OK funcs=5 pairs_checked=320 atoms=13 idempotent=True | SBI_IDENTITY_OK plans=4 checks=360 exact_match=True | MARTINGALE_AND_POOL_OK mean_sum=88/176 distinct_ystar=50 minimax_agree=4/16 consts=OK | ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Clean-Room Script (`/tmp/cleanroom_nebel_audit3.py`, deleted after run)
Independently audited `verify.py` AST, tested Nebel §2.1 $R(S, o)/Res(\mathbf{I}, \Delta)$ semantics vs `PROOF.md` Step 3 across 2,118 randomized/forced adversarial $\mathcal{S}_{\mathcal{BI}}$ cases (including atoms in $\Sigma'_0 \setminus \Sigma'_f$ and $\Sigma'_f \setminus \Sigma'_0$, empty plans, $\bot$ literals, overwrites, inconsistent $t_g$ and $f_g \cup t_g$), checked $\mathcal{S}_{\mathcal{C}}$ block domain for $k = 3, w = 2$ (1,536 pairs, idempotence), verified the Corollary B $\mathcal{S}_{\mathcal{LIC}}$ partial-state $\mathsf{AC}^0$ gate formulas directly against exact Nebel §2.1 model-theoretic $A(S, post), P(S, post), R(S, o)$ across 500 random partial states/operators, checked Step 4 entropy/Pinsker/heavy-light bounds numerically, and computed concrete asymptotic thresholds for $(a, K, L_0) \in \{(1, 1, 2), (2, 2, 3)\}$:

```text
EXT_AST_OK imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] unops=['Not'] opens=[31]
CLEANROOM_SBI_OK x_valid=118 claim_checks=118 mismatches=0
CLEANROOM_SC_K3W2_OK checks=1536 idempotent=True
CLEANROOM_SLIC_AC0_OK checks=500 exact_match=True
THRESH_OK a=1 K=1 L0=2 k=3276800 w=87 r=900 kl=1.90e-04 log_ub=-5013657159105788768157696.0
THRESH_OK a=2 K=2 L0=3 k=13107200 w=119 r=2933 kl=1.55e-04 log_ub=-21533493531715631363521430490710016.0
CLEANROOM_SBI_FORCED_OK checks=2000 mismatches=0
CLEANROOM_ENTROPY_PINSKER_OK N_prev=214 j_star=2 tv=0.00467 pinsker=0.00467 heavy=0.00000
```

**Overall Verdict:** **`PASS`** — proof of Theorem A and Corollary B is mathematically airtight, faithfully matches Nebel (*JAIR* 2000) definitions verbatim, cleanly states the remaining non-modular $\mathsf{P}$ / IPPP boundary, and passes all finite and clean-room checks with zero discrepancies.

---

## 4. Pass-2 Blind Delta Sign-Off (`audit-3`, 2026-12-27)

- **Pass-2 Verdict:** **`PASS`** (strictly blind to `notes/`; inspected ONLY updated `TARGET.md`, `PROOF.md`, and `verify.py`).
- **Delta 1 ($\Sigma^\pm$ vs $\widehat{\Sigma} = \Sigma^\pm \cup \{\top, \bot\}$ entailment):** Verified exact in `PROOF.md` §1 and §2 Step 3: for consistent $S \subseteq \widehat{\Sigma}$, $S \models G \iff G \text{ consistent} \land (G \setminus \{\top\}) \subseteq S \cap \Sigma^\pm$, preserving $|(\Sigma'_0)^\pm| = 2m$ and the $2^{4m}$ pool bound for $(D_0, S_0) \subseteq ((\Sigma'_0)^\pm)^2$ while cleanly handling $\top, \bot \in \widehat{\Sigma'_0}$ in $f_i, f_g, t_i, t_g$ and operator effects.
- **Delta 2 (Corollary B $\mathcal{S}_{\mathcal{LIC}}$ $\mathsf{AC}^0$ partial-state simulation):** Verified exact against Nebel (2000, pp. 275–276, 285): static handling of inconsistent conditions ($\bot \in c$ or $\{a, \neg a\} \subseteq c$), grouping $A_t = P_t$ by effect head literal $e \in \widehat{\Sigma'}$ (correctly accepting $\{a \Rightarrow b, \top \Rightarrow b\}$ and rejecting split complementary $\{a \Rightarrow b, \neg a \Rightarrow b\}$ on empty partial states), keeping $\top$ heads in the $A_t = P_t$ equality check while omitting $\top$ from the $(\Sigma')^\pm$ state update, and checking initial-state consistency, precondition applicability, active-effect consistency, and goal entailment in constant depth. Independently verified $36$ additional $\top$-head / split-rule partial-state checks (`PASS2_DELTA_CLEANROOM_OK top_head_checks=36`). (Note: in `verify.py` line 341, `step_model_theoretic` explicitly scopes its test rules to `Sigma_pm U {BOT_LIT}`, so all 7 test rule sets match `step_ac0_indicator` across all $27$ partial states = $189$ checks.)
- **Delta 3 (Exact Table 1 `144 = 81 + 63` partition & `12` open non-modular $\mathsf{P}$ pairs):** Independently recounted all $12 \times 12 = 144$ ordered pairs of Nebel's Table 1 (p. 291): $81$ positive (`<=^c`: $48 + 24 + 4 + 2 + 2 + 1$) and $63$ negative (`not <=^c`), disjointly decomposing under non-modular $\mathsf{P}$ into $36$ Corollary 12 pairs (unconditional via Theorem A, already covering the $4$ pairs $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$) $+$ $15$ additional Corollary 15 pairs ($\mathcal{S}_{\mathcal{BI}}$: $10$; $\mathcal{S}_{\mathcal{BIC}} \to$ $5$ $\mathcal{C}$-formalisms, conditional on $\Sigma_3^p \neq \Pi_3^p$) $+$ exactly **$12$** remaining open pairs ($\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}] \cup [\mathcal{S}_{\mathcal{LIC}}]$: $8$; $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$: $4$), all $12$ proved for non-modular $\mathsf{AC}^0$ by Corollary B. Also note all 3 Pass-1 minor editorial nits ($f$-independent $T := n^C$, degenerate $N_{u,0}=N_{u,1}$ note, explicit $\mathcal{S}_{\mathcal{LIC}}$ $\mathsf{AC}^0$ gate formulas) were cleanly resolved.
- **Updated `verify.py` execution:** `.venv/bin/python -B -W error -u targets/nebel-jair735-nonmodular-compilation/verify.py` exited `0` (`0` `__pycache__`), external AST audit confirmed `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `unops=['Not']`, zero floats/complexes, with verbatim stdout matching `TARGET.md` character-for-character:
  ```text
  AST_SELF_AUDIT=PASS nodes=4766 imports=['ast', 'sys'] | SC_BLOCK_DOMAIN_OK funcs=5 pairs_checked=320 atoms=13 idempotent=True | SBI_IDENTITY_OK plans=4 checks=648 top_bot=True exact_match=True | SLIC_AC0_OK checks=189 contra_cond=True multi_rule=True exact_match=True | MARTINGALE_AND_POOL_OK mean_sum=88/176 distinct_ystar=50 minimax_agree=4/16 consts=OK | ALL_CHECKS_PASSED
  ```
