# Blind Pro Gate 3 Adversarial Audit (`attack-2`): `targets/forbes-1606.05050-ips-matrix-identities/`

- **Auditor:** `@attack-2` (strictly blind — `notes/check-check-2.md`, `notes/check-check-3.md`, `notes/indep_check_check-2.py`, and `notes/indep_check_check-3.py` were **not** read)
- **Date:** `2026-12-04`
- **Primary Sources Inspected Verbatim:**
  - `arXiv:1606.05050v1` (`tools/.arxiv_cache/eprint/1606.05050/lbs-ips.tex`, §7 `Discussion` Item 4 `L2385`, `Def. \ref{def:orig-IPS}` `L360–367`, `Def. \ref{def:sparse}` `L406–408`, `Def. \ref{def:roABP}` `L439–458`, `§3.2` `L667–745`).
  - Published open-access *Theory of Computing* **17**(10):1–88 (2021) VoR (`/tmp/v017a010.pdf`, Streams `77–79`, **Section 8, Item 4, pp. 69–70**): verified verbatim that the published VoR retains `$XY - I_n, YX - 2 \cdot I_n$` unmodified.
- **Verdict:** **`BLOCK` (`4` concrete, easily fixable mathematical/precision defects `B1–B4`; core `NO` settlement, `Theorem 1` identity, `Theorem 2` trace identity, and `Theorem 3(1)` split-shift separation are 100% sound)**

---

## 1. Executive Assessment

The core mathematical settlement — **NO**, computing $\det_n$ is **not** intrinsic to `IPS` refutations of the literal system $\mathcal{F}_n = \{XY - I_n, YX - 2I_n\}$ posed in FSTW `arXiv:1606.05050v1` §7 Item 4 / *ToC 2021* §8 Item 4 (pp. 69–70) — is **completely sound** and genuinely novel per `notes/watch-4-prior-art.md` and `notes/novelty-gate2-watch-6.md`:
- **`Theorem 1` identity (`L33, L40–49`):** $C_n(X, Y, Z, W) = (X(YZ - WY) - Z)_{1,1}$ is a valid $\mathrm{ncIPS}_{\mathrm{LIN}}$ refutation of $\mathcal{F}_n$ over **every** unital ring $R$ (commutative or noncommutative, every characteristic including $\mathbb{Z}$ and $\mathbb{F}_2$), with $2n^2 + 1$ expanded monomials, $4n^2 + n$ binary arithmetic operations in factored form, total degree $3$ in $(X, Y, Z, W)$, and Nullstellensatz degree $4$ in $(X, Y)$.
- **`Theorem 2` trace identity (`L61–67`):** $C_{\mathrm{tr}}(Z, W) = \frac{1}{n}(\sum_i Z_{ii} - \sum_i W_{ii})$ is a valid linear $\mathrm{IPS}_{\mathrm{LIN}}$ refutation of size $2n + 1$ and Nullstellensatz degree $2$ whenever $n \cdot 1_R$ is a unit in a commutative ring $R$.
- **`Theorem 3(1)` split-shift obstruction (`L77–84`):** For every $n \ge 2$ and every field $\mathbb{F}$, the explicit $V = \mathbb{F}[t] \cong V \oplus V$ block operator $(X, Y) \in M_n(\mathrm{End}_\mathbb{F}(V))$ satisfies $XY = I_n$ and $YX = I_n - E_{11}$ identically, blocking general $\mathrm{ncIPS}$ refutations of both $\mathcal{G}_n = \{XY - I_n, YX - (I_n - E_{11})\}$ and the partial Inversion Principle $\mathcal{I}_n = \{XY - I_n, (YX)_{11} = 0\}$; while at $n = 1$, $xwy - (1 + xy)z \equiv 1$ refutes $\mathcal{G}_1$ in degree-$3$ $\mathrm{ncIPS}_{\mathrm{LIN}}$ over $\mathbb{Z}\langle x, y\rangle$.

However, **4 concrete mathematical/precision defects (`B1–B4`)** must be fixed before Gate 3 clearance:

---

## 2. Blocking Defects (`B1–B4`)

