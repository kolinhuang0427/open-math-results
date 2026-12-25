# Adversarial Audit Report: `schulz-fsttcs2010.493-sbu-strict-inclusion`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/schulz-fsttcs2010.493-sbu-strict-inclusion/`  
**Primary Source Checked:** Stefan Schulz, *"First-Order Logic with Reachability Predicates on Infinite Systems"*, FSTTCS 2010, LIPIcs 8:493–504 (`doi:10.4230/LIPIcs.FSTTCS.2010.493`, all 12 pages downloaded and read directly from Dagstuhl DROPS).

## Verdict: `PASS`

All lemmas and Theorem 1 in `PROOF.md` are **mathematically sound**, completely self-contained, faithful to the primary source definitions and scope (with explicit, honest non-claims for the Theorem 5 quotient class and characterization follow-up), and verified both by `verify.py` and by an independent zero-shared-code test suite.

---

## 1. Primary-Source Statement, Definitions & Scope (`PASS`)

Verified verbatim against `LIPIcs.FSTTCS.2010.493`:
- **Verbatim open question (`TARGET.md` L22, `PROOF.md` L7):** Matches §6 *Conclusion*, p. 503 (PDF p. 11) word-for-word:
  > *"From graphs with decidable MSO theory we can generate members of the family of graphs having decidable $\mathrm{FO}(\mathrm{Reg})$ theories by set-based unfolding. Although not proven, we suppose that this family contains more graphs than obtainable in this way. And if so, how can this family be characterized?"*
