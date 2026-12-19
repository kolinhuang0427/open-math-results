# Blind Adversarial Audit (`audit-2`) — `hhr-1203.0411-plurality-partition`

**Verdict: `PASS`** (Round 1)

- **Auditor:** `audit-2` (blind audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/1203.0411.src` [`main-nc.tex`]; did not read author scratch/attack/scout notes)
- **Date (UTC):** `2026-12-19`
- **Verification Runs:**
  - Author's `verify.py`: `.venv/bin/python -B -W error -u targets/hhr-1203.0411-plurality-partition/verify.py` → exit `0`, `PASS` (Suite 1 degenerate/preprocessing, Suite 2 Lemma 1 on 512/512 subsets + 4/4 materialized-ballot matches, Suite 3 40/40 exhaustive minimax across 111,648 leaves, Suite 4 118 non-degenerate + 2 degenerate plays across 10,136 plays, Suite 5 AST clean). Independent AST check confirmed `floats=[]`, `divs=[]`, `calls=[]`.
  - Independent zero-float adversarial audit script (`/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_hhr12.py`, written directly from `PROOF.md` §2–§4) → exit `0`, `1,036` brutal multi-cheat & exhaustive chair-strategy plays passed (including `m=0`, `n=0`, `K_c=1`, simultaneous `c`/`w`/`b_L`/`b_R`/multi-`y_0`/`x_i^\pm` spam, and exhaustive $2^{m'+n'}$ chair strategies on NO instances).

---

## 1. Statement & Model Fidelity (`CHARTER.md` L15)

- **Verbatim match:** Checked directly against `main-nc.tex` L2774–2789 (`arXiv:1203.0411v2`, 16 Jun 2016). `TARGET.md` L26–28 and `PROOF.md` L7–9 quote the Section 5 Conjecture and Theorem `thm:plurality-partitioning` verbatim.
- **Exact model match (`main-nc.tex` L344–401, L1098–1396, L1496–1532):**
  - Explicit (unary) voter list $(v, p)$ with strict total preference orders $p$ over $C$ (L1098–1107).
  - Nonunique-winner plurality and ties-promote (`TP`) two-round rule $F = W_{\mathrm{plurality}}(C, V_L) \cup W_{\mathrm{plurality}}(C, V_R)$, $W = W_{\mathrm{plurality}}(F, V')$ (L1113–1162, L1338–1343, L1387–1396); both initial subelections are nonempty so $W_L, W_R, F \neq \emptyset$.
  - Alternating-quantifier online game $\exists s_0 \in \{L, R\}\, \forall p_1\, \exists s_1 \cdots \forall p_k\, \exists s_k$ (L1228–1280, L1387–1396) with constructive goal $W \cap \{a : a \ge_\sigma d\} \neq \emptyset$ ($c \in W$ for $\sigma$ putting $c$ uniquely first, $d = c$) and destructive goal $W \cap \{a : d \ge_\sigma a\} = \emptyset$ ($w \notin W$ for $\sigma$ putting $w$ uniquely last, $d = w$).
  - `PSPACE` upper bound citation `thm:general-pspace-upper-bound` matches `main-nc.tex` L1496–1532.
- **Scope (`CHARTER.md` L15):** Complete resolution of the conjecture for **both** $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ and $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ via deterministic polynomial-time many-one reductions from $\Sigma_2\text{-3DNF-SAT}$ proving $\Sigma_2^p$-hardness (refuting $\mathrm{coNP}$ membership unless $\Sigma_2^p = \mathrm{coNP} = \mathrm{NP} = \mathrm{PH}$, and refuting $\Pi_2^p$ membership unless $\Sigma_2^p = \Pi_2^p$).

---

## 2. Step-by-Step Adversarial Check

1. **Preprocessing & Degenerate Cases (§3.1):** Deduplication and contradictory-term deletion preserve $\theta$. $q = 0$ (`I_NO`: $s_L(w), s_R(w) \ge 4 > 1 \ge s_L(c), s_R(c)$) and empty surviving term (`I_YES`: $s_L(c), s_R(c) \ge 4 > 1 \ge s_L(w), s_R(w)$) handle all degenerate instances including $m=0$ or $n=0$. Padding $m' = \max(m, 1) \ge 1$, $n' = \max(n, m' + 4) \ge 5$ preserves $\Phi$ and enforces $n' - m' + 1 \ge 5$.
2. **Lemma 1 (3-DNF Inclusion-Exclusion, §3.3):** Verified exact sign and empty-set term $\mathrm{const}_r = 2M \cdot \mathbf{1}[N_r = \emptyset]$ (including edge cases $P_r = \emptyset$ and $N_r = \emptyset$), vote cap $\le 14qM$, and exact identity $\Delta_{\mathrm{DNF}}(F) = 2M \sum_{r=1}^q I_r(F) - \gamma$ for all $F \supseteq \{c, w\}$.
3. **Past Voter Construction (§3.4):** Verified $K_c \in \{0, 1\}$, $0 \le K_w \le 2qM$, $K_w - K_c = \beta + \gamma$, strict positivity of $T - K_c, T + 1 - K_w, d_L(z), d_R(z), d_R'(z)$, nonnegativity and exact balance of $(c_L, w_L, c_R, w_R)$, exact realization of $(s_L^0, s_R^0)$, and even-parity lower bound $h(z) \ge T - 7qM - 1$ for all $z \in X$.
4. **Lemma 2 (Finalist Dominance):** Verified $|X \setminus F| \ge 2n' - k = n' - m' + 1 \ge 5$, every vote group upper bound on $\mathrm{score}_F(z)$ for $z \in F \setminus \{c, w\}$ (including the $+1$ fall-through from $x_i^+ > x_i^- > c > w$ to $x_i^-$ and $+ (m' + 2n')$ parity-absorber fall-through to $b_L$), lower bounds $\ge 7T - 37qM - 5$ ($w \in F$) and $\ge 14T - 72qM - 10$ ($w \notin F$), and strict positive margin $5T - 51qM - 2m' - 3n' - 5 > 0$.
5. **Lemma 3 (Soundness):** Checked that $\mathcal{S}(y^*)$'s four $y_j$-states are pairwise disjoint and exhaustive while $\mathrm{bumped}_L = \mathrm{False}$. Verified Invariant 1 ($M_R = T + 1, c \in F, M_L \ge T$), Case 1 ($\mathrm{bumped}_L = \mathrm{True} \implies b_L \notin F \implies \mathrm{score}_F(c) - \mathrm{score}_F(w) \ge T - 1 - (m' + n') > 0 \implies W = \{c\}$), and Case 2 ($\mathrm{bumped}_L = \mathrm{False} \implies \{c, w, b_L, b_R\} \subseteq F$, $n_w = 0$, $n_c \le K_c$, exact counting identity $(\star)$ verified from first principles, exhaustive accounting of all voters in $V'$, Subcase 2a $\ge \beta + 1$ winning both CCPV and DCPV, and Subcase 2b forcing exact assignment encoding and $I_{r^*}(F) = 1 \implies \ge 2M - 1 > 0$).
6. **Lemma 4 (Completeness):** Verified quantifier validity (Phase-2 adversary chooses $\hat{x}$ only after observing $s_0, \dots, s_{m'-1}$ defining $\hat{y}$), exact $M_L = T$, $M_R = T + 1$ for every chair strategy $s_0, \dots, s_k \in \{L, R\}$, exact finalist set $F$, exact $+1 - 1 = 0$ cancellation of $Y$-penalty vs Phase-1 votes when $\hat{y}_j = 0$, and exact $\mathrm{score}_F(c) - \mathrm{score}_F(w) = \beta$ (`W = {w}` for CCPV, `W = {c, w}` for DCPV).
7. **Lemma 5 (Polynomial Time & Unary Size):** Verified the exact sum $|V_{<u}| = (6 + 2m' + 4n')T + 3 - K_c - K_w - 2m' - 2n' \le 2|C|T = O((m+n)^2(q+m+n))$ and explicit unary bit-length polynomial in $|\Phi|$.

---

## 3. Summary Audit Verdict

Zero mathematical gaps, zero false inequalities, zero edge-case failures, and exact zero-float verification. **`PASS`** — ready for Gate 3 final novelty check.
