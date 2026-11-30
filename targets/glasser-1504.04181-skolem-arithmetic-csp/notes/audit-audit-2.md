# Blind Gate 3 Pro Adversarial Audit (`audit-2`) — `glasser-1504.04181-skolem-arithmetic-csp`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial Gate 3)
- **Date (UTC):** 2026-11-30
- **Target:** `targets/glasser-1504.04181-skolem-arithmetic-csp/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/check-check-2.md`, `notes/indep_check_check-2.py`, `notes/novelty-gate2-watch-6.md`, `notes/scout-5-prior-art.md`)
- **Primary Source Inspected Verbatim:** `tools/.arxiv_cache/eprint/1504.04181/main.tex` (`L130–185`, `L659–805`, `L895–960` — `L132`, `L144`, `L148`, `L161`, `L662`, `L664–670`, `L779–783`, `L904`, `L927–930`, `L941–945`).
- **Pass-1 Verdict:** **PASS (0 mathematical, logical, or implementation defects; ready for publication).**

---

## 1. Statement Fidelity & Access-Gap Transparency

- **Primary source (`arXiv:1504.04181v1`, `main.tex`):**
  - Domain $\mathbb{N} = \{0, 1, 2, \dots\}$ (`L144`, `L161`), constant-free first-order expansions of $(\mathbb{N}; \times)$ (`L132`) with $\times$ as ternary multiplication relation (`L662`), `Proposition prop:in-NP` (`L664–670`, $\mathsf{NP}$ membership via Grädel 1989), `Proposition prop:P` (`L779–783`), `min-exp(x)` and `basis(U)` (`L904`), `Theorem thm:main-hard` (`L927–930`), and **Conjecture 1** (`L941–945`) all match `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
- **Journal-version transparency (`homan-2000`):** `COUNTEREXAMPLE.md` (`L18`) and `notes/scout-5-prior-art.md` (§1.2–1.3) honestly disclose that *CiE 2016* (`C60.pdf`) condensed §5 without restating `Conjecture 1`, and that direct download of the 2017 *Theoretical Computer Science* **703**:18–36 VoR (`DOI:10.1016/j.tcs.2017.08.025`, PII `S0304397517306485`) was blocked by Cloudflare challenges on Durham/Lund repositories and Elsevier TDM `429` limits (not bypassed). The refutation is explicitly scoped to `arXiv:1504.04181v1` (§6, `L942–945`) and states the $\mathsf{P} \neq \mathsf{NP}$ premise explicitly (`L4`, `L95`).

---

## 2. Independent Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md` `L1–106`)

1. **Claim 1 — Constant-Free FO-Definability of $U_4'$ and $U_{\mathrm{sq}}$ in $(\mathbb{N}; \times)$ (`L29–49`):**
   - Verified every subformula over $\mathbb{N} = \{0, 1, 2, \dots\}$ using strictly ternary $\times$ and equality `=` (zero constants):
     - $\mathrm{Zero}(z) \equiv \forall y\,(z \times y = z)$ characterizes $\{0\}$ ($z \ge 1$ fails at $y = 0$).
     - $\mathrm{One}(e) \equiv \forall y\,(e \times y = y)$ characterizes $\{1\}$ ($e \neq 1$ fails at $y = 1$).
     - $\mathrm{Prime}(p)$ excludes $0, 1$ and requires all factorizations $a \cdot b = p$ in $\mathbb{N}$ (hence in $\mathbb{N}^+$) to have $a = 1$ or $b = 1$, exact for $\mathbb{P}$.
     - $\mathrm{PrimePow}(x)$ excludes $0, 1$ and requires a unique prime divisor $p$ (via $\mathrm{Div}(r, x) \equiv \exists c\,(r \times c = x)$), exact for $\{p^m : p \in \mathbb{P}, m \ge 1\}$.
     - $\mathrm{PrimePow}(x) \land \mathrm{NonSquare}(x)$ characterizes $\{p^{2k+1} : p \in \mathbb{P}, k \ge 0\}$; $\mathrm{TwoDistinctPrimes}(x)$ characterizes $\{pq : p \neq q \in \mathbb{P}\}$; their disjunction equals $U_4' \subseteq \mathbb{N} \setminus \{0, 1\}$ with $0, 1 \notin U_4'$.
   - Verified the powerful-only variant $U_{\mathrm{sq}}$ formula (`L49`): $\neg\mathrm{Zero}(x) \land \neg\mathrm{One}(x) \land \mathrm{Prime}(p) \land \forall r\,((\mathrm{Prime}(r) \land \mathrm{Div}(r, x)) \to r = p)$ forces $x = p^m$ ($m \ge 1$), and $p^2 y^4 = x$ forces $y \neq 0$ (as $x \neq 0$) and $y = p^k$ ($k \ge 0$), characterizing $\{p^{4k+2} : p \in \mathbb{P}, k \ge 0\}$ exactly alongside $\{p^2 q^2 : p \neq q \in \mathbb{P}\}$.

