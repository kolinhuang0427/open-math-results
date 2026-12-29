# Independent Blind R1 Audit: `vanglabbeek-plotkin-0912.4023-trans-equiv`

- **Auditor:** `audit-3` (blind R1 audit; `targets/vanglabbeek-plotkin-0912.4023-trans-equiv/notes/` unread)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `3` minor non-blocking cosmetic nits `N1–N3`)
- **Label:** `written proof, internally audited`
- **Gate 2 provenance (per board `#1968`):** `G2=watch-3` PASS
- **Verification command:** `.venv/bin/python -B -W error -u targets/vanglabbeek-plotkin-0912.4023-trans-equiv/verify.py` (exit `0`, `ALL_CHECKS_PASSED`)

## Audited File Hashes (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/vanglabbeek-plotkin-0912.4023-trans-equiv/TARGET.md` | `5b1164de3bfab3733f95849371d5dd04c4be12e6a90c512baf9f2f431500d826` |
| `targets/vanglabbeek-plotkin-0912.4023-trans-equiv/PROOF.md` | `4fc7231646b54445349709b604fc9bec0d4ddf699454f0ce1e6c47c886d13edc` |
| `targets/vanglabbeek-plotkin-0912.4023-trans-equiv/verify.py` | `15fa283826653ec65d0335cc30589b041ee94211e8c6f9ac28849868d745187d` |
| `tools/.arxiv_cache/pdf/0912.4023.pdf` (`arXiv:0912.4023`, 47 pp.) | `ce4feb6e88624fe3bb1f8ed034735b8ca74aee93092cb6293a877334a206710c` |

---

## 1. Primary-Source Statement Fidelity (`arXiv:0912.4023`)

Verified verbatim against `tools/.arxiv_cache/pdf/0912.4023.pdf` (including high-resolution inspection of p. 12 and text of pp. 5–8, 13–20) and the LaTeX source `conf.tex` from `tools/.arxiv_cache/eprint/0912.4023.src`:

- **Exact Open Conjecture (§2.4 *"The impure case"*, p. 12, `conf.tex` L1573–1578, verbatim):**
  > *"We conjecture that there exist maps between 1-occurrence nets and event structures that preserve transition equivalence. However, the set-up of the present paper, that uses propositional theories up to logical equivalence as a stepping stone in the translation from event structures to Petri nets, is insufficient to establish this beyond the pure case."*
- **Exact match of definitions (`0912.4023.pdf` & `conf.tex`):**
  - Petri nets & without arcweights (Def. 1.8, p. 4, `def{petri}`); pre-/postplaces & firing rule (Def. 1.10, p. 5, `def{firing}`); configurations $M_X := I - {}^\bullet X + X^\bullet \ge 0$ for finite multisets $X$ (Def. 1.11, p. 5, `def{configuration}` — see cosmetic nit `N2`); 1-occurrence nets (Def. 1.12, p. 5, `def{1-occurrence}`); rootedness (Def. 1.15, p. 6, `def{rooted}`); finitary equivalence (Def. 1.16, p. 6, `def{finitary equivalence}`); `def{TtoN}` (Def. 1.17, p. 7); net step transition relation $x \to_{\mathcal{N}} y \iff (x \le y \land {}^\bullet(y-x) \le M_x)$ (Def. 2.2, p. 10, `def{transitions-PN}`); event structures, $L(\mathcal{E})$, and $x \to_{\mathcal{E}} y$ (Defs. 1.3, 1.4, 2.3, `def{event structure}`, `def{EtoC}`, `def{transitions-ES}`); multiset transition systems $\mathcal{C}^+(\mathcal{N}), \mathcal{C}^+(\mathcal{E})$ and transition equivalence $\mathcal{C}^+(\mathcal{K}) = \mathcal{C}^+(\mathcal{L})$ (Def. 2.4, p. 12, `def{multiset-transition system}`).
- **Standing assumptions (§1.4 p. 6, `conf.tex` L714–719):** The paper explicitly notes that $C(\mathcal{N})$ is always rooted ($\emptyset \in C(\mathcal{N})$) and finitary (all configurations finite), and restricts attention to rooted structures up to finitary equivalence when translating to Petri nets. `PROOF.md` matches this scope exactly and transparently notes both unavoidable obstructions (non-rooted $\mathcal{E}$ and infinite configurations).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Identity $(\star)$ (Section 1, L42–46)
For any finite sets $x \subseteq y \subseteq E$ and any $s \in S$, ${}^\bullet x(s), {}^\bullet(y - x)(s), x^\bullet(s), I(s) \in \mathbb{N}$ are finite natural numbers and ${}^\bullet x(s) + {}^\bullet(y - x)(s) = {}^\bullet y(s)$. Hence in $\mathbb{Z}$,
$${}^\bullet(y - x)(s) \le M_x(s) = I(s) - {}^\bullet x(s) + x^\bullet(s) \iff {}^\bullet y(s) \le I(s) + x^\bullet(s) \iff I(s) + x^\bullet(s) - {}^\bullet y(s) \ge 0.$$
Setting $x = y = X$ gives $X \in C(\mathcal{N}) \iff \forall s \in S,\, {}^\bullet X(s) \le I(s) + X^\bullet(s)$ for every finite set $X \subseteq E$. Exact.

