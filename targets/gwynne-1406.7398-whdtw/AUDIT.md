# Independent Blind Audit Report — `targets/gwynne-1406.7398-whdtw`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T06:59Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md`, primary source `tools/.arxiv_cache/eprint/1406.7398/main.tex` (macros L1169, L1198, L1768; definitions L1972–2002, L2046–2050, L2108–2132, L3115–3125, L3295–3335), and independent checker report `notes/check-c-chk-1.md` (plus re-execution of `notes/check_c_chk_1.py`).
- **Verdict:** **PASS** *(0 blocking defects, 0 minor mathematical defects; 1 tiny editorial nit in §4 — remarkably clean, completely self-contained proof, also an ideal candidate for Lean formalization)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Matthew Gwynne and Oliver Kullmann, *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `arXiv:1406.7398v2` (2014-08-29), `main.tex`:

- **Macros verified:** `\res` $= \diamond$ (L1169), `\whardness` $= \mathrm{awid}$ (L1198), `\twidthin` $= \mathrm{tw}^*$ (L1768).
- **Conjecture `conj:whdtw` (§11.1, L3324–3326):**
  > `For $F \in \Cls$ holds $\whardness(F) \le \twidthin(F)$.`
- **Definitions verified:**
  - Clauses $\mathcal{CL}$ (finite complement-free subsets of $\mathcal{LIT}$), $\bot := \emptyset$, clause-sets $\mathcal{CLS}$ (finite subsets of $\mathcal{CL}$), $\top := \emptyset$, $\mathrm{var}$ (L1972–1981).
  - Partial assignments $\mathcal{PASS}$, $\varphi * F$, $\mathcal{SAT}$, $\mathcal{USAT}$ (L1998–2002).
  - Resolution $C \diamond D$ iff $|C \cap \overline{D}| = 1$, resolution trees $T : F \vdash C$ (full binary tree with leaf axioms in $F$, reuse allowed), $k$-resolution ($\min(|C_1|, |C_2|) \le k$ at every internal node, resolvent length unrestricted), and $\mathrm{awid} : \mathcal{CLS} \to \mathbb{N}_0$: minimum $k \in \mathbb{N}_0$ for $F \in \mathcal{USAT}$; $\mathrm{awid}(\top) = 0$; $\mathrm{awid}(F) = \max\{\mathrm{awid}(\varphi * F) : \varphi \in \mathcal{PASS},\; \varphi * F \in \mathcal{USAT}\}$ for $F \in \mathcal{SAT} \setminus \{\top\}$ (L2046–2050, L2108–2117).
  - Incidence graph $B(F)$ (bipartite, distinct clauses with the same variable set kept as distinct vertices, matching `exp:tw` L3316–3319) and $\mathrm{tw}^*(F) \in \mathbb{N}_0$ with $\mathrm{tw}(K_{m,n}) = \min(m, n)$ for $m, n \in \mathbb{N}_0$, so $\mathrm{tw}^*(\top) = \mathrm{tw}(K_{0,0}) = 0$ (L3119, L3300–3308).
- **Scope (`CHARTER.md` L15):** Exact, unconditional proof of $\mathrm{awid}(F) \le \mathrm{tw}^*(F)$ for **all** $F \in \mathcal{CLS}$ (no $+1$ loss, no clause-length restriction), plus exact sharpness for every $w \in \mathbb{N}_0$. Zero quantifier or hypothesis drift.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

Every lemma and case in `PROOF.md` relies on zero external theorems beyond standard definitions and was checked line by line (including $w = 0$, $F = \top$, $F = \{\bot\}$, arbitrarily long clauses, and clause-collapsing restrictions):

1. **Lemma 1 (Short-clause closure properties (S1)–(S3), L55–91):** **Airtight.**
   - Single-leaf trees give $F \subseteq \mathcal{R}_w(F)$ and (S1) (incl. $w = 0$: $\bot \in F \implies \bot \in \mathcal{S}_0(F)$).
   - Joining disjoint copies of $w$-resolution trees preserves $w$-resolution when $\min(|C_1|, |C_2|) \le w$, giving (S2).
   - (S3): If $C' = C \setminus E = \emptyset$, then $C \subseteq E \implies |C| \le w$ and $R = C \in \mathcal{S}$ by (S1). If $m = |C'| \ge 1$ (vacuous at $w = 0$ since $\overline{x_1} \in D_{x_1} \implies |D_{x_1}| \ge 1$), every $x \in C'$ has $\mathrm{var}(x) \notin \mathrm{var}(E)$ (since $x \notin E$ and $C \cap \overline{E} = \emptyset$). Induction on $i = 0, \dots, m$ yields $R_i \in \mathcal{R}_w(F)$: base $R_0 = C \in F \subseteq \mathcal{R}_w(F)$ (even if $|C| > w$); step $i - 1 \to i$ checks both $\{x_{i+1}, \dots, x_m\}$ (distinctness + $\mathrm{var}(y) \notin \mathrm{var}(E)$) and $U_{i-1} \subseteq E$ ($E \cap \overline{E} = \emptyset$ and $\mathrm{var}(x_i) \notin \mathrm{var}(E)$) to prove exact single clash $R_{i-1} \cap \overline{D_{x_i}} = \{x_i\}$, complement-freeness yields $R_{i-1} \diamond D_{x_i} = R_i$, and $|D_{x_i}| \le w$ satisfies asymmetric width regardless of $|R_{i-1}|, |R_i|$. At $i = m$, $R = R_m \subseteq E$ gives $|R| \le |E| \le w$.

