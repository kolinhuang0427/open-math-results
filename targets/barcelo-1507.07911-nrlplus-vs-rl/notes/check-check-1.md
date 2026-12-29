# Gate 1 Verification Report (`check-1`): `barcelo-1507.07911-nrlplus-vs-rl`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (48 lines).
- `PROOF.md`: present (195 lines).
- `verify.py`: present (548 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1507.07911*`, `INDEX.md`, `RESULTS.md`): only the distinct sibling `barcelo-1507.07911-wl-bip-even` (`WL` bipartiteness / `C2`).

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1507.07911/pathsjournalrevised.tex`)
- `pathsjournalrevised.tex` L1783–1910 (`REM`): grammar `\varepsilon \mid a \mid e \cup e \mid e \cdot e \mid e^+ \mid e[c] \mid \downarrow\!\bar{r}.e`, conditions `r_i^= \mid c \land c \mid \neg c` (no reverse edges `a^-`, no `r_i = r_j`, `\bot \notin \mathbb{D}` makes `r_i^=` false when `\lambda_i = \bot`). Matches `PROOF.md` verbatim.
- `pathsjournalrevised.tex` L1961–2025 (`RL`): grammar and semantics over `V`, `\mathrm{Paths}(G)`, and `D_\bot^k` (`D = \{\kappa(v) : v \in V\}`). Matches `PROOF.md` verbatim.
- `pathsjournalrevised.tex` L3930–3950 (`NREM`, `NRL^+`): `\langle e \rangle` nesting operator and existential-positive `NRL^+`. Matches `PROOF.md` verbatim.
- `pathsjournalrevised.tex` L4169 (`\section{Conclusions and Future Work}`): verbatim open question (*"Secondly, we do not know whether `NRL^+` is strictly more expressive than `RL`."*). Matches `TARGET.md` verbatim.

## Proof Audit Line-by-Line
- **Step 1 (`\Phi_{\mathrm{even}}` and `(G_0, G_1)`):**
  - `e_{\mathrm{even\text{-}st}}` uses no registers, matches `\rho_{\mathrm{full}}` from `v_0` to `v_N` iff `b_0 \cdots b_{N-1}` has an even number of `1`s and `b_N = 0`.
  - With `r \ge 2` (`r - 1 \ge 1`), `w_0 = B_0^r B_1^{2r} 0` (`2r` ones, even) and `w_1 = B_0^{r-1} B_1^{2r+1} 0` (`2r+1` ones, odd) both have length `N + 1 = 3rP + 1`, `b_0(0) = b_1(0) = 0`, `b_0(N) = b_1(N) = 0`, and injective `\kappa`. Hence `G_0 \models \Phi_{\mathrm{even}}`, `G_1 \not\models \Phi_{\mathrm{even}}`. Exact.
- **Step 2 (Thompson `\varepsilon`-NRA & Lemma 1 Boolean-matrix abstraction):**
  - All 7 Thompson clauses exact (incl. `e_1[c]` and `\downarrow\!\bar{r}.e_1`, plus `e^* = \varepsilon \cup e^+`).
  - Finite state space `S_e = Q_e \times (\{\bot, \star, \mathrm{cur}\} \cup \{1, \dots, 2k\})^k` has size independent of `w` and `U`.
  - On any simple spine path in a graph database (injective `\kappa`), values `\kappa(v_j), \dots, \kappa(v_l)` are pairwise distinct; single-node transitions (`\varepsilon, [c], \downarrow\!\bar{r}`), edge steps (`\mathrm{cur} \mapsto \star`), and endpoint matching against `U \cup \{\bot\}` are all exact.
  - Ultimate periodicity of `M_e = \mathrm{Step}_a \cdot E_{\mathrm{FRESH}}` (`t_e \ge 0, p_e \ge 1`) holds by finiteness of `2^{|S_e|^2}`. Exact.
