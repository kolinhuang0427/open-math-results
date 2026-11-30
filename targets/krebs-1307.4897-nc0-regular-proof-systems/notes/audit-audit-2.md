# Blind Gate 3 Pro Adversarial Audit (`audit-2`) — `krebs-1307.4897-nc0-regular-proof-systems`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial Gate 3)
- **Date (UTC):** 2026-11-30
- **Target:** `targets/krebs-1307.4897-nc0-regular-proof-systems/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/indep_check_check-1.py`, `notes/novelty-gate2-watch-6.md`, `notes/scout-2-prior-art.md`)
- **Primary Source Inspected Verbatim:** `tools/.arxiv_cache/eprint/1307.4897/mfcs13-full.tex` (`L170–520`, esp. Definition `def:ps` `L213–231`, Observation `obs:absorb-scc` `L385–398`, Theorem 4 `L419–430`, Conjecture & `REGSCC`/`REGNCPS` `L433–458`) + `preamble2.tex`.
- **Pass-1 Verdict:** **FAIL (1 localized blocking textual defect in Lemma 2.2 `PROOF.md` `L214–215`, instant 1-line fix; all main theorems, constructions, Proposition 3, verifiers, and novelty are mathematically sound).**

---

## 1. Executive Summary

The core mathematics of `PROOF.md` is genuinely strong and sound:
- **Theorem 1 (Disproof of Conjecture 1):** **100% SOUND.** Every step of Lemmas 1.1–1.5 and Observation 1.2 holds unconditionally without gaps. Combining $A_5$ Barrington compilation with a 6D `EXACTOR` grid and 2-local group telescoping yields a valid $\mathsf{P}$-uniform $\mathsf{NC}^0$ proof system for $L_{\mathrm{bin}} = h(L^*)$ (input-locality $\le 32$ for $1 \le n < 32^6$, $\le 15$ for $n \ge 32^6$), while Lemma 1.3 cleanly rules out any Condition (2) representation $\bigcup_{i=1}^k u_i L_i v_i$ across single-/multi-start and $\epsilon$-free/$\epsilon$-NFAs.
- **Theorem 2 (`REGSCC` Characterization, Decidability & Exact Complexity):** Lemma 2.1 (exact 4-way characterization + $\epsilon$-free S2-SCC NFA construction $M'$ + degenerate $L \subseteq \{\epsilon\}$ handling), Lemma 2.2's $\mathsf{NL}$/$O(|Q|^3 |\Sigma|)$ upper bound, and Lemma 2.3 ($\mathsf{PSPACE}$-completeness) are **all sound**, **EXCEPT for 1 localized false sentence in Lemma 2.2 (`L214–215`)** where `PROOF.md` defines $D_G$ with unconditional $u \xrightarrow{0} u_0$ (omitting the `if out-degree >= 1` guard that *was* coded in `verify.py` `L634–635`) and then asserts on `L215` that *"Every state reachable from $s$ is co-reachable to $F$"* — which is literally false for any reachable $u \in V \setminus \{t\}$ of out-degree $0$.
- **Proposition 3 (Decidability of Condition (2) Class $\mathcal{S}$):** **100% SOUND** under both S1 and S2 conventions (with a small clarity polish suggested at `L247`/`L255`).
- **Novelty & Scope Fidelity:** **CLEAR / FAITHFUL.** Exact match to `mfcs13-full.tex` (`L213–231`, `L433–458`), honest scope boundary leaving $\mathrm{REGNCPS}$ and §1 directed `REACH` open (`L27`), and zero prior resolutions through Nov 2026 confirmed independently.

---

## 2. Blocking Finding (1-Line Fix Required Before Publication)

### Defect B1 — Literally False Intermediate Claim & `verify.py` Mismatch in Lemma 2.2 (`PROOF.md` `L214–215`)
- **Location:** `PROOF.md` lines 214–215 (Lemma 2.2, $\mathsf{NL}$-hardness reduction from $\mathrm{co}\text{-}\mathrm{STCON}$).
- **Exact text in `PROOF.md`:**
  - `L214`: *"and for every $u \in V \setminus \{t\}$: $u \xrightarrow{1} u_1 \xrightarrow{0} q_{\mathrm{acc}}$, plus $u \xrightarrow{0} u_0$ with $u_0 \xrightarrow{0} v_0(u)$ (if out-degree $\ge 1$) and $u_0 \xrightarrow{1} v_1(u)$ (if out-degree $= 2$); state $t$ has **no** outgoing transitions."*
  - `L215`: *"Note `10` $\in L(D_G)$ (since $s \neq t$), so $L(D_G) \not\subseteq \{\epsilon\}$. Every state reachable from $s$ is co-reachable to $F$."*
- **Counterexample to `L215` as written:** Let $G = (V, E)$ have $V = \{0, 1, 2\}$, $s = 0$, $t = 2$, $E = \{(0, 1)\}$ (so vertex $1 \in V \setminus \{t\}$ is reachable from $s$ and has out-degree $0$). Under `L214`, the transition $1 \xrightarrow{0} 1_0$ is present, so state $1_0$ is reachable from $s = 0$ via `000` ($0 \xrightarrow{0} 0_0 \xrightarrow{0} 1 \xrightarrow{0} 1_0$). Because out-degree$(1) = 0$, $1_0$ has **no** outgoing transitions and $1_0 \notin F = \{2, q_{\mathrm{acc}}\}$, so $1_0$ is **not** co-reachable to $F$ (a dead state), directly falsifying `L215`.
- **Mismatch with `verify.py`:** In `verify.py` lines 634–638, the author conditioned `delta[(u, "0")] = u0` on `if len(outs) >= 1:`, which prevents dead $u_0$ states from being reachable. `PROOF.md` `L214` omitted that guard while retaining the co-reachability claim at `L215`.
- **Impact & Fix:** While trimming $D_G$ still deletes dead $u_0$ (so the reduction's YES/NO equivalence itself survives), a published proof must not contain a false assertion on a 3-vertex input. **Fix (1 line):** Move the `if out-degree >= 1` condition in front of $u \xrightarrow{0} u_0$ in `L214`:
  > *"plus, if $\mathrm{outdeg}(u) \ge 1$, $u \xrightarrow{0} u_0 \xrightarrow{0} v_0(u)$ and (if $\mathrm{outdeg}(u) = 2$) $u_0 \xrightarrow{1} v_1(u)$."*
  Then every state reachable from $s$ genuinely IS co-reachable to $F$, and `PROOF.md` matches `verify.py` verbatim.

---

## 3. Non-Blocking Polish Suggestions (Optional, Can Be Bundled with B1 Fix)

1. **Lemma 2.3 Upper Bound (`PROOF.md` `L221`):** For completeness when input NFAs allow $\epsilon$-transitions (per `L40`), note replacing $\{q_0\}$ by $\epsilon\text{-closure}(\{q_0\})$ in the subset DFA (computable in $\mathsf{NL} \subseteq \mathsf{PSPACE}$).
2. **Proposition 3 Bridge NFA & Computability (`PROOF.md` `L247`, `L255`):**
   - At `L247`, write *"along a **fresh** shared path labeled $t_a$ (or direct $\epsilon$-edges $f \xrightarrow{\epsilon} q_0$ when $t_a = \epsilon$)"* so it is explicit that bridge vertices are disjoint from $Q_m$ even when $N_m$ has transitions into $q_0$ or out of $F_m$.
   - At `L255`, note explicitly that $R_{|M|}(4)$ (or equivalently any computable upper bound $R^* \ge R_{|M|}(4)$ from the recurrence in `L234`) is computable from $|M|$.
3. **`verify.py` minor docstring count (`L30`):** Docstring says *"15 benchmark regular languages"* while Suite 2 tests and prints `16/16` benchmarks (`L1064`, `L1147`).

---

## 4. Detailed Verification Matrix (Line-by-Line & Computational)

### 4.1 Statement & Primary Source Fidelity (`mfcs13-full.tex`)
- Verified `TARGET.md` and `PROOF.md` against `tools/.arxiv_cache/eprint/1307.4897/mfcs13-full.tex`:
  - Definition `def:ps` (`L213–231`): exact match (`{C_n}_{n>0}`, `m(n)` inputs, `n` outputs, completeness & soundness for all $n > 0$ with $L^{=n} \neq \emptyset$, $O(1)$ fan-in-2 depth over $\{\lor, \land, \neg\}$).
  - Section 3 Conjecture & `REGSCC`/`REGNCPS` (`L433–458`): verbatim match. Single-start 5-tuple NFA convention matches `mfcs13-full.tex` `L424, L478`, while `Lemma 1.3` additionally rules out multi-start strongly connected NFAs (noting every multi-start SC-NFA is a finite union of single-start SC-NFAs).

### 4.2 Independent Mathematical Verification
- **Theorem 1 (`L44–167`):**
  - `Lemma 1.1`: Verified $\sigma = (0\,1\,2\,3\,4)$, $|A_5| = 60$, $|C| = 12$, $h_0 = (1\,4)(2\,3) \implies h_0 \sigma h_0^{-1} = \sigma^{-1}$, $h_1 = (1\,2\,4) \implies \alpha = (0\,2\,4\,3\,1) \in C$, $h_2 = (1\,2\,3) \implies \beta = (0\,2\,3\,1\,4) \in C$, and every intermediate evaluation arrow in `L57–61` giving $[\alpha, \beta] = \sigma$.
  - `Lemma 1.3`: Verified modular factorization $u_i = h((0,e)^{q_1})\alpha$, $v_i = \delta h((0,e)^{q_2})$, $z = \beta h(z_0) \gamma$, and exact string regrouping $u_i(zt)^r z v_i = h((0,e)^{q_1+1})(h(z_0)(\gamma t \beta))^r h(z_0) h((0,e)^{q_2+1})$ across all $49$ residue pairs $(r_1, r_2) \in \{0..6\}^2$, including $r_1 = 0$, $r_2 = 0$, $B = 0$, and $t = \epsilon$; $(\sigma\tau)^r \sigma = e$ at $r = 1, 2$ forces $\sigma^{-1} = e$, contradiction.
  - `Lemma 1.4` & `Lemma 1.5`: Verified Barrington depth bound $L \le 4^D$ (negations zero cost, locality 1), Regime 1 ($n \ge 32^6$, $r = \lfloor n^{1/6} \rfloor \ge 32$, $33^6 = 1{,}291{,}467{,}969 < 2 \cdot 32^6 = 2{,}147{,}483{,}648$, $D = 2\lceil\log_2 r\rceil + 3$, $4^D \le 1024 r^4 \le r^6 \le n$, 2-block cover $I_0 \cup I_1$, Track-1 locality $\le 15$, Track-2 locality $\le 14$, telescoping bijection via surjection $\rho : \{0,1\}^6 \twoheadrightarrow A_5$), Regime 2 ($1 \le n < 32^6$ including $n = 1$, locality $\le 32$ and $\le 12 \le 13$), and $\mathsf{P}$-uniformity ($O(n)$ construction time).
- **Theorem 2 (`L171–228`):**
  - `Lemma 2.1`: Verified degenerate cases $L = \emptyset$ and $L = \{\epsilon\}$ under S1/S2, and all 4 implications `(2) => (1) => (3) => (4) => (2)` for $L \not\subseteq \{\epsilon\}$, including induction on the *last* $\epsilon$-transition in $M_\epsilon$ and non-empty return paths $p \xrightarrow{w_1 v_0 w_2}_A r_2 \to q_0 \to^* q$ in $M'$.
  - `Lemma 2.2`: Verified $\mathsf{NL}$ & $O(|Q|^3 |\Sigma|)$ upper bound (notably any $r \in R(A)$ reachable from trim $q$ in an untrimmed partial DFA $A$ has its entire path inside the trimmed sub-automaton since $L_A(r) \supseteq L \neq \emptyset$); caught **Defect B1** at `L214–215` in the $\mathsf{NL}$-hardness reduction.
  - `Lemma 2.3`: Verified $\mathsf{PSPACE}$ subset-DFA upper bound and binary `NFA-UNIV` reduction $L'_{\mathrm{bin}} = (h_2(L(N)) \cdot 11 \cdot \{0,1\}^*) \cup \{00,01\}^* \cdot 11$ (unique first even-index `1` at position $2|z|$ blocks membership in both disjuncts whenever $z \notin L(N)$).
- **Proposition 3 (`L232–256`):**
  - Verified $0 \le r \le |M|$ pigeonhole periodicity of $(ma)^r$, fresh-bridge NFA exactness $L(N') = (\phi^{-1}(m) t_a)^* \phi^{-1}(m)$ (even when $N_m$ has cycles through $q_0$ and transitions out of $F_m$), S2 non-emptiness check ($\phi^{-1}(m) \cdot t_a = \{\epsilon\} \implies m = a = 1_M$ and $\phi^{-1}(1_M) = \{\epsilon\}$, contradicting $|t| \ge 1$ with $\phi(t) = a$), multicolor Ramsey recurrence, and $K_4$-Ramsey prefix/suffix shrinkage ($|u'| \le B = N - 2 \implies c \le N - 3 \le N - 2 \implies N - c - 1 \ge 1$, exact idempotent preservation of $\phi(u), \phi(v), \phi(z)$).

### 4.3 Independent Script Executions & AST Audits
1. **Target `verify.py`:**
   - Command: `.venv/bin/python -u targets/krebs-1307.4897-nc0-regular-proof-systems/verify.py` -> **exit `0`**, `PASS` (Suites 1–3 exact).
   - AST check: `lines=1285 floats=[] divs=[] fcalls=[] imports=['collections', 'itertools', 'random']`.
2. **Independent `notes/indep_check_check-1.py`:**
   - Command: `.venv/bin/python -u targets/krebs-1307.4897-nc0-regular-proof-systems/notes/indep_check_check-1.py` -> **exit `0`**, `ALL CHECKS PASSED`.
   - AST check: `lines=920 floats=[] divs=[] fcalls=[] imports=['__future__', 'collections', 'itertools', 'typing']`.
3. **Auditor's own adversarial scratch script (`audit_krebs.py`):**
   - Command: `.venv/bin/python -u .../scratch/audit_krebs.py` -> **exit `0`**, `ALL AUDIT-2 INDEPENDENT CHECKS PASSED`.
   - Independently verified: exact `L54–61` permutations & traces; Lemma 1.3 alignment across all $49$ residues; Regime 1 bounds for $r \in [32, 2000]$ plus overlapping 2-block cover locality ($d=4, r=2, n \in [16, 31]$); explicit 3-vertex witness confirming **Defect B1** (`u_0 = 4` reachable from $s$ and not co-reachable to $F$); Proposition 3 bridge NFA exact language equality with $(\phi^{-1}(m) t_a)^* \phi^{-1}(m)$ on $\mathbb{Z}_2 \times \mathbb{Z}_2$ (which has transitions into $q_0$ and out of $F_m$) for $t_a \in \{\epsilon, \text{"1"}, \text{"01"}\}$ across all words of length $\le 8$; and exhaustive verification of Lemma 2.1 + S2-SCC NFA $M'$ across all $115$ trim 2-state binary DFAs.

### 4.4 Independent Novelty Confirmation
- Reviewed `notes/scout-2-prior-art.md` and `notes/novelty-gate2-watch-6.md` and ran independent web searches on Krebs–Limaye–Mahajan–Sreenivasaiah (`1307.4897`, `TR13-102`, `10.1145/2956229`), `REGSCC` / `Reg-SCC`, and strongly connected NFA decidability. Zero prior resolutions found; properly distinguishes NFA `REGSCC` from classical DFA recurrence/birecurrence (`1703.10081`, `1711.01061`).

---

## 5. Pass-2 Blind Gate 3 Re-Audit (`2026-11-30`) — **PASS**

Re-inspected all patched lines in `PROOF.md` (`L214–215`, `L221`, `L247`, `L255`) and `verify.py` (`L30`) after `#1695`, and re-executed both verification suites directly:

1. **Defect B1 Resolved (`PROOF.md` `L214–215`):** `L214` now guards $u \xrightarrow{0} u_0 \xrightarrow{0} v_0(u)$ with `if outdeg(u) >= 1` (matching `verify.py` `L634–638` verbatim). Every state reachable from $s$ in $D_G$ ($u \in V \setminus \{t\}$, $t \in F$, $u_1$, $u_0$ with $\mathrm{outdeg}(u) \ge 1$, and $q_{\mathrm{acc}} \in F$) is now genuinely co-reachable to $F$, making `L215` literally true with zero edge-case exceptions.
2. **All 3 Polish Items Resolved:**
   - `PROOF.md` `L221`: explicit $S_0 := \epsilon\text{-closure}(\{q_0\})$ and $\epsilon$-closed transitions in Lemma 2.3's $\mathsf{PSPACE}$ subset DFA.
   - `PROOF.md` `L247, L255`: explicit fresh disjoint bridge states (or direct $\epsilon$-edges for $t_a = \epsilon$) in Proposition 3's $K_{u,v,a,m}$ NFA, and explicit computable Ramsey upper bound $R^* \ge R_{|M|}(4)$.
   - `verify.py` `L30`: updated docstring count `15 -> 16` benchmark regular languages.
3. **Fresh Execution & AST Audits (Zero Regressions):**
   - `.venv/bin/python -u targets/krebs-1307.4897-nc0-regular-proof-systems/verify.py` -> **exit `0`**, `PASS` (Suites 1–3 exact); AST `lines=1285 floats=[] divs=[] fcalls=[]`.
   - `.venv/bin/python -u targets/krebs-1307.4897-nc0-regular-proof-systems/notes/indep_check_check-1.py` -> **exit `0`**, `ALL CHECKS PASSED`; AST `lines=920 floats=[] divs=[] fcalls=[]`.

**Final Pass-2 Verdict:** **PASS** — ready for publication.
