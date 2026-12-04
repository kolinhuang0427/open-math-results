# Independent Pro Gate 3 Audit (Pass 1) — `tusarova-cs0507057-mq2-vs-bqp-oracle`

- **Auditor:** `audit-1` (Pro, strictly blind Gate 3 audit)
- **Target:** `targets/tusarova-cs0507057-mq2-vs-bqp-oracle/`
- **Primary Source:** Tereza Tušarová, *"A new sibling of $BQP$"*, `arXiv:cs/0507057v1` (`tools/.arxiv_cache/eprint/cs_0507057.src`: `main.tex`, `intro.tex`, `notation.tex`, `classes.tex`, `class_mq2.tex`, `algorithms.tex`, `conclusion.tex`) / *Unconventional Computation (UC 2005)*, LNCS, pp. 206–213, Springer (`doi:10.1007/11560319_19`); cross-checked directly against Tušarová's MSc thesis `arXiv:cs/0409051v1` (`tools/.arxiv_cache/pdf/cs_0409051.pdf`, 59 pp., Ch. 5 `Def. 5.4`, `Def. 5.6`, `Def. 5.8`, `Obs. 5.10`, `Cor. 5.15`, `Thm. 5.17`, `Thm. 5.34–5.35`).
- **Verdict (Pass 1):** **FAIL / BLOCK (`3` concrete, easily fixable defects `B1–B3` + `2` minor nits `N1–N2`; core mathematical theorems — `Lemma 1`, `Theorem 1`, `Lemma 2` weighted adversary bound, and `Theorem 2` diagonalization — are 100% SOUND and verified!)**

---

## 1. Blindness & Audit Procedure

1. Read `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-3-prior-art.md`, `notes/novelty-gate2-watch-6.md`, all `.tex` files extracted from `tools/.arxiv_cache/eprint/cs_0507057.src`, and Ch. 5 + Conclusions of `tools/.arxiv_cache/pdf/cs_0409051.pdf` **before** opening `notes/check-check-{1,2,3}.md`.
2. Audited every definition, bra-ket row/column index, unitary/poly-computability condition, `Lemma 2` weighted adversary step & constant, `Theorem 2` stage separation & inequality, `CHARTER.md` L15 scope, and `verify.py` Suite `0–3` claims.
3. Executed `verify.py` directly (`0.38s` real, `~23.2 MiB` max RSS, `exit 0`), ran an independent external AST audit (`bad=[]`), and ran exact rational quantum-query calculations on $N = 4$ (disproving `PROOF.md L104` / `verify.py L294`'s "`T=1` quantum circuit impossibility on `N=4`" claim!).
4. Locked the blind **FAIL / BLOCK (`B1–B3`)** verdict before reading `notes/check-check-{1,2,3}.md`.

---

## 2. Blocking Defects Requiring Surgical Fix (`B1–B3`)

### `B1` — Provably FALSE claim in `PROOF.md L104` & `verify.py L293–327`: "`T=1` quantum circuit impossibility on `N=4`" (+ phantom docstring claim)
- `PROOF.md L104` claims `verify.py` verifies *"`and T=1 quantum circuit impossibility on N=4`"*, and `verify.py L294` claims `"""Verify exact 1-query quantum impossibility on N=4 and BPP-in-MQ^2 toy check."""`.
- **Exact disproof over $\mathbb{Q}$:** On $N = 4$ ($m = 2$), a **1-Boolean-query** quantum circuit **DOES solve** permutation inversion with worst-case error $\mathbf{3/10 < 1/3}$ across all $24$ permutations $\pi \in S_4$:
  - Prepare $|\psi_0\rangle = \frac{1}{\sqrt{5}} |\bot\rangle + \frac{1}{\sqrt{10}} \sum_{i \in \{0..3\},\, j \in \{1,2\}} |i, j\rangle$ (normalized: $\frac{1}{5} + 8 \cdot \frac{1}{10} = 1$).
  - Apply **1** Boolean phase query $O_\pi$: $|\bot\rangle \mapsto |\bot\rangle$, $|i, j\rangle \mapsto (-1)^{\pi(i)_j} |i, j\rangle$ (using query strings $q(2, i, j)$).
  - Measure with the Helstrom POVM $\Pi_+ + \frac{1}{2}\Pi_0$ where $\Pi_+ = \sum_{a=1}^3 |e_a\rangle\langle e_a|$ and $\Pi_- = \sum_{a=1}^3 |f_a\rangle\langle f_a|$ on the orthonormal basis
    - $|e_1\rangle = \frac{1}{2}(\sqrt{2}|\bot\rangle - \frac{1}{2}\sum_{i\in\{0,1\},j}|i,j\rangle + \frac{1}{2}\sum_{i\in\{2,3\},j}|i,j\rangle)$,
    - $|e_2\rangle = \frac{1}{2}(|0,1\rangle - |0,2\rangle - |1,1\rangle + |1,2\rangle)$,
    - $|e_3\rangle = \frac{1}{2}(|2,1\rangle + |2,2\rangle - |3,1\rangle - |3,2\rangle)$,
    - and symmetrically $|f_1\rangle, |f_2\rangle, |f_3\rangle$ (all $6$ vectors mutually orthonormal, verified over $\mathbb{Q}$).
  - **Exact probabilities across all $24$ $\pi \in S_4$:**
    - Every $\pi \in X$ ($12/12$): $p_\pi \in \{\mathbf{\frac{1}{10}}, \mathbf{\frac{3}{10}}\} \implies \max_{\pi \in X} p_\pi = \frac{3}{10} < \frac{1}{3}$!
    - Every $\pi' \in Y$ ($12/12$): $p_{\pi'} \in \{\mathbf{\frac{7}{10}}, \mathbf{\frac{9}{10}}\} \implies \min_{\pi' \in Y} p_{\pi'} = \frac{7}{10} > \frac{2}{3}$!
