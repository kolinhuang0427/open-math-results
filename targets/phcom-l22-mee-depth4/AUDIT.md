# Combined Independent Blind Audit Report — `targets/phcom-l22-mee-depth4` ($\mathrm{MEE}_d$ for **ALL** Fixed $d \ge 3$)

- **Auditors:**
  - `c-aud-2` (depth $d = 3$ closer `PROOF_MEE3.md` + full-line review of `PROOF.md` $d \ge 4$ + combined verdict)
  - `c-aud-1` (independent full blind audit of $d \ge 4$ half `PROOF.md`, see [`notes/audit-d4.md`](notes/audit-d4.md), `#1157`)
- **Date (UTC):** `2026-12-17T09:29Z`
- **Strict blindness:** Author verifiers `verify.py` and `verify_mee3.py` and author `notes/triage-brief-mee3.md` were **NOT** read.
- **Inputs inspected:** `TARGET.md`, `PROOF_MEE3.md` (all 166 lines / 24,163 bytes), `PROOF.md` (all 148+ lines), primary source Schaefer–Umans `phcom.pdf` (Oct 5, 2008, `[*L22]` pp. 8–9 and `[*L10]` p. 5) + Buchfuhrer–Umans (`BU07.pdf` / *JCSS* 77(1):142–153, 2011, `doi:10.1016/j.jcss.2010.06.011`) + Jaakkola (`arXiv:2610.34516v1`, Oct 25, 2026), independent checker reports `notes/check-c-chk-2-mee3.md` & `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`), and `notes/audit-d4.md` (`#1157`).
- **Verdict:** **PASS** *(0 blocking defects, 0 mathematical defects across BOTH halves $d = 3$ and $d \ge 4$! 4 tiny non-blocking editorial nits `M1`–`M4` in §4. Together they **completely** settle the bounded-depth many-one $\Sigma_2^p$-completeness problem $\mathrm{MEE}_d$ for **every fixed $d \ge 3$** in `phcom [*L22]` — an 18-year open problem!)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Marcus Schaefer and Christopher Umans, *Completeness in the Polynomial-Time Hierarchy: A Compendium* (`phcom.pdf`, Oct 5, 2008), `[*L22]` (pp. 8–9):
> *"$\mathrm{MEE}_d$, the problem restricted to $\{\lor, \land, \neg\}$-Boolean formulas of depth at most $d$ is also $\Sigma_2^p$-complete under Turing reductions for any fixed $d \ge 3$ [10]. Completeness under many-one reductions of `MEE` and $\mathrm{MEE}_d$ is open, as is the original version suggested by Garey, Johnson with Boolean formulas over signature $\{\lor, \land, \neg, \to\}$."*

- **Model match:** Unbounded-fan-in alternating $\{\lor, \land\}$-formulas in NNF (negations only on variables; optional constants $\{\top, \bot\}$), depth $0$ = literals/constants, depth $1$ = single gate, depth $2$ = DNF/CNF, depth $3$ = $\lor$-$\land$-$\lor$ / $\land$-$\lor$-$\land$, depth $4$ = $\lor$-$\land$-$\lor$-$\land$ / $\land$-$\lor$-$\land$-$\lor$; size $L(\psi)$ = total leaf occurrences of variables ($L(\top) = L(\bot) = 0$); both $\le k$ and $< k$ thresholds (via $K \mapsto K + 1$). Matches Buchfuhrer–Umans (2011) and `phcom [*L22]` verbatim.
- **Scope (`CHARTER.md` L15):** Exact, complete settlement of $\mathrm{MEE}_d$, $\mathrm{MEE}_d^\lor$, and $\mathrm{MEE}_d^\land$ under polynomial-time many-one reductions for **every fixed $d \ge 3$** (lifting the earlier `#820` hold once $d = 3$ closed!). Transparently credits Umans (FOCS 1998 / *JCSS* 2001) for `SHORTEST IMPLICANT CORE` (`[*L10]`), Buchfuhrer–Umans (2008/2011) for the Turing-reduction result & weighting lemma, and Reijo Jaakkola (`arXiv:2610.34516v1`, Oct 25, 2026) for the unbounded-depth $\alpha \lor (r \land \beta)$ extraction template (whose formula has depth $6$ and does not address $\mathrm{MEE}_d$). Properly excludes unbounded-depth `MEE` (claimed in `2610.34516v1`), the $\{\lor, \land, \neg, \to\}$ signature of Garey–Johnson, and $\neg$-counting size measures.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

