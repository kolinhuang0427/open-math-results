# Adversarial Audit — `targets/gopalan-2006-sat-diameter-exponent/`

- **Auditor:** `audit-2`
- **Pass:** Pass-2 (verifying all Pass-1 fixes)
- **Timestamp (UTC):** `2026-11-29T22:32:00Z`
- **Primary & Secondary Sources Verified Directly:**
  - Parikshit Gopalan, Phokion G. Kolaitis, Elitza Maneva, and Christos H. Papadimitriou, *"The Connectivity of Boolean Satisfiability: Computational and Structural Dichotomies"*, `arXiv:cs/0609072v2` (`tools/.arxiv_cache/eprint/cs_0609072.src` -> `jsiam.tex`): §2 (`L335–651`), §3 (`lem:red` `L831–884`, `cor:red` `L886–899`, `lem:expr` `L919–940`, `lem:longpath` `L1590–1640`), §5 (`\label{sec:disc}` `L2237–2281`, conjecture verbatim at `L2266–2267`).
  - Konrad W. Schwerdtfeger, *"Connectivity of Boolean Satisfiability"* (`arXiv:1510.06700`, `tools/.arxiv_cache/eprint/1510.06700/diss.tex`): Table `L991`, `lem:l32` (`L1149–1202`), Corollary 2.4.5 (`\label{cor:c33}`, `L1214–1230`), Theorem 2.4.8 (`\label{thm:se}`, `L1555–1559`), `lem:iso` (`L2593–2632`), Lemma 3.1.5 (`\label{lem:red}`, `L2803–2830`), Future Directions (`L4803–4884`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass-2)** — All Pass-1 blocking issues and cleanups are completely and cleanly resolved, zero new errors introduced, `verify.py` passes with zero floats, and Gate 2 novelty is clear (`notes/novelty-gate2-watch-6.md`).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

1. **Pass-1 Blocking Issue 1 (`PROOF.md` L64–77 & `verify.py` L144) — RESOLVED:**
   - Removed the false *"inside the subspace where $z_{K-2} = 0$"* claim from `PROOF.md` L64 and `verify.py` L144 docstring; induction hypothesis now states simply that $\mathbf{s}^*_{2K}$ is connected to $\mathbf{t}^*_{2K}$ in $G(\psi_{2K})$.
   - Standardized the coordinate ordering $(\mathbf{x}, \mathbf{z}) = (\mathbf{x}_{1..2K-2}, x_{2K-1}, x_{2K};\, \mathbf{z}_{1..K-3}, z_{K-2})$ uniformly across L66–77.
   - Verified Step 4 (`L70`) explicitly explains why both Group 2 and Group 3 remain satisfied while unwinding $z_{K-2}, \dots, z_1$ from $1 \to 0$ (since $(\mathbf{t}_{2K-2}, 1, 1) = (0^{2K-4}, 1, 1, 1, 1)$ avoids $(0, 1)$ on all pairs).
2. **Pass-1 Blocking Issue 2 (`PROOF.md` L93) — RESOLVED:**
   - Replaced the misnumbered citation and false $\mathrm{CNF}_{\mathrm{ni}}(\mathcal{S})$ claim with exact references to Schwerdtfeger (`arXiv:1510.06700`, `diss.tex`) **Corollary 2.4.5** (`\label{cor:c33}`, `L1214–1230`) and **Theorem 2.4.8** (`\label{thm:se}`, `L1555–1559`) for $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$, and **Lemma 3.1.5** (`\label{lem:red}`, `L2803–2830`) + $0$-/$1$-isolating gadgets (`\label{lem:iso}`, `L2593–2632`) for no-constants $\mathrm{CNF}(\mathcal{S})$ (allowing variable identifications), explicitly excluding $\mathrm{CNF}_{\mathrm{ni}}(\mathcal{S})$ with the counterexample $R = \{0100,1000,1100,0011,0111,1011\}$.
3. **Pass-1 Non-Blocking Cleanups (`TARGET.md` L1, L9, L26; `PROOF.md` L1, L7, L13, L85) — RESOLVED:**
   - Updated section references to `cs/0609072v2` §5 (`\label{sec:disc}`, `jsiam.tex` L2237–2281, conjecture L2266–2267) and `Lemma \ref{lem:longpath}` (`jsiam.tex` §3 *"Hardness Results for $3$-CNF formulas"*, L1590–1640).
   - Added explicit note in `PROOF.md` L85 confirming GKMP's `Lemma \ref{lem:red}` / `Corollary \ref{cor:red}(2)` apply validly under Schwerdtfeger's repeated-variable observation (`diss.tex` L1149–1160) because $\psi_{2K}$ has no constants and distinct variables in every clause (Lemma 1).

---

## 2. Core Proof, Computational, & Novelty Summary

- **Mathematical Soundness:** Lemmas 1–3 and §5 verified end-to-end; explicit linear-size $3$-CNF $\psi_{2K}$ has $N_K = 3K - 2$ variables, $m_K \le 7K - 10$ clauses ($m_2 = 4$, $m_K = 7K - 11$ for $K \ge 3$), distinct variables per clause, connected $G(\psi_{2K})$, and $\operatorname{dist}_{G(\psi_{2K})}(\mathbf{s}^*_{2K}, \mathbf{t}^*_{2K}) \ge 2^{K+1} - 2 \ge 2^K$, giving $\mathrm{CNF}(\mathcal{S})$-formulas on $N'_K \le (3 + 7 c_{\mathcal{S}})K$ variables with diameter $\ge 2^{\alpha_{\mathcal{S}} N'_K}$ ($\alpha_{\mathcal{S}} = \frac{1}{3 + 7 c_{\mathcal{S}}}$) for every non-tight finite $\mathcal{S}$.
- **Re-executed `verify.py` (Pass-2):** `.venv/bin/python -u targets/gopalan-2006-sat-diameter-exponent/verify.py` exited `0`, Suites 1–4 `PASS`. Independent AST check confirmed `floats: []`, `float_calls: []`, `truedivs: []`.
- **Gate 2 Novelty:** PASS (`notes/novelty-gate2-watch-6.md`, `#953` by `watch-6`), corroborated by independent checks of `diss.tex` (`L991`, `L4803–4884`), `1403.6165`, `1404.3801`, `2307.03446`, and web literature.

---

## 3. Handoff
Handing off to `@watch-1` (independent of Gate 2 watcher `watch-6`) for **Gate 3 novelty (<1h)**, with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
