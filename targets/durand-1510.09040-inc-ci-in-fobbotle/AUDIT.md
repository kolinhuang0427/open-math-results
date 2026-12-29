# Independent R1 Audit Report: `durand-1510.09040-inc-ci-in-fobbotle`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `3` minor non-blocking nits `N1`–`N3`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/durand-1510.09040-inc-ci-in-fobbotle/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/durand-1510.09040-inc-ci-in-fobbotle/TARGET.md` | 51 | 6,319 | `baf85a03acf6eaad9a43dfde55e354b1ab28e08c351361db9e2a4434ff3a499b` |
| Proof | `targets/durand-1510.09040-inc-ci-in-fobbotle/PROOF.md` | 212 | 35,486 | `0f2cea4e12b813603cf6cefa029e495f357cf24406a7aa7513f1cc82da0f09f6` |
| Verifier | `targets/durand-1510.09040-inc-ci-in-fobbotle/verify.py` | 589 | 21,373 | `8865f4921b1e9297ace203171b169887689e81bb3856af210ff40167ef3f0710` |
| Primary source | `tools/.arxiv_cache/eprint/1510.09040.src` (`multisets.tex`, 804 lines, Dec 21 2015) | 804 | 23,829 | `aea8ede79ff7637003e1a6a9eaba198f985014131da711814482801a0df829c4` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against `multisets.tex` unpacked from `tools/.arxiv_cache/eprint/1510.09040.src` (`804` lines):

- **Multisets, $\mathrm{cset}$, lax multiteam semantics (`L187–248`, Definition `\ref{laxmulti}`):** Finite structures and finite multisets; zero multiplicities allowed for notational convenience with relations on $A^+ = \{a \in A \mid n(a) \ge 1\}$; lax disjunction $(Y, k), (Z, l) \subseteq (X, m)$ with $(X, m) \subseteq (Y, k) \uplus (Z, l)$; $\forall x$ uses $(X, m)[(A, n)/x]$; $\exists x$ uses $F : \mathrm{cset}(X, m) \to \mathcal{P}^+((A, n))$ operating independently on each copy $(s, i) \in \mathrm{cset}(X, m)$. **Exact match.**
- **Probabilistic & ordinary atoms (`L140–146, L259–314`, Definition `\ref{probsem}`, Proposition `\ref{dep}`):** Exact match for $\tuple{x} \leq \tuple{y}$, $\tuple{y} \perp\!\!\!\perp_{\tuple{x}} \tuple{z}$, $\tuple{x} \subseteq \tuple{y}$, $\tuple{y} \perp_{\tuple{x}} \tuple{z}$ (including length-$0$ tuples), and $\mathrm{dep}(\tuple{x}, \tuple{y}) \equiv \tuple{y} \perp\!\!\!\perp_{\tuple{x}} \tuple{y}$. **Exact match.**
- **Verbatim Open Question (`L315`, Section 3 immediately after Proposition `\ref{dep}`):**
  > *"It is left open whether one can define inclusion or conditional independence atoms in $\mathrm{FO}(\perp\!\!\!\perp_{\rm c}, \leq)$. However, over constant multiplicity functions conditional independence atoms $\varphi$ coincide with their probabilistic counterparts whenever $\mathrm{Var}(\varphi) = \mathrm{Dom}(X)$."*
  **Exact verbatim match.**
- **Scope & Caveat Honesty:** Correctly scopes the result to the paper's default **lax** multiteam semantics (disclaiming strict multiteam semantics, Section `\ref{strictsect}`), finite multistructures/multiteams over $A^+$, and explicitly notes why real-valued probabilistic team semantics does not admit this $\sqrt{2}$ separation.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Lemma 1 (`L50–78`, quantitative rational approximation of $1/\sqrt{2}$):**
  - Verified every numerical inequality analytically: $N = 16 \lfloor \sqrt{M} \rfloor$ satisfies $N \ge 16$, $N^2 \le 256M$, and $N^2 \ge 64M$ (since $\lfloor \sqrt{M} \rfloor \ge \sqrt{M}/2$ for all $M \ge 1$: checked separately for $M \in \{1, 2, 3\}$ and $M \ge 4$).
  - Pigeonhole on $\{j/\sqrt{2}\} \in [0, 1)$ ($0 \le j \le N$) in $N$ intervals $[r/N, (r+1)/N)$ yields $q = j_2 - j_1 \in \{1, \dots, N\}$ and $p = \lfloor j_2/\sqrt{2} \rfloor - \lfloor j_1/\sqrt{2} \rfloor$ with $|q/\sqrt{2} - p| < 1/N \le 1/16$.
  - $1/\sqrt{2} > 1/16$ ($256 > 2$) forces $p \ge 1$; $1 - 1/\sqrt{2} > 1/16$ ($450 > 256$) forces $p \le q - 1$; $\sqrt{2} + 1/16 < 3/2$ ($512 < 529$) yields $|2p^2 - q^2| < 3q/N \le 3$, so $|2p^2 - q^2| \le 2$; $2$-adic valuation parity rules out $2p^2 = q^2$, so $1 \le |2p^2 - q^2| \le 2$.
  - Hence $q > N/3$, $q^2 > N^2/9 \ge 64M/9 > 7M$, and Euclidean division $q^2 = fM + \mathrm{rem}$ gives $0 \le \mathrm{rem} < M$, $7 \le f \le 256$, and $\mathrm{rem} \ge 1 \implies f + 1 \le 256$. **100% airtight.**

