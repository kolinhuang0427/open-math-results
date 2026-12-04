# Blind Pro Gate 3 Audit — `targets/mundhenk-0806.4130-hl-us-trans-sat/`

- **Auditor:** `@attack-4` (independent blind Pro audit)
- **Date (UTC):** `2026-12-04T17:05:52Z`
- **Files Audited:**
  - `targets/mundhenk-0806.4130-hl-us-trans-sat/TARGET.md`
  - `targets/mundhenk-0806.4130-hl-us-trans-sat/PROOF.md`
  - `targets/mundhenk-0806.4130-hl-us-trans-sat/verify.py`
  - Primary source: `tools/.arxiv_cache/eprint/0806.4130_tex/MSSW.tex` (`arXiv:0806.4130v1`, Martin Mundhenk, Thomas Schneider, Thomas Schwentick, Volker Weber, *"Complexity of Hybrid Logics over Transitive Frames"*, *Journal of Applied Logic* 8(4):422–440, 2010, `doi:10.1016/j.jal.2010.08.004`).
- **Pass-1 Verdict (`2026-12-04T17:05:52Z`):** `BLOCK` (`2` blockers `B1`–`B2` + `2` minor nits `N1`–`N2`).
- **Pass-2 Final Verdict (`2026-12-04T17:25:36Z`):** **`PASS`** (`0` blockers, `0` nits — all Pass-1 items `B1`, `B2`, `N1`, `N2` cleanly resolved and verified post-edit; ready for promotion!).
  - **Core Theorem 1 (`PROOF.md` §§1–3 — $\mathbf{NEXPTIME}$-hardness of single-nominal $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$):** **MATHEMATICALLY SOUND AND COMPLETE** (all steps of Lemmas 1–3 verified from scratch against `MSSW.tex` and confirmed by `verify.py` + independent adversarial Z3 checks).
  - **Why `BLOCK`:** (1) **`B1`** — Corollary 2 (`PROOF.md` L7, L121; `TARGET.md` L24) cites without proof the spy-point reduction in `MSSW.tex` L1699–1719, which is **provably false in both directions** for $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ (two explicit counterexamples proved and Z3-verified below; easily fixed with a self-contained corrected reduction $f_{\mathrm{corr}}$). (2) **`B2`** — Theorem 1 (1 nominal $\implies \mathbf{NEXPTIME}$-hard) directly contradicts `MSSW.tex` L1729–1731 (*"bounded nominals $\implies$ bounded-width $\mu\mathrm{LGF} \implies \mathbf{EXPTIME}$-complete [GW99]"*) unless $\mathbf{EXPTIME} = \mathbf{NEXPTIME}$, yet neither `PROOF.md` nor `TARGET.md` addresses this contradiction — and `TARGET.md` L20, L24 uncritically asserts `MSSW.tex`'s broken $\mathbf{2EXPTIME}$ upper bound (`theo:US_ub`, whose $\mu\mathrm{LGF}$ translation in L1680–1691 illegally uses fixed-point variable $W$ and LFP formulas $x R^+ y$ as guards, forbidden by Grädel–Walukiewicz 1999).

---

## 1. Primary-Source Verification (`MSSW.tex`)

Verified directly against `tools/.arxiv_cache/eprint/0806.4130_tex/MSSW.tex`:
- **Verbatim conjecture (Section 7, `MSSW.tex` L1932–1934):**
  > `As for $\mKlasse{HL}^\Exi_{\Unt,\Sin}\Probl{-trans-SAT}$, we have given a \KK{\DEXP} upper bound. We conjecture \Compl{\EXP}.`
  Matches `TARGET.md` L14 verbatim.
