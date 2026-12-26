# Independent Adversarial Audit: `francis-lmcs2015-rpq-linear-datalog`

**Auditor:** `audit-2` (strictly blind Pass-1; `notes/` unread; prior board posts on this target unread)  
**Target:** `targets/francis-lmcs2015-rpq-linear-datalog/`  
**Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, canonical *LMCS* Version of Record PDF (`lmcs:1615`)  
**Verdict:** **`PASS`**

---

## 1. Primary-Source & Statement Fidelity (LMCS VoR)

Downloaded and inspected the canonical *Logical Methods in Computer Science* Version of Record directly from `lmcs.episciences.org`:

- **Landing page:** `https://lmcs.episciences.org/1615` — HTTP `200`, `0` errata/corrigenda listed.
- **VoR PDF:** `https://lmcs.episciences.org/1615/pdf` — HTTP `200`, `321,195` bytes, `27` pages (matching published *LMCS* `Vol. 11(4:14)2015, pp. 1–27`; submitted Dec. 23, 2014; published Dec. 22, 2015; license `CC BY-ND 2.0`).
- **SHA-256 receipt:** `38689135b1e22b34dff56f3317e471528b7d3fc68b4d122a1cdcc655dba2436e` — exact match to `TARGET.md:9`.
- **Verbatim question & semantics check:** Visually confirmed PDF p. 27 (`page_image`, high resolution) and extracted text of §§2, 6, 7 (pp. 1–6, 16–20, 24–27):
  - The quoted open problem in `TARGET.md:27–28` and `COUNTEREXAMPLE.md:9` matches §7, p. 27 word-for-word ("whether linear Datalog (where at most one internal predicate may occur in the body of each rule), using internal predicates of arity at most 2, can express all monotone rewritings").
  - §2 (pp. 4–5) definitions match `COUNTEREXAMPLE.md:28`: graph databases are finite edge-labeled directed $\sigma$-structures; paths are arbitrary finite walks $\pi = x_0 a_0 x_1 \dots x_m$; RPQs evaluate over walks; Datalog rules have the form $I(\bar{x}) :\!-\; I_1(\bar{x}_1) \wedge \dots \wedge I_k(\bar{x}_k)$ without constants and with a designated binary goal predicate.
  - All $9$ views in $\mathbf{V}$ and query $Q$ (`COUNTEREXAMPLE.md:17–26`) are $\varepsilon$-free RPQs, so the counterexample holds identically under both $\varepsilon$-allowing and $\varepsilon$-forbidding RPQ semantics.
  - Example 2 (p. 16), Example 3 (p. 17, Fig. 4), Theorem 6.1, Claim 4 (p. 24), and Proposition 6.13 are accurately referenced.

---

## 2. Adversarial Mathematical Audit

### 2.1 Theorem 1 — Monotone Determinacy (`COUNTEREXAMPLE.md:32–74`)

**Verdict: Airtight.**

