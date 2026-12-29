# Independent Blind Pro Audit: `lampis-1309.6504-3uh-arc-kayles-fpt`

- **Auditor:** `@audit-1` (Pro `auto`, strictly blind — `notes/` and prior author board posts not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (R1 blind audit — `0` blocking defects, `3` minor non-blocking nits `N1`–`N3`, `2` explicit residuals `R1`–`R2`)
- **Verification Label:** `written proof, internally audited` *(general deterministic FPT algorithm and correctness proof over all finite simple $3$-uniform hypergraphs and $r \ge 0$, supplemented by exact zero-float verification in `verify.py`)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/lampis-1309.6504-3uh-arc-kayles-fpt/verify.py
  ```

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/lampis-1309.6504-3uh-arc-kayles-fpt/TARGET.md` | `494bea954c5cfd415b9014ef8d4c857921adda83d95e3b6f52b92a9c56755dfe` |
| `targets/lampis-1309.6504-3uh-arc-kayles-fpt/PROOF.md` | `ddc26402c241e1b5be75e68ea1d4a211557b789db8e0f43be109e4d43c3848d9` |
| `targets/lampis-1309.6504-3uh-arc-kayles-fpt/verify.py` | `7455095ef7cb03c2dc6e9ab645f41274e170957e2ff44db5a0619318af74024c` |
| `tools/.arxiv_cache/eprint/1309.6504.src` (`arXiv:1309.6504v1`) | `7a93cfa6dbf0f637bb2fc3b185999d6ace64275813dfbc23d6c6cff517f8349d` |

---

## 2. Primary-Source Statement Fidelity & Strict `CHARTER.md` L15 Completeness

Checked directly against the unpacked `arXiv:1309.6504v1` LaTeX sources (`conclusions.tex`, `definitions.tex`, `min3set.tex`, `2pset.tex`, `setgame.tex`):

1. **Exact Open Problem (`conclusions.tex` §5, L12–17):**
   > "Staying on \arc, it might be interesting to show whether the game played on general 3-uniform hypergraphs is FPT. We remind the reader that our proof that \tpset\ is FPT is based on the property of SET that each pair of cards can have at most one third with which they all form a Set. That property is vital for the proof since it establishes that the line graph has essentially bounded degree. This is not true for a general 3-uniform hypergraph though."

   Matches `TARGET.md` verbatim.
2. **Exact Problem & Parameterization Definitions (`definitions.tex` L57–62; `min3set.tex` L49–86, `Theorem \ref{thm:2p-FPT}`, `Corollary \ref{thm:arcfpt}`):**
   - **Arc Kayles (`definitions.tex` L57–62):** Two players take turns picking pairwise vertex-disjoint (hyper)edges from $G = (V, E)$; Player A starts; first player left without an available (hyper)edge loses.
   - **Natural round parameterization (`min3set.tex` L49–66):** Deciding whether Player A has a winning strategy that ends the game (leaving Player B unable to move) within at most $r$ moves/plies (`min3set.tex` L64–66 explicitly uses "an edge dominating set of size at most $r$ and thus a hitting set of size at most $3r$. If there is no hitting set of size at most $3r$, simply reply no because it's then impossible for the first player to end the game in $r$ moves").
3. **Full Completeness (`CHARTER.md` L15):**
   - The main Theorem resolves the exact problem on **all** finite simple $3$-uniform hypergraphs $H = (V, E)$ (removing the SET unique-third property completely) for all $r \ge 0$, in deterministic linear-time FPT $O((3^{3r} + r^2)|E| + |V| + 2^{O(r^2 \log r)})$.
   - Section 5 Corollaries 1–3 additionally cover all alternative parameterizations: (1) at most $r$ full rounds ($2r$ plies), (2) exact $r$-th ply termination, and (3) the unrestricted full game parameterized by minimum hitting-set size $\tau(H)$.

---

## 3. Line-by-Line Mathematical Verification

### Section 1: Base Hitting Set, Alternating Hierarchy $C_0 \subseteq \dots \subseteq C_{2r}$, and Size Bound (`PROOF.md` L10–42)
- **Boundary cases ($r = 0$, $E = \emptyset$):** If $r = 0$, Player A cannot win in $0$ plies on A's turn $\implies$ NO. Any winning play for A in $\le r$ plies uses $1 \le s \le r$ ($s$ odd) pairwise disjoint $3$-edges whose union $W$ satisfies $|W| = 3s \le 3r = B$ and $\mathrm{HS}(H, W)$; hence non-existence of a hitting set of size $\le B$ implies NO. If $E = \emptyset$, 3-way branching returns $C_0 = \emptyset$ and outputs NO. Thus $1 \le |C_0| \le B$.
- **Even matching step ($i = 2j$):** For each $a \in C_0$, $G_a^{(i)}$ is a simple graph on $I_i = V \setminus C_i$ (disjoint from $a \in C_0 \subseteq C_i$). Greedy maximal matching $M_a^{(i)}$ halts early iff $|M_a^{(i)}| = B + 1$; whenever $|M_a^{(i)}| \le B$, maximality guarantees $V(M_a^{(i)}) \subseteq C_{i+1}$ is a vertex cover of $G_a^{(i)}$ of size $\le 2B$.
- **Odd pair step ($i = 2j+1$):** For every unordered pair $\{a, b\} \subseteq C_i$ ($a \neq b$) meeting $C_0$, $L_{\{a,b\}}^{(i)} = \{z \in I_i : \{a, b, z\} \in E\}$ is added to $C_{i+1}$ iff $|L_{\{a,b\}}^{(i)}| \le B$.
- **Size bound:** Since $c_0 \ge 1$, even step gives $c_{2j+1} \le c_{2j} + 2B^2 \le (2B^2 + 1)c_{2j}$; odd step counts at most $|C_0|(c_{2j+1} - 1) \le B c_{2j+1}$ pairs meeting $C_0$, giving $c_{2j+2} \le (B^2 + 1)c_{2j+1} \le (2B^2 + 1)^2 c_{2j}$. By induction, $|C_{2r}| \le B(2B^2 + 1)^{2r} = 3r(18r^2 + 1)^{2r} = 2^{O(r \log r)}$. Airtight.

### Section 2: Structural Equivalence Lemmas (`PROOF.md` L45–76)
- **Lemma 1 ($\mathrm{HS}(H, W) \iff \mathrm{HS}(H, W \cap C_2)$ for $|W| \le B$):**
  - ($\Leftarrow$) Immediate from $W \cap C_2 \subseteq W$.
  - ($\Rightarrow$) For any $f \in E$ with $f \not\subseteq C_2$, pick $w \in f \cap I_2$ and $a \in f \cap C_0$, writing $f = \{a, b, w\}$.
    - If $|M_a^{(0)}| > B$, the $B + 1$ vertex-disjoint pairs in $M_a^{(0)}$ leave some $\{x, y\} \in M_a^{(0)}$ disjoint from $W$ (as $|W| \le B$); then $\{a, x, y\} \in E$ hitting $W$ forces $a \in W \cap C_2$.
    - If $|M_a^{(0)}| \le B$, $V(M_a^{(0)}) \subseteq C_1$ covers $G_a^{(0)}$. Whether $b \in C_0$ or $b \in I_0$ (where $\{b, w\} \in E(G_a^{(0)})$ and $w \notin C_1$ forces $b \in V(M_a^{(0)}) \subseteq C_1$), we obtain $b \in C_1$ and $w \in L_{\{a,b\}}^{(1)}$. Since $w \notin C_2$, $|L_{\{a,b\}}^{(1)}| > B \ge |W|$, giving $w' \in L_{\{a,b\}}^{(1)} \setminus W$; then $\{a, b, w'\} \in E$ hitting $W$ forces $\{a, b\} \cap (W \cap C_2) \neq \emptyset$. Airtight.
