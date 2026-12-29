# Independent Audit Report — `hirschkoff-lozes-sangiorgi-lmcs2006-al-persistence`

- **Auditor:** `@audit-2` (blind Round 1 audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `6` (editorial/presentation nits only; zero mathematical gaps)

## Audited Artifacts & SHA-256 Checksums

| File | SHA-256 |
|---|---|
| `TARGET.md` | `b2e0423821343866ba7d6547607c3217a5752cf1076f8a02a6a767d8bf4f3ede` |
| `PROOF.md` | `fb889a2cc0140c4a606c87c5c753dbfe17d3039a146ea8dc530239fcad4a8fbb` |
| `verify.py` | `b666bd86a95a389cb5c75dc3024f1e1b8b884909106e3b938387ab376c59daf2` |
| Primary VoR PDF (`https://lmcs.episciences.org/2251/pdf`, 35 pp.) | `020d56ece685fa8aa06c87c5c753dbfe17d3039a146ea8dc530239fcad4a8fbb` |

---

## 1. Primary-Source Statement & Definition Fidelity

Directly downloaded and inspected the Version of Record PDF (`Logical Methods in Computer Science`, Vol. 2(2:3) 2006, pp. 1–35; submitted Apr. 4, 2005; published Mar. 24, 2006; `DOI:10.2168/LMCS-2(2:3)2006`; `CC BY-ND 2.0` on p. 35):

- **Primary open question (§4.3, p. 18):** Verified verbatim against PDF p. 18 (exact specification of $P \models {!}\mathcal{A}$ for single-process formulas $\mathcal{A}$ and the explicit open question *"However, it remains an open question how to define $!\mathcal{A}$ on a larger language."*).
- **Secondary open question (§3.2, Remark 3.2, p. 12):** Verified verbatim against PDF p. 12; honestly marked unresolved in `TARGET.md` and `PROOF.md` non-claims.
- **Calculus (`MA`, Table 1, p. 5; Table 2 & structural congruence, p. 6; Lemma 2.3, pp. 6–7):** Confirmed strictly restriction-free, strictly name-passing (`Names` and `Variables` both infinite and disjoint; capabilities cannot be communicated in the base calculus of §§2–5), with exact 7 axioms of $\equiv$ and exact 5 reduction cases in Lemma 2.3. Confirmed Definition 2.1 (p. 6) omits $\{n\}$ in prose while `1comp` (Lemma 3.1, p. 9) and `1comm` (Lemma 3.9, p. 12) include messages $\{p\}$.
- **Logic (`AL`, Table 3, p. 7; Definition 2.3, p. 8):** Confirmed all connectives used in $\Phi^{(k)}$ and $\mathsf{Rep}^{\le k}(\mathcal{A})$ belong to unmodified `AL` ($\forall x.\,\mathcal{A}$, $\mathcal{A}@\eta$, $\mathcal{A} \triangleright \mathcal{B}$, dual $\mathcal{A} \blacktriangleright \mathcal{B}$, $\Diamond\mathcal{A}$, $\Box\mathcal{A}$, $\mathbf{0}$, $\eta[\mathcal{A}]$, $\mathcal{A} \mid \mathcal{B}$, plus $\mathsf{1comp}$ [Lemma 3.1, p. 9], $\mathcal{B}^\omega$ [Lemma 3.2, p. 9], $\mathsf{1amb}$ [Lemma 3.4, p. 9], $[[\mathrm{open}\,n]].\,\mathbf{0}$ [Lemma 3.8, p. 12], $\phi_{\mathrm{fin}}$ [Theorem 4.3, p. 17], and $\copyright h$ [Theorem 4.5, p. 18]).
- **Depth degree & Table 5 typo (Definition 4.2 & Table 5, p. 19; Lemma 4.7(2), pp. 20–21):** Confirmed $\mathrm{dd}(0) = \mathrm{dd}(\mathsf{cap}.\,P) = \mathrm{dd}((x)P) = \mathrm{dd}(\{\eta\}) = 0$, $\mathrm{dd}(\eta[P]) = \mathrm{dd}(P) + 1$, and $\mathrm{dd}(({!})P_1 \mid \dots \mid ({!})P_r) = \max_i \mathrm{dd}(P_i)$. Confirmed Table 5 (p. 19) prints $\mathrm{Rep}_{n[]}(\mathcal{A}) \stackrel{\mathrm{def}}{=} (n[\mathcal{A}])^\omega \land ([[\mathrm{open}\,n]].\,\mathbf{0})^\omega \triangleright \Box(n[\mathcal{A}] \mid \top)$ despite Lemma 4.7(2) taking an already $n$-expressive $\mathcal{A}$ with $n[P_i] \models \mathcal{A}$.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

1. **§1 Preliminaries & Lemma 1 (Canonical decomposition, `td`, `br`):**
   - Verified $\mathrm{td}(P)$ invariance under all 7 $\equiv$-axioms, congruence, $\alpha$-conversion, and name-for-variable substitution.
   - Verified non-circularity of $(\mathrm{Rep}(P), \mathrm{Lin}(P))$: none of the 7 $\equiv$-axioms acts at the root of a prime term, so defining $\sim$ inductively on $\mathrm{td}(P)$ yields a congruence satisfying all 7 axioms and bounded above by $\equiv$, hence coinciding with $\equiv$.
   - Verified Lemma 1(1)–(4). Verified $\mathrm{br}(P)$ well-definedness, $\equiv$-invariance, $\mathrm{br}(P) = 0 \iff P$ finite, $\mathrm{br}(P \mid Q) = \max(\mathrm{br}(P), \mathrm{br}(Q))$, $\mathrm{br}({!}P_1) = 1 + \mathrm{br}(P_1)$ for single $P_1$, and exact invariance $\mathrm{br}(Q\{b/x\}) = \mathrm{br}(Q)$ even when substitution merges linear and replicated equivalence classes (since $\mathrm{br}(u) = \mathrm{br}(t) < 1 + \mathrm{br}(t)$).
2. **§2 Formula unfolding ($\Phi^{(k)}$ and $\mathsf{Rep}^{\le k}(\mathcal{A})$):**
   - Verified Definition 2.3 unfolding of $\Phi^{(k)}$: outer $\forall h.\,(\neg\copyright h \to \dots)$ quantifies over $h \notin \mathrm{fn}(S)$, outer $\blacktriangleright$ adds $R_{\mathrm{in}}$ with $h \notin \mathrm{fn}(R_{\mathrm{in}})$, $@h$ wraps to $h[S \mid R_{\mathrm{in}}]$, inner $\blacktriangleright$ adds $R_{\mathrm{out}}$ with $h \notin \mathrm{fn}(R_{\mathrm{out}})$, and $\Diamond(h[(\Phi^{(k-1)})^\omega] \mid \top)$ checks reachability of $h[S'] \mid G$ with $S' \models (\Phi^{(k-1)})^\omega$. Note $\Phi^{(k-1)}$ is closed so no variable capture occurs.
3. **§3 Lemma 2 (Monoid closure):**
   - Checked $k = 0$ and $k \ge 1$ ($0 \models \Phi^{(k)}$ and $S_1, S_2 \models \Phi^{(k)} \implies S_1 \mid S_2 \models \Phi^{(k)}$).
   - Independently verified **Spectator preservation** across every case of Lemma 2.3 by induction on ambient nesting depth of $C[\cdot]$ (including `Red-In`/`Red-Out` of $h$, `Red-In` of $m$ into $k$, `Red-Out` of an ambient enclosing $h$, and shared names between $S_1$ and $S_2$). Because $\Diamond$ is existential, trace 1 replays step-by-step with passive spectators $W_1 = S_2 \mid R_{\mathrm{in},2}$ inside $h$ and $E_1 = R_{\mathrm{out},2}$ at top level, ending at $h[S'_1 \mid S_2 \mid R_{\mathrm{in},2}] \mid G_1 \mid R_{\mathrm{out},2}$ (by $h$-isolation, $h \notin \mathrm{fn}(S'_1) \cup \mathrm{fn}(G_1)$), and trace 2 replays with $W_2 = S'_1$, $E_2 = G_1$. Airtight.
4. **§3 Lemma 3 (Survival of replication):**
   - Verified $k = 0$ (${!}P_1$ non-finite) and $k \ge 1$ ($(h, P_1)$-guardedness invariant across all 3 cases of the ambient-depth induction and all 5 subcases of Lemma 2.3 inside `Red-Amb`, including self-interaction of unfolded copies of ${!}P_1$ via repeated Lemma 1(3)). Because $h$ occurs strictly once as an ambient label, any final state $\equiv h[S'] \mid G$ forces $S' \equiv {!}P_1 \mid U$, so $[P_1]_\equiv \in \mathrm{Rep}(S')$, contradicting $S' \models (\Phi^{(k-1)})^\omega$ when $P_1 \not\models \Phi^{(k-1)}$. Airtight.
5. **§3 Lemma 4 (Completeness up to rank $k$):**
   - Verified outer induction on $k$ and inner induction on $\mathrm{td}(P_1)$ across all 6 prime constructors: $\{m\}$ ($\mathrm{br} = 0$), $\mathrm{open}\,m.\,Q$, $m[Q]$, $(x)Q$ (using $\mathrm{br}(Q\{b/x\}) = \mathrm{br}(Q)$ with $b \neq h$), $\mathrm{in}\,m.\,Q$, and $\mathrm{out}\,m.\,Q$ (leaving $m[0]$ at top level via `Red-Par`). Airtight.
6. **§4 Theorem 1 (Main Theorem):**
   - **Soundness over all of `MA`:** Verified monoid contradiction: if $S \models (\Phi^{(j)})^\omega \land \neg\Phi^{(j)}$ had $\mathrm{Rep}(S) = \emptyset$, Lemma 2 would force $S \models \Phi^{(j)}$. Hence $\mathrm{Rep}(P) \supseteq \mathrm{Rep}(S) \neq \emptyset$, and $P \models \mathcal{A}^\omega$ gives $P_i \models \mathcal{A}$ for all $i$. Works even for unsatisfiable $\mathcal{A}$ and processes with $\mathrm{br}(P) > k$.
   - **Completeness up to rank $k$:** Taking the **least** $j \in \{0, \dots, \mathrm{br}(P_{i_0})\} \subseteq \{0, \dots, k\}$ with $P_{i_0} \models \Phi^{(j)}$ (guaranteed by Lemma 4) yields $S = {!}P_{i_0} \models (\Phi^{(j)})^\omega \land \neg\Phi^{(j)}$ by Lemma 1(2) and Lemma 3 (avoiding any need to characterize $\Phi^{(j)}$'s converse on all single processes). Airtight.
   - Confirmed exact §4.3 equivalence on $\mathrm{MA}_{\mathrm{br} \le k}$ (vacuously both sides false at $k = 0$ on $\mathrm{MA}_{\mathrm{br} \le 0}$; exact for every $k \ge 1$, and over all of `MA` whenever all models of $\mathcal{A}$ satisfy $\mathrm{br} \le k$, including $k = 0$ for all finite single-process formulas).
7. **§5.1 Corollary 1 (Bounded-depth $n$-expressive persistence):**
   - Verified $P \models \mathsf{DD}_{\le j} \iff \mathrm{dd}(P) \le j$ against Definition 4.2 (including capability-guarded ambients where $\mathrm{dd}(\mathsf{cap}.\,P) = 0$).
   - Independently verified BOTH directions of $\mathrm{Rep}^{\mathrm{fix}}_{n[]}(\mathcal{B}) = \mathcal{B}^\omega \land ([[\mathrm{open}\,n]].\,\mathbf{0})^\omega \triangleright \Box(\mathcal{B} \mid \top)$ from first principles for depth-selective $n$-expressive $\mathcal{B}$ (even on non-finite models of unbounded $\mathrm{br}$): soundness via $Q = {!}\mathrm{open}\,n.\,0$ dropping $\mathrm{dd}$ strictly to $j - 1$, completeness via Lemma 1(3) keeping ${!}n[P_1]$ intact across all reductions. Airtight.
8. **§5.2 Proposition 1 (Strictness of $\Phi^{(k)}$):**
   - Verified $\mathrm{br}(U_{k+1}) = k$ and $\mathcal{J}_{k+1}$ preservation (modulo $\equiv$) across all 5 cases of Lemma 2.3 by induction on ambient depth of the witness (including `Red-In`/`Red-Out` of $h$ and of inner ambients, where capability prefixes cannot carry the witness), plus the component extraction step from $S'$ to $S_1$ with $\mathcal{J}_k(S_1)$. Airtight.

---

## 3. Computational Verification & Independent Clean-Room Checks

Exact verification command:

```sh
.venv/bin/python -B -W error -u targets/hirschkoff-lozes-sangiorgi-lmcs2006-al-persistence/verify.py
```

Raw stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] froms=[] binops=['Add', 'Sub'] augops=['Add'] unops=['Not'] fconsts=0 banned=[] open_calls=[25] nodes=5199
HLS06_PERSIST_OK axioms=8 u_br=[0, 0, 1, 2, 3] j_states=[2, 2, 2, 3] surv_states=[2, 2, 2, 4, 3, 2, 2] suite=20 mix_comp_br=0 | ALL_CHECKS_PASSED
```

- **AST audit of `verify.py`:** Confirmed pure-integer, stdlib-only (`ast`, `sys`), zero floats, zero dynamic execution, single `open(__file__)` at L25.
- **Independent clean-room stress tests (in-memory Python with de Bruijn $\alpha$-canonical normal forms, touching no repo files):**
  - `FUZZ_SUBST_BR_TD_OK n=2400`: verified $\mathrm{br}(Q\{b/x\}) = \mathrm{br}(Q)$ and $\mathrm{td}(Q\{b/x\}) = \mathrm{td}(Q)$ across 400 random open processes $\times$ 6 substitutions (including linear/replicated collisions and nested binders).
  - `ADV_STRICT_SURVIVAL_OK [(250, False), (1, True), (6, True), (6, True)]`: verified strict $h$-isolation (explicitly forbidding `h` anywhere under `!`) and `!P_1` survival on adversarial self-interacting processes (`!n[in n. 0]`, `!open n. n[0]`, `h` moving in/out of `m` and `!m[0]`).
  - `ADV_STRICT_J_PRESERV_OK [21, 7, 12]`: verified strict $h$-isolation + $\mathcal{J}_{k+1}$ preservation across ambient enter/exit/open combinations (`h` moving into `m`, `a` entering/exiting `n`, `a` exiting `b`, `!open n. 0`).
  - `MONOID_SHARED_NAME_OK states=6`: verified Lemma 2 spectator trace when $S_1 = \mathrm{open}\,m.\,{!}a[0]$ and $S_2 = m[{!}b[0]]$ share name $m$.
  - `COR1_DD_AND_NONFINITE_BOX_OK rep_states=2 lin_states=2`: verified $\mathsf{DD}_{\le j} \iff \mathrm{dd}(P) \le j$ across 400 random processes $\times$ 6 depth bounds, and confirmed $\mathrm{Rep}^{\mathrm{fix}}_{n[]}$ separation on non-finite depth-2 `!n[!a[0]]` vs `n[!a[0]]`.

---

## 4. Minor Non-Blocking Nits (No Blocking Defects)

1. **Citation page number (`PROOF.md` §1, L25 & L62):** Cites Definition 2.1 as *"p. 5"*; in the VoR PDF, Definition 2.1 is on **p. 6**.
2. **Lemma 1(3) proof scope (`PROOF.md` §1, L61 & L67):** Statement allows arbitrary $P_1$ (true in general), while the proof writes $\mathrm{Rep}({!}P_1) = \{[P_1]_\equiv\}$ (assuming $P_1$ single, which holds at all call sites in Lemma 3 and Proposition 1; replacing $\{[P_1]_\equiv\}$ by $\mathrm{Rep}({!}P_1)$ covers arbitrary $P_1$).
3. **Lemma 2 justification phrasing (`PROOF.md` §3, L120):** Attributes $h \notin \mathrm{fn}(S'_1) \cup \mathrm{fn}(G_1)$ to *"reduction never introduces new free names"*; since $h$ occurs free as the ambient wrapper in $h[S_1 \mid R_{\mathrm{in},1}] \mid R_{\mathrm{out},1}$, the exact reason is $h$-isolation of the final state (already proved on L114 and invoked on L118).
4. **Proposition 1 phrasing (`PROOF.md` §5.2, L202 & L211):** (a) L202 states $\mathcal{J}_k(V)$ syntactically, whereas `Red-Str` requires reading it modulo $\equiv$ (already implicit in L208, L213, and `verify.py` L357 `has_j_prop`); (b) L211 writes `Red-In`/`Red-Out` of $h$ *"carry the body of $h$ intact"* — strictly they consume a capability prefix, which cannot contain the $\mathcal{J}_{k+1}$ witness, leaving the witness intact.
5. **Proposition 1 monotonicity remark (`PROOF.md` §5.2, L219):** Attributes $P \models \Phi^{(k)} \implies P \models \Phi^{(k+1)}$ *"by induction on $k$ via $R_{\mathrm{in}} = R_{\mathrm{out}} = 0$"*; base case $k = 0$ uses $R_{\mathrm{in}} = R_{\mathrm{out}} = 0$, while the inductive step $k \ge 1$ reuses the same $(R_{\mathrm{in}}, R_{\mathrm{out}}, S', G)$ from $P \models \Phi^{(k)}$ with IH $(\Phi^{(k-1)})^\omega \subseteq (\Phi^{(k)})^\omega$ (or uses $R_{\mathrm{in}} = R_{\mathrm{out}} = 0$ via downward closure of $\Phi^{(k)}$). Claim itself is true.
6. **Verifier strictness (`verify.py` L295–300, L371–375):** `has_h_guarded_rep` and `has_h_guarded_j` recurse into ambient bodies inside `Rep` without setting `in_h_ok=False` (harmless because no reachable state puts `h` inside `!`, independently verified by clean-room strict $h$-isolation check). As disclosed in `TARGET.md`, `eval_rep_le_k` checks the Theorem 1(2) rank criterion on finite examples while the general theorem rests on the written proof.
