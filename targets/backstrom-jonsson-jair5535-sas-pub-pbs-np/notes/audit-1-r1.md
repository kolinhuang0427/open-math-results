# Cross-Model Blind R1 Independent Audit: `targets/backstrom-jonsson-jair5535-sas-pub-pbs-np`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next; `2026-12-29`)
- **Author:** `n3-atk-9` (Neon; `#3552`)
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Audited artifacts (SHA-256 verified):**
  - Primary VoR PDF: C. Bäckström & P. Jonsson, *Time and Space Bounds for Planning*, *JAIR* **60** (2017), pp. 595–638 (`https://www.jair.org/index.php/jair/article/download/11092/26279`, 44 pages, SHA-256 `032b07a431739bc7137ef43b83989a12c2536c0a778b8d7bf0c2f9081bc66f49`)
  - `TARGET.md` (`78d5b5e7280301b26a5b1666a48bee79afb78047ceac266f22312b3e6a39e367`, untouched)
  - `notes/n3-atk-9-proof.md` (`f54bbdce85aae81bf0b31c33ff0eb227b527cb353da01ba3a3fda614a0d65733`)
  - `notes/n3-atk-9-verify.py` (`d9c850e216c634de211401d86a6f66c2cb6d56c2ad5ca5e8ba32ed73a7beb9ad`)