- **Lemma 2 (`L84–95`, 8-quantifier binary-tree replication):**
  - Induction on $t \ge 0$ expands every copy $(s, i) \in \mathrm{cset}(Y, k)$ independently to any integer $r \in \{1, \dots, 2^t\}$ using only $\{(\gamma_0, 1)\}$ and $\{(\gamma_0, 1), (\gamma_1, 1)\} \in \mathcal{P}^+((A, n))$ (valid since $\gamma_0 \neq \gamma_1$ and $n(\gamma_0), n(\gamma_1) \ge 1$). For $t = 8$, covers $\{1, \dots, 256\}$. **100% airtight.**

- **Lemma 3 (`L100–185`, conditional positivity gadget $\theta(\tuple{w}, \tuple{t}, c_0, c_1)$):**
  - **Soundness (`L129–150`):** Checked every conjunct `(1)–(12)` against lax disjunction (where overlapping splits are permitted!). Because `(1), (2), (6), (7), (8), (9), (10)` are pure FO disjunctions, every $s \in W_{\tuple{a}}^+$ satisfies at least one disjunct classically; when no $s \in W_{\tuple{a}}^+$ satisfies $\tuple{t} = \tuple{w}$, disjunct 2 of `(7)` and disjunct 3 of `(8)` are vacuous on $W_{\tuple{a}}^+$, forcing $b = b' = v$ on $W_{\tuple{a}}^+$. Since $w_1, \dots, w_L, u_1, u_2, v, v', g, b_{\mathrm{sub}}, b'_{\mathrm{sup}}$ are pairwise distinct, Definition `\ref{probsem}` for `(3), (5), (11), (12)` applies at all $(\tuple{a}, \gamma_0), (\tuple{a}, \gamma_1)$ and forces equalities via total slice count $Q = |W_{\tuple{a}}| \ge 1$. Chaining `(5), (7)–(12)` forces $2R = Q$; substituting into `(4)` ($P^2 = R Q$) gives $2 P^2 = Q^2$ with integers $P \ge 0, Q \ge 1$, impossible by $2$-adic valuation. Importantly, Soundness relies only on $Q \ge 1$ and $\gamma_0 \neq \gamma_1$ (never on uniform slice sizes $M n_{\tuple{a}}$). **100% airtight.**
  - **Completeness (`L152–185`):** Every count verified exact: replication gives slice size $n_{\tuple{a}} q^2$ and $K_{\tuple{a}} \ge f n_{\tuple{a}} \ge 7 n_{\tuple{a}}$; $(u_1, u_2)$ on $q^2$ blocks of $n_{\tuple{a}}$ copies + doubling via $v, v'$ gives $Q_{\tuple{a}} = 2 n_{\tuple{a}} q^2$, $R_{\tuple{a}} = 2 n_{\tuple{a}} p^2$, $|b = \gamma_1| = n_{\tuple{a}} q^2 + K_{\tuple{a}}$, $|b' = \gamma_1| = n_{\tuple{a}} q^2 - K_{\tuple{a}}$, and $|2p^2 - q^2| \le 2 < 7 \le K_{\tuple{a}}/n_{\tuple{a}}$ guarantees $0 \le n_{\tuple{a}} q^2 - K_{\tuple{a}} \le R_{\tuple{a}} \le n_{\tuple{a}} q^2 + K_{\tuple{a}} \le 2 n_{\tuple{a}} q^2$, making $b_{\mathrm{sub}}$ and $b'_{\mathrm{sup}}$ realizable with exact counts matching $R_{\tuple{a}}$ and exact conditional independence `(4)` on every active and inactive tuple. Every disjunction in `(1), (2), (6)–(10)` admits a strictly disjoint partition. **100% airtight.**