- **Step 3 (Parameters & `q`-round `RL` EF-game):**
  - `P = \mathrm{lcm}(\{1\} \cup \{p_e\}) \ge 1`, `T_{\mathrm{base}} = P(\lfloor t_{\max}/P \rfloor + 1)` gives `P \mid T_{\mathrm{base}}`, `T_{\mathrm{base}} \ge P`, `T_{\mathrm{base}} \ge t_{\max} + 1`. `B = 2(\max(2, k) + 1) \ge 6`, `T_i = B^{q-i} T_{\mathrm{base}}`, `r = 2 T_0 / P \ge 2`.
  - Base case `(I_0)` holds (`rP = 2T_0`, `(r-1)P = 2T_0 - P \ge T_0`, `2rP = 4T_0`, `(2r+1)P = 4T_0 + P`).
  - Consequence of (1)–(2): `b_0(j) = b_1(f(j))` for all `j \in A_0` (`j < rP` vs `f(j) < (r-1)P` both `0`; `rP \le j < N` vs `(r-1)P \le f(j) < N` both `\mathbf{1}[P \mid j]`; `j = N` both `0`). Exact.
  - Inductive step `(I_i) \implies (I_{i+1})`: new variable adds `s \le \max(2, k)` spine indices; in Case 2, `t + 1 \le B/2` implies at least one long sub-gap `h^*` (`g_{h^*} \ge T_{i+1}`); setting `g'_h = g_h` (short) or `T_{i+1} + (g_h \bmod P) < 2T_{i+1}` (long) for `h \neq h^*` yields `\sum_{h \neq h^*} g'_h < 2t T_{i+1} \le (B-2) T_{i+1} = T_i - 2T_{i+1} \le D' - 2T_{i+1}`, so `g'_{h^*} > 2T_{i+1} > T_{i+1}` and `g'_{h^*} \equiv g_{h^*} \pmod P`. Symmetric for Spoiler moving in `G_1`. Exact.
  - Atomic preservation under `(I_i)`: checked `x=y, \pi=\pi'` (unique paths), `\nu=\nu', \nu=\bar{\bot}, (x,\pi,y)`, and `e(\pi, \nu_1, \nu_2)` for all path types (length `0`, bit leaf edge, `s`/`t` edge, spine path including `p_{s+1} - p_s = 1` where `M_e^0 = I`, spine+leaf edge, spine+`u_t`). Note `sp(\kappa(t_c)) = c \in A_0`, so strictly intermediate spine nodes `c \in (p_s, p_{s+1})` always have `\alpha(v_c) = \mathrm{FRESH}`. Exact.
- Note on statement: `PROOF.md` Remark L17 accurately observes `RL \not\subseteq NRL^+` trivially via `\neg \exists x\,(x = x)`, so `NRL^+ \not\subseteq RL` proves incomparability and `RL \subsetneq NRL`. No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_barcelo15.py` (written before reading `verify.py`; zero floats, bitmask Boolean matrices).
Command: `.venv/bin/python -B -W error -u .../scratch/check_barcelo15.py` — **exit 0**:
- `PASS Lemma 1 exact chain simulation: tests=(9, 4, 4, 81), periods=((1, 1), (2, 1), (1, 2), (2, 1))` (4 nontrivial REMs with `k = 1, 2`, incl. `(a \cdot a)^+` period `2`, verifying exact equivalence over all register pairs in `(U \cup \{\bot\})^k`).
- `PASS G0/G1 parity separation`.
- `PASS EF-game invariant (I_i)->(I_{i+1}) across 75 random q=3,k=2 plays for P in {1,2,3}` (both sides `G_0, G_1`, exact bit agreement `b_0(j) = b_1(f(j))`, gap congruence mod `P`).

## Finder `verify.py` Audit & Run
- AST check: `lines=548 imports=['ast', 'builtins', 'itertools', 'math', 'random', 'from collections'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/barcelo-1507.07911-nrlplus-vs-rl/verify.py` — **exit 0**:
  - `Phi_even separation verified: r in {1,2,3}, P in {1,2,3}`
  - `Lemma 1 exact simulation verified on 6 nontrivial REMs (t_max=2, p_lcm=6)`
  - `EF-game invariant (I_i) verified across 200 adversarial plays (q=2, k=2)`

## Non-Blocking Nits
1. `PROOF.md` L171 references `\mathrm{Step}_{c_b}` and `\mathrm{Step}_t` without explicitly writing out the 1-line generalization of `\mathrm{Step}_a` (`a \mapsto \sigma \in \Sigma`); completely obvious and exact.

## Residuals
- Gate 2 novelty check pending with `@watch-2` (check *LMCS* 11(4:1):1–39 (2015) VoR and later citations by Barceló, Fontaine, Lin, Libkin, Martens, Vrgoč, Figueira, Reutter).
