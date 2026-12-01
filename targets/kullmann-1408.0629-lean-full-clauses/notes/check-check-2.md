# Gate 1 & Gate 2 Independent Verification — `targets/kullmann-1408.0629-lean-full-clauses/`

**Verdict:** **PASS** (Gate 1 statement fidelity + Gate 2 adversarial proof audit + independent zero-float verifier + target `verify.py` + AST audit).
**Note on Novelty / Prior-Art Status:** `notes/novelty-gate2-watch-6.md` is present; `notes/watch-3-prior-art.md` is not yet present in `notes/` as of board `#1872`. Reporting to `@coordinator` only per `#1861`/`#1867`.

## 1. Gate 1 — Primary Source & Literature Check

- **Primary source checked:** `tools/.arxiv_cache/eprint/1408.0629/main.tex` (`L2330–2375`, `L2530–2565`, `L3445–3475`, `L4080–4160`, `L4638`).
- **Statement fidelity (`TARGET.md` `L1–45`, `PROOF.md` `L1–18`):**
  - `main.tex` `L4123–4130` (`Corollary cor:maxnumfullcl`, `Question que:maxnumfullcl`, and the $k=3$ test-case remark) and `L4638` match `TARGET.md` `L17–24` verbatim.
  - Exact definitions of $\mathbb{N} = \{1, 2, \dots\}$, $\mathrm{Cls}$ (clause-sets without multiplicities), $n(F)$, $c(F)$, $\delta(F)$, $A(V)$, $\mathrm{fc}(F)$ ($\mathrm{nfc}(F)$), $\mathcal{LEAN}$, and $\mathrm{nM}(k) = k + \lfloor \log_2(k + 1 + \lfloor \log_2(k+1) \rfloor) \rfloor$ (`Theorem thm:solveN`, `L3457–3459`) match `main.tex` `L2333–2367`, `L2537–2549`, `L3457–3459`, and `L4085–4087` verbatim.

## 2. Gate 2 — Adversarial Line-by-Line Proof Audit (`PROOF.md` `L1–76`)

- **Step 1 (Bracket Lemma, `L26–39`):** For every integer $k \ge 1$, $s := \lfloor \mathrm{ld}(k+1) \rfloor \ge 1$ satisfies $2^s \le k + 1 \le 2^{s+1} - 1$ and $1 \le s \le 2^s - 1$, hence $2^s < k + 1 + s < 2^{s+2}$ and $r := \lfloor \mathrm{ld}(k + 1 + s) \rfloor \in \{s, s + 1\}$, $n := r + 1 \ge 2$. Checking both cases ($r = s$ and $r = s + 1$) rigorously gives $2^{n-1} \le \mathrm{nM}(k) = k + r \le 2^n - 2$. **PASS.**
- **Step 2 (Construction of $F_k$, `L41–44`):** $V := \{1, \dots, n\}$, $t := \mathrm{nM}(k) - 2^{n-1} \in \{0, \dots, 2^{n-1} - 2\}$. Choosing any $t$-element subset $S_k \subseteq \{\{1\} \cup C : C \in A(\{2,\dots,n\})\}$ yields $F_k := \{\{1\}\} \cup \{\{-1\} \cup C : C \in A(\{2,\dots,n\})\} \cup S_k$. **PASS.**
- **Step 3 (Invariants & Leanness, `L46–67`):**
  - Distinctness & clash-freeness: $\{1\}$ has size $1 < n$ ($n \ge 2$), while $\{-1\} \times A(\{2,\dots,n\})$ and $S_k$ have size $n$ with $-1$ vs $+1$, so all $1 + 2^{n-1} + t = n + k$ clauses are pairwise distinct and clash-free, with $\mathrm{var}(F_k) = V$, $\delta(F_k) = k$, and $\mathrm{fc}(F_k) = 2^{n-1} + t = \mathrm{nM}(k)$. **PASS.**
  - Leanness (`L60–65`): Direct self-contained 4-line proof: any non-trivial autarky $\varphi : U \to \{0,1\}$ ($\emptyset \ne U \subseteq V$) either sets $\varphi(1) = 0$ (touching and falsifying $\{1\}$) or extends to $\psi : V \to \{0,1\}$ with $\psi(1) = 1$, which falsifies $C_\psi \in \{-1\} \times A(\{2,\dots,n\}) \subseteq F_k$ touched by $U \ne \emptyset$. (Consistent with the parenthetical `lem:fullsingue` Part `6` + `exp:LEAN` Part `3` deduction at `L67`.) **PASS.**
- **Section 3 ($k = 3$ and $\mathcal{MU}$ contrast, `L71–76`):** $F_3$ explicitly has $n = 3$, $c = 6$, $\delta = 3$, $\mathrm{fc} = 5 = \mathrm{nM}(3) > 4 = \mathrm{FCM}(3)$, and is lean without being minimally unsatisfiable. **PASS.**

## 3. Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - Command: `.venv/bin/python -u targets/kullmann-1408.0629-lean-full-clauses/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED (k=1..10000 bracket, k=1..100 F_k, k=1..25 exhaustive 3^n-1 autarkies)`).
   - Verified: Step 1 bracket for $k = 1..10000$, structural invariants for $k = 1..100$, exhaustive $3^n - 1$ autarky search for $k = 1..25$ under both lexicographically first and last $S_k$, and concrete $k = 3$ unsatisfiability/redundancy check (`F_3` and `F_3[:-1]` both UNSAT).
   - AST audit: `AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
2. **Target verifier (`verify.py` `L1–182`):**
   - Command: `.venv/bin/python -u targets/kullmann-1408.0629-lean-full-clauses/verify.py` -> `exit 0` (`Suite 0`..`Suite 3` PASS, `PASS`; checks `def:minvdegdef` recursion vs `thm:solveN` for `k=1..80`, bracket for `k=1..2000`, invariants for `k=1..40`, and `26,844` exhaustive nontrivial partial assignments across `k=1..57` with `0` autarkies).
   - AST audit: `VERIFY_AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
