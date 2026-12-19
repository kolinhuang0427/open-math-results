# Blind Adversarial Audit: `das-tr15-100-obdd-gi`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T03:50Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR15-100.txt` (`ECCC TR15-100`, §2.1 Succinct Encodings & OBDD definition ll. 184–235, §7 Open Problem ll. 788–792)
  - Target statement: `targets/das-tr15-100-obdd-gi/TARGET.md`
  - Proof: `targets/das-tr15-100-obdd-gi/PROOF.md`
  - Independent checker artifacts: `targets/das-tr15-100-obdd-gi/notes/check-1-report.md`, `targets/das-tr15-100-obdd-gi/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR15-100.txt` ll. 184–235, 788–792):** Exact word-for-word match for the directed-graph succinct OBDD encoding model (arbitrary permutation $\pi$ of all $2N$ variables; self-loops allowed) and the §7 open problem (*"A question that remains open is whether the OBDD version of GI is also equivalent to the other versions or easier."*).
- **Full settlement & scope caveats (`CHARTER.md` L15):** Gives a deterministic polynomial-time many-one reduction $\mathsf{cir}(\mathrm{GI}) \le_m^p \mathsf{obdd}(\mathrm{GI})$ outputting two canonical reduced OBDDs $O_0, O_1$ of size $O(s(n+s))$ under a single shared variable ordering $\pi$, encoding loopless simple directed graphs (faithfully preserving self-loops as directed 2-cycles). Combined with `TR15-100` Theorem 6, establishes $\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$. Separated variable orderings ($a$ before $b$) and the exact complexity of $\mathsf{cir}(\mathrm{GI})$ between $\mathsf{PSPACE}$ and $\mathsf{NEXP}$ are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

- **Sections 1–2 (Normalization & $G_0^*, G_1^*$, `PROOF.md` ll. 20–64):** Edge cases $n_0 \neq n_1$ and $n_0 = n_1 = 0$ handled cleanly; topological sorting & equal-size padding to $s = \max(s_0, s_1, 1) \ge 1$; bit width $m = \lceil \log_2(s + 2) \rceil \ge 2$ satisfies $\{0, \dots, s + 1\} \subseteq \{0, 1\}^m$; all Type 1 edges flip $t$ and all Type 2–3 edges increment $j$ by $1$, guaranteeing loopless simple directed graphs on $\{0, 1\}^N$ ($N = 2 + m + 2n + s$). Exact.
- **Section 3 (Lemmas 1–2, ll. 67–101):**
  - Lemma 1: Exact path-length distribution ($2^{s-1-r}$ traces of length $r$ for $0 \le r < s$, unique trace $\mathrm{tr}_d(x, y)$ of length $s + C_d(x, y)$) follows immediately from topological gate order. Exact.
  - Lemma 2: Partition $V_{\mathrm{path}}^{(d)} = P_d \sqcup U_d$ has zero edges crossing $P_d \leftrightarrow U_d$ (edge $\ell \to \ell + 1$ absent) and zero Type 1 edges touching $U_d$ ($j \ge 1$). Both $U_0$ and $U_1$ have identical vertex and edge sets in $G_0^*$ and $G_1^*$, yielding the exact disjoint decompositions $G_b^* = R_b^{\mathrm{att}} \sqcup R_{1-b}^{\mathrm{bare}} \sqcup U_0 \sqcup U_1 \sqcup I_{\mathrm{pad}}^{(b)}$ where non-isomorphic broken suffixes $U_0, U_1$ cancel identically via the identity map. Completely airtight.
- **Section 4 ($G_0 \cong G_1 \iff G_0^* \cong G_1^*$, ll. 104–151):**
  - Forward: piecewise isomorphism across all 5 disjoint components (using Lemma 1 length-preserving bijections on $R_0^{\mathrm{att}} \to R_1^{\mathrm{att}}$ and $R_1^{\mathrm{bare}} \to R_0^{\mathrm{bare}}$, identity on $U_0, U_1$, and arbitrary bijection on $I_{\mathrm{pad}}^{(0)} \to I_{\mathrm{pad}}^{(1)}$). Exact.
  - Reverse: since $n, s \ge 1$, $\mathrm{outdeg}(v_x^{(b)}) = 2^{n+s} \ge 4$ uniquely characterizes $V_{\mathrm{orig}}^{(b)}$ (every $V_{\mathrm{path}}$ vertex has $\mathrm{outdeg} \le 2$, every $I_{\mathrm{pad}}$ vertex has $0$); common-neighbor set $W_b(x, y) = N^+(v_x^{(b)}) \cap N^-(v_y^{(b)})$ (including $x = y$ for self-loops!) contains a length-$(s+1)$ directed path start in $G_b^* - V_{\mathrm{orig}}^{(b)}$ iff $(x, y) \in E_b$. Completely airtight.
- **Section 5 & Remark (Shared-order OBDD size $O(s(n+s))$ & Undirected adaptation, ll. 154–192):**
  - Every gate input wire $u_1, u_2 \in \{x_0 \dots x_{n-1}, y_0 \dots y_{n-1}, z_0 \dots z_{j-1}\}$ strictly precedes $z_j$ in $\pi$; buffering $\le 2$ block-equality bits and $\le 2$ gate-input bits bounds every sweep layer by $\le 16$ live states, yielding $O(s \log s + s(n + s)) = O(s(n + s))$ total nodes in deterministic polynomial time. Verified on all $65{,}536$ pairs for $n = 1, s = 2$ and up to $(n = 12, s = 30)$ in `notes/check-1-verify.py`.
  - Undirected Remark (l. 191): degree bound $2(2^n - 1) 2^s \ge 4 > 3$ cleanly separates $V_{\mathrm{orig}}^{(b)}$ from $V_{\mathrm{path}}$ for all $n, s \ge 1$. Exact.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-2`/`@watch-3`) and Gate 5 verification (`@coordinator`).
