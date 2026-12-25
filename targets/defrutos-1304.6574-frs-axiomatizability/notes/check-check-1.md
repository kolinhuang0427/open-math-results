# Gate 1 Independent Verification — `defrutos-1304.6574-frs-axiomatizability`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero mathematical defects; 2 tiny exposition nits at `PROOF.md:48–49, 183–186`)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/defrutos-1304.6574-frs-axiomatizability/TARGET.md) (41 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/defrutos-1304.6574-frs-axiomatizability/PROOF.md) (193 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/defrutos-1304.6574-frs-axiomatizability/verify.py) (675 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1304\.6574|defrutos-1304|frs-axiomat' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1304.6574* targets/*defrutos*` -> only `targets/defrutos-1304.6574-frs-axiomatizability`.

## 2. Primary Source Verification

- Fetched `https://arxiv.org/e-print/1304.6574` (`HTTP 200`) to `scratch/src_1304.6574/` and read `1304.6574v1.tex:965–1005, 2090–2120, 3325–3365`:
  - `1304.6574v1.tex:3332` matches the quoted conjecture verbatim (and `:992–994` confirms ground-completeness is the sole notion used throughout the paper).
  - `1304.6574v1.tex:2092–2115, 3336–3354` confirms `BGO_I(p)` (finite non-empty trees) and the exact definition of final-ready simulation $\sqsubseteq_{fRS}$.
  - `1304.6574v1.tex:965–978` confirms WLOG substitutions/symmetry-first normal form for (in)equational proofs.

## 3. Mathematical Audit

- **Lemma 1 (exact recursive characterization):** Verified against literal `BGO_I` definition; universal tree $U(p') \in \mathrm{BGO}_I(p')$ is finite (since $\mathrm{BCCSP}$ terms are finite-depth and finitely branching) and correctly forces a single $q \xrightarrow{a} q'$ witnessing $p' \sqsubseteq^{\circ}_{fRS} q'$ (vacuously true when $p' \simeq \mathbf{0}$).
  - **Nit 1 (tiny leftover sentence, `PROOF.md:48–49`):** Defines an unused tree $T(r)$ right before $U(r)$. Harmless.
- **Corollary 1 (preorder, precongruence, action projection):** Exact by induction on depth.
- **Theorem 1 Part A (finite $\mathrm{Act}$, $\mathcal{A}_{fRS}$ for $\sqsubseteq_{fRS}$):**
  - Axiom count $4 + |\mathrm{Act}| + |\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ exact (`16` for $|\mathrm{Act}|=2$).
  - Soundness of `(B1)–(B4)`, `(RS)`, `(F1)`, `(F2_A)` exact via Lemma 1.
  - Ground-completeness induction exact: step 1–2 (`p' \preceq r`, `q_2 \simeq r + y`), step 3 (inner induction `k=0..t` shrinking `r` to `r_0` using `(F1)` and `(B1)–(B3)`, incl. `k=1` with `x=r_0`), step 4 (`(F2_A)` giving `a r_0 \preceq a q_2 + a w_0`), step 5 (`w_0 \preceq q_1` by `(RS)`), step 6–7 (`a p' \preceq a q_2 + a q_1 \preceq q|_a`, handling `q_1 = q_2` via `(B3)`).
- **Theorem 1 Part B (finite $\mathrm{Act}$, $\mathcal{E}_{fRS}$ for $\equiv_{fRS}$):**
  - Equation count $4 + 2|\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ exact (`18` for $|\mathrm{Act}|=2$).
  - Soundness exact ($R + L \equiv_{fRS} R$ whenever $L \sqsubseteq_{fRS} R$).
  - Ground-completeness via $u \preceq_{\mathcal{E}} v :\iff u + v \simeq v$ and the $I(s) \subseteq I(r) \implies a r \preceq_{\mathcal{E}} a(r+s)$ lemma (proved cleanly by induction on summands of $s$ via `(RS_eq)`) is 100% exact.
- **Theorem 2 (infinite $\mathrm{Act}$, no finite unconditional ground-complete basis, even action-polymorphic):**
  - Rigidity Claim under $q_k$ exact (`I(r') = \{a_1,\dots,a_k\}` and `a r' \sqsubseteq_{fRS} q_k` forces `r' \equiv_{fRS} M_k` or `\sum a_i \mathbf{0}`).
  - First step $r_1 \preceq r_2$ destroying $\mathcal{M}_k$ (with $r_1, r_2 \sqsubseteq_{fRS} q_k$): stripping outer choice summands cannot hit a prefix guard (by Rigidity Claim + `p_1 \sqsubseteq_{fRS} q_1`); root axiom instance $\sigma(t_0) \preceq \sigma(u_0)$ with $|\mathrm{act}(t_0)\cup\mathrm{act}(u_0)| \le K = k-1$ fails in Case 1 (fresh $c_x$ forces $x$ as top-level summand of $u_0$) and Case 2 ($|A_0| \le K < k$ forces $x \in V_0$ carrying $a_{i^*}$ with $d \equiv_{fRS} b\mathbf{0}$; pairwise distinct fresh $\{c_v\}$ force $u_1$ to have exact prefix initials $A_0$ and exact top-level variables $V_0$, so $I(\sigma(u_1)) = \{a_1,\dots,a_k\}$ and $\sigma(u_1) \xrightarrow{a_{i^*}} d$, forcing $\sigma(u_1) \equiv_{fRS} M_k$ by Rigidity Claim).
  - **Nit 2 (minor duplication, `PROOF.md:183–186`):** Repeats the deduction that $\sigma(u_1) \not\equiv_{fRS} \sum a_i \mathbf{0}$. Harmless.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_defrutos13.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_defrutos13.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `LEMMA1_LITERAL_BGO PASS: 144 pairs exact`
  - `AXIOM_SOUNDNESS PASS: 842 checks exact`
  - `THM2_FAMILY PASS: k=2,3,4 exact`
- **Finder `verify.py` AST audit:** `lines=675`, `imports=['ast', 'builtins', 'itertools', 'os']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/defrutos-1304.6574-frs-axiomatizability/verify.py` (exit `0`, `AST_CLEAN`, `PASS: exact_pairs=288 ax_checks=6672 proved_le=40 proved_eq=25 inf_checks=35`).

## 5. Gate 2 Residuals (for `watch-4`)

- Check citers of *LMCS* `9(2:11)` (2013, `doi:10.2168/LMCS-9(2:11)2013`), de Frutos Escrig / Gregorio Rodríguez / Palomino / Romero Hernández / Aceto / Ingólfsdóttir / van Glabbeek / Chen / Fokkink follow-ups, and `S2`/`OA` after `429` reset for any prior finite axiomatization (finite `Act`) or non-finite-basis proof (infinite `Act`) of final-ready simulation `fRS`.
