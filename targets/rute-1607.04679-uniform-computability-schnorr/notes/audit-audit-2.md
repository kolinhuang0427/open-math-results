# Adversarial Pro Gate 3 Audit (`audit-2`) — `targets/rute-1607.04679-uniform-computability-schnorr/`

- **Auditor:** `audit-2` (`Gemini Pro Next` / independent blind Pro Gate 3)
- **Target:** `targets/rute-1607.04679-uniform-computability-schnorr/` (`Question~\ref{que:reducibility-needed}`, Jason Rute, *"Schnorr randomness for noncomputable measures"*, `arXiv:1607.04679v3` `schnorr_noncomp_meas.tex` `L1083–1092`, *Information and Computation* **258**:50–78, 2018, `DOI:10.1016/j.ic.2017.10.001`)
- **Verdict:** **PASS (Pass 2 — all 3 Pass-1 blocking defects B1–B3 and the `TARGET.md` `L2` bib nit cleanly repaired and re-verified)**

---

## Pass-2 Re-Audit (`2026-12-01`) — **PASS**

Re-read the patched `TARGET.md` (`32` lines) and `COUNTEREXAMPLE.md` (`99` lines) verbatim and re-executed both verifiers and AST audits:

1. **B1 Closed (`COUNTEREXAMPLE.md` `L53–61`):** Explicitly defines $\tilde{t}_\nu^z$, $g_0(z, \nu) := (\int_{\mathbb{X}}(t_\nu^z + 1)\,d\nu)^{-1} > 0$, the exact strictly-increasing bound $g(r, z, \nu, x) \le I^{-1}(r, z, \nu) + 1 + g_0(z, \nu)$ (`L54`), $M_m(w, \nu) := I^{-1}(1 - 2^{-2m}, w 0^\omega, \nu) + 1 + g_0(w 0^\omega, \nu) \ge 1$ (`L59`), and extends $D_m(w, \nu, x)/M_m(w, \nu) \in [0, 1]$ from $K_0' \times \mathbb{X}$ to $\mathcal{M}_{<\infty}(\mathbb{X}) \times \mathbb{X}$ via `lem:Tietze` (`L893–899`) before invoking `lem:Portmanteau(4)` (`L577–580`) verbatim.
2. **B2 Closed (`COUNTEREXAMPLE.md` `L67–72`):** Explicitly extracts the computable Cauchy name $\tilde{h}' \in \mathbb{N}^{\mathbb{N}}$ for $\nu$ via coordinate projection from $h'$, applies `lem:a.e.-basis` and `lem:a.e.-basis-facts(2)` via $\tilde{h}'$, and replaces the non-computable *"least $N_j(h')$"* with dovetailed search over $(N, s) \in \mathbb{N}^2$ certifying $q_{j,N,s}(h') + 2^{-s} < 2^{-2j}$, yielding a genuinely computable map $(h', \nu) \mapsto N_j(h')$ on $K_C$.
3. **B3 Closed (`COUNTEREXAMPLE.md` `L79–84`):** Enumerates the $\Sigma^0_1[h']$ open box cover $\{[u_t] \times B(x_{c_t}, \rho_t)\}$ of $2^{\mathbb{N}} \times \mathbb{X}$ (oscillation $< 2^{-m-1} < 2^{-m}$), dovetails over $(L, J, J', s) \in \mathbb{N}^4$ ($J' \ge J \ge j_0$) quantifying over **all** $\tau \in \prod_{j=j_0}^J \{0, \dots, N_j(h')\}$ and $w \in \{0,1\}^L$ with explicit stage-$s$ certificates (a) dead-subtree extinction at depth $J'$ and (b) box inclusion $u_t \preceq w$, $d(p_{J,i_J}^{h'}, x_{c_t}) + 4 \cdot 2^{-J} < \rho_t$, and verifies existence via compactness ($7 \cdot 2^{-J} < \frac{1}{2}\min_r \eta_r$) + König's Lemma (also holding vacuously via (a) whenever $\tilde{C}_{j_0}^{h'} = \varnothing$).
4. **Bib Citation Fixed (`TARGET.md` `L2`):** Updated to *Information and Computation* **258**:50–78 (2018).
5. **Direct Re-Execution & AST Audit:**
   - `.venv/bin/python -u targets/rute-1607.04679-uniform-computability-schnorr/verify.py`: `EXIT=0`, `ALL VERIFICATION SUITES PASS`, AST `ISSUES: []`.
   - `.venv/bin/python -u targets/rute-1607.04679-uniform-computability-schnorr/notes/indep_check_check-3.py`: `EXIT=0`, `ALL INDEPENDENT CHECKS PASS`, AST `ISSUES: []`.

