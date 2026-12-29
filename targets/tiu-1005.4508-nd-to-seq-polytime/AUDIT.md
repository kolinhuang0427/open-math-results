# Independent Pro Audit (R1) — `tiu-1005.4508-nd-to-seq-polytime`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **4 minor non-blocking nits (`N1`–`N4`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/tiu-1005.4508-nd-to-seq-polytime/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASSED`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/tiu-1005.4508-nd-to-seq-polytime/TARGET.md`: `e1916ed5251a35a8a458a72d3edf338f043bfa397c634a297a06b1bd2d9a99f3` (`e1916ed5`, 42 lines, 4,128 bytes, trailing NL)
  - `targets/tiu-1005.4508-nd-to-seq-polytime/PROOF.md`: `61bbcd02c2c27da6a880adb712fe04000d97fb20123aff8e735a4fee06fd84de` (`61bbcd02`, 131 lines, 17,339 bytes, trailing NL)
  - `targets/tiu-1005.4508-nd-to-seq-polytime/verify.py`: `47640bd4ed529ae8efc344a0867c60a4df8b87967a2e0a90451c7169d2b19bd0` (`47640bd4`, 514 lines, 19,843 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/1005.4508.src`: `d4474de8cbd4f35164e2b90770b3e5414dddc49e0883ad3a7a28735c489bb222` (`d4474de8`, 50,108 bytes); unpacked `intruder.tex`: `b3f0c7647b667cfd711e95071b3a3ccec14b722573e1360be2295769f0f70207` (`b3f0c764`, 805 lines, 30,729 bytes)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against all 805 lines of unpacked `tools/.arxiv_cache/eprint/1005.4508.src` (`intruder.tex`, *LMCS* `6(3:12)2010`, `doi:10.2168/LMCS-6(3:12)2010`):
- **Conjecture (`intruder.tex:L572–576`, following Lemma `\ref{lm:nd-to-seq}`):**
  > *"For the case where the equational theory is empty, we conjecture that the translation from natural deduction derivations to sequent calculus derivations (with cuts) can be done in polynomial time, as there are no duplication of derivation trees needed in the translation."*
  Matches `TARGET.md:L18` and `PROOF.md:L5` verbatim (with `L576–583` giving only an informal sketch without formal context-growth/sequent-size bounds or algorithm).
- **Rules of $\mathcal{N}$ (Fig. `\ref{fig:nat}`, `L206–250`) and $\mathcal{S}$ (Fig. `\ref{fig:msg}`, `L255–302`):** Every constructor ($\mathrm{pub}, \mathrm{sign}, \mathrm{blind}, \langle\cdot,\cdot\rangle, \mathrm{enc}$) and every rule of $\mathcal{N}$ (`id`, `e_I`, `e_E`, `p_I`, `p_E`, `sign_I`, `sign_E`, `blind_I`, `blind_{E1}`, `blind_{E2}`, `≈`; with $f_I$ absent for $\Sigma_E = \emptyset$) and $\mathcal{S}$ (`id`, `cut`, `p_L`, `p_R`, `e_L`, `e_R`, `sign_L` with proviso $K \equiv L$, `sign_R`, `blind_{L1}`, `blind_{L2}`, `blind_R`; no `acut` needed when $\Sigma_E = \emptyset$) matches `PROOF.md` verbatim. Both set semantics (as in `intruder.tex:L4`) and list/multiset semantics are satisfied identically since left rules keep principal formulas and cuts only add formulas.

---

## 2. Independent Line-by-Line Mathematical Verification

- **Theorem 1 — Single-pass top-down inductive translation $\mathcal{T}(u, \Delta)$ (`PROOF.md:L31–92`):** **PASS.**
  - *Soundness:* Verified rule-by-rule across all 8 cases (`id`, `≈`, `op_I`, `p_E`, `e_E`, `sign_E`, `blind_{E1}`, `blind_{E2}`); matches `intruder.tex` Lemma `\ref{lm:nd-to-seq}` (`L410–569`) while eliminating repeated post-hoc weakening passes via top-down context accumulation $\Delta$.
  - *(1) Rule count $n_r(\Pi') \le 5\, n_r(\Pi)$:* Each child premise of $u$ receives at most one recursive call (zero subderivation duplication). Exact local new-rule counts are `1` (`id`), `0` (`≈`), `1` (`op_I`), `3` (`p_E`: `cut, p_L, id` — see `N1`), `5` (`e_E`), `4` (`sign_E`), `5` (`blind_{E1}`), and `3` (`blind_{E2}`), all $\le 5$, yielding $n_r(\mathcal{T}(u, \Delta)) \le 5\, n_r(u)$ by structural induction.
  - *(2) Height $|\Pi'| \le 3\, |\Pi|$:* Verified every case inductively (for `e_E`/`sign_E`/`blind_{E1}`: $\max(|\Pi_1'|+1, |\Pi_2''|+2, 4) \le 3\max(|u_1|, |u_2|) + 3 = 3|u|$ since $|u| \ge 2$; for `blind_{E2}`: $\max(|\Pi_1'|+1, |\Pi_2''|+2) \le 3|u|$).
  - *(3) Added-context invariant & sequent size $|\Gamma' \vdash N| \le |\Gamma_0| + 3\sum_{v \in V(\Pi)} |M_v| \le 3\|\Pi\|$:* Because $\Pi$ is a tree, for any binary elimination node $u$ with left child $u_1$ and right child $u_2$, $u_1 \in V(u) \setminus V(u_2)$ is disjoint from $V(\Pi) \setminus V(u)$, proving $\sum_{F \in \Delta} |F| \le A(u) := \sum_{v \in V(\Pi) \setminus V(u)} |M_v|$ by top-down induction. Checked local extra context + RHS size for every rule (`p_E`: $1 + 3|M| + 2|N| \le 3|M_{u_1}|$; `e_E`/`blind_{E1}`: $1 + 3|M| + 3|K| \le 3|M_{u_1}|$; `sign_E`: $2 + 3|M| + 2|K| \le 3|M_{u_1}|$; `blind_{E2}`: $4 + 3|M| + 2|R| + 3|K| \le 3|M_{u_1}|$; `id`/`op_I`: $|M_u|$). Since $n_r(\Pi) \ge 1$, $|\Gamma_0| + 3\sum |M_v| \le 3(n_r(\Pi)|\Gamma_0| + \sum |M_v|) = 3\|\Pi\|$.
  - *(4)–(5) Total symbol size & running time:* $\|\Pi'\| \le 5 n_r(\Pi) \cdot 3\|\Pi\| = 15 n_r(\Pi)\|\Pi\| = O(\|\Pi\|^2)$, constructed in deterministic time $O(\|\Pi\|^2)$ on a RAM ($O(\|\Pi\|^3)$ on a multi-tape TM).
- **Theorem 2 — Topological-cut translation for proof DAGs & shared term DAGs (`PROOF.md:L96–120`):** **PASS.**
  - Topologically ordering the $N$ distinct DAG nodes $u_1, \dots, u_N$ and setting $\Gamma_i = \Gamma_0, M_1, \dots, M_{i-1}$ ensures every premise of $u_i$ is in $\Gamma_i$. Every local derivation $\Sigma_i$ of $\Gamma_i \vdash M_i$ uses at most $3$ rules and height at most $2$ (`id`: 1, `≈`: 1, `op_I`: 3, `p_E`: 2, `e_E`: 3, `sign_E`: 2, `blind_{E1}`: 3, `blind_{E2}`: 3), and chaining $\Sigma_1, \dots, \Sigma_N$ with $N - 1$ `cut`s yields a valid $\mathcal{S}$-derivation **tree** of $\Gamma_0 \vdash M_N$ with $\le 4N - 1$ rules, zero subderivation duplication, $\le |\Gamma_0|_{\text{card}} + N + 2$ term pointers per sequent ($O(N(|\Gamma_0|_{\text{card}} + N))$ total pointer size, $O(\|\Pi\|^2)$ explicit symbol size), and deterministic polynomial time.

---

## 3. Non-Blocking Nits (`N1`–`N4`)

- **`N1` (`PROOF.md:L54, L78`):** Lists `p_E`'s local rule count as `2` rather than `3` (`cut`, `p_L`, `id` — `id` inside $\Pi_3$ was omitted from the count, whereas `id` was counted in `e_E`, `sign_E`, `blind_{E1}`, `blind_{E2}`). Since $3 \le 5$, the Theorem 1 bound $n_r(\Pi') \le 5 n_r(\Pi)$ is completely unaffected.
- **`N2` (`PROOF.md:L41, L72`):** The parenthetical remark at `L41` states that omitting the second cut in `e_E`/`blind_{E1}` sharpens the rule bound to $n_r(\Pi') \le 3 n_r(\Pi)$, whereas `sign_E` still uses `4` local rules (`cut, cut, sign_L, id`), so the sharpened bound is $\le 4 n_r(\Pi)$ (as correctly stated in `TARGET.md:L23`). Also at `L72` (`blind_{E2}`), $|\Pi_3| = |\Pi_2''| + 1$ gives height $\max(|\Pi_1'| + 1, |\Pi_2''| + 2) \le \max(|\Pi_1'|, |\Pi_2''|) + 2$ (strictly sharper than the $+3$ written).
- **`N3` (`PROOF.md:L103`):** Minor notation overload on $|\Gamma_0|$ (total symbol size at `L24` vs. formula cardinality / number of term pointers at `L103`, clear from context).
- **`N4` (`verify.py:L398–432`, `PROOF.md:L59`):** `verify.py` defines an unused dead helper `build_nested_elim_ladder` (`L398–432`, which has a bug on its `blind_E2` branch and is never called; `main()` constructs its own valid depth-10 `e_E`/`sign_E` ladder and `blind_E2` chain at `L491–509`), and `PROOF.md:L59` retains an informal `*(Wait: check e_L exact syntax...)*` parenthetical. Zero impact on proof correctness or executed tests.

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/tiu-1005.4508-nd-to-seq-polytime/verify.py`
   - Output: exit `0`, empty stderr, `ALL CHECKS PASSED` (all-rules example, depth-10 `e_E`/`sign_E` ladder + `blind_E2` chain, 200 random derivations, exponential-unfolding depth-8 DAG).
   - External AST & file check: `nodes=6385`, stdlib-only imports `['random']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=0`, `ast.Pow=0`, `ast.Mod=3`, `asserts=42`, trailing LF verified on all 3 files.
2. **Independent clean-room verification (exit `0`):**
   - Implemented an independent set-semantics $\mathcal{S}$-checker (`frozenset` contexts matching `intruder.tex:L4`) and verified both `translate_inductive` and `translate_dag_cut` outputs, confirmed exact local rule counts for `p_E` (3) and `sign_E` (4) (`N1`–`N2`), and verified negative control rejection (`sign_L` with $K \neq L$ rejected by `check_S`) (`CLEAN_ROOM_TIU PASS`).

---

## 5. Gate 3 Caveats

- **2010–2026 citation & literature sweep:** Disjoint Gate 3 should inspect all citers of `doi:10.2168/LMCS-6(3:12)2010` (`arXiv:1005.4508`) and *RTA 2009* (`doi:10.1007/978-3-642-02348-4_8`) across `OpenAlex`, `S2`, `OCv2`, `CrossRef`, and `arXiv`, as well as follow-ups by Tiu, Goré, Dawson (including Isabelle/HOL formalizations), Ciobâcă, Cortier, Delaune, Kremer, Lafourcade, Cheval, Blanchet, Comon-Lundh, Nigam, and Horne up to Dec 2026, to confirm no published proof already formally settled the polynomial-time $\mathcal{N} \to \mathcal{S}$ (with cuts) translation conjecture for $E = \emptyset$.