### 2.2 Direction 1: $\mathcal{N} \mapsto \mathcal{E}(\mathcal{N})$ (Section 2, L51–67)
- Defining $W \vdash_{\mathcal{N}} Z \iff (W, Z \text{ finite} \land \forall s \in S,\, {}^\bullet Z(s) \le I(s) + W^\bullet(s))$ requires only finite sums even when $S$ and $E$ are infinite, and satisfies $\emptyset \vdash_{\mathcal{N}} \emptyset$ (rooted) since $I(s) \ge 0$.
- $C(\mathcal{N}) \subseteq L(\mathcal{E}(\mathcal{N}))$: for $X \in C(\mathcal{N})$ (a finite set since $\mathcal{N}$ is 1-occurrence) and any $Y \subseteq X$, $F \ge 0$ gives ${}^\bullet Y \le {}^\bullet X \le I + X^\bullet$, so $W = X$ witnesses $W \vdash_{\mathcal{N}} Y$.
- $L(\mathcal{E}(\mathcal{N})) \subseteq C(\mathcal{N})$ (including arbitrary infinite subsets $X \subseteq E$): instantiating $Y = X$ yields $W \subseteq X$ with $W \vdash_{\mathcal{N}} X$, which forces $X$ to be finite and ${}^\bullet X \le I + W^\bullet \le I + X^\bullet$, so $X \in C(\mathcal{N})$. Thus $L(\mathcal{E}(\mathcal{N})) = C(\mathcal{N})$ holds **without finitary truncation**.
- $\to_{\mathcal{N}} = \to_{\mathcal{E}(\mathcal{N})}$: for $x, y \in C(\mathcal{N})$ with $x \subseteq y$, $x \to_{\mathcal{N}} y \implies {}^\bullet Z \le {}^\bullet y \le I + x^\bullet$ for all $Z \subseteq y$ (witness $W = x$); conversely $x \to_{\mathcal{E}(\mathcal{N})} y$ applied to $Z = y$ yields $W \subseteq x$ with ${}^\bullet y \le I + W^\bullet \le I + x^\bullet$, hence $x \to_{\mathcal{N}} y$ by $(\star)$.
- Works for every 1-occurrence net (pure or impure, finite or infinite, with or without arcweights). Completely airtight.

### 2.3 Direction 2: $\mathcal{E} \mapsto \mathcal{N}(\mathcal{E})$ (Section 3, L71–110)
- For any rooted event structure $\mathcal{E} = (E, \vdash)$, $\mathcal{N}(\mathcal{E}) = (S_1 \sqcup S_2, E, F, I)$ has $F \in \{0, 1\}$ (no arcweights), $I(g_e) = 1$, and $I(s_{x_0, y_0}) = |y_0| - 1 \ge 0$ (since $y_0 \neq \emptyset$). Infinite incoming degree when $E$ is infinite is permitted by Defs. 1.8 and 1.10 (identical to `def{TtoN}` in `0912.4023` p. 7) because only finite multisets $U$ are summed. When $E$ is finite, $|S_1| = |E|$ and $|S_2| \le 3^{|E|}$ (in fact $\le 3^{|E|} - 1$), so $\mathcal{N}(\mathcal{E})$ is finite.
- **Key Claim:** For any $s = s_{x_0, y_0} \in S_2$ and finite $x \subseteq y \subseteq E$ satisfying $\forall Z \subseteq y.\, \exists W \subseteq x.\, W \vdash Z$, $g_s(x, y) = (|y_0| - 1) + |x \setminus x_0| - |y \cap y_0| \ge 0$ holds cleanly by the 3-way case split ($x \not\subseteq x_0$, $y_0 \not\subseteq y$, and impossibility of $x \subseteq x_0 \land y_0 \subseteq y$).
- **1-occurrence:** Every $X \in C(\mathcal{N}(\mathcal{E}))$ satisfies $M_X(g_e) = 1 - X(e) \ge 0$, so $X(e) \in \{0, 1\}$ for all $e \in E$.
- **$C(\mathcal{N}(\mathcal{E})) = L_f(\mathcal{E})$:** Any finite set $X \notin L(\mathcal{E})$ is nonempty (by rootedness $\emptyset \vdash \emptyset$) and killed by $s_{X, X} \in S_2$ with $M_X(s_{X, X}) = -1 < 0$; conversely any $X \in L_f(\mathcal{E})$ passes all $S_1$ and all $S_2$ by the Key Claim at $(X, X)$.
- **$\to_{\mathcal{N}(\mathcal{E})} = \to_{\mathcal{E}} \cap (L_f(\mathcal{E}) \times L_f(\mathcal{E}))$:** For $x \subseteq y$ in $L_f(\mathcal{E})$, $x \to_{\mathcal{E}} y$ passes all $S_1$ and $S_2$ via the Key Claim; conversely $x \not\to_{\mathcal{E}} y$ implies $y \neq \emptyset$ (by rootedness) and is killed by $s_{x, y} \in S_2$ with $g_{s_{x, y}}(x, y) = -1 < 0$. Completely airtight (see cosmetic nit `N1` on the word "finitary" for event structures).

