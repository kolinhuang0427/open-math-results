# Blind R1 Independent Audit Report — `harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, independent blind R1 audit of `attack-4`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **R1 PASS** (`0` blocking defects; `2` trivial editorial nits `N1`–`N2`)
- **Publication Label:** `written proof, internally audited`
- **Primary source inspected directly:** Unpacked `tools/.arxiv_cache/eprint/1611.07716.src` (`paper.tex`, 3110 lines — Harwath & Schweikardt, *LMCS* 12(4:8), 2016, pp. 1–34): §2 definitions & Example 2.4 (`L420–650`), §3.2–3.3 Def. 3.6, Theorem 3.7 `thm:CyclicShiftLocality`, Theorem 3.8 `thm:smolensky`, Theorem 3.9 `thm:formula2circuit` (`L1085–1285`), and §5 Conclusion p. 33 (`L2985–3010`).
- **Blindness:** Audited strictly from `TARGET.md`, `paper.tex`, `notes/attack-4-proof.md`, and `notes/attack-4-verify.py` (no Gate 2/3 notes read).

## 1. Audited Artifact SHA-256 Hashes

| File | SHA-256 |
|---|---|
| `targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/TARGET.md` | `f3035cad13046860b73635da725e721497152266100ea34203b717d2db8f0e68` |
| `targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/notes/attack-4-proof.md` | `580ec2432f7ab9aa8cbbac25ac85c0620d7f8902b9bf80f6ae3869b39802ca41` |
| `targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/notes/attack-4-verify.py` | `5bc42679ca65b5ef1507404efd26552a9820402efeaa0c2985915928f228da36` |

## 2. Primary Source Statement Fidelity & L15 Completeness

- **Verbatim match (`paper.tex` L2992, §5 p. 33):**
  > *"Is there a decidable algebraic characterisation of the $\mathord{<}\text{-inv-FO+MOD}_2$-definable languages? Is there a logic with the same expressive power as $\mathord{<}\text{-inv-FO+MOD}_2$ but with an effective syntax?"*
- **Complete resolution (Theorem 1.1):** Establishes the four-way equivalence on all non-empty strings $\Sigma^+$ between: (1) $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$ (order-invariant on all finite $\sigma_\Sigma$-structures), (2) $\mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$ (order-invariant on $\Sigma$-strings), (3) regular languages with syntactic semigroup $S(L) \in \mathbf{L(Com \cap \overline{G_2})}$ (decidable in $O(|E(S)|\cdot|S|^2)$ time from the multiplication table of $S(L)$), and (4) the effective-syntax logic $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$. Both questions are answered completely and unconditionally; zero open scope gaps remain.

## 3. Line-by-Line Mathematical Verification

1. **Proposition 2.1 — $(4) \implies (1)$ (Order-invariance on ALL finite $\sigma$-structures):**
   - **Case 1 ($\exists^{r \bmod 2^q} x\, \varphi$):** Verified by induction on $k$ that nested $\exists^{1 \bmod 2} x_1 \cdots \exists^{1 \bmod 2} x_k (\bigwedge_{i<k} x_i < x_{i+1} \wedge \bigwedge_i \varphi^*(x_i, \bar{y}))$ evaluates to $\binom{|P|}{k} \bmod 2$ (including $|P| < k$, where both are $0$). Lucas's Theorem at prime $2$ extracts the $j$-th binary digit via $k = 2^j$, independent of $<$ on every finite $\sigma$-structure.
   - **Case 2 ($\mathrm{EC}_{u,v}(\varphi_{\mathrm{dom}}, \varphi_{\mathrm{edge}})$):** Verified that $\psi_{\mathrm{cyc}}$ and $\psi_{\mathrm{inv}}$ both guard every variable with $\varphi_{\mathrm{dom}}^*$ (ignoring edges outside $D \times D$); when $(D, R)$ is not a disjoint union of directed cycles, $\psi_{\mathrm{cyc}}$ is false for every $<$, so $\psi^*$ is order-invariant even on arbitrary non-string / non-permutation structures; when $(D, R)$ is a permutation $\pi$ on $D$ (including $D = \emptyset$ and $1$-cycles), $\psi_{\mathrm{inv}}$ evaluates $\mathrm{inv}_<(\pi) \equiv |D| - c(\pi) \equiv \#(\text{even-length cycles}) \pmod 2$, independent of $<$.
