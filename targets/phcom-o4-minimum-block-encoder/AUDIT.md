# Blind Adversarial Audit Report (`audit3-1`)

- **Target:** `targets/phcom-o4-minimum-block-encoder/`
- **Primary Source Checked:** Marcus Schaefer & Christopher Umans, *Completeness in the Polynomial-Time Hierarchy: A Compendium* (Oct 5, 2008, `phcom.pdf` pp. 25, 28, 29 — `[*M1]` and `[*O4]` `MINIMUM BLOCK ENCODER`), and Stockmeyer & Modha (*IEEE Trans. Inform. Theory* 48(1):59–88, 2002)
- **Inputs Inspected (Strict Blindness):** Primary-source `phcom.pdf` streams (pp. 25, 28, 29), `TARGET.md`, `PROOF.md`, `notes/check3-1-report.md` (zero author/scout scratch notes or `triage-brief.md` read)
- **Auditor:** `audit3-1` (Pro lane)
- **Date:** `2026-12-19` (UTC)
- **Verdict:** **PASS** (24-year-old `phcom [*O4]` `MINIMUM BLOCK ENCODER`, its companion open problem `MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER`, and deterministic derandomization of `[*M1]` are proved $\Sigma_2^p$-complete under deterministic $\le_m^p$ across all standard unbounded-fanout circuit bases; zero mathematical or novelty blockers; ready for Gate 3 freshness check.)

---

## 1. Primary-Source Statement & Prior-Art Audit (`CHARTER.md` L15)