**Final Gate 3 Verdict:** **PASS** — cleared for publication.

---

## Pass-1 Audit Record (Historical)

---

## 1. Executive Summary

The core refutation strategy in `COUNTEREXAMPLE.md` — constructing $(a, b) \in 2^{\mathbb{N}} \times 2^{\mathbb{N}}$ via delayed-encoding diagonalization (`Lemma 1`, $a$ does not uniformly compute $b$) admitting a constant-width truth-table trace $|T_L(a')| \in \{1, 2\}$ (`Lemma 2`), and then combining Rute's Cauchy-name reduction (`thm:SR-name`), compact tree-envelope localization $\tilde{C}_{j_0}^{h'}$, and constant-width trace summation to prove $\mathrm{SR}_\mu^a \subseteq \mathrm{SR}_\mu^b$ for **every** computable metric space $\mathbb{X}$ and **every** finite Borel measure $\mu \in \mathcal{M}_{<\infty}(\mathbb{X})$ — is **mathematically sound and genuinely novel** (independent novelty + prior-art checks clear through Nov 2026).

However, a line-by-line adversarial check against the verbatim primary source (`tools/.arxiv_cache/eprint/1607.04679/schnorr_noncomp_meas.tex`) uncovered **3 blocking formal defects** in `COUNTEREXAMPLE.md` Steps 1–3 (including a literally false inequality in `L53`/`L57` and two provably non-computable selections in `L67` and `L77`), plus minor bibliographic/clarity nits:

1. **Defect B1 (`COUNTEREXAMPLE.md` `L53`, `L57` — Literally False Upper Bound `g(r, z, \nu, x) <= I^{-1}(r, z, \nu) + 1`):**
   - `L53` cites `L876` of `schnorr_noncomp_meas.tex` to claim $g(r, z, \nu, x) \le I^{-1}(r, z, \nu) + 1$, and `L57` uses $0 \le D_m(w, \nu, x) \le B_m(w 0^\omega, \nu, x) \le I^{-1}(1 - 2^{-2m}, w 0^\omega, \nu) + 1$ to invoke `lem:Portmanteau(4)`.
   - **Why false:** In `lem:approx-below` (`schnorr_noncomp_meas.tex` `L881–889`), `L876` ($f_1(r, z, \nu, x) \le r + 1$) holds only for the nondecreasing approximation $f_1$ of $s_\nu^z - g_0$. In the **strictly increasing** branch (`L888–889`, required for $I(r, z, \nu)$ to be a bijection so $I^{-1}$ exists at `L929–938`), Rute adds $(1 - 2^{-r}) g_0(z, \nu, x)$ where `rem:normalized` (`L795`) sets $g_0(z, \nu) = \big(\int(t_\nu^z + 1)\,d\nu\big)^{-1} > 0$.
   - **Explicit counterexample:** Take $\nu = \frac{1}{100}\delta_{x_0}$ (with $r_0 < d(\nu, 0)$) and $t_\nu^z \equiv 0$. Normalization (`L795`) yields $s_\nu^z \equiv 100$ and $g_0(z, \nu) = 100$. Then $s_\nu^z - g_0 \equiv 0 \implies f_1 \equiv 0$, so `L888` gives $f(r, z, \nu, x) = 100(1 - 2^{-r})$, $I(r, z, \nu) = 1 - 2^{-r}$, $I^{-1}(r, z, \nu) = -\log_2(1 - r)$, and $g(r, z, \nu, x) = 100 r$. At $r = \frac{3}{4}$ ($m = 1$):
     $$g\!\left(\tfrac{3}{4}, z, \nu, x\right) = B_1(w 0^\omega, \nu, x) = 75 \;>\; 3 = I^{-1}\!\left(\tfrac{3}{4}, w 0^\omega, \nu\right) + 1.$$
   - **Surgical fix:** State the true upper bound $g(r, z, \nu, x) \le I^{-1}(r, z, \nu) + 1 + g_0(z, \nu)$ where $g_0(z, \nu) := \big(\int (t_\nu^z + 1)\,d\nu\big)^{-1}$ (or $g_0(z, \nu) := \min\{1, (\int(t_\nu^z + 1)\,d\nu)^{-1}\}$, giving $I^{-1} + 2$), which is computable in $(z, \nu)$ on $K_0$ and independent of $x$.

2. **Defect B2 (`COUNTEREXAMPLE.md` `L67` — Non-Computable / Discontinuous Selection of *"the least $N_j(h')$"*):**
   - `L67` states: *"Using Lemma~\ref{lem:a.e.-basis-facts}(2) (`L2130–2133`), deterministically from $h'$ compute **the least $N_j(h') \in \mathbb{N}$** such that $\nu\big(\mathbb{X} \setminus \bigcup_{i=0}^{N_j(h')} \overline{B}_{j, i}^{h'}\big) < 2^{-2j}$."*
   - **Why blocking:** Exact equality $\nu(\dots) = 2^{-2j}$ is undecidable ($\Pi^0_1$, not $\Sigma^0_1$). The map $h' \mapsto \min\{N : \nu(\dots) < 2^{-2j}\}$ is **discontinuous and non-computable on $K_C$**: on $\mathbb{X} = \{0, 1\}$ ($d(0,1) = 1$, $j = 1$, threshold $1/4$), $\nu = \frac{3}{4}\delta_0 + \frac{1}{4}\delta_1$ has least $N_1 = 1$, whereas $\nu_k = (\frac{3}{4} + 2^{-k})\delta_0 + (\frac{1}{4} - 2^{-k})\delta_1 \to \nu$ (with Cauchy names $h'_k \to h'$ agreeing on arbitrarily long prefixes) all have least $N_1 = 0$. Since $N_j(h')$ defines both $u_\nu^{h'}$ (`L69`) and $s_\nu^{h'}$ (`L82`), a non-computable $N_j(h')$ invalidates the uniform Schnorr integral tests on $K_C$.
   - **Surgical fix:** Replace *"the least $N_j(h')$"* with a **dovetailed search** over $(N, s) \in \mathbb{N}^2$ using the fixed Type-2 machine computing $m_{j, N}(h') := \nu(h')\big(\mathbb{X} \setminus \bigcup_{i=0}^N \overline{B}_{j,i}^{h'}\big)$ from $h'$ (`lem:a.e.-basis-facts(2)` applied to the computable Cauchy name of $\nu(h')$ extracted from $h'$): output $N$ from the first pair $(N, s)$ in a fixed computable enumeration of $\mathbb{N}^2$ whose $s$-th rational approximation $q_{j,N,s}(h')$ satisfies $q_{j,N,s}(h') + 2^{-s} < 2^{-2j}$. Because $\lim_{N \to \infty} m_{j,N}(h') = 0 < 2^{-2j}$ and $h' \in \mathbb{N}^{\mathbb{N}}$ is discrete, this halts on a finite prefix of $h'$ and defines a genuinely **computable** map $(h', \nu) \mapsto N_j(h')$ on $K_C$.

3. **Defect B3 (`COUNTEREXAMPLE.md` `L77` — Non-Computable *"first triple $(L, J, J')$"* + Non-Decidable Quantification *"in $\mathcal{T}^{h'}$"* + Unspecified *"syntactic Cauchy-name modulus guarantee"*):**
   - `L77` has three compounding formal gaps:
     1. **Non-computable sequential / "first triple" search:** *"Searching deterministically from $h'$ for the first such triple $(L, J, J')$"* omits dovetailing over the $\Sigma^0_1[h']$ verification stage $s \in \mathbb{N}$ (testing triples sequentially hangs on the first uncertifiable triple, and selecting the *least* $(L, J, J')$ is non-computable for the same reason as B2). Must dovetail over $(L, J, J', s) \in \mathbb{N}^4$ and return $L$ from the first 4-tuple certified at stage $s$.
     2. **$\Pi^0_1[h']$ quantifier domain:** `L77` quantifies over *"every tuple $(i_{j_0}, \dots, i_J)$ at depth $J$ **in $\mathcal{T}^{h'}$**"*, which is $\Pi^0_1[h']$, not decidable. Must quantify over **all** tuples $\tau = (i_{j_0}, \dots, i_J) \in \prod_{j=j_0}^J \{0, \dots, N_j(h')\}$ (a finite $h'$-computable set); any $\tau \notin \mathcal{T}^{h'}$ automatically has no descendants in $\mathcal{T}^{h'}$ at depth $J'$ (witnessed in $\Sigma^0_1[h']$ by a strict violation $d(p_{j,i_j}^{h'}, p_{j+1,i_{j+1}}^{h'}) > r_{j,i_j}^{h'} + r_{j+1,i_{j+1}}^{h'}$ on every depth-$J'$ extension).
     3. **Undefined *"syntactic Cauchy-name modulus guarantee"*:** Replace with the explicit $\Sigma^0_1[h']$ box-inclusion certificate: uniformly from $h'$, enumerate basic open boxes $[u_t] \times B(x_{c_t}, \rho_t)$ ($u_t \in \{0,1\}^*$, $c_t \in \mathbb{N}$, $\rho_t \in \mathbb{Q}^+$) with rationals $q_t \in \mathbb{Q}$ covering $2^{\mathbb{N}} \times \mathbb{X}$ such that $|B_m(z, \nu(h'), x) - q_t| < 2^{-m-2}$ on $[u_t] \times B(x_{c_t}, \rho_t)$ (oscillation $< 2^{-m-1} < 2^{-m}$). Certify $(\tau, w)$ at stage $s$ iff $\exists t \le s$ with $u_t \preceq w$ and $d(p_{J, i_J}^{h'}, x_{c_t}) + 4 \cdot 2^{-J} < \rho_t$. By compactness of $2^{\mathbb{N}} \times \tilde{C}_{j_0}^{h'}$ (taking a finite subcover $\{[u_{t_r}] \times B(x_r, \eta_r/2)\}_{r=1}^R$ with $\eta_r := \rho_{t_r} - d(x_r, x_{c_{t_r}}) > 0$, $L := \max_r |u_{t_r}|$, and $J$ with $7 \cdot 2^{-J} < \frac{1}{2}\min_r \eta_r$, using $d(x, p_{J, i_J}^{h'}) \le 3 \cdot 2^{-J}$) plus König's Lemma for dead depth-$J$ tuples, a valid $(L, J, J', s)$ exists for every $(h', \nu) \in K_C$ and guarantees `L78`.

---

## 2. Non-Blocking Hygiene / Clarity Items (Fix in Same Pass)

- **`TARGET.md` `L2` (Bib Citation Error):** Lists *Information and Computation* `261(Part 1):1-37 (2018)`; Crossref (`DOI:10.1016/j.ic.2017.10.001`), Jason Rute's CV, and `notes/watch-4-prior-art.md` `L18` confirm the published journal issue is *Information and Computation* **258**:50–78 (2018).
- **`COUNTEREXAMPLE.md` `L57` (`lem:Portmanteau(4)` Domain):** `lem:Portmanteau(4)` (`L577–580`) is stated on all of $\mathcal{M}_{<\infty}(\mathbb{X}) \times \mathbb{X}$, whereas $D_m(w, \nu, x)$ is defined on $K_0' := \{\nu : d(\nu, 0) \ge r_0\}$. Add a parenthetical noting that extending $D_m(w, \nu, x)$ and its computable upper bound from the $\Pi^0_1$ set $K_0'$ to $\mathcal{M}_{<\infty}(\mathbb{X}) \times \mathbb{X}$ via `lem:Tietze` (`L893–899`) invokes `lem:Portmanteau(4)` verbatim.
- **`COUNTEREXAMPLE.md` `L65–67` (`lem:a.e.-basis` Input):** Briefly note that a Cauchy name $\tilde{h}' \in \mathbb{N}^{\mathbb{N}}$ for $\nu \in \mathcal{M}_{<\infty}(\mathbb{X})$ is computed uniformly from the Cauchy name $h'$ for $(a'(h'), \nu)$ (via the computable projection $\pi_2$) before invoking `lem:a.e.-basis` (`L2099–2118`) and `lem:a.e.-basis-facts` (`L2120–2133`).

---

## 3. Verified Components (No Defects Found)

- **Primary-Source Fidelity (`schnorr_noncomp_meas.tex`):** Verified verbatim `L388–404` (computable metric space & Cauchy names), `L431–460` ($\Sigma^0_1$, $\Pi^0_1$, computable & l.s.c. maps), `L564–598` (`lem:Portmanteau`, $\|\nu\|$), `L689–705` (`def:SR-noncomp-meas`), `L760–768` (`prop:.zero-meas`), `L775–811` (`def:SR-unif-int-test-K`, `rem:normalized`, `thm:SR-over-K`), `L846–899` (`lem:approx-below`, `lem:Tietze`), `L924–944` ($I^{-1}$), `L1050–1092` (`def:uniform-comp`, `prop:reducible-oracles`, `que:reducibility-needed`), `L2012–2065` (`thm:SR-name`), `L2098–2149` (`lem:a.e.-basis`, `lem:a.e.-basis-facts`), and `L2754–2806` (Section 10 open questions & `prop:0-can-be-SR-non-atom`).
- **§1 Construction, Lemma 1, and Lemma 2 (`COUNTEREXAMPLE.md` `L14–40`):** Fully verified. Stage-$e$ diagonalization handles all countable $(K_e, f_e)$ pairs (Cases 1–3); trace $T_L(a')$ reads only $a' \upharpoonright (L+2)$, maintains loop invariant $|p| = q$ across all boundary cases ($L = 0$, $m \le L - 2$, $m \in \{L - 1, L\}$, $m > L$), satisfies $|T_L(a')| \in \{1, 2\}$, and contains $b \upharpoonright L$ for all $L \ge 0$.
- **Step 4 (`L80–87`):** Fully verified modulo B1–B3 (once $N_j(h')$ and $L_m(h')$ are computable on $K_C$ and `L53`/`L57` upper bound is corrected, $\{s_\nu^{h'}\}_{(h', \nu) \in K_C}$ is a valid uniform Schnorr integral test on $K_C$ with $\int s_\nu^{h'}\,d\nu \le 2$, tail $\le 2 \cdot 2^{-2M}$, and $s_{\mu_0}^{h_0}(x_0) = \infty$, contradicting `thm:SR-over-K`).
- **Direct Execution & AST Audits (2026-11-30):**
  - `.venv/bin/python -u targets/rute-1607.04679-uniform-computability-schnorr/verify.py`: `EXIT=0`, `ALL VERIFICATION SUITES PASS` (`Suite 1`: 8,188 exhaustive inputs `L=0..10` + 66 trace checks; `Suite 2`: Lemma 1 5-stage check; `Suite 3`: exact `Fraction` bounds). AST audit: `ISSUES: []` (zero floats, zero `ast.Div`, zero `float()`/`round()`, zero `random`).
  - `.venv/bin/python -u targets/rute-1607.04679-uniform-computability-schnorr/notes/indep_check_check-3.py`: `EXIT=0`, `ALL INDEPENDENT CHECKS PASS` (`16,380` exhaustive `L=0..11` inputs + `69,632` schedule checks). AST audit: `ISSUES: []`.
  - Independent defect witness script (`/Users/kolinhuang/.gemini/antigravity/brain/51d6d6cd-e7da-4b30-8231-7f3be2e02726/scratch/audit_rute_defects.py`): `EXIT=0`, confirming B1 (`75 > 3`, repaired `<= 103`), B2 (discontinuity of least $N_1$ at $\nu = \frac{3}{4}\delta_0 + \frac{1}{4}\delta_1$), and B3 repair box-inclusion inequality (`7*2^{-J} < eta/2`).
- **Novelty Check:** Independent `search_web` sweeps plus inspection of `notes/watch-4-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm `Question~\ref{que:reducibility-needed}` remains genuinely open through November 2026.

---

## 4. Required Actions for Pass 2

1. Fix **B1** (`COUNTEREXAMPLE.md` `L53`, `L57`): add $+ g_0(z, \nu) = + (\int(t_\nu^z + 1)\,d\nu)^{-1}$ (or bounded $\min\{1, (\int(t_\nu^z + 1)\,d\nu)^{-1}\}$) to the upper bound on $g$ and $B_m$/$D_m$, and note `lem:Tietze` extension for `lem:Portmanteau(4)`.
2. Fix **B2** (`COUNTEREXAMPLE.md` `L67`): replace *"the least $N_j(h')$"* with dovetailed search over $(N, s) \in \mathbb{N}^2$ certifying $m_{j,N}(h') < 2^{-2j}$ from $h'$ (noting computable extraction of $\nu$'s Cauchy name from $h'$).
3. Fix **B3** (`COUNTEREXAMPLE.md` `L77`): quantify over all $\tau \in \prod_{j=j_0}^J \{0, \dots, N_j(h')\}$, replace *"syntactic Cauchy-name modulus guarantee"* with the explicit $\Sigma^0_1[h']$ open-box inclusion certificate ($u_t \preceq w$, $d(p_{J, i_J}^{h'}, x_{c_t}) + 4 \cdot 2^{-J} < \rho_t$, $7 \cdot 2^{-J} < \frac{1}{2}\min_r \eta_r$), and dovetail over $(L, J, J', s) \in \mathbb{N}^4$.
4. Fix `TARGET.md` `L2` journal volume/pages (`258:50–78`, not `261(Part 1):1-37`).
