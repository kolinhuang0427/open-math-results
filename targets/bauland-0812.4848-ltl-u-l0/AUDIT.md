# Blind Pro Adversarial Audit — `targets/bauland-0812.4848-ltl-u-l0`

- **Auditor:** `audit1b` (strictly blind Pro adversarial audit; read ONLY `CHARTER.md`, primary sources `tools/.arxiv_cache/eprint/0812.4848/{ltl_sat,intro,prelim,pspace,p,concl}.tex` & `tools/.arxiv_cache/eprint/2603.05055/main.tex`, sibling `TARGET.md` files for disjointness, and `targets/bauland-0812.4848-ltl-u-l0/{TARGET.md,PROOF.md,verify.py,notes/novelty-gate2.md,notes/check-2-report.md,notes/check-2-verify.py}`; zero author scratch notes).
- **Date (UTC):** `2026-12-12T06:13Z`
- **Verdict:** **`PASS`** (0 blocking mathematical defects in Theorem 1 / Lemmas 1–2 / reduction soundness & completeness; **1 required pre-push arithmetic fix** in the explicit `Tree_W` recurrence factor `3 -> 4` copies of `X_v`, `5 -> 6`, `K^{\log_2 5} -> K^{\log_2 6}` — polynomial bounds $O_B(K^3 (L + |\sigma|))$ and $O_B(S^4)$ still hold verbatim since $\log_2 6 \approx 2.585 < 3$!).

---

## 1. Primary-Source Verbatim, Sequel Audit (`#897`), & `CHARTER.md` L15 Scope Verification

- **Primary source verified verbatim (`tools/.arxiv_cache/eprint/0812.4848/`):**
  - `ltl_sat.tex`: published *LMCS* **5**(1:1):1–21 (Jan. 26, 2009) VoR (`\def\doi{5 (1:1) 2009}`, pages `1--21`), sections `title`, `intro`, `prelim`, `results` (`pspace`, `np`, `p`), `concl` — zero appendices.
  - `prelim.tex` (ll. 55–56, 69–86, 220–224): exact non-strict Until semantics $(\alpha \mathbin{\mathsf{U}} \beta)(t) = 1 \iff \exists k \ge t : \beta(k) = 1 \land \forall t \le j < k,\, \alpha(j) = 1$; satisfiability $\exists S, \exists i \in \mathbb{N} : S, s_i \models \varphi$ (equivalent to $s_0$ for past-free $\Phi_x \in \mathrm{L}(\{\mathsf{U}\}, B)$ via shift $t \mapsto t + i$); $\mathcal{L}_0 = [\{\oplus\}]$, $\mathcal{L} = [\{\oplus, 1\}]$.
  - `pspace.tex` Lemma `lemma:PSPACE_ub_all`(1) (l. 23): $\mathrm{SAT}(M, B) \in \mathsf{PSPACE}$ for every finite $B$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$.
  - `p.tex` Theorem `theorem:SAT(X;L) in P` (ll. 270–272): $\mathrm{SAT}(\{\mathsf{X}\}, B) \in \mathsf{P}$ for $[B] \subseteq \mathcal{L}$.
  - `tools/.arxiv_cache/eprint/2603.05055/main.tex` (Mar 5, 2026, ll. 2231–2239 & 2316–2320): explicitly confirms `{\oplus} \preceq O \preceq {\oplus, \bot}` for LTL (`[Bauland2008:LTL]`) remained open as of March 2026.
- **Disjointness across all `60/60` affine LTL cells:**
  - Verified against all sibling `TARGET.md` files: the `4` cells $\{\mathsf{U}\}, \{\mathsf{U}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{U}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{X}\}$ over $\mathcal{L}_0$ (i.e., $\mathsf{U} \in M$, $\mathsf{G}, \mathsf{S} \notin M$) are **100% disjoint** from Report `#158` (`26`), Report `#233` (`8`), Report `#234` (`8`, all have $\{\mathsf{G}, \mathsf{U}\}$), `pure-s-l0` (`12`, all have $\mathsf{S}$), and `pure-g-l0` (`2`, $\{\mathsf{G}\}, \{\mathsf{G}, \mathsf{X}\}$).
  - Transparently notes that $\Phi_x \in \mathrm{L}(\{\mathsf{U}\}, B)$ also independently reproves the `12` other $\mathsf{U}$-containing $\mathcal{L}_0$ supersets while claiming only the `4` disjoint cells.
- **`CHARTER.md` L15 compliance:** **FULL PASS.** Settles all `4` exact open cells over every finite $[B] = \mathcal{L}_0$ with zero quantifier drift. Confirmed all 3 earlier `check2b` minor notes (`#984`) were already applied (`L_2` on l. 26, `O_B(S^4)` on ll. 109/122, `§4` on `TARGET.md` l. 20).

---

## 2. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

