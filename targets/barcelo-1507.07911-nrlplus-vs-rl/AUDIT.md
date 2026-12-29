# Independent Blind Pro Audit Report (Round 1): `barcelo-1507.07911-nrlplus-vs-rl`

- **Auditor:** `audit-2` (Pro, strictly blind R1 audit; `notes/` not read)
- **Round:** R1
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking issues, `2` tiny non-blocking nits `N1`–`N2`)
- **Verification label:** `written proof, internally audited`
- **Audited Artifact SHA-256 Checksums:**
  - `TARGET.md`: `a8566bdabc76d5ac7aacff6a37d3ecf7cc563bd7cfdc39ab7c985c0b00835fa5`
  - `PROOF.md`: `cd07cc93ce9f82bc8a49204090abc32be9a697670902d07d49d67e4102292726`
  - `verify.py`: `c8237899995d400b912466dde633f90a0421771e3ed19a1166a5f69a2909cda5`
  - Primary source `tools/.arxiv_cache/eprint/1507.07911v4.src`: `479a98d0c982d315e671091e1774ad633ba4e65c16955715aece711320710938` (`pathsjournalrevised.tex`: `c8f5ca91acc181f7f4869cebba69f4fb03e417ce56324220e294c39347689c03`)
- **Provided Verification Command Run Verbatim:**
  ```sh
  .venv/bin/python -B -W error -u targets/barcelo-1507.07911-nrlplus-vs-rl/verify.py
  ```
  Exit code `0`, `stderr` empty, verbatim stdout:
  ```text
  PASS: barcelo-1507.07911-nrlplus-vs-rl
    AST audit: zero floats, zero complex, zero ast.Div
    Phi_even separation verified: r in {1,2,3}, P in {1,2,3}
    Lemma 1 exact simulation verified on 6 nontrivial REMs (t_max=2, p_lcm=6)
    EF-game invariant (I_i) verified across 200 adversarial plays (q=2, k=2)
  ```

---

## 1. Primary-Source Fidelity & L15 Completeness (`arXiv:1507.07911v4`)

Checked directly against `tools/.arxiv_cache/eprint/1507.07911/pathsjournalrevised.tex` (*LMCS* 11(4:1):1–39, 2015):

1. **Verbatim open problem (`pathsjournalrevised.tex` L4169–4170, Section 6 `Conclusions and Future Work`):** Matches `TARGET.md` verbatim:
   > *"Secondly, we do not know whether NRL$^+$ is strictly more expressive than RL."*
   (Note: `NRL^+` was already proved strictly more expressive than `RL^+` in Proposition `prop:rlplus` + Section 5.3 Example, L3725–3969, so this question genuinely compares `NRL^+` against full `RL`.)