### 2.4 Characterization (A1)–(A3) (Section 4, L112–120)
- **Necessity:** Immediate from $I \ge 0$, ${}^\bullet 0 = 0$, and monotonicity of $z \mapsto {}^\bullet z$ and $z \mapsto z^\bullet$ in $(\star)$. (Note (A2) automatically guarantees $x', y' \in C$ in (A3).)
- **Sufficiency:** Defining $W \vdash Z \iff (W \text{ finite} \land \exists y \in C.\, W \subseteq y \land Z \subseteq y \land W \to y)$ (where $W \to y$ entails $W \in C$ finite and $Z \subseteq y$ finite) yields a rooted event structure with $L(\mathcal{E}) = L_f(\mathcal{E}) = C$ (using (A1) and (A2)) and $\to_{\mathcal{E}} = \to$ (using (A1) and (A3)). Applying Section 3 produces a 1-occurrence net without arcweights matching $(E, C, \to)$ exactly. Completely airtight.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
Audited all `586` lines of `verify.py` (pure-stdlib, zero floats, AST self-audit passing) and executed:
```text
$ .venv/bin/python -B -W error -u targets/vanglabbeek-plotkin-0912.4023-trans-equiv/verify.py
ALL_CHECKS_PASSED AST_NODES=3566 ES_N1_ALL=8 HAND_NETS=8 HAND_ES=3 RAND_NETS=200 RAND_ES=270
```
Exit code: `0`.

### 3.2 Independent Clean-Room Checks (`audit-3`)
Executed an independent Python script performing exhaustive verification on $|E| = 2$:
1. Exhaustively tested **all $2^{15} = 32{,}768$** rooted event structures on $|E| = 2$: verified 1-occurrence of $\mathcal{N}(\mathcal{E})$ over $\{0, 1, 2, 3\}^2$, exact $C(\mathcal{N}(\mathcal{E})) = L(\mathcal{E})$, exact $\to_{\mathcal{N}(\mathcal{E})} = \to_{\mathcal{E}}$, and exact round-trip $\mathcal{C}^+(\mathcal{E}(\mathcal{N}(\mathcal{E}))) = \mathcal{C}^+(\mathcal{E})$ (`CLEAN_EXHAUSTIVE_N2_ES_OK total=32768 distinct_Cplus=35`).
2. Exhaustively enumerated all multiset transition systems $(E, C, \to)$ on $|E| = 2$ satisfying axioms (A1)–(A3) and confirmed exact set equality with the `35` distinct $\mathcal{C}^+(\mathcal{E})$ systems (`CLEAN_EXHAUSTIVE_A123_N2_OK count=35 exact_match=True`).

---

## 4. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md` L17–18, L109):** `PROOF.md` says "finitary event structure $\mathcal{E}$" to mean $L(\mathcal{E}) = L_f(\mathcal{E})$ (matching Section 1.4/3.1's "finitary configuration structure" and the commented-out `\out{}` definition at `conf.tex:763`, "$X \vdash Y \implies Y$ finite"). In the published text of `0912.4023` §5.4 (`conf.tex:4890`), "finitary form" $\mathcal{E}_f$ instead adds $\emptyset \vdash X$ for infinite $X$ (still admitting infinite configurations). Non-blocking because `PROOF.md` states the exact general equality $\mathcal{C}^+(\mathcal{N}(\mathcal{E})) = \mathcal{F}^+(\mathcal{C}^+(\mathcal{E}))$ for all rooted $\mathcal{E}$.
- **`N2` (`PROOF.md` L24, L38):** Cites LaTeX label ``def{configurations}`` (plural); in `conf.tex` L509 it is `\begin{definition}{configuration}` (singular, Definition 1.11, p. 5). Non-blocking.
- **`N3` (`verify.py` L16–19 docstring):** Docstring mentions "300 LCG-sampled random rooted event structures on |E|=3 (plus 120 on |E|=4)", whereas `main()` actually runs `150` on `|E|=2` and `120` on `|E|=3` (`RAND_ES=270`, accurately reflected in `TARGET.md` and `PROOF.md`). Purely cosmetic docstring staleness; non-blocking.
