# Blind Independent Audit: `gradel-csl2012.305-finitely-based-muller`

- **Auditor:** `audit-5` (strictly blind Pro auditor; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source *CSL 2012* VoR PDF; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior scout/prover board posts).
- **Primary Source Verified:** Erich Grädel and Simon Leßenich, *Banach-Mazur Games with Simple Winning Strategies*, *CSL 2012*, *LIPIcs* 16, pp. 305–319 (2012), `doi:10.4230/LIPIcs.CSL.2012.305` (downloaded VoR PDF `/tmp/gradel_csl2012.pdf`, 15 pages, verified directly).
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking hygiene note on `verify.py`'s self-AST check).

---

## 1. Primary-Source Statement, Definitions & Scope Audit

Every definition and theorem reference in `TARGET.md` and `PROOF.md` was checked word-for-word against the published *CSL 2012* VoR PDF (`/tmp/gradel_csl2012.pdf`):

| Item | VoR Location | Verification |
|---|---|---|
| Open problem statement | Printed p. 313 (PDF p. 9), §3.2 | Exact verbatim match: *"Open problem: Do finitely based Muller conditions guarantee positional determinacy on all game graphs?"* |
| Banach-Mazur game on a graph | Def. 1.3, p. 306 (PDF p. 2) | Exact match: directed graph $G = (V, E)$ without terminal vertices, initial vertex $v$, strict alternation starting with Player 0, moves are nonempty finite paths, $\mathrm{Win} \subseteq \mathrm{Paths}(G, v)$. |
| Baire-property determinacy | Cor. 1.2, p. 306 (PDF p. 2) | Exact match: if $\mathrm{Win}$ has the Baire property in $\mathrm{Paths}(G, v)$, then the Banach-Mazur game is determined (applies to every topological space, so arbitrary/uncountable $G$ is covered). |
| Positional determinacy & positional strategies | Def. 1.6 (pp. 307–308), Def. 2.1 (p. 308) | Exact match: positional strategy $f : V \to \mathrm{FinPaths}(G)$ returning a nonempty finite path starting at $v$; "on all game graphs" means every arena $(G, v, \Omega : V \to C)$ without terminal vertices, of arbitrary cardinality. |
| Muller condition & countability of $C$ | Def. 3.6, p. 312 (PDF p. 8) | Exact match: $(\mathcal{F}_0, \mathcal{F}_1)$ with $\mathcal{F}_1 = \mathcal{P}(C) \setminus \mathcal{F}_0$, and explicitly *"We will always assume that $C$ is countable."* |
| Finitely based Muller condition | Def. 3.8, p. 312 (PDF p. 8) | Exact match: for every infinite $Z \in \mathcal{F}$, $\exists$ finite $X \subseteq Z$ with $\forall Y (X \subseteq Y \subseteq Z \implies Y \in \mathcal{F})$; condition is finitely based iff both $\mathcal{F}_0$ and $\mathcal{F}_1$ are finitely based. |
| Context consistency | Props. 3.10–3.11, pp. 312–313 | Consistent: Prop. 3.10 proves necessity (and sufficiency on strongly connected graphs); Prop. 3.11's uncountable arena $(\omega_1, <, 0)$ satisfies the theorem (on $(\omega_1, <, 0)$, the decreasing chain $R(\beta)$ of subsets of countable $C$ stabilizes at some $\beta^* < \omega_1$, so $K(\beta^*) = R(\beta^*)$ and only its finite basis needs to be hit). |

No missing quantifiers, hidden finiteness/countability hypotheses on $G$, or scope mismatches exist. The proof works in standard `ZFC` (matching Propositions 3.2 and 3.10 in the paper) for all finite or countably infinite colour sets $C$ and all game graphs $G$ of arbitrary cardinality without terminal vertices.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Preliminaries & Remark (`PROOF.md:10–25`)
- **Finite sets Remark:** Every $Z \in \mathcal{F}_\sigma$ has a finite $\sigma$-basis $B \subseteq Z$ (by Definition 3.8 if $Z$ is infinite, and $B = Z$ if $Z$ is finite). Sound.
- **Enumerations:** Since $C$ is countable, $[C]^{<\omega}$ is countable, so both $(c_i)_{i < |C|}$ and $(B_j)_{j < |[C]^{<\omega}|}$ are indexed by initial segments of $\omega$. Sound (and $C \neq \emptyset$ whenever $V \neq \emptyset$ and $\Omega : V \to C$ exists).