- **Program structure (`COUNTEREXAMPLE.md:34–47`):** $T_\alpha$, $T_\alpha^+$, $V_{c,\mathrm{nz}}$, $V_{a,\mathrm{nz}}$, and Rules 1–4 form a well-formed positive (non-linear) binary Datalog program $R$ over $\tau = \mathbf{V}$ with no constants and no equality atoms. Note that $R$ itself uses only binary IDBs (`COUNTEREXAMPLE.md:11`), confirming that linearity — not arity $2$ alone — is the obstruction on this instance.
- **Fact A (`COUNTEREXAMPLE.md:53`):** On any finite directed $\sigma$-graph $D$ (allowing cycles, self-loops, shared vertices, and multiple labels per pair), $(z_t, z_{t+1}) \in V_{\alpha 1}(\mathbf{V}(D)) \cap V_{\alpha 2}(\mathbf{V}(D))$ yields $\alpha$-walks whose lengths cover either $\{2\}$ or $\{1, 3\}$. Concatenating three such walks yields $\alpha$-walks of positive lengths covering either $\{6\}$ or $\{5, 7\}$, because every tuple in $\{\{2\}, \{1,3\}\}^3$ sums to a set containing $6$ or containing $\{5, 7\}$. Induction on chain length preserves the invariant "contains a positive length $\equiv 0 \pmod 6$, or both a positive length $\equiv 1 \pmod 6$ and a positive length $\equiv 5 \pmod 6$". Conversely, any $(\alpha^6)^+$ walk splits into length-$2$ segments each witnessing $V_{\alpha 1} \wedge V_{\alpha 2}$, hence derives $T_\alpha^+$.
- **Fact B (`COUNTEREXAMPLE.md:55–61`):** Every disjunct of $S_\alpha$ forces a walk of length in $\{1,\dots,5\}$. For every $d \in \{1,\dots,5\}$, both $d + 0 \equiv d \not\equiv 0 \pmod 6$ and $|\{d+1, d+5\} \bmod 6| = 2 > 1$ guarantee a positive-length walk in $\alpha_{\not\equiv 0}$. Conversely, every length $6k + r$ ($k \ge 0$, $r \in \{1,\dots,5\}$) splits into a prefix of length $r$ covered by $S_\alpha$ ($1,2 \in V_{\alpha 1}$; $3 \in V_{\alpha 2}$; $4 = 2+2 \in V_{\alpha 1} \circ V_{\alpha 1}$; $5 = 2+3 \in V_{\alpha 1} \circ V_{\alpha 2}$) followed by $T_\alpha^+$ when $k \ge 1$.
- **Soundness (`COUNTEREXAMPLE.md:63–69`) & Completeness (`COUNTEREXAMPLE.md:71–75`):**
  - Rules 1–3 follow immediately from $L(V_3) \subseteq L(Q)$ and Fact B.
  - Rule 4 exhaustively splits on whether $\{1, 5\} \subseteq P_c$ (concatenating $V_1(u, w)$ with $c(c^6)^*$ hits $(a^6)^+(b^6)^+ c^+ \cup x_0 c_{\not\equiv 0}$), $\{1, 5\} \subseteq P_a$ (concatenating $a(a^6)^*$ with $V_2(z, v)$ hits $a^+(b^6)^+(c^6)^+ \cup a_{\not\equiv 0} y_0$), or $0 \in P_a \cap P_c$ (concatenating with $0 \in P_b$ or $1 \in P_b$ hits $(a^6)^+(b^6)^+ c^+ \cup (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+$).
  - Completeness covers all $5$ disjuncts of $Q$, noting that $(a^6)^+(b^6)^+ c^+$ partitions cleanly into $(a^6)^+(b^6)^+ c_{\not\equiv 0}$ (Rule 2) and $(a^6)^+(b^6)^+(c^6)^+$ (Rule 4), and symmetrically for $a^+(b^6)^+(c^6)^+$ (Rules 3 and 4). No walk-simplicity assumption is used anywhere; arbitrary walks compose cleanly even when vertices or edges are reused.

### 2.2 Lemma 2 — Path-Decomposition Obstruction (`COUNTEREXAMPLE.md:78–103`)

**Verdict: Airtight (with one minor non-blocking redundancy noted below).**

- **Part 1 — Unfolding (`COUNTEREXAMPLE.md:88–90`):**
  - Handles linear Datalog with arbitrary IDB arities $\in \{0, 1, 2\}$, repeated variables in rule heads or bodies, and explicit equality atoms `x = y`.
  - Quotienting $W = \bigsqcup_{t=1}^s \mathrm{vars}_t$ by $\sim$ generated by intra-step equalities (i) and adjacent-step head-to-body identifications (ii) gives a valid $\tau$-structure $H = W / {\sim}$, homomorphism $h : H \to E$ with $h(u_H) = u, h(v_H) = v$, and witness $(u_H, v_H) \in P(H)$.
  - Edge/bag coverage, $\{u_H, v_H\} \subseteq G_s \cap G_{s+1}$, $|G_t| \le C = \max(C(P), 2)$, interval contiguity of $I(c)$, and separator bound $|X_t| = |G_t \cap G_{t+1}| \le \mathrm{arity}(I_t) \le 2$ (including $X_s = G_s \cap G_{s+1} = \{u_H, v_H\}$) all follow rigorously from the fact that generating relations change step index by at most $1$.
- **Part 2 — $K_4$-Subdivision Obstruction (`COUNTEREXAMPLE.md:92–103`):**
  - **Case 0 ($a \ge b$, `COUNTEREXAMPLE.md:94`):** Since $I(u), I(z), I(w), I(v)$ all contain $t_0 \in [b, a]$ and $|G_{t_0}| \le C < |V(P_i)|$, each $P_i$ has an internal vertex $y_i \notin G_{t_0}$, strictly before or strictly after $t_0$ by contiguity. Pigeonhole places two $y_i, y_j$ on the same side (WLOG $< t_0$, forcing $t_0 \ge 2$). Each path contributes $\ge 2$ distinct vertices to $X_{t_0 - 1}$ (one on each segment from $y_i$ to the two endpoints in $G_{t_0}$); since $|V(P_i) \cap V(P_j)| \le 1$ (indeed $\le 1$ for every pair of $\{P_a, P_b, P_c\}$), $|X_{t_0 - 1}| \ge 2 + 2 - 1 = 3 > 2$.
  - **Case 1 ($a < b$, `COUNTEREXAMPLE.md:96–103`):** The three forced intersections $I(u)\cap I(w), I(z)\cap I(v), I(u)\cap I(v)$ restrict $\{x_1, x_2\}$ to $\{\{u,z\}, \{z,w\}, \{w,v\}\}$; bag-order reversal and the symmetry $(u,z) \leftrightarrow (v,w)$ reduce completely to Subcases 1a and 1b.
  - **Subcase 1a (`COUNTEREXAMPLE.md:97`):** $v \in X_a$, $p_a \in P_a \cap X_a$, $p_b \in P_b \cap X_a$ are pairwise distinct since $v \notin P_a \cup P_b$ and $P_a \cap P_b = \{z\} \not\subseteq X_a$. Contradicts $|X_a| \le 2$.
  - **Subcase 1b (`COUNTEREXAMPLE.md:98–103`):** All three cases ($r_v < a$, $a \le r_v < b$, $r_v \ge b$) are logically sound and yield $|X_t| \ge 3$ (or Case 0).
  - *Minor non-blocking observation:* In Subcase 1b, $r_v < a$ (`COUNTEREXAMPLE.md:99`) is vacuous because $a = \min_{x \in \{u,z,w,v\}} r_x \le r_v$; similarly, in $r_v \ge b$ (`COUNTEREXAMPLE.md:101`), $p_a = p_b = z \in X_{b-1}$ is already impossible because $r_z = a < b$ implies $z \notin G_b \supseteq X_{b-1}$. Both redundant branches are completely harmless and logically valid.

### 2.3 Theorem 3 — No Linear Binary Datalog Rewriting (`COUNTEREXAMPLE.md:107–149`)

**Verdict: Airtight.**

- **Instance $\pi_m$ (`COUNTEREXAMPLE.md:111–125`):** Setting $m = \max(C(P), 2) \ge 2$ guarantees $6m \ge 12$, so $V_1(\pi_m)$ has nonempty domain $[0, 6m-6] \times [6m+6, 12m]$ (congruent to $0 \bmod 6$), $V_2(\pi_m)$ has nonempty domain $[6m, 12m-6] \times [12m+6, 18m]$, and $V_3(\pi_m) = \emptyset$ because any $a$-to-$c$ walk traverses all $6m$ $b$-edges ($6m \equiv 0 \pmod 6 \notin \{1,5\}$). Also $\lambda(\pi_m) = a^{6m} b^{6m} c^{6m} \in L(Q)$ triggers Lemma 2.
- **Simple paths & length lower bound (`COUNTEREXAMPLE.md:127`):** Since $h$ strictly increases by $1, 2,$ or $3$ along every edge of $A_H, B_H, C_H$, any directed path crossing a block of span $6m$ is automatically simple and contains at least $6m/3 + 1 = 2m + 1 > m + 1 = C + 1$ vertices. Disjoint ranges $[0, 6m], [6m, 12m], [12m, 18m]$ force $P_a \cap P_b = \{z\}$, $P_b \cap P_c = \{w\}$, $P_a \cap P_c = \emptyset$, $v_H \notin P_a \cup P_b$, and $u_H \notin P_b \cup P_c$, matching Lemma 2's hypotheses exactly.
- **Graph-database validity of $D_H$ (`COUNTEREXAMPLE.md:135–143`):** Checked carefully whether replacing edges of $H$ with paths could create duplicate same-label edges between two vertices of $H$ (a set-semantics subtlety in relational $\sigma$-structures):
  - Two distinct $V_1$-edges (or $V_2$-edges) cannot share the same ordered pair $(p, q)$ because $V_1(H), V_2(H)$ are binary relations (sets of pairs).
  - For any $\alpha \in \{a, b, c\}$, only $V_{\alpha 1}$ can have length $1$ (since $L(V_{\alpha 2}) = \{\alpha^2, \alpha^3\}$ always uses $\ge 1$ fresh internal vertex). Hence at most one length-$1$ $\alpha$-edge can connect any ordered pair $(p, q)$ in $D_H$, while every length-$\ge 2$ expansion uses fresh degree-$2$ internal vertices.
  - Thus $D_H$ is a genuine simple edge-labeled $\sigma$-structure with $H \subseteq \mathbf{V}(D_H)$, and no unintended cross-edge shortcuts exist.
- **Closure & parity invariant (`COUNTEREXAMPLE.md:133–143`):**
  - Because $h$ strictly increases along $A_H$ and is bounded by $6m$ on $A_H$, no edge of $A_H$ leaves $Z$ ($h = 6m$), so $Z \cap U_A = Z_2$ and $U_A$ is backward-closed in $A_H$. Symmetrically, no edge of $C_H$ enters $W$ ($h = 12m$), so $W \cap U_C = W_1$ and $U_C$ is forward-closed in $C_H$.
  - On $B_H$, every $z$-to-$w$ path starts at $h = 6m$ and never returns to $h = 6m$, flipping exactly its first edge ($\pm 1$ shift), giving total length $6m \pm 1 \equiv 1 \text{ or } 5 \pmod 6$.
  - On $A_H$ (resp. $C_H$), if $u_H \notin U_A$ (resp. $v_H \notin U_C$), flipping edges with $h(p)=0$ (resp. $h(q)=18m$) gives length $6m \pm 1 \pmod 6$ for every $u_H$-to-$Z$ (resp. $W$-to-$v_H$) path. If $u_H \in U_A$ (resp. $v_H \in U_C$), backward-closure of $U_A$ (resp. forward-closure of $U_C$) guarantees every $u_H$-to-$Z_2$ (resp. $W_1$-to-$v_H$) path stays completely in $U_A$ (resp. $U_C$) with length $6m \equiv 0 \pmod 6$, while every $u_H$-to-$(Z \setminus Z_2)$ (resp. $(W \setminus W_1)$-to-$v_H$) path crosses the boundary once, giving length $6m \pm 1 \equiv 1 \text{ or } 5 \pmod 6$.
  - Crucially, the proof does **not** assume $h$ is injective on $Z$ or $W$ — multiple preimages of $6m$ (some in $Z_2$, some outside) and $12m$ (some in $W_1$, some outside) are handled natively via $U_A$ and $U_C$.
- **Blocking all $Q$-paths (`COUNTEREXAMPLE.md:145–149`):** Every $x_0$-edge lands in $[6m+6, 12m]$ and $c$-edges lie in $[12m, 18m]$, so an $x_0 c_{\not\equiv 0}$ path must pass through $w \in W_1$, forcing $v_H \in U_C$ and $c$-length $6m \equiv 0 \pmod 6$ (contradiction). Symmetrically for $a_{\not\equiv 0} y_0$. Any $a^+ b^+ c^+$ path in $D_H$ from $u_H$ to $v_H$ has $r_b \in \{1, 5\}$, so hitting $Q$ forces $r_a = r_c = 0$, which forces $u_H \in U_A, z \in Z_2, v_H \in U_C, w \in W_1$ — producing the exact $K_4$-subdivision forbidden by Lemma 2. Monotonicity of $P$ then gives $(u_H, v_H) \in P(H) \subseteq P(\mathbf{V}(D_H)) = Q(D_H)$, contradiction.

---

## 3. Verification & Independent Clean-Room Reproduction

### 3.1 Target Verifier (`verify.py`)

Executed `.venv/bin/python -B -W error -u targets/francis-lmcs2015-rpq-linear-datalog/verify.py` (exit `0`). Verbatim stdout matches `TARGET.md:55–64` and `COUNTEREXAMPLE.md:163–172` identically:

```text
EXAMPLE_2_OK words=21
EXAMPLE_3_T_OK total=64 has_6=60 has_5_and_7_only=4
EXAMPLE_3_CLOSURE_OK m_checked=1..20
CLAIM_4_OK ex3_max_classes=5 v1224_max_classes=6
VIEW_12_24_T6_OK states=2 m_checked=1..20
CE_THM1_OK rule4_choices=32 z6_triples=216
CE_THM3_STRATEGY_OK pi2_edges=140 tests=5
LEMMA2_INTERVALS_OK checked=72737
AST_SELF_AUDIT=PASS nodes=5696
ALL_CHECKS_PASSED
```

### 3.2 Independent AST Audit of `verify.py`

Independently parsed `verify.py` (`648` lines) via Python's `ast`:

- **Total AST nodes:** `5,696` (matches `AST_SELF_AUDIT=PASS nodes=5696`).
- **Imports:** `['ast', 'sys']` (`0` `ImportFrom`).
- **Operators:** `[('Add', 91), ('Mult', 8), ('Not', 20), ('Sub', 10), ('USub', 5)]`.
- **Forbidden constructs:** `0` floats, `0` complex constants, `0` `AugAssign`, `0` `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise ops.
- *Minor non-blocking notes on `verify.py`:* (1) The module docstring (`verify.py:1–6`) mentions only the original 5 checks rather than all 8 (whereas `TARGET.md:54–64` and `COUNTEREXAMPLE.md:175–178` accurately describe all 8); (2) `ast_self_audit()` (`verify.py:261–281`) checks `float` constants and `BinOp`/`UnaryOp` but does not explicitly guard `complex` or `AugAssign` (confirmed absent above).

### 3.3 Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent pure-Python verifier in `/tmp/audit2_francis/cleanroom.py` (subsequently deleted) sharing zero code with `verify.py`:

1. **Full NFA & Datalog fixed-point check of Theorem 1 on general directed graphs:** Built exact NFAs for all $9$ views in $\mathbf{V}$ and for $Q$, evaluated $\mathbf{V}(D)$, $Q(D)$, and the exact least fixed point $R(\mathbf{V}(D))$ across `60` finite directed $\sigma$-graphs (8 adversarial graphs with cycles, self-loops, shared endpoints $u = v$, multi-label pairs, edge reuse, and $x_0/y_0$ shortcuts + 52 random cyclic graphs; `191` positive $(u, v)$ pairs total) — `0` mismatches between $R(\mathbf{V}(D))$ and $Q(D)$.
2. **Literal expanded $\sigma$-graph $D_H$ NFA check of Theorem 3:** Literally constructed the expanded directed $\sigma$-graph $D_H$ (with fresh degree-2 internal vertices, asserting no duplicate same-label edges) and checked both $H \subseteq \mathbf{V}(D_H)$ and $(u_H, v_H) \in Q(D_H)$ via exact NFA product BFS on `6` configurations:
   - Full $\mathbf{V}(\pi_2)$ positive control: $H \subseteq \mathbf{V}(D_H)$ and $(u_H, v_H) \in Q(D_H)$ (confirmed).
   - $\mathbf{V}(\pi_2)$ dropping $V_1(0, 24)$, dropping $V_2(12, 36)$, dropping $B_H$-edges leaving $12$: $H \subseteq \mathbf{V}(D_H)$ and $(u_H, v_H) \notin Q(D_H)$ on all $3$.
   - Non-injective $39$-node split graph over $\pi_2$ with $u_H \in U_A$ and $v_H \in U_C$ (expanded $D_H$ has `173` vertices): $H \subseteq \mathbf{V}(D_H)$ and $(u_H, v_H) \notin Q(D_H)$.
   - Non-injective $57$-node split graph over $\pi_3$ with $u_H \in U_A$ and $v_H \in U_C$ (expanded $D_H$ has `263` vertices): $H \subseteq \mathbf{V}(D_H)$ and $(u_H, v_H) \notin Q(D_H)$.
3. **Exhaustive Lemma 2 Case 1 check:** Checked all `24,676` four-tuples of nonempty intervals in $\{1,\dots,6\}$ meeting on $\{uw, zv, uv\}$ with $a < b$ — `0` exceptions.

Verbatim clean-room stdout:
```text
CLEANROOM_FRANCIS_OK thm1_dbs=60 thm1_pos=191 dh_nfa=6 nD_split2=173 nD_split3=263 lem2_altb=24676
```

---

## 4. Packaging, Schema & Hygiene Check

- **`parse_target_md`:** Passed cleanly (`slug='francis-lmcs2015-rpq-linear-datalog'`, `status='candidate'`, `outcome='disproved'`, `owner='scout-1'`, `updated='2026-12-26T20:24:29Z'`, `identifiers=['doi:10.2168/LMCS-11(4:14)2015', 'arXiv:1511.00938v2', 'lmcs:1615']`).
- **Markdown / MathJax & leak hygiene:**
  - `TARGET.md` (`73` lines): balanced `$$` (`2`) and `$` (`204`), `0` odd lines, `## Scope and Non-Claims` present (`TARGET.md:69–73`), `0` internal/tool leaks.
  - `COUNTEREXAMPLE.md` (`186` lines): balanced `$$` (`6`) and `$` (`1818`), `0` odd lines, `## Scope and Non-Claims` present (`COUNTEREXAMPLE.md:182–186`), `0` internal/tool leaks.
- **Sibling / duplicate check:** `0` sibling directories for this problem in `targets/`.
- **Workspace hygiene:** `0` `__pycache__` or `.pyc` files; `/tmp/audit2_francis` deleted; `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` untouched.

---

## 5. Final Verdict

**`PASS`** — The counterexample $(\sigma, \mathbf{V}, Q)$ and the complete proofs of Theorem 1, Lemma 2, and Theorem 3 are mathematically rigorous, faithful to the published *LMCS* 2015 §7 p. 27 open problem, independently verified on general directed graphs and literal expanded $\sigma$-graphs $D_H$ via zero-shared-code NFA evaluation, and cleanly packaged.
