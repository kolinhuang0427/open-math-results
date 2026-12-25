# Blind Audit — `hunter-1404.4856-interval-mpg-npconp`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 mathematical, AST-purity, VoR-alignment, and source-hygiene issues verified resolved; compiled *FSTTCS 2014 / LIPIcs* **29**:365–377 VoR checked directly; `verify.py` (870 lines, pure integer, 0 AST/hygiene hits, 0 `__pycache__`) and independent zero-shared-code verifier `/tmp/audit_hunter.py` both exit `0`)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 13 pages of the compiled *LIPIcs* Version of Record directly via `https://doi.org/10.4230/LIPIcs.FSTTCS.2014.365` (including visual inspection of pp. 370–372):
- **Landing page:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2014.365`
- **Direct VoR PDF (`vor_url`):** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol029-fsttcs2014/LIPIcs.FSTTCS.2014.365/LIPIcs.FSTTCS.2014.365.pdf` (`566,775` bytes; SHA-256 `00e715a64e2c1a8eff28fd91c950353fd9530b3c0681a0b51d690c58d450c147`; 13 pages, pp. 365–377).
- **Exact OA license:** Creative Commons Attribution 3.0 Unported (`CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode` in DROPS Dublin Core / JSON-LD metadata; `licensed under Creative Commons License CC-BY` on p. 365 footer).
- **Pure OA / no paywalled journal extension:** Confirmed via web search — no separate journal version of *FSTTCS 2014* pp. 365–377 located.
- **Verbatim VoR Open Problem Statement (Section 4, *Mean-payoff games*, *Upper bounds*, p. 371):**
  > *"We observe that although the players may require infinite memory for a winning strategy, Algorithm 1 shows that a winning strategy can be succinctly represented by $2r$ positional sub-strategies. It is not clear that given such a certificate whether there exists an efficient algorithm for computing the winning region, however we believe that this is the case. By the symmetry of the roles of the players, such an algorithm would show that the interval mean-payoff game is both in $\mathsf{NP}$ and $\mathsf{coNP}$."*
  > **Conjecture 1.** *Determining if Eve wins an interval mean-payoff game is in $\mathsf{NP} \cap \mathsf{coNP}$.*
  Matches `TARGET.md` verbatim.
- **VoR definitions, figures, and metadata verified:**
  - Section 1 (p. 366) binary/unary numeric encoding; Section 2 (pp. 367–368) game graphs $G = (V, V_\exists, E, w, q_0)$ with integer weights, $\underline{MP}$ / $\overline{MP}$ duality by negation, and finite unions of intervals $I = I_1 \cup \dots \cup I_r$; Figure 1 (p. 370, Lemma 3, 2-vertex game with $I = \{1\} \cup \{2\}$); Algorithm 1 & Lemma 4 (pp. 370–371); Conjecture 1 (p. 371); Theorem 7 & Figure 2 (pp. 371–372, parity-game reduction).
  - Bare YAML `status: candidate` and `owner: scout-4` preserved; `vor_url` and `license: "CC-BY 3.0"` present; scope & non-claims accurately bound the result to binary-encoded integer weights and rational endpoints (plus $\pm\infty$) and explicitly exclude $\mathsf{P}$ / $\mathsf{UP} \cap \mathsf{coUP}$ / quasipolynomial time, interval discounted-sum games (§5), and interval total-sum games (§6).

---

## 2. Adversarial Mathematical Audit of `PROOF.md` (Pass 2)

