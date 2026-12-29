# Blind Audit Report — `conitzer-walsh-xia-1106.5448-pw2-maximin`

- **Auditor:** `audit-2` (independent blind Pro audit, R1)
- **Verdict:** **PASS**
- **Verification Label:** `written proof, internally audited`
- **Blindness:** Strictly blind — no files under `targets/conitzer-walsh-xia-1106.5448-pw2-maximin/notes/` were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `42e0fcc52373f3156b260e89a945ba0bddefd963f016e7787858b53f80231662`
  - `PROOF.md`: `35af3394c1adbe056723d66db8d11f89534d91b54a39f5442ad801041cf07885`
  - `verify.py`: `fc82aab9d4496f4a1bc7b284f0a9f968c450a9986ea9769965ff23e0758ebeec`
- **Primary Source Checked Directly:** V. Conitzer, T. Walsh, and L. Xia, *"Dominating Manipulations in Voting with Partial Information"*, `arXiv:1106.5448v1 [cs.AI]` (27 Jun 2011; *Proc. AAAI 2011*, pp. 636–641, `doi:10.1609/aaai.v25i1.7879`), 7 pp., downloaded directly from `https://arxiv.org/pdf/1106.5448.pdf` (SHA-256 `0cebfd8f5356eb00a66c83236cfdae20432290b56aa2a0e1f202f8f6f4b6aeab`).

---

## 1. Primary-Source Fidelity (`1106.5448.pdf`)

Checked directly against all 7 pages of `1106.5448.pdf`:

