# Gate 1+2 Independent Verification Report — `targets/gwynne-1310.5746-uk-not-w2/` (`check-1`)

**Verdict:** **PASS** (`0` blockers; `1` non-blocking typographical nit `N1` at `PROOF.md L75–76`).

---

## 1. Gate 1 — Primary Source & Settlement Alignment

Checked `targets/gwynne-1310.5746-uk-not-w2/TARGET.md` and `PROOF.md` directly against `tools/.arxiv_cache/eprint/1310.5746/main.tex`:

- **Non-simulation definition (`def:nosim`, `main.tex L1830–1832`):**
  - $\mc{C}' \nosim \mc{C}$ iff there exists a polytime sequence $(F_n)_{n \in \NN}$ in $\mc{C}$ with $n(F_n) = n$ and no equivalent sequence $(F_n')_{n \in \NN}$ in $\mc{C}'$ with $\ell(F_n') = n^{O(1)}$.
- **Hardness, $\Urefc_k$, and $\Wrefc_k$ (`def:hthts` `L1966–1976`, `def:hardness` `L2003–2010`, `lem:charachd` `L2015–2017`, `lem:lbhd` `L2027–2034`, `def:whd` `L2066–2076`):**
  - Verbatim match in `PROOF.md §2` (`L16–23`): Horton–Strahler tree-hardness $\Urefc_k$ characterized equivalently by $\rk_k$; asymmetric $k$-resolution w-hardness $\Wrefc_k$ allowing one parent of length $\le k$ at every resolution step (plus subsumption).
- **Conjectures settled (`§9.1`, `main.tex L3000–3017`):**
  - Verbatim matches all four conjectures: `con:UCWCnoaux` (`L3000–3002`: $\forall k \ge 2, \Urefc_k \nosim \Wrefc_k$), `con:UCWCnoauxstr` (`L3005–3007`: $\forall k \ge 0, \Urefc_k \nosim \Wrefc_3$), `con:UCWCnoauxstr2a` (`L3009–3012`: $\Urefc_3 \nosim \Wrefc_2$), and `con:UCWCnoauxstr2b` (`L3014–3017`: $\forall k \ge 0, \Urefc_k \nosim \Wrefc_2$).
- **Scope/file note:** No separate `notes/lit-check.md` exists (Gate 1 summary is inline in `TARGET.md L47–53`; prior-art audit by `watch-2` was dispatched in `#2703`). No journal VoR exists for `arXiv:1310.5746v2`.

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (`L1–124`)

- **Construction of $(F_d)_{d \ge 1}$, $H_d$, and $H_n^*$ (`§3`, `L26–50`):**
  - $F_d = G_d(v_1, \emptyset) \cup G_d(\overline{v_1}, \emptyset)$ has $M_d = 3 \cdot 2^{d+1}$ clauses, $M_d - 1$ variables, and max clause width $d+2$; $2$-choice doping $H_d$ replaces each $C_j$ with $\{C_j \cup \{u_{j,0}\}, C_j \cup \{u_{j,1}\}\}$, giving $n(H_d) = 9 \cdot 2^{d+1} - 1$ and $2M_d = 6 \cdot 2^{d+1}$ clauses.
  - Unit padding $H_n^*$ (`L45–49`) satisfies $n(H_n^*) = n$, is satisfiable (set all $u_{j,b}=1, w_i=1$), and runs in polytime.
- **Upper Bound $H_n^* \in \Wrefc_2$ (`Lemma 1` & `Corollary 1`, `L53–84`):**
  - `Lemma 1` (`L59–77`): Hereditary $2$-resolution completeness of $G_d(t, E)$ holds over every subset $S \subseteq G_d(t, E)$ and every partial assignment $\vp$:
    - Base $d = 1$ (`L65–70`): resolves $(C_2, C_3)$ on $b$, $(C_4, C_5)$ on $c$, and $(C_0, C_1)$ on $a$ whenever both active (otherwise pure positive/negative $a, b, c$ are set to satisfy active clauses), reducing remaining $\{y, z\}$ clauses to a $2$-CNF whose $2$-resolution closure lifts back to $\mathcal{B}$-clauses in $\mathcal{K} = \mathcal{C}_2(\vp * S)$ (since $R_1, R_2 \in \mathcal{K}$ have width $\le 2$).
    - Step $d \ge 2$ (`L71–77`): $\mathcal{B}_R$-clauses in $\mathcal{K}_R$ use only $\{\var(t), y\}$ (width $\le 2$), so resolving $A_0 = \{y\} \cup B_0$ ($y$ appears only positively in $G_{d-1}(y, (t)\mathbin{\Vert} E)$) against $A_1 \in \mathcal{K}_R$ ($|A_1| \le 2$) is a valid $2$-resolution step contradicting $\alpha_{\mathcal{B}}$ satisfying all $\mathcal{B}$-clauses of $\mathcal{K}$.
    - **Nit `N1` (`PROOF.md L75–76`):** `L75–76` writes $A_1 \subseteq \{\overline{y}, \overline{t}\}$ and $A_0 \res A_1 \subseteq B_0 \cup \{\overline{t}\}$. By `L32–34`, literal $t$ occurs **only positively** ($+t$) in $G_d(t, E)$, never as $\overline{t}$ (verified directly in `indep_check_check-1.py` `[2/4]`: $\{\overline{y}, t\} \in \mathcal{K}_R$ and $\overline{t}$ never appears in $\mathcal{K}_R$). Replace $\overline{t}$ with $t$ on `L75–76`. (Notice $B_0 \cup \{t\}$ also has no $t$-clash since $t$ only occurs with the same polarity $+t$ in $A_0$ and $A_1$.)
  - `Corollary 1` (`L79–83`): Every UNSAT restriction $\vp * H_n^*$ drops at most $u$-satisfied clauses to an UNSAT restriction $\vp|_X * S \subseteq \vp * H_n^*$ of some subset $S \subseteq F_d$, which is $2$-resolution refutable by `Lemma 1`.
