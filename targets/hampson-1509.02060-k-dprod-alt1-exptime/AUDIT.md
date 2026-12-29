# Independent R1 Audit Report: `hampson-1509.02060-k-dprod-alt1-exptime`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `4` minor non-blocking nits `N1`–`N4`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/hampson-1509.02060-k-dprod-alt1-exptime/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/hampson-1509.02060-k-dprod-alt1-exptime/TARGET.md` | 46 | 6,386 | `a77db544280527372740ff321a6bacf310608a5e6c806e41bcef557f007352f1` |
| Proof | `targets/hampson-1509.02060-k-dprod-alt1-exptime/PROOF.md` | 165 | 24,015 | `f198d203b52a40eb90ab52fd260ca1e42912e0f3d680ffa41f165f29eed8a2da` |
| Verifier | `targets/hampson-1509.02060-k-dprod-alt1-exptime/verify.py` | 932 | 32,775 | `f19d09bd4c6400bae6e5a9c4757896ff2a4b77ac82f7a0a26489bdf49702517b` |
| Primary source (`v1`) | `tools/.arxiv_cache/eprint/1509.02060.src` (`diagundec_a.tex`, 2,365 lines) | 2,365 | 26,202 | `de3ecca8eeb4b74b9d1e5506fc58ca7625a36fd6782f41421b5b774406bdaa9b` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against `diagundec_a.tex` decompressed from `tools/.arxiv_cache/eprint/1509.02060.src` (`arXiv:1509.02060v1`, 2,365 lines):

- **Syntax & $\delta$-product semantics (`L472–575`):** Base grammar $\phi ::= p \mid \delta \mid \neg \phi \mid \phi \land \psi \mid \Box_h \phi \mid \Box_v \phi$; $\mathfrak{F}_h \times^\delta \mathfrak{F}_v = \langle W_h \times W_v, \overline{R}_h, \overline{R}_v, \mathrm{id} \rangle$ with $\mathrm{id} = \{\langle x, x \rangle : x \in W_h \cap W_v\}$ and $L_h \times^\delta L_v = \mathrm{Log}(\mathrm{Fr}\, L_h \times^\delta \mathrm{Fr}\, L_v)$. **Exact match.**
- **$\mathbf{Alt}(1)$ & $\mathbf{DAlt}(1)$ (`L392, L1979, L2047–2053`):** $\mathbf{Alt}(1)$ = frames where every point has at most $1$ successor; $\mathbf{DAlt}(1)$ = serial version (every point has exactly $1$ successor). **Exact match.**
- **Section 8 Open Problem 3 (`L2088–2091`):**
  > *"It can be proved using 2D type-structures called quasimodels that the diagonal-free product logic $\mathbf{K} \times \mathbf{Alt}(1)$ is decidable in $\mathrm{ExpTime}$ [gkwz03, Thm.6.6]. Is $\mathbf{K} \times^\delta \mathbf{Alt}(1)$ also decidable in $\mathrm{ExpTime}$?"*
  **Exact verbatim match.**
- **Strict L15 completeness & non-claims:** Fully proves deterministic $\mathrm{EXPTIME}$ ($2^{O(|\varphi|^3)}$) decidability of both $\mathbf{K} \times^\delta \mathbf{Alt}(1)$ and $\mathbf{K} \times^\delta \mathbf{DAlt}(1)$ (plus finite-frame and unrooted equal-domain $W_h = W_v$ validity), and accurately disclaims Open Problems 1, 2, 4 and $\mathrm{EXPTIME}$-hardness.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Vertical skeletons & slice closures (`Section 2`, `L17–49`):**
  - Skeleton types (`lasso`, `dead`, `trunc` at $\ell = d$) and subformula slices $\mathrm{sub}_j(\mathcal{S})$ satisfy all 6 closure properties (verified explicitly including $d = 0$, $\mathrm{vd}(\Box_h \chi) = \mathrm{vd}(\chi)$, $\mathrm{vd}(\delta) = 0 \implies \delta \in \mathrm{sub}_j(\mathcal{S})$ for all $j$ whenever $\delta \in \mathrm{sub}(\varphi)$, and $\Box_v \chi \notin \mathrm{sub}_d(\mathcal{S})$ for `trunc`).
  - Local coherence `(C1)`–`(C2)`, $i$-diagonal vs off-diagonal tagging, and horizontal compatibility $\tau \Rightarrow \tau'$ are well-defined (even for $\delta$-free formulas where $\mathcal{T}_i(\mathcal{S}) = \mathcal{T}_{\mathrm{off}}(\mathcal{S})$, because Soundness allocates fresh disjoint worlds $\{y_i\}$ and $\{w_\tau\}$). **Sound.**
