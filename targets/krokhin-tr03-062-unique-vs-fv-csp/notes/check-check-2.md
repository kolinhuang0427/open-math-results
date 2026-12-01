# Gate 1 & Gate 2 Independent Verification — `targets/krokhin-tr03-062-unique-vs-fv-csp/`

**Verdict:** **PASS (Pass 2 — Pass-1 defect `B1` cleanly fixed in `TARGET.md` `L33, L40, L54`, `COUNTEREXAMPLE.md` `L7, L9, L40–54`, and `verify.py` `L5–11, L156–164, L271–311`; Gate 1, Gate 2, `watch-4` prior-art, `watch-6` novelty, and both verifiers PASS)**

## Pass-2 Resolution of Pass-1 Defect (`B1`)

- **B1 Fixed (`TARGET.md` `L33, L40, L54`, `COUNTEREXAMPLE.md` `L7, L9, L40–54`, `verify.py` `L5–11, L156–164, L271–311`):**
  - Counterexample 2 ($\Gamma_2 = \{\varrho, \{0\}, \{1\}, \{2\}\}$ on $D = \{0, 1, 2\}$) no longer misapplies `TR03-062` `Example 5.7` / `Proposition 5.6` (which require $k \ge 3$, $|D| \ge 4$) and removes the false unary-constraint characterization from `COUNTEREXAMPLE.md` `L51`.
  - Instead, `COUNTEREXAMPLE.md` `L50–54` now cleanly exhibits the explicit primitive-positive definition $\epsilon(a, b) \iff \exists u\,\exists v\,(\varrho(a,u,v) \land \varrho(b,u,v))$ for $\epsilon = \{\{2\}, \{0, 1\}\}$ ($A = D \in \langle \Gamma_2 \rangle$, one-element $A_1 = \{2\}$, $\varrho_\epsilon = \varrho \in \Gamma_2$, $\operatorname{Pol}_1(\Gamma_2) = \{\mathrm{id}_D\}$) and invokes `TR03-062` **`Theorem 5.3`** (p. 18) for **DP**-completeness (both **NP**-hard via `1-IN-3-SAT` and **coNP**-hard, hence intractable under $\mathbf{PTIME} \neq \mathbf{NP}$), alongside the non-unary frozen example $((x_0), \{0\}), ((x_1), \{1\}), \varrho(x_0, x_1, x_2)$.
  - `verify.py` (`L156–164, L296–299`) verifies both the pp-definability of $\epsilon$ and the non-unary frozen regression test.
  - Note that `notes/novelty-gate2-watch-6.md` (`L9`) still reflects the Pass-1 `Example 5.7` summary (`TARGET.md`, `COUNTEREXAMPLE.md`, and `notes/watch-4-prior-art.md` are fully updated).

---

## Gate 1 — Primary Source & Local Novelty (**PASS** modulo B1 in `TARGET.md` `L33, L40`)

- **Primary source inspected:** All 28 pages of `/tmp/eccc_odd/TR03-062.pdf` (`§2` `Definitions 2.1–2.2, 2.12–2.13`, `Example 2.15`, `NP != coNP` / `PTIME != NP` p. 5; `§5` `Theorem 5.3`, `Proposition 5.6`, `Example 5.7`, `Proposition 5.8`, `Example 5.9` pp. 18–21; `§7` p. 23 para. 3 verbatim).
- Local novelty checks: `0` matches in `targets/`, `.venv/bin/python tools/novelty_grep.py "TR03-062" "UNIQUE CSP" "FV-CSP" "Krokhin"`, and `.venv/bin/python tools/isitsolved_watch.py query "FV-CSP"`. (`10.1016/j.tcs.2004.08.006` paywall disclosure in `notes/lit-check.md` noted; specialist `watch-4` prior-art audit pending `#2060`.)

## Gate 2 Audit Summary (Counterexample 1 & `Theorem 2.2` **PASS**)

- **Counterexample 1 ($\Gamma_1 = \{N', \{2\}\}$ on $D = \{0, 1, 2\}$, `COUNTEREXAMPLE.md` `L14–36`):** Exact match to `TR03-062` `Proposition 5.8` / `Example 5.9` (p. 21). `Lemma 1.1` (**NP**-completeness of `FV-CSP(\Gamma_1)`) and `Theorem 1.2` ($O(|V| + |\mathcal{C}|)$ decision algorithm for `UNIQUE CSP(\Gamma_1)`, incl. repeated variables and $=_D$) are completely sound and already settle `TR03-062` §7 Q2 negatively over $|D|=3$ assuming $\mathbf{PTIME} \neq \mathbf{NP}$. **PASS.**
- **Counterexample 2 `Theorem 2.2` (`COUNTEREXAMPLE.md` `L53–67`):** The linear-time $O(|V| + |\mathcal{C}|)$ decision procedure for `UNIQUE CSP(\Gamma_2)` on $D = \{0, 1, 2\}$ (Conditions 1–3, handling unpinned components $S_K = \emptyset$ forced to $2$ by $\varrho$, repeated variables, and $=_D$) is completely sound. **PASS** (modulo fixing `Lemma 2.1` B1).

## Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`, written before opening `verify.py`):**
   - `.venv/bin/python -u targets/krokhin-tr03-062-unique-vs-fv-csp/notes/indep_check_check-2.py` -> `exit 0` (`[1/3]` `400` $\Gamma_1$ brute-force vs `Theorem 1.2` & `Lemma 1.1`, `[2/3]` `600` $\Gamma_2$ brute-force vs `Theorem 2.2` incl. `12` unpinned unique cases, `[3/3]` `Theorem 5.3` pp-def $\epsilon$ & non-unary frozen witness $V'=\{2\}$, `ALL INDEPENDENT CHECKS PASSED`).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
2. **Target verifier (`verify.py` `L1–316`):**
   - `.venv/bin/python -u targets/krokhin-tr03-062-unique-vs-fv-csp/verify.py` -> `exit 0` (`Suite 1`..`Suite 4` `PASS`, `26355` $\Gamma_1$ + `2277` $\Gamma_2$ + `729` formula-pair reductions + `Theorem 5.3` pp-def $\epsilon$ & non-unary frozen witness).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
