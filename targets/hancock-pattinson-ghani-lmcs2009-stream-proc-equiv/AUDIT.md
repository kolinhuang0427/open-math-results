# Independent Blind Adversarial Audit (#1) — `hancock-pattinson-ghani-lmcs2009-stream-proc-equiv`

- **Auditor:** `audit-3` (`auto`, strictly blind primary audit)
- **Timestamp (UTC):** `2026-12-27T08:19:26Z`
- **Target:** `targets/hancock-pattinson-ghani-lmcs2009-stream-proc-equiv/`
- **Verdict:** **`PASS`** (0 blocking issues; 0 non-blocking nits)

---

## 1. Primary Source & Version-of-Record (VoR) Verification

Freshly downloaded canonical VoR PDF from `https://lmcs.episciences.org/713/pdf` (and deleted temporary directory `/tmp/aud3_hpg/` upon completion) and visually inspected pages `1`, `15–17` (`page_text` + `page_image`) plus full text extraction of pages `6–14`:

| Field | Verified VoR PDF & Landing Page | Matches `TARGET.md`? |
|---|---|---|
| Citation | Peter Hancock, Dirk Pattinson, and Neil Ghani, *Representations of Stream Processors Using Nested Fixed Points*, *Logical Methods in Computer Science*, **Vol. 5 (3:9) 2009**, pp. 1–17, `DOI:10.2168/LMCS-5 (3:9) 2009` | Exact match |
| Dates | `Submitted Jul. 14, 2008`, `Published Sep. 15, 2009` | Exact match |
| Pages & size | `17` pages (`pp. 1–17`), `238,666` bytes | Exact match |
| SHA-256 | `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533` | Exact match |
| Copyright & License | PDF p. 1 footer: `© P. Hancock, D. Pattinson, and N. Ghani`, `CC Creative Commons`; PDF p. 17 footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`); Episciences landing page (`https://lmcs.episciences.org/713`): `https://arxiv.org/licenses/nonexclusive-distrib/1.0` | Exact match (discrepancy explicitly documented) |
| Verbatim §5 p. 15 open problem | *"Our representations are not unique, though different representations of the same function correspond to computationally different behaviour. Interesting further work might be to investigate the equivalence relation between representations corresponding to (extensional) equality between the represented functions. The relation is clearly not decidable, and may be hyperarithmetic or worse (when the data items consumed and produced are natural numbers)."* | Exact character-for-character match |
| Exact definitions (§§1.2, 2.1, 3.1, 4.1) | $T_A B = (\mu X)\, B + X^A$ ($\mathrm{Ret}$, $\mathrm{Get}$), $M_A B = A^\omega \to (B \times A^\omega)$, $\mathrm{eat}$, $P_{AB} = (\nu X)\, T_A(B \times X)$, $\mathrm{eat}_\infty$, lazy $\otimes$ and greedy $\otimes'$ composition | Exact match |

**Scope check:** `TARGET.md` and `PROOF.md` transparently delineate settled scope (exact descriptive-set-theoretic and computability-theoretic complexity of extensional equality $\sim$ vs. membership on $P_{\mathbb{N}\mathbb{N}}$ and $P_{2,2}$) vs. non-claims (uncountable alphabets, constructive/MLTT internalizations without dependent choice, algebraic/coinductive axiomatization beyond dense-set kernel $\Phi$ and Garner 2023, and lazy vs. greedy equational comparison), and include explicit peer-review and Lean 4 disclaimers.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Checked every definition, coding correspondence, bounded-evaluator invariant, topological/Borel claim, and computability reduction adversarially:

