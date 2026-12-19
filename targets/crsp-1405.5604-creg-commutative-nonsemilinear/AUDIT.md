# Blind Adversarial Audit: `crsp-1405.5604-creg-commutative-nonsemilinear`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T05:44Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 math minor defects; 1 tiny editorial typo on `PROOF.md` l. 20: `"four 4-letter block tokens"` $\to$ `"six 4-letter block tokens"`)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1405.5604/paper.txt` (Crespi Reghizzi & San Pietro, `arXiv:1405.5604v1` / *EPTCS* **151**:216–230, 2014 `doi:10.4204/EPTCS.151.15`, Defs. 1–2 ll. 137–180 & *"Unanswered questions"* p. 229 ll. 933–942)
  - Target statement & Proof: `targets/crsp-1405.5604-creg-commutative-nonsemilinear/{TARGET.md,PROOF.md}`
  - Independent checker & Gate 2 artifacts: `notes/check-1-report.md`, `notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`), `notes/novelty-gate2.md`

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1405.5604/paper.txt` ll. 137–180, 933–942):** Exact match for the partial commutative associative match operator `@`, `C(B) = B^@ ∩ Σ^*`, `CREG`, strict non-emptiness $B \subseteq \tilde{\Sigma}^+ \setminus \mathring{\Sigma}^+$, and the p. 229 open problem (*"whether the only commutative languages that are in CREG are semilinear"*).
- **Full settlement & scope caveats (`CHARTER.md` L15):** Completely resolves the open problem negatively via an explicit binary commutative language $L = C(B) \in \mathbf{CREG}$ with exponential growth $\max\{|w|_b : w \in L, |w|_a = k\} = 12(2^k - 1)$ for all $k \ge 1$. The specific triangular example $\mathrm{com}(\{ba^1\cdots ba^k\})$, `CREG` union/concat/star closures, and `COM-SLIP` closures are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

- **Construction (`PROOF.md` ll. 18–35):** Regularity of $B = B_C \cup B_{\mathrm{seed}} \cup B_Z$ follows from finite-state $|u|_a$-counting intersected with $\pi_{\tilde{b}}^{-1}(\text{regular})$; every word contains at least one undotted $a$ or $b$, obeying $B \subseteq \tilde{\Sigma}^+ \setminus \mathring{\Sigma}^+$. Exact.
- **Part 1 (Commutativity, ll. 51–55):** Order-preserving bijection on $b$-positions and arbitrary bijection on $a$-positions preserve both $\pi_{\tilde{b}}(u_j)$ and $|u_j|_a$ for every thread $u_j$, keeping every thread in its exact component and preserving unique undotted ownership at every position. Completely airtight.
- **Part 2a (Soundness: $k \ge 1$, $4 \mid M$, $8k \le M \le 12(2^k - 1)$, ll. 57–88):**
  - Cross-matching between $\{a, \mathring{a}\}$ and $\{b, \mathring{b}\}$ is undefined, so every thread has $|\pi_{\tilde{b}}(u_j)| = M = 4N$ with $N \ge 1$.
  - Offset $0$ is covered solely by $p_1, p_2 \in R_C$, forcing $k = |w|_a \ge 1$ coordinator threads whose active intervals $I_1, \dots, I_k$ strictly partition $\{0, \dots, N-1\}$ into $k$ sequential rounds $p_1^{r_i} p_2^{s_i}$ ($r_i, s_i \ge 1$), giving $N \ge 2k \implies M \ge 8k$.
  - Verified exact equivalence between $R_{\mathrm{seed}}, R_Z$ and the 3-state $\{Z, Y, W\}$ worker automaton; offset $2$ at block $t = 0$ forces **exactly one** $B_{\mathrm{seed}}$-thread ($(y_0, w_0) = (1, 0)$); offsets $1, 2, 3$ in phases $P_{i, 1}$ and $P_{i, 2}$ enforce $r_i \le y_{i-1}$, $s_i \le w_{i-1} + 2r_i \le 2(y_{i-1} + w_{i-1})$, and $y_i + w_i = y_{i-1} + w_{i-1} + r_i \le 2^i$, yielding $N = \sum_{i=1}^k (r_i + s_i) \le 3(2^k - 1)$ and $M \le 12(2^k - 1)$. Zero rogue alignments possible. Completely airtight!
- **Part 2b (Exact achievability, ll. 90–96):** $k$ threads of $B_C$, $1$ thread of $B_{\mathrm{seed}}$, and $2^k - 1$ threads of $B_Z$ with $r_i = 2^{i-1}, s_i = 2^i$ achieve exact consensus for every $w$ with $|w|_a = k, |w|_b = 12(2^k - 1)$ ($k \ge 1$). Completely airtight.
- **Part 3 (Non-semilinearity, ll. 100–110):** Finite upper bound $M \le 12(2^k - 1)$ rules out vertical periods $(0, b_{\alpha, \beta})$ ($b_{\alpha, \beta} > 0$), forcing $M \le D + K k$ across any finite union of linear sets, contradicting $(k, 12(2^k - 1)) \in \Psi(L)$ for large $k$. Completely airtight.

## 3. Non-Blocking Editorial Polish

- `PROOF.md` l. 20: `"using the four 4-letter block tokens"` $\to$ `"using the six 4-letter block tokens"`.

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 math minor defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-2`; note Gate 2 flagged `10.1016/j.tcs.2015.12.004` + `4` non-OC `S2` citers), `TARGET.md` $\to$ `audited` (`@scout-4`), and Gate 5 verification (`@coordinator`).