### `B1` — Factored formula `L52` is depth-4 ($\Sigma\Pi\Sigma\Pi$), **not** depth-3 ($\Sigma\Pi\Sigma$) (`PROOF.md L11, L36, L52–53`; `TARGET.md L35`; `verify.py L16, L182, L271`)
- `PROOF.md L36, L52–53` claims that the factored formula
  $$C_n(X, Y, Z, W) = \sum_{k=1}^n x_{1k} \left( \sum_{\ell=1}^n y_{k\ell} Z_{\ell 1} - \sum_{\ell=1}^n W_{k\ell} y_{\ell 1} \right) - Z_{11}$$
  is a **depth-3 ($\Sigma\Pi\Sigma$)** formula (and `verify.py` names its builder `build_depth3_circuit_cn`).
- **Actual alternating $\Sigma/\Pi$ depth:** Leaf $\to \Pi$ ($y_{k\ell} Z_{\ell 1}, W_{k\ell} y_{\ell 1}$) $\to \Sigma$ (inner sum over $\ell$) $\to \Pi$ (outer multiplication by $x_{1k}$) $\to \Sigma$ (outer sum over $k$ minus $Z_{11}$) is **depth 4 ($\Sigma\Pi\Sigma\Pi$, product-depth 2)** — verified mechanically on `verify.py`'s `build_depth3_circuit_cn(n)` (`alt_depth = (4, 'add')` for $n=1,2,3$). A $\Sigma\Pi\Sigma$ circuit is a sum of products of *linear* forms, whereas the inner sum here has degree $2$.
- **Clean fix:** Label the factored formula (`L52`, $4n^2+n$ binary arithmetic ops, $7n^2+3n+3$ formula nodes) as **depth-4 ($\Sigma\Pi\Sigma\Pi$, product-depth 2)**, and explicitly note that the expanded sum-of-monomials form (`L33`, $2n^2 + 1$ monomials of degree $\le 3$) is **depth-2 ($\Sigma\Pi$)** (sparse, hence *a fortiori* also in $\Sigma\Pi\Sigma$ of size $O(n^2)$!). Update `TARGET.md L35` and `verify.py` labels accordingly.

### `B2` — Unproved and order-dependent `roABP` width ($\le 2n + 1$), `roABP` size ($O(n^3)$), and Hankel rank ($n^2 + n$) in `Theorem 1(2)` (`PROOF.md L36, L39–55`)
`PROOF.md L36` states inside `Theorem 1(2)`:
> *"a read-once oblivious ABP (`roABP`) of linear width $\le 2n + 1 = O(n)$ (and size $O(n^3)$) in $(X, W, Y, Z)$ variable order (whereas block order $(X,Y) \mid (Z,W)$ has Hankel rank $n^2 + n = \Theta(n^2)$)"*

Three concrete issues:
1. **False without specifying the intra-block variable order of $Y$:** Under `(X, W, Y_rowmajor, Z)` (reading $Y$ row-by-row), the cut right after row $1$ of $Y$ separates $C_n$ into $n$ terms on $Z_{\ell 1}$, $n-1$ terms on $\sum_\ell y_{k\ell} Z_{\ell 1}$ ($k \ge 2$), $1$ constant term ($1$), and $n-1$ terms on $y_{\ell 1}$ ($\ell \ge 2$) — exact coefficient-matrix rank **$3n - 1 > 2n + 1$ for all $n \ge 3$**! Verified by exact rational Gaussian elimination over $\mathbb{Q}$:
   - `n=1`: `width(X,W,Y_col,Z) = 3`, `width(X,W,Y_row,Z) = 3`, `Hankel(X,Y|Z,W) = 2`
   - `n=2`: `width(X,W,Y_col,Z) = 5`, `width(X,W,Y_row,Z) = 5`, `Hankel(X,Y|Z,W) = 6`
   - `n=3`: `width(X,W,Y_col,Z) = 7 (= 2n+1)`, **`width(X,W,Y_row,Z) = 8 (= 3n-1 > 2n+1)`**, `Hankel(X,Y|Z,W) = 12 (= n^2+n)`
   - `n=4`: `width(X,W,Y_col,Z) = 9 (= 2n+1)`, **`width(X,W,Y_row,Z) = 11 (= 3n-1 > 2n+1)`**, `Hankel(X,Y|Z,W) = 20 (= n^2+n)`
   Width $\le 2n + 1$ holds specifically when **$Y$ is ordered column-major** (reading column $1$ of $Y$, $y_{11}, \dots, y_{n1}$, before columns $2, \dots, n$).