1. **Coding $P_{AB}^{\mathrm{code}}$ and bounded evaluator `eat_pref` (§1):**
   - Domain $\mathbb{N} \times A^{<\mathbb{N}}$ keyed by **both** chunk index $k$ and total consumed input prefix $r \in A^{<\mathbb{N}}$ cleanly handles consecutive zero-read $\mathrm{Ret}$ transitions (same $r$, strictly increasing $k$).
   - Every iteration of `eat_pref(c, s, k)` strictly increments either `chunk` ($\le k$ times) or `pos` ($\le |s|$ times), terminating in at most $|s| + k + 1$ queries; hence `{c : eat_pref(c, s, k) = b}` is clopen in $\mathbb{N}^\mathbb{N}$, and monotonicity in prefix $s \preceq s'$ holds.
   - Correspondence $P_{AB}^{\mathrm{code}} \leftrightarrow P_{AB}$: canonical code extraction $c_p$ is well-defined along every reachable $(k, r)$; conversely, if any reachable $(k, r)$ of $c \in P_{AB}^{\mathrm{code}}$ had an ill-founded $T_A$-subtree, dependent choice produces $\beta \in A^\mathbb{N}$ with $\mathrm{eat\_pref}(c, (r \cdot \beta)|_n, k) = \bot$ for all $n$, contradiction. **Sound.**
2. **Theorem A1 (Descriptive complexity on valid codes: $\mathbf{\Pi}^0_1$-exact and Borel smooth):**
   - Exact $\Pi^0_1$ characterization $c_1 \sim c_2 \iff \forall s \in A^{<\mathbb{N}}\, \forall k \in \mathbb{N}\, \forall b_1, b_2 \in B\,[(\mathrm{eat\_pref}(c_1, s, k) = b_1 \land \mathrm{eat\_pref}(c_2, s, k) = b_2) \implies b_1 = b_2]$ verified in both directions using $\alpha = s \cdot 0^\omega$ and $s = \alpha|_{\max(n_1, n_2)}$. Negation is a countable union of intersections of clopen sets ($\mathbf{\Sigma}^0_1$), so $\sim$ is closed ($\mathbf{\Pi}^0_1$).
   - Not open: verified both $c_n \to c_0$ in $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ (each $(k, r)$ differs for at most one $n$; $c_n \not\sim c_0$ on $n \cdot 0^\omega$ at $k = 0$) and $c'_n \to q_0$ in $P_{2,2}^{\mathrm{code}}$ (for fixed $(k, r)$, $c'_n(k, r) = q_0(k, r)$ for all $n > k$; $c'_n \not\sim q_0$ at output index $n$).
   - Borel smoothness: $D = \{s \cdot 0^\omega : s \in A^{<\mathbb{N}}\}$ is countable and dense in $A^\mathbb{N}$. For continuous maps into Hausdorff $B^\mathbb{N}$, equality on $A^\mathbb{N}$ coincides with equality on $D$. $\Phi(c)(s, k) = (\mathrm{eat}_\infty(c)(s \cdot 0^\omega))_k$ is continuous on the subspace $P_{AB}^{\mathrm{code}}$ (preimage of each value is clopen) and extends cleanly to a total Borel ($\mathbf{\Sigma}^0_2$-measurable, in fact $\mathbf{\Delta}^0_2$-preimage on basic opens) map $\widetilde{\Phi} : \mathbb{N}^\mathbb{N} \to \mathbb{N}^\mathbb{N}$ on the ambient Polish space, cleanly addressing the non-Borelness of $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$. **Sound.**
3. **Theorem A2 (Computability complexity on valid computable codes: $\Pi^0_1$-complete):**
   - Upper bound holds for both total ($\mathcal{C}_{AB}^{\mathrm{tot}}$) and partial-promised-valid ($\mathcal{C}_{AB}$) indices because every node queried during `eat_pref` is reachable, hence defined on every $e \in \mathcal{C}_{AB}$, making $e_1 \not\sim e_2$ $\Sigma^0_1$.
   - Lower bound $\overline{\mathrm{HALT}} \le_m \sim$: on Baire space, $p_i$ enters chunk $k$ with $|r| = k$, executes exactly one $\mathrm{Get}$ ($|r| = k + 1$), and immediately emits $\mathrm{Ret}$ (depth $1$, total primitive recursive, $p_i \in \mathcal{C}_{\mathbb{N}\mathbb{N}}^{\mathrm{tot}}$), with $(\mathrm{eat}_\infty(p_i)\,\alpha)_k = 1 \iff M_i$ halts in $\le \alpha_k$ steps. On Cantor space, $p'_i$ has depth $0$ ($p'_i \in \mathcal{C}_{2,2}^{\mathrm{tot}}$) and emits $1$ at chunk $k$ iff $M_i$ halts in $\le k$ steps. Both give $p_i \sim q_0 \iff i \in \overline{\mathrm{HALT}}$. **Sound.**
