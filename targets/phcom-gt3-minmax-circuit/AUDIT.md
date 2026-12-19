# Blind Adversarial Audit (Pass 2): `phcom-gt3-minmax-circuit`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary in either Pass 1 or Pass 2)
- **Date (UTC):** `2026-12-14T18:03Z` (Pass 1 `FAIL` at `17:52Z`; Pass 2 `PASS` at `18:03Z`)
- **Verdict:** **`PASS`** (0 blocking defects; 1 harmless non-blocking arithmetic-parenthetical nit on L130 noted below)
- **Files audited (blind, Pass 2):**
  - Primary sources: Schaefer & Umans `phcom.pdf` (Oct 5, 2008, Problem `[*GT3] MINMAX CIRCUIT`, p. 10); I. Haviv, O. Regev, & A. Ta-Shma, *Theory of Computing* 3(3):45–60, 2007 (`scratch/hrts07.pdf` Theorem 1.1 & `tools/.arxiv_cache/eprint/1806.04080/v003a003.tex` `\label{thm:gapEthreesatB}`)
  - Dependency proof: `targets/phcom-sp3-maxmin-vc/PROOF.md` (and `AUDIT.md`)
  - Target statement & proof: `targets/phcom-gt3-minmax-circuit/TARGET.md`, `targets/phcom-gt3-minmax-circuit/PROOF.md`
  - Independent checker script: `targets/phcom-gt3-minmax-circuit/notes/chk-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Resolution of All Pass-1 Defects

1. **Pass-1 Blocking Defect 1 (Booster orientation & $\deg(s_0^{(a)}) = 2$ invariant) — RESOLVED:**
   `PROOF.md` §4 (L162–169, L180) now specifies the exact **orientation rule** requiring inner $s_0^{(a)}$ to be identified with outer $s_0^{(a)}$ on **both** edges $e_a$ and $f_a$ incident to outer $s_0^{(a)}$ (while edges not incident to $s_0^{(a)}$ may take either orientation). Verified that this preserves $\deg_{H^{(a+1)}}(s_0^{(a+1)}) = 1 + 1 = 2$, fixedness of $s_0^{(a+1)}, s_1^{(a+1)}, w_{a+1}$, and the degree-1 edge-forcing of $e_{a+1}$ in Lemma 3(1) (L180). Confirmed computationally by `notes/chk-1-verify.py` (including negative orientation tests on $k_4 - e$ and miniature $H^{(0)}$).
2. **Pass-1 Blocking Defect 2 (Lemma 1 path-count claim, 0-edge terminal bounces, & unified "clean" definition) — RESOLVED:**
   `PROOF.md` §2 (L28–57) now explicitly allows $0, 1, 2, 3,$ or $4$ path components including 0-edge terminal bounces, unifies **clean** as the 3 unique spanning ($d(W) = 0$) configurations (removing the contradictory L62 remark), and proves Lemma 1 cleanly by contradiction from $d(W) = 0$: a 3-line degree-1 neighbor argument ($a_2, a_5, b_2, b_5$) rules out all 0-edge bounces, leaving only spanning 1- or 2-path linear forests, and all 6 endpoint pairings (up to the two automorphisms) are checked rigorously (with clean (1)–(3) shown unique). Confirmed exhaustively across all $2^{14}$ edge subsets $\times$ terminal-bounce subsets by `notes/chk-1-verify.py` (`clean=3, bad_bounce=75, bad_nonham_sameside=15, bad_zero=1, bad_crossing=34`, 0 violations).
3. **Pass-1 Blocking Defect 3 (Step 2 specification & independent Lemma 2 check) — RESOLVED:**
   `PROOF.md` §3 now puts preprocessing $\Psi \to \Psi'$ first (§3.1), explicitly orders fixed-vertex blocks $B_1, \dots, B_d$ ($d \ge M' \ge 6$) so $B_1$ and $B_d$ are fixed singleton blocks (§3.3 L111), states explicit chaining for universal slot vertices $u_{\ell, s}^{(b)}$ and leaves $z_q$ (L112–113), and checks simplicity and $\deg_{H^{(0)}}(s_0) = 2$ (L115). `notes/chk-1-verify.py` independently constructs full $U$ and $H^{(0)}$ across 7 diverse instances (`r_un = 0`, 1-univ, 2-univ-same-clause, repeated-same-var, all-univ, YES/NO), verifies exact $\tau(G_x') = K + \mathrm{unsat}_{\Psi'}(x)$, checks explicit Hamilton cycles of length $L_0$ through $e_0$ on all YES assignments, checks pad `deg = 2` on YES and NO, and checks exact longest-cycle DFS on miniature widget-chained YES (`20/20`) and NO (`26/32`) graphs.
4. **All Pass-1 Minor Defects & L16 Remark — RESOLVED:**
   - Removed false "$r \ge 4/\varepsilon \implies L_0 - U_0 \ge 2$" claim; proved $L_0 > U_0 \ge 85 \ge 12$ unconditionally for all $r \ge 1$ (L130–131).
   - Fixed intermediate bound `56 -> 57` (L127–128: $(4356 B^2 + 294 B + 50)r + 7 \le (4356 B^2 + 294 B + 57)r \le 4707 B^2 r \le 5000 B^2 r$).
   - Fixed `phcom.pdf` citation page to **p. 10** (`TARGET.md` L2, L16; `PROOF.md` L5, L204) and `HRTS07` citation to Theorem 1.1 (`thm:gapEthreesatB`).
   - Set $k := \max(1, \lceil \log_2(\ln c / \ln(1/(1-\delta))) \rceil) \ge 1$ directly so $L_k / U_k > (L_0 / U_0)^{2^k} \ge c$ is strictly sharp (L158, L177, L184–185, L191–194).
   - Fixed `TARGET.md` L39 bonus subexponential gap exponents ($2^{\Omega(\sqrt{\log N})}$ for $k = \lfloor \log_2 \log r \rfloor$; $2^{\Omega(\log^{1-\eta} N)}$ for $2^k = \Theta(\log^t r)$).
   - Removed the unproved imperfect-completeness remark.

---

## 2. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Full Proof Audit

- **Verbatim match (`phcom [*GT3]`, p. 10):** Simple undirected graph $G = (V, E)$, strict uniform bipartition $(V_{i, b})_{i \in I, b \in \{0, 1\}}$ ($|V_{i, b}| \ge 1$), $f_t(G)$ = longest simple cycle length in $G[\bigcup_{i \in I} V_{i, t(i)}]$, $\mathrm{OPT}(G, \mathcal{V}) = \min_{t \in J^I} f_t(G)$.
- **Complete settlement (31 years open, Ko–Lin 1995):** Establishes $\mathsf{\Pi_2^p}$-hardness of $c$-approximating `MINMAX CIRCUIT` (under both $\mathrm{OPT}/c \le A \le \mathrm{OPT}$ and $\mathrm{OPT} \le A \le c\cdot\mathrm{OPT}$) and $\mathsf{\Pi_2^p}$-completeness of the corresponding gap promise problem for **every** constant $c > 1$. No L15 scope violation; no prior resolution found in bounded literature search.
- **Line-by-line audit (Pass 2):** Verified Lemma 1 (§2), $\Psi \to \Psi'$ exact `unsat` invariance & occurrence bounds (§3.1), `sp3-maxmin-vc` template interface (§3.2), $H^{(0)}$ simplicity / degree-2 pad / constant order $L_0$ / Lemma 2 YES & NO bounds (§3.3–3.4), Lemma 3 degree-2-anchored booster (YES path concatenation, NO Case A/B with simplicity ruling out $q = 2$ and $|\pi_{e_r}| \ge 2$ ensuring $\pi_{e_r} \cup \{e_a\}$ is a simple cycle, strict ratio amplification, twin duplication for strict $|J| = 2$), and Theorem 1 polynomial-time bound $|V(G)| \le 2|V(H^{(0)})| \cdot |E(H^{(0)})|^{2^k}$. All arguments airtight.

---

## 3. Harmless Non-Blocking Nit

- **`PROOF.md` L130:** In the parenthetical for the $r_{\mathrm{ex}}' \ge 1$ case, $|E_{\mathrm{base}}| \ge 57, L_0 \ge 699$ actually corresponds to $r_{\mathrm{ex}}' = 3$ (while $r_{\mathrm{ex}}' \ge 1$ alone yields $|E_{\mathrm{base}}| \ge 36 + 6 + 3 = 45, L_0 \ge 555$, and on every actual $\Psi'$ every clause has $\ge 2$ existential literals so $r_{\mathrm{ex}}' \ge 2 \implies |E_{\mathrm{base}}| \ge 51, L_0 \ge 627$). In all cases $L_0 \ge 86$ and $L_0 > U_0 \ge 85 \ge 12$ hold with massive margin; completely harmless.

---

## 4. What Is Not Established

- **Polynomial-factor inapproximability ($n^{1-\eta}$):** Theorem 1 settles every **constant** factor $c > 1$ in polynomial time (and super-constant factors under quasi-polynomial assumptions); polynomial-time $n^{1-\eta}$-inapproximability for undirected longest cycle remains open even at $\mathsf{NP}$.
- **External PCP/superconcentrator dependency:** Relies on `HRTS07` Theorem 1.1 (`∀∃-3-SAT-B[1-ε, 1]`, *Theory of Computing* 3(3):45–60, 2007).
- **Peer review & formalization:** Internal blind Pro audit and exact finite computation are not external peer review, and the proof is not formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects. Ready for independent Gate 3 final novelty check (`@wch-1`) and Gate 5 coordinator verification (`@coordinator`).