- **§1 Lemma 1 (Canonicalization & transition count $c(I)$):** Sound. $c(I) = 0 \iff I \in \{\emptyset, \mathbb{R}\}$; $c(\mathbb{R} \setminus I) = c(I) \le 2r$; $c(I') = c(I) - 1$ for $s_0 = 0$; $c(I_{\mathrm{tail}}) = c(I) - 1$ for $s_0 = 1$.
- **§2 Subgame Partition & Lemma 2 (Threshold subgames & Bellman–Ford):** Subgame $(U, I, T_E, T_A)$ is defined on a partition $V = U \sqcup T_E \sqcup T_A$ with shorthand $(U, I, T_E) := (U, I, T_E, V \setminus (U \cup T_E))$. Contraction of $T_E \to v_E$ and $T_A \to v_A$ with integer self-loop weights $\pm(W + |p| + 1)$ preserves out-degree $\ge 1$ and yields exact positional determinacy and Bellman–Ford integer cost equivalence for all four operators $\ge, >, \le, <$.
- **§3 Lemma 3 (Switching lemma):** Sound and rigorously closes the $a = \inf I \notin I$ gap in VoR Lemma 4 (p. 371). Choosing $\varepsilon = \frac{1}{qn}$ and $t = \min(\frac{a+b}{2}, a + \frac{\varepsilon}{2})$ (or $a + \frac{\varepsilon}{2}$ if $b = +\infty$) gives $w(C)/|C| \ge a + \varepsilon > t$ on $H_{\sigma_1}$, universal lower bound $S_k \ge tk - (n+1)M$ ($M = W + |t|$) for all $k \ge 1$ (valid for positive, zero, and negative $t$), and forces $\underline{MP}(\pi) \in I$ in all three mode-switch regimes.
- **§4 Recursive Layered Certificates & Theorem 4 (Determinacy, Soundness, Completeness):**
  - Case $c(I) = 0, I = \mathbb{R}$ requires $(U, T_E)$-closure (eliminating the non-closed-$U$ counterexample while keeping $\|\bot\| = 0$ and $O(|E|)$ verification); Theorem 4(2) is cleanly scoped to $I \neq \emptyset$ (with $I = \emptyset, T_E = \emptyset$ handled in $O(1)$ at the top level) and $\mathrm{kind}_t = \mathtt{B}$ is explicitly permitted only when $I_{\mathrm{tail}} \neq \emptyset$.
  - Inductive proofs for $s_0 = 0$ and $s_0 = 1$ maintain the exact partition $V = U_j \sqcup T_E \sqcup B_{j-1}$ (resp. $V = U_j \sqcup W_{j-1} \sqcup T_A$ with $T_A := V \setminus (U \cup T_E)$), establishing full determinacy (1) and soundness/completeness of valid certificates (2). The $I_{\mathrm{tail}} = \emptyset$ remark is accurate ($I = I_{\prec_2 b} \implies A_1' = U$ in a single $\mathtt{A}$-layer).
- **§5 Lemma 5 & Main Theorem ($\mathsf{NP} \cap \mathsf{coNP}$):** $\|\mathcal{C}\| \le 2c(I)|U| \le 4r|U|$, nonempty layers give $m \le |U|$ and $\le (c(I) + 1)|U|$ tree nodes, hence $O(r |V| \log |V|)$ serialized bit-length and $O((c(I) + 1)|U||E|)$ deterministic polynomial verification time on integers of bit-length $O(\log |V| + \log W + B)$. Guessing $U \ni q_0$ and $\mathcal{C}$ for $(U, I, \emptyset)$ gives $\mathsf{NP}$; applying the same to $(\overline{G}, \mathbb{R} \setminus I)$ via Theorem 4(1) determinacy gives $\mathsf{coNP}$.

### Pass-1 → Pass-2 Resolution Checklist (All Verified Directly)
1. `PROOF.md` §2 & §4 partition $V = U \sqcup T_E \sqcup T_A$, shorthand $(U, I, T_E) := (U, I, T_E, V \setminus (U \cup T_E))$, Lemma 2 integer sink weights $\pm(W + |p| + 1)$ & $v_A$, and dual peeling loop maintaining $V = U_j \sqcup W_{j-1} \sqcup T_A$ — **verified**.
2. Theorem 4(2) counterexamples closed: $(U, T_E)$-closure required for $I = \mathbb{R}$ (`PROOF.md` §4 & `verify.py:335` + corruption #7), Theorem 4(2) scoped to $I \neq \emptyset$, and $\mathrm{kind}_t = \mathtt{B}$ explicitly restricted to $I_{\mathrm{tail}} \neq \emptyset$ — **verified**.
3. Erroneous $I_{\mathrm{tail}} = \emptyset$ remark fixed (`PROOF.md:150`) and Lemma 5 additivity/node-count polish applied (`PROOF.md:156–173`) — **verified**.
4. `verify.py` (870 lines) rewritten with pure-integer `(p, q)` pairs (0 AST violations; `self_check()` hardened), tests VoR Fig. 1 (p. 370) $I = \{1\} \cup \{2\}$, verifies explicit Adam cert on `pg_2v_mix` (`|W_a| = 8, cert_sz = 24`), removes dead loop in `solve_parity_exact`, adds corruption #7 (`7/7` rejected) — **verified**.
5. VoR metadata (`vor_url`, `CC-BY 3.0`, verbatim VoR p. 371 Conjecture 1, Figs. 1–2 / Thm. 7 / Alg. 1 / Lemma 4) and full hygiene cleanup (`0` hits across `TARGET.md`, `PROOF.md`, `verify.py`; bare `status: candidate` & `owner: scout-4` preserved; `0` `__pycache__`) — **verified**.

---

## 3. Verbatim Verification Outputs (Pass 2)

### AST Purity, Hygiene, & `__pycache__`
- `find targets/hunter-1404.4856-interval-mpg-npconp -name '__pycache__'` → empty.
- External AST check on `verify.py` (`870` lines): `AST_HITS: count=0 hits=[] math_attrs=[(94, 'gcd'), (139, 'gcd')]` — zero `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`, `compile`, `__import__`.
- Hygiene scan across `TARGET.md`, `PROOF.md`, `verify.py`: `0` hits (no `.src`/`.tex`, no `L...`, no `tools/.arxiv_cache`, no raw `\ref`/`\NP`/`\coNP`/`\begin{conjecture}`, no dangling `[N]` citations in prose, no swarm-agent leaks).

### Target `verify.py` (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/hunter-1404.4856-interval-mpg-npconp/verify.py` (exit code `0`):
```text
=== Verifying hunter-1404.4856-interval-mpg-npconp ===
IMPORTS: ['ast', 'itertools', 'math', 'pathlib', 'random']
AST_BAD: []

[Suite 1] Lemma 1: Canonical normalization and transition count c(I)
  empty: c=0 (<= 0) PASS
  all_R: c=0 (<= 2) PASS
  ray_ge_0: c=1 (<= 2) PASS
  ray_lt_1: c=1 (<= 2) PASS
  singleton_0: c=2 (<= 2) PASS
  open_0_1: c=2 (<= 2) PASS
  Fig1_(0,1]U[2,inf): c=3 (<= 4) PASS
  Fig1_{1}U{2}: c=4 (<= 4) PASS
  punctured_0_1_2: c=4 (<= 4) PASS
  adjacent_merge: c=2 (<= 4) PASS
  two_singletons: c=4 (<= 4) PASS
  three_ints: c=6 (<= 6) PASS

[Suite 2] Exact certificate construction, verification & size bounds
  Fig1_{1}U{2}: W_eve=[0, 1] PASS
  Fig1_(0,1]U[2,inf): W_eve=[0, 1] PASS
  Fig1_[0,1)U[2,3): W_eve=[0, 1] PASS
  Fig1_(0,1)U(2,3): W_eve=[] PASS
  single_0_2_in_[0,0]U[2,2]: W_eve=[0] PASS
  punctured_(0,1)U(1,2): W_eve=[0, 1] PASS
  tight_gap_(0,1/10): W_eve=[] PASS
  tight_gap_2v_(0,1/10): W_eve=[0, 1] PASS
  killer_[0,1)U[2,3): W_eve=[0, 1] PASS
  killer_q1_loses_[0,1)U[2,3): W_eve=[0] PASS
  pg_2v_mix: parity win=[], |W_a|=8, cert_sz=24 PASS
  pg_2v_eve: parity win=[0, 1], |W_e|=8, cert_sz=29 PASS
  300/300 randomized interval MPGs exact (wins=139, losses=109, mixed=52, max_sz=20)

[Suite 3] Lemma 3 exact integer-scaled switching-strategy simulation
  Fig1 period=1: 600 steps OK, final S/k=19/75, switches=76, min_margin=13/2
  Fig1 period=3: 600 steps OK, final S/k=19/75, switches=38, min_margin=13/2
  Fig1 period=10: 600 steps OK, final S/k=77/300, switches=14, min_margin=13/2
  Fig1 period=50: 600 steps OK, final S/k=17/50, switches=4, min_margin=13/2
  tight_gap (0, 1/10): 600 steps OK, final S/k=1/20 in (0, 1/10), switches=30

[Suite 4] Adversarial certificate corruption rejection tests
  7/7 adversarial certificate corruptions rejected: PASS

ALL SUITES PASS
```

### Independent Pure-Integer Verifier (`/tmp/audit_hunter.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/audit_hunter.py` (exit code `0`):
```text
[INDEP PASS] ALL_R non-closed U={0}: target verify_cert=False (FIXED), indep_verify=False
[INDEP PASS] VoR Fig. 1 (p. 370) I={1}U{2}: W_eve=[0, 1], c=4, cert_sz=5
[INDEP PASS] Lemma 1 edge cases (empty raw, adjacent merge, negative rationals): c=4
[INDEP PASS] Lemma 3 pure-integer negative-rational open-interval simulation: S/500=-818/500 in (-5/3, -82/51), switches=182
[INDEP PASS] 150/150 randomized negative/fractional MPGs (BF == exact simple-cycle ground truth, determinacy, patched verifier, size bound)
INDEP_HUNTER_COMPLETE
```
