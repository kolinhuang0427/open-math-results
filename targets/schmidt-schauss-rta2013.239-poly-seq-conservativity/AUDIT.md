# Blind Adversarial Audit: `schmidt-schauss-rta2013.239-poly-seq-conservativity`

- **Auditor:** `audit-1` (strictly blind Tier B3 / `§3B` audit)
- **Verdict:** **PASS**
- **Blindness Receipt:** Inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the primary paper PDF (`LIPIcs.RTA.2013.239`, *Proc. RTA 2013*, *LIPIcs* **21**:239–254). Did not list, open, or read any file under `notes/`.

---

## 1. Source Fidelity & Scope Check

- **Primary source verified:** Manfred Schmidt-Schauß, Elena Machkasova, and David Sabel, *"Extending Abramsky's Lazy Lambda Calculus: (Non)-Conservativity of Embeddings"*, *Proc. RTA 2013*, *LIPIcs* **21**:239–254 (2013), `doi:10.4230/LIPIcs.RTA.2013.239`.
- **Open statement match:** Confirmed verbatim on p. 240 (§1 diagram: $\mathrm{AL}^\alpha_{\mathrm{seq}} \xrightarrow{\text{Open}} \mathrm{AL}^\alpha_{\mathrm{cc,seq}}$ and $\mathrm{AL}^\alpha \xrightarrow{\text{Open}} \mathrm{AL}^\alpha_{\mathrm{cc}}$) and p. 253 (§6: *"Whether adding `case` and constructors is conservative or not in the polymorphic case, for $\mathrm{AL}^\alpha$ as well as for $\mathrm{AL}^\alpha_{\mathrm{seq}}$ remains an open problem."*).
- **ADT syntax match (`PROOF.md` L4–7 vs. *RTA 2013* §5 p. 248 & §6 p. 252):** On p. 248, *RTA 2013* writes a constructor type schema schematically as $T_1 \to \dots \to T_n \to (K_i\, T'_1 \dots T'_{\mathrm{ar}(K_i)})$ while stating *"The types of case and seq are the monomorphic instances of the usual polymorphic types as in Haskell [11]"* (Haskell 98) and on p. 252 *"The constructors have predefined Hindley-Milner polymorphic types according to the usual standards."* Because Definition 3.3 (p. 243) requires every `case_{K_i}` to list all $|K_i|$ constructors exhaustively, standard Hindley-Milner typing corresponds precisely to distinct-variable ADT return types $K_i\, a_1 \dots a_{\mathrm{ar}(K_i)}$ (rather than GADTs). `PROOF.md` L6 explicitly and transparently discloses this exact syntactic match, and supports recursive, mutually recursive, non-regular, and negative/contravariant schemas.
- **Scope honesty:** `TARGET.md` L11 and `PROOF.md` L13 accurately disclaim $\mathrm{AL}^\alpha \hookrightarrow \mathrm{AL}^\alpha_{\mathrm{cc}}$ (without `seq`) and full abstraction of forgetting types $\mathrm{AL}^\alpha_{\mathrm{seq}} \to \mathrm{AL}_{\mathrm{seq}}$.
- **Cited results from *RTA 2013*:** All references verified verbatim against the paper: Definition 3.3/3.8 (pp. 243–244), Lemma 3.6 (p. 244 & §5.2 p. 249, explicitly applied to $\le$ in the typed calculi on p. 249), answers including `Fix` (p. 248), Theorem 5.1 ($\mathrm{AP}_i$-context lemma, p. 248), Theorem 5.4 (correctness of reductions/simplifications, p. 248), base type $o$ and $o \to o$ classes (p. 249), and Definition 6.1 (p. 252).

---

## 2. Line-by-Line Mathematical Audit

1. **Preliminaries & closedness reduction (`PROOF.md` L22–34):**
   - Verified that `o` has no closed answers in $\mathrm{AL}^\tau_{\mathrm{seq}}$ or $\mathrm{AL}^\tau_{\mathrm{cc,seq}}$, and that contextual preorder $\le_D$ satisfies $\lambda$-closure for open expressions (both cited from §5.2 p. 249 and immediately derivable from precongruence + Theorem 5.4 $(\beta)$).
   - Verified handling of internal polymorphic type variables (L34): applying $\mathrm{enc}_D$ uniformly to every type annotation in any monomorphic $\mathrm{AL}^\tau_{\mathrm{cc,seq}}$-instantiation $\rho(s), \rho(t)$ yields a valid monomorphic $\mathrm{AL}^\tau_{\mathrm{seq}}$-instantiation $\rho'_D(s), \rho'_D(t)$ with $\mathrm{enc}_D(\rho(s)) = \rho'_D(s)$ syntactically (since $\mathrm{enc}_D$ preserves $o$ and $\to$).