1. **Verbatim match:** Directly extracted `phcom.pdf` pp. 25 (`[*M1]`), 28 (`[*M1]` §3.4), and 29 (`[*O4]`). `TARGET.md` L27–39 and `PROOF.md` L5–15 match `phcom.pdf` p. 29 verbatim (and accurately document `phcom.pdf`'s `D`/`E` letter swap between its prose definition and `Question`).
2. **Circuit-model & encoding compliance:** Unbounded-fanout single-output Boolean circuit DAGs (`size = number of gates`), matching Stockmeyer–Modha (2002) and `phcom.pdf`. Because $p, q, k = O(|I|)$ in the reduction, $\Sigma_2^p$-hardness holds for both unary and binary encodings of $p, q, k$, and $\Sigma_2^p$-membership holds under the standard unary/polynomial-size encoding of $p, q, k$.
3. **Prior-art check:** Independently searched 2002–2026 literature (`Stockmeyer–Modha 2002`, `phcom.pdf` 2008, constrained block coding literature through 2026). No prior resolution of `MINIMUM BLOCK ENCODER`, total-size encoder+decoder, or deterministic $\le_m^p$ hardness of `[*M1]` found.

---

## 2. Step-by-Step Mathematical Audit (`PROOF.md`)

### Lemma 1 (Invariant-Set Characterization & $\Sigma_2^p$ Membership, L38–49) — **AIRTIGHT**
- **Part 1:** ($\Leftarrow$) Immediate by induction on concatenation length. ($\Rightarrow$) Setting $U_0 = \{u \in V : \forall y \in C^*,\; \delta(u, y) \text{ defined}\}$, determinism gives $C$-invariance when $U_0 \neq \emptyset$; if $U_0 = \emptyset$, the inductive word $Y_s \in C^*$ kills all $s = |V|$ vertices, so $Y_s \cdot w \in C^+$ (for any $w \in C \neq \emptyset$) lies outside $S(G)$, contradiction.
- **Part 2 ($\Sigma_2^p$ membership):** Guessing $(E, U)$ (or $(E, D, U)$) and universally checking injectivity of $E$ (plus $D(E(x)) = x$ or injectivity of $D|_C$) and $\forall u \in U,\; \delta(u, E(x)) \in U$ places both problems in $\Sigma_2^p$. Note that for any $C' \supseteq E(\{0,1\}^p)$ with $|C'| \ge 2^p$, an injective $D: C' \to \{0,1\}^p$ forces $|C'| = 2^p$ and hence $C' = E(\{0,1\}^p)$.

### Section 2 Construction & Lemma 2 (DIF Validity, Size, Unconditional Promise, L52–120) — **AIRTIGHT**
- **Parameters & edge cases:** $L = 0$ handled via fixed always-block-feasible NO instance ($n=1, m=5, L=1, T_1 = a_1 \land \neg a_1 \land a_1$); $n = 0$ padded to $n = 1$; $m < 5$ (including $m = 0$) padded with dummy universal variables to $p = \max(m, 5) \ge 5$, giving $\binom{p}{2} \ge 10 > 8 = p + 3$ and $\binom{p}{2} \ge p + 3 = t$ for all $p \ge 5$.
- **Bit positions & sync headers:** `011000` ($G_\psi$) and `011010` ($G_{\mathrm{hard}}$) + `0`-interleaved payload $(0, z_j)$ at $(2j+4, 2j+5)$ + trailer `0` at $2R+6 = q-1$. Verified `11` occurs uniquely at $(1, 2)$ and `111` never occurs (even across codeword boundaries).
- **Stage counts & $n = 1$ boundary:** $S = n + 3L + 2$ stages in $G_\psi$ verified for both $n = 1$ (empty loop $i = 1 \dots 0$; stages $0$, $1\dots 3L$, $3L+1$ ($v_0 \to \{v_{1,0}, v_{1,1}\}$), $3L+2$ ($v_{1,0}, v_{1,1} \to u_0$)) and $n \ge 2$. Checked $\beta_s \le n + m \le n + p < n + p + s = \alpha_s$ in literal stages, $i_r < j_r \le p < p + r$ in $G_{\mathrm{hard}}$, disjoint internal states across distinct segments/roots (preserving determinism at root merges), strong connectivity of $G_\psi$, $G_{\mathrm{hard}}$, and bridges $v_{1,0} \leftrightarrow w_0$, $|V(G)| = O((n+p+L)^2)$, and unconditional block-feasibility via $C_{\mathrm{hard}}$ ($|C_{\mathrm{hard}}| = 2^p$, $W$-invariant).

### Lemma 3 (Depth-Slice & Zero-Leakage Bridge Separation, L123–143) — **AIRTIGHT**
- Every arc advances $\mathrm{depth}(v)$ by $+1 \pmod q$, so any nonempty depth slice $U_d$ of a $C$-invariant set $U$ is $C$-invariant.
- **Step 1–2 (No internal bridge vertex in $U_d$):** Exhaustively checked all $d \in \{1, \dots, q-1\}$ ($d = q-1$ forbids `1`; $d = q-2$ forbids `11`; $1 \le d \le q-3$ forbids `111` strictly inside depths $1, \dots, q-1$ of $G_\psi \cup G_{\mathrm{hard}}$). Hence any $u \in U_d$ on a bridge forces $u' = \delta(u, w) \in U_d$ to lie on a bridge too, forcing $w = \mathtt{1}^q$ for all $w \in C$, contradicting $|C| \ge 2$.
- **Step 3 (No bridge transitions from $U_d$):** For $d \ge 1$, entering a bridge at depth $0$ lands at an internal bridge vertex at depth $d$, contradicting Step 2. For $d = 0$, crossing a bridge puts $\{v_{1,0}, w_0\} \subseteq U_0$, forcing every $w' \in C$ to be accepted from both $v_{1,0}$ (`011000` or `1^q`) and $w_0$ (`011010` or `1^q`), so $w' = \mathtt{1}^q$, contradicting $|C| \ge 2$.
- **Step 4 (Component separation):** For both $d = 0$ and $d \ge 1$, reading $w^2$ from $U_d \cap V(G_\psi)$ forces $\mathrm{rot}_d(w)$ to begin with `011000`, whereas $U_d \cap V(G_{\mathrm{hard}})$ forces `011010`.

### Lemma 4 (Exact Codebook Characterization of $G_\psi$ and $G_{\mathrm{hard}}$, L147–166) — **AIRTIGHT** (1 Minor Editorial Note)
- **Part 1 ($U_d \subseteq V(G_\psi)$):** Checked both $d \le P_i$ (including $d = 0$ and $d = P_i$: $u_{\mathrm{seg}(i)}$ lies inside $v_{i, c_i}$'s sub-DFA at depth $d \le P_i$, so reading $w_{\mathrm{suf}}$ checks bit $P_i$ of $\mathrm{rot}_d(w)$ against $c_i$) and $d > P_i$ ($u_{\mathrm{prev}(i)}$ sits at depth $d \ge P_i + 1$ in Stage $3L + i$, so its state already fixes $c'_i$, forcing $w_{\mathrm{suf}}$ to reach $v_{i, c'_i}$ and $w_{\mathrm{pref}}$ to match $c'_i$ at position $P_i < d$). Thus bit $P_i$ of $\mathrm{rot}_d(w)$ is constant across all $w \in C$. Iterating $w$ for $S + 1$ steps visits all $S$ stages starting at depth $0$, enforcing $\mathrm{rot}_d(w) = \mathrm{enc}_\psi(a^*, b(w), \mathrm{lits}(a^*, b(w)|_{[m]}), 0^{R-n-p-3L})$ and $\psi(a^*, b(w)|_{[m]}) = 1$. Injectivity of $w \mapsto b(w)$ on $|C| = 2^p$ forces $\forall b \in \{0,1\}^m,\; \psi(a^*, b) = 1$.
- **Part 2 ($U_d \subseteq V(G_{\mathrm{hard}})$):** Iterating $w$ for $t + 1$ steps visits all $t$ stages of $G_{\mathrm{hard}}$ at depth $0$, forcing $\mathrm{rot}_d(C) \subseteq C_{\mathrm{hard}}$; cardinality $|C| = 2^p = |C_{\mathrm{hard}}|$ gives $\mathrm{rot}_d(C) = C_{\mathrm{hard}}$.

### Lemma 5, Theorem 1 & Corollary 1 (Basis-Independent Size Separation, L169–204) — **AIRTIGHT**
- **Completeness:** Every output wire of $E_\psi(x)$ is in $\{0, 1, x_1, \dots, x_p, \neg x_1, \dots, \neg x_p\}$, implementable with $\le p + 2 = k$ gates across $\{\land, \lor, \neg\}$, $B_2$, $\{\mathrm{NAND}\}$, $\{\mathrm{NOR}\}$, and arbitrary unbounded-fanin single-output bases; $0$-gate projection $D_\psi(w) = (w_{P_{n+1}}, \dots, w_{P_{n+p}})$ satisfies $D_\psi(E_\psi(x)) = x$; $U_\psi$ is $E_\psi(\{0,1\}^p)$-invariant.
- **Soundness:** On NO instances, Lemmas 3 & 4 force $\mathrm{rot}_d(E(\{0,1\}^p)) = C_{\mathrm{hard}}$. Relabeling output wires gives $E' = \mathrm{rot}_d \circ E$ of identical size, whose $p$ payload wires $P_1, \dots, P_p$ compute a bijection $\pi : \{0,1\}^p \to \{0,1\}^p$, and whose $t = p + 3$ check wires $P_{p+r}$ compute $h_r(x) = \pi(x)_{i_r} \land \pi(x)_{j_r}$. Because $\pi$ is bijective and $\{i_r, j_r\}$ are $t$ distinct $2$-element subsets of $[p]$:
  - $|h_r^{-1}(1)| = 2^{p-2} \notin \{0, 2^{p-1}, 2^p\}$ (rules out constants and input literals);
  - for $r \neq r'$, evaluating at $\pi^{-1}(e_{i_r} + e_{j_r})$ separates $h_r$ from $h_{r'}$, and $|\neg h_{r'}^{-1}(1)| = 3 \cdot 2^{p-2} \neq 2^{p-2}$ separates $h_r$ from $\neg h_{r'}$.
  Hence $E'$ requires at least $t = p + 3 > k$ distinct non-input gates over every single-output Boolean gate basis (even with free constants, free input negations, and free gate output negations).
- **Corollary 1:** Holds simultaneously for `MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` ($\le k + 0 = k$ vs $\ge p + 3$) and separate-bound `MINIMUM BLOCK ENCODER AND DECODER` (`[*M1]` with $k_E = k$ and any $k_D \ge 0$, in particular $k_D = 0$).
- **Independent checker (`check3-1`, `notes/check3-1-report.md`):** Confirmed clean-room and author zero-float verifiers both pass with `AST (0, 0, 0)`.

---

## 3. Minor Non-Blocking Editorial Note (Optional Polish)

- **Lemma 4 Part 1 (`PROOF.md` L156–157):** Picking $u_{\mathrm{seg}(i)}$ and $u_{\mathrm{prev}(i)}$ from $\{u^{(0)}, \dots, u^{(S-1)}\}$ states *"note $\delta(u_{\mathrm{prev}(i)}, w_0) = u_{\mathrm{seg}(i)}$"*. If $u^{(0)}$ happens to sit at Stage $3L + 1 + i$ (and $d > P_i$), then $u_{\mathrm{prev}(i)} = u^{(S-1)}$ and $u_{\mathrm{seg}(i)} = u^{(0)}$, whereas $\delta(u^{(S-1)}, w_0) = u^{(S)}$ need not equal $u^{(0)}$ (they may lie in opposite $v_{i,0}/v_{i,1}$ branches). Replacing $\{u^{(0)}, \dots, u^{(S-1)}\}$ by choosing $u^{(0)}$ in Stage $0$ first (or setting $u_{\mathrm{prev}(i)} := u^{(r)}$ for $r \in \{0,\dots,S-1\}$ and $u_{\mathrm{seg}(i)} := u^{(r+1)} \in \{u^{(1)},\dots,u^{(S)}\}$) makes $\delta(u_{\mathrm{prev}(i)}, w_0) = u_{\mathrm{seg}(i)}$ hold unconditionally (and indeed Case $d > P_i$ already gives a constant bit $c'_i$ directly from $u_{\mathrm{prev}(i)}$ without needing $c'_i = c_i$).
