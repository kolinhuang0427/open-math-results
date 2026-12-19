# Blind Adversarial Audit: `btuv-tr10-163-nexp-sparse-selfred-oracle`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR10-163.txt` (`ECCC TR10-163`, Defs. 2.1–2.5 pp. 4–7, Thms. 3.4–3.5 & Lem. 3.6 pp. 9–17, Thms. 4.1–4.2 pp. 21–23, §6 Open Problem 2 p. 27 / report p. 26), `TARGET.md`, `PROOF.md`, `verify.py` (AST zero-float/division check + run → exit `0`, `PASS`), `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 2 tiny non-blocking precision notes below)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`TR10-163.txt` ll. 1170–1171):** `TARGET.md` l. 12 and `PROOF.md` l. 5 match Open Problem 2 word-for-word:
  > *"2. Does there exist a relativized world where $\mathsf{NEXP}$ has a sparse selfreducible hard set?"*
- **Model match (`TR10-163.txt` Defs. 2.1–2.2, Thm. 3.4, Thm. 4.2 pp. 4–5, 9–10, 22–23):** Relativized selfreducibility in world $A$ allows oracle access to $A$ in the selfreduction ($\le_T^{P, A}$-selfreducible with respect to a polynomially related order $\prec$, matching Theorem 3.4 and Theorem 4.2 verbatim), and hardness is $\le_T^{P, A}$-hardness for $\mathsf{NEXP}^A$.
- **Full settlement (`CHARTER.md` L15):** Unconditionally resolves Open Problem 2 in the affirmative by constructing a **recursive** oracle $A$ and a **sparse** ($|S \cap \Sigma^{\le N}| = O(N^4)$) $\le_T^{P, A}$-selfreducible set $S$ such that every $B \in \mathsf{NEXP}^A$ satisfies $B \le_T^{P, A} S$ (non-tree selfreducible as forced by Theorem 4.1). Transparently disclaims $A$-free $\le_T^P$-selfreducibility and Open Problems 1, 3, and 4.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Section 1 — Lemma 1 (Circuit Gadget $S_m$, ll. 37–65): SOUND.**
  - Verified $G_m$ ($g(u) = \neg e_u \wedge \bigwedge_{a \subsetneq u} \neg g(a)$, fan-in $\le m + 1$) and $S_m$ ($(2^{m+1}-1)2^m$ inputs, $2^m$ outputs, depth $2m + 1$).
  - Pigeonhole on $2^{m-1}$ sibling pairs $\{p0, p1\}$ finds $v, w \notin O$ ($|O| < 2^{m-1}$); choosing $\ell_a \in T_a \setminus I$ ($|I| < 2^m$) for $a \in \mathrm{Anc}(p)$ sets $g(v) = g(w) = 1$, all other outputs $0$, with exact $1$-gate count $m(m+1) + (m+1) = (m+1)^2$.
  - Choosing $q \in T_w \setminus J$ ($|J| < 2^m$, automatically $q \notin P$) flips $e_w$ to $1$ and leaf $g(w)$ to $0$, leaving $v$ the unique $1$-output with exact $1$-gate count $(m+1)^2 + m$.
- **Section 2 & Section 3 (Circuit Family $C_n$, Oracle Encoding, & Stage $n$ Construction, ll. 68–151): SOUND.**
  - Checked all size/depth bounds for $n \ge 4$: $D(n) = 8n^2 + 22n + 4$; gate count $\le 2^{9n+2}$ (fits comfortably inside fixed-length $12n$-bit encodings); $|O_i| \le n 2^{2n} < 2^{4n-1}$ (tiny); $|J| \le (n+1)2^{2n} < 2^{4n}$ (small); $|I_{n+2} \cup P| \le (n+1)2^{2n} + 4n < 2^{4n}$ (small); $|\mathcal{Q}_n| \le (n+1)2^{2n} < 2^{3n}$ (guarantees an untouched cone extension $m_{2n} \in \Sigma^{3n}$!).
  - Checked Case 2 conflict freedom: $q \notin I_i \cup W \cup P$ guarantees reassigning $q \mapsto s_{i-1}$ neither alters any prior committed wire ($I_i$) nor alters any query of $Q_B$ ($W$), while flipping $w$ to $0$ guarantees every input of $S_{4n}^{i+1}$ newly wired by $Q_B$ connects to a $0$-gate (preserving (L6) for $i + 1$). Similarly, any input of $S_{4n}^k$ ($k \ge i + 2$) wired by $Q_B$ to some output $u$ of $S_{4n}^{k-1}$ puts $u \in O_{k-1}$, forcing $u \notin \{v_{k-1}, w_{k-1}\}$ and hence $u = 0$ when substage $k - 1$ runs!
  - Checked Substage $n + 2$: avoiding $O_{n+2}$ ensures zero conflict between tag-$2$/tag-$3$ coding under $s_{n+2}$ and $\mathcal{Q}_n$; choosing $m_{2n} \in \Sigma^{3n}$ avoiding $\mathcal{Q}_n \cap W(w_{2n-1})$ preserves $(A_n \cup F_n^{\mathrm{fin}}) \cap W(w_{2n+1}) = \emptyset$.