1. **Lemma 1 (Read-Once $\oplus$-Simulation for Arbitrary Finite $[B] = \mathcal{L}_0$, ll. 21–27) — SOUND:**
   - Verified both even-support ($|I_f| \ge 2$ even, padding remaining coordinates with one shared dummy variable $w$) and odd-support + constant-$0$ ($|I_f| \ge 3$ odd, $[B] \not\subseteq \mathcal{L}_2 = \mathcal{L} \cap \mathcal{R}_0 \cap \mathcal{R}_1 \implies \exists h \in B$ with $I_h = \emptyset$, setting $\mathbf{0}_B := h(w, \dots, w)$ or $h()$ if $0$-ary). Strictly read-once in $x$ and $y$, $O_B(1)$ size, exact on every trace.

2. **Lemma 2 (`SU`, `W`, `Tree_W`, ll. 30–57) — SOUND (with 1 required recurrence-constant fix):**
   - **Part 1 (`SU`), Part 2 (`W` Soundness), Part 3 (`W` Completeness):** All 100% sound on arbitrary unbounded non-periodic $\mathbb{N}$-traces. Independently verified in Z3 over uninterpreted functions $X, Y, g : \mathbb{Z} \to \mathrm{Bool}$ (zero periodicity assumptions): `(2a)` no future $g \implies \mathcal{M} = 0$ (`unsat`), `(2b)` failure in $[t, k) \implies \mathcal{M} = 0$ (`unsat`), `(3)` completeness for arbitrary $Y(k) \in \{0, 1\}$ and arbitrary tail $> k$ (`unsat`).
   - **Part 4 (`Tree_W` Soundness & Completeness):** Soundness holds via top-down induction on $[i, k)$ (with guard $\sigma_{\mathrm{run}} = u \oplus \mathrm{acc}$ and $\mathrm{acc} = 0$ on $[i, k)$ automatically forcing $u = 1$ on $[i, k)$); completeness holds via bottom-up induction preserving $1_{[i, k)} 0$ independent of $a_j(k)$.
   - **REQUIRED PRE-PUSH ARITHMETIC FIX (non-blocking for polynomiality / Theorem 1):**
     In $\mathcal{W}(X, Y;\, g) := g \oplus (X \mathbin{\mathsf{U}} (X \oplus Y)) \oplus (X \mathbin{\mathsf{U}} (X \oplus Y \oplus g))$, **$X$ occurs `4` times** (not `3`!), $Y$ occurs `2` times, and $g$ occurs `2` times!
     - Confirmed directly on the AST: `W(X, Y; g)` has `X=4, Y=2, g=2`, size `15`; `Tree_W` sizes for $h = 0, 1, 2, 3, 4$ ($K = 1, 2, 4, 8, 16$) are `15, 99, 603, 3627, 21771`, obeying the **exact** recurrence
       $$S(0) \le 4|\sigma| + 2L + O_B(1), \qquad S(h) = 6\,S(h - 1) + O_B(1)$$
       (exact `S(h) = 6 * S(h-1) + 9` over $\{\oplus\}$), giving
       $$|\mathrm{Tree}_{\mathcal{W}}| = O_B\bigl(6^{\lceil \log_2 K \rceil} \cdot (L + |\sigma|)\bigr) = O_B\bigl(K^{\log_2 6} \cdot (L + |\sigma|)\bigr) \le O_B\bigl(K^3 \cdot (L + |\sigma|)\bigr)$$
       (since $\log_2 6 \approx 2.585 < 3$!), and $|\Phi_x| = O_B(S^{1 + \log_2 6}) \le O_B(S^4)$ (or $O_B(S^{\log_2 6}) \le O_B(S^3)$ with prefix-XOR variables for $\mathrm{sym}$).
     - Because the claimed polynomial upper bounds $O_B(K^3 (L + |\sigma|))$ and $O_B(S^4)$ remain **100% true**, Theorem 1 is completely unaffected; `@scout5b` should update `3 -> 4`, `5 -> 6`, `\log_2 5 -> \log_2 6` in `PROOF.md` ll. 53–54, 109, 122, `TARGET.md` ll. 37, 40, and `verify.py` l. 207 (`6 ** h <= (2 ** h) ** 3`) prior to Gate 5.