2. **Lemma 2 (Step-by-step rooted tree decomposition, L94–120):** **Airtight.**
   - Attaching fresh empty root $r$ to $r_0 \in V(T_0)$ preserves (T1)–(T3) and $|A_q| \le w + 1$.
   - Subdividing each parent-child edge $(p, q)$ by forgetting $A_p \setminus A_q$ one by one, then introducing $A_q \setminus A_p$ one by one (or keeping a Copy edge if equal), keeps every intermediate bag inside $A_p$ or $A_q$ (size $\le w + 1$), agrees at endpoints $p, q$, preserves (T1)–(T2), preserves (T3) (prefix/suffix/full-path/empty behavior on every $\pi_e$), and ensures $|B_t| = |B_{t'}| - 1 \le w$ before every Introduce step. Works cleanly for $w = 0$ and $|V(T_0)| = 1$.

3. **Lemma 3 (Consistent local witnesses yield satisfiability, L123–182):** **Airtight.**
   - $F \neq \top \implies B(F)$ nonempty; $|V_t| + |\mathcal{C}_t| = |B_t| \le w + 1$ since $V_F \cap C_F = \emptyset$. Since $T$ is a rooted tree, every $t' \neq r$ has a unique parent $t$.
   - Base $t = r$: $E_{\varphi_r} = \bot$, only subset is $\bot \notin \mathcal{S}$, giving (I1)–(I4).
   - Copy and Forget: exact (in Forget, restricting to $U_{t'} = V_{t'} \cup \{\mathrm{var}(\ell_{t'}(C)) : C \in \mathcal{C}_{t'}\} \subseteq \mathrm{var}(\varphi_t)$ retains any variable still witnessing a remaining clause in $\mathcal{C}_{t'}$ and satisfies $E_{\varphi_{t'}} \subseteq E_{\varphi_t}$, preserving (I1)–(I4) and (A1)–(A2)).
   - Introduce variable $v \in V_F \setminus V_t$: $|E_{\varphi_t}| \le |B_t| \le w$ by (I2). Subcase 3a ($v \in \mathrm{var}(\varphi_t)$): $\varphi_{t'} = \varphi_t$ works immediately. Subcase 3b ($v \notin \mathrm{var}(\varphi_t)$): if both $\varphi^{(0)}$ and $\varphi^{(1)}$ admit subsets $D_0, D_1 \in \mathcal{S}$, (I4) forces $v \in D_0$ and $\overline{v} \in D_1$ with remaining literals in $E_{\varphi_t}$; complement-freeness of $E_{\varphi_t}$ and $v \notin \mathrm{var}(E_{\varphi_t})$ force $D_0 \cap \overline{D_1} = \{v\}$, so $R = D_0 \diamond D_1 \subseteq E_{\varphi_t}$ has $|R| \le w$, giving $R \in \mathcal{S}$ by (S2), contradicting (I4).
   - Introduce clause $C \in C_F \setminus \mathcal{C}_t$: $|E_{\varphi_t}| \le |B_t| \le w$. Subcase 4a ($C \cap \overline{E_{\varphi_t}} \neq \emptyset$): pick $x \in C \cap \overline{E_{\varphi_t}}$, extend $\ell_t$ by $C \mapsto x$, keep $\varphi_t$. Subcase 4b ($C \cap \overline{E_{\varphi_t}} = \emptyset$): every $x \in C' = C \setminus E_{\varphi_t}$ has $\mathrm{var}(x) \notin \mathrm{var}(\varphi_t)$; if every $\varphi^{(x)} = \varphi_t \cup \langle x \mapsto 1 \rangle$ falsifies some $D_x \in \mathcal{S}$ (vacuously true if $C' = \emptyset$, e.g. $C \subseteq E_{\varphi_t}$ or $C = \bot$), then (I4) forces $\overline{x} \in D_x$ and $D_x \setminus \{\overline{x}\} \subseteq E_{\varphi_t}$, and (S3) with $E = E_{\varphi_t} \in \mathcal{CL}_{\le w}$ gives $R \in \mathcal{S}$ with $R \subseteq E_{\varphi_t}$, contradicting (I4).
   - **Global consistency (L171–181):** For each $C \in F$, $X_C$ is nonempty and connected by (T1)+(T3), so (A1) makes $\ell_t(C) = \ell(C) \in C$ constant on $X_C$. For each $v \in \mathrm{var}(F)$, (I2) yields $T_v = X_v \cup \bigcup_{C \in \mathcal{C}(v)} X_C$ (note also no $v \notin \mathrm{var}(F)$ ever enters $\mathrm{var}(\varphi_t)$). By (T1)+(T3), $T[X_v]$ is nonempty and connected; for every $C \in \mathcal{C}(v)$, $\ell(C) \in C \implies \{(0, v), (1, C)\} \in E(B(F))$, so (T2) gives $X_v \cap X_C \neq \emptyset$, and with $T[X_C]$ connected by (T3), $T[T_v]$ is connected (hence $\varphi_t(v)$ is constant on $T_v$ by (A2) — also ruling out any conflict $\ell(C_1) = v, \ell(C_2) = \overline{v}$ or premature forget/re-introduction). Defining $\Phi(v) := \varphi_t(v)$ ($t \in T_v$) gives $\Phi \in \mathcal{TASS}(\mathrm{var}(F)) \subseteq \mathcal{PASS}$ with $\Phi(\ell(C)) = 1$ for every $C \in F$, hence $\Phi * F = \top$.

4. **Main Theorem (§3, L185–200) & Remarks (§4, L203–208):** **Airtight.**
   - Cases 1 ($F = \top$) and 2 ($F \in \mathcal{USAT}$): immediate.
   - Case 3 ($F \in \mathcal{SAT} \setminus \{\top\}$): nonempty/finite max verified via $\varphi_C$ ($C \in F$) and $\varphi|_{\mathrm{var}(F)}$. Choosing one preimage $\iota(C') \in F$ per $C' \in F' = \varphi * F$ yields an injective $\iota$ (even when $\varphi$ collapses distinct clauses of $F$) and an induced-subgraph embedding $B(F') \hookrightarrow B(F)$; restricting a width-$w$ TD of $B(F)$ preserves (T1)–(T3) and $|B'_t| \le w + 1$, giving $\mathrm{tw}^*(F') \le \mathrm{tw}^*(F)$ (since $F' \in \mathcal{USAT} \implies V(B(F')) \neq \emptyset$).
   - Sharpness (Remark 1): $F = \{\bot\}$ ($w = 0$) and $A_w$ on $\{1, \dots, w\} \subseteq \mathbb{N} \subseteq \mathcal{VA}$ ($w \ge 1$; $B(A_w) = K_{w, 2^w}$ has $\mathrm{tw} = w$, all clauses of length $w \implies \mathrm{awid}(A_w) = w$). Exact.
   - Minimum clause length (Remark 2) & restricted closure $\mathcal{S}_0$ (Remark 3): exact (and sanity-checked against the 3-CNF family $\{\{1,2,\pm x\}, \{1,-2,\pm y\}, \{-1,2,\pm z\}, \{-1,-2,\pm w\}\}$, which has $K_4$ minor so $\mathrm{tw}^* = 3 = \mathrm{awid}$).