2. **Propositions 3.1 & 3.2 — $(2) \implies (3)$ (Necessity of $\mathbf{L(Com \cap \overline{G_2})}$):**
   - **Regularity:** Prefix-parity monadic set translation $\mathrm{FO+MOD}_2(<_{\mathrm{str}}) \subseteq \mathrm{MSO}(<_{\mathrm{str}})$ + Büchi–Elgot–Trakhtenbrot on $\Sigma^+$. Verified.
   - **$\overline{\mathbf{G}_2}$ (Prop. 3.1):** Cauchy's theorem gives odd prime $r \ge 3$ and $g \in S(L)$ with $g^r = e \in E(S(L)), g \neq e$; $\neg P_\#$-relativization (including $\exists^{i \bmod 2} x (\neg P_\#(x) \wedge \widehat{\theta})$) and equal-length gadgets $u_0 = w_e \#^{|w_g|}, u_1 = w_g \#^{|w_e|}$ yield $f(|b|_1 \bmod r)$ with $f(0) \neq f(1)$ (including $|b|_1 = 0$); prime shift conjunction $\bigwedge_{k=1}^{r-1} C_{m,k}(b)$ builds constant-depth poly-size $\mathrm{MOD}_2$-circuits for $\mathrm{MOD}_r$ via `paper.tex` Theorem 3.9 (`thm:formula2circuit`), contradicting Theorem 3.8 (`thm:smolensky`). Verified.
   - **$\mathbf{LCom}$ (Prop. 3.2 & Remark 3.3):** Verified directly against `paper.tex` Theorem 3.7 (`thm:CyclicShiftLocality`, L1144–1151 — requires no degree bound or class restriction on $\mathfrak{C}$). In $\mathcal{A}_m$ ($m \ge 3$, $r_m = m|w_e| - 2 \ge 1$), the three $\mathbf{u}_i$ blocks are separate components with prefix/suffix gap $\ge 5$ along $E$, giving disjoint rooted-isomorphic $r_m$-neighborhoods for $s_0, s_1, s_2$; $\chi_E$ reconstructs exact $\mathcal{S}_{W_\sigma}$ on permutations of $(s_0, s_1, s_2)$ and is guarded false otherwise, so $\psi \in \mathrm{arb}\text{-inv-FO+MOD}_2^{\mathfrak{C}}(\tilde{\sigma})$ contradicts Theorem 3.7 at $p = 2, k = 1, t = 3$ ($\gcd(2,3) = 1$) since $r_m = \Omega(n_m) > (\log n_m)^c$. Remark 3.3 algebra ($3$-shift $\iff \mathbf{LCom}$) verified exact.
3. **Section 4 — Eulerian Loop-Commutation Theorem (Lemmas 4.1, 4.3; Theorems 4.2, 4.4):**
   - **Lemma 4.1:** Verified (including $1$-edge self-loops); $\pi_u(C)^{-1} \circ \pi_u(C') = (a_3\; a_1\; a_2)$ is an even $3$-cycle.
   - **Theorem 4.2 (all-distinct case):** Induction on $|E|$. Verified all 4 incidence subcases of Claim 1 contraction (including self-loops and $u = w \neq v$ creating a new self-loop), lifting of loop commutations from $G'$ to $G$, Claim 2 ($d(v) \ge 3$), Claim 3 (forced rigid pairing $\Pi_{\widetilde{C}} = F(\widetilde{C}')$), and the final contradiction via $C^* = L_2 L_1 R$. Completely airtight.
   - **Linear vs. cyclic Observation, Lemma 4.3, & Theorem 4.4 (general multiplicities):** Verified that cyclic commutations on $\widehat{P} = P \cdot e_{\mathrm{ret}}$ equal linear commutations on $P$ (all 3 placements of $e_{\mathrm{ret}}$ in $A, B, R$); Lemma 4.3 single-circuit cycle bijection $c(\Pi_C(\widetilde{P})) = c(\tau_C \circ \mu_C(P))$ verified (no internal closed cycles possible when $E_{\mathrm{in}}(C) \neq \emptyset$); Theorem 4.4 correctly excludes self-loops from $E(H_{\ge 2})$ (since transposing two copies of a self-loop leaves $d_u$ unchanged) and uses spanning-tree $\mathbb{F}_2$-clearing via $a^{(1)} \leftrightarrow a^{(2)}$ transpositions on $H_{\ge 2}[C_j]$ to reduce to Theorem 4.2. Completely airtight.
