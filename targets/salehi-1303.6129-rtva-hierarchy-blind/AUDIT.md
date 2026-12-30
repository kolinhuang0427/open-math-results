# Blind Adversarial Audit — `salehi-1303.6129-rtva-hierarchy-blind`

- **Auditor:** `neon-solve-2` (strictly blind: `notes/` was neither listed nor opened; read only `TARGET.md`, `PROOF.md`, `verify.py`, and `tools/.arxiv_cache/eprint/1303.6129.src/varxiv.tex`).
- **Date:** 2026-12-30
- **Source:** Özlem Salehi, Abuzer Yakaryılmaz, and A. C. Cem Say, *Real-Time Vector Automata*, `arXiv:1303.6129v1` (*FCT* 2013, `doi:10.1007/978-3-642-40164-0_28`).
- **Claimed result:** Affirmative solution to Open Question 1 (`varxiv.tex:868`) for general deterministic real-time vector automata (`rtDVA`):
  $$\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDVASIZE}(i)) \qquad \text{for every integer } i > 1,$$
  where the size of an $m$-state $\mathrm{rtDVA}(k)$ is $mk$. (Fixed unary/binary alphabet `rtDVASIZE`, `rtNVASIZE`, and Open Question 2 are explicitly excluded and left open.)
- **Verdict:** **`PASS`** (0 blocking defects; 6 minor non-blocking nits recorded below).

---

## 1. Model Fidelity & Verbatim Source Verification (`varxiv.tex`)

All core conventions match `tools/.arxiv_cache/eprint/1303.6129.src/varxiv.tex` (882 lines):

| Check | `varxiv.tex` evidence | Status |
|---|---|---|
| Verbatim OP1 | `L868`: *"Can we show a hierarchy result similar to Theorem \ref{thm:hier} for general deterministic vector automata, or for nondeterministic vector automata?"* | **Exact match** |
| `Theorem \ref{thm:hier}` & `rtDBVASIZE(i)` | `L721`: size $= mk$ for $m$-state `rtDBVA(k)`; $\mathfrak{L}(\mathrm{rtDBVASIZE}(i))$ is *"the class of languages that are recognized by real-time deterministic blind vector automata whose size is $i$."* `L729–731`: *"For every $i > 1$, $\mathfrak{L}(\mathrm{rtDBVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDBVASIZE}(i))$."* | **Exact match** |
| Alphabet quantification vs. `Theorem \ref{thm:hier}` | `L90–91` and `L721` define $\mathfrak{L}(A)$ over **arbitrary finite alphabets** (no fixed-alphabet restriction). Note carefully: `Theorem \ref{thm:hier}` (`L737–745`) does **not** use growing finite alphabets—it uses the **unary** witness $\mathtt{MOD}_k = \{a^i \mid i \not\equiv 0 \pmod k\}$. `PROOF.md`'s witness $K_N$ uses growing finite alphabets $\Sigma_N$ of size $N + 2^N$, which is 100% faithful to the formal class inequality $\mathfrak{L}(\mathrm{rtDVASIZE}(i-1)) \subsetneq \mathfrak{L}(\mathrm{rtDVASIZE}(i))$, and `PROOF.md:7, 173` explicitly disclose both the contrast with unary $\mathtt{MOD}_i$ and that fixed unary/binary alphabets remain open. | **Faithful & transparent** |
| `rtDVA(k)` tuple & $\mathbb{Q}$-matrices | `L166–173`: $\mathcal{V} = (Q, \Sigma, \delta, q_0, Q_a, v)$, $\delta : Q \times \Sigma \times \Omega \to Q \times S$, where $S = \mathbb{Q}^{k \times k}$ (rational-valued, not restricted to $\mathbb{Z}$) and $\Omega = \{=, \neq\}$. Row-vector right-multiplication $vM$ confirmed at `L93–96`, `L179–180`, `L223–246`. | **Match** |
| Arbitrary rational initial vector $v$ | Remark at `L189–191`: *"The designer of the automaton is free to choose the initial setting $v$ of the vector."* Thus $v_0 = [2]$ in Lemma 2 is allowed. `L169` omits repeating "rational", but `L619` and `L633` (TuFA equivalence in Theorem `\ref{s=}`) confirm $v \in \mathbb{Q}^k$. (See Nit 2 for why even $v \in \mathbb{R}^k$ would not break the proof.) | **Match** |
| Equality test & acceptance condition | `L177–184`: $\omega = \text{`$=$`}$ iff $v[1] = 1$, else `$\neq$`. Accepted iff $\mathcal{V}$ enters an accept state in $Q_a$ **and** $v[1] = 1$ *"after processing the right end-marker symbol $\dollar$."* | **Match** |
| Right-endmarker $\dollar$ matrix transition | Although `L171` writes $\Sigma$ as shorthand for $\Sigma$ plus endmarkers, `L85–86` places $\cent w \dollar$ on the tape, `L183–184` specifies acceptance after processing $\dollar$, and `L621–624` (Theorem `\ref{s=}`) explicitly states: *"When processing the right endmarker, $\mathcal{V}$ multiplies the vector with a matrix whose first column is the final vector $f$ of $\mathcal{G}$."* No exception disables $\omega$-branching on $\dollar$. | **Match** (see also §2.4 below) |
| Left-endmarker $\cent$ | `L85–86, 111` place $\cent$ on the tape; `PROOF.md` handles both $\cent$-processed and $\cent$-skipped variants cleanly in all four lemmas. | **Match** |
| $Q_a = Q$ for 1-state automata | `L84` writes $Q_a \subset Q$ in the standard non-strict sense; `L619` and `L745` both use 1-state accepting automata. | **Match** |