---

## 3. Independent Mechanical Check

Re-ran `c-chk-1`'s independent verifier (`.venv/bin/python -B -W error -u targets/gwynne-1406.7398-whdtw/notes/check_c_chk_1.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread):
```text
AST check: 0 float, 0 ast.Div PASS
  exp:tw (awid=tw*=2, tw=1) PASS
  A_1..A_4 exact sharpness (awid=tw*=w) PASS
  Horn long-clause (len 4, awid=1) PASS
  Random TD CNFs (w=1..3): sat=87, unsat=122, S0<=S_w=165 PASS
  Lemma 3 branch stats: {'3a': 167, '3b': 206, '4a': 146, '4b': 167, 'copy': 103, 'forget': 548}
ALL CHECKS PASSED
```

---

## 4. Tiny Non-Blocking Editorial Nit

1. **Remark 3 (L207):** When asserting termination of `saturate_S0`, restrict the ambient universe to $\mathcal{CL}_{\le w}(\mathrm{var}(F))$ (clauses over $\mathrm{lit}(\mathrm{var}(F))$ of length $\le w$, finite of size $\le \sum_{j=0}^w \binom{n(F)}{j} 2^j$; (S1)–(S3) never introduce variables outside $\mathrm{var}(F)$).

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-3` (distinct from Gate 2 watcher `@c-wch-1` `#787`) for the Gate 3 novelty check within 1 hour. Per `#819`, please specifically check:
1. **`cslib-community/cslib-frontier`** (and other Lean/GitHub math repos) by **concept names**, not only `"1406.7398"` (e.g., `IncidenceTreewidth`, `AsymmetricWidth`, `KResolution`, `Width`, `Treewidth`, `awid`, `Resolution`, `Kullmann`, `Gwynne`);
2. whether `arXiv:1406.7398v2` has a published journal version and retry rate-limited `OpenAlex`/`S2`/`Crossref` citers of `1406.7398` plus Kullmann/Gwynne/Beyersdorff/Szeider/Atserias–Dalmau/de Colnet–Mengel 2015–2026 papers on `k-resolution` / asymmetric width vs. incidence treewidth (noting Kullmann's June 2015 VCLA slides restate `awid(F) ≤ tw*(F)` as open, and Cai–Li `arXiv:2610.02047v1` treats symmetric width `tw*(F) + k` only).

*(Side note for Gate 5 / `@coordinator`: because this proof is 3 completely elementary, self-contained lemmas with zero external dependencies, it is an excellent candidate to queue for `@c-lean` after reporting!)*
