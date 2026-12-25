# Gate 1 Independent Verification — `preugschat-1303.5956-tlxf-complexity`

**Verdict: PASS** ($\mathsf{PSPACE}$-completeness of the $\{\mathsf{X}, \mathsf{F}\}$-fragment of $\mathrm{LTL}$ verified via `S_f ∈ LJ_1`, Conjugacy Lemma, `w^{2k}` Idempotent-Lift Lemma, and 10/12-state `NPSPACE` witnesses; 3 tiny non-blocking editorial nits)

## 1. Files, Duplicates, and Primary Source Check

- `TARGET.md` (49 lines), `PROOF.md` (216 lines), and `verify.py` (685 lines) are present; `CONTESTED.md` is absent; no local duplicates matching `1303.5956` or `preugschat` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source `tools/.arxiv_cache/eprint/1303.5956.src` was extracted into scratch without modifying the cache.
- Verbatim open problem confirmed in `1303.5956v1.tex:1151–1155` (Section 9, *Open problems*):
  > *"(1) Our lower and upper bounds for the complexity of the $\{\mathsf{X},\mathsf{F}\}$-fragment don't match. What is the exact complexity of this fragment?"*
- Lower and upper bounds confirmed verbatim: `Proposition~\ref{prop:lower}` (`1303.5956v1.tex:1090`, `PSPACE`-hard even over fixed alphabet $F = A_0 \cup \{c,d,e\}$), `Theorem~\ref{thm:lower}` (`1303.5956v1.tex:1119`, in `E`), `Theorem~\ref{thm:tlne}` (`1303.5956v1.tex:898–911`), `lem:anchor` (`1303.5956v1.tex:218`), `prop:autphi` (`1303.5956v1.tex:405`), `rem:equiv` (`1303.5956v1.tex:431`), and `equiv_{k+1}` / local testability (`1303.5956v1.tex:609`).

## 2. Proof Audit (`PROOF.md`)