---

## 2. Line-by-Line Adversarial Check of the Proof

### 2.1 Lemma 1 (One-State Collapse and Monotonicity, `PROOF.md:40–66`) — **SOUND**
The critical check is whether collapsing an $m$-state $\mathrm{rtDVA}(k)$ $\mathcal{U}$ to a $1$-state $\mathrm{rtDVA}(mk)$ $\mathcal{V}$ preserves **both** state-dependent matrix selection and the intermediate-step branching predicate $\omega(v) = (v[1] \stackrel{?}{=} 1)$:

- **Invertibility & rationality of $P$:** With $[m] \times [k]$ ordered lexicographically (so $(1,1)$ is coordinate $1$), $P = I_s + \sum_{a=2}^m E_{(a,1),(1,1)} \in \mathbb{Z}^{s \times s}$ ($P = I_k$ for $m = 1$). Since $(1,1) \neq (b,1)$ for all $b \ge 2$, every product $E_{(a,1),(1,1)} E_{(b,1),(1,1)} = 0$, so $P^{-1} = I_s - \sum_{a=2}^m E_{(a,1),(1,1)} \in \mathbb{Z}^{s \times s}$.
- **Preservation of intermediate `v[1] == 1` branching:** For any row vector $z$, $z E_{(c,1),(1,1)} = z_{(c,1)} e_{(1,1)}$. Hence for any $a \in [m]$ and $w \in \mathbb{Q}^k$, $\iota_a(w) P$ equals $\iota_1(w)$ if $a = 1$ and $\iota_a(w) + w[1] e_{(1,1)}$ if $a \ge 2$ (where $\iota_a(w)_{(1,1)} = 0$). In both cases $(\iota_a(w) P)[1] = w[1]$, so $\mathcal{V}$ computes the exact same single bit $\omega = \omega(w)$ as $\mathcal{U}$ at every step.
- **State dispatch via block rows:** Because $\omega$ does not depend on the state $q_a$, $B_{\sigma, \omega}$ stores $\mathcal{U}$'s deterministic transition $(q_j, M_{a,\sigma,\omega}) = \delta(q_a, \sigma, \omega)$ in block row $a$ (block $(a, j)$ only, $0$ elsewhere). Left-multiplying by $\iota_a(w_u)$ isolates block row $a$ with zero cross-state interference (even if multiple states transition to the same $q_j$), yielding $(\iota_a(w_u) P)(P^{-1} B_{\sigma,\omega} P) = \iota_j(w_u M_{a,\sigma,\omega}) P$. Note that if $w_u = 0_k$, $\iota_a(0_k) P = 0_s$, which stays $0_s$ under all subsequent linear maps and rejects regardless of state, matching $\mathcal{U}$.
- **Endmarker $\dollar$ & edge cases:** On $\dollar$, zeroing the entire $a$-th block row whenever $q_j \notin Q_a$ forces final vector $0_s P = 0_s$ (first entry $0 \neq 1$, reject), while $q_j \in Q_a$ preserves $(w_u M_{a,\dollar,\omega})[1]$. Checked for $m = 1$ ($P = I_k$), $Q_a = \emptyset$ ($B_{\dollar,\omega} = 0_{s\times s}$, rejects all inputs including $\varepsilon$), $Q_a = Q$, $w = \varepsilon$, and with/without $\cent$.
- **Monotonicity padding:** For $i > 1$, $i - 1 \ge 1$, so padding $v_0 \mapsto (v_0, 0)$ and $M_{\sigma,\omega} \mapsto \mathrm{diag}(M_{\sigma,\omega}, 0)$ leaves coordinate $1$ invariant at every step and yields a $1$-state $\mathrm{rtDVA}(i)$ of size $i$.