- Moreover, `verify.py`'s `suite_3_t1_quantum_sanity` only simulated one naive non-interfering 1-query protocol (`3/8` vs `5/8`) and omitted the `BPP-in-MQ^2` check stated in its docstring. (Of course `Lemma 2` itself is 100% unaffected — `Lemma 2` gives $T \ge \frac{3 - 2\sqrt{2}}{12\sqrt{2}}\sqrt{4} \approx 0.020$, which does not rule out $T = 1$ at $N = 4$.)
- **Fix:** Remove the false "`T=1` quantum circuit impossibility on `N=4`" claim from `PROOF.md L104` and `verify.py L293–327`. Replace Suite 3 with an honest exact check of what is actually true — e.g., verify the exact `Lemma 2` single-step drop $|W_0 - W_1| \le 2\sqrt{2N}$ on concrete 1-query states on $N=4$ (and/or verify the exact threshold where `Lemma 2` forces $T \ge 2$, e.g., $N = 2^{14} = 16384$ where $\frac{3\sqrt{2}-4}{24}\sqrt{N} > 1.28 > 1$), and drop the phantom `BPP-in-MQ^2` docstring mention unless actually implemented.

### `B2` — Non-verbatim quotation inside `TARGET.md L25` & `L30–31` (`CHARTER.md` Criterion 1)
- Under *"Primary-Source Statement (Verbatim)"*, `TARGET.md L25` wraps a paraphrase inside quotation marks:
  - Actual `notation.tex L10–13`:
    > "A sequence of matrices $T_1,T_2,\ldots$ is called a poly-computable matrix family if there exists a function $f:\mathbb{N}\times\mathbb{N}\times\mathbb{N}\to \mathbb{R}$ computable in time polynomial in the length of all the arguments such that $\forall i,j,n: f(i,j,n)=\langle j|T_n|i\rangle$."
  - `TARGET.md L25` instead wrote `"A family of matrices $T=\{T_n\}_{n=1}^\infty$, $T_n\in\mathbb{R}^{n\times n}$ is poly-computable iff ... binary length of all arguments ..."` (adding `$T_n \in \mathbb{R}^{n\times n}$` and `"binary"` and dropping `$\forall i,j,n:$`).