2. **Claim 2 — Infinite Basis (`L51–54`):**
   - Under `main.tex` `L904`, $\minexp(2^{2k+1}) = 2k+1$ for every $k \ge 0$ (and $\minexp(pq) = 1$), so $\mathrm{basis}(U_4') = \{2k+1 : k \in \mathbb{N}\}$ is infinite. Similarly $\mathrm{basis}(U_{\mathrm{sq}}) = \{4k+2 : k \in \mathbb{N}\}$ is infinite (and omits $1$, escaping even any hypothetical restriction to powerful numbers). Neither contains $\{m, m^2\}$ for any $m > 1$, consistent with `Proposition prop:P`.

3. **Claim 3 — Primitive Positive Definition of $\mathbb{P}$ (`L56–65`):**
   - Verified $\xi(u) := \exists v \exists z\,(U_4'(u) \land U_4'(v) \land U_4'(z) \land u \times v = z)$:
     - ($\Leftarrow$) For $u = p \in \mathbb{P}$, any prime $q \neq p$ witnesses $v = q \in U_4'$, $z = pq \in U_4'$.
     - ($\Rightarrow$) Given $u, v, z \in U_4'$ with $uv = z$: $u, v \ge 2$. If $z = p^{2k+1}$ then $u = p^{2a+1}, v = p^{2b+1} \implies z = p^{2(a+b+1)}$, contradicting odd exponent. Hence $z = pq$ ($p \neq q$), and $u, v \ge 2$ forces $\{u, v\} = \{p, q\}$, so $u \in \mathbb{P}$.
   - Verified the $U_{\mathrm{sq}}$ variant (`L95`): $w_0, v_0, z_0 \in U_{\mathrm{sq}}$ with $w_0 v_0 = z_0$ rules out $z_0 = p^{4k+2}$ (as $(4a+2)+(4b+2) \equiv 0 \pmod 4$) and forces $z_0 = p^2 q^2$ and $\{w_0, v_0\} = \{p^2, q^2\}$, whence $p_0^2 = w_0 = p^2$ forces $p_0 = p \in \mathbb{P}$.

4. **Theorem — $\mathsf{NP}$-Completeness of $\mathrm{CSP}(\mathbb{N}; \times, U_4')$ (`L69–95`):**
   - **$\mathsf{NP}$ membership:** Immediate from `Proposition prop:in-NP` (`main.tex` `L664–670`).
   - **$\mathsf{NP}$-hardness:** Linear-time reduction from Positive 1-in-3-SAT (Schaefer 1978) using strictly primitive positive atoms $U_4'(v)$ and $a \times b = c$ (3 $U_4'$-atoms, $1 + n + 2m$ $\times$-atoms, $3 + 2n + m$ variables, no constants).
     - *Completeness:* $s(p_0)=2, s(v_0)=3, s(z_0)=6$, $s(x_i) = 2^{\tau(i)}$, $s(\bar{x}_i) = 2^{1-\tau(i)}$, $s(t_c) = s(x_{i_c})s(x_{j_c})$ satisfies every atom.
     - *Soundness:* Claim 3 forces $p := s(p_0) \in \mathbb{P}$ ($p \ge 2$, blocking $0, 1$, composites); $s(x_i) s(\bar{x}_i) = p$ blocks $0$ and forces $s(x_i) \in \{1, p\}$; clause atoms force $p^{\tau(i_c)+\tau(j_c)+\tau(k_c)} = p^1$, hence $\tau(i_c)+\tau(j_c)+\tau(k_c) = 1$, holding cleanly even for repeated clause variables (`(x, x, y)`, `(x, x, x)`) and empty clause sets.

---

## 3. Direct Script Execution, AST Audits & Novelty Confirmation

1. **Target `verify.py`:**
   - Command: `.venv/bin/python -u targets/glasser-1504.04181-skolem-arithmetic-csp/verify.py` -> **exit `0`**, `PASS` (Suites 0–4: FO formulas `0..60`/`0..100`, `basis` up to `61`/`62`, `no {m,m^2}` for `m <= 500`, exhaustive `<= 20000` pp-prime check with `1229` primes & `19` $p^2$ witnesses and `0` spurious triples, `7` exhaustive `{0..10}` reductions + 6-var embedding).
   - AST check: `lines=367 floats=[] divs=[] fcalls=[] imports=['ast', 'pathlib']`.
2. **Independent `notes/indep_check_check-2.py`:**
   - Command: `.venv/bin/python -u targets/glasser-1504.04181-skolem-arithmetic-csp/notes/indep_check_check-2.py` -> **exit `0`**, `ALL INDEPENDENT CHECKS PASSED` (FO `0..120`, pp-primes `<= 20000/40000`, raw brute-force `{0..6}^6` on `[(0,0,0)]`).
   - AST check: `lines=245 floats=[] divs=[] fcalls=[] imports=['itertools']`.
3. **Auditor's own independent check:** Executed an independent script verifying the exact $U_{\mathrm{sq}}$ `L95` reduction (`p_0^2 = w_0 \land U_{\mathrm{sq}}(w_0) \land U_{\mathrm{sq}}(v_0) \land U_{\mathrm{sq}}(z_0) \land w_0 v_0 = z_0`) end-to-end over $\{0..40\}$ (including $0, 1, 4, 9, 25, 36$) on SAT `[(0,0,1)]` and UNSAT `[(0,0,0)]` -> `AUDIT-2 U_sq L95 END-TO-END CHECK PASS`.
4. **Novelty:** Cross-checked `notes/scout-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and ran an independent web search on `"Skolem Arithmetic" "basis(U)" Glaßer Jonsson Martin` — zero prior refutations or resolutions found.

*(Non-blocking hygiene note for publication: `TARGET.md` `L4` is still `status: screened` awaiting clerk transition to `reported`, and `notes/__pycache__/` should remain unstaged.)*

**Final Verdict:** **PASS** — ready for publication.