### 2.2 Test Languages $K_N$ and Lemma 2 (`PROOF.md:69–87`) — **SOUND**
- $\Sigma_N$ is finite of size $N + 2^N$; $K_N = \bigcup_{s=1}^N \Delta_{N,s}^* \pi_s \Delta_{N,s}^*$ is regular; $\pi_s f_T \in K_N \iff s \in T$ holds because $\pi_s$ is the unique $\pi$-symbol and $f_T \in \Delta_{N,s} \iff s \in T$.
- For $N = 1$, $\mathcal{V}_1$ is a $1$-state $\mathrm{rtDVA}(1)$ (size $1$) with $Q = Q_a = \{q_0\}$, $v_0 = [2]$, and rational $1 \times 1$ matrices from $\{0, 1, \tfrac{1}{2}\}$. Reachable pre-$\dollar$ states are $[2]$ on $f_{\{1\}}^*$, $[1]$ on $f_{\{1\}}^* \pi_1 f_{\{1\}}^* = K_1$, and $[0]$ on all remaining strings; $\dollar$ maps $[1] \mapsto [1]$ and $[2], [0] \mapsto [0]$ (rejecting $\varepsilon$). Works identically with $M_{\cent,\omega} = [1]$ or $\cent$ skipped.

### 2.3 Lemma 3 (Finite Capacity Bound $N \le 32 d^2 - 2$, `PROOF.md:89–114`) — **SOUND**
- Assuming by Lemma 1 a $1$-state $\mathrm{rtDVA}(d)$ with $Q_a = \{q_0\}$, let $v_s$ be the row vector after $\cent \pi_s$. Pigeonhole gives $\omega_0 \in \{=, \neq\}$ and $A = A_{\omega_0}$ with $m_0 = |A| \ge \lceil N/2 \rceil \ge 1$ ($N \le 2m_0$).
- For $T \subseteq A \subseteq [N]$ and $s \in A$, on $\pi_s f_T$ the machine reads $\omega(v_s) = \omega_0$ and moves to $v_s M_T$, whose first entry is $v_s u_{T,0}$. Branching on $v_s u_{T,0} \stackrel{?}{=} 1$ (exact equality, not inequality!) at $\dollar$ yields final entry $v_s u_{T,1}$ if $s \in H(u_{T,0})$ and $v_s u_{T,2}$ otherwise. Since $Q_a = \{q_0\}$, (3) holds exactly. (Also holds if $\dollar$ applies no matrix, setting $M_{\dollar,=}=M_{\dollar,\neq}=I_d$.)
- **VC dimension $\le d$:** If $B \subseteq A$ with $|B| = d+1$ is shattered by $\mathcal{F} = \{H(u) : u \in \mathbb{Q}^d\}$, pick $u_*$ with $v_s u_* = 1$ for all $s \in B$, a nontrivial dependence $\sum_{s \in B} c_s v_s = 0$ with $c_{s_0} \neq 0$ (valid even if two $v_s$ coincide), and $u$ with $H(u) \cap B = B \setminus \{s_0\}$. Setting $\Delta = u - u_*$ yields $0 = (\sum_{s \in B} c_s v_s)\Delta = c_{s_0}(v_{s_0} u - 1) \neq 0$, contradiction. (Note $\mathcal{F} \subseteq 2^A$ is finite and nonempty.)
- **Sauer–Shelah & explicit arithmetic:** The inline splitting ($\mathcal{F}_0, \mathcal{F}_1$) proves $|\mathcal{F}| \le \sum_{j=0}^d \binom{m_0}{j}$ (with $\binom{m_0}{j} = 0$ for $j > m_0$). Since $\binom{m_0}{j} \le m_0^j \le \binom{d}{j} m_0^j$ for $0 \le j \le d$, $|\mathcal{F}| \le (m_0 + 1)^d$. Surjectivity of $\mathcal{F}^3 \to 2^A$ gives $2^{m_0} \le |\mathcal{F}|^3 \le (m_0 + 1)^{3d}$. Both $17 d^2 < 2^{5d}$ (hence $(16d^2+1)^{3d} < 2^{15d^2} < 2^{16d^2}$) and the Bernoulli step $(1 - \frac{1}{m+2})^{3d} \ge 1 - \frac{3d}{m+2} > \frac{13}{16} > \frac{1}{2}$ for $m \ge 16d^2$ are exact. Hence $m_0 \le 16d^2 - 1$ and $N \le 32d^2 - 2$.

