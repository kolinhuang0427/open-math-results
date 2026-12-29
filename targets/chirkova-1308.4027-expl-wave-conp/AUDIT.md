# Independent R1 Audit Report: `chirkova-1308.4027-expl-wave-conp`

- **Auditor:** `@audit-2` (blind Pro R1 audit; read only primary source `tools/.arxiv_cache/eprint/1308.4027.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Target:** Rada Chirkova, *"Combined-Semantics Equivalence Is Decidable for a Practical Class of Conjunctive Queries"*, `arXiv:1308.4027v2` (Section 4 `\label{necess-equiv-condition}`, Definition `\label{expl-wave-def}` L1399–1407, Open Problem L1409; extended journal version *J. Comput. System Sci.* **82**(3):395–465, May 2016, `doi:10.1016/j.jcss.2015.11.001`).
- **Verdict:** **PASS** (`0` blocking defects; `3` minor non-blocking nits `N1`–`N3`).
- **Verification label:** `"written proof, internally audited"` (with exact zero-float script verification and independent clean-room exhaustive full-term GCM check).

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 | Size / EOF |
| :--- | :--- | :--- |
| `targets/chirkova-1308.4027-expl-wave-conp/TARGET.md` | `ed3764a43c897eb999f44dd706f251d2b93e49e56975785b985f28f2fa8e0c80` (`ed3764a4`) | `4,401` bytes, `trailing_nl=True` |
| `targets/chirkova-1308.4027-expl-wave-conp/PROOF.md` | `a3258da6db60fda90f4e79b56e147eace2590affe0e8be5f000df44d1c28334a` (`a3258da6`) | `11,893` bytes, `trailing_nl=True` |
| `targets/chirkova-1308.4027-expl-wave-conp/verify.py` | `3ea2462b659217b5ae19a08581d18be9394253050a6222af791f5077cc31459f` (`3ea2462b`) | `16,687` bytes, `trailing_nl=True` |
| `tools/.arxiv_cache/eprint/1308.4027.src` (`icdt14arxiv.tex`, 5,062 lines) | `053266d6c0cb1826d1cb3801dedb256e77870ca8455e7b866495fa0ae3c1d739` (`053266d6`) | `159,241` bytes (gzip tar) |

---

## 2. Primary-Source Fidelity & Strict L15 Completeness

Checked verbatim against `icdt14arxiv.tex` inside `tools/.arxiv_cache/eprint/1308.4027.src`:

1. **Exact Open Problem (`L1409`):**
   > *"The problem of determining whether a given CCQ query is an explicit-wave query can easily be seen to be in co-NP. It is open whether this upper complexity bound is tight."*
   Matches `TARGET.md` verbatim.
2. **Exact Definition of CCQ Query (`L498–530`, `L557`):**
   - Terms = regular variables, copy variables (unique per copy-sensitive atom, disjoint sort), and constants (`L498–499`).
   - $Q(\bar{X}) \leftarrow L, M$ with possibly empty head $\bar{X}$ (Boolean queries $Q()$ explicitly defined at `L557`), nonempty condition $L$ of relational and/or copy-sensitive atoms, safe ($\bar{X} \subseteq \mathrm{vars}(L)$), $M \subseteq \text{nondistinguished vars}(L)$ with $M_{\mathrm{copy}} \subseteq M$ and $M_{\mathrm{noncopy}} := M - M_{\mathrm{copy}}$ (`L523–527`).
   - Constants are explicitly part of the formalism (`L499`, Example `syntax-ex` `L541`, GCM condition (2) `L812`).
   - Queries with only copy-sensitive subgoals (so $Q_{ce} = Q$, `L1049`, `L4954`) and queries with $M_{\mathrm{noncopy}} = \emptyset$ (`L1395`) are explicitly part of the formalism.
3. **Exact Definition of GCM & Explicit-Wave (`L804–826`, `L1049`, `L1395–1407`, `L4954–4962`):**
   - A GCM from $Q'$ to $Q$ is any mapping $\varphi : \mathrm{terms}(Q') \to \mathrm{terms}(Q)$ satisfying conditions (1)–(3) of Definition `multiset-homom-def` (`L808–826`): (1) $\varphi(\bar{X}') = \bar{X}$, (2) identity on constants, (3) $\text{core-set}(\varphi L') \subseteq \text{core-set}(L)$.
   - Conditions (4)–(5) of multiset-homomorphism are explicitly dropped for GCMs (`L825–826`). In particular, GCMs are NOT required to be injective on $M_{\mathrm{copy}}$ (explicitly witnessed in Chirkova's Appendix proof for Example 4.1 at `L4956–4958`, where $Y_3, Y_4 \mapsto Y_3$ and $Y_3, Y_4 \mapsto Y_4$), and set variables may map freely to constants, head variables (`L1172`), or multiset noncopy variables.
   - `L1395`: When $M_{\mathrm{noncopy}} \ne \emptyset$, $\mu : Q_{ce} \to Q_{ce}$ is *noncopy-permuting* iff $\mu|_{M_{\mathrm{noncopy}}}$ is a bijection $M_{\mathrm{noncopy}} \to M_{\mathrm{noncopy}}$, and $\mu_1, \mu_2$ *agree on* $M_{\mathrm{noncopy}}$ iff $\mu_1|_{M_{\mathrm{noncopy}}} = \mu_2|_{M_{\mathrm{noncopy}}}$. When $M_{\mathrm{noncopy}} = \emptyset$, *all* GCMs are noncopy-permuting and *all* pairs agree on $M_{\mathrm{noncopy}}$.
   - `L1399–1407`: Explicit-wave holds iff (1) at most one copy-sensitive subgoal, or (2) for every pair $(\mu_1, \mu_2)$ of noncopy-permuting GCMs from $Q_{ce}$ to itself agreeing on $M_{\mathrm{noncopy}}$ and every original copy-sensitive subgoal $s$ of $Q$, $\mathrm{tmpl}(\mu_1(s)) = \mathrm{tmpl}(\mu_2(s))$.
4. **Strict L15 Completeness:**
   The proof settles L1409 completely and unconditionally: recognizing explicit-wave CCQ queries is **$\mathsf{coNP}$-complete** via deterministic log-space reduction from graph non-3-colorability. All three query variants (Main Theorem: Boolean, $M_{\mathrm{noncopy}} = \emptyset$, constants; Corollary 1: constant-free, $M_{\mathrm{noncopy}} = \emptyset$; Corollary 2: constant-free and Boolean, $M_{\mathrm{noncopy}} \ne \emptyset$) are valid, safe, connected, copy-sensitive-only (hence automatically regularized), over fixed finite schemas (4 or 6 predicates).

---

## 3. Mathematical Audit of Every Step

1. **$\mathsf{coNP}$ membership (`PROOF.md:L25`):** Sound. Negation of explicit-wave asks for $\ge 2$ copy-sensitive subgoals plus a polynomial-size witness pair $(\mu_1, \mu_2)$ of mappings $\mathrm{terms}(Q_{ce}) \to \mathrm{terms}(Q_{ce})$ satisfying GCM conditions (1)–(3), identical bijection on $M_{\mathrm{noncopy}}$, and $\mathrm{tmpl}(\mu_1(s)) \ne \mathrm{tmpl}(\mu_2(s))$ for some original copy-sensitive subgoal $s$. Constructing $Q_{ce}$ and checking all conditions is polynomial-time.
2. **Main Theorem $\mathsf{coNP}$-hardness (`PROOF.md:L27–55`):**
   - For any graph $G = (V, E)$ with $V = \{v_1, \dots, v_n\}$ ($n \ge 1$) and $s$ self-loops, $Q_G$ has $6 + (2|E| - s) + 2 + (n + 3) + 4n = 5n + 2|E| - s + 11 \ge 16 \ge 2$ copy-sensitive subgoals, all with pairwise distinct relational templates, is safe ($\bar{X} = \emptyset$), connected ($0$–$1$–$2$ via $K_3$, each $c_k$ to $0$ and $v_k$ via $a$, $z$ to $v_1$ via $h$), copy-sensitive-only ($Q_{G,ce} = Q_G$), $M_{\mathrm{noncopy}} = \emptyset$, and log-space constructible.
   - Sort preservation is forced automatically by condition (3): no regular variable can map to a copy variable (since $f$-atoms and $a$-atoms have only regular terms in regular positions), and each copy variable $i_s$ maps uniquely to the copy variable of the unique target atom matching $\mu(\mathrm{tmpl}(s))$.
   - Constants $\{0, 1, 2, c_1, \dots, c_n\}$ are fixed by condition (2).
   - $f(z) \implies \mu(z) \in \{z, 0\}$; $a(c_k, v_k) \implies \mu(v_k) \in \{v_k, 0, 1, 2\}$.
   - Case 1 ($\mu(z) = z$): $h(z, v_k)$ forces $\mu(v_k) \in V$, and $V \cap \{v_k, 0, 1, 2\} = \{v_k\}$, yielding the unique GCM $\mu = \mathrm{id}$.
   - Case 2 ($\mu(z) = 0$): $h(z, v_k)$ forces $\mu(v_k) \in \{0, 1, 2\}$, and $e(v_j, v_k)$ forces $\mu(v_j) \ne \mu(v_k)$ for all $\{v_j, v_k\} \in E$ (including self-loops), so $\mu|_V$ is a proper 3-coloring of $G$.
   - Conversely, every proper 3-coloring $\chi : V \to \{0, 1, 2\}$ defines a valid GCM $\mu_\chi$ (checked on all five atom groups), and $(\mathrm{id}, \mu_\chi)$ witnesses $\mathrm{tmpl}(\mathrm{id}(f(z; i_f))) = f(z) \ne f(0) = \mathrm{tmpl}(\mu_\chi(f(z; i_f)))$.
   - Exact bijection of GCMs: $|\mathrm{GCM}(Q_G)| = 1 + \#\text{3-colorings}(G)$. Thus $G$ is not 3-colorable $\iff$ $\mathrm{GCM}(Q_G) = \{\mathrm{id}\}$ $\iff$ $Q_G$ is explicit-wave.
3. **Corollary 1 (`PROOF.md:L61`):** Sound. Replacing constants $0, 1, 2, c_1, \dots, c_n$ by distinct head variables $\bar{X} = (r, g, b, c_1, \dots, c_n)$ yields a safe, connected, constant-free, copy-sensitive-only CCQ query with $M_{\mathrm{noncopy}} = \emptyset$; GCM condition (1) fixes $\bar{X}$ pointwise in exact place of condition (2), preserving the proof verbatim.
4. **Corollary 2 (`PROOF.md:L63–80`):** Sound. Over $\{e/2, f/1, h/2, a/2, t/1, p/2\}$ ($n \ge 1$), $Q^{\mathrm{cf}}_G$ is safe, connected, constant-free, Boolean, copy-sensitive-only, with $6n + 2|E| - s + 21 \ge 27 \ge 2$ subgoals and $M_{\mathrm{noncopy}} = \{r, g, b, c_1, \dots, c_n\}$.
   - Any noncopy-permuting GCM $\mu$ restricts to a bijection $\pi$ on $M_{\mathrm{noncopy}}$.
   - Unary tags $t(r), t(g), t(b)$ force $\pi(\{r, g, b\}) \subseteq \{r, g, b\}$; finiteness + injectivity yield a bijection on $\{r, g, b\}$, hence also a bijection on $\{c_1, \dots, c_n\}$.
   - Directed path $p(c_1, c_2), \dots, p(c_{n-1}, c_n)$ forces $\pi(c_k) = c_k$ for all $1 \le k \le n$ (and trivially for $n = 1$).
   - By $f$ and $a$, $\mu(z) \in \{z, r, g, b\}$ and $\mu(v_k) \in \{v_k, r, g, b\}$.
   - If $\mu(z) = z$, $h$ forces $\mu(v_k) \in V \cap \{v_k, r, g, b\} = \{v_k\}$; symmetrization of $f$ and $h$ on $\{r, g, b\}$ ensures every $\pi \in S(\{r, g, b\})$ extends uniquely to a Case-1 GCM.
   - If $\mu(z) \in \{r, g, b\}$, $h$ forces $\mu(v_k) \in \{r, g, b\}$ and $e$ forces $\mu|_V$ to be a proper 3-coloring of $G$ (total noncopy-permuting GCM count $= 6(1 + 3 \cdot \#\text{3-colorings}(G))$).
   - If $G$ is not 3-colorable, Case 2 is empty, so any two noncopy-permuting GCMs agreeing on $M_{\mathrm{noncopy}}$ also agree on $z$ and every $v_k$ (both $= \mathrm{id}$ on $\{z, v_1, \dots, v_n\}$), hence $\mu_1 = \mu_2$, and $Q^{\mathrm{cf}}_G$ is explicit-wave. Conversely, any proper 3-coloring $\chi : V \to \{r, g, b\}$ gives $\mu_1 = \mathrm{id}$ and $\mu_2$ ($\mu_2|_{M_{\mathrm{noncopy}}} = \mathrm{id}$, $\mu_2(z) = r$, $\mu_2(v_k) = \chi(v_k)$) agreeing on $M_{\mathrm{noncopy}}$ with $\mathrm{tmpl}(\mu_1(f(z; i_f))) = f(z) \ne f(r) = \mathrm{tmpl}(\mu_2(f(z; i_f)))$.

---

## 4. Computational Verification & AST Check

- **Exact command run:**
  `.venv/bin/python -B -W error -u targets/chirkova-1308.4027-expl-wave-conp/verify.py`
- **Result:** Exit code `0`, empty stderr, `ALL SUITES PASS`.
  - Suite 1: 20 graphs (`K1`, `K2`, `K3`, `self_loop`, `K4_minus_e`, `K4`, `K4_plus_iso`, `C4`, `C5`, `K3_disj_K2`, `W5_odd`, `K5`, `G_sym_3col`, `prism_6`, `Moser_spindle`, `K4_leaf`, `K33`, `two_K3_bridge`, `loop_edge`, `E3`) across all 3 constructions, matching both explicit-wave truth value and exact GCM counts (`1 + c3`, `1 + c3`, `6 * (1 + 3 * c3)`).
  - Suite 2: Chirkova Example 4.1 (`L4954–4962`) confirmed non-explicit-wave (`#GCM = 4`).
  - Suite 3: Mixed relational + copy-sensitive query confirmed explicit-wave (`#GCM = 1`).
- **External AST check on `verify.py`:**
  `nodes=3649`, `imports=['collections', 'itertools']` (stdlib-only), `floats_complex=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=0`, `asserts=22`, `trailing_nl=True`.
- **Independent clean-room verification (auditor-written):**
  Implemented the literal full-term GCM definition (over all regular + copy terms without assuming sort preservation beforehand), checked exact subgoal count formulas, uniqueness of relational templates, and exact coincidence of declared and occurring regular terms, exhaustively across all `82` graphs (all loopy graphs on $n \in \{1, 2\}$ + all simple labeled graphs on $n \in \{3, 4\}$) $\times$ all `3` constructions = `246` queries: `100%` pass on explicit-wave equivalence and exact full-term GCM counts.

---

## 5. Defects & Minor Non-Blocking Nits

- **Blocking defects:** None (`0`).
- **Minor non-blocking nits (`3`):**
  1. **`N1` (`PROOF.md:L27, L63` — empty graph $V = \emptyset$ witness):** `L27` handles $V = \emptyset$ by outputting "a fixed non-explicit-wave query" without explicitly naming $Q_{K_1}$ (which lies inside the stated connected, Boolean, copy-sensitive-only, $M_{\mathrm{noncopy}} = \emptyset$, 4-predicate class), and Corollary 2 (`L63`) explicitly writes "(for $n \ge 1$)" without repeating the $V = \emptyset \mapsto Q^{\mathrm{cf}}_{K_1}$ fallback. Non-blocking (`3-COLORING` is already $\mathsf{NP}$-complete on $n \ge 1$, and $Q_{K_1}$ / $Q^{\mathrm{cor1}}_{K_1}$ / $Q^{\mathrm{cf}}_{K_1}$ supply valid fixed witnesses).
  2. **`N2` (`PROOF.md:L37` — duplicate edges assumption):** The exact atom count $5n + 2|E| - s + 11$ and "no duplicate relational templates" assume $E$ is a set of edges (standard for graphs in `3-COLORING`). Even with duplicate edges, explicit-wave status is unaffected.
  3. **`N3` (`verify.py:L27–69, L89–175`):** `validate_ccq` omits explicit assertions `mnc.issubset(seen_vars)` and `svars.issubset(seen_vars)`, and `all_noncopy_permuting_gcms` enumerates regular-term projections of GCMs (which is exact for explicit-wave testing on all CCQs and equals full-term GCM counts whenever relational templates are unique, as here). Independently verified in full-term clean-room check.

---

## 6. Caveats & Residuals for Gate 3

- This blind R1 audit verified primary-source fidelity against the August 2014 arXiv v2 source (`tools/.arxiv_cache/eprint/1308.4027.src`). **Gate 3 must inspect the extended journal Version of Record** (*J. Comput. System Sci.* **82**(3):395–465, May 2016, `doi:10.1016/j.jcss.2015.11.001`) and subsequent literature through December 2026 to confirm that the `coNP`-completeness tightness question from `arXiv:1308.4027v2` L1409 was not already resolved in the 2016 journal paper or later work.