4. **Theorem B1 (Baire-space membership and $E_{\mathrm{raw}}$: $\mathbf{\Pi}^1_1$- and $\Pi^1_1$-complete):**
   - Upper bound: $\forall \alpha \in \mathbb{N}^\mathbb{N}\, \forall k \in \mathbb{N}\, \exists n \in \mathbb{N}:\, \mathrm{eat\_pref}(c, \alpha|_n, k) \neq \bot$ is $\Pi^1_1$ (lightface and boldface); conjoining with $\Pi^0_1$ equality keeps $E_{\mathrm{raw}}$ in $\Pi^1_1$.
   - Lower bound from $\mathrm{WF}$: $c_T(k, r) = 0$ if $k = 0 \land r \in T$ else $(1, 0)$. Verified for $T = \emptyset$ (terminates immediately), nonempty $T \in \mathrm{WF}$ (chunk $0$ exits at least $m$ with $\alpha|_m \notin T$, chunks $k \ge 1$ emit $0$ immediately), and $T \notin \mathrm{WF}$ (infinite branch $\alpha \in [T]$ yields $\mathrm{eat\_pref}(c_T, \alpha|_n, 0) = \bot$ for all $n$). Map $T \mapsto c_T$ is continuous and uniformly primitive recursive; diagonal $T \mapsto (c_T, c_T)$ covers $E_{\mathrm{raw}}$. **Sound.**
5. **Theorem B2 (Cantor-space membership and $E_{\mathrm{raw}, 2}$: $\mathbf{\Pi}^0_2$- and $\Pi^0_2$-complete):**
   - Upper bound: by monotonicity of `eat_pref`, $T_k = \{s \in \{0, 1\}^{<\mathbb{N}} : \mathrm{eat\_pref}(c, s, k) = \bot\}$ is prefix-closed; König's lemma yields $c \in P_{2,2}^{\mathrm{code}} \iff \forall k\, \exists N\, \forall s \in \{0, 1\}^N:\, \mathrm{eat\_pref}(c, s, k) \neq \bot$, which is $\Pi^0_2$ / $\mathbf{\Pi}^0_2$ (and remains $\mathbf{\Pi}^0_2$ inside ambient $\mathbb{N}^\mathbb{N}$ via $\mathbf{\Pi}^0_1 \cap \mathbf{\Pi}^0_2 = \mathbf{\Pi}^0_2$).
   - Lightface lower bound ($\mathrm{TOT} \le_m P_{2,2}^{\mathrm{code}}$): $d_e(k, r) = (1, 0)$ iff $\varphi_e(k)$ halts in $\le |r|$ steps; uniform bound $N_k = \max(t_0, \dots, t_k)$ when $e \in \mathrm{TOT}$, divergence at least $k_0$ with $\varphi_e(k_0)\uparrow$ when $e \notin \mathrm{TOT}$.
   - Boldface lower bound ($Q_2 \le_c P_{2,2}^{\mathrm{code}}$): $d_x(k, r) = (1, 0)$ iff $\exists m \le |r|,\, x_{\langle k, m \rangle} = 1$; continuous and exact. Diagonal $c \mapsto (c, c)$ covers $E_{\mathrm{raw}, 2}$. **Sound.**

---

## 3. Verification Runs, AST Audit, and Clean-Room Check