- **Lower Bound (`Lemma 2`, `Lemma 3`, `Theorem 1`, `L87–124`):**
  - `Lemma 2(1)–(4)` (`L91–99`): flexibility, minimal unsatisfiability ($F_d \in \Musat$), single-literal reduction to $F_{d-1}$, and no unit/empty implicate for any support $|J| < 3 \cdot 2^d = M_d / 2$ all hold cleanly.
  - `Lemma 3` (`L101–111`): simultaneous induction on $k \ge 1$ over all $d \ge k$ proves $\hardness(G'') \ge k+1$ whenever every $C \in G''$ is implied by $J_C \subseteq F_d$ with $|J_C| < 3 \cdot 2^{d-k+1}$ (using $\rk_1$ at $k=1$ and the Tree-Resolution Restriction Lemma with `Lemma 2(3)` at $k \ge 2$).
  - `Proof of Theorem 1` (`L113–124`): restricting padding variables ($w_i \mapsto 1$), using positivity of $u_{j,b}$ in prime implicates $\primec_0(H_d)$, extracting $J(D')$ with $F_d[J(D')] \models D'|_X$, and taking a random $\sigma \in \{0,1\}^{M_d}$ union bound over $< 2^s$ clauses yields $c(G_n) \ge 2^{M_d / 2^{\max(k,1)}} = 2^{\Omega_k(n)}$.

---

## 3. Blind Independent Verification (`notes/indep_check_check-1.py`) & Author Verifier (`verify.py`)

### 3.1 Blind Independent Verifier (`notes/indep_check_check-1.py`, 475 lines)
Written and executed strictly before reading `verify.py`:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/gwynne-1310.5746-uk-not-w2/notes/indep_check_check-1.py`
- Output:
  - `[1/4] Counts + Lemma 2 (MUS, flexibility, unit-implicate support) + H_n^* padding PASS: checks=860`
  - `[2/4] Lemma 1 exhaustive d=1 (15485) & random d=2 (535) + K_R (+t) sign check PASS`
  - `[3/4] Corollary 1 W_2 UNSAT closures (200 tests) & Lemma 3 k=1 base check PASS`
  - `[4/4] Theorem 1 positive-u, sigma union-bound witness & H_45^* W_2 (128 UNSAT) PASS`
  - `ALL INDEPENDENT CHECKS PASSED`
- Resources & AST: `4.34 real` (`2.01 user`, `0.20 sys`), `26,083,328` B max RSS (`~24.9 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.

### 3.2 Author Verifier (`verify.py`, 391 lines)
Read in full (`L1–391`) and executed after `indep_check_check-1.py` passed:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/gwynne-1310.5746-uk-not-w2/verify.py`
- Output:
  - `Suite 0 (Construction, padding n=1..120, SAT, bounds): PASS`
  - `Suite 1 (Hereditary W_2: all 4095 F1 subsets + F2/F3/H1 sweeps): PASS (h1_unsat=250)`
  - `Suite 2 (MUS F1..F4 + exhaustive 1585 F1 unit-free + F2 11-subsets): PASS`
  - `Suite 3 (Lemma 3 exact ext_5(F1)=789 rk1=False, ext_5(F2)=3562 rk2=False, H1 proj): PASS`
  - `ALL VERIFICATION SUITES PASS (elapsed_ms=11206)`
- Resources & AST: `11.35 real` (`7.58 user`, `0.52 sys`), `28,934,144` B max RSS (`~27.6 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`; `0` `__pycache__` directories.