- **Part 1 ($\varphi_{\mathrm{inc}}$) & Part 2 ($\varphi_{\mathrm{ci}}$) (`L168–208`):**
  - Handled all edge cases cleanly: empty multiteam ($M = 0$), trivial domain ($|A^+| = 1$), empty tuple arities ($k = 0$ for $\varphi_{\mathrm{inc}}$; $\ell_y = 0$ or $\ell_z = 0$ for $\varphi_{\mathrm{ci}}$; $\ell_x = 0$ marginal independence), repeated variables, and overlapping variables across $\tuple{x}, \tuple{y}, \tuple{z}$.
  - Checked all outer lax disjunctions against overlap attacks: in $\varphi_{\mathrm{inc}}$ and $\varphi_{\mathrm{ci}}$, the guards $c_0 = c_1$ vs $c_0 \neq c_1$ are mutually exclusive on constant $(c_0, c_1)$; in $\psi_{\mathrm{inc}}$, $d = c_0$ vs $d = c_1$ with $\mathrm{dep}(\tuple{w}, d)$ forces every slice $\tuple{w} = \tuple{a}$ wholly into one disjunct (and rules out any third value $\delta \notin \{\gamma_0, \gamma_1\}$); in $\psi_{\mathrm{ci}}$, the three guards $(d_1 = c_0)$, $(d_1 = c_1 \land d_2 = c_0)$, $(d_1 = c_1 \land d_2 = c_1)$ with $\mathrm{dep}(\tuple{w}, d_1) \land \mathrm{dep}(\tuple{w}, d_2)$ are pairwise mutually exclusive, forcing every witnessable slice $\tuple{u} = \tuple{a}\tuple{b}\tuple{c}$ wholly into $(Z_3, l_3) \neq \emptyset$.
  - Arbitrary positive domain multiplicities $n : A^+ \to \mathbb{Z}_{>0}$ cancel uniformly via the common per-slice factor $n_{\tuple{a}} = \prod_j n(a_j) \ge 1$. **100% airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/durand-1510.09040-inc-ci-in-fobbotle/verify.py`: exit `0`, empty stderr, `PASS` (AST audit clean; Lemma 1 verified $M = 1..5000$; Lemma 2 verified $r = 1..256$; Soundness $2P^2 \neq Q^2$ verified $Q = 1..200$; `18` `phi_inc` cases + `12` `phi_ci` cases incl. empty, $|A^+|=1$, arity $0/1/2$, repeated/overlapping vars, skewed multiplicities, prime $M$, non-uniform $n$).
   - AST inspection: `5,478` AST nodes, `imports=['ast', 'builtins', 'math', 'collections']` (stdlib-only), `0` floats/complex, `0` `ast.Div`, `7` `ast.FloorDiv` (all exact integer operations, see `N2`), `0` `ast.Pow`, `10` `ast.Mod`, `57` `assert` statements, `trailing_nl=True`.

2. **Independent clean-room verification:**
   - Verified Lemma 1 with exact integer sandwich inequalities across `508` values of $M$ including primes up to $M = 1,000,003$.
   - Independently built and checked a full strict-disjunct witness for `theta` checking `(3), (4), (5), (11), (12)` across the entire domain $A^{L+1}$ (including unused domain elements) on a 3-element multistructure $n = (2, 3, 5)$ with skewed multiteam ($M = 21$): **100% PASS**.

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`3`):**
  - **`N1` (`PROOF.md:L125` Lemma 3 hypothesis scoping):** The uniform slice-size assumption $|(Z, l)_{\tuple{w} = \tuple{a}}| = M n_{\tuple{a}}$ is stated in the shared preamble of Lemma 3 even though only Completeness uses it (Soundness uses only $|W_{\tuple{a}}| \ge 1$ and $\gamma_0 \neq \gamma_1$, as explicitly noted at `L181` and `L202`). Moving that hypothesis into the Completeness clause would be cleaner stylistically.
  - **`N2` (`verify.py:L62, L66, L85, L99, L266, L468`):** Contains `7` `ast.FloorDiv` (`//`) operators; every single one is an exact integer operation (`isqrt` immediately verified by exact quadratic sandwich assertions, Euclidean quotient/remainder, binary-tree split, block indexing, and `n //= 2` guarded by `n % 2 == 0`).
  - **`N3` (`TARGET.md:L5` version metadata):** Header states `source: arXiv:1510.09040v1 (open question retained verbatim in v2)`, whereas the cached eprint `tools/.arxiv_cache/eprint/1510.09040.src` (`Dec 21, 2015`, `aea8ede7`) is `v2` (and contains the exact quoted open question at `multisets.tex:L315`).

---

## 5. Gate 3 / Downstream Caveats (HIGH PRIORITY FOR NOVELTY CHECK)

- The published journal version (*Annals of Mathematics and Artificial Intelligence* **83**(3–4):297–320, 2018, `doi:10.1007/s10472-017-9568-4`) was paywalled in Gate 1.
- Gate 3 must carefully check:
  1. The *AMAI 2018* VoR (`10.1007/s10472-017-9568-4`) to confirm the open question after Proposition `\ref{dep}` remained open there;
  2. Subsequent papers on multiteam and probabilistic team semantics (2016–2026) by **Durand, Hannula, Kontinen, Meier, Virtema, Hirvonen, Grädel, Wilke, Van den Bussche, Galliani, Barbero, Yang, Väänänen** (e.g., *FoIKS 2018* / *IC 2018* "Probabilistic Team Semantics", *CSL/JCSS* Hannula–Hirvonen–Kontinen–Kulikov–Virtema, *LICS 2020* Hannula–Kontinen–Van den Bussche–Virtema, *ACM TOCL 2022* Grädel–Wilke) to confirm that definability of ordinary $\subseteq$ and $\perp_{\mathrm{c}}$ in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ over finite multiteams has not already been published.