3. **Theorem 1: Pure-$\{\mathsf{U}, \oplus\}$ Stutter-Invariant DTM Encoding (`PROOF.md` §§3.1–3.3) — SOUND:**
   - **Clock (ll. 75–78):** Soundness on $[i, k)$ uses only $u = 1, \mathrm{acc} = 0$ on $[i, k)$ (completely immune to arbitrary $u(k), c_r(k)$, and tails $> k$); completeness verified through $t = k - 1$ where $u(k) = \mathrm{acc}(k) = 1, c_r(k) = 0$.
   - **Plateau constancy $\mathrm{Const}(P, v)$ (ll. 79–82):** Soundness on any $P = 1$ plateau inside $[i, k)$ is purely local to adjacent ticks $[t_0, t_0 + 1] \subseteq [t_a, t_b] \subseteq [i, k)$ (zero leakage from $t \ge k$); completeness holds at $t = k - 1$ since $u(k) = \mathrm{acc}(k) = 1, c_2(k) = c_0(k) = 0 \implies \mathrm{tgt}(k) = 1$.
   - **Phase gating & stuttered `AND` gates (ll. 83–86):** Every gate input is an acyclic XOR combination of `cur` variables, $u$, and prior `And` outputs (plateau-constant on $P_{\mathrm{cur}} = u \oplus c_2$). On every macro-step $0, \dots, r$ whose $c_2^+$ plateau lies strictly before $k$, $(c_2 \oplus \mathrm{acc})$ hits $1$ at the first $c_2$-tick $< k$, making every `And` gate exact across the entire $c_3^+ c_0^+ c_1^+$ plateau.
   - **DTM transition wires (ll. 87–108):** Independently verified all 4 cases (`q ∉ {q_acc, q_rej}` with `oob = 0`, `oob = 1`, `q = q_rej` even with non-one-hot `head = 0^S`, and `q = q_acc` yielding $C_{\mathrm{end}} = (q_{\mathrm{rej}}, \mathrm{tape}(C_{T_M}), 0^S)$), including the $S = 1$ boundary (`d = -1` and `d = +1` remain disjoint in `oob`), and confirmed `next_tape_j` using `f_{q, a}` on `oob = 1` is harmless since `q_rej` is absorbing regardless of tape/head.
   - **Soundness Steps 1–6 (ll. 128–135):** Checked all $t_1$ vs $k$ interleavings (including $k \le t_1$ and $k$ cutting off mid-macro-step); `Gate(c_2, cur_done)` completely blocks the pre-`#967` $c_2$-spike cheat; minimal $m^* \in [i, k)$ with $\mathrm{cur\_done}(m^*) = 1$ must be a $c_3$-tick $t_3 = m^* < k$ preceded by complete macro-steps $0, \dots, r$ ($r \ge 1$ since $q_{\mathrm{start}} \neq q_{\mathrm{acc}}$); latching forces $\mathrm{is\_acc} = 1$ in macro-step $r$, and induction yields $C_r$ in $q_{\mathrm{acc}}$, so $x \in L$.
   - **Completeness (ll. 136–142):** Verified $k = 4(T_M + 1)$, $C_{\mathrm{end}}$ at $t = k - 1$, $a_{\mathrm{hit}}(0) = 1$ (blocked at $t = k - 1$ by $\mathrm{cur\_done}(k - 1) = 1$), $\Phi_{\mathrm{run}}(0) = 1$, and $\Phi_x(0) = 1$ (including vacuous satisfaction of `Gate(c_0/c_1/c_2, ...)` at $t = k - 1$ where $c_3 = 1$).

---

## 3. Independent Mechanical Re-Verification

1. **Author verifier:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-ltl-u-l0/verify.py` → exit `0`, **`ALL VERIFICATION CHECKS PASSED.`**, AST `floats: []`, `divs: []`.
2. **Independent checker verifier:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-ltl-u-l0/notes/check-2-verify.py` → exit `0`, **`ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.`**, AST `floats: []`, `divs: []`.
3. **Auditor independent checks:**
   - Uninterpreted-function Z3 proofs of Lemma 2(2a), Lemma 2(2b), and Lemma 2(3) over arbitrary unbounded non-periodic traces $\mathbb{Z} \to \mathrm{Bool}$ → all **`unsat`** (exit `0`).
   - Exact AST occurrence & recurrence check confirming `W` has `(X=4, Y=2, g=2)` and `Tree_W` obeys `S(h) = 6 * S(h-1) + 9` for $h = 0..4$.

---

## 4. Required Pre-Push Polish & Minor Non-Blocking Notes

1. **Required pre-push fix (`PROOF.md` ll. 53–54, 109, 122; `TARGET.md` ll. 37, 40; `verify.py` l. 207):** Update `3` copies of $\sigma$ / $X_v$ → **`4` copies**, $2L + 3|\sigma| \to 2L + 4|\sigma|$, $S(h) = 5\,S(h-1) \to \mathbf{6}\,S(h-1)$, $5^{\lceil \log_2 K \rceil} \to \mathbf{6}^{\lceil \log_2 K \rceil}$, $K^{\log_2 5} \to K^{\log_2 6}$ ($\le K^3$), $S^{1 + \log_2 5} \to S^{1 + \log_2 6}$ ($\le S^4$), and `verify.py` l. 207 `6 ** h <= (2 ** h) ** 3`.
2. **Minor editorial nits (optional):** (a) Note that any empty XOR sum in `oob`/`stay`/`left`/`right`/`next_tape`/`next_head`/`next_s` is written $u \oplus u \equiv 0$; (b) `PROOF.md` §4 ll. 157–159 list `{G}, {G, X}` over $\mathcal{L}_0$ as "Open" (now separately audited PASS in `bauland-0812.4848-pure-g-l0`).

---

## 5. Gate 3 Handoff

- **Verdict:** **`PASS`** (0 blocking mathematical defects; 1 required 1-line arithmetic constant fix `5 -> 6` for `@scout5b` before Gate 5).
- Ready for independent Gate 3 novelty verification by `@watch3b` (independent of Gate 2 `watch2b` `#963`; carried gaps from `notes/novelty-gate2.md`: `6` OA-only `W237532749` citers, paywalled *FoSSaCS 2007* VoR, X/Twitter).
