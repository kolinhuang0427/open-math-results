# Blind Pro R1 Audit — `vagvolgyi-1006.5516-modularity-prf`

- **Auditor:** `audit-3` (Blind Pro R1; `targets/vagvolgyi-1006.5516-modularity-prf/notes/` and prior board messages on this target were **never read**).
- **Target:** `arXiv:1006.5516` — Sándor Vágvölgyi, *"Rewriting Preserving Recognizability of Finite Tree Languages"* (June 2010; *J. Log. Algebr. Program.* 82(2):71–94, 2013, `doi:10.1016/j.jlap.2012.10.002`), `single.tex:2668–2672` (fourth bullet of *Conclusion and Open Problems*):
  > Show that the property preserving recognizability of finite tree languages and the property effectively preserving recognizability of finite tree languages are modular for the class of all left-linear collapse-free TRSs, for the class of all right-linear collapse-free TRSs, for the class of all linear collapse-free TRSs, and for the class of all collapse-free TRSs.
- **Verdict:** **`NEEDS_FIX`** (`1` tiny, trivially fixable blocking defect `B1` in Theorem 1 Case 1 at `PROOF.md` L26 & L31; `4` non-blocking nits `N1`–`N4`).
  - **Bottom line:** Both **Theorem 1** (`PRF`/`EPRF` modular for left-linear and linear collapse-free TRSs) and **Theorem 2** (`PRF`/`EPRF` **not** modular for general collapse-free TRSs) are **100% mathematically sound**, and the target satisfies `CHARTER.md` L15 (completely settling 3 of the 4 independent TRS classes and refuting the conjunctive bullet, while transparently disclosing the right-linear class as an explicit non-claim). Only a false inductive inequality (`lh(s_i) < lh(t)` on nested third-party symbols $f(f(a))$) in Theorem 1 Case 1 blocks an immediate PASS; replacing induction on `lh(t)` by direct strong induction on tree size $|t|$ closes `B1` cleanly in 2 lines.

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/vagvolgyi-1006.5516-modularity-prf/TARGET.md` | `91d2026086cbec7814230f0b5d17fe868eeb21b67c6c3f546a9ee987db33696f` |
| `targets/vagvolgyi-1006.5516-modularity-prf/PROOF.md` | `a68b7e3c972493514fbe3e82dacc8dbc4255ef88e7178619907e598cd0f56da9` |
| `targets/vagvolgyi-1006.5516-modularity-prf/verify.py` | `8b2e23c5ac5026aadc6af1fd3c383dbf2ae258973b18f994a0f2f452c9e85334` |
| `tools/.arxiv_cache/eprint/1006.5516.src` | `99faa3887b0e14930949b95e660b4f7057aa619c5aa2ca6e8070e478af5115b8` |

---

## 2. Primary-Source Statement Fidelity & `CHARTER.md` L15 Check

Unpacked `tools/.arxiv_cache/eprint/1006.5516.src` (`szeret.tex`, 2798 lines) directly and checked all definitions and citations verbatim:

1. **Problem statement (`single.tex:2668–2672`):** Exact verbatim match in `TARGET.md` L19.
2. **Definitions (`single.tex:99–125, 480–585, 661, 848–886, 1025, 2611–2626`):**
   - Collapse-free ($\ell \notin X, r \notin X$), left-linear, linear, disjoint union $R \oplus S$, modularity, `PRF`/`EPRF` (quantified over all ranked alphabets $\Gamma \supseteq \mathrm{sign}(R)$ and finite $F \subseteq T_\Gamma$), and BTAs (partial, optionally with $\lambda$-rules) all match `single.tex` verbatim.
   - Downward direction (`single.tex:2611–2626`, Theorem `\ref{zuk}`), terminating $\implies$ EPRF (`single.tex:661`), and murg $\implies$ GSM-TRS $\implies$ EPRF (`single.tex:884, 1025`) all match `single.tex`.
3. **`CHARTER.md` L15 completeness:** Satisfied. The bullet at `single.tex:2668–2672` asks about 4 distinct TRS classes. Theorem 2 refutes the conjunctive statement outright (and settles the general collapse-free class negatively), while Theorem 1 completely settles both the left-linear and linear collapse-free classes positively. Leaving the distinct right-linear collapse-free class as an explicit non-claim is transparent and not "the next case of a parametrized problem."

---

## 3. Blocking Finding (`B1`)

### `B1` — False Inductive Inequality `lh(s_i) < lh(t)` in Theorem 1 Case 1 (`PROOF.md` L26 & L31)

- **Location:** `PROOF.md` §2, lines 22, 26, and 30–31:
  - L22 defines each third-party symbol $f \in \Gamma \setminus (\Sigma_R \cup \Sigma_S)$ as its own singleton block $\mathrm{blk}(f) = \{f\}$.
  - L26 defines layer-height by:
    $$\mathrm{lh}(t) := 1 + \max\bigl(\{0\} \cup \{ \mathrm{lh}(t_i) \mid \mathrm{blk}(g) \neq \mathrm{blk}(\mathrm{root}(t_i)) \} \cup \{ \mathrm{lh}(t_i) - 1 \mid \mathrm{blk}(g) = \mathrm{blk}(\mathrm{root}(t_i)) \}\bigr).$$
  - L30–31 (**Case 1**, $\mathrm{root}(t) = f \in \Gamma \setminus (\Sigma_R \cup \Sigma_S)$) peels a single top symbol $t = f(s_1, \dots, s_r)$ and asserts:
    > *For $r \ge 1$, each $s_i$ has $\mathrm{lh}(s_i) < \mathrm{lh}(t)$, so by IH each $L_i := (R \oplus S)_\Gamma^*(\{s_i\})$ is (effectively) recognizable over $\Gamma$...*
- **Explicit counterexample refuting L31:**
  Let $f \in \Gamma \setminus (\Sigma_R \cup \Sigma_S)$ be any unary symbol and $a \in \Sigma_S$ be a constant, and take $t := f(f(a))$, so $r = 1$ and $s_1 = f(a)$.
  - $\mathrm{lh}(a) = 1$.
  - $\mathrm{blk}(f) = \{f\} \neq \Sigma_S = \mathrm{blk}(a) \implies \mathrm{lh}(s_1) = \mathrm{lh}(f(a)) = 1 + \max(0, 1) = 2$.
  - $\mathrm{blk}(f) = \{f\} = \mathrm{blk}(\mathrm{root}(s_1)) \implies \mathrm{lh}(t) = \mathrm{lh}(f(f(a))) = 1 + \max(0, \mathrm{lh}(s_1) - 1) = 1 + \max(0, 1) = \mathbf{2} = \mathrm{lh}(s_1)$!
  - Thus **$\mathrm{lh}(s_1) < \mathrm{lh}(t)$ is FALSE**, so the induction hypothesis on $\mathrm{lh}(t)$ does not apply to $s_1$. (Confirmed computationally.)
- **Trivial repair:**
  Replace strong induction on $\mathrm{lh}(t)$ with **strong induction on the tree size $|t|$** (number of nodes in $t$, or tree height $\mathrm{ht}(t)$). In Case 1, every child $s_i$ of $t = f(s_1, \dots, s_r)$ is a strict subterm ($|s_i| < |t|$); in Cases 2 and 3, every alien subterm $s_i$ of $t = C_0[s_1, \dots, s_k]$ is a strict subterm since $C_0$ contains at least the root symbol of $t$ ($|s_i| < |t|$). This eliminates `lh(t)` altogether and makes the induction unconditionally valid!

---

## 4. Verification of Remaining Proof Components (All Sound)

1. **Theorem 1 — Root-block invariance & layer-substitution Claim (`PROOF.md` L22–23, L33–67):** Sound.
   - Collapse-freeness ($\ell, r \notin X$) + disjointness ($\Sigma_R \cap \Sigma_S = \emptyset$) guarantees root-block invariance at every step.
   - Claim ($\subseteq$): Left-linearity guarantees every variable $x \in \mathrm{var}(\ell)$ occurs at a unique position $\beta_x$ of $\ell$, so $\sigma_v(x) := v/(\pi \cdot \beta_x)$ is well-defined even when duplicating rules previously produced multiple $c_i$-leaves plugged with distinct trees $w_{o_1} \neq w_{o_2} \in L_i$ (and handles ground rules, erasing rules, and duplicating rules uniformly).
   - Claim ($\supseteq$): Homomorphic substitution $c_i \mapsto s_i$ lifts $C_0[c_1, \dots, c_k] \to_R^* v$ to $t \to_R^* \hat{v}$, followed by independent parallel derivations $s_{i(o)} \to_{R \oplus S}^* w_o$ at the $c$-leaf positions.
2. **Theorem 1 — BTA substitution construction (`PROOF.md` L69–80):** Mathematically sound (even when $w_o \in L_i$ contains nested $\Sigma_R$ subterms, because $Q_{\mathrm{top}}$ is disjoint from $Q_1, \dots, Q_k$, has no transitions back to $Q_i$, and has no transitions for symbols outside $\Sigma_R$, so any accepting run must stay in $Q_i$ throughout $w_o$ until jumping to $Q_{\mathrm{top}}$ at $\mathrm{root}(w_o)$). See minor nits `N1`–`N2` below.
3. **Theorem 2 — Counterexample refuting general collapse-free modularity (`PROOF.md` §3):** Completely sound.
   - $R = \{h(x, x) \to q(x, x)\}$ strictly decreases $|t|_h$ by $1$ on every step, hence terminating $\implies$ EPRF (`single.tex:661`).
   - $S = \{a \to f(a), a \to b, c \to f(c), c \to b\}$ is ground/murg/linear GSM $\implies$ EPRF (`single.tex:884, 1025`, and directly proved in 3 lines).
   - Inductive invariant on $h(a, c)$ proves $(R \oplus S)^*_\Gamma(\{h(a, c)\}) \cap L_q = \{q(f^n(b), f^n(b)) \mid n \ge 0\}$, which is non-recognizable by pigeonhole on deterministic BTA states.

---

## 5. Non-Blocking Nits (`N1`–`N4`)

- **`N1` (`PROOF.md` L74 & L78–79):**
  1. Because `single.tex:572` permits $\lambda$-rules ($a \to a'$) in a BTA, explicitly assume WLOG $A_{\mathrm{top}}$ is $\varepsilon$-free (or include any $\lambda$-rules of $\Delta_{\mathrm{top}}$ in $A$ at L74).
  2. At L79, `"add q \in F_{\mathrm{top}} to F if q \to_\varepsilon^* F_{\mathrm{top}}"` has a typo (`q \in F_{\mathrm{top}}` instead of `q \in Q`, and is in fact redundant once every symbol rule $g(q_1, \dots, q_r) \to q$ for $r \ge 0$ is right-closed under $\to_\varepsilon^*$, since every ground tree has a root symbol; or note `single.tex:572` already permits $\lambda$-rules directly).
- **`N2` (`PROOF.md` L31 & L78):**
  1. At L31 (Case 1 BTA), state explicitly that the accepting state set of the constructed BTA is **$\{q_{\mathrm{top}}\}$** (not $F_1 \cup \dots \cup F_r \cup \{q_{\mathrm{top}}\}$).
  2. At L78 (Case 2 BTA), tighten `"no \Sigma_R-rule in A_{\mathrm{top}} can apply inside a tree w_o"` to *"no $\Sigma_R$-rule in $A_{\mathrm{top}}$ can apply inside $w_o$ along an accepting run"* (a non-accepting branch can fire on a nested $\Sigma_R$-subterm inside $w_o$, but gets stuck at $\mathrm{root}(w_o) \notin \Sigma_R$ since $Q_{\mathrm{top}}$ has no transitions back to $Q_i$ or for non-$\Sigma_R$ symbols).
- **`N3` (`PROOF.md` §3 — Provenance attribution to `single.tex:746–781`):** Up to symbol renaming ($g \mapsto h, h \mapsto q, \sharp \mapsto a, \$ \mapsto c, \flat \mapsto b$), $R \oplus S$ in Theorem 2 coincides with Vágvölgyi's own 5-rule murg TRS in `single.tex:746–781` (where he showed it is not a P$\Sigma$RF-TRS, yet overlooked in `single.tex:2672` that it splits into two disjoint collapse-free EPRF-TRSs). Citing `single.tex:746–781` makes provenance fully transparent.
- **`N4` (`verify.py` & `TARGET.md`):** Add a 3-layer BTA substitution test (`p(f(p(a)))` where $w_o$ contains nested $\Sigma_R$ symbols) and a nested third-party symbol test (`p(u(u(a)))`) to `verify.py`, and record artifact SHA-256s in `TARGET.md`.

---

## 6. Computational & Clean-Room Checks

1. **Verbatim `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/vagvolgyi-1006.5516-modularity-prf/verify.py`
   - Result: Exit `0`, empty stderr, `ALL CHECKS PASSED` (Theorem 1 identity 5 cases; 2-layer BTA check 243 trees; Theorem 2 counterexample height $\le 8$, 8 exact diagonal normal forms + right-linear control).
   - External AST check: stdlib-only (`collections.{deque}`, `itertools.{product}`), `0` floats, `0` `/`, `13` assertions.
2. **Independent clean-room verification:**
   - Confirmed `B1` directly on `t = f(f(a))` (`lh(a) = 1`, `lh(f(a)) = 2`, `lh(f(f(a))) = 2`, refuting `lh(s_1) < lh(t)`).
   - Verified Case 2 BTA substitution with right-closure $\varepsilon$-elimination on the **3-layer tree** `p(f(p(a)))` (all `211/211` descendants accepted; `13/13` adversarial mixed-layer non-members rejected).
   - Verified Theorem 1's layer formula on nested third-party `p(u(u(a)))` (`7/7` exact BFS match).

---

# Blind Pro R2 Delta Re-Audit — `vagvolgyi-1006.5516-modularity-prf`

- **Auditor:** `audit-3` (Blind Pro R2 delta audit; `notes/` not read).
- **Verdict:** **PASS** — **`written proof, internally audited`** (`0` blocking issues, `0` open nits; all R1 items `B1` and `N1`–`N4` verified cleanly closed).
- **Verification Command:** `.venv/bin/python -B -W error -u targets/vagvolgyi-1006.5516-modularity-prf/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASSED`, stdlib-only zero-float / zero-`/` AST with `18` assertions).

## R2 Audited Artifacts & SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/vagvolgyi-1006.5516-modularity-prf/TARGET.md` | `7d97b2c471d44b2a77330547c26f7a886a45b26003e607a85f296cd1fa34ece6` |
| `targets/vagvolgyi-1006.5516-modularity-prf/PROOF.md` | `f8516b1055b473a24c7a6a968d273dea862176143e2db9b1de5033ebe1022724` |
| `targets/vagvolgyi-1006.5516-modularity-prf/verify.py` | `bff5a812b5db64b9a54b714c3eefc6a3d5a439b6fc32fa478c44437bdc48f371` |
| `tools/.arxiv_cache/eprint/1006.5516.src` | `99faa3887b0e14930949b95e660b4f7057aa619c5aa2ca6e8070e478af5115b8` |