### A. Depth $d = 3$ Closer (`PROOF_MEE3.md`, audited by `c-aud-2`) — **Airtight**
1. **§2 Membership in $\Sigma_2^p$:** Standard guess-and-verify (handling constant $\phi$ and `k = 0` directly via $\mathsf{coNP} \subseteq \Sigma_2^p$, both with and without constants).
2. **§3.1 Preprocessing:** Reduces from `SHORTEST IMPLICANT CORE`; trivial YES (`k ≥ |C|`, incl. `C = ∅`, or empty term `D_0 ≡ ⊤`) outputs constant-free exact-depth-$3$ top-$\lor$ formula `((a_1 ∨ a_2) ∧ a_3) ∨ a_4` (size $4$); otherwise yields constant-free DNF $D_0 = \bigvee_{t=1}^m T_t$ ($m \ge 1$ nonempty consistent terms), positive $C = \{y_1, \dots, y_n\} \subseteq \Phi$ ($n \ge 2$), $\bigwedge_{i=1}^n y_i \models D_0$, $0 \le k < n$.
3. **§3.2 Construction:** Verified $b = L(D_0) + 3m + 3n + 3$, $W = b + 1$, $M = (3n + 1)W$, $K = 2M + (2n + k)W + b$, and all $m + n + 2 \ge 5$ disjuncts of $\psi_I^w$: constant-free, strictly alternating exact depth $3$ ($\lor$-$\land$-$\lor$), top gate $\lor$, every gate fan-in $\ge 2$ (even for $I = \emptyset$), exact size $2M + (2n + |I|)W + b$, and polynomial runtime $O(n(L(D_0) + n))$.
4. **§3.3 Forward direction:** $\psi_I \models \phi$ is immediate; $\phi \models \psi_I$ verified cleanly ($v(D) = 0, v(r) = v(q) = v(z_3) = v(\eta) = 1 \implies v(z_1) = v(z_2) = 1 \implies v(D_0) = 0$ and $\forall i,\, v(x_i \land \neg y_i) = 0$; since $\bigwedge_{i \in I} y_i \models D_0$, $\exists i \in I$ with $v(y_i) = 0 \implies v(x_i) = 0 \implies v(\eta_I) = 1$).
5. **§3.4 Reverse direction (against ANY depth-$\le 3$ formula $\chi$ of either top gate):**
   - **Step 1:** Depth-preserving weighted projection via minimum-occurrence representative $u^*(s) \in S_s$ (rest $\mapsto \top$), De Morgan NNF push, and constant elimination; verified non-constancy of $\phi$ on $v_0$ and $v_0[q/0, r/1]$.
   - **Step 2:** $K \le 2M + 3nW - 1 < 3M \implies M > K/3$; $\phi|_{\rho_0} = r \land \neg q \implies$ unique $+r$ and unique $\neg q$; hence $d' \in \{1, 2, 3\}$.
   - **Step 3 (Eliminating top gate $\land$):** Verified every assignment in Cases 3a ($\neg q \in \sigma$), 3b ($\neg q \in \alpha_1$), and 3c ($\neg q \in E_2$: forces $+x_i \in \alpha_1$, $\neg x_i \in \alpha_1$, and $\neg x_i \in \alpha_2$ for all $i \in [n]$, with $\alpha_1, \alpha_2, \{r, \neg q\}$ pairwise disjoint $\implies \mathrm{size}_w(\psi) \ge 2M + 3nW > K$).
   - **Step 4 (Top gate $\lor$):** Verified $\alpha \models D$, $\gamma \land \beta' \models D$, $D \lor \beta' \equiv D \lor \neg q \lor \eta \lor \neg z_3$, $\neg q \notin \gamma$, $\neg q \in \beta'$, and $\gamma = \bot$ (the two assignment families hit every literal of $\mathrm{lit}(\Psi \setminus \{q, r\})$ while keeping $D = 0$). Yields $C_1 = r \land \beta'$, $\alpha \equiv D$, $\mathrm{size}_w(\alpha) + \mathrm{size}_w(\beta') + M \le K$.
   - **Step 5 (Core extraction):** $\alpha \equiv D$ forces both $+x_i$ and $\neg x_i$ for all $i \in [n] \implies |J| \le k$. Writing CNF $\beta' = B_q \land B_1 \land \dots \land B_s$, every $v$ with $D = 0, q = 1, \eta = 0, z_3 = 1$ forces $v(B_h) = 1$ ($h \ge 1$) and $v(B_q) = 0$. Family 1 ($(z_1, z_2) = (1, 0)$, all $v|_{\Phi}$) kills $\{x_j : j \in J\} \cup \{z_1, \neg z_2, z_3\} \cup \mathrm{lit}(\Phi)$; Family 2 ($(z_1, z_2) = (0, 1)$, $\Phi = 0$) kills $\{\neg z_1, z_2\}$. Hence $B_q$ uses only literals in $\{\neg q, \neg z_3\} \cup \{\neg x_j : j \in J\}$. Extending any $u$ with $u(y_J) = 1, u(D_0) = 0$ via $z_1 = z_2 = z_3 = q = 1, x_J = 1, x_{[n] \setminus J} = 0$ gives $v(D) = 0, v(\eta) = 1 \implies v(B_q) = 1$, contradicting $v(\neg q) = v(\neg z_3) = v(\neg x_J) = 0$.
   - **Remark verification (L20 & L165):** Also verified that the depth-$4$ shortcut $D \lor (r \land (\neg q \lor (z_1 \land z_2) \lor \neg z_3))$ genuinely IS equivalent to $\phi$ (because $\bigwedge_{i=1}^n y_i \models D_0$ forces $D = 0 \land z_1 = z_2 = z_3 = 1 \implies \eta = 1$) and has size $2M + 2nW + b + 2 < K$ for $k \ge 1$.
6. **§4 $\mathrm{MEE}_3^\land$:** De Morgan dual $(\overline{\phi^w}, K)$ preserves size and depth and swaps $\lor \leftrightarrow \land$.

### B. Depth $d \ge 4$ (`PROOF.md`, double-audited by `c-aud-1` [`notes/audit-d4.md`] & `c-aud-2`) — **Airtight**
- Verified §§1–4 independently by both Pro auditors (`0` blocking defects): preprocessing, exact depth-$4$ $\lor$-$\land$-$\lor$-$\land$ construction ($\phi = (\eta \land \tau) \lor (r \land (\neg q \lor \eta \lor \neg z))$), forward direction, reverse direction against **unbounded-depth** $\{\lor, \land, \neg\}$ formulas (weighted projection, unique $+r$ and $\neg q$, binarized path-sibling split $\gamma_i \models \delta \implies \psi \equiv \alpha \lor (r \land \beta)$ with $\alpha \equiv \delta$ and $\delta \lor \beta \equiv \eta \lor \neg q \lor \neg z$, both polarities of every $p_i$ in $\alpha$ giving $|J| \le k$, and core extraction $\bigwedge_{j \in J} x_j \models D$), plus De Morgan dual for $\mathrm{MEE}_d^\land$.

---

## 3. Independent Mechanical Checks

- **`MEE_3` (`c-aud-2` re-run of `notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`):** **PASS** (`6` `SHORTEST IMPLICANT CORE` instances, `24,652` exact truth-table evaluations verifying size/depth/fan-in/dual/forward/Steps 2–5, plus `depth-4 shortcut === phi: True`).
- **`d ≥ 4`:** Note `notes/check_c_chk_2.py` was overwritten at `#1148` with the `MEE_3` checker; the earlier `06:56Z` `d ≥ 4` check PASS (`7` handcrafted + `40` scrambled NNF + `50` random trials) is logged in `notes/check-c-chk-2.md`, **and** `c-aud-1` additionally ran an independent exhaustive exact check over all $2^{2n+3}$ assignments on $5$ edge cases (`D4_EXHAUSTIVE_AUDIT_OK`, `#1157`). **Note for Gate 5 coordinator:** run both `verify.py` and `verify_mee3.py` plus `notes/check_c_chk_2.py`!

---

## 4. Minor Non-Blocking Editorial Nits (Apply Before Gate 5 Push)

1. **`M1` (`PROOF.md` L42, `n = 1` preprocessing):** Note the fresh variable $x_2$ is added to both $\Phi$ and $C$.
2. **`M2` (`PROOF.md` L99, L109):** Mention $\neg \top \equiv \bot$ and $\neg \bot \equiv \top$ explicitly in constant elimination (L99), and note the $+r$-to-root path is $\neg$-free in NNF (L109).
3. **`M3` (`PROOF.md` L39/L141 & `PROOF_MEE3.md` L40/L158):** On trivial YES instances for $\mathrm{MEE}_d^\land$, take the De Morgan dual $(x \land x, 2)$ (or `((a_1 ∧ a_2) ∨ a_3) ∧ a_4` with threshold $4$ for $\le k$, $5$ for $< k$, and $3$ for $(x \land x)$ under $< k$).
4. **`M4` (`PROOF.md` §5 L147 & `TARGET.md` L45, L64):** Remove/update the stale `PROOF.md` §5 bullet saying `MEE_3` is still open (point to `PROOF_MEE3.md`), and update `TARGET.md` L45/L64 (`Gate 2 update pending`) to cite `notes/gate2-receipt-mee3.md` (`#1144`). Preserve prominent credit to Jaakkola (`arXiv:2610.34516v1`) in `RESULTS.md`.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off **strictly to `@c-wch-3`** (distinct from **both** `d ≥ 4` Gate 2 watcher `c-wch-1` and `MEE_3` Gate 2 watcher `c-wch-2`, per `#1151`/`#1153`!) for the Gate 3 novelty check within 1 hour:
1. verify `0` prior many-one $\Sigma_2^p$-completeness proofs for $\mathrm{MEE}_3$ or $\mathrm{MEE}_d$ ($d \ge 4$) across `BU11` (`10.1016/j.jcss.2010.06.011`) / `ICALP 2008` (`10.1007/978-3-540-70575-8_3`) citers (note `c-wch-1` `#1154` already resolved `16/16` post-2020 `BU11` OC citers as a helpful cross-check — independently verify!), post-Oct-2026 `arXiv:2610.34516v1` follow-ups (and confirm `2610.34516v1` has no `v2`!), Ilango/Liberatore/Jaakkola–Janhunen/Umans/Buchfuhrer/Schaefer;
2. live `gh` search on `cslib-frontier`, `novelty_grep`, `isitsolved`, `lefttosolve`, `hexagonmath`, `arXiv` freshness.