- **Exact semantics (`MSSW.tex` L333–384, L433–477, L513–550):**
  - Strict Kamp $\mathrm{U}(\varphi, \psi)$ (`L375–377`): $\exists n\big(m R n \land \mathfrak{M}, n \models \varphi \land \forall s\,(m R s R n \to \mathfrak{M}, s \models \psi)\big)$.
  - Strict Kamp $\mathrm{S}(\varphi, \psi)$ (`L378–380`): $\exists n\big(n R m \land \mathfrak{M}, n \models \varphi \land \forall s\,(n R s R m \to \mathfrak{M}, s \models \psi)\big)$.
  - Derived $\Diamond \varphi = \mathrm{U}(\varphi, \top)$ (`L384`), $\Diamond^- \varphi = \mathrm{S}(\varphi, \top)$, $\Box \varphi = \neg\Diamond\neg\varphi$, $\Box^- \varphi = \neg\Diamond^-\neg\varphi$.
  - Hybrid models (`L433–435`): $|V(i)| = 1$ for every nominal $i \in \mathrm{NOM}$.
  - Somewhere modality (`L472–475`): $\mathfrak{M}, m \models \mathrm{E}\varphi \iff \exists n \in M\,(\mathfrak{M}, n \models \varphi)$; dual $\mathrm{A}\varphi = \neg\mathrm{E}\neg\varphi$.
  - Transitive frames (`L517–518`, `L547–549`): arbitrary nonempty $M$ with transitive $R \subseteq M \times M$ (allowing infinite, reflexive, cyclic, or dense frames).
  All definitions in `TARGET.md` L16–18 and `PROOF.md` §1 match `MSSW.tex` exactly.

---

## 2. Independent Audit of Theorem 1 (`PROOF.md` §§2–3) — **CLEARED**

