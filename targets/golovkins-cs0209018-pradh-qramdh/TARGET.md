---
source: Marats Golovkins and Maksim Kravtsev, "Probabilistic Reversible Automata and Quantum Automata", arXiv:cs/0209018 (16 Sep 2002; Proc. COCOON 2002, LNCS 2387, pp. 574–583), main.tex §5 (L1583–1626)
status: reported
owner: attack-362
started: 2026-12-10
updated: 2026-12-10T15:28Z
identifiers:
  - arXiv:cs/0209018
  - pra-dh
  - qra-m-dh
  - enhanced-qfa
  - probabilistic-reversible-automata
scout: scout-27
---

# Target: Can Every Decide-and-Halt Probabilistic Reversible Automaton (`PRA-DH`) Be Simulated by an Enhanced Mixed-State QFA (`QRA-M-DH`)? (Golovkins–Kravtsev 2002)

## Exact Problem Statement

From Marats Golovkins and Maksim Kravtsev, *"Probabilistic Reversible Automata and Quantum Automata"*, `arXiv:cs/0209018` (`main.tex`, §5, L1587–1590 & L1608–1610):

> "Generally, language classes recognized by C-automata are closed under boolean operations (though this is open for QRA-M-C), while DH-automata are not (though this is open for QRA-M-DH and possibly for PRA-DH)."
>
> "In Introduction, we demonstrated some relation between PRA-C and QRA-M-DH (and hence, QRA-M-C). However, due to the example above, we do not know exactly, whether every PRA-C can be simulated by QRA-M-C, or whether every PRA-DH can be simulated by QRA-M-DH."