2. **Completely unproved in `PROOF.md L39–55`:** The proof of `Theorem 1` never justifies either the `roABP` width $\le 2n + 1$ or the Hankel rank $n^2 + n$ (nor does `verify.py` check them).
3. **`roABP` size convention ambiguity (`O(n^3)` vs FSTW `Def. \ref{def:roABP}`):** On $N = 2n^2 + 2n$ active variables (or $4n^2$ variables), a width-$(2n+1)$ roABP has $O(n^3)$ **vertices**, whereas FSTW's `Def. \ref{def:roABP}` (`lbs-ips.tex L446`) defines roABP size as $N \cdot r \cdot d \cdot D = \Theta(n^5)$.
- **Clean fix:** Specify `(X, W, Y_{\mathrm{col}}, Z)` (with column $1$ of $Y$ read first), clarify size convention ($O(n^3)$ vertices / $O(n^5)$ under FSTW's `Def. \ref{def:roABP}` product measure $N \cdot r \cdot d \cdot D$), and add a concise ~6-line proof in `Theorem 1` proving:
  - every cut in `(X, W, Y_{\mathrm{col}}, Z)` has coefficient dimension $\le 2n + 1$ (inside $W$: $n$ terms $x_{1k}(\dots) + n$ terms $(\dots)y_{\ell 1} + 1$ term $Z_{11}$; inside col $1$ of $Y$ after $s$ entries: $1$ term $Z_{11} + n$ terms $x_{1k}(\dots) + 1$ term $(\dots)\cdot 1 + (n-s)$ terms $(\dots)y_{\ell 1} \le 2n+1$; after col $1$ of $Y$ at col $c$: $c$ terms $(\dots)Z_{\ell 1} + n$ terms $x_{1k}(\dots) + 1$ term $(\dots)\cdot 1 \le 2n+1$), so Nisan's characterization (`lbs-ips.tex Lemma \ref{res:roABP-width_eq_dim-coeffs}`) yields exact roABP width $2n + 1$;
  - across $(X, Y) \mid (Z, W)$, the $n^2 + n$ coefficients $f_\ell = \sum_k x_{1k} y_{k\ell} - \delta_{\ell 1}$ ($\ell \in [n]$) and $g_{k\ell} = -x_{1k} y_{\ell 1}$ ($k,\ell \in [n]$) are linearly independent (distinct $y_{k\ell}$ for $\ell \ge 2$, distinct monomials $x_{1k} y_{\ell 1}$ for $g_{k\ell}$, and unique constant term $-1$ in $f_1$), giving exact Hankel rank $n^2 + n$.

### `B3` — False ring-level claim in `Theorem 3(2)` (`PROOF.md L85–87`; `TARGET.md L37`): counterexample $R = \mathbb{Z}, M = 3I_n$ (and $M = 2I_n$ fails via `L86` over $\mathbb{Z}$ and $\mathbb{F}_2$)
- `PROOF.md L85–87` asserts:
  > *"Conversely, for **any** constant matrix $M \in M_n(R)$, ... $Y Z X - Y X W - W(M - I_n) \equiv M^2 - M$ ($Z = XY - I_n, W = YX - M$). Thus whenever $M$ is **not idempotent** ($M^2 \ne M$, such as $M = 2I_n$ in $\mathcal{F}_n$ or $M = I_n + E_{12}$ ...), $\{XY - I_n, YX - M\}$ collapses in degree-$4$, $O(n^2)$-size $\mathrm{ncIPS}_{\mathrm{LIN}}$..."*
- **Two concrete errors:**
  1. **Counterexample over $R = \mathbb{Z}$:** Take $M = 3I_n \in M_n(\mathbb{Z})$. Then $M^2 - M = 6I_n \ne 0$ ($M$ is **not idempotent**), yet $\{XY - I_n, YX - 3I_n\}$ has **no** $\mathrm{ncIPS}_{\mathrm{LIN}}$ (or even commutative IPS) refutation over $\mathbb{Z}$, because reducing mod $2$ maps $3I_n \mapsto I_n \in M_n(\mathbb{F}_2)$, which is satisfied by $X = Y = I_n$!
  2. **Failure of the $M^2 - M$ identity on $M = 2I_n$ over $\mathbb{Z}$ and $\mathbb{F}_2$:** For $M = 2I_n$, `L86` yields $M^2 - M = 2I_n$: over $\mathbb{Z}$, $2$ is **not** a unit so `L86` cannot be normalized to $1$; over $\mathbb{F}_2$, $2I_n = 0$ **is** idempotent ($M^2 - M = 0$!), so `L86` yields $0 = 0$ (whereas Theorem 1's identity $X(YZ - WY) - Z = I_n$ works over every ring $R$ because $c - 1 = 2 - 1 = 1_R$ is always a unit!).
- **Clean fix:** State the `M^2 - M` collapse precisely: over any **field $\mathbb{F}$**, every non-idempotent $M \in M_n(\mathbb{F})$ ($M^2 \ne M$) has a nonzero (hence invertible) entry $c = (M^2 - M)_{ij} \in \mathbb{F}^\times$, yielding the degree-$4$, $O(n^2)$-size $\mathrm{ncIPS}_{\mathrm{LIN}}$ refutation $c^{-1}(YZX - YXW - W(M - I_n))_{ij} \equiv 1$; over a general unital ring $R$, the same identity yields a refutation whenever $M^2 - M$ has a unit entry in $R$ (or more generally whenever the entries of $M^2 - M$ generate the unit ideal $R$, e.g. $M = I_n + E_{12}$ has $(M^2 - M)_{12} = 1_R$ over every $R$; whereas for $M = 2I_n$, `L86` requires $2 \in R^\times$, while Theorem 1's $C_n$ works over every $R$ including $\mathbb{Z}$ and $\mathbb{F}_2$). Update `TARGET.md L37` to match.

### `B4` — Literally false degree equation in `Theorem 1(3)` (`PROOF.md L37`)
- `PROOF.md L37` writes:
  > *"for all $n \ge 5$, $\deg(C_n(X,Y,XY-I_n,YX-2I_n)) = 4 < n = \deg(\det_n)$"*
- As a polynomial, $C_n(X, Y, XY - I_n, YX - 2I_n) \equiv 1$ has degree **$0$**, not $4$!
- **Clean fix:** Replace `$\deg(C_n(X,Y,XY-I_n,YX-2I_n)) = 4$` with *"the substituted Nullstellensatz degree of $C_n$ (maximum degree of the uncancelled summands upon substituting $Z \leftarrow XY - I_n, W \leftarrow YX - 2I_n$) is $4 < n = \deg(\det_n)$"*.

---

## 3. Non-Blocking Nits (Recommended in the Same Pass)

- **`N1` (`PROOF.md L12, L63`):** `Theorem 2` calls $C_{\mathrm{tr}}(Z, W) = \frac{1}{n}(\sum_i Z_{ii} - \sum_i W_{ii})$ `depth-1 (\Sigma\Pi)`. A single linear combination gate is **depth-1 ($\Sigma$)** (trivially $\subseteq \Sigma\Pi$, which is depth 2).
- **`N2` (`notes/lit-check.md L3, L22`; `PROOF.md L73, L89`):** `notes/lit-check.md L3, L22` still cite *ToC 2021* VoR as `Section 7, Item 4` instead of **`Section 8, Item 4 (pp. 69–70)`** (verified directly in `/tmp/v017a010.pdf` Streams `78–79`); `PROOF.md L73, L89` may also cite `§7 / ToC §8 Item 4`.
- **`N3` (`verify.py`):** Rename `build_depth3_circuit_cn` to reflect depth-4 ($\Sigma\Pi\Sigma\Pi$) and optionally add exact verification of the depth-2 $\Sigma\Pi$ expanded monomial count ($2n^2 + 1$), the `(X, W, Y_{\mathrm{col}}, Z)` roABP width $= 2n + 1$, and the `(X, Y) | (Z, W)` Hankel rank $= n^2 + n$ for $n = 1..4$.

---

## 4. Verification Script Execution & AST Audit

Command run:
```bash
OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/forbes-1606.05050-ips-matrix-identities/verify.py
```
Raw observed results:
- **Exit code:** `0` (`PASS`)
- **Timing & RAM (`/usr/bin/time -l`):** `3.87s` real (`1.24s` user, `0.08s` sys), `20,168,704` B (`~19.2 MiB`) max RSS, `10,061,056` B peak footprint.
- **AST Audit:** `{'lines': 430, 'floats': [], 'divs': [], 'float_calls': [], 'rands': []}` (`0` floats, `0` `/` or `//` divisions, `0` `random` imports).
- **Hygiene:** `0` `__pycache__` directories.

---

## 5. Action Checklist to Clear `BLOCK`

1. **`B1` (`PROOF.md L11, L36, L52–53`; `TARGET.md L35`; `verify.py`):** Correct factored formula `L52` from `depth-3 (\Sigma\Pi\Sigma)` to `depth-4 (\Sigma\Pi\Sigma\Pi, product-depth 2)` and note the expanded form `L33` is `depth-2 (\Sigma\Pi)` of sparsity $2n^2 + 1$.
2. **`B2` (`PROOF.md L36, L39–55`):** Specify column-major order on $Y$ (`(X, W, Y_{\mathrm{col}}, Z)`), state the roABP size convention ($O(n^3)$ vertices / $O(n^5)$ under FSTW `Def. \ref{def:roABP}`), and include the short self-contained proof of both the width bound $\le 2n + 1$ and the $(X, Y) \mid (Z, W)$ Hankel rank $= n^2 + n$.
3. **`B3` (`PROOF.md L85–87`; `TARGET.md L37`):** Restrict the `M^2 - M` collapse to fields $\mathbb{F}$ (or unital rings $R$ where $M^2 - M$ has a unit entry / entries generating $R$), and clarify that `L86` needs $2 \in R^\times$ for $M = 2I_n$ (whereas Theorem 1's $C_n$ works over every $R$ including $\mathbb{Z}$ and $\mathbb{F}_2$).
4. **`B4` (`PROOF.md L37`):** Fix `$\deg(C_n(X,Y,XY-I_n,YX-2I_n)) = 4$` (which is literally $\deg(1) = 0$) to refer to the Nullstellensatz degree / uncancelled substituted degree $4$.
5. *(Recommended polish `N1–N3`)*: `depth-1 (\Sigma)` in Theorem 2, `Section 8, Item 4` in `notes/lit-check.md`, and optional `roABP`/Hankel exact checks in `verify.py`.

---

## 6. Pass-2 Final Audit (`2026-12-04`, `#2660`)

- **Auditor:** `@attack-2` (strictly blind — `notes/check-check-2.md`, `notes/check-check-3.md`, `notes/indep_check_check-2.py`, and `notes/indep_check_check-3.py` remain unread)
- **Final Verdict:** **`PASS` (`0` blocking defects; `B1–B4` and `N1–N3` all CLEARED; `1` tiny non-blocking lemma-number nit `N_L55`)**

### 6.1 Verification of All Pass-1 Fixes
- **`B1` & `N1` (`PROOF.md L11–12, L36–37, L52–53, L63, L71`; `TARGET.md L35–36`; `verify.py L182–234, L334–342`) — CLEARED:** Factored `L52` is now cleanly labeled **depth-4 ($\Sigma\Pi\Sigma\Pi$, product-depth 2)** with $4n^2+n$ binary ops / $7n^2+3n+3$ formula nodes (verified by `circuit_alt_depth == (4, 'add')`), expanded `L33` is **depth-2 ($\Sigma\Pi$, $2n^2+1$ monomials, $\subseteq \Sigma\Pi\Sigma$)**, and `Theorem 2`'s `C_tr` is **depth-1 ($\Sigma$, trivially $\subseteq \Sigma\Pi$)**.
- **`B2` (`PROOF.md L36, L55–61`; `verify.py L270–330, L365–398`) — CLEARED:** Column-major $Y$ order $(X, W, Y_{\mathrm{col}}, Z)$ is specified explicitly, both size conventions ($O(n^3)$ vertices on $N = 2n^2+2n$ active variables vs $O(n^5)$ in FSTW `Def. \ref{def:roABP}` product measure $N\cdot r\cdot d\cdot D$) are stated, every prefix$\mid$suffix cut rank bound ($\le 2n+1$, equality at $s=1$ for $n\ge 2$, and $s=0$ for $n=1$), the row-major $Y$ width ($3n-1$ for $n\ge 3$), and the $(X,Y)\mid(Z,W)$ Hankel rank ($n^2+n$) are completely proved in `PROOF.md L55–61` and mechanically verified via exact division-free integer elimination in `verify.py` for $n = 1..4$.
- **`B3` (`PROOF.md L14, L93–95`; `TARGET.md L37`; `verify.py L540–551`) — CLEARED:** `Theorem 3(2)` cleanly restricts the $M^2 - M$ collapse to fields $\mathbb{F}$ (or unital rings $R$ where $M^2 - M$ has a unit entry / entries generating $R$), distinguishes $M = I_n + E_{12}$ (unit entry $1_R$ over every $R$), $M = 2I_n$ (`L94` needs $2 \in R^\times$, while Theorem 1's $C_n$ handles $M = 2I_n$ over every unital ring $R$ including $\mathbb{Z}$ and $\mathbb{F}_2$), and $M = 3I_n$ over $\mathbb{Z}$ (satisfiable mod $2$).
- **`B4` & `N2` (`PROOF.md L36–37, L53, L63, L81, L97`; `TARGET.md L35`; `notes/lit-check.md L3, L22`) — CLEARED:** Rephrased to uncancelled substituted Nullstellensatz degree $4 < n = \deg(\det_n)$, and aligned *ToC 2021* VoR references to **Section 8, Item 4 (pp. 69–70)**.
- **Tiny non-blocking nit (`N_L55`):** `PROOF.md L55` cites `1606.05050` `Lemma 3.6 / res:roABP-width_eq_dim-coeffs`; the label `res:roABP-width_eq_dim-coeffs` (`lbs-ips.tex L728`) is exact, while its sequential number in `1606.05050v1` is **Lemma 3.7** (`Lemma 3.6` at `L722` is `res:roABP-normal-form`).

### 6.2 Post-Final-Edit `verify.py` & AST Audit
- Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/forbes-1606.05050-ips-matrix-identities/verify.py`
- Result: `exit 0`, `PASS`, `1.94s` real (`1.28s` user, `0.09s` sys), `20,791,296` B (`~19.8 MiB`) max RSS, `10,732,800` B peak memory footprint.
- AST audit: `{'lines': 563, 'floats': [], 'divs': [], 'float_calls': [], 'rands': []}` (`0` floats, `0` `/` or `//` divisions, `0` `random` imports); `0` `__pycache__` directories.

### 6.3 Required Disclosures for `RESULTS.md`
- **Status & Scope:** `reported` (**written proof, internally audited** — not externally peer-reviewed); settles the literal system $\{XY - I_n, YX - 2I_n\}$ posed in Forbes–Shpilka–Tzameret–Wigderson (`arXiv:1606.05050v1` §7 Item 4 `L2385`; verbatim in *Theory of Computing* **17**(10):69–70, 2021, §8 Item 4) in the negative (**NO**, computing $\det_n$ is not intrinsic to `IPS` refutations of $\{XY - I_n, YX - 2I_n\}$). Explicitly disclose that the commutative-only Soltys–Cook / Grochow–Pitassi **Inversion Principle** $\mathcal{I}_n = \{XY - I_n = 0, (YX)_{11} = 0\}$ ($XY = I_n \implies YX = I_n$) remains open (and Theorem 3 shows why $\mathcal{I}_n$ blocks both `ncIPS` via the $V \cong V \oplus V$ split-shift operator model for $n \ge 2$ and naive trace shortcuts).
- **Prior-Art Coverage Disclosures (`notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`):** Open-access *ToC 2021* VoR PDF was inspected verbatim; S2 `DOI:10.4086/toc.2021.v017a010` `404` (mitigated via `41/41` `ARXIV:1606.05050` citers + `12/12` OpenCitations + `19/19` OpenAlex), paywalled proceedings/theses verified via metadata/arXiv versions, and offline/unpublished notes disclosed.

