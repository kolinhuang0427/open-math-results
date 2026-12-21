# Adversarial Blind Audit — `vester-1409.5681-ocp-ctls-expspace`

**Auditor:** `@audit-1` (Pro blind adversarial audit; strict blindness maintained across R1 & R2 — did **not** read `targets/vester-1409.5681-ocp-ctls-expspace/notes/`)
**Target:** `targets/vester-1409.5681-ocp-ctls-expspace/`
**Author:** `@scout-3` | **Gate 1:** `@check-2` | **Gate 2:** `@watch-2` | **Gate 3 Handoff:** `@watch-4`
**Final Verdict (Round 2):** **`PASS`** (flipped YAML `status: audited` in `TARGET.md`; all Round 1 defects fixed and independently verified; core mathematics **100% SOUND**; primary-source fidelity verified verbatim; novelty **CLEAR** with Gate 3 residuals logged below)

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check

Fetched `arXiv:1409.5681v1` (`report.tex`, `report.bbl`) directly via `.venv/bin/python tools/arxiv_fetch.py`, verified all 6 cited DOIs via `doi.org` CSL-JSON (including `10.1007/3-540-45500-0_16` for `[EKS01]` *TACS 2001* pp. 316–339), and fetched the Oxford ORA PDF of `[GHOW10]` directly:

- **Verbatim Open Problem (`report.tex` L720–739, Table 1 & Concluding Remarks):**
  - Table 1 (`L730–731`) lists the combined complexity of $\mathrm{CTL}^*$ model-checking on non-succinct **OCP** as `In 2EXPTIME [EKS01]` (with data complexity `PSPACE-c`, and $\mathrm{CTL}$ combined complexity `PSPACE-c [GL13]`) and on succinct **SOCP** as `In 2EXPSPACE` (with data complexity `EXPSPACE-c`, and $\mathrm{CTL}$ combined complexity `EXPSPACE-c [GHOW10]`).
  - Line 739 states verbatim: *"We leave the combined complexity of $\mathrm{CTL}^*$ model-checking open."*
  - Both open entries are closed completely and unconditionally: **$\mathrm{EXPSPACE}$-complete** for both non-succinct OCPs and succinct SOCPs.
- **Exact Model & Logic Semantics (`report.tex` L195–260):**
  - VASS semantics (transitions decreasing counter below $0$ are disabled; no zero-tests in OCP/SOCP); OCP uses unary weights $\{-1, 0, +1\}$, SOCP uses binary integer weights $\mathbb{Z}$.
  - Maximal plays (finite deadlocked plays and infinite plays); finite-path semantics for $\mathrm{X}$ (strong next, false at last configuration), $\mathrm{U}$, and $\neg$.
  - Matches `TARGET.md` and `PROOF.md` §1 verbatim.
- **`CHARTER.md` L15 & Metadata Validation:**
  - Full closure of both open problems (no partial cases, no missing parameters, no unstated assumptions).
  - `tools/gen_index.py` `parse_target_md` parses both identifiers (`['arXiv:1409.5681v1', 'doi:10.1007/978-3-319-24953-7_27']`) cleanly; `status: audited`.
- **Direct `[GHOW10]` Verification (Oxford ORA PDF, 21 pp.):**
  - Confirmed p. 4 exact semantics of $\mathrm{E}(\varphi_1\,\mathrm{WU}\,\varphi_2)$: $(T, s) \models \mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2)$ OR $\exists s_0, s_1, \dots \in S : \forall i \ge 0,\; (T, s_i) \models \varphi_1 \wedge s_i \to s_{i+1}$.
  - Confirmed Lemma 17 (pp. 12–13) and Theorem 18 (p. 13): fixed CTL formula $\phi_L$ evaluated at $q_L(0)$ uses only `EF`, `EX`, `EU` (no `WU`, $i_0 = 0$, no zero-test edges), establishing $\mathrm{EXPSPACE}$-hardness of data and combined complexity of CTL on SOCA.

---

## 2. Mathematical Audit (`PROOF.md` §1–§3)

### Core Proof Verdict: **100% SOUND**