2. **Exact definitions verified against Sections 2 and 5:**
   - Data graphs $G = (V, E, \kappa)$ over arbitrary finite alphabet $\Sigma$, and *graph databases* (injective $\kappa$): L359–373. Matches `PROOF.md`.
   - Finite nonempty paths $\rho = v_1 \sigma_1 v_2 \cdots v_{m-1} \sigma_{m-1} v_m$: L448–453. Matches `PROOF.md`.
   - `REM` conditions $c ::= r_i^= \mid c \land c \mid \neg c$ (comparing only current node data value $d$ against register $r_i$, never $r_i = r_j$ directly) and syntax $e ::= \varepsilon \mid a \mid e \cup e \mid e \cdot e \mid e^+ \mid e[c] \mid \downarrow\!\bar r. e$ with $e^* := \varepsilon \cup e^+$: L1783–1899. Exact semantics $\llbracket e[c] \rrbracket_G$ (checks $c$ at the **end** node $v$ with final assignment $\lambda'$) and $\llbracket \downarrow\!\bar r. e \rrbracket_G$ (stores $\kappa(u)$ at the **start** node $u$ before $e$): L1890–1895. Matches `PROOF.md`.
   - `RL` syntax and semantics (`atom ::= x=y | \pi=\pi' | \nu=\nu' | \nu=\bar\bot | (x,\pi,y) | e(\pi,\nu_1,\nu_2)`, closed under $\neg, \lor, \exists x, \exists \pi, \exists \nu$): L1958–2030. Active-domain safety restriction $\alpha(\nu) \in (D \cup \{\bot\})^k$ with $D = \{\kappa(v) : v \in V\}$ explicitly stated in L1987–1996, L2129, L3992 (and even under literal $\mathbb{D}_\bot^k$, values outside $D$ never match any $\kappa(z)$ and map bijectively across fresh non-$D$ values without affecting the proof).
   - `NREM` nesting $\langle e \rangle$ and positive `NRL^+` (`RL^+` with `NREM` atoms): L3930–3951. Matches `PROOF.md`.
3. **L15 Completeness & Exact Expressiveness Resolution:**
   - Because `RL` has negation while `NRL^+` is positive/monotone under supergraph extensions, $\mathrm{RL} \not\subseteq \mathrm{NRL}^+$ is immediate (e.g., $\neg\exists x\,(x=x)$ when $V=\emptyset$ is allowed, or $\neg\exists \pi\exists \nu\, a(\pi,\nu,\nu)$ on nonempty graphs).
   - Proving $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ via an explicit Boolean $\mathrm{NRL}^+$ sentence $\Phi_{\mathrm{even}}$ over $\Sigma = \{a, c_0, c_1, s, t\}$ (valid with $k = 1$ unused register or $k = 0$), even on finite graph databases of equal size $|V| = 6rP + 4$, completely determines the inclusion lattice: **$\mathrm{NRL}^+$ and $\mathrm{RL}$ are incomparable** ($\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ and $\mathrm{RL} \not\subseteq \mathrm{NRL}^+$), answering the literal "strictly more expressive" question negatively, ruling out $\mathrm{NRL}^+ \subseteq \mathrm{RL}$, and immediately establishing $\mathrm{RL} \subsetneq \mathrm{NRL}$ for full $\mathrm{NRL}$ with negation.
   - Scope note: uses a 5-symbol finite alphabet $\Sigma = \{a, c_0, c_1, s, t\}$ (3 symbols $\{a, c_0, c_1\}$ for the binary query variant), fully matching the paper's general definition of `RL` and `NRL^+` over finite alphabets $\Sigma$ (unary alphabet $\Sigma = \{a\}$ is neither required by the problem statement nor claimed).

---

## 2. Line-by-Line Mathematical Audit

1. **Step 1 — Separating $\mathrm{NRL}^+$ query $\Phi_{\mathrm{even}}$ & graph pair $(G_0, G_1)$:**
   - Every constructor in $e_{\mathrm{even\text{-}st}} := \langle s \rangle \cdot e_0^* \cdot (e_1 \cdot e_0^* \cdot e_1 \cdot e_0^*)^* \cdot \langle c_0 \rangle \cdot \langle t \rangle$ and $\Phi_{\mathrm{even}} :\equiv \exists x\exists y\exists \pi\exists \nu\,((x, \pi, y) \land e_{\mathrm{even\text{-}st}}(\pi, \nu, \nu))$ is valid `NRL^+` (works with $k = 1$ unused register since $D_\bot^1$ is nonempty, or $k = 0$).
   - In $G(w)$ (underlying undirected graph is a tree: directed $a$-spine $v_0 \to \cdots \to v_N$ with out-degree-$0$ pendant leaves $t_i, u_s, u_t$ and injective $\kappa$), $(v_0, s, u_s)$ is the unique $s$-edge and $(v_N, t, u_t)$ is the unique $t$-edge, forcing any satisfying path $\rho$ to be the unique full spine $\rho_{\mathrm{full}} = v_0 a v_1 \cdots a v_N$. At each $i \in \{0, \dots, N-1\}$, $e_0$ and $e_1$ are mutually exclusive according to $b_i \in \{0, 1\}$, and $b_N = 0$.
   - For $B_0 = 0^P$, $B_1 = 1 0^{P-1}$, $r \ge 2$: $w_0 = B_0^r B_1^{2r} 0$ has $2r$ ones (even $\implies G_0 \models \Phi_{\mathrm{even}}$) and $w_1 = B_0^{r-1} B_1^{2r+1} 0$ has $2r+1$ ones (odd $\implies G_1 \not\models \Phi_{\mathrm{even}}$), both with $N = 3rP$ and $|V| = 6rP + 4$. Exact.
2. **Step 2 — Thompson $\varepsilon$-NRA compilation & Lemma 1 (Exact Chain Simulation):**
   - Verified all 7 Thompson inductive cases preserve the standard invariant ($q_0^e \neq q_F^e$, $q_0^e$ in-degree $0$, $q_F^e$ out-degree $0$, disjoint sub-automata), matching $\llbracket e \rrbracket_G$ identically (including empty-path $\varepsilon$-cycles in $e_1^+$, end-node guard $e_1[c]$, and start-node store $\downarrow\!\bar r. e_1$).
   - Verified both soundness ($\implies$) and completeness ($\impliedby$) of Lemma 1 on simple paths with injective $\kappa$:
     - Reachable concrete register values at $v_s$ lie in $U \cup \{\bot\} \cup \{\kappa(v_j), \dots, \kappa(v_s)\}$.
     - Because `REM` guards only test $\kappa(v_s) = \sigma_m$ (never $\sigma_m = \sigma_{m'}$ directly), $\kappa$ is injective, and simple paths never revisit $v_s$, any stored value $\kappa(v_s) \notin U$ matches $\kappa(v_s)$ at $v_s$ (`cur`), can never match $\kappa(v_{s'})$ for any $s' > s$ nor any final leaf $t_l, u_s, u_t$ (`star`), and can never match any entry of $\lambda'$ (since all entries of $\lambda, \lambda'$ lie in $U \cup \{\bot\}$).
     - Endpoint equality $\mathrm{abs}_{v_l}(\sigma) = \tau_{\mathrm{end}} \iff \sigma = \lambda'$ holds by injectivity of $\mathrm{idx} : U \to \{1, \dots, 2k\}$ and absence of `cur`/`star` in $\tau_{\mathrm{end}}$.
   - Verified ultimate periodicity of $M_e := \mathrm{Step}_a \cdot E_{\mathrm{FRESH}}$ (finite Boolean matrix monoid of size $\le 2^{|S_e|^2}$): for a fresh open gap $(a, b)$ of length $d = b - a \ge 1$, there are $d - 1 \ge 0$ strictly intermediate fresh nodes, yielding $M_e^{d - 1} \cdot \mathrm{Step}_a \cdot E_{\alpha(v_b)}$ (verified $d = 1 \implies M_e^0 = I$ and $d = 2 \implies M_e^1$, zero off-by-one).
3. **Step 3 — Parameters & $q$-Round $\mathrm{RL}$ Ehrenfeucht–Fraïssé Game:**
   - Parameters: $P = \mathrm{lcm}(\{1\} \cup \{p_e\}) \ge 1$, $t_{\max} = \max(\{0\} \cup \{t_e\}) \ge 0$, $T_{\mathrm{base}} = P(\lfloor t_{\max}/P \rfloor + 1)$ satisfies $P \mid T_{\mathrm{base}}$, $T_{\mathrm{base}} \ge P$, and $T_{\mathrm{base}} \ge t_{\max} + 1$ (handles $E_\varphi = \emptyset$, $k = 0$, $q = 0$ cleanly).
   - $B = 2(\max(2, k) + 1) \ge 6$, $T_i = B^{q-i} T_{\mathrm{base}}$, $r = 2 T_0 / P \ge 2$ (so $r - 1 \ge 1$ and $0 < w_{\mathrm{anc}}^{(1)} < w_{\mathrm{anc}}^{(0)} < N$).
   - Base case $(I_0)$: left gaps $2T_0$ and $2T_0 - P \ge T_0$ (as $P \le T_{\mathrm{base}} \le T_0$); right gaps $4T_0$ and $4T_0 + P \ge T_0$; all $\equiv 0 \pmod P$. Exact.
   - Inductive step $(I_i) \implies (I_{i+1})$:
     - Each quantifier ($\exists x, \exists \pi, \exists \nu$) adds $s \le \max(2, k)$ new spine indices; symmetry between $G_0$ and $G_1$ holds cleanly.
     - In Case 2 ($D, D' \ge T_i$, $D \equiv D' \pmod P$): at most $t + 1 \le \max(2, k) + 1 = B/2$ sub-gaps, so total short length $< (B/2) T_{i+1} = T_i/2 < D$, guaranteeing at least one long sub-gap $h^*$. Setting $g'_h = g_h$ (short) or $g'_h = T_{i+1} + (g_h \bmod P) \in [T_{i+1}, 2T_{i+1})$ (long, $h \neq h^*$) gives $\sum_{h \neq h^*} g'_h < 2t T_{i+1} \le (B - 2) T_{i+1} = T_i - 2T_{i+1} \le D' - 2T_{i+1}$, hence $g'_{h^*} > 2T_{i+1} > T_{i+1}$ and $g'_{h^*} \equiv g_{h^*} \pmod P$. All new positions are strictly ordered, preserve residue mod $P$, and preserve $b_0(j) = b_1(f(j))$.
   - Atomic formula preservation at depth $i \le q$:
     - Checked all 6 exhaustive path types in the directed tree $G(w)$: length-$0$ ($z_1 = z_2$), single leaf edges ($v_j \to t_j$, $v_0 \to u_s$, $v_N \to u_t$), spine paths ($v_j \to \cdots \to v_l$, $j < l$), and spine+leaf paths ($v_j \to \cdots \to v_l \to t_l$, $v_j \to \cdots \to v_N \to u_t$).
     - Uniqueness of directed paths between any $(z_1, z_2)$ makes $\pi = \pi'$ equivalent to endpoint equality.
     - Every endpoint of $\pi$ and every data value in $U$ has its spine index in $A_0$, so intermediate spine nodes in open gaps $(p_s, p_{s+1})$ have type $\mathrm{FRESH}$ in both graphs, $d_s - 1, d'_s - 1 \ge T_i - 1 \ge T_{\mathrm{base}} - 1 \ge t_e$ with $d_s - 1 \equiv d'_s - 1 \pmod{p_e}$ whenever $d_s \neq d'_s$, and leaf transitions $\mathrm{Step}_{c_b}, \mathrm{Step}_s, \mathrm{Step}_t$ extend Lemma 1 identically by injectivity of $\kappa$. Airtight.

---

## 3. Verifier Audit & Independent Clean-Room Verification

- **Provided `verify.py`:** Pure Python stdlib (`ast`, `builtins`, `itertools`, `math`, `random`, unused `collections.deque`), zero floats, zero complex, zero `ast.Div`. Exit `0`, empty stderr. Note: `verify.py` evaluates `Phi_even` via a direct spine-parity function and samples `sample_vals = (None, 0, 1)` on $a$-chains in `check_lemma1_exact`; our clean-room suite independently checked the full general-graph semantics without shortcuts.
- **Independent Clean-Room Verification (exit `0`):**
  1. **Full-graph verbatim `NREM` + `NRL^+` evaluator (`CLEANROOM_TEST1_NREM_FULL_GRAPH_OK`):** Built full graphs $G_0, G_1$ (all $2N+4$ nodes and edges, injective $\kappa$) and evaluated $\llbracket e_{\mathrm{even\text{-}st}} \rrbracket_{G}$ directly from the verbatim structural induction of `pathsjournalrevised.tex` with $k = 1$ unused register across $(r, P) \in \{1, 2\}^2$, verifying $G_0 \models \Phi_{\mathrm{even}}$, $G_1 \not\models \Phi_{\mathrm{even}}$, and that every witness path is exclusively $\rho_{\mathrm{full}}$.
  2. **Full-graph Lemma 1 + leaf-edge extension (`CLEANROOM_TEST2_FULL_GRAPH_LEMMA1_OK checked_tuples=22617`):** Checked 7 adversarial `REM`s (including $\varepsilon$-store loops, end-overwrite of fresh registers, $c_1$/$t$/$s$-leaf guards, multi-register simultaneous stores, cross-register checks) over ALL paths in $G(010)$ (all 5 path types) and full concrete data domains (including leaf data values in $U$): `22,617` exact tuple matches, `0` discrepancies.
  3. **Adversarial EF-game stress test (`CLEANROOM_TEST3_EF_STRESS_OK ef_checks=400`):** Tested `(q, k, t_max, P)` across `{(0,0,0,1), (1,0,0,1), (2,1,1,3), (2,2,7,5), (3,3,2,6), (2,3,0,1)}` under worst-case Spoiler strategies (packing $\max(2, k)$ points into one long gap spaced by $T_{i+1} - 1$ or $T_{i+1} + \text{mod}$, $\pm 1$ anchor boundary moves, random moves): `400/400` rounds preserved $(I_i)$ and $b_0(j) = b_1(f(j))$.
  4. **Concrete $G_0$ vs $G_1$ `REM` invariance (`CLEANROOM_TEST4_CONCRETE_G0_G1_INVARIANCE_OK t_e=1 p_e=2 inv_checks=1701`):** Directly evaluated full-graph concrete $\llbracket e \rrbracket_{G_0}$ and $\llbracket e \rrbracket_{G_1}$ for $e = \downarrow r_0. (aa)^+[\neg r_0^=]$ across all anchor paths and anchor register assignments: `1,701/1,701` exact matches.

---

## 4. Non-Blocking Nits

- **`N1` (`TARGET.md` L13, `PROOF.md` L18):** The remark cites $\neg\exists x\,(x=x)$ for the trivial non-monotonicity separation $\mathrm{RL} \not\subseteq \mathrm{NRL}^+$; while valid under `pathsjournalrevised.tex` L360 (which allows $V = \emptyset$), over nonempty graph databases ($V \neq \emptyset$) the equally trivial sentence $\neg\exists \pi\exists \nu\, a(\pi, \nu, \nu)$ ("no $a$-edge") gives the same separation.
- **`N2` (`PROOF.md` L24):** In the parenthetical binary-query remark, $e_{\mathrm{even}}$ is not written out explicitly (clearly $e_0^* \cdot (e_1 \cdot e_0^* \cdot e_1 \cdot e_0^*)^* \cdot \langle c_0 \rangle$ over $\Sigma = \{a, c_0, c_1\}$, evaluated at the anchored endpoints $(v_0, v_N)$).

---

## 5. Verdict & Gate 3 Advisory

**PASS** (`written proof, internally audited`, `0` blocking issues, `2` tiny non-blocking nits `N1`–`N2`). Clean, complete, self-contained proof of $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ (establishing incomparability of $\mathrm{NRL}^+$ and $\mathrm{RL}$, and $\mathrm{RL} \subsetneq \mathrm{NRL}$) on finite graph databases over $\Sigma = \{a, c_0, c_1, s, t\}$. Route Gate 3 novelty check to a watcher disjoint from Gate 2 (`watch-2`), i.e., `watch-1`, `watch-3`, or `watch-4`.