4. **Section 5 — $(3) \implies (4)$ (Lemmas 5.1, 5.3; Corollary 5.2; Propositions 5.4, 5.5):**
   - **Constants & Lemma 5.1 (Overlap Loop Commutation):** Verified $s^{t+2^q} = s^t$, $s^\omega \in E(S)$ for $\omega = 2^q \ge \max(|S|, 2)$, $R = R_{|S|}(3)$, $K = (2\omega+2)R$. Case 1 (Ramsey idempotent factor + $e S^1 e = e S e$), Case 2 (Fine–Wilf on $|x_1|+|x_2| < (\omega+1)R < K$), and Case 3 ($e = \eta(x_1^\omega)$ commutes with $s = \eta(x_1)$, so $s e a e^2 b = (e s e)(e a e)(e b) = (e a e)(e s e)(e b) = e a s e^2 b$) all verified exact (plus checked on `25,158` pairs across all $\mathbf{L(Com \cap \overline{G_2})}$ benchmark semigroups).
   - **Lemma 5.3 (Single-Cycle Pumping):** Verified $G' = G - t D$ preserves vertex set, edge support, and $H_{\ge 2}$; external-excursion contraction $\widetilde{G}_j$ preserves balance, strong connectivity, $e_{\mathrm{ret}}$ uniqueness (all 4 endpoint cases), $\sigma_{C_i}$ for $i \neq j$, and $\sigma_{C_j}$ via single $d$-cycle sign $\mathrm{sgn}(\nu_{\mathrm{out}} \circ \mu_{C_j}) = (-1)^{d-1}$; inserting $x^t$ vs. $x^{t+2^q}$ at $u \in V(D)$ preserves $v_{\mathrm{start}}, v_{\mathrm{end}}$, all $\sigma_{C_i}$, and $\eta$ (via Corollary 5.2 and $\eta(x)^{t+2^q} = \eta(x)^t$).
   - **Proposition 5.4 (Profile-and-Sign Determinacy):** Step 1 Eulerian cut-balance ($T = (M+1)(t+1)+1$) forces every $a \in E_{\ge T}$ onto a simple cycle $D_a \subseteq E_{\ge t+2}$; Step 2 constructs non-negative circulations $\gamma', \gamma$ supported in $E_{\ge t+2}$ with $m_w + 2^q \gamma' = m_{w'} + 2^q \gamma$, reducing via Lemma 5.3 to Corollary 5.2.
   - **Proposition 5.5 (Definability in $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$):** Verified short-word disjunction, profile $\psi_{\mathcal{P}}$, and component graph $\Gamma_{C_j}(w)$ across all cases (internal edges, internal $e_{\mathrm{ret}}$, boundary exits/entries including $a = \mathrm{RET}$ or $b = \mathrm{RET}$, and length-$1$ stays $p_{\mathrm{in}}(b) = p_{\mathrm{out}}(a)$), plus parity cancellation $\Phi_{C_j}^{\mathrm{even}} \iff c(\tau_{C_j} \circ \mu_{C_j}(P_w)) \equiv 0 \pmod 2$. Independently stress-tested on strings with simultaneous length-$1$ stays, boundary `RET`, and internal `RET`.

## 4. Verifier Execution & AST Audit

- **Command executed:**
  ```bash
  .venv/bin/python -B -W error -u targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/notes/attack-4-verify.py
  ```
- **Exit code:** `0`
- **Verbatim output:**
  ```text
  AST_SELF_AUDIT=PASS nodes=12189 imports=['ast', 'sys'] bad=[]
  SUITE2_LANG L_left |S|=14 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_HS |S|=31 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_mod4 |S|=4 |E|=1 LCom=True G2bar=True 2swap=True IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_mod3 |S|=3 |E|=1 LCom=True G2bar=False 2swap=True IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_AB |S|=5 |E|=2 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_3 |S|=22 |E|=3 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_cyc |S|=48 |E|=3 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_star |S|=144 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_D4 |S|=8 |E|=1 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_parity1 |S|=19 |E|=3 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_even_mod4 |S|=57 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_3_OK benchmarks=11 remark33_verified=11
  SUITE4_THEOREM42_44_LEMMA43_OK graphs=16 total_words=409 total_LCom_classes=48 collisions=0
  SUITE5_CONTRACTION_AND_PUMPING_OK subcases=4 pairs_checked=19 pump_cases_equal=3
  SUITE6_LOGIC_AND_ORDER_INV_OK lucas_checks=127 ec_checks=600 debruijn_checks=24
  SUITE7_PROP32_SHIFT_LOCALITY_OK instances_checked=4
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit:** `1360` lines, stdlib-only imports `['ast', 'sys']`, `0` float literals, `0` `/` division operators (`float` appears only inside `isinstance(node.value, (float, complex))` in `ast_self_audit` line 72).

## 5. Non-Blocking Minor Nits (Editorial Only)

- **N1 (`attack-4-proof.md:260–276`, Lemma 5.1):** In Cases 1 and 3, empty factors ($p_L = \varepsilon$, $p_R \tilde{x}_1 p_L = \varepsilon$, or $u' = \varepsilon$) implicitly take values in $S^1$; this is completely valid because $e S^1 e = e S e$ (since $e \cdot 1 \cdot e = e^3 \in e S e$).
- **N2 (`attack-4-proof.md:64, 183`):** Cross-references in the Proof Roadmap (`:64`) and §4.1 heading (`:183`) write "Theorems 4.1 and 4.3" / "(Theorem 4.1)", whereas the actual theorem numbers in Section 4 are **Theorems 4.2 and 4.4** (and Lemmas 4.1 and 4.3).

Neither nit affects the validity of Theorem 1.1. **Verdict: R1 PASS.**
