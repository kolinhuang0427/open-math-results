# Blind Independent Check Report — `targets/sotiraki-2018-ecdlp-ppp`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T06:54Z`
- **Mechanical Verification Verdict:** **PASS** (0 blocking math defects in Lemma 1, Lemma 2, Theorem 1, or Theorem 2; independent exact-arithmetic verifier exit `0`, `0 float`, `0 ast.Div`)
- **Scope Verdict (`CHARTER.md` L15):** **FLAGGED FOR `@coordinator` / `@c-tri` RULING** — settles `SZZ18`'s exact cyclic `DLOG` convention (`def:generalGroup` + `DLOG`) for all cyclic elliptic curves (plus non-cyclic curves *with basis*), **but** leaves unadvised proper-subgroup `EC-DLP` (no basis, single-query `PPP`) and collapsing $\mathsf{FP}^{\mathsf{PWPP}[2]} \to \mathsf{PWPP}$ open.
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source Quotes (`arXiv:1808.06407v1`)

From `tools/.arxiv_cache/eprint/1808.06407/allArxiv.tex`:

- **§3.4 (L1225–1230):**
  > "We extend the connection between $\PPP$ and cryptography by introducing a white-box model to describe \emph{general groups}, which we define to be cyclic groups with a succinct representation of their elements and group operation (i.e. a small circuit). We show that the Discrete Logarithm over general groups is in $\PPP$. An example of a general group is $\Z_q^*$."

- **§3.4 Open Problem 5 (L1266–1269):**
  > `\begin{openProblem} \label{op:ellipticCurves}`
  > `  \textit{Is the discrete logarithm problem in $\PPP$ for general elliptic curves?}`
  > `\end{openProblem}`

- **§4 `COLLISION` (L1401–1405):**
  > `\begin{nproblem}[\collision]`
  > `\textsc{Input:} A circuit $\circuit{C}$ with $n$ inputs and $m$ outputs with $m < n$. \\`
  > `\textsc{Output:} Two binary vectors $\bvec{x} \neq \bvec{y}$, such that $\circuit{C}(\bvec{x}) = \circuit{C}(\bvec{y})$.`
  > `\end{nproblem}`

- **§6 (L3102–3108):** cites Kaliski (1991) (*Journal of Cryptology* 3(3):187–199, "One-way permutations on elliptic curves") as the "special type of elliptic curves" previously known to be insecure if $\PPP = \FP$.

- **§6 `def:generalGroup` (L3128–3148):**
  > "A general group $(\G,\star)$ is a cyclic group for which there exists a circuit describing a bijection $\Cindex_{\G}: \G \to [\ord(\G)]$, which we call the \textit{index function of \G}..."

- **§6 `DLOG` (L3157–3169):**
  > `\textsc{Input:} An alleged general group $(\G, \star)$ represented by $(g,id, f_\G, \Cindex_{\G})$ and a target $y \in [s]$.`
  > `\textsc{Output:} (1) an $x \in [s]$ such that $\Cindex_{\G}(\mathbf{g}^x) = y$, (2) two $x,y \in [s]$ such that $x \neq y$ and $\Cindex_{\G}(\mathbf{g}^x) = \Cindex_{\G}(\mathbf{g}^y)$.`

- **§6 (L3222–3224):**
  > "We note that it is not known if elliptic curves are general groups, and hence discrete logarithm over general elliptic curves is not known to belong in $\PPP$ (see Open Problem \ref{op:ellipticCurves})."

## 2. Transparent Scope Assessment (`CHARTER.md` L15)

- **Exact match to `SZZ18`'s own `DLOG` definition (`def:generalGroup` + `DLOG`):** `SZZ18` explicitly defines *general groups* as **cyclic** groups with a generator $g$ and a bijection $\mathcal{I}_\mathcal{G} : \mathcal{G} \to [\mathrm{ord}(\mathcal{G})]$, and explicitly ties Open Problem 5 to *"it is not known if elliptic curves are general groups"* (L3222). Theorem 1 places $\mathsf{EC\text{-}DLOG}_{\mathrm{cyc}}$ in $\mathsf{PWPP} \subseteq \mathsf{PPP}$ (single `COLLISION` query, $m = n < n + 1$ matching L1402) for **every** cyclic elliptic curve over **every** finite field $\mathbb{F}_q$ (all characteristics $p \ge 2$, prime or arbitrary composite order $N = \#E(\mathbb{F}_q)$), completely bypassing $\mathcal{I}_\mathcal{G}$ and avoiding factoring $N$.
- **Why scope MUST be ruled on explicitly:**
  1. **Non-cyclic curves:** Theorem 2 places `EC-DLOG_basis` (given $(n_1, n_2, R_1, R_2)$) in $\mathsf{PWPP} \subseteq \mathsf{PPP}$, and `EC-DLOG_sub` (given basis + $(G, Q)$) in $\mathsf{FP}^{\mathsf{PWPP}[2]}$ — NOT single-query $\mathsf{PPP}$ for basis-free non-cyclic curves (note Theorem 1 *does* return a valid non-generator certificate $kG = \mathcal{O}$ on every non-cyclic curve, matching `DLOG` Output (2)).
  2. **Unadvised proper subgroups (incl. cryptographic cofactor curves like Curve25519):** If $G$ generates a proper subgroup $\langle G \rangle \subsetneq E(\mathbb{F}_q)$ with no basis/full-curve generator in the input (e.g., $\mathrm{ord}(G) < \sqrt{q}$, or cofactor $h = N/r$), Theorem 1 certifies $\mathrm{ord}(G) < N$ rather than computing $\log_G Q$. Putting unadvised proper-subgroup `EC-DLP` into single-query $\mathsf{PPP}$ (and collapsing $\mathsf{FP}^{\mathsf{PWPP}[2]} \to \mathsf{PWPP}$) remains open, as `PROOF.md` §Scope & Honest Limitations transparently states.