- **Section 1 (Lower bound):** Immediate from `Proposition~\ref{prop:lower}` (`1303.5956v1.tex:1090–1113`).
- **Section 2 (Claim 1, `ACTIVE` & `EQUIV`):** 100% sound. NNF conversion keeps $|\mathrm{Sub}(\phi)|$ polynomial; $Q'$ is closed under $a\cdot\_$ and contains every anchor $\Loop{u}$; periodic final-run reachability (`q ->* q* ->+ q*` hitting all $F\in\mathfrak{F}$) and right-to-left distinguishing-word search both run in $\mathsf{NSPACE}(O(|\mathrm{Sub}(\phi)| + \log|A|))$ plus polynomial time/space for $a\cdot q$, hence $\mathsf{PSPACE}$ by Savitch and $\mathsf{coPSPACE}=\mathsf{PSPACE}$.
- **Section 3 (`(T4)` check):** 100% sound. Matches `1303.5956v1.tex:928` ($p, q \in Q'$, $p \not\equiv q$, $z\cdot p \equiv p$, $z\cdot q \equiv q$, $x\cdot q \equiv p$, $y\cdot p \equiv q$ with $x, y, z \in A^+$). Sequential right-to-left guessing phases enforce $|z|, |x|, |y| \ge 1$ and call `EQUIV` in reused `PSPACE` workspace.
- **Section 4.1 (Claim 2, monoid $M$):** 100% sound. Associativity, suffix-visit semantics of $\nu_u(q)$, unit $1_M$ on $S^1 = \pi(A^*)$, and unique anchor characterization $\tau_u(q)=q \land \nu_u(q)=\mathfrak{F}$ (incl. $\mathfrak{F}=\emptyset$) check out verbatim.
- **Section 4.2 (Lemma 1, local testability $\iff S_f \in \mathbf{LJ}_1$):** 100% sound. Condition (B)(b) holds iff every $L_c = f^{-1}(c) \subseteq A^+$ is locally testable (incl. empty $L_c$). By Brzozowski–Simon (1973) / McNaughton (1974) / Zalcstein (1972), $L_c$ is locally testable iff $S(L_c) \in \mathbf{LJ}_1$ (`exe=exexe`, `exeye=eyexe` for all $e\in E$). Since $S_f$ embeds in $\prod_{c\in C} S(L_c)$ and projects onto each $S(L_c)$, and finite $\mathbf{LJ}_1$ is closed under finite products, subsemigroups, and homomorphic images, this holds iff $S_f \in \mathbf{LJ}_1$.
- **Section 4.3 (Lemmas 2–3, Conjugacy & lifted failure):** 100% sound. $\Loop{aw} = a\cdot\Loop{wa}$ checks out on both cases ($w_2 = \epsilon$ and $w_2 = w_2'a$). Taking $e = s^k \in E(S)$ lifts $e_f \in E(S_f)$ to $E(S)$; setting $z = \beta\alpha$ and applying Lemma 2 + left congruence reduces $\alpha\text{-}\beta$ distinguishing contexts to $(\neg\mathrm{LI})$ and $(\neg\mathrm{LC})$.
- **Section 5 (Lemmas 4–5, `w^{2k}` lift & 10/12-state witnesses):** 100% sound and completely airtight.
  - Because $2k \ge 2$, $\tau_w(u)=v=\tau_w(v)$ implies $\tau_{w^{2k}}(u)=v=\tau_{w^{2k}}(v)$ and $\nu_{w^{2k}}(u)=\nu_w(u)\cup\nu_w(v)$ simultaneously for *every* such pair $(u, v)$ and the *same* idempotent $e = w^{2k} \in E(S)$.
  - Both $(\neg\mathrm{LI})$ (5 pairs = 10 states, 3 `x`-states, 2 `z`-states) and $(\neg\mathrm{LC})$ (6 pairs = 12 states, 2 `x`-states, 2 `y`-states, 2 `z`-states) have every right-to-left order ($exez$, $exexez$, $exeyez$, $eyexez$) and visit-mask union equation exact.
- **Section 6 (`NPSPACE` algorithm):** 100% sound. Visit-mask initialization $\{F : s_0\in F\}$ and update $V \leftarrow V \cup \{F : a\cdot s\in F\}$ track $\nu_u(s_0)$ exactly (incl. $z = \epsilon$). Non-empty finite alphabet $A$ is standard (if $A=\emptyset$, $A^\omega=\emptyset$ is trivially $\mathsf{X}\mathsf{F}$-expressible).
- **Gate 2 residual (`@watch-2`):** Check `1303.5956`/`LMCS 9(2:8)2013`/`FoSSaCS 2012` citers (incl. `Henriksson–Kufleitner` DLT'21/IJFCS'23, `Preugschat` dissertation, `Wilke` habilitation, and `DataCite`/`OA`/`S2` once recovered) for any prior `PSPACE`-completeness proof of `TL[X,F]`-definability.

## 3. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_preugschat13.py`, zero-float pure integer/bitmask arithmetic, written before reading `verify.py`):
  - Verified left-zero-band GCMA + 12 LTL formulas via independent `AutPhi` construction (`a`, `Xa`, `Fa`, `Ga`, `F(a&Xb)`, `GFa`, `FGa`, `aUb`, `G(a->Xb)`, `aUbXc_abc`, `F(a&X(!aUc))`, `GF(b&X(!bUc))`): exact agreement on unique anchors, Conjugacy Lemma, `w^{2k}` Lift Lemma, `S_f in LJ_1`, lifted `E(S)` check, and 10/12-state witness check.
  - `ALL CLEAN-ROOM CHECKS PASSED`
- **AST audit of `targets/preugschat-1303.5956-tlxf-complexity/verify.py`:** `lines=685 imports=['collections', 'itertools'] floats=[] fnames=[] divs=[]`.
- **Runtime check** (`.venv/bin/python -B -W error -u targets/preugschat-1303.5956-tlxf-complexity/verify.py`, exit `0`):
  - All 15 LTL formulas passed (`OK: all exact checks passed. saw_T4=True saw_not_LI=True saw_not_LC=True`), matching clean-room counts identically (`a`: `|S|=2,|Sf|=2`; `Fa`/`GFa`/`FGa`: `|S|=3,|Sf|=2`; `aUb_abc`: `|S|=5,|Sf|=3, LI=True, LC=False`; `FG_one_b_per_d` & `FG_a_before_b`: `T4=False, LI=False, LC=False`).

## 4. Minor Non-Blocking Nits

1. `TARGET.md:27` and `PROOF.md:45` cite `1303.5956v1.tex:921` for `Theorem~\ref{thm:tlne}`; in the extracted source `thm:tlne` is at `1303.5956v1.tex:898–911` (line `921` is inside the proof of `lem:has-pattern2`).
2. `verify.py:16–18` docstring mentions *"a pure (not LI) and a pure (not LC) example with no (T4)"*; the actual 15 formulas contain `(T4=True, LI=True, LC=False)` (`aUb_abc`) and `(T4=False, LI=False, LC=False)` (`FG_one_b_per_d`, `FG_a_before_b`). No impact on correctness.
3. For completeness, `PROOF.md:214` / Section 6 assumes nonempty $A$ (if $A=\emptyset$, $A^\omega=\emptyset$ is trivially definable in $\mathrm{TL}[\mathsf{X}, \mathsf{F}]$).