- **Definition 3 (`PROOF.md` L10–15 vs VoR p. 498):** Exact match for $\mathrm{SetUnf}_I(G)$ and Corollary 6's $\mathrm{SetUnf}_{v_0}(G)$. Accurately flags the harmless VoR typo `(v, V_0 \cup \{v'\}) \in V'` in Definition 3(1), confirmed as `(v', V_0 \cup \{v'\}) \in V'` by the preceding paragraph, Figure 2, Theorem 5's $\psi_{\mathrm{dom}}$, and Definition 3(3).
- **Decidability of $\mathrm{FO}(\mathrm{Reg})$ on all witnesses:** Confirmed directly in Schulz's paper:
  - $\mathbb{N}^2$: Theorem 1 (p. 495).
  - $\mathbb{N}^2_+$: §3 (p. 496, Parikh images).
  - $\mathbb{Z}^n$ ($n \ge 1$) and $(\mathbb{Z}, S)$: §3 (p. 497, Parikh images).
  - $C_m$ ($m \ge 2$): finite structure (trivially $\mathrm{FO}(\mathrm{Reg})$-decidable).
- **Honest scope disclosure (`TARGET.md` L7, `PROOF.md` §4):** §6 p. 503 explicitly cites **Corollary 6** (unquotiented set-based unfolding) in the preceding paragraph. `TARGET.md` and `PROOF.md` §4 transparently state that Theorem 1 separates $\mathrm{FO}(\mathrm{Reg})$-decidable graphs from the **unquotiented** class $\{\mathrm{SetUnf}_I(G)\}$ (for arbitrary $G$ and arbitrary $I$), while leaving the Theorem 5 **quotient** class $\{\mathrm{SetUnf}_I(G)/{\sim}\}$, the characterization question, and the second §6 question (VR trees vs. RSGTR graphs) explicitly open as non-claims.

---

## 2. Step-by-Step Mathematical Verification (`PASS`)

- **Lemma 2.1 (`PROOF.md` L27–38):** Well-formedness ($V_0$ finite and $v \in V_0$), trace-set monotonicity ($(v, V_0) \to^* (w, W_0) \implies V_0 \subseteq W_0$), and finite ancestor cone ($\mathrm{Anc}(u) \subseteq W_0 \times \wp(W_0)$, hence $|\mathrm{Anc}(u)| \le |W_0| \cdot 2^{|W_0|} < \infty$, in fact $\le |W_0| \cdot 2^{|W_0|-1}$) are completely airtight.
- **Corollary 2.2 (`PROOF.md` L40–44):**
  - (1) Every SCC $C$ shares a single trace set $W_0$ by monotonicity ($V_0 \subseteq W_0 \subseteq V_0$), so $|C| \le |W_0| < \infty$.
  - (2) No infinite backward directed path of distinct vertices (would lie inside finite $\mathrm{Anc}(u_0)$).
  - (3) For singleton $I = \{(v_0, \{v_0\})\}$ (Corollary 6), the SCC of $(v_0, \{v_0\})$ has size $1$, excluding $C_m$ ($m \ge 2$). (Rightly restricted to singleton $I = \{(v_0, \{v_0\})\}$, since $I = \{(0, \{0, \dots, m-1\})\}$ recovers $\mathrm{SetUnf}_I(C_m) \cong C_m$.)
- **Lemma 2.3 (`PROOF.md` L45–70):**
  - (1) Unit-square identity: from $v_{x+1, y} \in W_{x+1, y} \subseteq W_{x+1, y+1} = W_{x, y} \cup \{v_{x, y+1}, v_{x+1, y+1}\}$ and injectivity of $\iota$, both $v_{x+1, y} = v_{x, y+1}$ and $v_{x+1, y} = v_{x+1, y+1}$ force collisions in $\iota$; thus $v_{x+1, y} \in W_{x, y}$ and $W_{x+1, y} = W_{x, y}$ (and symmetrically $W_{x, y+1} = W_{x, y}$). Induction on $x + y$ covers every $(x, y) \in D_k = \{0, \dots, k-1\}^2 \setminus \{(k-1, k-1)\}$ cleanly (for $k = 1$, $D_1 = \emptyset$ and $|W_{0,0}| \ge 1 > 0$ holds trivially), giving $|W_{0,0}| \ge k^2 - 1$.
  - (2) Sharpness for $k \ge 2$: taking $W_0 = V_k \setminus \{(k-1, k-1)\}$ gives $|W_0| = k^2 - 1$, every $(x, y) \in W_0$ gets unique trace $((x, y), W_0)$, and $(k-1, k-1)$ gets trace $((k-1, k-1), V_k)$, yielding exact isomorphism $\mathrm{SetUnf}_{I_k}(G_k) \cong G_k$.
  - (3) Immediate contradiction with finiteness of $W_{0,0}$ if $\mathbb{N}^2_+ \hookrightarrow (V', E')$.
- **Theorem 1 (`PROOF.md` L74–86):** All five witness families ($\mathbb{N}^2$, $\mathbb{Z}^n$, $(\mathbb{Z}, S)$, $\mathbb{N}^2_+$, and $C_m$ for Corollary 6) are verified. In particular, $\mathbb{N}^2_+$ is acyclic with finite ancestor cones yet still excluded by Lemma 2.3(3).

---

## 3. Verification Runs & Independent Zero-Shared-Code Audit

### 3.1. Target Verifier (`verify.py`)
Command:
```
.venv/bin/python -B -W error -u targets/schulz-fsttcs2010.493-sbu-strict-inclusion/verify.py
```
Result: exited with code `0`:
```
PASS cycles=2..5 fim_trunc=27 sharp_k4_w0=15 ex_2x2_checked=3125 ast=clean
```
AST-clean (zero floats, zero complex, zero `/` or `//` operators).

### 3.2. Independent Zero-Shared-Code Check (`/tmp/independent_sbu_audit.py`)
Implemented Definition 3 `SetUnf_I(G)`, Tarjan SCCs, and grid-embedding backtracking completely independently:
Command:
```
.venv/bin/python -B -W error -u /tmp/independent_sbu_audit.py
```
Result: exited with code `0`:
- `ALL_512_3VERTEX_GRAPHS_OK`: Exhaustively checked all 512 directed graphs on 3 vertices (with self-loops) under $\mathrm{SetUnf}_0(G)$, confirming Lemma 2.1(1)–(3) (with sharper $|\mathrm{Anc}(u)| \le |W_0| \cdot 2^{|W_0|-1}$), Corollary 2.2(1) & (3), and Lemma 2.3(1).
- `RANDOM_300_ARBITRARY_I_OK`: Checked 300 random 4–5 vertex directed graphs with random multi-element initial trace sets $I$, confirming all 275 embedded $2 \times 2$ directed squares satisfy $|W_{0,0}| \ge 3$.
- `K3_THRESHOLD_AND_SHARPNESS_K2_TO_5_OK`: Exhaustively checked all 256 subsets $W_0 \subseteq V_3$ containing $(0,0)$ on $G_{3 \times 3}$ (0 embeddings for $|W_0| \le 7$, exact isomorphism at $|W_0| = 8 = 3^2 - 1$), verified sharpness for $k = 2, 3, 4, 5$, and confirmed $I = \{(0, \{0, \dots, m-1\})\}$ recovers $\mathrm{SetUnf}_I(C_m) \cong C_m$.

---

## 4. Minor Non-Blocking Editorial Note

- **`PROOF.md` L68 (Lemma 2.3(2) proof):** The first parenthetical writes `"(so |W_0| = k^2 - 1 and (0, 0) \in W_0 for k \ge 1)"` (typo for $k \ge 2$), immediately clarified in the same line's closing parenthetical `"(for k = 1, W_0 = \emptyset fails (0, 0) \in W_0, so sharpness holds for all k \ge 2)"`, and stated accurately in Lemma 2.3(2) (L48) and the closing remark of Theorem 1 (L86). Purely cosmetic; no fix required.