- **Soundness & Truth Lemma (`Section 4`, `L73–106`):**
  - Reconstructed finite frame $\mathfrak{F}^*_h \times^\delta \mathfrak{F}^*_v$ has $W^*_h = W^*_v = \{y_0, \dots, y_\ell\} \cup \{w_\tau : \tau \in T^*\}$ nonempty (size $\le |\varphi| + 1 + 2^{(|\varphi|+1)|\varphi|}$), $R^*_h \subseteq W_{\mathrm{act}} \times W_{\mathrm{act}}$ (so inactive $y_i$ for $i \in V \setminus I$ are unreachable from $W_{\mathrm{act}}$), and exact $\mathbf{Alt}(1)$ / $\mathbf{DAlt}(1)$ vertical out-degree (adding self-loops $\langle y_d, y_d \rangle$ on `trunc` and $\langle w_\tau, w_\tau \rangle$ for `serial = true` never interferes with the Truth Lemma because $\Box_v \chi \notin \mathrm{sub}_d(\mathcal{S})$ and the Truth Lemma quantifies over $j \in V$).
  - Every inductive case of the Truth Lemma ($p$, $\delta$, $\neg$, $\land$, $\Box_v$ for both $\mathrm{succ}(j) \ne \bot$ and `dead` $\mathrm{succ}(j) = \bot$, and $\Box_h$ using `(A1)` on $y_i$ and Step 3 fixpoint on $w_\tau$) is completely rigorous, yielding $\mathfrak{M}^*, \langle u_0, y_0 \rangle \not\models \varphi$ via `(A2)`. **100% airtight.**
- **Completeness (`L108–138`):**
  - Given $\mathfrak{M}, \langle r_h, r_v \rangle \not\models \varphi$ on an arbitrary $\delta$-product $\mathfrak{F}_h \times^\delta \mathfrak{F}_v$ (even infinite or with $W_h \ne W_v$ or $W_h \cap W_v = \emptyset$), tracing the unique $R_v$-chain from $r_v$ up to depth $d$ yields pairwise distinct $y_0, \dots, y_\ell \in W_v$ and a valid skeleton $\mathcal{S}$ (`trunc` at $k = d$, `dead` if no successor at $k < d$, `lasso` if revisiting $\{y_0, \dots, y_k\}$ at $k < d$).
  - Extracting $I = \{i \in V : y_i \in W_h\}$ and $\tau_x(j) = \{\psi \in \mathrm{sub}_j(\mathcal{S}) : \mathfrak{M}, \langle x, y_j \rangle \models \psi\}$ satisfies `(C1)`, `(C2)`, exact $\delta$-tagging (by pairwise distinctness of $y_0, \dots, y_\ell$), and horizontal compatibility $x R_h x' \implies \tau_x \Rightarrow \tau_{x'}$.
  - Induction on elimination rounds $T_0 \supseteq T_1 \supseteq \dots \supseteq T^*$ cleanly proves $T_{\mathrm{real}} \subseteq T^*$, whence `(A1)` and `(A2)` hold and the algorithm outputs `NON-VALID`. **100% airtight.**