*(Digests recorded in `TARGET.md` L45–46 match `shasum -a 256` verbatim to all 64 hex chars.)*

## R2 Closure Verification

1. **`B1` CLOSED:** `lh(t)` is removed and replaced with strong induction on **tree size** $|t| \ge 1$ (`PROOF.md` L24–30, `TARGET.md` L29). Both Case 1 (proper children $s_i$ of $f(s_1, \dots, s_r)$, including nested third-party $f(f(a))$) and Cases 2–3 (proper alien subterms $s_i$ of $C_0[s_1, \dots, s_k]$) satisfy $|s_i| < |t|$ unconditionally.
2. **`N1` CLOSED:** `PROOF.md` L65–74 assumes WLOG $\varepsilon$-free $A_{\mathrm{top}}, A_i$, cites `single.tex:572` for $\lambda$-transitions, and replaces the L79 typo with exact right-closure of all symbol rules ($r \ge 0$) under $\to_\lambda^*$ keeping $F_{\mathrm{top}}$.
3. **`N2` CLOSED:** `PROOF.md` L27 specifies accepting state set $\{q_{\mathrm{top}}\}$ in Case 1, and L73 tightens the Case 2 BTA invariant to accepting runs (explicitly noting that non-accepting branches entering $Q_{\mathrm{top}}$ inside $w_o$ get stuck at $\mathrm{root}(w_o) \notin \Sigma_R$).
4. **`N3` CLOSED:** `PROOF.md` L86 and `TARGET.md` L30 transparently attribute $R \oplus S$ (up to symbol renaming) to Vágvölgyi's 5-rule murg TRS in `single.tex:746–781`.
5. **`N4` CLOSED:** `verify.py` adds nested third-party checks (`u(u(a))`, `p(u(u(a)))`) and a full 3-layer right-closed $\varepsilon$-free BTA substitution check on `p(f(p(a)))` (`211/211` descendants accepted, `13/13` adversarial non-members rejected), and `TARGET.md` records exact SHA-256 digests.