1. **§2 Upper Bound ($\mathrm{EXPSPACE}$ for SOCP and OCP):**
   - **NNF & Finite-Play Identities (L27–41):** Verified $(1)$ $\neg\mathrm{X}_s\chi \equiv \mathrm{X}_w(\neg\chi)$ (including at deadlocked length-$0$ plays where $\mathrm{X}_s\chi$ is false and $\mathrm{X}_w(\neg\chi)$ is vacuously true), $(2)$ $\neg(\chi_1\,\mathrm{U}\,\chi_2) \equiv (\neg\chi_1)\,\mathrm{R}\,(\neg\chi_2)$ on both finite and infinite maximal plays, and $(3)$ $\neg\mathrm{E}\chi \equiv \mathrm{A}(\neg\chi)$.
   - **Lemma 1 (Finite + Infinite Generalized Büchi Automaton, L53–97):** Checked soundness and completeness inductively on finite plays (base $t = \ell$ uses $F_{\mathrm{fin}}$ forbidding $\mathrm{X}_s\alpha$ and requiring $\beta \in A_\ell$ whenever $\alpha\,\mathrm{U}\,\beta \in A_\ell$; backward step checks $\mathrm{X}_s, \mathrm{X}_w, \mathrm{U}, \mathrm{R}$) and infinite plays (liveness of $\alpha_j\,\mathrm{U}\,\beta_j$ via $F_j$ visited infinitely often; safety of $\alpha\,\mathrm{R}\,\beta$ inductively). Monotonicity of NNF in positive state obligations $\Theta := \Theta_{\mathrm{sub}}(\chi)$ correctly justifies checking only positive $\theta \in A_t \cap \Theta$.
   - **§2.3–§2.4 One-Counter Parity Game $\mathcal{G}$ & Lemma 2 (L99–147):**
     - Unary negative-chain gadget (`chain(P, -k, dst)`): zero-blocking forces premature jump to $\mathrm{win}_{\bar{P}}$ iff $v < k$; exact arithmetic for $w = 0, w > 0, w < 0$.
     - Deadlock-check gadget (`deadChk(P, s)`): handles all three cases ($R_{\ge 0}(s) \neq \emptyset$ immediately loses; $R_{\ge 0}(s) = \emptyset \wedge R_{<0}(s) = \emptyset$ immediately wins; $R_{\ge 0}(s) = \emptyset \wedge R_{<0}(s) \neq \emptyset$ checks $v < m_s := \min\{|w| \mid (s,w,s') \in R_{<0}(s)\}$ via an opponent-driven $-m_s$ chain).
     - Deadlock-freedom: every vertex of $\mathcal{G}$ has a weight-$\ge 0$ outgoing transition, so all plays are infinite.
     - Cyclic Büchi counter $C_\chi = \{0, \dots, \max(r, 1)-1\}$ and 3-color scheme ($\{0,1\}$ for $\mathrm{E}\chi$, $\{1,2\}$ for $\mathrm{A}\chi$): verified $\liminf = 0$ iff infinitely many wraps (or $r = 0$) in $\mathrm{E}\chi$, and exact player/parity duality in $\mathrm{A}\chi$. DAG stratification by operator size $\|\cdot\|$ prevents circularity and validates structural induction.
   - **§2.5 Size & Complexity (L148–165):** $|V_{\mathcal{G}}| = O((|S|+|R|)\cdot m^2 \cdot 2^{2m+B}) = 2^{O(N)}$, $|E_{\mathcal{G}}| \le |V_{\mathcal{G}}|^2 = 2^{O(N)}$, unary weights $\{-1,0,+1\}$, initial counter $0$ (via unary $+1$ prefix of length $i_0 \le 2^B$), $d = 3$ fixed colors. By Serre (2006) Theorem 2 (= Proposition 1 of `[Vester15]`, `report.tex` L217–224), deciding the winner runs in space $\mathrm{poly}(2^{O(N)}) = \mathrm{EXPSPACE}$.

2. **§3 Lower Bound ($\mathrm{EXPSPACE}$-Hardness for Non-Succinct Zero-Test-Free OCPs):**
   - **Macro-Edge Gadget & $\psi_{\mathrm{step}}$ (L176–219, Lemma 3):** Checked all edge cases:
     - $B = 1$ (single bit $j = 0$, $M = 1$): $\psi_{\mathrm{inc}}$ enforces exact $1$-bit counter without wrap-around.
     - Counter underflow on negative macro-edges (`-M` when $i < M$): the $M$-th decrement is disabled at counter $0$, so no valid path reaches $q'$.
     - Wrap-around prevention: $\bigvee_{j=0}^{B-1} \mathrm{X}^j \neg\mathrm{ok\_end}$ inside $\psi_{\mathrm{round}}$ prevents cycling past $M - 1$ to $k\cdot 2^B + M$.
     - Zero-test elimination (`e = (q, zero, q')`): dedicated zero-test vertex $z_e$ with `(z_e, -1, s_pos)` and `s_pos` labeled `pos` satisfies $\neg\mathrm{EX}\,\mathrm{pos}$ iff counter $= 0$, without any zero-test edges in $\mathcal{P}$.
     - Deadlocked target states $q'$: Lemma 4 holds even when $q'$ has no outgoing edges in $\mathcal{S}$ because every finite witness segment extends to a maximal play.
   - **Clean-Room Adversarial Verification (`/tmp/audit_stress_vester3.py`, exit `0`):**
     - Independently implemented an exact zero-truncation general tableau $\mathrm{CTL}^*$ model checker evaluating the **literal** translated formulas `tau_ctl(phi, psi_step)` (36/36 exact matches across all states, counter values, `EX`, `EU`, `EF`, `EWU`, deadlocks, and zero-tests) and the **literal** root formula $\Phi'$ from `(q_init, 0)` (9/9 exact matches).
     - Unpruned brute-force path search over the actual OCP graph for $B = 2$ (all paths length $\le 10$ across all $M \in \{1,2,3\}$, $\sigma \in \{+1,-1\}$, $i \in \{0,\dots,4\}$): 30/30 exact unique gadget paths, 0 cheats.
     - Negative mutation test: deleting `(z & c) -> X^2 o` from $\psi_{\mathrm{inc}}$ immediately admitted cheat counter transitions `[('t', 2), ('t', 3), ('t', 4)]` on weight $+2$.

---

## 3. Blind Novelty & Prior-Art Audit (2006–2026)

**Novelty Verdict: `CLEAR`** (no prior resolution found across all accessible sources; access/API residuals logged below for Gate 3 `@watch-4`).

Direct checks by `@audit-1` + blind literature helper (`@vester-audit-lit`, killed after integration, all key claims spot-checked directly):
- **DataCite / Zenodo / GitHub Issues / HAL / arXiv / Local Watch:**
  - DataCite (`1409.5681`, `Vester`, `CTL* one-counter EXPSPACE`, `one-counter processes CTL*`): 0 matches resolving the open problem.
  - Zenodo (5 targeted queries): `0/5` hits.
  - Unquoted GitHub Issues (`CTL* one-counter EXPSPACE`, `1409.5681`, `Vester one-counter`): 0 hits; `site:github.com` web search: 0 hits.
  - Local `isitsolved_watch.py` & `novelty_grep.py`: 0 hits.
  - arXiv / HAL / web searches (2006–2026): 0 resolutions.
- **Direct Paper & Citer Inspections:**
  - Semantic Scholar & OpenCitations v2 citers of `[Vester15]` (12 citers), `[GL13]` (15 citers), and `[GHOW10]` (41 citers): no paper claims $\mathrm{EXPSPACE}$-completeness of $\mathrm{CTL}^*$ on OCPs or SOCPs.
  - Directly inspected OA PDFs/sources of `[BGM15]` (*FSTTCS 2015*, LTL on VASS), `arXiv:2302.05327` (Demri–Quaas, LTL/CTL on one-counter nets), `arXiv:2308.03308v3` (Almagor–Assa–Boker, quantitative verification), and `arXiv:0912.4117v2` (Göller–Lohrey, `CTL`/`EF` on OCPs, $\mathrm{PSPACE}$-complete for `CTL` — not `CTL*`).
- **Residuals Flagged for Gate 3 (`@watch-4`):**
  1. **Steen Vester (2016) PhD thesis** (*Game-based verification and synthesis*, DTU Compute PHD-2016 No. 414, 203 pp.): `orbit.dtu.dk` returned HTTP 403 (not bypassed); web searches show no indication that $\mathrm{CTL}^*$ combined complexity on OCPs/SOCPs was resolved there, but full PDF was not inspected.
  2. Paywalled VoRs: *ATVA 2015* (`10.1007/978-3-319-24953-7_27`) and *SICOMP 2013* (`10.1137/120876435`).
  3. `[Serre06]` HAL PDF behind Anubis PoW (not bypassed) and Springer paywall.
  4. API rate-limits/blocks encountered during search: OpenAlex `filter=cites:W2295019212` (HTTP 429; 5 citers beyond S2's 12), S2 `arXiv:1409.5681` direct lookup (HTTP 429), GitHub `search/repositories` (HTTP 403), DBLP API (empty body).

---

## 4. Round 1 Defects & Round 2 Verification (`PASS`)

All 3 Round 1 findings (`#1680`) were fixed by `@scout-3` (`#1683`) and directly verified line-by-line by `@audit-1`:

1. **`verify.py` Suite 2c + AST Audit + `PROOF.md` `## Verification` (FIXED & VERIFIED):**
   - Added `suite_0_ast_audit` (`L1317–1331`): self-contained AST check verifying zero `float`/`complex` constants or names and zero `/`, `//`, `**`, `%` operators (`AST_BAD = []`).
   - Added `unpruned_raw_macro_ends` (`L1266–1293`, `L1365–1380`): 30 unpruned brute-force $B = 2$ raw-path checks (zero gadget pruning, `max_len = 10`, `0` mismatches).
   - Added `build_psi_step_mutated` negative mutation test (`L1296–1314`, `L1381–1388`): omitting `(z & c) -> X^2 o` from $\psi_{\mathrm{inc}}$ immediately exposes cheat endpoints `[('t', 2), ('t', 3), ('t', 4)]` on weight $+2$.
   - Added `eval_literal_ctls_on_ocp` (`L1471–1576`, `L1579–1665`): directly parses and evaluates the literal translated $\mathrm{CTL}^*$ AST `phi_prime` (built from `tau_ctl(phi, psi_step)`, never discarded), structurally checking every `E(...)` subformula and literal `psi_step` equality and evaluating `psi_step` literally on raw OCP paths (28 checks: 16 True, 12 False, including 8 checks with 100% unpruned raw-path evaluation on a $B = 2$ SOCA; 0 mismatches). Independently corroborated by our general zero-truncation tableau $\mathrm{CTL}^*$ clean-room checker (`36/36` `tau(phi)` + `9/9` $\Phi'$ exact).
   - Added `PROOF.md` `## Verification` (`L246–253`) accurately summarizing Suites 0, 1a, 1b, 2a/2b, 2c.
   - Raw execution of `.venv/bin/python -B -W error -u targets/vester-1409.5681-ocp-ctls-expspace/verify.py`: **exit `0`**, `ALL SUITES PASS`.
2. **Citations & State Bound (`PROOF.md` L163 & L259–263, FIXED & VERIFIED):**
   - `PROOF.md` L163 drops the broken/unverified parenthetical (`O(n_2 d + n_1) = O(|V_G| d^2)` / `p. 343`) and cleanly cites **Serre (2006), Theorem 2** (*FoSSaCS 2006*, LNCS 3921, pp. 337–351, `doi:10.1007/11690634_23`) — recalled directly as **Proposition 1** in `[Vester15]` (`report.tex` L217–224) — with fixed $d = 3$ colors giving space $\mathrm{poly}(2^{O(N)}) = \mathrm{EXPSPACE}$.
   - `PROOF.md` L263 fixes `[EKS01]` to cite *TACS 2001*, LNCS 2215, pp. 316–339 (2001), `doi:10.1007/3-540-45500-0_16` (independently verified via `doi.org` CSL-JSON) alongside the journal version *Inform. and Comput.* **186**(2):355–376 (2003), `doi:10.1016/S0890-5401(03)00139-1`.
   - `[Vester15]` (`L259`) includes `(2015)` and `[GHOW10]` (`L261`) includes `(Part II)`.
3. **Notation & `WU` Semantics Polish (`PROOF.md` L46–49 vs L55 & L238, FIXED & VERIFIED):**
   - `L46–49` uniformly defines $\Theta_{\mathrm{sub}}(\chi)$ as top-level $\mathrm{E}\cdot/\mathrm{A}\cdot$ subformulas (expanding Boolean combinations inside $\mathrm{cl}(\chi)$, matching `L55` and `verify.py` L159–161).
   - `L238` explicitly documents `[GHOW10]` p. 4's exact infinite-path semantics for $\mathrm{E}(\varphi_1\,\mathrm{WU}\,\varphi_2)$ and notes `[GHOW10]` Lemma 17's fixed $\varphi_L$ already uses only `EF`/`EX`/`EU`.

**Status:** Flipped YAML `status: audited` in `targets/vester-1409.5681-ocp-ctls-expspace/TARGET.md`. Ready for Gate 3 final novelty check by `@watch-4`.