### Lemma 1 — Borelness & Determinacy (`PROOF.md:28–63`)
- **Closed sets $E_B$:** For each $B \in [C]^{<\omega}$,
  $$E_B = \Bigl(\bigcap_{c \in B} U_c^+\Bigr) \cap \bigcap_{\substack{F \in [C]^{<\omega} \\ B \subseteq F,\; F \notin \mathcal{F}_0}} \Bigl(\bigcup_{c \in F} U_c^-\Bigr).$$
  Checked edge cases:
  - $B = \emptyset, F = \emptyset \notin \mathcal{F}_0$: the empty union $\bigcup_{c \in \emptyset} U_c^- = \emptyset$, forcing $E_\emptyset = \emptyset$, matching the set-builder definition since $\emptyset \subseteq \emptyset \subseteq Z$ for every $Z$.
  - $F \neq \emptyset$: $Z \in \bigcup_{c \in F} U_c^- \iff F \not\subseteq Z$.
  - Each factor is clopen; countable intersection is closed ($\Pi^0_1$), so $E = \bigcup_{B \in [C]^{<\omega}} E_B \in \Sigma^0_2(2^C)$.
- **Equivalence on infinite sets ($Z \in \mathcal{F}_0 \iff Z \in E$):**
  - ($\Rightarrow$) Directly from Definition 3.8 for $\mathcal{F}_0$.
  - ($\Leftarrow$) Uses Definition 3.8 for $\mathcal{F}_1$: if $Z \in \mathcal{F}_1$ is infinite, take a finite $1$-basis $B' \subseteq Z$; for any finite $B \subseteq Z$, $F := B \cup B'$ is finite and lies in $[B, Z] \cap [B', Z] \subseteq [B, Z] \cap \mathcal{F}_1$, witnessing $Z \notin E_B$. Airtight.
- **Borelness in $2^C$ and pullback along $\Phi : \mathrm{Paths}(G, v) \to 2^C$:**
  - If $C$ is finite, $2^C$ is finite discrete so $\mathcal{F}_0$ is clopen.
  - If $C$ is countably infinite, $\mathrm{Fin} \in \Sigma^0_2$, $\mathrm{InfSets} \in \Pi^0_2$, $\mathcal{F}_0 \cap \mathrm{Fin} \in \Sigma^0_2$, so $\mathcal{F}_0 = (\mathcal{F}_0 \cap \mathrm{Fin}) \cup (E \cap \mathrm{InfSets}) \in \Delta^0_3(2^C)$.
  - For arbitrary (possibly uncountable) $G$, $\Phi^{-1}(U_c^+) = \bigcap_n \bigcup_{m \ge n} \{\alpha : \Omega(\alpha_m) = c\} \in \Pi^0_2(\mathrm{Paths}(G, v))$ because each $\{\alpha : \Omega(\alpha_m) = c\}$ is a (possibly uncountable) union of basic open sets $O(\alpha_0 \cdots \alpha_m)$ and hence open. Thus $\Phi^{-1}(U_c^-) \in \Sigma^0_2$, every basic clopen set pulls back to $\Delta^0_3$, open sets in second-countable $2^C$ pull back to $\Sigma^0_3$, closed sets to $\Pi^0_3$, $\Sigma^0_2$/$\Pi^0_2$ to $\Sigma^0_4$/$\Pi^0_4$, and $\Delta^0_3$ to $\Delta^0_5$.
  - Therefore $\mathrm{Win}_0 = \Phi^{-1}(\mathcal{F}_0)$ is Borel (explicitly $\Delta^0_5$) in $\mathrm{Paths}(G, v)$, hence has the Baire property, so the game is determined by Corollary 1.2. Completely rigorous.

### Lemma 2 — Winning Traps & Persistent Colours (`PROOF.md:67–90`)
- Partition $V = W_0 \sqcup W_1^{\mathrm{trap}} = W_1 \sqcup W_0^{\mathrm{trap}}$ follows directly from Lemma 1.
- (1) Forward closure of $W_\sigma^{\mathrm{trap}}$: concatenating $u \to^+ u'$ with Player $1-\sigma$'s opening move $u' \to^+ w$ produces a single legal Banach-Mazur opening move from $u$; prefix-independence of $\mathrm{Inf}$ transfers the winning response. Sound.
- (2) Entry from $W_\sigma$ to $W_\sigma^{\mathrm{trap}}$: the opening move of any winning strategy for Player $\sigma$ moving first from $v$ ends in $W_\sigma^{\mathrm{trap}}$. Sound.
- (3) Non-terminality gives $u \to u' \in W_\sigma^{\mathrm{trap}}$, so $W_\sigma^{\mathrm{trap}} \subseteq W_\sigma$, hence $W_0^{\mathrm{trap}} \cap W_1^{\mathrm{trap}} = \emptyset$. Sound.
- Monotonicity $K(u) \subseteq K(u') \subseteq R(u') \subseteq R(u)$ for $u \to^* u'$ and repeated reachability (strictly after $u$, including $X = \emptyset$ via any outgoing edge) are exact.

### Lemma 3 — Chain Stabilization (`PROOF.md:94–108`)
- Part (1) ($K_k \in \mathcal{F}_\tau \implies K_\infty \in \mathcal{F}_\tau$): uses a finite $(1-\tau)$-basis $B \subseteq K_\infty$ if $K_\infty \in \mathcal{F}_{1-\tau}$, landing inside some $K_N$ to force $K_N \in [B, K_\infty] \subseteq \mathcal{F}_{1-\tau}$, contradiction. Sound.
- Part (2) (minimal $\tau$-basis stabilization $j_k = j^*$ for $k \ge N$):
  - Upper bound $j_k \le j^*$ for $k \ge N_0$ where $B_{j^*} \subseteq K_{N_0}$: since $[B_{j^*}, K_k] \subseteq [B_{j^*}, K_\infty] \subseteq \mathcal{F}_\tau$. Sound.
  - Lower bound $j_k \neq j$ for each $j < j^*$: if $B_j \subseteq K_\infty$, minimality of $j^*$ gives $Y_j \in [B_j, K_\infty] \cap \mathcal{F}_{1-\tau}$, and the Remark gives a finite $(1-\tau)$-basis $Z_j \subseteq Y_j$; then $F_j := B_j \cup Z_j$ is finite, $F_j \in [B_j, K_\infty] \cap [Z_j, Y_j] \subseteq \mathcal{F}_{1-\tau}$, and $F_j \subseteq K_k$ for all $k \ge N_j$ invalidates $B_j$ as a $\tau$-basis for $K_k$. Crucial use of **both** $\mathcal{F}_\tau$ and $\mathcal{F}_{1-\tau}$ being finitely based. Taking $N = \max(\{N_0\} \cup \{N_j : j < j^*\})$ finishes the proof. Airtight.

### Lemma 4 — Reaching $K(w) \in \mathcal{F}_\sigma$ (`PROOF.md:112–130`)
- Suppose $K(w) \in \mathcal{F}_{1-\sigma}$ for all $w$ reachable from $u \in W_\sigma^{\mathrm{trap}}$. Player $1-\sigma$'s counter-strategy $g$ visits $B_{j(x)}$ strictly after $x$ via nonempty $\pi_1$, then eliminates the least-index colour $c_i \in R(x') \setminus K(x')$ via $\pi_2$.
- Checked every detail:
  - Well-definedness: $c_i \notin K(x')$ literally means $\exists z$ with $x' \to^* z$ and $c_i \notin R(z)$; non-emptiness of $\pi_1 \cdot \pi_2$ holds because $\pi_1$ is nonempty.
  - $K_\infty \subseteq R_\infty$: for any $k, \ell$, $m = \max(k, \ell)$ gives $K(x_k) \subseteq K(x_m) \subseteq R(x_m) \subseteq R(x_\ell)$.
  - $\mathrm{Inf}(\alpha) \subseteq R_\infty$: any $c \notin R_\infty$ disappears from $R(x_M)$ for some $M$, hence never occurs at or after $x_M$.
  - $R_\infty \subseteq K_\infty$: if $i^*$ is the least index with $c_{i^*} \in R_\infty \setminus K_\infty$, every $r < i^*$ settles by some $N_r$ (either entering $K(x'_k)$ or leaving $R(x'_k)$ permanently), so at $k = \max(\{0\} \cup \{N_r : r < i^*\})$, $c_{i^*}$ is the least-index element of $R(x'_k) \setminus K(x'_k)$ and is eliminated at $z_k$, contradicting $c_{i^*} \in R_\infty$.
  - Basis containment: Lemma 3(2) stabilizes $j(x_k) = j^*$ for $k \ge N$; since $\pi_1$ at turn $k$ visits every colour in $B_{j^*}$ strictly after $x_k$ (at strictly increasing path indices), $B_{j^*} \subseteq \mathrm{Inf}(\alpha) \subseteq K_\infty$, so $\mathrm{Inf}(\alpha) \in [B_{j^*}, K_\infty] \subseteq \mathcal{F}_{1-\sigma}$, contradicting $u \in W_\sigma^{\mathrm{trap}}$. Airtight.

### Main Theorem — Uniform Positional Winning Strategies (`PROOF.md:134–159`)
- Defines a single positional strategy $f_\sigma$ on $W_\sigma$ (trivially extendable to all of $V$ on unreachable vertices $V \setminus W_\sigma$ by picking any outgoing edge, since $G$ has no terminal vertices):
  - On $W_\sigma^{\mathrm{trap}}$: $f_\sigma(u) = \pi_{0,u} \cdot \pi_{1,u} \cdot \pi_{2,u}$, where $\pi_{0,u}$ reaches $w_u$ with $K(w_u) \in \mathcal{F}_\sigma$ (Lemma 4), nonempty $\pi_{1,u}$ visits $B_{j(w_u)}$ strictly after $w_u$, and $\pi_{2,u}$ eliminates the least-index colour in $R(x_u) \setminus K(x_u)$.
  - On $W_\sigma \setminus W_\sigma^{\mathrm{trap}}$: jumps into $W_\sigma^{\mathrm{trap}}$ in one move (Lemma 2(2)).
- The exact same chain analysis ($K(w_k) \subseteq K(x_k) \subseteq \cdots$ and $R(u_k) \supseteq R(x_k) \supseteq \cdots$) forces $\mathrm{Inf}(\alpha) \subseteq R_\infty = K_\infty \in \mathcal{F}_\sigma$ and $j(w_k) = j^*$ for $k \ge N$, whence $B_{j^*} \subseteq \mathrm{Inf}(\alpha) \subseteq K_\infty$ and $\mathrm{Inf}(\alpha) \in \mathcal{F}_\sigma$.
- Covers both cases of Definition 1.3 (Player 0 moving first from $v \in W_0$ via $f_0$, and Player 1 moving second from $v \in W_1^{\mathrm{trap}}$ via $f_1$ after Player 0's opening move stays in $W_1^{\mathrm{trap}}$). Complete and airtight.

---

## 3. Computational Verification

### A. Author's Verifier (`verify.py`)
Ran `.venv/bin/python -B -W error -u targets/gradel-csl2012.305-finitely-based-muller/verify.py` (exit code `0`):
```
LEMMA1_CHAR_OK: F0_even_min (64 subsets checked)
LEMMA1_CHAR_OK: F0_even_min_mod4 (64 subsets checked)
LEMMA1_CHAR_OK: F0_switch_nonmonotone (64 subsets checked)
LEMMA1_CHAR_OK: F0_empty_allowed (64 subsets checked)
LEMMA1_CHAR_OK: F0_all_except_zero_only (64 subsets checked)
NEG_CONTROL_NOT_FINITELY_BASED_OK
LEMMA3_BASIS_STABILIZATION_OK: chain_len=5 bases=[{0}, {0}, {0}, {1, 2}, {1, 2}]
LEMMA3_F1_INVALIDATE_EMPTY_OK
GRAPH_OK: G1_scc_nonmonotone |V|=5 |W0|=5 |W0_trap|=5 |W1_trap|=0
GRAPH_OK: G2_entry_to_trap |V|=4 |W0|=4 |W0_trap|=2 |W1_trap|=0
GRAPH_OK: G3_pi0_jump |V|=4 |W0|=4 |W0_trap|=4 |W1_trap|=0
GRAPH_OK: G4_transient_kill |V|=3 |W0|=3 |W0_trap|=3 |W1_trap|=0
GRAPH_OK: G5_basis_invalidation |V|=5 |W0|=5 |W0_trap|=5 |W1_trap|=0
GRAPH_OK: G6_split_winners |V|=6 |W0|=4 |W0_trap|=2 |W1_trap|=2
GRAPH_OK: G7_empty_basis |V|=3 |W0|=3 |W0_trap|=3 |W1_trap|=0
RANDOM_STRESS_OK: graphs=30
AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 0}
ALL_CHECKS_PASSED
```

### B. Independent Zero-Shared-Code Verifier (`/tmp/audit_gradel.py`)
Wrote a fresh zero-shared-code verifier `/tmp/audit_gradel.py` that:
1. Independently parses `verify.py`'s AST and asserts zero `float`/`complex` constants, zero `float`/`complex` names, and zero `ast.Div` or `ast.FloorDiv` nodes.
2. Verifies Lemma 1's $E = \bigcup_B E_B$ characterization and Lemma 3(2)'s basis-switching stabilization across all $2^8 = 256$ subsets on two non-monotone finitely based conditions (`min(Z) even / min(Z\{0}) odd` and `(2 in Z and 1 not in Z) or (0,3 in Z and 5 not in Z)`).
3. Independently implements exact BFS mutual-reachability SCCs, $(W_\sigma, W_\sigma^{\mathrm{trap}}, R, K)$, and the proof's positional strategy $f_\sigma = \pi_0 \cdot \pi_1 \cdot \pi_2$, then exhaustively checks all $2^{|C|}$ colour subsets $S \in \mathcal{F}_{1-\sigma}$ for any counterplay SCC on an adversarial graph simultaneously requiring non-trivial $\pi_0$, basis switch, and transient colour elimination, an empty-basis edge-case graph, and 100 random non-terminating arenas.

Ran `.venv/bin/python -B -W error -u /tmp/audit_gradel.py` (exit code `0`):
```
INDEPENDENT_GRADEL_AUDIT_DONE ast_ok=True inf_chain_ok=True adv_ok=True random_graphs=100 elapsed=0.02s
```

### Minor Non-Blocking Hygiene Observation
- In `verify.py:422–427`, `audit_no_floats` counts `fdivs` (`ast.FloorDiv`) and prints `'fdivs': 0` without asserting `fdivs == 0`, and does not explicitly inspect `complex`. Independent AST inspection confirmed `verify.py` has zero `float`, `complex`, `Div`, and `FloorDiv` nodes. Non-blocking.

---

## 4. Final Verdict

**`PASS`** — The proof completely, rigorously, and cleanly resolves Grädel and Leßenich's *CSL 2012* open problem (*"Do finitely based Muller conditions guarantee positional determinacy on all game graphs?"*) in the affirmative under the paper's exact definitions, backed by clean zero-float verification. Ready for Gate 3 novelty sweep (`watch-2`).