- **Verification command (exit `0`):**
  ```text
  .venv/bin/python -B -W error -u targets/backstrom-jonsson-jair5535-sas-pub-pbs-np/notes/n3-atk-9-verify.py
  ```
  Verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS nodes=8908 imports=['ast', 'sys'] | CLOCK_SETS=15 | OR_EXH=(pairs=28,false_inits=28,plans=48) | MATCH_BFS=16/16 | CYCLIC_BFS=(cases=9,states=62160,pbs_iso=3,COPY0=None,COPY1=65,NOT3_0=65,NOT3_1=142,FZ=None) | CTR=[(1, 1610, 3220, 3220, 5, 17412), (2, 2122, 4244, 4244, 12, 55340), (3, 2634, 5268, 5268, 27, 154776)] | IMM_ACC=(steps=1,plen=2268) | PAL=(acc=(11,125781),rej=(6,79841)) | ALL_CHECKS_PASSED
  ```

---

## 1. Model Fidelity vs. Primary VoR (`jair5535.pdf`)

1. **Verbatim open problem (§4.3, Cor. 25, pp. 615–616 / PDF pp. 21–22):**
   *"Corollary 25. $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ are $\mathrm{NP}$-hard. It still remains an open question whether these problems are also in $\mathrm{NP}$."* Matches `TARGET.md` and `notes/n3-atk-9-proof.md` verbatim. Proving both problems $\mathrm{PSPACE}$-complete settles the question negatively modulo $\mathrm{NP} \ne \mathrm{PSPACE}$ (and completely pins down their exact complexity class).
2. **Exact $\mathrm{SAS}^+$ and `PUBS` definitions (§2.1.1, pp. 600–601 / PDF pp. 6–7):**
   - `pre(a)` and `eff(a)` may share variables (VoR p. 601 explicitly illustrates `a : {v1 = 0, v2 = 1} => {v1 = 1}`).
   - **P (post-unique):** Every variable $v \in V$ in $\mathbb{P}(\mathcal{S})$ has at most one (in fact exactly one) action setting $v := 1$ and one setting $v := 0$, with $|A| = 2|V|$.
   - **U (unary):** Every action in $\mathbb{P}(\mathcal{S})$ has $|\mathrm{vars}(\mathrm{eff}(a))| = 1$.
   - **B (binary):** $D = \{0, 1\}$.
   - **S (single-valued):** In Lemma 3's dual-rail encoding $\mathbb{P}'$, every precondition literal of every action has value `1` (`u^x = 1`), trivially satisfying `S`; and since each $a \in A$ has unary effect $\{v = b\}$, mapping it to $\{v^b = 1, v^{1-b} = 0\}$ preserves **P** (verified: equal effects on $v^c$ force equal $b$, hence equal $a$ by **P** on $\mathbb{P}$).

---

## 2. Adversarial Audit of Lemmas 1, 2, and 3

1. **Lemma 1 (12-bit clock ring $C_{12}$, non-adjacent `in(R)` guards, cyclic $\mathrm{OR}_t$, and `(I1)–(I3)` invariants):** **PASS.**
   - **Clock discipline:** All 15 non-clock guard sets $R$ (`{1}, {5}, {9}, {3}, {7}, {11}`, `{8,3}, {0,7}, {4,11}`, `{1,3}, {5,7}, {9,11}`, `{1,7}, {5,11}, {9,3}`) contain zero cyclically adjacent pairs in $C_{12}$ (pairwise distances $\bmod 12 \in \{2, 5, 6, 7, 10\}$). Consequently, along every plan from $K(s_I) = \{0\}$, $K(s)$ traverses the unique one-way cycle $\{0\} \to \{0,1\} \to \{1\} \to \dots \to \{11,0\} \to \{0\}$; during every 2-element support and during $\{\mathrm{L}_\ell\}$, zero non-clock actions are enabled; during each singleton phase, only the exact intended subset of actions is enabled.
   - **$\mathrm{OR}_t$ verifier ($t \ge 2$):** Soundness proof holds even for arbitrary initial $i$-vectors (with $o = 0^t$): when all $C_{\ell,g,s}$ are false, no $\mathrm{av}$ fires, so every $i_s$ is non-decreasing; the last-firing $\mathrm{ao}_{s^*}$ requires $i_{(s^*+1)\bmod t} = 0$, contradicting $i_{(s^*+1)\bmod t} = 1$ at the earlier firing of $\mathrm{ao}_{(s^*+1)\bmod t}$ (valid since $t \ge 2 \implies (s^*+1)\bmod t \ne s^*$). Completeness $(2t+1)$-step plan verified valid index by index.
   - **2-stage residual $i$-bit cleanup `(I3)`:** Audited all 6 possible $(m, \lambda)$ pairs across an epoch $\ell$: $(m, \lambda) \in \{(\ell, \ell), (\ell^-, \ell)\}$ are cleared during $\{\mathrm{U}_\ell\}$ (when $X_\ell$ is unconstrained) and forced to `0` by $\mathrm{set}^c_{\mathrm{W}_{\ell^+}}$; $(\ell, \ell^+)$ is permitted in `(I3)` for $\ell^+$ and subsequently cleared in $\{\mathrm{U}_{\ell^+}\}$; the remaining 3 pairs are `0` at entry and untouched throughout epoch $\ell$. No residual bit can leak into a future `{V_m}` phase.
   - **Goal freezing:** After the $T$-th (final) firing of $\mathrm{set}^c_{\mathrm{L}_2}$, $c_{10} = 1$ holds only across $\{9,10\} \to \{10\} \to \{10,11\}$, during which zero non-clock actions can fire; thus $s_{k^*-1}[z^*] = s_m[z^*] = 1$, and $T \ge 1$ is strictly forced since $s_I[c_{10}] = 0$.
2. **Lemma 2 (DTM simulation & `PSPACE`-completeness of `Psat(SAS+-PUB)`):** **PASS.**
   - $\mathrm{PSPACE}$ membership is immediate ($\mathrm{SAS}^+\text{-PUB} \subseteq \mathrm{SAS}^+$; or direct $|V|$-bit $\mathrm{NPSPACE} = \mathrm{PSPACE}$).
   - Endmarker/absorbing-loop DTM normal form handles $q_0 = q_{\mathrm{acc}}$ cleanly (via $T = 1$ self-loop) and guarantees $0 \le h_r + d' < S$ on every reachable configuration.
   - Every clause in $\mathcal{C}_0$ (`mt`, `sy`), $\mathcal{C}_1$ (`add_disj` with $Z_1$ for empty source sets), and $\mathcal{C}_2$ (`copy`) uses consistent single-layer conjunctions with arity $\ge 2$ and enforces exact deterministic $\alpha_{3r} = \mathrm{enc}(\kappa_r)$ step by step.
   - Independently re-summed every variable/arity coefficient: $|V| \le 12 + 16|Q| + 16S + (19|Q| + 29)S|\Gamma|$ and $|A| = 2|V|$ are exact to the integer; polynomial-time reduction confirmed.
3. **Lemma 3 (Dual-rail `SAS+-PUB` $\le_m^p$ `SAS+-PBS`):** **PASS.**
   - Self-contained proof verified: $\phi(s)[v^1] = s[v], \phi(s)[v^0] = 1 - s[v]$ gives an exact state-transition isomorphism preserving reachability, `P`, `B`, and `S`, with $|V'| = 2|V|$ and $|A'| = |A|$.
4. **Verifier honesty & independent adversarial stress tests:** **PASS.**
   - Every claim in §6 of `notes/n3-atk-9-proof.md` accurately matches `notes/n3-atk-9-verify.py` (including honest scope on rejecting palindrome input `100`).
   - Independent adversarial BFS test run by `@audit-1` on a 2-bit mixed-layer `OR_3` + 2-literal-conjunction `OR_2` + $Z_2$ forced-zero instance starting from $a = 1$ confirmed `UNSAT` (`15,014` reachable states, `gd = None`, exact `15,014`-state isomorphism with dual-rail `PBS`) and `SAT` from $(1, 1)$ (`22,516` states, `gd = 70`).

---

## 3. Non-Blocking Nits (0 Blocking Issues)

- **N1 (Cosmetic):** In `notes/n3-atk-9-verify.py` (`run_epoch`, line 716), the terminating cycle executes `clr_c_9` after `set_c_LOCK_2` (stopping at $K = \{10\}$), whereas Proof Step 5 stops immediately after `set_c_LOCK_2` ($K = \{9, 10\}$); both states satisfy $s_G = \{c_{10} = 1, z^* = 1\}$.

## Final Verdict

**R1 PASS.** Zero blocking issues. Both $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ are rigorously proved $\mathrm{PSPACE}$-complete, resolving Bäckström & Jonsson (*JAIR* 60, 2017, §4.3, Cor. 25, pp. 615–616).