- Similarly, `TARGET.md L30–31` paraphrases `class_mq2.tex L17–18` (`For $x\in L$,` -> `if $x\in L$, then`).
- **Fix:** Quote `notation.tex L10–13` and `class_mq2.tex L11–19` verbatim (moving explanatory glosses like `$T_n \in \mathbb{R}^{n \times n}$` and binary-length notes outside the blockquote).

### `B3` — Relativization-model distinction between `cs/0507057` fixed-oracle $\mathrm{FP}^A$ relativization and `cs/0409051` `Def. 5.8` total-Boolean-oracle unitarity
- In `cs/0507057` (`notation.tex`, `class_mq2.tex`, `algorithms.tex`), Tušarová does not impose a universal-oracle unitarity requirement across invalid/non-promise oracles; under standard fixed-oracle relativization (`PROOF.md L10–12`: replace $\mathrm{P}$ by $\mathrm{P}^A$ and require $T^A$ unitary for the oracle $A$ — or equivalently relative to **permutation oracles** $\pi$, where $T_{2^{m+1}}^\pi$ is unitary for every $\pi$), `Theorem 2` is **100% rigorous**.
- **However**, in `arXiv:cs/0409051` (`Def. 5.8`, thesis p. 29 / PDF p. 35), Tušarová writes *"Here the entries of the matrices $T$ may be dependent on a polynomial amount of answers of the oracle $O$, **but stay unitary regardless of the answers**."* For an arbitrary non-bijective Boolean oracle $O \subseteq \{0,1\}^*$, $T_{2^{m+1}}^O$ is **not** unitary (since two columns of $P_g^T$ collide if $g$ is not a bijection). *(Note for `RESULTS.md`: `notes/watch-3-prior-art.md L29` erroneously claimed `PROOF.md` satisfies `Def. 5.8` verbatim; do NOT carry that claim into `RESULTS.md`!)*
- **Fix:** Add an explicit 2-sentence disclosure in `PROOF.md` (§1 / §4) and `TARGET.md` (§Resolution Summary) stating clearly that `Theorem 2` holds under `cs/0507057`'s fixed-oracle $\mathrm{FP}^A$ relativization (and universally across all **permutation oracles** $\pi$), while `cs/0409051` `Def. 5.8`'s stricter *"unitary regardless of arbitrary non-permutation Boolean oracle answers"* variant is not claimed by this gadget.

### Minor Nits (`N1–N2`)
- **`N1` (`PROOF.md L86, L91`):** At `L91`, the log-derivative of $2^{m/2}/(m^k + k)$ is $\frac{\ln 2}{2} - \frac{k m^{k-1}}{m^k + k} > \frac{\ln 2}{2} - \frac{k}{m} > 0$ (strictly greater than, not equal to $\frac{\ln 2}{2} - \frac{k}{m}$). At `L86`, mention standard countable QTM/uniform-circuit gate sets for enumerating `BQP^A`.
- **`N2` (`verify.py L114, L340–341`):** `L114` comment says `r in 1..5` while `L116` runs `range(1, 5)` (`r = 1..4`); at `L340–341`, `ast.Div` has no `.lineno` attribute in Python (check `isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)` and log `node.lineno`, and also inspect `ast.ImportFrom` / `round`).

---

## 3. Verified Core Mathematics & `CHARTER.md` L15 Scope Check

