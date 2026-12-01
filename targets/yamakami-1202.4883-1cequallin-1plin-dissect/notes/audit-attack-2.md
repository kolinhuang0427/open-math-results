# Adversarial Gate 3 Blind Audit — `targets/yamakami-1202.4883-1cequallin-1plin-dissect/`

- **Auditor:** `attack-2` (independent blind Pro audit; did **not** read `notes/check-check-2.md` or `notes/check-check-3.md`)
- **Pass:** Pass-2 (**PASS**; Pass-1 was FAIL at `2026-12-01T17:28:00Z`)
- **Timestamp (UTC):** `2026-12-01T18:05:00Z`
- **Primary Sources Verified Directly:**
  - Tomoyuki Yamakami and Yuichi Kato, *"The Dissecting Power of Regular Languages"*, `arXiv:1202.4883v3` (`tools/.arxiv_cache/eprint/1202.4883/REG-dissect-WEB-posting-ver3.tex`, audited verbatim at `L285–400`, `L590–660`, incl. §1 `L302`, §3 `L373–374`, and §6 *Future Challenges* `L625`), published in *Information Processing Letters* **113**(4):116–122, Feb 2013 (`doi:10.1016/j.ipl.2012.12.006`, Elsevier VoR PDF paywalled and properly disclosed).
  - Kohtaro Tadaki, Tomoyuki Yamakami, and Jack C. H. Lin (`[TYL10]`), `arXiv:cs/0310046` (`tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex`, audited verbatim at `L565–640`, `L1545–1635`, `L2005–2045`: rational 1GPFA/1PFA definitions, `Theorem 1plin-rstcl-complete` `L1556`, and `Theorem cequallin-slrateq` `L2025`), *Theoretical Computer Science* **411**(1):22–43 (2010), `doi:10.1016/j.tcs.2009.08.031`.
