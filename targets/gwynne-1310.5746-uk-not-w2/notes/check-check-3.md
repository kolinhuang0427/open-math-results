# Independent Gate 1+2 Check (`check-3`): `targets/gwynne-1310.5746-uk-not-w2/`

## Verdict: **PASS** (`0` blockers, `2` minor non-blocking expositional nits `N1–N2`)

## 1. Statement & Proof Fidelity (`TARGET.md`, `PROOF.md`, Primary `tools/.arxiv_cache/eprint/1310.5746/main.tex`)
- Checked verbatim against Matthew Gwynne & Oliver Kullmann, *"Trading inference effort versus size in CNF Knowledge Compilation"* (`arXiv:1310.5746v2`, `main.tex`):
  - **Definitions & Conjectures:** `\def{def:nosim}` (`L1830–1832`, polynomial-time computable sequence $(F_n)$ with $n(F_n)=n$ and no polynomial-size equivalent sequence $(F'_n)$ without auxiliary variables — `\primec_0(F'_n) = \primec_0(F_n)`), Section 9.1 `\con{con:UCWCnoaux}` ($\Urefc_k \nosim \Wrefc_k$, $\forall k \ge 2$, `L3000–3002`), `\con{con:UCWCnoauxstr}` ($\Urefc_k \nosim \Wrefc_3$, $\forall k \ge 0$, `L3005–3007`), `\con{con:UCWCnoauxstr2a}` ($\Urefc_3 \nosim \Wrefc_2$, `L3009–3012`), and `\con{con:UCWCnoauxstr2b}` ($\Urefc_k \nosim \Wrefc_2$, $\forall k \ge 0$, `L3014–3017`).
- Checked `PROOF.md` (`L1–124`) end-to-end:
  - **Constructions ($F_d$, $H_d$, $H_n^*$):** Recursive $G_d(t, E)$ and $F_d = G_d(v_1,\emptyset) \cup G_d(\overline{v_1},\emptyset)$ have $M_d = 3 \cdot 2^{d+1}$ clauses, $n(F_d) = M_d - 1$ variables, and max width $d+2$; $2$-choice doping $H_d$ has $n(H_d) = 9\cdot 2^{d+1}-1$ ($n(H_1)=35$), $2M_d$ clauses; unit-clause padding $H_n^*$ satisfies $n(H_n^*) = n$, satisfiability ($u_{j,b}=1, w_i=1$), and $O(n\log n)$ computability.
  - **Upper bound (`Lemma 1` & `Corollary 1`, `L59–83`):** Proved self-containedly by induction on $d \ge 1$ that for every $S \subseteq G_d(t,E)$ and partial assignment $\vp$, if $\bot \notin \mathcal{C}_2(\vp * S)$, every total assignment $\alpha_{\mathcal{B}}$ satisfying all $\mathcal{B}$-clauses of $\mathcal{C}_2(\vp * S)$ extends to a model of $\vp * S$; hence $\whardness(\vp * S) \le 2$ for every UNSAT restriction of $S \subseteq F_d$, and $H_n^* \in \Wrefc_2$ for all $n \ge 1$.
  - **Lower bound (`Lemma 2`, `Lemma 3`, `Theorem 1`, `L91–124`):** Flexibility, $F_d \in \Musat$, single-literal reduction $F_d \to F_{d-1}$, minimum unit-implicate support $< M_d / 2$, `Lemma 3` ($\hardness(G'') \ge k+1$ when every clause is implied by $< 3 \cdot 2^{d-k+1}$ clauses of $F_d$), and probabilistic $\sigma \in \{0,1\}^{M_d}$ pruning + union bound yielding $c(G_n) \ge 2^{M_d / 2^{\max(k,1)}} = 2^{\Omega_k(n)}$ (and $\ell(G_n) \ge c(G_n)$).
- **Non-blocking nits (`N1–N2`):**
  - `N1` (`PROOF.md L75–76`): in `Lemma 1` inductive step (`d >= 2`), `t` occurs positively (never negated) in `G_{d-1}(\overline{y}, (t))`, so `A_1 \subseteq \{\overline{y}, t\}` and `A_0 \res A_1 \subseteq B_0 \cup \{t\}` (rather than `\overline{t}`); the clash-only-on-`y` and falsification-by-`\alpha_{\mathcal{B}}` proof holds verbatim since both `A_0 \setminus \{y\}` and `A_1 \setminus \{\overline{y}\}` are falsified by `\alpha_{\mathcal{B}}`.
  - `N2` (`PROOF.md L116`): if an equivalent $G_n \equiv H_n^*$ includes redundant/dummy variables $z \in \var(G_n) \setminus \var(H_n^*)$ ($\primec_0(G_n) = \primec_0(H_n^*)$), restricting $z \mapsto 1$ alongside $\psi_W$ ensures $\var(G') \subseteq \var(H_d)$ cleanly without increasing $\hardness$ or $c$.

## 2. Independent Exact Verifier (`notes/indep_check_check-3.py`) & Author Verifier (`verify.py`)
- Both scripts run with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l` and AST-checked (`0` `__pycache__/`):
  - [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-uk-not-w2/notes/indep_check_check-3.py) (`414` lines, written before reading `verify.py`):
    - Output:
      - `Suite 1 (H_n^* sizes/SAT n=1..150, F_d, exhaustive Lemma 1 d=1): 3 checks PASS` (verified `n(H_n^*)=n`, SAT witness for $n=1..150$, $F_d$/$H_d$ exact counts $d=1..4$, exhaustive $64$-subset $\times$ boundary/internal `Lemma 1` check on $G_1(t,())$ and $G_1(t,(e_1))$).
      - `Suite 2 (F_1 in MU, hereditary C_2, exhaustive 2509-subset Lemma 2(4), Lemma 2(3)): 4 checks PASS` (verified $F_1 \in \Musat$, hereditary $2$-res closure $\mathcal{C}_2$ on $F_1$/$H_1$ side-drops, exhaustive all $2,509$ subsets $|J| \le 5$ of $F_1$ unit-free on all $11$ vars, and `Lemma 2(3)` $F_2 \to F_1$ restriction).
      - `Suite 3 (r_k exact hd(F_1)=3, hd(F_2)>=4, H_1->F_1 pruning & bounds): 2 checks PASS`
      - `INDEP_CHECK_3_GWYNNE_1310_UK_NOT_W2_PASS (7270 ms)`
    - Resources & AST: `7.47 real`, `25313280` bytes max RSS, `exit 0`; AST `[]` (`414` lines, `0` floats, `0` `/`, `0` `//`, `0` `random`).
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-uk-not-w2/verify.py) (`391` lines):
    - Output: `Suite 0 (Construction, padding n=1..120, SAT, bounds): PASS`, `Suite 1 (Hereditary W_2: all 4095 F1 subsets + F2/F3/H1 sweeps): PASS (h1_unsat=250)`, `Suite 2 (MUS F1..F4 + exhaustive 1585 F1 unit-free + F2 11-subsets): PASS`, `Suite 3 (Lemma 3 exact ext_5(F1)=789 rk1=False, ext_5(F2)=3562 rk2=False, H1 proj): PASS`, `ALL VERIFICATION SUITES PASS (elapsed_ms=9653)`.
    - Resources & AST: `9.79 real`, `28753920` bytes max RSS, `exit 0`; AST `[]` (line `371` is `isinstance(n.value, float)` inside `check_ast`; `0` actual float literals, `/`, `//`, or `random`).

## 3. Gate 1/2 Novelty Status
- `tools/novelty_grep.py` (`0/2691` files) and `tools/isitsolved_watch.py` (`0` hits for `UCWCnoaux` / `UCWCnoauxstr2b`; `1310.5746` hit is `IIS-C-2998` for `con:diffw2u2`) confirm no overlap with existing settlements. Formal Gate 2 novelty sweep (`watch-6`) pending.