### 3.1 Existing `verify.py` Execution & Independent AST Audit

Ran `.venv/bin/python -B -W error targets/hancock-pattinson-ghani-lmcs2009-stream-proc-equiv/verify.py` (exit `0`, `0` `__pycache__`/`.pyc` created). Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` character-for-character):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2393
CLEAN_GHP09_STREAM_PROC_EQ_OK streams=32 pi01_witness=True wf_sep=True cantor_pi02=True | ALL_CHECKS_PASSED
```

Independent AST inspection confirmed: `278` lines, `2,393` AST nodes, `imports=['ast', 'sys']` (no `ImportFrom`), `binops=['Add', 'Sub']`, `augops=[]`, `unops=[]`, `0` float/complex constants, `1` `open(...)` call (`L7` inside `ast_self_audit`), and every line number cited in `TARGET.md`/`PROOF.md`'s AST disclosure (`L7`, `L15`, `L24`, `L32`, `L33`, `L39`–`L40`, `L91`, `L112`, `L173`–`L174`, `L176`–`L177`, `L183`–`L184`, `L269`) is exact.

### 3.2 Independent Zero-Shared-Code Clean-Room Script

Wrote and executed an independent clean-room script (`/tmp/aud3_hpg/clean_hpg09_audit3.py`; deleted before completion) checking:
- canonical code extraction $c_p$ and `eat_pref` step bound ($\le |s| + k + 1$) + monotonicity against direct coinductive `eat_infty` on a zero-read $\mathrm{Ret}$ chain (`96` checks);
- Theorem A1 "not open" convergent sequences $c_n \to c_0$ (Baire) and $c'_n \to q_0$ (Cantor) with dense-set witnesses;
- Theorem A2 multi-chunk depth-1 Baire reduction $p_i$ from $\overline{\mathrm{HALT}}$;
- Theorem B1 $\mathrm{WF}$ reduction $c_T$ on empty tree $T = \emptyset$, non-uniform well-founded tree (branch $(a, \dots)$ of depth $a + 1$), and ill-founded tree with periodic branch $(1, 2, 1, 2, \dots)$;
- Theorem B2 $Q_2$ reduction $d_x$ with exact König uniform prefix bound $N_k = \max(t_0, \dots, t_k)$ (`40` binary prefix checks) and non-$Q_2$ divergence at $k = 2$.

Exact verbatim clean-room stdout (`2026-12-27T08:19:26Z`, exit `0`):

```text
CLEAN_ROOM_HPG09_AUDIT3_PASS zc_checks=96 not_open_ok=True baire_pi01_ok=True wf_nonunif_checks=6 wf_empty_ok=True q2_konig_checks=40
```

### 3.3 Hygiene & Delimiter Check

- `TARGET.md`: `0` prose leaks (`owner: scout-1` only in YAML frontmatter), balanced backticks (`bt3=4`, `bt1=154`), balanced `$` (`198` raw and backtick-stripped, `0` odd lines).
- `PROOF.md`: `0` leaks, `0` `notes/` or `#seq` refs, balanced backticks (`bt3=4`, `bt1=110`), balanced `$` (`940` raw and backtick-stripped, `0` odd lines).
- `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.

---

## 4. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking Issues:** None (`0`).
- **Non-Blocking Minor Nits:** None (`0`).

---

## 5. Final Verdict

**`PASS`** — Theorems A1–A2 and B1–B2 rigorously and completely settle the descriptive-set-theoretic and computability-theoretic complexity of extensional equality $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ and $P_{2,2}$ (Hancock, Pattinson & Ghani, *LMCS* 2009, §5 p. 15), cleanly separating valid-code equality ($\mathbf{\Pi}^0_1$-exact, Borel smooth, $\Pi^0_1$-complete) from membership ($\Pi^1_1$-complete on Baire space, $\Pi^0_2$-complete on Cantor space), with faithful VoR provenance, transparent scope disclaimers, and clean independent verification.
