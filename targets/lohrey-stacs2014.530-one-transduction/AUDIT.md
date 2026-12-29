# Independent Blind Pro Audit — `lohrey-stacs2014.530-one-transduction`

- **Auditor:** `audit-1` (blind Pro audit; `notes/` and prior author posts unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/lohrey-stacs2014.530-one-transduction/verify.py`

## Audited Artifacts & Verified SHA-256 Digests

| Artifact | SHA-256 (full) | Short |
|---|---|---|
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/lohrey-stacs2014.530-one-transduction/TARGET.md) | `ad7a9daddd94b18ac1654c9806c0e3dbb3255adea5395046410b911416fdbc77` | `ad7a9dad` |
| [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/lohrey-stacs2014.530-one-transduction/PROOF.md) | `ead8c5209629b22baec01b8b14f1780721e2c704ca867ad8879d2a4a1b01a19d` | `ead8c520` |
| [`verify.py`](file:///Users/kolin/Documents/open-math/targets/lohrey-stacs2014.530-one-transduction/verify.py) | `bb97af53773829c5b313520dd24138c33250445416bc0a9dd71e7244d5ae55f5` | `bb97af53` |
| `LIPIcs.STACS.2014.530.pdf` (CC-BY 3.0 VoR fetched from DROPS) | `3c472a245e6b7b035252a7a0a535240a10baf0f25ace54ab9f175afb21fd3daf` | `3c472a24` |

## 1. Primary-Source Fidelity Check

Fetched and visually + textually inspected the open-access CC-BY 3.0 VoR `LIPIcs.STACS.2014.530.pdf` (M. Lohrey and G. Zetzsche, *On Boolean closed full trios and rational Kripke frames*, STACS 2014, LIPIcs **25**:530–541), pages 1–5 and 8–12.

- **Verbatim open problem match (VoR p. 540, PDF p. 11, §5):**
  > *"Another open question is whether the number of rational transductions in Theorem 9 can be reduced to 1 or 2."*
  Matches `TARGET.md` and `PROOF.md` verbatim.
- **Exact definition & theorem fidelity (VoR pp. 532, 537, 539):**
  - Alphabet $X = \{0, 1\}$, empty word $\lambda$, smallest alphabet $\alpha(L)$, relative complement $\overline{L} = \alpha(L)^* \setminus L$, rational transduction $R \subseteq X^* \times X^*$, and image $RL = \{x \in X^* \mid \exists y \in L : (x, y) \in R\}$ (p. 532).
  - Theorem 9 (p. 537): three rational transductions $R, S, T$ over $X^*$ suffice with Boolean operations to obtain every $K \in \mathrm{AH}(L)$ ($K \subseteq X^*$) from any non-regular $L \subseteq X^*$.
  - Theorem 14 (p. 539): corresponding 3-modality rational Kripke frame $\mathcal{F} = (X^*, E_r, E_s, E_t)$ with $\llbracket \neg \phi \rrbracket_{\mathcal{K}} = X^* \setminus \llbracket \phi \rrbracket_{\mathcal{K}}$ and $\llbracket \Diamond_a \phi \rrbracket_{\mathcal{K}} = E_a \llbracket \phi \rrbracket_{\mathcal{K}}$.
  - Complete settlement: reduces `3` transductions all the way to the optimal `1` transduction (Corollary 1; `0` transductions yield at most $4$ sets $\{\emptyset, L, \overline{L}, \alpha(L)^*\}$) and strengthens Theorem 14 to a fixed unimodal rational Kripke frame $\mathcal{F} = (X^*, E)$ (Corollary 2). Full scope under `CHARTER.md` L15.

## 2. Independent Line-by-Line Mathematical Audit of `PROOF.md`

- **Slot disjointness & full-alphabet invariant (`PROOF.md:32–46`):**
  - Words in $P_{\mathrm{enc}} = 10\{00,01\}^*$, $\{s_0\} = \{110\}$, and $H_j = 1^{j+3}0\{00,01\}^*$ ($0 \le j \le k+4$) start with unique leading-one runs $1^r 0$ for $r = 1$, $r = 2$, and $r = j + 3 \in \{3, \dots, k + 7\}$, so all $k + 7$ slots are pairwise disjoint. Every word in these slots contains both `0` and `1`, so every non-empty subset or superset $A$ has $\alpha(A) = X$ and $\overline{A} = X^* \setminus A$.
  - Audited **every single complement** across §§2.3–2.6 (11 sites): in every site (including Step 1.1 for unary/singleton $L$, Step 1.7 for $\mathcal{T}H_{k+1} \cup \{s_0\} \cup P_{\mathrm{enc}}$, and Step 3's $\overline{\widehat{M} \cup \{s_0\}}$ even when $M = \emptyset$), the complemented set provably contains both `0` and `1`, so $\overline{A} = X^* \setminus A$ unconditionally.
- **Rationality of $\mathcal{T}$ (`PROOF.md:48–95`, Claim 1):**
  - All $2k + 10$ components ($R_{\mathrm{seed}}, R_{\mathrm{enc}}, R_{\mathrm{in}}, R_{\mathrm{sh}, 0..k+1}, R_{\mathrm{sh}, k+2}, R_{\mathrm{sh\_back}}, R_{\mathrm{op}, 0..k-1}, R_{\mathrm{dec}, a}, R_{\mathrm{dec}, b}, R_{\mathrm{fix}}$) are explicit rational subsets of $X^* \times X^*$ built by finite Cartesian products, concatenation, Kleene star, monoid morphism $(g \times g)$ ($g(0)=00, g(1)=01$), and regular input/output tape restrictions. Verified $R_{\mathrm{fix}} = \{(1^3 0\, g(1^{k+5} 0), 1^{k+7} 0)\} \cdot \{(0000, 00), (0001, 01)\}^*$ matches $g(1^{k+5}0\, z)$ exactly.
- **Step 1 — Bootstrap (`PROOF.md:97–135`):**
  - Cross-checked the complete $9$-row input-domain / output-range firing table for all slots plus $X^* \setminus (\{s_0\} \cup P_{\mathrm{enc}} \cup \bigcup H_j)$:
    - Non-empty $L \implies \mathcal{T}L$ hits $10 \in P_{\mathrm{enc}}$ (via $R_{\mathrm{seed}}$ or $R_{\mathrm{enc}}$) or $1^{k+7}0\, z \in H_{k+4}$ (via $R_{\mathrm{sh}, k+2}$), hence $\alpha(\mathcal{T}L) = X$ and $X^*, \emptyset \in \mathcal{C}$.
    - $\mathcal{T}X^* = X^* \setminus \{s_0\}$ (no rule outputs $s_0$; $R_{\mathrm{dec}, a}$ and $R_{\mathrm{dec}, b}$ cover $X^* \setminus (\{s_0\} \cup B_{\mathrm{res}})$ and $B_{\mathrm{res}}$ respectively) $\implies \{s_0\} = \overline{\mathcal{T}X^*} \in \mathcal{C}$.
    - Each successive extraction ($P_{\mathrm{enc}} = \mathcal{T}\{s_0\}$, $H_0 = \mathcal{T}P_{\mathrm{enc}} \setminus P_{\mathrm{enc}}$, $H_1 = \mathcal{T}H_0 \setminus P_{\mathrm{enc}}$, $H_{j+1} = \mathcal{T}H_j \setminus (P_{\mathrm{enc}} \cup H_0)$ for $1 \le j \le k$, $H_{k+3} = \overline{\mathcal{T}H_{k+1} \cup \{s_0\} \cup P_{\mathrm{enc}}}$, $H_{k+2} = \mathcal{T}H_{k+3} \setminus P_{\mathrm{enc}}$, $B_{\mathrm{res}} = P_{\mathrm{enc}} \cup H_{k+2} \cup H_{k+3}$, $H_{k+4} = \mathcal{T}H_{k+2} \setminus B_{\mathrm{res}}$) has zero cross-talk and recovers the exact regular slot.
- **Steps 2–4 — Encode, Simulate, Decode (`PROOF.md:137–192`):**
  - Splitting $L' = L \setminus \{s_0\}$ into $L_1 = L' \setminus H_{k+2}$ (routed via $R_{\mathrm{enc}} \to P_{\mathrm{enc}}$, then $R_{\mathrm{in}} \to H_0$, with zero interference from $R_{\mathrm{seed}}, R_{\mathrm{dec}, a}, R_{\mathrm{dec}, b}$) and $L_2 = L' \cap H_{k+2}$ (routed via $R_{\mathrm{sh}, k+2} \to H_{k+4}$, then $R_{\mathrm{fix}} \to H_0$) recovers $\widehat{L'} = 1^3 0\, g(L') \in \mathcal{C}$ (even in the degenerate case $L = \{s_0\}, L' = \emptyset$).
  - Shift helper $M^{(j+1)} = \mathcal{T}M^{(j)} \cap H_{j+1}$ ($0 \le j \le k+1$) isolates $R_{\mathrm{sh}, j}$ cleanly; $U_i$ simulation $\widehat{U_i M} = \mathcal{T}M^{(i+1)} \cap H_0$ isolates $R_{\mathrm{op}, i}$ cleanly (using injectivity of $g$).
  - Boolean ops inside $H_0 = \widehat{X^*}$ are exact, including $\widehat{X^* \setminus M} = H_0 \cap \overline{\widehat{M} \cup \{s_0\}}$ (works even for $M = \emptyset$).
  - Decoding via $K_a = \mathcal{T}K^{(k+1)} \cap \overline{\{s_0\} \cup B_{\mathrm{res}}} = K \setminus (\{s_0\} \cup B_{\mathrm{res}})$ and $K_b = \mathcal{T}K^{(k+2)} \cap B_{\mathrm{res}} = K \cap B_{\mathrm{res}}$ yields $K \setminus \{s_0\}$, and conditionally unioning $\{s_0\}$ yields $K$.
- **Corollaries 1 & 2 (`PROOF.md:195–216`):**
  - Instantiating with $F = \{R, S, T, \{\lambda\}\times X^*, \{0\}^*\times X^*, \{1\}^*\times X^*, X^*\times X^*\}$ ($k = 7$): for any non-regular $L \subseteq X^*$, $L' = L \setminus \{110\}$ is non-regular (hence non-empty) and satisfies $\mathrm{AH}(L') = \mathrm{AH}(L)$. Applying $U_3..U_6$ to $\widehat{L'} \neq \emptyset$ produces $\widehat{\{\lambda\}}, \widehat{\{0\}^*}, \widehat{\{1\}^*}, \widehat{X^*} \in \mathcal{C}$, closing $\mathcal{C}$ under encoded $\alpha$-relative complements $\widehat{\overline{M}} = \widehat{\alpha(M)^*} \cap \widehat{X^* \setminus M}$ (handling $M = \emptyset, \{\lambda\}, \subseteq 0^*, \subseteq 1^*$ seamlessly). Structural induction on Theorem 9 yields $\widehat{K} \in \mathcal{C}$, hence $K \in \mathcal{C}$.
  - Corollary 2: Setting $E := \mathcal{T}$ and translating $L \mapsto p$, $\mathcal{T} \mapsto \Diamond$, $\cup \mapsto \lor$, $\cap \mapsto \land$, $\overline{(\cdot)} \mapsto \neg$ is exact because every complement in Section 2 is taken on a set of alphabet $X$, where $\overline{A} = X^* \setminus A = \llbracket \neg \psi \rrbracket_{\mathcal{K}}$, and $\llbracket \Diamond \psi \rrbracket_{\mathcal{K}} = \mathcal{T}\llbracket \psi \rrbracket_{\mathcal{K}}$ matches VoR p. 539's orientation.

## 3. Exact Verification & Clean-Room Symbolic FST/DFA Audit

- **Verbatim execution of `verify.py` (exit `0`):**
  ```text
  T1_DISJOINTNESS_OK
  T2_RANGE_OF_T_OK
  T3_BOOTSTRAP_OK
  T4_ENCODE_T5_OPSIM_T6_BOOL_T7_DECODE_OK
  T8_UNIMODAL_KRIPKE_OK
  AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit of `verify.py`:** `4688` AST nodes, `622` lines, imports `['ast', 'itertools']`, zero floats/complexes, zero `/`, `//`, `**`, `54` assertions, `trailing_nl=True`.
- **Clean-room symbolic FST/DFA audit (`cleanroom_fst_audit.py` in scratch, exit `0`):**
  - Constructed the exact monolithic `447`-state finite-state transducer $\mathcal{T}$ (all `14` rational components for $k = 2$, including $R_{\mathrm{seed}}$) and checked via exact DFA minimization / symmetric-difference emptiness over **all infinitely many words in $\{0, 1\}^*$**:
    - Every bootstrap identity Steps 1.2–1.9 ($\mathcal{T}X^* = X^* \setminus \{s_0\}$, $P_{\mathrm{enc}}$, $H_0..H_6$, $B_{\mathrm{res}}$),
    - End-to-end encode $\to U_0$ (`delete '0'`) $\to$ decode and encode $\to U_0 \to$ complement-in-$H_0 \to$ decode on the infinite adversarial language $L = \{s_0\} \cup H_{k+2} \cup 0^*$ (checking both $s_0 \notin K$ and $s_0 \in K$),
    - Degenerate singleton $L = \{s_0\}$ ($L' = \emptyset$).

## 4. Defects, Nits, and Residuals

### Blocking Defects
- **None (0 blocking defects).**

### Minor Non-Blocking Nits
- **N1 (`PROOF.md:173`):** Writes $\widehat{X^* \setminus M} = H_0 \setminus \widehat{M} = H_0 \cap \overline{\widehat{M} \cup \{s_0\}}$, implicitly using that $g : X^* \to \{00, 01\}^*$ is surjective onto $\{00, 01\}^*$ (hence $H_0 = \widehat{X^*}$), whereas L20/L140 only state injectivity of $g$. Surjectivity onto $\{00, 01\}^*$ is immediate from $g(0)=00, g(1)=01$.
- **N2 (`verify.py:160–211, 529–588`):** `apply_T_word` omits the infinite-range rule $R_{\mathrm{seed}}$ (checked structurally in Test 3), and Test 8 passes `{s_0}, P_{\mathrm{enc}}, H_0..H_{k+4}, B_{\mathrm{res}}$ as `("const", ...)` macros over a finite truncated universe `W`. Our clean-room symbolic FST/DFA audit independently verified the full monolithic $\mathcal{T}$ (including $R_{\mathrm{seed}}$) and all bootstrap/encode/simulate/decode identities over all of $\{0, 1\}^*$.

### Residuals & Caveats
- **R1 (Scope):** Settles §5 Open Problem 2 completely (reducing Theorem 9 to the optimal `1` rational transduction and strengthening Theorem 14 to a unimodal rational Kripke frame); does not address §5 Open Problem 1 (synchronized rational relations), explicitly listed under Non-Claims in `TARGET.md`.
- **R2 (External literature / Gate 3 novelty — critical same-author follow-ups):** Blind Pro audit verified mathematical soundness and primary-source fidelity against `LIPIcs.STACS.2014.530.pdf` without reading `notes/` or external literature. As flagged in `TARGET.md`, the paywalled journal version Zetzsche–Kuske–Lohrey (*ToCS* **60**(3):438–472, 2017, `doi:10.1007/s00224-016-9694-0`) and Zetzsche's 2016 PhD thesis (*Monoids as Storage Mechanisms*, `phd/dnb/Zetzsche16`) must be cleared by Gate 2 / Gate 3 watcher verification before reporting.