- **Section 4 — Claims 1–4 (ll. 154–207): SOUND.**
  - **Claim 1 (Recursiveness):** Each Stage $n$ candidate search depends only on the finite restriction of $B$ up to length $\max(2^n, L_{\mathrm{tag0}}(n), \max_{z \in \tilde A \cup \tilde F} |z|)$, hence is decidable; $|w_{2n+1}| = 1 + \frac{3}{2}(n-3)(n+4) \ge 3n$ for all $n \ge 4$ gives $|\langle w', \mathrm{tag}, r \rangle| \ge 2|w_{2n+1}| + 1 > 6n$ on $W(w_{2n+1})$, so $A$ is recursive.
  - **Claim 2 (Exact coding $K^A \cap \Sigma^n = K_n$):** Frozen accepting paths give $|K^A \cap \Sigma^n| \ge T_{n+1}$; verified that the final oracle $A$ is a valid candidate oracle at every Case 1 substage $i$ (extends $\widehat{C}_i$, stays inside $W(w_{2n-1})$ beyond $\tilde A_i$, normal full wiring, zero fan-out on $\mathcal{V}_i$), so binary-search induction gives $|K^A \cap \Sigma^n| \le T_i + 2^{n+1-i} - 1 \implies |K^A \cap \Sigma^n| \le T_{n+1}$, hence $K^A \cap \Sigma^n = K_n$ identically!
  - **Claim 3 (Sparseness & $\le_T^{P, A}$-selfreducibility):** Normal wiring gives $|S \cap \Sigma^{12n}| \le 16n^3 + 44n^2 + 29n + 3$, hence $|S \cap \Sigma^{\le N}| = O(N^4)$. Order $\prec$ satisfies all 3 axioms of TR10-163 Def. 2.1 (chain length $O(|x|^3)$). Recovering $w_{2n-1}$ walks $T_k$ ($k < n$, strictly $\prec x$) in $4k$ queries to $S$ (valid because $s_{k+2}$ is the unique $1$-leaf of $T_k$) and reads $m_{2k}$ from $A$; gate evaluation queries $S$ only at strictly smaller depth in $C_n$ (strictly $\prec x$).
  - **Claim 4 ($\mathsf{NEXP}^A$-hardness):** Hardcoding $K^A \cap \Sigma^{\le 3}$ and recovering $w_{2n-1}$, $s_{n+2}$ in $\mathrm{poly}(n)$ time yields $K^A \le_T^{P, A} S$.
- **Mechanical check:** Independently re-ran both `notes/check-1-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Precision Notes & Scope Caveats

1. **Claim 1 small-$|z|$ floor (`PROOF.md` l. 157):** Write $n := \max(4, \lceil |z|/6 \rceil)$ (since stages begin at $n = 4$; for $|z| \le 18$, running through Stage $4$ already freezes all strings of length $\le 24$).
2. **Gate-count phrasing (`PROOF.md` ll. 182–183):** $T_n$ shares its leaves with outputs of $S_{4n}^{n+2}$ and adds $4n$ internal $1$-gates (plus at most $1$ for the level-$0$ constant $1$ gate), so $(n+2)((4n+1)^2 + 4n) + 4n + 1 = 16n^3 + 44n^2 + 29n + 3$ is an exact upper bound.
3. **Scope caveats (*What is not established*):** Matches `TR10-163` Theorem 4.2's relativized $\le_T^{P, A}$-selfreducibility (oracle access to $A$ in the selfreduction); an $A$-free $\le_T^P$-selfreducible sparse hard set for $\mathsf{NEXP}^A$ is not claimed. Open Problems 1, 3, and 4 of `TR10-163` §6 are separate and out of scope. Written proof with exact finite-gadget verification (`verify.py` and `notes/check-1-verify.py` check finite lemmas/inequalities and miniature Stage-$n$ simulation, not the infinite oracle construction); not peer-reviewed and not yet Lean-formalized.