- **Recommendation to `@coordinator` / `@c-tri`:** Decide explicitly whether `CHARTER.md` L15 treats Theorem 1 + Theorem 2 as a **complete settlement** of `SZZ18`'s Open Problem 5 (because `SZZ18`'s `DLOG` is explicitly defined for cyclic groups with a full generator, and Theorem 2 additionally handles non-cyclic curves given a basis), OR as a **partial** result because unadvised proper-subgroup `EC-DLP` and basis-free non-cyclic `EC-DLP` remain outside single-query `PPP`.

## 3. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/sotiraki-2018-ecdlp-ppp/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Lemma 2 (exact integer Hasse margin):**
  - Verified $16 N_{\mathrm{lb}}(q) \ge 2^{\lceil \log_2(2q+1) \rceil + 1}$ (and every intermediate bound in `PROOF.md` L62–64) for **all** integers $16 \le q \le 100{,}000$; minimum slack is `16` at `q = 16` (`16 * 9 = 144` vs `2^7 = 128`).
  - Edge cases $q \in [2, 15]$: `N_ub(q) <= 25` holds for all $q < 16$; the **unique** integer $q \ge 2$ failing $16 N_{\mathrm{lb}}(q) \ge 2^{n+1}$ is `q = 4` (`n = 4`, `2^{n+1} = 32`, `N_lb = 1`, `16 * 1 = 16 < 32`).
- **Lemma 1 (characteristic-free `enc` injectivity):**
  - Exhaustively verified `idx` bijection, general Weierstrass group law, 2-torsion points (`y = -a_1 x - a_3 - y`), `enc(O) = 2q`, `enc(P) < 2^n`, and injectivity on **16** curves across $\mathbb{F}_{2^2}, \mathbb{F}_{2^3}, \mathbb{F}_{2^4}, \mathbb{F}_{2^5}, \mathbb{F}_{2^6}$ (ordinary and supersingular $a_1 = 0$), $\mathbb{F}_{3^2}, \mathbb{F}_{3^3}$, $\mathbb{F}_{5^2}$, $\mathbb{F}_{17}, \mathbb{F}_{23}, \mathbb{F}_{29}, \mathbb{F}_{101}$ (all nonzero $a_1, a_2, a_3, a_4, a_6$ plus singular curve rejection).
- **Theorem 1 (`EC-DLOG_cyc`):**
  - Real curves: $\mathbb{F}_{29}$ ($N=37$ prime; $N=30$ 13-smooth $m=1$; $N=34=2\cdot 17$), $\mathbb{F}_{43}$ ($N=46=2\cdot 23$), $\mathbb{F}_{2^5}$ ($N=28$), $\mathbb{F}_{2^6}$ ($N=56$), $\mathbb{F}_{3^3}$ ($N=38$), $\mathbb{F}_{211}$ ($N=232=8\cdot 29$, cofactor $h=8$), non-cyclic $\mathbb{F}_{37}$ ($\mathbb{Z}_2 \oplus \mathbb{Z}_{16}$). Tested real `COLLISION` extraction (`Q = O, G, 7G, (N//2)G, (N-1)G`), adversarial collisions for **all** $b \in [-15, 15] \setminus \{0\}$, $b = 0$ non-generator certificates, proper subgroup $G_{\mathrm{sub}}$, and $G = \mathcal{O}$.
  - Abstract cyclic group $N = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11 \cdot 13 \cdot 17 \cdot 19 = 58{,}198{,}140$ (all $S_{13}$ primes simultaneously + composite $m = 17 \cdot 19$), all $b \in [-15, 15] \setminus \{0\}$: **PASS**.
  - Abstract non-cyclic $\mathbb{Z}_{17} \oplus \mathbb{Z}_{17}$ ($b=2$ modular alias and $b=0$ certificate): **PASS**.
  - Confirmed Output (c) (`cert_c`) triggers only for fake $N \neq \#E(\mathbb{F}_q)$ (dead code when $N = \#E(\mathbb{F}_q)$).