- **Lemma 2 (Playable-Signature Equivalence on $C_{2j} \to C_{2j+2}$ for $0 \le j \le r - 1$, $|W| \le B - 1$, $S \subseteq C_{2j}$, $1 \le |S| \le 3$):**
  - ($\Rightarrow$) Immediate from $W \cap C_{2j+2} \subseteq W$.
  - ($\Leftarrow$) Given $e \in E$ with $e \cap C_{2j} = S$ and $e \cap (W \cap C_{2j+2}) = \emptyset$, since $C_0 \subseteq C_{2j}$ is a hitting set, $S$ contains some $a \in C_0$, and $S \subseteq C_{2j} \subseteq C_{2j+2}$ implies $S \cap W = \emptyset$.
    - $|S| = 3$: $e = S \subseteq C_{2j+2} \implies e \cap W = \emptyset$.
    - $|S| = 2$: $e = \{a, b, z\}$ with $z \in I_{2j}$. If $z \in C_{2j+2}$, $e \cap W = \emptyset$. Else $z \in I_{2j+2} \subseteq I_{2j+1}$ gives $z \in L_{\{a,b\}}^{(2j+1)}$ and $z \notin C_{2j+2} \implies |L_{\{a,b\}}^{(2j+1)}| > B > |W|$. Picking $z' \in L_{\{a,b\}}^{(2j+1)} \setminus W \subseteq I_{2j+1} \subseteq I_{2j}$ yields $e' = \{a, b, z'\} \in E$ with $e' \cap C_{2j} = S$ and $e' \cap W = \emptyset$.
    - $|S| = 1$: $S = \{a\}$, $e = \{a, z, w\}$ with $\{z, w\} \in E(G_a^{(2j)})$.
      - If $|M_a^{(2j)}| > B$, some $\{z', w'\} \in M_a^{(2j)}$ is disjoint from $W$; $e' = \{a, z', w'\} \in E$ satisfies $e' \cap C_{2j} = \{a\}$ and $e' \cap W = \emptyset$.
      - If $|M_a^{(2j)}| \le B$, some endpoint (say $z$) lies in $V(M_a^{(2j)}) \subseteq C_{2j+1} \subseteq C_{2j+2}$, so $z \notin W$. If $w \in C_{2j+2}$, $e \cap W = \emptyset$. Else $w \in I_{2j+2} \subseteq I_{2j+1}$ belongs to $L_{\{a,z\}}^{(2j+1)}$ (valid since $a \in C_0 \subseteq C_{2j+1}$, $z \in C_{2j+1} \cap I_{2j}$ implies $a \neq z$) and $w \notin C_{2j+2} \implies |L_{\{a,z\}}^{(2j+1)}| > B > |W|$. Picking $w' \in L_{\{a,z\}}^{(2j+1)} \setminus W \subseteq I_{2j+1} \subseteq I_{2j}$ gives $e' = \{a, z, w'\} \in E$ with $e' \cap C_{2j} = \{a\}$ (since both $z \in I_{2j}$ and $w' \in I_{2j}$) and $e' \cap W = \emptyset$. Airtight.

### Section 3 & Section 4: State Compression, `Solve`, and Runtime (`PROOF.md` L78–124)
- **Proposition (State Compression):** Verified by induction on $t \in \{0, \dots, r - 1\}$.
  - Base $t = 0$: $|W|, |W'| \le 3r = B$; $\mathrm{turn}(0) = \mathrm{A}$ gives `false`, $\mathrm{turn}(0) = \mathrm{B}$ uses Lemma 1.
  - Step $t - 1 \to t$ ($1 \le t \le r - 1$): $|W|, |W'| \le 3(r - t) \le 3r - 3 \le B - 1$. Lemma 1 equates $\mathrm{HS}(H, W) = \mathrm{HS}(H, W')$ via $C_2 \subseteq C_{2t+2}$; Lemma 2 with $j = t \in \{1, \dots, r - 1\}$ (level $C_{2t+2} \subseteq C_{2r}$) equates $\mathrm{Sig}_{2t}(W) = \mathrm{Sig}_{2t}(W')$; for any $e \in E(H - W)$, $e' \in E(H - W')$ sharing signature $S \in \mathrm{Sig}_{2t}(W)$, $(W \cup e) \cap C_{2t} = (W \cap C_{2t}) \cup S = (W' \cup e') \cap C_{2t}$ with size $\le 3(r - (t - 1))$, so IH at $t - 1$ equates $\mathrm{Win}(t - 1, W \cup e) = \mathrm{Win}(t - 1, W' \cup e')$.
- **Trace reduction & `Solve(r, \emptyset)`:** Since $C_2 \subseteq C_{2t} \subseteq C_{2t+2} \subseteq C_{2r}$ and $|E_{\mathrm{red}}| \le \sum_{d=1}^3 \binom{|C_{2r}|}{d} \le |C_{2r}|^3$ (holds for all $|C_{2r}| \ge 1$), both $\mathrm{HS}(H, A \cap C_2)$ and $\mathrm{Sig}_{2t}(A)$ are computed identically from $E_{\mathrm{red}}$, and at $t = r$ with $W = \emptyset$ we trivially have $\mathrm{Sig}_{2r}(\emptyset) = E_{\mathrm{red}}$ (see minor nit `N2`).
- **Deterministic runtime:** Step 1 takes $O(3^{3r}|E| + |V|)$ using a single reusable boolean array over $V$ (see minor nit `N1`); Step 2 takes $O(r^2|E| + |V| + r^3|C_{2r}|)$ plus deterministic $3$-pass counting sort $O(|E| + |C_{2r}|)$ for $E_{\mathrm{red}}$; Step 3 has depth $r$, branching $\le |C_{2r}|^3$, and total time $2^{O(r^2 \log r)}$. Total: $O((3^{3r} + r^2)|E| + |V| + 2^{O(r^2 \log r)})$. Airtight.

### Section 5: Corollaries 1–3 (`PROOF.md` L128–140)
- **Corollary 1 ($r$ full rounds = $2r$ plies):** Immediate substitution $r' = 2r$.
- **Corollary 2 (Exact $r$-th ply termination):** Returning `false` on Player B's turn if $\mathrm{HS}(H, W)$ holds for $t > 0$ avoids vacuous truth of $\forall e \in \emptyset$, and State Compression holds verbatim.
- **Corollary 3 (Unrestricted full game by $\tau(H)$):** Every play picks pairwise disjoint edges each hitting $C_0$, so every play terminates in $\le \tau$ plies with $|W| \le 3\tau$, and any play reaching $\tau$ plies covers all of $C_0$, forcing $\mathrm{HS}(H, W) = \mathrm{true}$ at $t = 0$. Iterative deepening finds $C_0$ of size $\tau$, and running with $r = \tau, B = 3\tau$ yields deterministic time $O((3^\tau + \tau^2)|E| + |V| + 2^{O(\tau^2 \log \tau)})$. Airtight.

---

## 4. Verifier Execution, AST Audit, and Clean-Room Cross-Checks

### Verbatim `verify.py` Output
Command: `.venv/bin/python -B -W error -u targets/lampis-1309.6504-3uh-arc-kayles-fpt/verify.py` (exit `0`):
```text
Suite 1 (2000 Random Fuzz: at-most-r [1264 YES], exact-r [408 YES], 362 full-tau [284 YES]): PASS
Suite 2 (Direct Lemmas 1 & 2 + Deep Chains: 254/300 strictly shrunk, 298 multi-level): PASS
Suite 3 (Crafted Boundary, Strongly Non-SET, Full-Round & Tau Corollaries): PASS
ALL SUITES PASS
```

### Independent External AST & Exactness Audit of `verify.py`
- AST summary: `4191` AST nodes, `49` `assert` statements, stdlib imports only (`random`), `0` float literals/names, `0` `ast.Div` (`/`), `0` `ast.FloorDiv` (`//`), `pows=[92, 130, 130, 454]` (all exact integer exponentiations for size-bound assertions), `trailing_nl=False` (minor nit `N3`).

### Independent Clean-Room Stress Tests
1. **Adversarial bloated/non-minimal $C_0$ (`400` trials $\times$ `2` modes):** Deliberately padded minimal hitting sets up to size $B = 3r$ using arbitrary and isolated vertices; verified exact agreement between hierarchy `Solve` and uncompressed brute force in both at-most-$r$ and exact-$r$ modes (`0` mismatches).
2. **Exhaustive (zero-randomness) Lemma 1 & Lemma 2 verification:** On a crafted strongly non-SET $16$-vertex hypergraph ($r = 1, B = 3$, strictly growing hierarchy $|C| = [2, 4, 5] < 16$), exhaustively verified both Lemma 1 and Lemma 2 across all $\sum_{k=0}^3 \binom{16}{k} = 697$ subsets $W$ with $|W| \le B$.
3. **Adversarial heavy-to-light drop at $j = 1$ ($r = 2, B = 6$):** Crafted a $25$-vertex hypergraph where $a = 0 \in C_0$ has $|M_0^{(0)}| > 6$ at $i = 0$ (heavy), then $6$ pairs are partially absorbed into $C_2$ via odd step $i = 1$, leaving a light star ($|M_0^{(2)}| = 1 \le 6$) at $i = 2$ whose center enters $C_3$ while $7 > 6$ leaves remain in $I_4$ (hierarchy sizes `[2, 4, 10, 12, 18] < 25`), directly exercising Lemma 2's trickiest `j = 1, |S| = 1, |M_a^{(2j)}| <= B, w \in I_{2j+2}` branch alongside exact game equivalence: PASS.

---

## 5. Minor Non-Blocking Nits

- **`N1` (`PROOF.md` L5, L20, L117, L122, L138):** Step 0 / Step 1 / Corollary 3 prose states $O(3^{3r}(|V|+|E|))$ (and $O(3^\tau(|V|+|E|))$), while the Theorem / Section 4 / Corollary 3 headline bounds drop the $3^{3r}$ (resp. $3^\tau$) multiplier on $|V|$ and state $O((3^{3r} + r^2)|E| + |V| + 2^{O(r^2 \log r)})$. Reusing a single $O(|V|)$ boolean array initialized once across the $3$-way branching tree makes the tighter headline bound literally valid.
- **`N2` (`PROOF.md` L114):** The parenthetical "(and Lemma 2 at $t = r$ trivially since $W = \emptyset$ implies $\mathrm{Sig}_{2r}(\emptyset) = E_{\mathrm{red}}$)" references Lemma 2 at $t = r$, whereas Lemma 2 is stated for $j \in \{0, \dots, r-1\}$. As the parenthetical itself states, Lemma 2 is unnecessary at $t = r$ since $W = \emptyset$ trivially gives $\mathrm{Sig}_{2r}(\emptyset) = E_{\mathrm{red}}$.
- **`N3` (`verify.py` EOF & `PROOF.md` L118):** `verify.py` lacks a trailing newline (`trailing_nl=False`), and `PROOF.md` L118's flat-array indexing `(\mathrm{idx}_{C_0}(a), \mathrm{idx}_{C_i}(b))` implicitly orders `a, b` canonically ($\mathrm{idx}_{C_0}(a) < \mathrm{idx}_{C_0}(b)$) when both $a, b \in C_0$ (trivially $O(1)$).

---

## 6. Explicit Residuals & Caveats

- **`R1` (Paywalled conference VoR):** Primary-source fidelity was verified verbatim against `arXiv:1309.6504v1` (`conclusions.tex`, `definitions.tex`, `min3set.tex`, `2pset.tex`, `setgame.tex`). The published *LATIN 2014* LNCS 8392 VoR (`doi:10.1007/978-3-642-54423-1_3`) is paywalled and was not directly inspected.
- **`R2` (Novelty / Gate 3 scope):** Per blind audit separation, this audit did not re-run Gate 2/3 literature checks (including checking the `3` OpenAlex citers beyond Semantic Scholar's `15` or paywalled 2024–2026 conference papers); final novelty clearance rests with Gate 3.