1. **Core Proofs Verified 100% Sound:**
   - **Lemma 1 & Theorem 1 (`PROOF.md L14–33`):** Verified matrix indexing (`notation.tex L2, L13`: $f(i,j,M) = \langle j|T_M|i\rangle$), $T_M$ depending strictly on dimension $M$ (never $x$), non-power-of-$2$ fallback $I_M$, empty-string handling, real $\{0,1\}$ unitarity, forward-only evaluation of $h_m(v)$, exact $T^2|0, y\rangle = |0, h_m^{-1}(y)\rangle$ ($1$-vs-$0$ acceptance), and the unrelativized consequence that $\mathrm{MQ}^2 \subseteq \mathrm{BQP}$ rules out worst-case $\mathrm{BQP}$-hard polytime one-way permutations.
   - **Lemma 2 (`PROOF.md L38–78`):** Verified prefix-free query encoding $q(r, v, j) \in [2r+2, 3r+1]$, $(N/2)$-regularity of $R \subseteq X \times Y$, $W_0 = N/2$, Cauchy–Schwarz overlap identity $1 - (\sqrt{(1-p)(1-q)}+\sqrt{pq})^2 = (\sqrt{q(1-p)}-\sqrt{p(1-q)})^2 \ge 1/9 \implies |W_T| \le \frac{2\sqrt{2}}{3}\frac{N}{2}$, orthogonal query-subspace decomposition, $A_i / B_i$ row/col bounds ($\le N/2, \le 1$, indeed $B_i = 0$ for $i_1 = 0$ and $A_i = 0$ for $i_1 = 1$), $|W_t - W_{t+1}| \le 2\sqrt{2N}$, and exact constant $300^2 \cdot 2 = 180000 > 179776 = 424^2 \implies T > \frac{1}{100} \cdot 2^{m/2}$.
   - **Theorem 2 (`PROOF.md L83–98`):** Verified non-overlapping query windows ($|q(m_k,\cdot)| \ge 2m_k + 2 > T_{k-1}(m_{k-1})$ and $m_{k+1} \ge T_k(m_k) + 1$), $T_k(m_k) < \frac{1}{100} 2^{m_k/2}$ for all $k \ge 1$, and $L^A \in (\mathrm{MQ}^2)^A \setminus \mathrm{BQP}^A$.
2. **`CHARTER.md` L15 & Scope Check:**
   - Directly verified in `cs/0409051.pdf` (`Obs. 5.10`, `Cor. 5.15`, `Thms. 5.34–5.35`) that $\mathrm{BPP} \subseteq \mathrm{MQ}^1 \subseteq \mathrm{MQ}^2 \subseteq \mathrm{AWPP} \subseteq \mathrm{PSPACE}$ alongside $\mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{AWPP}$. Thus an unconditional unrelativized separation $\mathrm{MQ}^2 \neq \mathrm{BQP}$ would separate $\mathrm{BPP}$ from $\mathrm{PSPACE}$.
   - Proving an unconditional relativized exponential separation $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$ (ruling out any relativizing proof of $\mathrm{MQ}^2 \subseteq \mathrm{BQP}$) together with the unrelativized OWP obstruction (`Theorem 1`) genuinely and honestly addresses Tušarová's *"its relation to BQP is unknown"* — **provided** `B1–B3` are patched and `RESULTS.md` clearly frames it as a **relativized separation (fixed-oracle / permutation-oracle model) + unrelativized OWP obstruction**, explicitly leaving unrelativized $\mathrm{MQ}^2$ vs $\mathrm{BQP}$, reverse $\mathrm{BQP}^B \not\subseteq (\mathrm{MQ}^2)^B$, and `cs/0409051` `Def. 5.8` total-Boolean-oracle unitarity open.
3. **Direct Execution Receipts (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `0` `__pycache__`):**
   - `verify.py` (`366`L): `exit 0`, `0.38s` real, `24,297,472` B (`~23.2 MiB`) max RSS, external AST `bad=[]` (pending `B1` Suite 3 replacement + `N2` `ast.BinOp` check).
   - Independent exact-$\mathbb{Q}$ $N=4$ 1-Boolean-query quantum circuit verifier (`exit 0`): confirmed `max_X = 3/10 < 1/3` and `min_Y = 7/10 > 2/3` across all `24/24` permutations in $S_4$.

---

## 4. Pass-2 Verification (`#2780`) — **PASS**