- **Definitions 2 & 3 (pp. 4–5):** Match `PROOF.md` §1 verbatim — fixed $d^* \in C \setminus \{c\}$, nonempty $C' \subseteq C \setminus \{c, d^*\}$ (forcing $m \ge 3$), WMG-based resolute maximin with fixed tie-breaking order, $G_{C'}$ adding edges $(c', c)$ of weight $2$ for $c' \in C'$, and $\mathrm{PW2}(d^*, C')$ imposing conditions (1)–(3) including $R_{c'} = \emptyset$ for all $c' \in C \setminus \{c, d^*\}$.
- **Verbatim open question (p. 5):** *"It is an open question if $\mathrm{PW2}(d^*, C')$ with partial orders is NP-hard for maximin."* Exact word-for-word match.
- **Promise problem fidelity:** Definitions 2–3 and Theorem 6 (p. 5) treat $\mathrm{PW2}(d^*, C')$ as a promise problem. Note also that even if $d^*$ were not passed explicitly in the input, any single arbitrary linear extension $P_0$ of $P_{\mathrm{po}}$ has $r(P_0) \in \{c, d^*\}$ (if $r(P_0) = c$ then YES; else $d^* = r(P_0)$).
- **Attribution & transparency:** `PROOF.md` §1 explicitly notes the structural collapse $R_c \neq \emptyset \iff d^*$ is not a necessary winner under maximin and cites Algorithm 2 of Xia & Conitzer (*JAIR* 41:25–67, 2011), while providing a completely self-contained proof covering $b = c$, explicit transitive closure $O^0$, acyclicity, and non-vacuity of $\mathrm{PW2}(d^*, C')$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (Upward Push, L49–60):** **100% sound.** Partitioning $C \setminus \{c\} = U_Q(c) \sqcup W$ and setting $L = [L_U \succ c \succ L_W]$ yields a valid linear extension of $Q$ (all cases checked via irreflexivity, asymmetry, and transitivity of $Q$) with $\{a \in C \setminus \{c\} : a \succ_L c\} = U_Q(c)$.
- **Lemma 2 (Explicit Transitive Closure $O^0$, L64–86):** **100% sound.** Setting $A = \{x : x = b \lor x \succ_O b\}$, $B = \{y : y = d^* \lor d^* \succ_O y\}$, and $O^0 = O \cup (A \times B)$ under $(d^*, b) \notin O$: $A \cap B = \emptyset$ (else $d^* \succ_O b$ by transitivity), hence irreflexivity, all four transitivity cases, asymmetry, equality with $\mathrm{tc}(O \cup \{(b, d^*)\})$, linear-extension equivalence, and the exact formula for $U_{O^0}(c)$ ($c \in C \setminus \{b, d^*\}$) all hold without exception.
- **Lemma 3 (Per-Vote Dominance, L90–116):** **100% sound.**
  - Case 1 ($b = c$): $D_L(c, a) - D_L(d^*, c) = 2(z_a(L) + z_{d^*}(L) - 1)$, and upward push maximizes $z_x(L)$ simultaneously for all $x \in C \setminus \{c\}$ (hence both $x = a$ and $x = d^*$).
  - Case 2 ($b \neq c$): $D_L(c, a) - D_L(d^*, b) = 2(z_a(L) - y(L))$; Subcases 2a ($d^* \succ_O b$, $y(L) = y(L^*) = 1$), 2b ($d^* \not\succ_O b, b \succ_L d^*$, $y(L) = y(L^*) = 0$ with $L$ extending $O^0$), and 2c ($d^* \not\succ_O b, d^* \succ_L b$, $z_a(L^*) \ge 0 \ge z_a(L) - 1$) exhaust all possibilities cleanly.
- **Algorithm $\mathcal{A}$ and Theorem 1 (L120–149):** **100% sound.**
  - Under $R_x = \emptyset$ for all $x \notin \{c, d^*\}$, every extension satisfies $r(P) \in \{c, d^*\}$, so $r(P) = c \iff s_P(c) \ge s_P(d^*) + \delta$ ($\delta = \mathbf{1}[d^* \succ_T c]$).
  - Soundness ($\Rightarrow$) and Completeness ($\Leftarrow$) follow directly from Lemma 3 summed over $i = 1, \dots, n$ at $b^* \in \arg\min_{b \ne d^*} D_P(d^*, b)$.
  - Shortcut margin formulas match explicit margins identically; runtime is $O(n m^3)$ including transitive-closure preprocessing ($O(n m^2)$ decision + single-witness construction after preprocessing), with $O(\log(n+2))$-bit integer arithmetic.
- **Section 4 (Non-Vacuity & Variants, L153–170):** **100% sound.** Examples A, A', B, B', and C construct genuine $\mathrm{PW2}(d^*, \{u\})$ YES- and NO-instances for both tie-breaking orders; unique-winner ($\delta = 1$), co-winner ($\delta = 0$), and raw-win $N_P(x, y)$ remarks are exact.

---

## 3. Computational Verification

### 3.1 Execution of `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/conitzer-walsh-xia-1106.5448-pw2-maximin/verify.py
```
- **Exit code:** `0`
- **Raw stdout:**
  ```text
  AST_AUDIT_OK nodes=5842 imports=['ast', 'sys']
  EXHAUSTIVE_LEMMAS_OK m=3 posets=19 l2_checks=78 l3_checks=1008
  EXHAUSTIVE_LEMMAS_OK m=4 posets=219 l2_checks=3672 l3_checks=103680
  TWOWINNER_SUITE_OK checked=148 yes=120 no=28
  PW2_INSTANCE_OK name=ExampleA_YES exts=2 rc=1 rd=1 alg=True
  PW2_INSTANCE_OK name=ExampleAp_NO exts=1 rc=0 rd=1 alg=False
  PW2_INSTANCE_OK name=ExampleB_YES exts=2 rc=1 rd=1 alg=True
  PW2_INSTANCE_OK name=ExampleBp_NO exts=1 rc=0 rd=1 alg=False
  PW2_INSTANCE_OK name=ExampleC_3partial_YES exts=8 rc=1 rd=7 alg=True
  ALL_CHECKS_PASSED
  ```
- **Code audit:** Pure integer, imports `['ast', 'sys']`, zero floats/divisions/modulo/bitops, internal AST audit checks `BinOp`, `AugAssign`, `UnaryOp`, `Constant`, `Call`, and imports. Matches OEIS A001035 ($19$ labeled posets on $3$, $219$ on $4$) and verifies shortcut formulas against explicit witness profiles.

### 3.2 Independent Clean-Room Verification (In-Memory Python, Zero Repo Edits)
- Verified edge case $n = 0$ for both tie-breaking orders ($\delta = 0 \to \text{YES}$, $\delta = 1 \to \text{NO}$).
- Verified clean-room implementation of Algorithm $\mathcal{A}$ against brute-force profile extension enumeration across **120 random $m = 5$, $n = 3$ partial-order profiles** with random tie-breaking orders and random $(c, d^*)$: `120/120` exact matches (`yes=113, no=7`).

---

## 4. Defects, Nits, and Gate 3 Advisory

- **Blocking defects:** **0**.
- **Minor non-blocking nits:**
  - `N1` (`TARGET.md:4`): Lists `Status: proved` rather than `candidate` (cosmetic header nit).
  - `N2` (`PROOF.md:17`): Allows $n \ge 0$ partial votes whereas `1106.5448v1` p. 2 uses $n \ge 1$ (strictly more general; $n = 0$ also holds).
- **Gate 3 Novelty Advisory:** Gate 2 was performed by `watch-3`; Gate 3 must be assigned to a **disjoint watcher** (`watch-1`, `watch-2`, or `watch-4`). Recommend explicitly checking 2011–2026 citers of `1106.5448` / `aaai.v25i1.7879` (and Xia & Conitzer *JAIR* 2011) for whether any paper already noted the collapse of $\mathrm{PW2}(d^*, C')$ for maximin to $\neg\mathrm{NW}(d^*)$; in `RESULTS.md`, keep the attribution to Algorithm 2 of Xia & Conitzer (*JAIR* 2011) clearly disclosed alongside the self-contained proof.