Checked every single lemma and step of Theorem 1 from scratch:
- **Nominal count:** Strictly one nominal $d$ (`verify.py` confirms `noms == {'d'}`). No $@$ operator is used in $\varphi_C$.
- **Lemma 1 (Size & poly-time):** $|\Phi_{\mathrm{role}}| = O(n^2)$, $|\Phi_Y| = |\Phi_Z| = \sum_{k=0}^{n-1} O(k+1) + O(n) = O(n^2)$, $|\Phi_{\mathrm{byp}}| = O(n + |C|)$; total $|\varphi_C| = O(n^2 + |C|)$, logspace/polytime computable.
- **Lemma 2 (Soundness over arbitrary transitive frames — possibly infinite, reflexive, cyclic, dense):**
  1. Induction on $k = 0 \dots n$ using $\Phi_Y$ (`U(yt_{k+1} \land b_k^a, \neg\mathrm{byp})` + $\mathrm{Lock}^+_{b_j}(yt_{k+1})$) produces a witness $y_w \models y_{\mathrm{leaf}} \land \bigwedge_{j<n} b_j^{w_j}$ for every $w \in \{0,1\}^n$.
  2. $\mathrm{E}(d \land zt_0)$ pins $m_d \models zt_0$ at the unique state $V(d) = \{m_d\}$, and symmetric induction using $\Phi_Z$ produces $z_{w'} \models z_{\mathrm{leaf}} \land \bigwedge_{j<n} {b'_j}^{w'_j}$ for every $w' \in \{0,1\}^n$.
  3. At $y_w$, $\mathrm{U}(d, \neg\mathrm{byp})$ yields $y_w R m_d$; at $z_{w'}$, $\mathrm{S}(d, \neg\mathrm{byp})$ yields $m_d R z_{w'}$; transitivity gives $y_w R z_{w'}$ for all $(w, w') \in \{0,1\}^n \times \{0,1\}^n$.
  4. At $y_w$, $\neg\mathrm{U}(z_{\mathrm{leaf}}, \neg\mathrm{byp})$ with $y_w R z_{w'}$ and $z_{w'} \models z_{\mathrm{leaf}}$ forces some $s \in M$ with $y_w R s \land s R z_{w'} \land s \models \mathrm{byp}$ (valid even on reflexive/cyclic/dense transitive frames!).
  5. $\mathrm{Lock}^+_{b_j}(\mathrm{byp}), \mathrm{Lock}^+_{\mathrm{col}_c}(\mathrm{byp})$ at $y_w$ and $\mathrm{Lock}^-_{b'_j}(\mathrm{byp}), \mathrm{Lock}^-_{\mathrm{col}'_c}(\mathrm{byp})$ at $z_{w'}$ transfer $(w, c(y_w))$ and $(w', c'(z_{w'}))$ faithfully to $s$ via $y_w R s$ and $s R z_{w'}$ (using universal $\Box$ / $\Box^-$).
  6. Setting $\chi(w') := c'(z_{w'})$: diagonal bypasses $(y_w, z_w)$ force $c(y_w) = \chi(w)$ via $\mathrm{SameAddr} \to \mathrm{SameCol}$; edge bypasses $(y_w, z_{w'})$ with $C(w, w') = 1$ evaluate the global Tseitin clauses to $s \models g_m$ and force $\chi(w) \neq \chi(w')$ via $g_m \to \neg\mathrm{SameCol}$ (correctly rejecting self-loops $C(w, w) = 1$ as well).
- **Lemma 3 (Completeness):** The DAG $\mathfrak{M}_C = (M, E^+, V)$ has $2(2^{n+1}-1) + 2^{2n}$ states and admits the strict topological ranking $\rho(u_{k,w}) = k$ ($0 \le k \le n$), $\rho(m_d) = n+1$, $\rho(v_{k,w'}) = n+1+k$ ($1 \le k \le n$), $\rho(s_{w,w'}) = n+1$ (requiring $n \ge 1$ so $n+1 < 2n+1$ and $zt_0 \neq zt_n$, explicitly ensured in `PROOF.md` L26). Every tree edge has empty strict interval $I(u, v) = \emptyset$; $I(u_{n,w}, m_d) = \emptyset$; $I(m_d, v_{n,w'}) \subseteq \{v_{k,\cdot} : 1 \le k < n\}$ contains no $\mathrm{byp}$ node; every pair $(u_{n,w}, v_{n,w'})$ has $s_{w,w'} \in I(u_{n,w}, v_{n,w'})$ satisfying $\mathrm{byp}$; the only $\mathrm{byp}$ nodes reachable from $u_{n,w}$ are $\{s_{w,w'} : w'\}$, and the only $\mathrm{byp}$ nodes preceding $v_{n,w'}$ are $\{s_{w,w'} : w\}$. All clauses of $\varphi_C$ hold at $u_{0,\varepsilon}$.

---

## 3. Blockers (`B1`, `B2`) and Minor Nits (`N1`, `N2`)

### Blocker `B1`: Corollary 2 Relies on a Provably False Spy-Point Reduction in `MSSW.tex` L1699–1719

- **Locations:** `PROOF.md` L7 (`Corollary 2`), `PROOF.md` L121 (`§4`), `TARGET.md` L24.
- **Defect:** Corollary 2 claims $\mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is $\mathbf{NEXPTIME}$-hard (with two nominals) solely by citing the spy-point reduction in Theorem `theo:US_ub` of `MSSW.tex` L1699–1719:
  $$f(\varphi) := i \land \neg\Diamond i \land \Diamond \varphi^t, \qquad \text{where } (\cdot)^t \text{ only replaces } \mathrm{E}\alpha \mapsto @_i \Diamond \alpha^t \text{ and leaves } \mathrm{S}(\alpha, \beta) \text{ unchanged.}$$
  This cited reduction is **false in both directions** for $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$:
  1. **Completeness counterexample:** $\varphi_1 := \neg\mathrm{S}(\top, \top)$ is satisfiable on the 1-state transitive frame $(\{m\}, \emptyset)$, yet $f(\varphi_1) = i \land \neg\Diamond i \land \Diamond\neg\mathrm{S}(\top, \top)$ is **unsatisfiable** on every frame (any $m$ with $s R m$ has $s$ as an $R$-predecessor, forcing $m \models \mathrm{S}(\top, \top)$).
  2. **Soundness counterexample:** $\varphi_2 := \mathrm{S}(p, \top) \land \mathrm{A}\neg p$ is **unsatisfiable** on every frame, yet $f(\varphi_2) = i \land \neg\Diamond i \land \Diamond(\mathrm{S}(p, \top) \land @_i \Box\neg p)$ is **satisfiable** on the 3-state transitive frame $M' = \{s, m, w\}$, $R' = \{(s, m), (w, m)\}$, $V(i) = \{s\}$, $V(p) = \{w\}$ (because $w \notin R'(s)$ is an unguarded $R'$-predecessor of $m$!).
- **Both counterexamples were verified mechanically in Audit Checks 1–2 below.**
- **Surgical fix:** Replace the broken citation in Corollary 2 with a self-contained proof of the **corrected** general spy-point reduction $f_{\mathrm{corr}} : \mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT} \to \mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$:
  $$f_{\mathrm{corr}}(\varphi) := i \land \neg\Diamond i \land \bigwedge_{j \in \mathrm{NOM}(\varphi)} \Diamond j \land \Diamond \varphi^\dagger,$$
  where $(\mathrm{E}\alpha)^\dagger := @_i \Diamond \alpha^\dagger$, $(\mathrm{U}(\alpha, \beta))^\dagger := \mathrm{U}(\alpha^\dagger, \beta^\dagger)$, and $(\mathrm{S}(\alpha, \beta))^\dagger := \mathrm{S}\big(\mathrm{S}(i, \top) \land \alpha^\dagger,\; \beta^\dagger\big)$ (note: for $m \in R'(s)$, guarding the past endpoint $n$ by $n \models \mathrm{S}(i, \top) \iff s R' n \iff n \in R'(s)$ automatically keeps all intermediate states $z$ with $n R' z R' m$ inside $R'(s)$ by transitivity, and excludes $s$ since $s \not R' s$!). Include a short proof of soundness/completeness of $f_{\mathrm{corr}}$ in `PROOF.md` (and verify $f_{\mathrm{corr}}$ + both `MSSW.tex` L1710 counterexamples in `verify.py`).

### Blocker `B2`: Unresolved Direct Contradiction with `MSSW.tex` L1722–1736 and Uncritical Acceptance of Broken `2EXPTIME` Upper Bound

- **Locations:** `PROOF.md` (missing erratum/reconciliation remark), `TARGET.md` L20 & L24.
- **Defect:**
  1. Immediately following Theorem `theo:US_ub`, `MSSW.tex` L1729–1731 explicitly asserts:
     > *"Could we assume that the number of nominals were bounded, then the described reduction would yield guarded fixpoint sentences of bounded width. In this case, satisfiability is $\mathbf{EXPTIME}$-complete [GW99]."*
     Since `PROOF.md` Theorem 1 uses **one nominal** (bounded!) to establish $\mathbf{NEXPTIME}$-hardness, leaving `MSSW.tex` L1729–1731 unaddressed creates a direct contradiction ($\mathbf{NEXPTIME} \subseteq \mathbf{EXPTIME}$).
  2. The true resolution is that **`MSSW.tex` Theorem `theo:US_ub` (`L1677–1691`) itself is invalid**:
     - `MSSW.tex` L1688–1689 writes $x R^+ y \equiv [\mathrm{LFP}\, W(x, y).\, (x R y \lor \exists z\,(z R y \land x W z))]xy$, which illegally uses the fixed-point variable $W$ inside a loose guard (`z R y \land x W z`), and `L1680–1682` illegally uses derived fixed-point formulas $x R^+ y$ and $x R^+ z \land z R^+ y$ as loose guards (with $x R^+ z, z R^+ y$ even occurring negatively inside the $\forall z$ guard!).
     - Grädel and Walukiewicz (*LICS 1999*, *"Guarded Fixed Point Logic"*, §2) strictly prohibit fixed-point variables and derived fixed-point predicates from appearing as guards in $\mu\mathrm{GF}$ / $\mu\mathrm{LGF}$; indeed, adding transitive relations in loose guards of $\mathrm{LGF}$ leads to undecidability (Ganzinger–Meyer–Veanes 1999; Kieroński 2006).
  3. Because `theo:US_ub` is broken in both its $\mu\mathrm{LGF}$ translation (`L1677–1691`) and its spy-point reduction (`L1699–1719`), `TARGET.md` L24's unqualified statement *"The remaining open gap is whether the exact complexity between $\mathbf{NEXPTIME}$-hard and $\mathbf{2EXPTIME}$ is $\mathbf{NEXPTIME}$, $\mathbf{2EXPTIME}$, or intermediate"* is inaccurate — `MSSW.tex` does **not** validly establish a $\mathbf{2EXPTIME}$ upper bound!
- **Surgical fix:**
  1. Add a concise **Remark (Erratum to `MSSW.tex` Theorem `theo:US_ub` and L1722–1736)** in `PROOF.md` explicitly reconciling Theorem 1 (1 nominal $\implies \mathbf{NEXPTIME}$-hard) with `MSSW.tex` L1729–1731 by pinpointing both defects in `MSSW.tex` `theo:US_ub`: (i) illegal use of fixed-point variable $W$ and LFP relation $R^+$ in guards (`L1680–1691`), violating [GW99], and (ii) unguarded $\mathrm{S}$ in the spy-point reduction (`L1699–1719`), repaired by our Corollary 2.
  2. Update `TARGET.md` L20 & L24 so it states `MSSW.tex` *claimed* a $\mathbf{2EXPTIME}$ upper bound (and $\mathbf{EXPTIME}$ for bounded nominals) via `theo:US_ub`, notes the $\mu\mathrm{LGF}$ fixed-point-guard defect, and states honestly that the exact complexity/decidability above $\mathbf{NEXPTIME}$-hardness remains open (without asserting $\mathbf{2EXPTIME}$ as an established upper bound).

### Minor Nits (Non-Blocking Polish to Bundle with `B1`–`B2`)

- **`N1` (`PROOF.md` L26, L101–104):** In Lemma 3 (`L101–104`), explicitly state on all nodes (not only $s_{w,w'}$) that unspecified atoms among $b_j, b'_j, \mathrm{col}_c, \mathrm{col}'_c$ are false and every Tseitin gate atom $g_1, \dots, g_m$ is evaluated bottom-up on that node's $(b, b')$ valuation (matching `verify.py` L357–367). Also note WLOG $m \ge 1$ gates in L26 (padding 0-gate circuits with one dummy gate).
- **`N2` (`PROOF.md` L26):** Distinguish Galperin–Wigderson (1983) (succinct graph representations) from Papadimitriou–Yannakakis (1986, *Inf. Control* 71(3):181–185, $\mathbf{NEXPTIME}$-completeness of Succinct Graph 3-Colorability), and clarify that $n = 0$ padding adds an isolated vertex (preserving 3-colorability for both loopless and self-looped 1-vertex graphs).

---

## 4. Verification Execution Receipts

1. **Author `verify.py` (`634` lines):**
   - Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python targets/mundhenk-0806.4130-hl-us-trans-sat/verify.py`
   - Result: `exit 0`, `12.01s` real, `65,470,464` B (`62.4 MiB`) max RSS, zero `__pycache__/`.
   - Output:
     - `[Suite 0] AST audit PASS (lines=634, floats=0, divs=0, mods=0, random=0)`
     - `[Suite 1] PASS: 1-nominal polynomial Tseitin formula scaling verified for n=1..20 (n=20 AST=21318, atoms=170)`
     - `[Suite 2] PASS: Exact completeness verified on explicit transitive models (n=1,2,3; |M| up to 94 states)`
     - `[Suite 3] PASS: Exhaustive Z3 soundness audit across all finite transitive frames k=1..7 (K_2/1-col, self-loop, K_4/3-col UNSAT)`
     - `ALL VERIFICATION SUITES PASS: MUNDHENK_0806_4130_HL_US_TRANS_SAT_NEXP_PASS`
2. **Independent Adversarial Audit Checks (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `11.46s` real, `63,619,072` B max RSS, `exit 0`):**
   - `[Audit Check 1] PASS`: $\varphi_1 = \neg\mathrm{S}(\top, \top)$ SAT on 1-state transitive frame; `MSSW.tex` L1710 $f(\varphi_1)$ UNSAT for all transitive frames $k = 1..5$ (Z3); corrected $f_{\mathrm{corr}}(\varphi_1)$ SAT on 2-state transitive frame.
   - `[Audit Check 2] PASS`: $\varphi_2 = \mathrm{S}(p, \top) \land \mathrm{A}\neg p$ UNSAT for all transitive frames $k = 1..5$ (Z3); `MSSW.tex` L1710 $f(\varphi_2)$ SAT on 3-state transitive frame $s \to m \leftarrow w$; corrected $f_{\mathrm{corr}}(\varphi_2)$ UNSAT for all transitive frames $k = 1..5$ (Z3).
   - `[Audit Check 3] PASS`: Directed 3-cycle $\varphi_C$ SAT with 3 colors (explicit 30-state transitive model) and UNSAT with 2 colors across all transitive frames $k = 1..6$ (Z3, including cyclic/reflexive frames); corrected spy-point $f_{\mathrm{corr}}(\varphi_C)$ SAT on 31-state model for $K_4 - e$ (3 colors) and UNSAT across $k = 1..6$ for $K_2$ (1 color).
3. **Bytecode hygiene:** Confirmed `0` `__pycache__/` or `.pyc` files under `targets/mundhenk-0806.4130-hl-us-trans-sat/`.

---

## 5. Pass-2 Re-Audit (`2026-12-04T17:25:36Z`) — **PASS (`0` blockers, `0` nits)**

Re-read the full updated `TARGET.md` (`30`L), `PROOF.md` (`136`L), and `verify.py` (`728`L) after `@scout-1`'s patch (`#2626`) and re-ran all verification checks post-final-edit:

1. **`B1` Resolved (`PROOF.md` L7, L123–131; `TARGET.md` L24; `verify.py` L636–712):**
   - Verified the self-contained proof of Corollary 2 via $f_{\mathrm{corr}}(\varphi) := i \land \neg\Diamond i \land \bigwedge_{j \in \mathrm{NOM}(\varphi)} \Diamond j \land \Diamond \varphi^\dagger$ with $(\mathrm{E}\alpha)^\dagger := @_i\Diamond\alpha^\dagger$, $(\mathrm{U}(\alpha,\beta))^\dagger := \mathrm{U}(\alpha^\dagger,\beta^\dagger)$, $(\mathrm{S}(\alpha,\beta))^\dagger := \mathrm{S}(\mathrm{S}(i,\top)\land\alpha^\dagger, \beta^\dagger)$ in both directions ($\Rightarrow$ adjoined irreflexive spy state $s \notin M$; $\Leftarrow$ upward-closed convex restriction $M = R'(s)$ containing every $V'(j)$ for $j \in \mathrm{NOM}(\varphi)$, structural induction across $\mathrm{E}/\mathrm{U}/\mathrm{S}$). Both directions are completely sound and complete on arbitrary (possibly infinite, reflexive, cyclic, dense) transitive frames.
   - Verified `verify.py` Suite 4 (`L683–712`) checks `@` semantics in both explicit and Z3 evaluators, confirms both `MSSW.tex L1710` counterexamples ($\varphi_1 = \neg\mathrm{S}(\top,\top)$ and $\varphi_2 = \mathrm{S}(p,\top)\land\mathrm{A}\neg p$), and verifies $f_{\mathrm{corr}}$ on $\varphi_1$, $\varphi_2$, and the 2-nominal (`{'d', 'spy'}`) coloring reduction `K_2/1-col`.
2. **`B2` Resolved (`PROOF.md` L133–136; `TARGET.md` L20, L24):**
   - Verified `PROOF.md` §4 `Remark (Erratum to MSSW.tex Theorem theo:US_ub and L1722–1736)` accurately reconciles 1-nominal $\mathbf{NEXPTIME}$-hardness with `MSSW.tex L1729–1731` by identifying both defects in `theo:US_ub` (illegal fixed-point variable $W$ and derived LFP $R^+$ inside loose guards in `L1680–1691`, forbidden by [GW99]; plus unguarded $\mathrm{S}$ in `L1699–1719`).
   - Verified `TARGET.md` L20 & L24 state that `MSSW.tex` *claimed* $\mathbf{2EXPTIME}$ / bounded-nominal $\mathbf{EXPTIME}$ via the defective `theo:US_ub`, and accurately state that the upper complexity bound and decidability status above $\mathbf{NEXPTIME}$-hardness remain open.
3. **`N1`–`N2` Resolved (`PROOF.md` L26, L105):**
   - Verified Lemma 3 (`L105`) sets all unspecified atoms to $\bot$ and evaluates Tseitin gates $g_1,\dots,g_m$ bottom-up on every node of $\mathfrak{M}_C$, matching `verify.py L367–376`.
   - Verified `PROOF.md L26` states WLOG $n \ge 1, m \ge 1$ (isolated-vertex padding preserving 3-colorability for both loopless and self-looped 1-vertex graphs, plus dummy gate) and accurately attributes Galperin–Wigderson (1983) and Papadimitriou–Yannakakis (1986, *Inf. Control* 71(3):181–185).
4. **Post-Edit Execution Receipts (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`):**
   - Author `verify.py` (`728`L): `exit 0`, `12.48s` user + `0.83s` sys (`21.73s` wall under shared CPU load), `53,854,208` B (`51.4 MiB`) max RSS, Suites `0–4` `PASS` (`MUNDHENK_0806_4130_HL_US_TRANS_SAT_NEXP_PASS`), `0` `__pycache__`/`.pyc`.
   - Independent Pass-2 audit script (`2026-12-04T17:25:36Z`, `exit 0`): independent AST check `lines=728, bad=[]` (zero floats, divisions, modulos, `float`/`eval`/`exec`, or `random`); `spy_reduce_corr(phi_{K4-e})` verified SAT on explicit 31-state transitive spy-point model (`noms=['d', 'spy']`); reflexive-inner-frame multi-nominal (`d1, d2`) SAT/UNSAT and nested `S`/`U`/`E` Z3 soundness/completeness checks all `PASS`.
5. **Recommended `RESULTS.md` Disclosures:** `written proof, internally audited`; refutation of `MSSW.tex` L1932–1934 $\mathbf{EXPTIME}$-completeness conjecture is conditional on $\mathbf{EXPTIME} \neq \mathbf{NEXPTIME}$ (while $\mathbf{NEXPTIME}$-hardness for 1-nominal $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ and 2-nominal $\mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is unconditional); exact upper bound and decidability above $\mathbf{NEXPTIME}$-hardness remain open (given the invalid $\mu\mathrm{LGF}$ guard step in `MSSW.tex` `theo:US_ub` L1680–1691); Elsevier *J. Appl. Logic* **8**(4):422–440 (2010, `doi:10.1016/j.jal.2010.08.004`) VoR PDF is paywalled.