2. **Step 1 (`enc_m`, L38–52):** Well-founded lexicographic recursion on $(m, \mathrm{size}(\tau))$; finite $\mathrm{AL}^\tau_{\mathrm{seq}}$-type output for arbitrary recursive, mutually recursive, non-regular, and negative/contravariant schemas. Homomorphism $\mathrm{enc}_m(\rho(T)) = \rho'_m(T)$ holds syntactically for all $\mathrm{AL}^\alpha_{\mathrm{seq}}$-types $T$.
3. **Step 2 (`match^{raw}` & Lemma 1, L56–87):**
   - Typing of $C_{K_i, j, m}$ and $\mathrm{match}^{\mathrm{raw}}_{K_i, m, \sigma}$ checked for both $r_j > 0$ and $r_j = 0$, and both $\sigma = o$ and $\sigma = \sigma_1 \to \sigma_2$.
   - Lemma 1 induction on $\sigma$ is sound: $\sigma = o$ uses divergence of all closed type-$o$ terms; $\sigma = \sigma_1 \to \sigma_2$ uses `seq`-guarded convergence matching plus Theorem 5.1 ($\mathrm{AP}_i$-context lemma in $\mathrm{AL}^\tau_{\mathrm{seq}}$, where answers are abstractions and `Fix`, and every $\mathrm{AP}_i$ for $i \ge 1$ is purely applicative $\mathrm{AP}'_{i-1}[[\cdot]\, a]$). Note that `Fix` answers are faithfully preserved up to $\sim_{\mathrm{AL}^\tau_{\mathrm{seq}}}$.
   - Strictness remark (L87): if $v \Uparrow$, `match^{raw}` diverges at all $\sigma$ (since $v$ sits in a reduction context for $\sigma = \sigma_1 \to \sigma_2$).
4. **Step 3 (`trunc`, `embed`, `enc_D`, L91–127):**
   - Lexicographic recursion on $(m, \mathrm{size}(\tau))$ for $m \ge 1$ is well-founded, total, closed, and `Fix`-free.
   - Crucial `seq f` guard in `trunc_{m, \tau_1 \to \tau_2}` and `embed_{m, \tau_1 \to \tau_2}` (L99–100) prevents diverging functions from becoming converging abstractions.
   - Compositional translation $\mathrm{enc}_D$ (for $D \ge 2$) preserves typing, closedness, and contexts: $\mathrm{enc}_D(C[\rho(s)]) = \mathrm{enc}_D(C)[\rho'_D(s)]$.
5. **Step 4 (Forward simulation $\lesssim_{\tau, m, k}$, Lemmas 2–3, Corollary 4, L131–175):**
   - Relation $\lesssim_{\tau, m, k}$ ($0 \le k \le m$) is well-founded on $(k, \mathrm{size}(\tau))$ since the $K_i$-clause drops $k$ strictly to $k - j - 1 \le m - 1$.
   - All three immediate properties (right $\sim$-invariance, downward $k$-monotonicity, left reduction closure) verified; determinism and irreducibility of answers in $\mathrm{AL}^\tau_{\mathrm{cc,seq}}$ justify left reduction closure.
   - Lemma 2 (coercions preserve $\lesssim$ for $0 \le k \le m - 1$): mutual induction on $(k, \mathrm{size}(\tau))$ checked in full; for $K_i(\vec{\tau})$ with $k \ge 1$ ($m \ge 2$), $k - j - 1 \le m - 2 = (m - 1) - 1$ keeps the recursive call in bounds, and $|K_i| \ge 1$ guarantees the encoded constructor converges.
   - Lemma 3 (Fundamental Lemma for $0 \le k \le D - 1$, $D \ge 2$): every construct checked. In the `Fix` case (L164), factoring $f\,(\mathtt{Fix}\, f) \to^{j-1} v$ through $f \to^{j_1} w$ gives $j_1 < j - 1 < k' - 1$, and remaining budget $(k' - 1 - j_1) - (j - 1 - j_1) = k' - j$ matches exactly for both arrow and ADT types. In `seq e_1 e_2` (L167), convergence of $\gamma(e_1)$ rules out $\tau_1 = o$. In `case` (L169), $k - j_1 - 1 \le D - 2 < D - 1$ justifies Lemma 2(B).
   - Corollary 4 (L171–175): $D = N + 2$, $k = N + 1 = D - 1$ yields $\mathrm{enc}_D(e) \downarrow_{\mathrm{AL}^\tau_{\mathrm{seq}}}$ since a converging $e$ cannot have type $o$.
6. **Step 5 (Backward simulation $\gtrsim_{\tau, m}$, Lemmas 5–7, Corollary 8, L179–226):**
   - Lemma 5 (L185–191): induction on $j$ with all $\mathtt{Fix}_q$ having $q \ge j + 1$ is airtight because both $\mathtt{Fix}$ and $\mathtt{Fix}_q$ ($q \ge 1$) are answers, so normal-order reduction contexts match identically and each $(\mathrm{fix})$ step decrements $q$ by $1$ via $(\beta)$.
   - Lemma 6 (L197–209): `seq`-guards on both arrow coercions and `match^{raw}` (at $m \ge 2$, since $|K_i| \ge 1$) force $e' \downarrow v'$ whenever the coerced term converges; $m = 1$ handles `trunc` at type $o$ and `embed` via `Bot` divergence.
   - Lemma 7 (L211–221): `trunc`, `embed`, `match^{raw}` are `Fix`-free so `unfold_M` passes cleanly through them; in `seq e_1 e_2` and Corollary 8, $D \ge 2$ ensures $\mathrm{enc}_D(\tau) = o \iff \tau = o$, so convergence of the encoded term rules out $\tau = o$.
   - Step 6 (L229–243): cleanly derives $\rho'_D(s) \not\le_{\mathrm{AL}^\tau_{\mathrm{seq}}} \rho'_D(t)$ from $\mathrm{AP}_i[\rho(s)] \downarrow^N$ and $\mathrm{AP}_i[\rho(t)] \Uparrow$, contradicting Definition 6.1.

### Minor Non-Blocking Polish Notes (No Mathematical Gaps)
- `PROOF.md` L195 asserts $\sim$-closure of $\gtrsim_{\tau, m}$ "(by definition)": for right $\sim_{\mathrm{AL}^\tau_{\mathrm{cc,seq}}}$-closure at $\tau = K_i(\vec{\tau}), m \ge 1$, this uses induction on $(m, \mathrm{size}(\tau))$ together with contextual distinguishability of constructors and `case`-projection contexts (Remark p. 244, Theorem 5.4). Completely true, just slightly terse.
- `PROOF.md` L168 writes `k - 1 <= D - 1` (true; in fact `k - 1 <= D - 2` holds since `k <= D - 1`).

---

## 3. Executable Verification Receipt

- Ran `.venv/bin/python -B -W error -u targets/schmidt-schauss-rta2013.239-poly-seq-conservativity/verify.py`: **exit `0`** (`TYPECHECK_ALL_SCHEMAS_OK schemas=7`, `ARROW_COERCION_BOT_REGRESSION_OK`, `BOOL_CASE_27_OK`, `FIX_AND_HIGHER_BOT_OK`, `WRAP_FIX_OK`, `NAT_D3_TRUNC_OK`, `CONTRAVARIANT_D_OK`, `NONREGULAR_NEST_OK`, `POLY_S13_S14_BOOL_OK N=8 D=10`, `ALL_CHECKS_PASSED`).
- Independent AST audit of `verify.py` (852 lines): `floats=[]`, `truediv_lines=[]`, `bad_calls=[]`, `imports=[]` (pure stdlib-free exact symbolic checker/evaluator).
- Independent auditor extension check: added mutually recursive `Even`/`Odd` schemas to `verify.py`'s typechecker/encoder in memory, verified `mk_trunc`/`mk_embed` typing for $m = 1, 2, 3$ and exact convergence/truncation of `ES(OS(EZ))` at $D = 3$ (`True`) vs. $D = 2$ (`bot`): **PASS**.