- **Deterministic $\mathrm{EXPTIME}$ bound (`L140–150`):**
  - Number of skeletons $\le \frac{(d+1)(d+4)}{2} + 1 \le (n+1)(n+4)$ (verified exact for all $0 \le d \le n$).
  - Column types $\le 2^{(n+1)n}$; pairs $(I, (\tau_i)_{i \in I}) \le \sum_{I \subseteq V} (2^{(n+1)n})^{|I|} \le 2^{n+1} \cdot 2^{(n+1)^2 n}$; Step 3 elimination takes $\le (|T_0|+1) \cdot |T_0| \cdot (n+1)n \cdot (n+1+|T_0|) \cdot O(n^2) = O(n^4 \cdot 2^{3(n+1)n})$; grand total $2^{O(n^3)} \subseteq \mathrm{EXPTIME}$ (both in base grammar and extended syntax with $\lor, \Diamond_h, \Diamond_v$). See minor nit `N1` on `(A1)` polynomial factor. **100% airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/hampson-1509.02060-k-dprod-alt1-exptime/verify.py`: exit `0`, empty stderr, `ALL SUITES PASS` (`AST_BAD: []`; `12` diagnostic formulas + `Alt(2)` separation; `67` formulas $\times 2$ serial flags = `41` valid + `93` non-valid matched against brute force & verified reconstructed countermodels; `132` random completeness extractions covering `dead`, `lasso`, `trunc`, `123` unequal-domain $W_h \ne W_v$, and `45` with $r_h \notin W_v$).
   - AST inspection: `7,106` AST nodes, `imports=['ast', 'itertools', 'os', 'random']` (stdlib-only), `0` floats/complex, `0` `ast.Div`, `0` `ast.FloorDiv`, `0` `ast.Pow`, `0` `ast.Mod`, `28` `assert` statements, `trailing_nl=True`.

2. **Independent clean-room verification:**
   - Cross-checked `verify.py`'s optimized backward-DFS `build_column_types` against a naive exhaustive $2^{\sum |\mathrm{sub}_j|}$ brute-force `(C1)+(C2)+delta` filter across `8` representative formulas (including `d = 0, 1, 2`, $\delta$-free, and mixed $\Box_h / \Box_v$) and every skeleton: **100% exact set equality**.
   - Verified additional corner cases: 3-cycle vertical lasso formula, vertical $\mathbf{Alt}(1)$-determinism of $\delta$ ($\neg(\delta \land \Diamond_v \delta \land \Diamond_v \neg \delta)$ valid in $\mathbf{Alt}(1)$ and $\mathbf{DAlt}(1)$, falsifiable in $\mathbf{Alt}(2)$), depth-2 $\mathbf{DAlt}(1)$ vs $\mathbf{Alt}(1)$ separation, and completely disjoint domains $W_h \cap W_v = \emptyset$ completeness extraction: **100% PASS**.

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`4`):**
  - **`N1` (`PROOF.md:L145` polynomial factor for `(A1)`):** Claims conditions `(A1)`–`(A2)` take time $O(n^4 \cdot 2^{(n+1)n})$, whereas without precomputing compatibility, checking `(A1)` loops over $|I| \le n+1$ diagonal indices, $(n+1)n$ pairs $(j, \Box_h \chi)$, and $O(2^{(n+1)n})$ witnesses with $O(n^2)$ compatibility checks, giving $O(n^5 \cdot 2^{(n+1)n})$ (or $O(n^3 \cdot 2^{(n+1)n})$ with precomputed compatibility). Completely dominated by Step 3's $O(n^4 \cdot 2^{3(n+1)n})$, leaving $2^{O(n^3)} \subseteq \mathrm{EXPTIME}$ unaffected.
  - **`N2` (`PROOF.md:L70` & `TARGET.md:L25` equal-domain phrasing):** The constructed finite equal-domain countermodel ($W^*_h = W^*_v$) is **unrooted**, so the remark applies to the unrooted equal-domain convention $W_h = W_v$, not Hampson–Kikot–Kurucz's *rooted* equal-domain variant $\mathbf{K} \times^\square \mathbf{Alt}(1)$ (`diagundec_a.tex:L576`). Open Problem 3 explicitly asks about $\mathbf{K} \times^\delta \mathbf{Alt}(1)$.
  - **`N3` (`TARGET.md:L14` metadata filename):** Refers to the primary source file as `main.tex`, whereas the decompressed file inside `tools/.arxiv_cache/eprint/1509.02060.src` is named `diagundec_a.tex` (`2,365` lines). All quoted line numbers match `diagundec_a.tex` verbatim.
  - **`N4` (`verify.py:L141–176, L259–260, L349` minor dead code):** Unused helper `enumerate_local_slice_types`, no-op `if ...: pass` branch at `L259–260`, and unused local variable `all_diag_bits` at `L349`. Harmless.

---

## 5. Gate 3 / Downstream Caveats

- Primary source audited is `arXiv:1509.02060v1` (`2015-09-07`); the published VoR (*Studia Logica* **104**(3):455–486, June 2016, `doi:10.1007/s11225-015-9647-7`) was paywalled/unread in Gate 1 and `OpenAlex` returned HTTP `429` in Gate 1.
- Gate 3 should check the *Studia Logica* 2016 VoR (to confirm Open Problem 3 remained open there) and sweep post-2016 modal product / diagonal / quasimodel literature (Hampson, Kikot, Kurucz, Wolter, Zakharyaschev, Shapirovsky, Shehtman, Göller, and `OA` citers up to December 2026) to confirm $\mathbf{K} \times^\delta \mathbf{Alt}(1) \in \mathrm{EXPTIME}$ has not already been published.
