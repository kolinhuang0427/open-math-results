---
source: "Olaf Beyersdorff and Oliver Kullmann, 'Hardness measures and resolution lower bounds', arXiv:1310.7627v2 [cs.CC] (2014-02-17), main.tex §6.1 `que:2xor` (L2848–2850) and §9.1 `thm:2xor` (L3171–3178); encoding `X_1` from Gwynne–Kullmann arXiv:1309.3060v4 `def:1softxor` (L2374–2385)."
status: reported
owner: scout-1
updated: 2027-01-01T09:22:09Z
identifiers:
  - arXiv:1310.7627
  - arXiv:1310.7627v2
  - arXiv:1309.3060v4
  - que:2xor
  - thm:2xor
  - semspace
  - Beyersdorff
  - Kullmann
---

# Target: Beyersdorff–Kullmann `1310.7627v2` Question `que:2xor`

- **Started (UTC):** `2026-12-20T18:37:09Z` (initial screening recorded `2026-12-20T18:49:00Z`)
- **Domain:** Proof Complexity (Semantic Space of Two XOR-Clauses)

## Verbatim Primary Statement (`arXiv:1310.7627v2`, `main.tex` L2848–2850 & L3171–3178)

```latex
\begin{quest}\label{que:2xor}
  What is the semantic space of the (unsatisfiable) example of 2 XOR-clauses (Theorem \ref{thm:2xor})?
\end{quest}
```

```latex
\begin{thm}\label{thm:2xor}
  For $n \in \NN$ and (different) variables $v_1,\dots,v_n$ consider the system
  \begin{eqnarray*}
    v_1 \oplus v_2 \oplus \dots \oplus v_n &=& 0 \\
    v_1 \oplus v_2 \oplus \dots \oplus \ol{v_n} &=& 0,
  \end{eqnarray*}
  that is, consider the XOR-clauses $C_1 := \set{v_1,\dots,v_n}$ and $C_2 := \set{v_1,\dots,v_{n-1},\ol{v_n}}$. ... Now let $T_n := X_1(\set{C_1,C_2})$ ...
\end{thm}
```

Encoding `X_1` verbatim from `arXiv:1309.3060v4` (`def:1softxor`, L2374–2385): for $n \ge 3$, $X_1(C_1)$ uses fresh chain variables $y_2, \dots, y_{n-1}$ with $v_1 \oplus v_2 = y_2$, $y_{i-1} \oplus v_i = y_i$ ($3 \le i \le n-1$), $y_{n-1} \oplus v_n = 0$; $X_1(C_2)$ uses fresh $z_2, \dots, z_{n-1}$ ending in $z_{n-1} \oplus v_n = 1$; each equation is translated via `X_0`.

## Gate 1 Novelty Receipt (`2026-12-20T18:37Z`)

- `tools/novelty_grep.py "que:2xor" "2xor" "semantic space" "two XOR"`: `0` hits across `232` snapshots.
- `tools/isitsolved_watch.py query "que:2xor" "2xor" "thm:2xor"`: `0` hits.
- `INDEX.md` / `RESULTS.md`: `0` hits claiming `que:2xor` (sibling `beyersdorff-1310.7627-unbhd2xc` settled `con:unbhd2xc`, noting `hd(T_5)=4<5`).
- `search_web`: `0` settlements found for `ss(T_n)`.
- **Not covered:** S2/OA APIs currently `HTTP 429`.

## Resolution Artifacts (`2027-01-01T09:22:09Z`, `status: reported`)

- **Proof:** [PROOF.md](PROOF.md) — settles Question `que:2xor` for all $n \in \mathbb{N} = \{1, 2, \dots\}$ under the canonical shared variable ordering $(v_1, \dots, v_n)$ of `thm:2xor` / `def:1softxor` (and `arXiv:1309.3060v4`, `exp:twoxorts`):
  $$\mathrm{ss}(T_1) = 2,\quad \mathrm{ss}(T_2) = 3,\quad \mathrm{ss}(T_3) = \mathrm{ss}(T_4) = \mathrm{ss}(T_5) = 4,\quad \mathrm{ss}(T_n) = 5 \;\;(n \ge 6)$$
  (with corollary $\mathrm{rs}(T_n) = 5$ for all $n \ge 6$; $\mathrm{rs}(T_5) \in \{4, 5\}$ is outside `que:2xor`). Computer-assisted proof via substitution monotonicity ($T_n \to D_4$ for $n \ge 6$), $\mathbb{F}_2$-affine entry rigidity, and an exact finite prime-implicate closure ($|\mathcal{R}_L| = 554{,}924$ states across $7{,}555$ symmetry orbits, depth $17$, $\min |S_0| = 14$). Not externally peer-reviewed or formalized in a proof assistant.
- **Verifier:** [verify.py](verify.py) — standalone, pure-integer, zero-float Python verifier covering $T_1 \dots T_5$, the $\mathrm{rs}(T_n) \le 5$ upper bound, substitutions, Blake–Quine exactness, $\mathrm{Aut}_+(D_4)$ ($256$ elements), $\tau$, $\mathrm{Entry}_L$ ($55$ states), and the full canonicalized closure of $\mathcal{R}_L$.
- **Audit:** [AUDIT.md](AUDIT.md) — strictly blind adversarial audit (Pass-2 `PASS`); independent Gate 3 `G3_PASS` in [notes/novelty-g3-watch-2-20270101.md](notes/novelty-g3-watch-2-20270101.md).
