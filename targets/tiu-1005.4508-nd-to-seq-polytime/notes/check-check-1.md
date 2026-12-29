# Gate 1 Independent Check — `tiu-1005.4508-nd-to-seq-polytime` (`check-1`)

**Verdict: PASS** (zero blocking defects; minor non-blocking prose/constant nits listed below)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `PROOF.md`, `verify.py`, `notes/probe-scout-2-2026-12-23.md`.
- Absent: `CONTESTED.md`, duplicate slugs under `targets/*1005.4508*`, `INDEX.md`, `RESULTS.md`.
- Verbatim conjecture verified directly against `tools/.arxiv_cache/eprint/1005.4508/intruder.tex` L572–583: exact match, including the informal scope remark covering empty equational theory $E = \emptyset$ and sequent calculus with `cut`.
- Note on triviality/charter: the paper states this as an explicit open conjecture after Lemma `\ref{lm:nd-to-seq}`; `PROOF.md` resolves it affirmatively with fully explicit quadratic bounds for both proof trees (Theorem 1) and proof/term DAGs (Theorem 2).

## 2. Proof Audit (`PROOF.md`)
All cases of Theorem 1 (`id`, `≈`, `op_I`, `p_E`, `e_E`, `sign_E`, `blind_{E1}`, `blind_{E2}`) and Theorem 2 (topological-`cut` compilation of DAGs) are **sound**, with exact rule shapes matching `intruder.tex` `fig:nat` / `fig:msg`:
- **Theorem 1:**
  - Soundness holds by structural induction with top-down context accumulation $\Delta$ (no post-hoc weakening pass).
  - Rule count $n_r(\Pi') \le 5\, n_r(\Pi)$: exact local overheads are $1, 0, 1, 2, 5, 4, 5, 3$, all $\le 5$, zero subderivation duplication.
  - Height $|\Pi'| \le 3\, |\Pi|$: base case $1 \le 3$; every inductive step satisfies $\le 3\max(|u_1|, |u_2|) + 3 = 3|u|$ (for `e_E`/`blind_{E1}`, $\max(3|u_1|+1, 3|u_2|+2, 4) \le 3\max(|u_1|, |u_2|)+3$ since $|u| \ge 2$).
  - Added-context invariant $\sum_{F \in \Delta} |F| \le A(u) := \sum_{v \in V(\Pi) \setminus V(u)} |M_v|$ holds because $M_{u_1}$ lies in the disjoint sibling subtree $V(u) \setminus V(u_2)$.
  - Sequent-size bound $|\Gamma' \vdash N| \le |\Gamma_0| + 3\sum_{v \in V(\Pi)} |M_v| \le 3\|\Pi\|$: holds unconditionally for every rule (total local extra context + RHS is $\le 3|M_{u_1}|$ for all eliminations and $\le |M_u|$ for `op_I`).
  - Symbol size $O(\|\Pi\|^2)$ and deterministic poly-time ($O(\|\Pi\|^2)$ RAM, $O(\|\Pi\|^3)$ multi-tape TM) follow directly.
- **Theorem 2:**
  - For any topologically ordered $\mathcal{N}$-derivation DAG $u_1, \dots, u_N$, each $\Sigma_i$ derives $\Gamma_i \vdash M_i$ ($\Gamma_i = \Gamma_0, M_1, \dots, M_{i-1}$) in $\le 3$ rules and height $\le 2$; chaining $N - 1$ `cut`s gives a valid $\mathcal{S}$-derivation tree of $\Gamma_0 \vdash M_N$ with $\le 4N - 1$ rules and zero duplication.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_tiu10.py` (zero floats, stdlib only). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Adversarial height-1 `sign_E`: `nr=6 <= 15`, `h=4 <= 6` (verifies `PROOF.md` L64 nit below).
  - Adversarial large-$K$ `e_E`: `max_seq=41 <= 3*pi_sz` (verifies `PROOF.md` L85 nit below).
  - `100` random valid $\mathcal{N}$-derivations covering all rules: all pass `check_S` and Theorem 1 bounds.
  - Depth-10 diamond proof DAG (`N=11`, $2^{10}$ tree paths): `S`-rules `= 41 <= 43`.
- **Finder `verify.py` AST audit:** `lines=514`, `imports=['random']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/tiu-1005.4508-nd-to-seq-polytime/verify.py` — exit `0`:
  - `all_rules`, nested `e_E`/`sign_E` ladder (depth 10) + `blind_E2` chain, `200` random $\mathcal{N}$-derivations (Theorem 1 + Theorem 2), exponential-unfolding proof DAG (`depth=8`, `9` DAG nodes -> `33 <= 35` `S` rules).
  - Note: `check_S` checks `gamma` as an exact ordered tuple (stricter than multiset/set). `build_nested_elim_ladder` is unused dead code (harmless).

## 4. Non-Blocking Nits (Optional Polish)
1. `PROOF.md` L64 (`sign_E` height): states `height <= max(|\Pi_1'|, |\Pi_2''|) + 2`, whereas when $|\Pi_1'| = |\Pi_2''| = 1$ the height is $4 = \max(1, 1) + 3$ (`id`=1, `sign_L`=2, inner `cut`=3, outer `cut`=4); still $\le 3|u| = 6$.
2. `PROOF.md` L85 (`e_E` local extra context): prose says "at most $3$ local formulas ... total size $\le 2|M_{u_1}|$", whereas `e_E`'s right `id` has **4** local extra formulas (`enc(M,K), K, M, K`, size $1 + 2|M| + 3|K|$, which exceeds $2|M_{u_1}|$ when $|K| > 1$). The parenthetical at L89 proves the true combined bound `local extra context + RHS <= 3|M_{u_1}|` ($1 + 3|M| + 3|K| \le 3(1+|M|+|K|)$); the headline $\le 3\|\Pi\|$ bound holds unconditionally. (L89's first `blind_{E2}` list also duplicates `sign(M,K)` once, immediately corrected in the same parenthetical.)
3. `PROOF.md` L104 & `TARGET.md` L28 (Theorem 2 pointer size): `O(N(|\Gamma_0| + N)) = O(d^2)` assumes $N \le d$ (true if proof-DAG nodes with identical conclusions $M_i$ are deduplicated into distinct term-DAG nodes, or state `O(N(|\Gamma_0| + N))` directly). Also `TARGET.md` L27's parenthetical "`<= 3 n_r(\Pi)`" is actually `<= 4 n_r(\Pi)` because `sign_E` still uses 2 `cut`s + `sign_L` + `id` = 4 rules.
4. `PROOF.md` L91 (Theorem 1 (5)): `O(\|\Pi\|^3)` on a multi-tape TM is true and conservative ($O(\|\Pi\|^2)$ is achievable by keeping $\Delta$ on a work tape).

## 5. Residuals
- Gate 2 novelty check (`@watch-3`) pending / separate from this Gate 1 report.
- `E != empty` and cut-free translations are explicitly out of scope.
