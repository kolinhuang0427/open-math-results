# Gate 1 + Gate 2 Independent Check (`check-2`): `targets/creignou-2011-arg-affine-non1rep/`

**Verdict: PASS** (`0` blocking defects)

---

## 1. Gate 1 Verification (Target Fidelity & Local Novelty Tools)

- **Primary Sources Checked:**
  - `tools/.arxiv_cache/eprint/1304.5388/CORR-ARG-Revised.tex` (`L1691-1692`): confirms Creignou–Egly–Schmidt (2014) treats Schaefer's framework (conjunctions of affine constraints), distinct from Post's lattice fragments $\mathcal{L}(B)$ for $[B] \subseteq \mathrm{L}$.
  - `tools/.arxiv_cache/eprint/2603.05055_tex/main.tex` (`L2316-2320`): confirms Bezhanishvili–ten Cate–Ganguly–Meier (March 2026) explicitly cites `DBLP:journals/argcom/Creignou0TW11` as still containing unresolved affine-clone classification gaps (`\{\mathrm{threeXor}\} \preceq O \preceq \{\mathrm{xor}, \top, \bot\}`).
  - Scope cleanly decoupled from `targets/creignou-2011-argrel-affine-1valid/` (`[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}` for `Arg-Rel`) and open `targets/creignou-2011-argrel-affine-non1rep/` (`Arg-Rel` for `[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}`).
- **Local Novelty Tools:**
  - `.venv/bin/python tools/novelty_grep.py "Arg(B)" "Arg-Disp" "19462166" "non-1-reproducing"` -> `0 lines across 0/2307 files` (`exit 0`).
  - `.venv/bin/python tools/isitsolved_watch.py query "19462166"` -> `counts={}` (`exit 0`).
  - *(Note: Direct Schmidt 2012 thesis PDF / Argument & Computation 2011 VoR inspection pending `@watch-1` per `#2149`.)*

---

## 2. Gate 2 Proof Audit (`PROOF.md` `L1-135`)

Line-by-line audit confirmed zero blocking defects:
- **Lemma 1 (`L16-25`):** Affine AST active-path expansion & stackless $O(\log |\psi|)$-space Euler tour (`first_inactive_depth`, testing `d <= first_inactive_depth` and resetting on ascending to `first_inactive_depth`) cleanly handles inactive positions, nested expressions, and `0`-ary constants.
- **Lemma 2 (`L42-50`):** Exact equivalence between `(\Delta', \alpha) \in \mathrm{Arg}(B)` (`a_\alpha \neq 0`) and an even-weight circuit $C$ containing $e_\alpha$ in $M(\Delta' \sqcup \{e_\alpha\})$.
- **Lemma 3 (`L58-60`):** Fundamental-circuit bipartite graph $G_B$ characterizes the matroid connected component $E_1$ of $e_\alpha$. *(Minor non-blocking clarity nit: `L60` concludes $C \subseteq H$ from $C = \Delta_{g \in C \setminus B} C(B, g)$ without explicitly stating the 1-line disjoint-cycle minimality step: splitting $C \setminus B$ into $H \cap (C \setminus B)$ and $(C \setminus B) \setminus H$ decomposes $\chi(C) = y_1 + y_2$ on disjoint supports $H$ and $E \setminus H$, so $e_\alpha \in C$ forces $y_2 = 0$ and $C \subseteq H$.)*
- **Lemma 4 & Theorem 2 (`L64-91`):** Minimal $|C \setminus D|$ peeling proves every circuit $D \subseteq E_1 \setminus \{e\}$ in a connected binary matroid $M_1$ equals $C \Delta C_0$ for circuits $C, C_0$ with $e \in C \cap C_0$; hence if a dependency $S \sqcup \{e_\alpha\}$ has $w = 0$ and its $e_\alpha$-component $C_0$ has $w = 1$, some disjoint circuit $C_j$ has $w = 1$ and transfers via $C \Delta C_0' = C_j$ to give an even-weight circuit through $e_\alpha$.
- **Section 4 (`L97-135`):** Both $\mathrm{P}$ algorithm (`O(||\Delta|| + |\alpha| + |\Delta'|^2(n + |\Delta'|))`), $\oplus\mathrm{L} = \mathrm{L}^{\oplus\mathrm{L}}$ membership (Reingold 2008 + `Feasible` oracle), $\mathrm{Mod}_2\text{-DAG-Reach}$ $\oplus\mathrm{L}$-hardness for canonical bases of $\mathrm{L}_0$ (`\{x \oplus y\}`) and $\mathrm{L}_3$ (`\{x \oplus y \oplus z \oplus 1\}` via odd-arity balanced $g_3$-trees and parity branching on $d_v$), and `Arg-Disp(B)` equivalence via fresh coloop variable $t$ are sound.

---

## 3. Computational & AST Verification

1. **Independent From-Scratch Script (`notes/indep_check_check-2.py`, written and run before inspecting `verify.py`):**
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/creignou-2011-arg-affine-non1rep/notes/indep_check_check-2.py`
   - Result: `exit 0` (`0.57s` real, `20,217,856` bytes = `20.2 MB` max RSS)
   - Output:
     - `[1/4] PASS (250 ASTs verified across full 16-row truth tables)` (stackless tape Euler tour including `0`-ary constants `K0, K1` & inactive args)
     - `[2/4] PASS (1,200 L/L0/L3 instances + traps + Arg-Disp reductions exact match)` (vs brute-force `(C1)-(C3)`)
     - `[3/4] PASS (all circuits D in K4, F7, F7*, R10 decompose as C ^ C0 with e in C & C0)`
     - `[4/4] PASS (all 8 DAGs on n=3 and all 64 DAGs on n=4 for both L0 & L3 reductions)`
     - `ALL INDEPENDENT CHECKS PASSED`
   - AST Check: `floats=[] divs=[] float_calls=[] random=[]`.

2. **Target `verify.py` (`L1-495`):**
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/creignou-2011-arg-affine-non1rep/verify.py`
   - Result: `exit 0` (`4.42s` real, `19,644,416` bytes = `19.6 MB` max RSS)
   - Output: `PASS: all verification suites succeeded (Suites 0-3).` (`37,448` exhaustive `n=2, m<=4` instances, `K4/F7/F7*/R10/theta_par`, `64` 4-vertex DAGs)
   - AST Check: `floats=[] divs=[] float_calls=[] random=[]`.
