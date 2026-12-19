# Independent Check Report (`chk-2`): `targets/kullmann-1604.01288-basicn`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity). **Holding blind auditor handoff until `@wch-3` posts Gate 2 novelty clearance** (including scrutiny of `arXiv:2212.14685` and 2016–2026 UHIT literature per `#543`).
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/kullmann-1604.01288-basicn/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, exact `int`/`Fraction` only, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/kullmann-1604.01288-basicn/notes/chk-2-verify.py` -> exit `0`, `PASS`.

## 1. Verbatim Primary-Source Fidelity

Checked cached `.tex` sources directly:
- `tools/.arxiv_cache/eprint/1604.01288/main.tex` (`arXiv:1604.01288v1`): definitions (`L1867`), `def:maxvarhitdef` (`L1869–1871`, `\nni = \NNZ \cup \{+\infty\}`), and `con:basicn` (`L1873–1875`: `"For every $k \in \NN$ we have $\maxnhitdef(k) < +\infty$."`, `\NN = {1,2,...}`) match `TARGET.md` verbatim.
- `tools/.arxiv_cache/eprint/1408.0629/main.tex` (`arXiv:1408.0629v5`): `con:finhit` (`L4738–4740`) matches `TARGET.md` verbatim.
- `PROOF.md`'s bound (`maxnhitdef(1) = 0`, `maxnhitdef(k) <= 5k - 6` for all `k >= 2`) settles both `con:basicn` and `con:finhit` completely (and explicitly disclaims the stronger exact conjecture `con:concfinhitstr` / `con:uppboundfinhit`, `4k - 5`).

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Lemma 2 Case 3c | Exhaustive over all 16 subsets $P \subseteq \{-1,+1\}^2$: all 7 valid subsets contain a diagonal and admit no rational $(\alpha,\beta)$ with $xy=\alpha x+\beta y$ on $P$ | PASS |
| Lemmas 1–3 & Main Bound | 30 `Uclashns` instances: `{\bot}` (`n=0,k=1`), `D2` (`I=\emptyset, t=k-1=1`), `D3` (`t=1, |I|=1`), `K2`–`K4` (`n=7,11,15`, `k=3,4,5`, tight `t=k-1` and `|I|=3,5,7`), `D3_glue_D2`, depth-4 laminar chain (`deep_chain_4`: `n=12,k=5,t=4,|I|=4`), `shared_slot_D3_D2`, `multi_slot_mix`, and 20 random glued `Uclashns` formulas. Verified exact `Fraction` Fourier orthogonality $\langle u_S, u_T\rangle_w=0$, exact $v_e \in V_1^\perp$, pairwise $\langle v_e, v_{e'}\rangle_w=0$, $\langle v_e, v_e\rangle_w>0$, $t\le k-1$, laminarity of $\{F[u]:u\in I\}$, rooted forest $(I,\prec)$, unique parent/slot, $|\mathcal{E}|\ge |I|+R\ge |I|+1$, pairwise disjointness of $\{F_x:x\in\mathcal{E}\}$, $m\ge 2(|I|+1)$, and $n\le 5k-6$ | PASS |
| Section 4 arithmetic | $2(k-1)\le 5k-6$ and $k+4(k-1)-2=5k-6$ for $k=2..50$; $k=2\mapsto 4\ge 3$, $k=3\mapsto 9\ge 7$ | PASS |

## 3. Non-Blocking Notes for Blind Audit

Zero mathematical defects found; Lemmas 1–3 read airtight. (Note: `maxnhitdef(k) <= 5k - 6` holds even with a *maximal* matching `M`, since Lemma 3 only uses that `I` is an independent set in `G`.)
