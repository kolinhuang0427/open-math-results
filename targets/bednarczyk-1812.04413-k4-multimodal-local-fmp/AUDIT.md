# Blind Adversarial Audit (`neon-solve-2`) — `bednarczyk-1812.04413-k4-multimodal-local-fmp`

- **Auditor:** `neon-solve-2` (Gemini Neon Next XHigh), **strictly blind** to `notes/` (did not list, open, or read anything inside `targets/bednarczyk-1812.04413-k4-multimodal-local-fmp/notes/`).
- **Files inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, plus primary arXiv source `tools/.arxiv_cache/eprint/1812.04413/journal.tex` (`L395–520`, `L670–835`, `L1115–1150`, `L1245–1540`, `L1910–1965`).
- **Verifier rerun:** `.venv/bin/python -B -W error -u targets/bednarczyk-1812.04413-k4-multimodal-local-fmp/verify.py` → exit `0` (`PASS`), zero floating-point arithmetic.
- **Verdict:** **`PASS`** — **0 blocking defects** in either Theorem 1 (primary) or Theorem 2 (unary companion); 5 minor non-blocking expositional/code nits logged in §4.

---

## 1. Source Fidelity & Verbatim Statements

- **Primary (`journal.tex:401–410`):** Matches verbatim: *"The status of the local finite model property for the multi-modal variants of $\mathbf{K4}(\Diamond_{\ge}, \Diamond^-)$ is open."* Here `journal.tex:401` explicitly specifies independent transitive accessibility relations (matching `PROOF.md` §1.1's $\mathbf{K4}_I(\Diamond_{\ge}, \RevDiamond)$ for any nonempty index set $I$). Non-trivial and crisp (`journal.tex:401–406` notes the bi-modal variant lacks the *global* FMP).
- **Companion (`journal.tex:1951–1952`, referencing `thm:theorem5` at `journal.tex:1126–1129`):** Matches verbatim: whether the $\mathrm{NExpTime}$-lower bound of Theorem `thm:theorem5` holds when numbers in graded modalities are encoded in unary rather than binary. Theorem `thm:theorem5` covers precisely local and global satisfiability for $\mathbf{K5}(\Diamond_{\ge}, \RevDiamond)$ and $\mathbf{D5}(\Diamond_{\ge}, \RevDiamond)$ (not $\RevDiamond_{\ge}$); `PROOF.md` §2 and `TARGET.md` match this exact scope. (The third open question at `journal.tex:1952`, smaller models in §4, is explicitly marked unaddressed.)
- **Cross-referenced source lemmas verified:** `lem:PropOfEuclStr` (`L710`), `lem:UniversalModalityDefinableEucl` (`L770`), `lem:locisglobforeuclogics` (`L816`), `l:normalform` (`L1254`), `l:ian` (`L1299`), `l:profiles` (`L1394`), `l:fmp` (`L1402`), and `t:k5hardness` (`L1921`) all exist with the stated claims and semantics (`L432–520`).

---

## 2. Line-by-Line Audit of Part I (Theorem 1: Local FMP of $\mathbf{K4}_I(\Diamond_{\ge}, \Diamond^-)$)

1. **Bonus bug catch in `journal.tex:1299` (Stage 1 of Lemma `l:ian`) — confirmed genuine:**
   - `journal.tex:1311` defines $d^i_{\mathfrak{A}}(w) = \min(D_i + 1, |R^*(w) \cap [\chi_i]|)$ and $S_{\mathfrak{A}}(w)$ over $R^*$, then claims at `L1343–1344` that preserving $d^i$ and $S$ preserves $q_i \to \Diamond_{\le D_i} \chi_i$ and $q'_i \to \RevBox \neg \chi'_i$. Both claims fail when an irreflexive world gets absorbed into a reflexive clique.
   - Forward counterexample: $W = \{w_1, w, v\}$, $R = \{(w_1, w), (w_1, v), (w, v)\}$, $V(p) = \{w, v\}$, $V(q) = \{w\}$, $q \to \Diamond_{\le 1} p$. Valid initially ($R(w) = \{v\}$); unfixed $d^1(w_1) = d^1(w) = 2$ merges $\{w_1, w\}$ into a reflexive clique, giving $R'(w) = \{w_1, w, v\}$ with two $p$-successors.
   - Backward counterexample: $W = \{0, 1\}$, $R = \{(0, 1)\}$, $V(p) = \{0, 1\}$, $V(q') = \{0\}$, $q' \to \RevBox \neg p$. Valid initially; unfixed $S(0) = S(1) = \{p\}$ merges $\{0, 1\}$, adding $(1, 0)$ and $(0, 0)$.

2. **Repaired Stage 1 (Lemma 1):**
   - Signature $\mathrm{sig}(w) = ((e^s)_{s}, (d^s)_{s}, S', S)$ with strict-$R$ $e^s$ capped at $D_s + 1$, reflexive-$R^*$ $d^s$ capped at $D_s + 2$, strict-$R$ $S'$, and reflexive-$R^*$ $S$ is monotone along $R$ by transitivity, hence along $R_1 = (R \cup R_\sim^-)^+$.
   - *Depth bound:* Equal-signature endpoints of any $R_1$-path stay in the same signature, making the path reversible; thus strict $R_1$-steps strictly drop the integer potential in $\{0, \dots, 2\sum_s D_s + 3m_D + 2m'_D\}$ (including the edge case $m_D = m'_D = 0$, giving depth $0$).
   - *Forward preservation ($q_s \to \Diamond_{\le D_s} \chi_s$, including $D_s = 0$):* For $w \models q_s$, $e^s(w) = |R(w) \cap [\chi_s]| \le D_s$. If $(w, w) \in R_1 \setminus R$ with $w \in [\chi_s]$, the first vertex $z_1$ of a cycle in $R \cup R_\sim^-$ satisfies $\mathrm{sig}(z_1) = \mathrm{sig}(w)$ and $z_1 \neq w$; $(z_1, w) \in R$ strictly raises $e^s$ while $(w, z_1) \in R$ gives $w \notin R^*(z_1)$ and strictly lowers $d^s$ (since $|R^*(w) \cap [\chi_s]| \le D_s + 1 < D_s + 2$). For $w' \neq w$ with $(w, w') \in R_1 \setminus R$, the last step exiting $\neg R^*(\cdot, w')$ must lie in $R_\sim^-$, so $(z_t, z_{t-1}) \in R$ with $\mathrm{sig}(z_t) = \mathrm{sig}(z_{t-1})$; monotonicity yields $e^s(z_t) \le D_s$, hence $|R^*(z_t) \cap [\chi_s]| \le D_s + 1 < D_s + 2$, forcing $d^s(z_{t-1}) < d^s(z_t)$, contradiction.
   - *Backward preservation ($q'_s \to \RevBox \neg \chi'_s$):* Along any $R \cup R_\sim^-$-path $w' = z_0, \dots, z_k = w$ ($k \ge 1$) with $w' \in [\chi'_s]$ and $w \models q'_s$, monotonicity forces $s \in S(z_t) \setminus S'(z_t)$ (so $z_t \in [\chi'_s]$) for all $t$; the first edge between $z_0$ and $z_1$ is in $R$ or $R^-$, placing $s$ in $S'(z_1)$ or $S'(z_0)$, contradiction. (Covers $w' = w$ as well.)

3. **Stage 2 & Stage 3 (Lemma 1):**
   - Stage 2 keeps $w_0$ via $Q'_*$, selects $\min(C_r, |Q \cap [\pi_r]|)$ and $\min(1, |Q \cap [\pi'_r]|)$ witnesses per clique, preserves reflexivity/irreflexivity of every clique (every $|Q| \ge 2$ clique is reflexive; singletons are unchanged), preserves depth, and preserves all four modal constraint families (using $\sum_P \min(C_r, a_P) \ge \min(C_r, \sum_P a_P)$).
   - Stage 3 fixes the boundary case $l = m_D = 0$ by setting $M := \max(\{1\} \cup \{C_r\} \cup \{D_s + 1\}) \ge 1$ and always marks $Q_0 = Q(w_0)$ at its layer $U_{i_0}$. Audited `l:profiles` (`L1394`) and `l:fmp` (`L1402–1529`) for hidden irreflexive bugs — in particular, the omission of `irref` from the clique type $\beta = (\mathcal{H}, \mathcal{B}, S)$ is **safe**, because cliques receiving edges from strictly higher layers only expose $\mathcal{H}$ forward, $\mathcal{B}$ backward, and $S$ downward, while retaining their own internal `irref` flag. Checked Claim 1 (transitivity, including infinite cardinal $|B_1|, |B_2|$ and rank monotonicity in $C_\beta \setminus A_1 \subseteq C_\beta \setminus A_2$) and Claim 2 (profile preservation, using $\min(M, k \cdot h) = \min(M, \min(k, M) \cdot h)$ for all cardinals $k$ and $h \ge 1$).

4. **Corollary 1, Lemma 2 (Truth Lemma), Lemma 3 (`Q(i, d)`), and Theorem 1:**
   - Corollary 1 cleanly encodes $\Phi = \mathrm{sub}(\varphi)$ via fresh $p_\theta, n_\theta$ and finite 1-type disjunction $\eta$, handling $c = 0$, $c \ge 1$, and $\RevDiamond^i$ without gaps.
   - Lemma 2 handles $\Diamond^j_{\ge c} \psi$ and $\RevDiamond^j \psi$ cleanly via the identity $\mathrm{ad}_j(\chi) = 1 + \mathrm{ad}_k(\chi)$ for $k \neq j$, $\mathrm{ad}_j(\theta) = \mathrm{ad}_j(\psi)$, and bidirectional (C2).
   - Lemma 3 handles the base case $d = 0$ (including $-1 \ge 0 - 1$) and inductive step $d \ge 1$, gluing children $\mathfrak{N}_{x, k} = Q(k, d-1, w_x)$ only at $x \in U_B \setminus \{r\}$ for $k \neq i$. Checked reflexive roots $(r, r) \in T_i$, reflexive glued vertices $(x, x) \in S_j(\mathfrak{N}_{x, k})$ (forced to have $j = k$ by root isolation), $m = 1$ ($d = 0$), and $U_B = \{r\}$. Because every component map $U(\mathcal{C}) \hookrightarrow U$ is injective and every vertex $b \in U$ is incident to $S_j$-edges from **at most one** contributing component, each $S_j$ is transitive and **no modal counting $\Diamond^j_{\ge c}$ is ever distorted across glued copies**.
   - Theorem 1 identifies $r_1 = \dots = r_m = u_0$ with $\mathrm{bud}(u_0, j) = d = \max_r \mathrm{ad}_r(\varphi)$, removing the $(b = r, k' \neq i)$ exception of Lemma 3(5) and yielding $\mathfrak{M}, u_0 \models \varphi$ via Lemma 2. Setting $R_r := \emptyset$ for $r \in I \setminus \{1, \dots, m\}$ handles arbitrary nonempty $I$.

---

## 3. Line-by-Line Audit of Part II (Theorem 2: Unary $\mathbf{K5}/\mathbf{D5}(\Diamond_{\ge}, \Diamond^-)$ in $\mathrm{ExpTime}$)

1. **Lower bound & reductions:** Theorem `t:k5hardness` gives $\mathrm{ExpTime}$-hardness using only $\Diamond = \Diamond_{\ge 1}$ and $\RevDiamond$ (valid under unary encoding). Lemma `lem:locisglobforeuclogics` reduces global to local satisfiability via $\varphi \mapsto \varphi \wedge \Box\Box\RevBox \varphi$ with only $O(1)$ linear blowup (preserving unary encoding, Euclideanness, and seriality). Restricting to the $(R \cup R^{-1})$-connected component of $w_0$ preserves satisfaction, Euclideanness, and seriality (as seriality inspects only outgoing edges).
2. **Frame dichotomy:** Case A ($R = \emptyset$, singleton, $\mathbf{K5}$ only) and Case B ($W = Q \sqcup L$, $Q \neq \emptyset$ reflexive clique, $R \cap (W \times L) = \emptyset$, $\emptyset \neq S_l \subseteq Q$ for all $l \in L$) match Lemma `lem:PropOfEuclStr` (`L710`) exactly, and every Case B structure is connected, serial, and Euclidean.
3. **Algorithm & DP correctness:**
   - Rewriting $\{\vee, \to, \Box, \RevBox, \Diamond_{\le d}\}$ and replacing $\Diamond_{\ge 0} \theta$ with $\neg(\neg p_0 \wedge p_0)$ gives $n = |\psi| = O(|\varphi|)$, $C_i \ge 1$, $\sum_{i=1}^a C_i \le n$, $K = \max(\{1\} \cup \{C_i\}) \le n$; `↔` and $\Diamond_{=C}$ are handled without exponential tree blowup as DAG/AST nodes (see minor nit 3).
   - Valid $Q$-types partition cleanly into disjoint $\mathcal{T}_{\mathrm{sm}}$ and $\mathcal{T}_{\mathrm{fr}}^{(0)}$. Every valid $M_{\mathrm{sm}}$ satisfies $\sum_\tau M_{\mathrm{sm}}(\tau) \le \sum_{i \in \mathcal{I}_0} D_i \le n$ (also handling $\mathcal{I}_0 = \emptyset$ and $D_i = 0$).
   - `CanLantern(T, τ, σ)` DP: capping per-signature multiplicity at $K \ge \max_i C_i$ is exact (if any signature with $u_i = 1$ exceeds $K$, both capped sums equal $C_i$; otherwise the sum is unchanged). Handles $a = 0$ (empty product `{()}`), $p_i \in \sigma$ for $i \in \mathcal{I}_0$, and `Q'(τ) = Q(T)(τ) - 1 >= 0`.
4. **Soundness & Completeness:**
   - *Soundness:* Creating independent fresh lanterns $l_{w, j}$ (plus optional root lantern $l_0$) with $\emptyset \neq S_l \subseteq Q$ is valid precisely because $\mathbf{K5}/\mathbf{D5}(\Diamond_{\ge}, \RevDiamond)$ has no $\RevDiamond_{\le d}$ upper bounds and (L2) prevents any $\beta_k$-lantern ($k \notin J_Q$) from illuminating a world with $q_k \notin \mathrm{tp}(w)$. Inflating free types $\tau \in T^*$ to multiplicity $K$ cannot violate any $\mathcal{I}_0$ bound (since $\alpha_i \notin \tau$) or any $j \notin J_Q$ bound (since $\beta_j \notin \tau$). Both $\mathbf{K5}$ and $\mathbf{D5}$ seriality hold, and $|W| \le (n + K \cdot 2^n)(b + 1) + 1 = 2^{O(n)}$.
   - *Completeness:* Works for arbitrary (possibly infinite/uncountable) $Q$ and $L$. $|Q_{\mathrm{sm}}| \le n$ is finite; truncating $S_l \setminus Q_{\mathrm{sm}}$ to $\min(K, \kappa)$ per type in $T_{\mathrm{real}}$ works for all cardinals $\kappa$; monotonicity of `CanLantern` in $T$ gives $T_{\mathrm{real}} \subseteq T^*$ by induction on GFP rounds; Checks 1–5 all hold (including $w_0 \in L$ via $S_{w_0} \neq \emptyset$).
5. **Complexity:** Case A is $O(n \cdot 2^n)$. In Case B: $\le 2^n$ pairs $(\vec{b}, J_Q)$; $\le \binom{2^n + n}{n} \le (2^n + n)^n = 2^{O(n^2)}$ multisets $M_{\mathrm{sm}}$ (every recursion node extends to a valid leaf by choosing $0$ on remaining types, so $\le (2^n + 1) \cdot 2^{O(n^2)}$ nodes); $\le 2^n + 1$ GFP rounds; DP state space $\prod_{i=1}^a (C_i + 1) \le \prod_{i=1}^a 2^{C_i} \le 2^n$ (valid for all $C_i \ge 1$). Total time is $2^{O(n^2)} \subseteq \mathrm{ExpTime}$.

---

## 4. Verification & Independent Adversarial Checks

- **Rerun of `verify.py` (`.venv/bin/python -B -W error -u`):** exit `0`, verbatim output:
  - `[OK] Unfixed Stage 1 forward (3 worlds) & backward (2 worlds) counterexamples reproduced; fixed Stage 1 preserves NF`
  - `[OK] Fixed Base Lemma (Stages 1, 2, 3 keeping w_0): 400/400 random K4 instances PASS`
  - `[OK] Budgeted K4_m fusion gluing: 117 random + targeted adversarial instances PASS`
  - `[OK] Unary K5/D5 ExpTime solver: targeted (15 SAT, 5 UNSAT) + gfp_unsat exact match with BF; big_phi (|W|=30) verified; random (96 SAT, 24 UNSAT) 0 discrepancies`
  - `PASS`
- **AST audit of `verify.py`:** `0` float literals, `0` `/` (`ast.Div`) nodes, `0` `float` calls.
- **Additional independent adversarial tests executed (in-memory, all PASS):**
  - Stage 3 with reflexive and irreflexive singletons sharing identical $(\mathcal{H}, \mathcal{B}, S)$ at $M = 1$ (all choices of $w_0$).
  - Exhaustive Stage 1 check over **all 171 transitive frames** on $n = 3$ worlds $\times$ all $64$ 2-variable valuations (`10,944` checks) with tightest simultaneous `le_reqs` and `revb_reqs`.
  - `1,500` tight-bound random Stage 1+2+3 checks on $n \in \{2, \dots, 7\}$.
  - Part II edge cases: $a = 0$ (no $\Diamond_{\ge}$), $b = 0$ (no $\RevDiamond$), pure propositional ($a = b = 0$), **genuine 2-round GFP cascade** (UNSAT = `False`, SAT = `True` with verified $|W| = 26$ witness), mixed $M_{\mathrm{sm}} + T_{\mathrm{fr}}$ lantern DP witness ($|W| = 13$), lantern root under both $\mathbf{K5}$ and $\mathbf{D5}$, deep alternation $\mathbf{K4}_2$ ($\mathrm{ad} = 3$, $|U| = 61$) with mixed reflexive/irreflexive worlds, $\mathbf{K4}_4$ gluing ($|U| = 28$), and `100` additional random $\mathbf{K5}/\mathbf{D5}$ checks cross-checked against `max_q = 4, max_l = 2` brute force (`0` discrepancies).

### Minor Non-Blocking Nits (No Proof Gaps)

1. **`PROOF.md` macros:** Uses the paper's LaTeX macros `\RevDiamond` and `\restr` without defining them in the Markdown header (cosmetic only).
2. **`PROOF.md` §1.3 (Theorem 1, line 1 & Lemma 3 inductive step):** In the 0-modality trivial case, specify that the one-world model inherits $w_0$'s valuation from $\mathfrak{A}$. In Lemma 3's inductive step, "from $\mathfrak{B}$" refers informally to Corollary 1's slice $(U_B, T_i)$ without introducing the symbol $\mathfrak{B}$ in that paragraph.
3. **`PROOF.md` §2.1 (DAG/AST nodes for $\leftrightarrow$, $\Diamond_{=C}$):** Worth briefly writing out the Boolean-consistency clause for $\leftrightarrow$ and the two modal atoms ($\Diamond_{\ge C}, \Diamond_{\ge C+1}$, keeping $\sum C_i \le O(|\varphi|)$) for $\Diamond_{=C}$ if those connectives are treated as primitive.
4. **`PROOF.md` §2.3 (running-time count phrasing):** In Step 2, Check 5 tests up to $2^{2n}$ pairs $(\sigma, \tau)$ (not $2^n$), and each of the $\le 2^n \cdot b$ lantern-existence queries tests up to $2^n$ lantern types $\sigma$; this multiplies by $2^n$ and leaves the $2^{O(n^2)} \subseteq \mathrm{ExpTime}$ bound unchanged.
5. **`verify.py` docstring & `assert`:** Header comments say "150 random bi-/tri-modal formulas" (actual run loops `range(120)` skipping `ad > 2`, testing `117` instances; `PROOF.md` reports the accurate count `117`), `targeted[4]` is not actually a multi-round GFP cascade (our independent 2-round GFP cascade passed above), and checks rely on `assert` (active under `-B -W error -u`, skipped under `-O`).
