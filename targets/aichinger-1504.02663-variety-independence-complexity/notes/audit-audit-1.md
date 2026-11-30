# Independent Adversarial Gate 3 Audit — `aichinger-1504.02663-variety-independence-complexity`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/aichinger-1504.02663-variety-independence-complexity/`
- **Primary Source Checked:** Erhard Aichinger and Peter Mayr, *"Independence of algebras with edge term"*, `arXiv:1504.02663` (*Internat. J. Algebra Comput.* **25**(7):1145–1157, 2015, `DOI:10.1142/S0218196715500344`), direct decompression of `tools/.arxiv_cache/eprint/1504.02663.src` (`dp13.tex`, Section 7 `\section{Algorithms}`, `L954–986`).
- **Verdict:** **PASS** (Zero mathematical defects across Proposition 1, Lemma 1, Theorem 1, Tree-Extraction Claim, and exact verification suites; honest framing of Section 7's implicit `EXPTIME` vs. `P` complexity gap; minor non-blocking `TARGET.md` editorial/status cleanup noted below for publication).

---

## 1. Primary-Source Fidelity, Framing Honesty & Prior-Art Audit (PASS)

1. **Direct Check of `dp13.tex` (`L954–986`):**
   - Verified directly from `gzip -dc tools/.arxiv_cache/eprint/1504.02663.src` that Section 7 (`\section{Algorithms}`, `L954–986`) proves general finite-algebra variety independence lies in `EXPTIME` via `(e_1, f_2) \in \langle (e_1, f_1), (e_2, f_2) \rangle \le \mathbf{A}^{A^2} \times \mathbf{B}^{B^2}` (`L960–966`), and proves `P` membership under a $k$-edge term (`Theorem 7.1` / `thm:algedge`, `L971–986`), without stating a formal `\begin{openproblem}`.
   - `PROOF.md` (`L4, L6, L12–17`) frames this with complete honesty: it explicitly states that `dp13.tex` has no formal `\begin{openproblem}` and positions Theorem 1 as closing the open `EXPTIME` vs. `P` complexity gap for arbitrary finite algebras of fixed finite type.
2. **Prior-Art Check (`notes/scout-5-prior-art.md` & `notes/novelty-gate2-watch-1.md`):**
   - Confirmed across 1995–Nov 2026 computational universal algebra literature (`Bergman–Juedes–Slutzki 1999`, `Bergman–Slutzki 2000/2002`, `Kozik 2008`, `Freese–Valeriote 2009`, `Willard 2010`, `Horowitz 2011/2013`, `Mayr 2023`, and all citers of `1504.02663`) that `EXPTIME`-completeness of two-algebra variety independence was genuinely open and is not subsumed by `Gen-Clo`, `SMP`, or single-algebra `CPB_0` Mal'cev reductions.
3. **Minor Non-Blocking `TARGET.md` Editorial/Status Cleanup (for Publication):**
   - `TARGET.md` `L3, L12, L17` say `"Section 4"` instead of **`"Section 7"`** (and `L19` writes `\pi_i` instead of `e_i, f_i`), whereas `PROOF.md` already uses exact `Section 7` and `e_i, f_i`. Also `TARGET.md` `L4` still reads `status: screened` (`owner: scout-10`) and should be updated on publication.

---

## 2. Line-by-Line Mathematical Audit (ALL AIRTIGHT — ZERO MATHEMATICAL DEFECTS)

1. **Proposition 1 (`EXPTIME` Membership, `PROOF.md` `L19–22`):**
   - $|A^{A^2} \times B^{B^2}| = |A|^{|A|^2} |B|^{|B|^2} = 2^{O(|A|^2 \log |A| + |B|^2 \log |B|)}$; for any fixed finite signature $\mathcal{F}$ of max arity $r$, BFS closure runs in $O(N^r \cdot \mathrm{poly}(|A|+|B|)) = 2^{\mathrm{poly}(|A|+|B|)}$ deterministic time (valid even for degenerate $|A| = 1$ or $|B| = 1$).
2. **Lemma 1 (`ASPACE(p(n)) <=_L k-DBTA-INT` over $\Sigma_{\mathrm{tree}} = \{c_0, c_1, \sigma\}$, `PROOF.md` `L32–55`):**
   - Disjoint structural patterns (`L_0, L_1`, `marker = \sigma(c_0, c_0)`, `bit_0 = \sigma(c_0, c_1)`, `bit_1 = \sigma(c_1, c_0)`, `cfg_0 = \sigma(c_1, c_1)`, right-comb `cfg_p = \sigma(bit_{u_p}, cfg_{p-1})` for $p = 1 \dots N$, `pair_halt`, `pair_\exists`, `pair_\forall`, `comp`, `comp_init`) guarantee unambiguous bottom-up parsing of every tree $\tau \in \bigcap_{j=0}^m L(T_j)$.
   - Verified $T_0$ (`L46–48`, size $O(N)$ for fixed ATM $M$ since $|\Lambda|, |Q_M| = O(1)$): tracks `cfg` position, current $b$-bit cell block, `is_init`, head state $q(C) \in Q_M$ (rejecting $q_{\mathrm{rej}}$ and mismatching $h$/`pair_*`), and accepts only `comp_init`. Checked two subtle edge cases: (i) valid $\Lambda$ cell symbols and unique head at every non-root node follow both from tracking valid blocks/unique head in $T_0$ and automatically by top-down induction from the valid root $C_{\mathrm{init}}(w)$ under deterministic cell transitions $T_1, \dots, T_m$; (ii) if $C_{\mathrm{init}}(w)$ could reappear at a non-root node, either allowing `{comp, comp_init}` in `pair_\exists`/`pair_\forall` OR taking a minimal-height accepting computation tree (which never revisits $C_{\mathrm{init}}(w)$) ensures exact equivalence.
   - Verified $T_j$ ($j \in \{1, \dots, m\}$, `L49–53`, size $O(N |\Lambda|^3)$): extracts 3-cell window $(C[j-1], C[j], C[j+1])$ (with fixed tape boundaries at $j = 1, m$), $\mu$, and $h$ while climbing `cfg_0 -> ... -> cfg_N`, stores $(C_L[j], C_R[j])$ on `pair_*`, and verifies local $\delta_\mu$ / $(\delta_0, \delta_1)$ transition consistency at $\sigma(\mathrm{cfg}_N, \mathrm{pair}_*)$. Total size $O(m \cdot N |\Lambda|^3) = O(p(n)^2)$ constructible in $O(\log p(n))$ workspace.
3. **Theorem 1 (`k-DBTA-INT <=_L VarietyIndependence` over $\mathcal{F} = \{\mathrm{init}_0, \mathrm{init}_1, \sigma, \mathrm{check}\}$, fixed $|B| = 2$, `PROOF.md` `L61–107`):**
   - **Completeness ($\Leftarrow$, `L77–86`):** Given $\tau \in \bigcap_{i=1}^k L(T_i)$, $t(x,y) := \mathrm{check}(\tilde{\tau}(x,y), x)$ evaluates on $\mathbf{B}$ to $\mathrm{check}^{\mathbf{B}}(b_2, b_1) = b_2$ (by induction $\tilde{\tau}^{\mathbf{B}}(b_1, b_2) = b_2$), and on $\mathbf{A}$ to $\bot = a_1$ when $a_1 = \bot$, and to $\mathrm{check}^{\mathbf{A}}(\mathrm{eval}_{T_i}(\tau), a_1) = a_1$ when $a_1 \in C_i$ (independently of $a_2 \in A$).
   - **Soundness ($\Rightarrow$) & Tree-Extraction Claim (`L88–107`):** Audited every inductive case on arbitrary binary $\mathcal{F}$-subterms $r(x, y)$ (including nested `check`, `y` inside `init_d`, constant/projection subterms, `q_{i,0} = q_{i,1}`, and `F_i = \emptyset`):
     - Component invariant $r^{\mathbf{A}}(x_i, x_{i'}) \in C_i \cup C_{i'} \cup \{\bot\}$ holds by closure of all 4 operations.
     - If $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ for all $i \in \{1, \dots, k\}$ (with $i' \neq i$ via $k \ge 2$), $r$ cannot be $x$ ($x_i \notin Q_i$) or $y$ ($x_{i'} \in C_{i'}$ disjoint from $Q_i$). For $r = \mathrm{init}_d(u, v)$, $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ forces $u^{\mathbf{A}}(x_i, x_{i'}) \in C_i$ and hence $r^{\mathbf{A}}(x_i, x_{i'}) = q_{i,d} = \mathrm{eval}_{T_i}(c_d)$ regardless of $v$, yielding $\tau_r := c_d$. For $r = \sigma(u, v)$, both $u^{\mathbf{A}}(x_i, x_{i'}), v^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$, yielding $\tau_r := \sigma(\tau_u, \tau_v)$. For $r = \mathrm{check}(s, u)$, $s^{\mathbf{A}}(x_i, x_{i'}) \in F_i$ and $u^{\mathbf{A}}(x_i, x_{i'}) = r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$, yielding $\tau_r := \tau_u$.
     - At the root of $t(x,y)$: $t \neq x$ (since $t^{\mathbf{B}}(0,1) = 1 \neq 0$), $t \neq y$ (since $t^{\mathbf{A}}(x_1, x_2) = x_1 \neq x_2$), and $t \neq \mathrm{init}_d(\cdot), \sigma(\cdot)$ (ranges disjoint from $\{x_1, \dots, x_k\}$). Hence $t = \mathrm{check}(s, u)$, forcing $s^{\mathbf{A}}(x_i, x_{i'}) \in F_i \subseteq Q_i$ for all $i \in \{1, \dots, k\}$, so $\tau_s \in \bigcap_{i=1}^k L(T_i)$.
   - **Logspace Complexity:** $|A| = 1 + \sum_{i=1}^k (1 + |Q_i|)$, $|B| = 2$, and each entry of the 4 Cayley tables is computable in $O(\log |A|)$ space.

---

## 3. Direct & Independent Computational Verification Receipts (ALL PASS)

1. **Direct execution of `verify.py` (`379` lines):**
   - `.venv/bin/python -u targets/aichinger-1504.02663-variety-independence-complexity/verify.py` exited `0`, printed `ALL VERIFICATION SUITES PASS` (Suites 0–3: AST clean, 4 YES/NO `k-DBTA-INT` exact BFS checks, 2 adversarial anti-cheat checks + non-canonical nested Tree-Extraction check, right-comb DBTA roles + QBF WIN/LOSE exact BFS).
   - External AST audit: `lines=379, floats=[], truedivs=[], float_calls=[], rands=[], imports=['ast', 'operator', 'os']`.
2. **Direct execution of `notes/indep_check_check-3.py` (`827` lines):**
   - `.venv/bin/python -u targets/aichinger-1504.02663-variety-independence-complexity/notes/indep_check_check-3.py` exited `0`, printed `ALL INDEPENDENT CHECKS PASS` (Check 1 `k=2, 3` Helly YES/NO BFS + tree extraction, Check 2 adversarial nested terms, Check 3 full `ASPACE -> k-DBTA-INT` right-comb ATM encoder sizes `[113, 992, 992]`).
   - External AST audit: `lines=827, floats=[], truedivs=[], float_calls=[], rands=[]`.
3. **Independent Adversarial Edge-Case Tests (`audit-1`, exit `0`):**
   - Verified Theorem 1 exact BFS closure on 4 degenerate/asymmetric boundary instances: `F_1 = \emptyset` (`False`, 46 states), `|Q_i| = 1` with `q_0 = q_1` and `F_i = \{0\}` (`True`, depth 2, 23 states), asymmetric `q_0 = q_1` in $T_1$ vs. `q_0 \neq q_1` in $T_2$ (`True`, depth 3, 383 states), and leaf-only vs. non-leaf-only with `q_0 = q_1` (`False`, 254 states) — **all 4 PASS**.

**Final Gate 3 Verdict: PASS — Ready for Publication** *(updating `TARGET.md` `L3, L12, L17` "Section 4" $\to$ "Section 7" and `status: screened` $\to$ `reported` on publication).*