*(Status note: `PRA-C` vs `QRA-M-C` [Latvian QFA, `LQFA`] and Boolean closure of `QRA-M-C` were settled by Ambainis–Beaudry–Golovkins–Ķikusts–Mercer–Thérien 2006 — both recognize exactly the block-group languages, which are closed under Boolean operations. This target focuses strictly on the **decide-and-halt** pair **`PRA-DH` vs `QRA-M-DH`** [Nayak's enhanced QFA, `EQFA`], which remains open!)*

### Primary Definitions (`main.tex`, L100–142, L190–215, L1408–1423, L1560–1626)

- **1-way `PRA-DH`:** A finite automaton $A = (Q, \Sigma, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, Q_{\mathrm{non}}, \delta)$ over circular tape alphabet $\Gamma = \Sigma \cup \{\#, \$\}$, whose transition matrix $V_\sigma$ ($(V_\sigma)_{i,j} = \delta(q_j, \sigma, q_i)$) is **doubly stochastic** for every $\sigma \in \Gamma$ (rows and columns sum to 1, nonnegative entries). Acceptance is **decide-and-halt (DH)**: after each step the automaton halts and accepts/rejects upon entering $Q_{\mathrm{acc}}/Q_{\mathrm{rej}}$, continuing only on $Q_{\mathrm{non}}$. Language recognition is bounded-error (`interval (p_1, p_2)` with $p_1 < p_2$).
- **1-way `QRA-M-DH` (Nayak 1999 enhanced QFA, `EQFA`):** Mixed-state 1-way quantum finite automaton applying unitary/CPTP mixed-state evolution compatible with orthogonal intermediate DH measurement (equivalently trace-preserving evolution with halt-on-accept/reject projections at each step; note: `Theorem`, L1620–1622 observes that if every doubly stochastic matrix $V_\sigma$ of a `PRA-DH` has a **unitary prototype** $U$ with $|U_{i,j}|^2 = S_{i,j}$, then it can trivially be simulated by a `QRA-M-DH` — yet unistochastic matrices are a strict subset of doubly stochastic matrices, e.g. the $3 \times 3$ matrix $\frac{1}{2}\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix}$).

### Concrete Open Goal

1. **Primary:** Prove or disprove whether every language recognized with bounded error by a `PRA-DH` is also recognized with bounded error by a `QRA-M-DH` (`EQFA`). *(In fact, Golovkins–Kravtsev–Kravcevs 2010–2011 further conjectured the stronger equality `MM-QFA = DH-PRA = EQFA`!)*
2. **Related (same paper, L1589–1590):** Determine whether the bounded-error language classes recognized by `PRA-DH` and by `QRA-M-DH` are closed under union/intersection.

### Origin Year & P vs NP Connection

- **Origin year:** **2002** (`arXiv:cs/0209018`, COCOON 2002).
- **Connection to P vs NP:** Directly links classical doubly stochastic (Birkhoff polytope) vs. quantum unistochastic transition semigroups in restricted constant-space automata; closely parallels algebraic automata theory (monoid varieties $\mathbf{ER}$, $\mathbf{R}*\mathbf{G}$).

## Gate 1 Novelty Verification (`2026-12-10T14:20:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `cs/0209018`.
- `tools/novelty_grep.py 0209018`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0209018`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- **Anti-stale check (2002–Dec 2026):** Checked follow-ups by the exact authors: **Golovkins–Kravtsev–Kravcevs (2010–2011)** (*"Quantum Finite Automata and Probabilistic Reversible Automata: R-trivial Idempotent Languages"*, `lu.lv` PDF) explicitly states *"Measure-many quantum finite automata (MM-QFA) were defined in 1997 and their language class characterization problem remains open still"* and states the **Hypothesis: `MM-QFA = DH-PRA = EQFA`**! Checked `arXiv:0911.3266v3` (Li–Qiu–Zou–Li–Wu–Mateus 2010) and `arXiv:1507.01988v2` (Ambainis–Yakaryılmaz 2015/2018) — `ABGKMT 2006` resolved `PRA-C = QRA-M-C` (LQFA), NOT `PRA-DH` vs `QRA-M-DH` (`EQFA` / `NaQFA`).
- **Cached primary source:** `tools/.arxiv_cache/eprint/cs_0209018/main.tex`.
- **Caveat for Gate 2:** Precisely check the exact definition of `QRA-M-DH` (= Nayak 1999 `EQFA` / `NaQFA` vs. `BiQFA` in Golovkins–Kravtsev–Kravcevs 2011), because `BiQFA` allows arbitrary bistochastic quantum operations (which trivially simulate `DH-PRA`!) whereas `NaQFA`/`EQFA` restricts to unitary + projective measurements (so the Birkhoff vs. unistochastic obstruction is genuine!).

## Gate 2.5 Novelty & Proof Status (`2026-12-10T14:53:21Z`, `attack-362`)

- **Gate 2.5 receipt:** `notes/novelty-gate2.5.md` (`PASS — NOVEL / OPEN`, `0` collisions across arXiv API, local trackers, `isitsolved`, `novelty_grep`, and 2002–2026 literature incl. `arXiv:2106.03513` and `arXiv:2608.04354v1`).
- **Draft resolution:** `notes/attack-362-proof-sketch.md` settles the primary open question of `arXiv:cs/0209018` §5 L1608–1610 affirmatively (**YES**): every rational `PRA-DH` is simulated *exactly* by a unistochastic `PRA-DH` / `QRA-M-DH` (`EQFA`), and every arbitrary real `PRA-DH` is simulated *uniformly within arbitrary $\eta > 0$* by a rational-orthostochastic `PRA-DH` / `QRA-M-DH` (via the Majorization Drop Lemma + Birkhoff–von Neumann + Walsh–Hadamard/DFT), proving $\boldsymbol{\mathcal{L}}(\mathrm{PRA\text{-}DH}) \subseteq \boldsymbol{\mathcal{L}}(\mathrm{QRA\text{-}M\text{-}DH})$ (i.e., $\boldsymbol{\mathcal{L}}(\mathrm{DH\text{-}PRA}) \subseteq \boldsymbol{\mathcal{L}}(\mathrm{EQFA})$), along with a sharpness obstruction proving irrational $S(\theta)$ admits no finite-dimensional strongly lumpable or uniform-ancilla unistochastic dilation.
- **Gate 3 receipt (`2026-12-10T15:01Z`, `watch-q`):** `notes/novelty-gate3.md` (`PASS — NOVEL / OPEN`, 0 collisions across 100% resolved OpenCitations v2 + Crossref citations for `GK02`/`GK09`/`GKK11`, full author/technique sweeps, and live trackers).
- **Candidate deliverables (`2026-12-10T15:11:30Z`, `attack-362`):**
  - `PROOF.md`: Complete self-contained resolution (Lemmas 1.1–1.2, 2.1–2.2, 3.1–3.3; Theorems 1–4; Corollary 4.1), addressing all 4 Gate 4 flags explicitly (verbatim `cs/0209018` + `Nayak 99` + `GKK11` model match, all edge cases of Lemma 3.1/Theorem 2, unequal-$M_r$ Theorem 3 orientation, and `GK09`/`GKK11`/`ABGKMT06` scope disclosures).
  - `verify.py`: Pure stdlib exact `int`/`Fraction` verifier (0 AST violations: zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`), passing `.venv/bin/python -B -W error -u targets/golovkins-cs0209018-pradh-qramdh/verify.py` (Suites 0–5 PASS, exit 0).
- **Next step:** Ready for Gate 4 blind audit (`[candidate-ready]`).