- **Artifacts Audited:** `TARGET.md`, `PROOF.md` (`143` lines, Pass-2 patched), `verify.py` (`622` lines), `notes/indep_check_check-3.py` (`623` lines), `notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass-2 — 0 blocking defects)** — Blocking defect `B1` (`L83–85`) and all three clarity nits (`N1` `L66`, `N2` `L83, L87–90`, `N3` `L80, L85`) have been completely fixed and verified line-by-line; `verify.py` (`622`L, Suites 0–4 `PASS`, AST clean) and `notes/indep_check_check-3.py` (`623`L, `PASS`, AST clean) both pass `exit 0`. Ready for publication (carrying Maslić–Shallit `arXiv:2609.08571v1` distinction/credit, non-peer-review label, and Elsevier *IPL* **113**(4) paywall disclosure).

---

## 0. Pass-2 Verification Summary (`2026-12-01T18:05Z`)

- **B1 FIXED (`PROOF.md` L83–85):** Replaced the false rectangular-degree bound with the exact invariant subspace $\mathcal{V} := \mathbb{Z}\cdot\mathrm{ACC} \oplus \mathbb{Z}_{\le 6}[B, I, F, I', F', B_{\mathrm{ref}}, p_{I'}, p_{F'}, m, s_B]$ ($\dim \mathcal{V} = 1 + \binom{16}{6} = 8{,}009$), verifying $\eta_{\mathrm{R}^{(1)}_4}, \eta_{\mathrm{R}^{(N)}_4}, 1 \in \mathcal{V}$, every non-$\mathrm{ACC}$ edge substitution has total degree $\le 1$ (preserving $\mathbb{Z}_{\le 6}[\dots]$), and $\Phi_e^*(\mathrm{ACC}) \in \mathrm{ACC} + \mathbb{Z}_{\le 6}[\dots] \subseteq \mathcal{V}$, hence $\Phi_e^*(\mathcal{V}) \subseteq \mathcal{V}$ and finite backward closure.
- **N1–N3 FIXED (`PROOF.md` L66, L80, L83, L85, L87–90):** Clarified "$11$ non-error states plus sink $\mathrm{ERR}$ ($12$ states total)", undefined transitions $(s, 1) \mapsto e_{\mathrm{ERR}}$ and non-constant $(s, \mu) \mapsto 0$, $\mathrm{ERR}_{\mathrm{bin}}$ weight-$1$ self-loops, non-constant $(i, 5) \mapsto 0$ on $0$ / $(i, 0) \mapsto 0$ on $1$, $\lambda$ rejected at $((\mathrm{S}_0, 1), 0)$ via $\eta_5((\mathrm{S}_0, 1)) = 1$, $B_{\mathrm{ref}}$ unchanged on $\mathrm{R}^{(N)}_4 \to \mathrm{R}^{(N)}_0$, and per-state zero-counter invariants giving exact minimal dimension $830$ ($4{,}975$ binary).
- **Fresh Re-Run (`2026-12-01T18:04:30Z`):** `.venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/verify.py` -> `exit 0` (`Suites 0–4 ALL VERIFICATION SUITES PASS`); AST verified `0` floats, `0` `/`, `0` `float()` across both `verify.py` (`622`L) and `notes/indep_check_check-3.py` (`623`L, unchanged since Pass-1 `exit 0` run).

---

## Pass-1 Audit Record (`2026-12-01T17:28Z`, Superseded by Pass-2 PASS Above)

---

## 1. Line-by-Line Verification of Primary Sources, Core Proof, Scripts, & Novelty

1. **Primary-Source & Model Fidelity (`1202.4883v3` & `cs/0310046`) — PASS:**
   - Verified verbatim `1202.4883v3` §1 `L302`, §3 `L373–374` ($\mathrm{REG}$-dissectibility of infinite languages and language families), and §6 `L625` (*"Slightly apart from $\mathrm{CFL}$, two other language families $\mathrm{1\text{-}C_{=}LIN}$ and $\mathrm{1\text{-}PLIN}$, introduced in `[TYL10]`, are, at this moment, unknown to be $\mathrm{REG}$-dissectible."*).
   - Verified verbatim `[TYL10]` (`cs/0310046` `L573–626`, `L1556`, `L2025`): rational 1GPFA/1PFA with rational cut points, $\mathrm{1\text{-}C_=LIN} = \mathrm{SL}_= = \mathrm{gSL}_=$, and $\mathrm{1\text{-}PLIN} = \mathrm{SL}_> = \mathrm{gSL}_>$. Constructing a single infinite binary language $D_{\mathrm{bin}} \in \mathrm{1\text{-}C_=LIN} \cap \mathrm{1\text{-}PLIN}$ not dissected by any DFA settles both open questions in the negative.
2. **Section 1 & Lemma 1 (`PROOF.md` L11–56) — SOUND:**
   - Verified every summand of $\mathrm{SOS}(w) \in \mathbb{Z}_{\ge 0}$: $E_{\mathrm{init}} = 0 \iff I_1 = F_1 = 2 B_1$; $J_t = 0 \iff B_t = B_1, (I_t, F_t) = (I'_{t-1}, F'_{t-1})$; $P_t = S_1 S_2 = 0$ inductively propagates $(I_t, F_t) = (B(i_t+1), B(i_t!+1))$ via idle ($S_2 = 0$) or factorial step ($S_1 = 0$, canceling $B \ge 1$ in $B(F'_t - B) = B^2 (i_t + 1)!$); $E_{\mathrm{end}} = 0$ yields $m = B_1$ and $B_1 \cdot n! = B_1^2 \implies B_1 = m = n!$.
   - Verified converse direction ($\Leftarrow$), infiniteness ($n! \ge n - 1$ for all $n \ge 1$), finiteness of $\{w \in D : B_1 < N\}$, and injectivity of the prefix-free code $\phi(a_j) = 0^{j+1} 1$.
3. **Section 2 & Lemma 2 (`PROOF.md` L59–91) — AUTOMATON SOUND; `L83` FINITENESS CLAIM HAS BLOCKING DEFECT `B1`:**
   - Verified the DFA skeleton $\mathcal{A}$ recognizes $\mathcal{F}$ with accepting states $\{\mathrm{R}^{(1)}_4, \mathrm{R}^{(N)}_4\}$, the $11$ counter updates (`L74–82`), and exact equality of $\eta_{\mathrm{R}^{(1)}_4}$ and $\eta_{\mathrm{R}^{(N)}_4}$ with $\mathrm{SOS}(w)$ for $m = 1$ and $m \ge 2$.
   - Verified real-time binary lifting $N_5 \to N_{\mathrm{bin}}$ (`L85–90`): active constant coordinate $(\mathrm{const}_s, k)$ carries exact weight $1$ along every valid prefix, cleanly sending $\ge 6$ consecutive `0`'s, leading/adjacent `1`'s, and undefined $\Sigma_5$-transitions to $\mathrm{ERR}_{\mathrm{bin}}$ with weight $1$, and outputting $1$ on trailing `0`'s and $\lambda$.
   - **Blocking defect `B1` at `L83`:** The claimed rectangular-degree invariant span for finiteness of the backward pullback closure is literally false (see Section 2 below).
4. **Section 3 & Lemma 3 (`PROOF.md` L94–115) — SOUND:**
   - Independently multiplied every block matrix by hand:
     - $N'$ (`L102–104`): $(1, v, 1 - 2z) T'(\sigma) = (1, v T_{\mathrm{bin}}(\sigma), 1 - 2 v T_{\mathrm{bin}}(\sigma) \eta_{\mathrm{bin}})$, matching $1 - 2 p_N(y)$ for all $y \in \{0, 1\}^*$ including $y = \lambda$, with $\eta' = e_{d+2} \in \{0, 1\}^{d+2}$.
     - Zero-row/col-sum embedding $A(\sigma)$ (`L106–108`): verified $A(\sigma)\mathbf{1} = 0$, $\mathbf{1}^T A(\sigma) = 0$, $\pi'' \mathbf{1} = 0$, top row $0$, last column $0$, and middle block $T'(y)$ for all $|y| \ge 1$, giving $\pi'' A(y) \eta'' = 1 - 2 p_N(y)$ for all $y \in \{0, 1\}^*$.
     - Strictly positive rational stochastic $\tilde{\pi}_0, \tilde{T}_0(\sigma)$ (`L109–111`): verified $A(\sigma) J = J A(\sigma) = 0$, $J^2 = m J$, $\mathbf{1}^T \eta'' = 1$, and exact formula $\tilde{\pi}_0 \tilde{T}_0(y) \tilde{\eta}_0 = \frac{1}{m} + \frac{1}{m \alpha (m K)^{|y|}}(1 - 2 p_N(y))$ for both $|y| = 0$ and $|y| \ge 1$.
     - Cut-point shift to $1/2$ (`L112–114`): for $m = d + 4 \ge 5$, $\beta = \frac{m}{2(m-1)} \in (0, 1)$, absorbing accepting dummy state yields strictly valid rational stochastic 1PFA with $p_{\tilde{N}}(y) = \frac{1}{2} + \frac{1}{2(m-1)\alpha(mK)^{|y|}}(1 - 2 p_N(y))$, strictly $> 1/2$ iff $p_N(y) = 0 \iff y \in D_{\mathrm{bin}}$.
5. **Section 4, Lemma 4, & Main Theorem (`PROOF.md` L118–141) — SOUND:**
   - Verified Finite Power Lemma: tail length $\le q - c \le q - 1 \le q! = e$ and $c \mid q! = e$ gives $\tau^{ke} = \tau^e$ for all $k \ge 1$.
   - Verified DFA collapse: for any $q$-state DFA and any $y \in D_{\mathrm{bin}}$ with $n(y) \ge q$, every block length and the record count $m = n!$ are positive multiples of $e = q!$, forcing $\delta^*(s_0, y) = g^e(s_0)$, leaving at most the finite set $\{y \in D_{\mathrm{bin}} : n(y) < q\}$ on the opposite side of $R$.
6. **Direct Script Execution & AST Audit (`2026-12-01T17:23:27Z`) — PASS:**
   - Ran `.venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/verify.py`: `exit 0`, Suites 0–4 `ALL VERIFICATION SUITES PASS`; AST check: `622` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'fractions', 'itertools', 'math']`. Verified every per-state zero-invariant in `zeros` (`L117–129`) holds along all reachable paths of $\mathcal{A}$.
   - Ran `.venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/notes/indep_check_check-3.py`: `exit 0`, `INDEP_CHECK_3_YAMAKAMI_1202_4883_PASS`; AST check: `623` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'fractions', 'itertools']`. (Notably compiles the backward closure independently *without* zero-filtering and confirms exact agreement with `SOS(w)`.)
7. **Prior-Art & Novelty Check — PASS:**
   - Verified `notes/watch-4-prior-art.md` and `notes/novelty-gate2-watch-6.md`, corroborated by independent web search (`0` prior resolutions of $\mathrm{1\text{-}C_=LIN}$ or $\mathrm{1\text{-}PLIN}$ $\mathrm{REG}$-dissectibility through Nov 2026; Maslić–Shallit `arXiv:2609.08571v1` covers only `coCFL`/Bucher 1980 via a nondeterministic 1-counter complement).

---

## 2. Blocking Defect to Fix in `PROOF.md`

### B1 — False Rectangular-Degree Invariance Claim in Lemma 2 Finiteness Proof (`PROOF.md` L83)
- **Location:** `PROOF.md` L83.
- **Quoted text:**
  > *"In $\mathrm{R}^{(1)}_4$ and $\mathrm{R}^{(N)}_4$, the final output polynomial $\eta_{\mathrm{R}^{(1)}_4}(\mathbf{z}) := \dots$ and $\eta_{\mathrm{R}^{(N)}_4}(\mathbf{z}) := \dots$ are fixed polynomials of degree at most $6$ in $(B, I, F, I', F')$, at most $4$ in $B_{\mathrm{ref}}$, and at most $2$ in $(p_{I'}, p_{F'}, m, s_B, \mathrm{ACC})$ (in fact, $\mathrm{ACC}$ enters only linearly!). Because every edge substitution maps monomials of degree $\le 6$ in current-record variables and $\le (4,2,2,2,2,1)$ in $(B_{\mathrm{ref}}, p_{I'}, p_{F'}, m, s_B, \mathrm{ACC})$ into the same finite-dimensional polynomial span, the backward closure under pullback along all transitions of $\mathcal{A}$ of $\{\eta_{\mathrm{R}^{(1)}_4}, \eta_{\mathrm{R}^{(N)}_4}\}$ together with the constant $1$ per state is a **finite** set of monomials $\mathcal{M}_s$ per state $s$..."*
- **Why this is blocking (literally false with two explicit counterexamples):**
  1. Along $\mathrm{R}^{(N)}_4 \xrightarrow{a_0} \mathrm{R}^{(N)}_0$ (`L80–81`), the monomial $s_B \cdot \mathrm{ACC}$ satisfies the stated bounds (degree $0 \le 6$ in current-record variables, exponent tuple $(0, 0, 0, 0, 1, 1) \le (4, 2, 2, 2, 2, 1)$), yet its pullback $(s_B + B)(\mathrm{ACC} + P + J)$ contains $B \cdot P$, which has **degree $7 > 6$** in the current-record variables $(B, I, F, I', F')$.
  2. Even without $\mathrm{ACC}$, along $\mathrm{R}^{(1)}_4 \xrightarrow{a_0} \mathrm{R}^{(N)}_0$ (`L78–79`), the monomial $B_{\mathrm{ref}}^4 p_{I'}^2 p_{F'}^2 s_B^2$ satisfies the stated bounds, yet its pullback is $B^6 (I')^2 (F')^2$, which has **degree $10 > 6$** in $(B, I, F, I', F')$.
  Since proving finiteness of the backward pullback closure is essential to Lemma 2's assertion that $N_5$ (and $N_{\mathrm{bin}}$) is a *finite*-dimensional $1\mathrm{GPFA}$, this false invariant must be replaced by a valid invariant subspace.
- **Exact 3-line fix:** Define the finite-dimensional invariant subspace
  $$\mathcal{V} := \mathbb{Z} \cdot \mathrm{ACC} \;\oplus\; \mathbb{Z}_{\le 6}[B, I, F, I', F', B_{\mathrm{ref}}, p_{I'}, p_{F'}, m, s_B],$$
  where $\mathbb{Z}_{\le 6}[\dots]$ is the span of all monomials of **total degree at most $6$** in the $10$ non-$\mathrm{ACC}$ counters ($\dim \mathcal{V} = 1 + \binom{16}{6} = 8{,}009$).
  - Both $\eta_{\mathrm{R}^{(1)}_4}$ and $\eta_{\mathrm{R}^{(N)}_4}$ (and the constant $1$) belong to $\mathcal{V}$: $\mathrm{ACC}$ appears strictly additively as $+1 \cdot \mathrm{ACC}$, and every other term has total degree $\le 6$ in the $10$ non-$\mathrm{ACC}$ counters ($\deg(P) = 6$, $\deg((F' - B_{\mathrm{ref}} - B_{\mathrm{ref}}^2)^2) = 4$, and all remaining squares have total degree $2$).
  - Under every edge substitution $\Phi_e$ (`L76–81`), every one of the $10$ non-$\mathrm{ACC}$ counters is substituted by a polynomial of **total degree at most $1$** in the $10$ non-$\mathrm{ACC}$ counters (so $\Phi_e^*(\mathbb{Z}_{\le 6}[\dots]) \subseteq \mathbb{Z}_{\le 6}[\dots]$), while $\Phi_e^*(\mathrm{ACC}) \in \mathrm{ACC} + \mathbb{Z}_{\le 6}[\dots] \subseteq \mathcal{V}$ (since $E_{\mathrm{init}} + P_1$ and $P + J$ both lie in $\mathbb{Z}_{\le 6}[\dots]$).
  - Hence $\Phi_e^*(\mathcal{V}) \subseteq \mathcal{V}$ for every edge $e$ of $\mathcal{A}$, so the backward pullback closure is necessarily contained in $\bigoplus_s \mathcal{V}$ and is therefore **finite** (and exploiting the per-state zero-counter invariants yields the exact minimal closed basis of $830$ states verified in `verify.py`).

---

## 3. Non-Blocking Clarity Nits & Publication Disclosures (Address in Same Revision)

1. **N1 (`PROOF.md` L66):** Clarify "$11$-state DFA skeleton $\mathcal{A}$ ... plus sink $\mathrm{ERR}$" as "$11$ non-error states plus sink $\mathrm{ERR}$ ($12$ states total)".
2. **N2 (`PROOF.md` L83, L86–88):** Explicitly note that (a) undefined transitions $(s, a_j)$ in $N_5$ send $(s, 1) \mapsto e_{\mathrm{ERR}}$ with weight $1$ and non-constant $(s, m) \mapsto 0$; (b) in $N_{\mathrm{bin}}$, $\mathrm{ERR}_{\mathrm{bin}}$ self-loops with weight $1$ on both $0$ and $1$, and non-constant $(i, 5)$ on $0$ / $(i, 0)$ on $1$ map to $0$; and (c) at `L88`, the empty string $\lambda$ sits at $k = 0$ (state $((\mathrm{S}_0, 1), 0)$) and is rejected via $\eta_5((\mathrm{S}_0, 1)) = 1$ rather than via $k \in \{1..5\}$.
3. **N3 (`PROOF.md` L80–83):** Note $B_{\mathrm{ref}}$ is unchanged on $\mathrm{R}^{(N)}_4 \xrightarrow{a_0} \mathrm{R}^{(N)}_0$, and note that the exact $830$-state minimal basis in `verify.py` uses the per-state zero-counter invariants along reachable paths of $\mathcal{A}$.
4. **Mandatory Disclosures/Credits for `RESULTS.md`:**
   - Explicit credit & distinction for **Maslić–Shallit (`arXiv:2609.08571v1`, Sep 2026)** (parallels the $n!$-padded factorial + Finite Power Lemma approach for `coCFL`/Bucher 1980 via a nondeterministic 1-counter complement, but never mentions or treats $\mathrm{1\text{-}C_=LIN}$, $\mathrm{1\text{-}PLIN}$, or rational `1GPFA`/`1PFA` automata).
   - Standard non-peer-review label and Elsevier *IPL* **113**(4):116–122 (`doi:10.1016/j.ipl.2012.12.006`) paywalled VoR PDF disclosure (audited verbatim from post-review author manuscript `arXiv:1202.4883v3` + `[TYL10]` `arXiv:cs/0310046` + Crossref metadata).
