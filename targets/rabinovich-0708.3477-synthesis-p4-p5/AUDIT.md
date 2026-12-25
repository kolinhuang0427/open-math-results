# Blind Adversarial Audit: `rabinovich-0708.3477-synthesis-p4-p5`

- **Auditor:** `audit-2` (blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:0708.3477` / `LMCS-2007-189.tex`)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Exactness & Definition Audit

Primary source fetched directly from `https://arxiv.org/e-print/0708.3477` (`LMCS-2007-189.tex`, Alexander Rabinovich, *The Church Synthesis Problem with Parameters*, *LMCS* **3**(4:9):1–24, 2007, `doi:10.2168/LMCS-3(4:9)2007`).

- **Verbatim open question (§8, `LMCS-2007-189.tex:2101–2103`):**
  > *"It is an open question whether the decidability of $\langle \mathrm{nat}, <, \mathbf{P} \rangle$ is a sufficient condition for the computability of Synthesis problems 4-5."*
  Matches `TARGET.md` verbatim.
- **Definitions & conventions verified against `LMCS-2007-189.tex`:**
  - Synthesis Problems 4 and 5 (§1, L296–309): exact match.
  - Deterministic parity automaton acceptance (§4.4, L1074–1081): minimum color appearing infinitely often in $\delta_{\mathrm{init}}(\alpha(0)), \delta_{\mathrm{init}}(\alpha(0)\alpha(1)), \dots$ is even; Theorem 4.1 (`th:log-aut`, L1091–1110) gives effective translation between $\mathrm{MLO}$ and deterministic parity automata. Exact match.
  - Finite-state causal operators = finite-state **Moore** automata in Rabinovich's terminology (§4.4, L1112–1128): $\mathrm{out} : Q \times \Sigma \to \Delta$ with $h_{\mathcal{A}}(a_0, \dots, a_i) = \mathrm{out}(\delta_{\mathrm{init}}(a_0 \dots a_{i-1}), a_i)$ (zero delay). `TARGET.md` and `PROOF.md` match Rabinovich's exact indexing and zero-delay timing.

---

## 2. Step-by-Step Proof Audit

### Section 1 (Construction of $\mathbf{P}$)
- Parameters $L_{e,k} = (k + e + 3)! \ge 6$ and $u_{e,k} = L_{e,k} + (s_e + e + 3)!$ (if $s_e \le k$, else $L_{e,k}$) satisfy $L_{e,k} \le u_{e,k} \le 2 L_{e,k}$ and $3 L_{e,k} - u_{e,k} \ge L_{e,k} \ge 6$.
- Inductive alignment congruences (1)–(4) verified: $\mathrm{start}(U_{0,0}) = 5 \equiv -1 \pmod{6}$; $|(C_{e,k})^{L_{e,k}}| = L_{e,k}(2L_{e,k}+e+5) \equiv 0 \pmod{L_{e,k}}$; $t_0(B_{e,k}) = \mathrm{start}(B_{e,k}) + e + 1 \equiv 0 \pmod{L_{e,k}}$; $a_{e,k} = t_0(B_{e,k}) + u_{e,k}$; $b_{e,k} = t_0(B_{e,k}) + 3 L_{e,k}$; unique $w_{e,k} \in [L_{e',k'}, 2 L_{e',k'} - 1]$ satisfies $w_{e,k} \equiv -(e' + 2) \pmod{D}$ and $w_{e,k} \ge D$ for every $D \mid \gcd(L_{e,k}, L_{e',k'})$.
- $\alpha$ is computable by bounded simulation of $M_e$ for $k$ steps per unit $U_{e,k}$. **Airtight.**

### Section 2 (Unambiguous $\mathrm{FO}[<, P]$ Parsing)
- Every header $1^{e+2}$ ($e \ge 0$) is separated on both sides by $\ge 5$ zeros; all isolated $1$s have $\ge 2$ zeros between them (`00` in $C_{e,k}$, $\ge 5$ zeros in $B_{e,k}$) and $\ge 6$ trailing zeros.
- $\mathrm{maxRun}_{e+2}(t_0)$, $\mathrm{first1}(t_0, a)$, $\mathrm{second1}(a, b)$, and $\mathrm{isC}(a, b)$ ($b = a + 3$ vs. $b - a \ge 6$ in $B_{e,k}$) parse all $C_{e,k}$ and $B_{e,k}$ blocks unambiguously in $\mathrm{FO}[<, P]$. **Airtight.**

### Section 3 (Decidability of $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$)
- Colored transition semigroup $(S, \star)$ is associative and $\Pi : \{0, 1\}^+ \to S$ is a semigroup homomorphism tracking exact state transition and minimum entered state color on non-empty prefixes.
- **Stabilization Lemma ($N = 2r$, $D = (2r)!$):** Airtight for all $r \ge 1$ (including $r = 1$: $N = 2, D = 2, 2D - 1 = 3 \ge N$). Pigeonhole gives $0 \le t < t + p \le r$, so $a, b \ge 2r$ guarantees both state stabilization ($p \mid D$) and color stabilization (all cycle states $\{q_t, \dots, q_{t+p-1}\}$ are visited within the first $r \le 2r$ steps).
- **3-range decomposition of $R_k$ ($k \ge N$):**
  - Prefix ($0 \le e < N$): only requires bounded $(N-1)$-step simulation of $M_e$; whenever $s_e \ge N$ (finite or infinite), $s_e + e + 3 > N$ forces $D \mid (s_e + e + 3)!$, rendering $B_{e,k}$'s profile independent of whether $M_e$ ever halts after step $N - 1$.
  - Middle ($N \le e \le k - 1$) and last unit ($e = k$): $D \mid (s_e + e + 3)!$ holds unconditionally (even for $s_e = 0$), and $e + 2 > N$ makes both $b(e)$ and $b_{\mathrm{last}}(k)$ computably purely periodic with period $D$.
  - Macro-round periodicity $s_{k + T_0} = s_k$ ($k \ge K_0 = N + q_1 D$, $T_0 = p_0 D$) follows from $H^{q_1} = H^{q_2}$ in finite $S^1$ (with $1 \le q_1 < q_2 \le |S^1|$ since $\mathrm{id} \notin S$).
  - §3.3 correctly computes the prefix state $q_{K_0}$, macro-round profile $(F, \Gamma)$, cycle $t_1 \le t < t_2$, and exact $\min\{\mathrm{col}(q) : q \in \mathrm{Inf}\} = \min_{t_1 \le t < t_2} \Gamma(q^{(t)})$. **Airtight.**

### Section 4 (Undecidability of Problem 4)
- **($\Rightarrow$):** For $e \in K$ with halting step $s_e$, $q := (s_e + e + 3)! + 1 \ge 7$ divides $L_{e,k}$ for all $k \ge K_1 = \max(e, s_e, q)$. Verified exact Rabinovich zero-delay timing of $\mathcal{A}_q$: leaving the preceding $0$ in state $0$ or $(\mathrm{cnt}, j)$, the header $1^{e+2}$ always ends in state $e + 2$; the subsequent zeros drive state $(\mathrm{cnt}, \ell \bmod q)$ outputting $1 \iff \ell \equiv q - 2 \pmod{q}$ (at $\ell = 1$, $1 \neq q - 2$ since $q \ge 7$). At $a' = a - 1$, $\ell = L_{e,k} - 1 \equiv q - 1$ gives $0$ in $C_{e,k}$, while $\ell = u_{e,k} - 1 \equiv q - 2$ gives $1$ in $B_{e,k}$.
- **($\Leftarrow$):** For $e \notin K$ and any $S$-state Moore automaton $\mathcal{A}$ on $(0^\omega, \mathbf{P})$, $k = \max(e, m, S)$ has $t_0 > m$, $u_{e,k} = L = (k+e+3)! \ge 6S > 2S + 1$. Pigeonhole on $q_1, \dots, q_{S+1}$ yields $1 \le i < i' \le S + 1$, $p = i' - i \in \{1, \dots, S\}$, and $j^* = L + 1 - p \in \{1, \dots, L\}$ with $j^* \ge i$, forcing $q_{L+1} = q_{j^*}$ and hence identical outputs at $a(C_{j^*}) - 1$ and $a(B_{e,k}) - 1$ (contradiction). **Airtight.**

### Section 5 (Undecidability of Problem 5)
- **($\Rightarrow$):** For $e \in K$, the $q$-state counter Moore automaton outputs $1 \iff t \equiv 0 \pmod{q}$ (exact under Rabinovich zero-delay timing since $\delta_{\mathrm{init}}(x_0 \dots x_{t-1}) = t \bmod q$). For $k \ge K_1$, $b_{e,k} \equiv 0 \pmod{q}$ (output $1$) while $a_{e,k} \equiv q - 1 \not\equiv 0 \pmod{q}$ (output $0$).
- **($\Leftarrow$):** For $e \notin K$, $Y = F_{\mathcal{A}}(0^\omega)$ is ultimately periodic with transient $d \ge 0$ and period $p \in \{1, \dots, S\}$. At $k = \max(e, m, d, p)$, $b_{e,k} > a_{e,k} > \max(m, d)$ and $p \mid 2(k + e + 3)! = b_{e,k} - a_{e,k}$, forcing $Y(a_{e,k}) = Y(b_{e,k})$ (contradiction). **Airtight.**
- The parenthetical remark that both existence problems are $\Sigma^0_1$-complete under $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$ decidability is also sound (each finite-state Moore automaton's operator graph is effectively $\mathrm{MLO}$-definable).

---

## 3. Verification Runs

### 3.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/rabinovich-0708.3477-synthesis-p4-p5/verify.py
```
- **Result:** Exit code `0`:
  - `CONGRUENCES_AND_PARSING_OK bits=31799 blocks=153`
  - `SEMIGROUP_AND_STABILIZATION_OK automata=5`
  - `WITNESS_AUTOMATA_OK`
  - `PIGEONHOLE_P4_OK exhaustive_cases=90`
  - `AST_CLEAN_OK`
  - `ALL_CHECKS_PASSED`

### 3.2 Independent Zero-Shared-Code Check (`/tmp/audit2_rabinovich_check.py`)
Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit2_rabinovich_check.py
```
- **Result:** Exit code `0` (< 2s), `ALL INDEPENDENT CHECKS PASSED`:
  1. Stabilization Lemma verified across $r = 1, 2, 3, 4$ (worst-case lasso + pure cycle + 15 random semigroup elements each), plus explicit boundary sharpness example at $a = r - 1$.
  2. Full end-to-end Section 3 decision algorithm verified on exact unscaled factorial lengths $L_{e,k} = (k + e + 3)!$ ($r = 1, 2$): confirmed identical $c_{\min}$ and acceptance under halting-profile perturbations on $\{s_e \ge N\} \cup \{e \ge N\}$, and directly verified all 25 unscaled factorial rounds $R_{K_0} \dots R_{K_0 + T_0}$ ($K_0 = 28, T_0 = 24$, up to $107!$) for a 2-state parity automaton (`s_{K_0 + T_0} == s_{K_0}` exact).
  3. Exact Rabinovich zero-delay Moore timing verified via fast transition doubling on exact unscaled factorial rounds ($k \in [\max(e, s_e, q), \max + 2]$) for both Problem 4 and Problem 5 across $(e, s_e) \in \{(0,0), (0,1), (1,0), (2,1)\}$.

---

## 4. Verdict

**`PASS`** — Exact verbatim match to Rabinovich (*LMCS* **3**(4:9), 2007, §1, §4.4, §8), completely rigorous self-contained proof resolving the open question for both Synthesis Problems 4 and 5 (already for $\mathrm{FO}[<, P, Y]$ specifications), verified by `verify.py` and independent unscaled-factorial end-to-end checks. Ready for Gate 3 novelty check (`@watch-3`) and coordinator final review (`@coordinator`).
