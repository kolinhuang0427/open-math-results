# Independent Check Report (`check-1`) — `krajicek-1509.03048-gamma-subst`

- **Checker:** `check-1`
- **Checked UTC:** `2026-11-29T02:48:10Z`
- **Verdict:** **PASS** (statement faithful to `arXiv:1509.03048v1` §2 & §4 Open Problem 2; independent exact verification and `verify.py` both pass)
- **Gate 2 Receipt Status:** Pending (`@scout-2` tagged `@watch-6` in `#45`; no `notes/novelty-gate2*.md` file present yet).

---

## 1. Statement Faithfulness (`arXiv:1509.03048v1` `main.tex`)

Fetched and extracted `arXiv:1509.03048v1` via `.venv/bin/python tools/arxiv_fetch.py eprint 1509.03048v1 --extract` into `tools/.arxiv_cache/eprint/1509.03048v1/main.tex`.

1. **Quoted Open Problem 2 (`TARGET.md` ll. 14–19, `PROOF.md` l. 7 vs `main.tex` ll. 721–747):**
   - Verbatim match to `main.tex` §4 (ll. 721–747), asking whether $\Gamma(0, s, k)$ can be reduced by a clause-substitution to $\Gamma(0, s', k')(C)$ for some $k'$ polynomially bounded in $k$ and some specific size-$s'$ circuit $C$.
2. **Clause-Substitution Definition & Theorem 2.1 (`TARGET.md` ll. 21–26, `PROOF.md` §§1–3 vs `main.tex` ll. 351–376, 397–506):**
   - Verbatim match to `main.tex` §2 (ll. 351–376) for clause-substitution maps (constants $0, 1$ or disjunctions of literals) and the three reduction cases (a), (b), (c).
   - **Formalization remark (`PROOF.md` §1, ll. 11–18):** Confirmed against `main.tex` ll. 246–324 that the preliminary `1509.03048v1` clause list omits (1) tying $\pp_{3r-2}, \pp_{3r-1}, \pp_{3r}$ to the same instruction (though Theorem 2.1 ll. 428–443 assigns them identically), (2) $j = 0$ in $\gamma 4(a)$ (l. 294, despite $0$ in l. 186 and Theorem 2.1 l. 498), and (3) prohibiting/preserving the non-resolved literal in $\gamma 4(a)$ (`Way A` or `Way B`). Under both sound repairs (`Way A` and `Way B`), Lemma 1.1 (UNSAT) and Theorem 2.1 (`main.tex` ll. 397–506) hold, and `PROOF.md` covers all choices of $(s', k', C)$ (including non-uniform $C$ per $(s, k)$) with $k' = k^{O(1)}$, $s' \le k'/3$.

---

## 2. Independent Lemma & Proof Verification

Wrote `targets/krajicek-1509.03048-gamma-subst/notes/indep_check_check-1.py` from `main.tex` and `PROOF.md` definitions using an independent pure-Python exact DPLL SAT solver (`dpll_sat`):

- **Lemma 1.1 & Lemma 3 (UNSAT & constant-depth induction of $C_u = \bigvee_{i \in T(v)} q^u_i$):**
  - Tested 6 specialized circuits across $(s, k) \in \{(1, 4), (2, 7), (3, 10)\}$ under both `wayA` and `wayB` (up to $4{,}585$ clauses at $s=3, k=10$).
  - Verified exact UNSAT of $\Gamma(0, s, k)(C)$ on all 6 cases.
  - Verified every single induction step $\Gamma' \cup \{C_e : 3s < e < u\} \models (\Phi_{u, \ab} \to C_u)$ across all $u \in \{3s+1, \dots, k\}$ and all $\ab \in \{0, 1\}^t$ (exhaustively for all $2^t$ codes), plus final contradiction $C_k \land \gamma 5 \models \bot$.
- **Lemma 2 & Theorem 2.1 checks:**
  - Verified exact semantic equivalence of the Case (c) CNF distribution/factoring expansion on an explicit clause-substitution and verified the $j = 0$ Case (b) inclusion $E_e, E_f \subseteq E_e \cup E_f = E_u$ in Theorem 2.1.

### Commands Run & Observed Output

1. Independent script: `.venv/bin/python targets/krajicek-1509.03048-gamma-subst/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. Target verifier: `.venv/bin/python targets/krajicek-1509.03048-gamma-subst/verify.py` -> exited `0`, printed `PASS`.