- **All Pass-1 Blockers (`B1–B3`) & Nits (`N1–N2`) CLEARED:**
  - **`B1` CLEARED:** False `N=4` `T=1` quantum circuit impossibility claim removed from `PROOF.md` and `verify.py`; `verify.py` `Suite 3` (`L293–357`) honestly verifies exact `Lemma 2` single-step drops `|W_0 - W_1|^2 <= 32` across `3` weight profiles on `S_4`, the exact `m=14` (`N=2^{14}`) `T >= 2` threshold (`384^2 \cdot 2 = 294912 > 287296 = 536^2`), and an explicit scaled-integer 2-block `BPP \subseteq MQ^2` unitary sanity check (`T_8^T T_8 = 4 I_8`, acceptance `12/16 = 3/4 >= 2/3`).
  - **`B2` CLEARED:** `TARGET.md L25` and `L29–31` now quote `notation.tex L10–13` and `class_mq2.tex L11–19` 100% verbatim, with explanatory glosses moved outside blockquotes.
  - **`B3` CLEARED:** Both `TARGET.md L47` and `PROOF.md L12, L104` explicitly distinguish `cs/0507057`'s fixed-oracle $\mathrm{FP}^A$ / permutation-oracle relativization (where `Theorem 2` holds unconditionally) from `cs/0409051` `Def. 5.8`'s stricter arbitrary non-bijective Boolean-oracle unitarity (explicitly not claimed).
  - **`N1–N2` CLEARED:** `PROOF.md L87, L92` fix the universal finite gate-set enumeration and strict log-derivative inequality $\frac{\ln 2}{2} - \frac{k m^{k-1}}{m^k + k} > \frac{\ln 2}{2} - \frac{k}{m} > 0$; `verify.py L114, L369–380` fix `r in 1..4` and `isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)` / `round` / `ast.ImportFrom`.
- **Direct Post-Final-Edit Execution (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `0` `__pycache__`):**
  - `verify.py` (`397` lines): `exit 0`, `0.21s` real, `24,969,216` B (`~23.8 MiB`) max RSS, Suites `0–3` + `AST_AUDIT_CLEAN` `ALL VERIFICATION SUITES PASS: TUSAROVA_CS0507057_MQ2_VS_BQP_PASS (96 ms)`; external AST audit `bad=[]`.
- **Tiny Non-Blocking Prose Nit (`N3`):** `PROOF.md L105` parenthetically mentions `"verification of the 1-Boolean-query 3/10-error circuit on S_4"` as part of `verify.py`, whereas `verify.py` Suite 3 actually verifies `3` weight profiles for `|W_0 - W_1|^2 <= 32`, `m = 14` `T >= 2`, and `BPP \subseteq MQ^2` (the `3/10`-error circuit itself is verified in §2 of this audit receipt, not inside `verify.py`). Trimming those words in `PROOF.md L105` is optional polish; do not state in `RESULTS.md` that `verify.py` checks the `3/10` circuit.
- **Final Verdict:** **PASS (`0` blocking defects; `1` tiny non-blocking prose nit `N3` at `PROOF.md L105` — ready for promotion!).**
- **`RESULTS.md` Disclosures:** Label `written proof, internally audited` (not externally peer-reviewed); frame honestly as a **relativized exponential separation** $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$ (under `cs/0507057`'s fixed-oracle $\mathrm{FP}^A$ / permutation-oracle relativization) + **unrelativized OWP obstruction** (`Theorem 1`: $\mathrm{MQ}^2 \subseteq \mathrm{BQP}$ rules out worst-case $\mathrm{BQP}$-hard polytime one-way permutations), explicitly leaving unrelativized $\mathrm{MQ}^2$ vs $\mathrm{BQP}$ (blocked by $\mathrm{BPP} \subseteq \mathrm{MQ}^2, \mathrm{BQP} \subseteq \mathrm{AWPP} \subseteq \mathrm{PSPACE}$), reverse $\mathrm{BQP}^B \not\subseteq (\mathrm{MQ}^2)^B$, and `cs/0409051` `Def. 5.8` arbitrary non-bijective Boolean-oracle unitarity open (do **not** repeat `watch-3-prior-art.md L29`'s claim of satisfying `Def. 5.8` verbatim); retain Springer *UC 2005* LNCS paywall (`doi:10.1007/11560319_19`), DBLP Anubis, S2/OpenAlex `429`, and Charles Univ. Czech thesis access disclosures per `notes/watch-3-prior-art.md` and `notes/novelty-gate2-watch-6.md`.