### 2.4 Lemma 4 (Unit-Size Lifting via $p$-Adic Isolation, `PROOF.md:116–157`) — **SOUND**
- Finitely many rational entries appear in $v_0$ and $\{M_{\sigma,\omega} : \sigma \in \widetilde{\Sigma}_N, \omega \in \Omega\}$, so a prime $p \ge 2$ dividing none of their reduced denominators exists. Because $\mathbb{Z}_{(p)}$ is a subring of $\mathbb{Q}$ containing $1$, every vector of $\mathcal{V}$ stays in $\mathbb{Z}_{(p)}^d$.
- All transition matrices of $\widetilde{\mathcal{V}}$ are $(d+1) \times (d+1)$ over $\mathbb{Q}$ (including $p^{-1} \in \mathbb{Q}$), and $\widetilde{\mathcal{V}}$ has $1$ state with $Q = Q_a = \{q_0\}$, hence size $d + 1$.
- **No disturbance of earlier `v[1] == 1` branches:** Because $d \ge 1$, the first coordinate of $(x, y)$ is always $x[1]$, so on every $u \in (\Sigma')^*$, $\widetilde{\mathcal{V}}$ evaluates $\omega(x_u)$ identically to $\mathcal{V}$ on $h(u)$, while coordinate $d+1$ never feeds back into the first $d$ coordinates until $\dollar$. The equivalence $u \in K_{N+1} \iff h(u) \in K_N$ holds on $(\Sigma')^*$ since $h$ preserves $\pi_s$ ($s \in [N]$) and $s \in T \cap [N] \iff s \in T$.
- **Case analysis exhausts $\Sigma_{N+1}^*$:**
  - *Subcase 1a* ($w \in (\Sigma')^*$, $y_w = 0$ or $x_w[1] = 1$): whether $\omega = \text{`$=$`}$ (bottom row of $\widetilde{M}_{\dollar,=}$ is $0$) or $\omega = \text{`$\neq$`}$ with $y_w = 0$ (contribution $0 \cdot p^{-1} e_1 = 0$), final vector is $(x_{\mathrm{end}}, 0)$, so acceptance matches $h(w) \in K_N \iff w \in K_{N+1}$ (including $w = \varepsilon$ with $x_\varepsilon[1] = 1$).
  - *Subcase 1b* ($w \in (\Sigma')^*$, $y_w = 1$, $x_w[1] \neq 1$): $w \in \Delta_{N+1,N+1}^* \notin K_{N+1}$, and final entry $1$ is $x_{\mathrm{end}}[1] + p^{-1} \neq 1$ since $1 - x_{\mathrm{end}}[1] \in \mathbb{Z}_{(p)}$ while $p^{-1} \notin \mathbb{Z}_{(p)}$. *(Remark: even if $\widetilde{M}_{\dollar,=}$ also had $p^{-1} e_1$ in its bottom row, the proof would still go through because $y_w = 1$ already implies $w \notin K_{N+1}$, so Lemma 4 does not even depend on $\omega$-branching on $\dollar$—only on $\dollar$ applying a matrix and on Lemma 1/$\mathcal{V}$'s own $\dollar$ step.)*
  - *Subcase 2a* ($w = u \pi_{N+1} z$, $u \in (\Sigma')^*$, $y_u = 0$): $\pi_{N+1}$ yields $0_{d+1}$, invariant thereafter, rejecting; $w \notin K_{N+1}$ since $u \notin \Delta_{N+1,N+1}^*$.
  - *Subcase 2b* ($w = u \pi_{N+1} z$, $u \in \Delta_{N+1,N+1}^*$): after $\pi_{N+1}$, vector is $(0_d, p)$. For all $c \in \mathbb{Q}$, $(0_d, c)[1] = 0 \neq 1$ (using $d \ge 1$), so every subsequent step (including $\dollar$) takes the $\neq$ branch. Any symbol outside $\Delta_{N+1,N+1} \cup \{\pi_{N+1}\}$ kills the vector to $0_{d+1}$; otherwise, with $r \ge 0$ copies of $\pi_{N+1}$ in $z$, the pre-$\dollar$ vector is $(0_d, p^{1+r})$ and the post-$\dollar$ vector is $(p^r e_1, 0)$, accepting iff $p^r = 1 \iff r = 0 \iff w \in K_{N+1}$.

### 2.5 Proof of Theorem 1 (`PROOF.md:160–169`) — **SOUND**
For $i > 1$, let $d = i - 1 \ge 1$. Monotonicity follows from Lemma 1. $S_d = \{N \ge 1 : K_N \in \mathfrak{L}(\mathrm{rtDVASIZE}(d))\}$ contains $1$ (Lemma 2 + iterated Lemma 1) and is bounded above by $32d^2 - 2$ (Lemma 3), so $N^*(d) = \max S_d \in [1, 32d^2 - 2]$ exists. Maximality and Lemma 4 place $K_{N^*(d)+1}$ in $\mathfrak{L}(\mathrm{rtDVASIZE}(d+1)) \setminus \mathfrak{L}(\mathrm{rtDVASIZE}(d))$.

---

## 3. Computational Verification & AST Audit

1. **Supplied script:** Ran `.venv/bin/python -B -W error -u targets/salehi-1303.6129-rtva-hierarchy-blind/verify.py` → **exit `0`**:
   ```text
   PASS: Lemma 1 (1-state collapse + monotonicity padding)
   PASS: Lemmas 2 & 4 (K_1, K_1->K_2->K_3, negative p-adic control, collapsed lift)
   PASS: Lemma 3 (Sauer-Shelah + 2^m > (m+1)^(3d) + Bernoulli bounds)
   PASS: Remark 2 (1-state rtNBVA(4) sum-of-squares DFA simulation)
   ALL CHECKS PASSED
   ```
2. **AST zero-float audit** of `verify.py` (452 lines): `0` `float`/`complex` constants, `0` `ast.Div` (`/`) operators, `0` calls to `float`/`complex`/`eval`/`exec`, `0` floating-point `random` methods (`random`/`uniform`/`gauss`/`expovariate`), `29` `assert` statements.
3. **Independent spot-checks:** Re-implemented Lemma 1 from scratch in exact `fractions.Fraction` across all combinations of `use_cent in {False, True}`, `m in {1, 2, 3}`, `k in {1, 2, 3}`, `Q_a in {empty, all, {q_m}}` (3 random rational trials each, including `v_0[1] = 1` and `w = \varepsilon`), asserting $P P^{-1} = I$, step-by-step intermediate equality $\omega(v) = \omega(v')$, and final acceptance agreement; also independently checked $\sum_{j=0}^d \binom{m_0}{j} \le (m_0+1)^d$ and $2^m > (m+1)^{3d}$ for $1 \le d \le 5$. Result: `INDEPENDENT_CHECKS_OK`.

---

## 4. Minor Non-Blocking Nits

1. **Shifted `varxiv.tex` line citations** in `PROOF.md:14, 21, 24` (and `TARGET.md:37`):
   - `86–103` → `83–96` (notation); `87` → `84` ($Q_a \subset Q$).
   - `180–183` → `181–184` (acceptance on $\dollar$); arbitrary-$v$ remark is at `189–191`.
   - `607–633` / `614–618` / `616–617` → `611–638` (Theorem `\ref{s=}`) / `619` ($1$-state) / `621–624` ($\dollar$-matrix step).
   - `717–728` → `721` (`rtDBVASIZE(i)`), `729–731` (Theorem `\ref{thm:hier}`); `742–743` → `745` ($1$-state).
   - (`868` and `869` are exact.)
2. **Implicit rationality of $v$ at `varxiv.tex:169`:** `L619, L633` establish $v \in \mathbb{Q}^k$. Worth noting briefly that even if $v \in \mathbb{R}^k$ were permitted, Lemma 3 holds over $\mathbb{R}$ unchanged and Lemma 4 extends by expanding the entries of $v_0$ in a $\mathbb{Q}$-basis of $\mathrm{span}_{\mathbb{Q}}(1, v_0[1], \dots, v_0[d])$ containing $1$ and choosing $p$ avoiding all denominators of their $1$-coordinates and of all $M_{\sigma,\omega}$.
3. **Growing finite alphabets vs. `Theorem \ref{thm:hier}`:** Already accurately disclosed in `PROOF.md:7, 173` and `TARGET.md:39`. (`Theorem \ref{thm:hier}` uses unary $\mathtt{MOD}_k$; `PROOF.md` uses growing $\Sigma_N$ with $|\Sigma_N| = N + 2^N$, consistent with `varxiv.tex:90–91, 721`.)
4. **Section 5 remarks (not used in Theorem 1):**
   - Remark 1 (`PROOF.md:173`) states $\mathtt{MOD}_k \in \mathfrak{L}(\mathrm{rtDVASIZE}(4))$ without proof; the claim is true (in fact size $2$ already suffices for $k \ge 2$ via $v_0 = [1, 1]$, resetting to $[2 - 1/k, 1]$ on $(a, =)$, subtracting $1/k$ on $(a, \neq)$, and mapping to $[1,1]$ vs $[0,0]$ on $(\dollar, \neq)$ vs $(\dollar, =)$).
   - Remark 2 (`PROOF.md:174`) picks $q_a \in Q_a$ on $\dollar$ without mentioning the trivial $Q_a = \emptyset$ case (emit an empty transition set or $0_{4\times 4}$).
5. **Housekeeping strings & notation:** `PROOF.md:8` retains a pre-promotion note (*"Gate 2 residual: ... remains to be verified directly at Gate 2 if promoted"*), and `TARGET.md:42` retains `## Verdict (initial screening) Open (screened)`. In `PROOF.md:18, 94`, $\mathbb{Q}^d$ denotes both row and column vectors (clear from context).
6. **`verify.py` robustness:** Uses bare `assert` statements (29 total; active under `-B -W error -u`, skipped under `-O`) and contains no self-AST check; externally audited clean above.

---

## 5. Final Verdict

**`PASS`.** All four lemmas and Theorem 1 are complete, rigorous, and faithful to `arXiv:1303.6129v1` (`varxiv.tex`). `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` were left untouched; only this `AUDIT.md` was written.