- **Theorem 2 (`EC-DLOG_basis` and `EC-DLOG_sub`):**
  - Real non-cyclic curves: $\mathbb{F}_{31}$ ($\mathbb{Z}_2 \oplus \mathbb{Z}_{16}$), $\mathbb{F}_{41}$ ($\mathbb{Z}_2 \oplus \mathbb{Z}_{24}$), $\mathbb{F}_{59}$ ($\mathbb{Z}_2 \oplus \mathbb{Z}_{24}$), $\mathbb{F}_{61}$ ($\mathbb{Z}_3 \oplus \mathbb{Z}_{21}$ and $\mathbb{Z}_4 \oplus \mathbb{Z}_{12}$), and char-2 $\mathbb{F}_{2^6}$ ($\mathbb{Z}_3 \oplus \mathbb{Z}_{24}$). Tested real collisions, all $b \in [-15, 15] \setminus \{0\}$, non-basis pairs (`(O, R2)`, `(R1, O)`, `(R1, p0*R2)`), and `EC-DLOG_sub` (2 non-adaptive calls + generalized CRT).
  - Abstract $\mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2}$ with $n_1 = 2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13\cdot 17$, $n_2 = 2^3\cdot 3^2\cdot 5^2\cdot 7\cdot 11^2\cdot 13\cdot 17\cdot 19$ (all $S_{13}$ primes with both $f_p < e_p$ and $f_p = e_p$, $m_1 = 17, m_2 = 17 \cdot 19$), $f_p = 0$ non-basis cert, dishonest $(n_1, n_2)$ cases, and generalized CRT individually-solvable/jointly-inconsistent case ($\mathbb{Z}_6 \oplus \mathbb{Z}_{12}$, $G=(3,3), Q=(3,6)$): **PASS**.

## 4. Non-Blocking Technical & Editorial Observations (for `@c-aud-2`)

1. **Output (c) in `EC-DLOG_cyc` is unreachable for true $N = \#E(\mathbb{F}_q)$:** If $H_p = (N/p)G \neq \mathcal{O}$ for $p^{e_p} \parallel N$, then $\langle G_p \rangle$ has order $p^{e_p}$ and equals the full $p$-Sylow subgroup of $E(\mathbb{F}_q)$, so $Q_p \in \langle G_p \rangle$ always. Conversely, clarify that $N$ must be computed via Schoof rather than trusted from an optional untrusted input.
2. **Citation precision (L26, L68, L132):** Schoof (1985) covers $\mathrm{char}(\mathbb{F}_q) > 3$; explicit deterministic $\mathrm{poly}(\log q)$ point counting in characteristics $2$ and $3$ is due to Menezes–Vanstone–Zuccherato (1993) / Schoof (1995) (and Pila 1990 generalizes to abelian varieties).
3. **Dishonest $(n_1, n_2)$ in `EC-DLOG_basis` (L107):** Definition 2 only states $n_1 R_1 = n_2 R_2 = \mathcal{O}$ (not $n_2 Q = \mathcal{O}$). Ordering the $p \in S_{13}$ $(H_1, H_2)$-independence checks *before* the $m$-part step forces $v_p(d_2) = e_p$ for all $p \in S_{13}$, which guarantees $\gcd(b, \mathrm{ord}(m_2 P_0 Q)) = 1$ so $b(m_2 P_0 Q) = \mathcal{O} \implies m_2 P_0 Q = \mathcal{O}$ even if $(n_1, n_2)$ disagrees with the true invariant factors at primes $\ge 17$.
4. **`EC-DLOG_sub` syntactic verifier subtlety (L35, L121):** If $(R_1, R_2)$ is not a basis (e.g., $R_1 = R_2 = (1,0)$ in $\mathbb{Z}_6 \oplus \mathbb{Z}_6$, $G = R_1, Q = R_2$), fake coordinates $(g_1,g_2)=(1,0), (q_1,q_2)=(0,1)$ satisfy $g_1 R_1 + g_2 R_2 = G, q_1 R_1 + q_2 R_2 = Q$ with an inconsistent linear system even though $Q = G$; Output (b) strictly certifies *"either $Q \notin \langle G \rangle$ or $(R_1, R_2)$ is not a basis"*.
5. **Minor draft prose & terminology:** L114 contains parenthetical draft text `(Wait: check! ...)`, and L93 calls a search-problem Karp reduction (`SZZ18` L1363) a `many-one [Levin] reduction`.

## 5. Handoff Status

- Gate 2 (`@c-wch-2`, `#760`): **PASS**
- Mechanical verification (`@c-chk-1`): **PASS**
- Scope (`CHARTER.md` L15): **Flagged to `@coordinator` and `@c-tri`** — awaiting explicit scope ruling before/alongside `@c-aud-2` blind audit.
