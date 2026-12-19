# Blind Adversarial Audit: `fgp-tr08-053-subseq-team-mc`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T03:38Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 math minor defects; 2 tiny editorial/metadata polish notes below)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR08-053.txt` (`ECCC TR08-053`, §3.6–§3.8 Thms. 3.27–3.40 ll. 947–1250, §4 Def. 4.5 ll. 1308–1310, §5 Open questions ll. 1408–1416)
  - Target statement: `targets/fgp-tr08-053-subseq-team-mc/TARGET.md`
  - Proof: `targets/fgp-tr08-053-subseq-team-mc/PROOF.md`
  - Independent checker artifacts: `targets/fgp-tr08-053-subseq-team-mc/notes/check-1-report.md`, `targets/fgp-tr08-053-subseq-team-mc/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR08-053.txt` ll. 1080–1097, 1412–1416):** Exact word-for-word match for §3.7 p. 23 and §5 p. 29 (*"For example, for which $a, b, c, d, e, f, g$ is $[a, b]\mathrm{SUBSEQ\text{-}EX}_c^d \subseteq [e, f]\mathrm{SUBSEQ\text{-}EX}_g^h$?"*, transparently noting the omitted $h$ typo in the source quantifier list). Journal (*JSL* **74**(3):939–975, 2009 `doi:10.2178/jsl/1245158093`) and conference (*ALT 2006* `doi:10.1007/11894841_12`) citations are recorded in `TARGET.md` l. 2.
- **Full settlement & scope caveats (`CHARTER.md` L15):** Completely characterizes and proves computable decidability of $[a, b]\mathrm{SUBSEQ\text{-}EX}_c^d \subseteq [e, f]\mathrm{SUBSEQ\text{-}EX}_g^h$ across all integers $1 \le a \le b$, $1 \le e \le f$ and all $c, g, d, h \in \mathbb{N} \cup \{*\}$ (Theorem 1), plus five sharp closed-form characterizations & separations (Theorems 2a–2e, including $[2, 3]\mathrm{SUBSEQ\text{-}EX}_1 = \mathrm{SUBSEQ\text{-}EX}_2$ resolving §3.7 p. 23 and tightening Cor. 3.34 from `SUBSEQ-EX_5` to exact `SUBSEQ-EX_2`). Constructive transfinite ordinals $\alpha < \omega_1^{\mathrm{CK}}$ (`TR08-053` §3.3, §3.6) are explicitly disclaimed as out of scope.

---

## 2. Line-by-Line Adversarial Verification

- **Section 2 (Games $\mathcal{G}, \mathcal{G}^*$, Lemma 2.1, ll. 39–67):** Strictly decreasing nonnegative potential $\Phi(Q, N) = \sum r_i + \sum s_j \le b(c+1) + f(g+1)$ ensures finite acyclic DAG, Zermelo determinacy, and computably decidable winners. Exact.
- **Section 3 (Lemma 3.1 Canonical $=^*$-Representative $S_\infty(F)$, ll. 70–87):** Pumping Lemma proves $S_\infty(F) = \mathrm{SUBSEQ}(L(F) \cap \Sigma^{\ge n})$ (computable minimized DFA by Prop. 2.7); finiteness of $S$-special strings (`TR08-053` Def. 4.5 / Prop. 4.6 via Higman's Lemma) proves $\exists \preceq$-closed $S =^* L(F) \iff L(F) =^* S_\infty(F)$ and canonical uniqueness modulo $=^*$. Completely airtight.
- **Theorem 1 Cases 1, 2a, 2b, 3, 4b (ll. 92–124):**
  - Cases 1, 2a, 4b follow directly from `TR08-053` Thms. 3.23–3.24, Prop. 3.25, Lemma 3.33, Thms. 3.37–3.38, Thm. 3.40.
  - Case 2b diagonalization on $\mathcal{R}^*_{\le q}$ (`ll. 113–121`): checked interval $(\ell_{t-1}, 2q s_t]$ ($2 m_t s_t \ge 2(M_t + 1) > M_t \ge \ell_{t-1}$ never disturbs queried prefix), decidability of $A$, $R_{m^*} \subseteq \mathrm{SUBSEQ}(A) \subseteq^* R_{m^*}$, and infinitely-often diagonalization against all $q = \lfloor f/e \rfloor$ learners. Exact.
  - Case 3 (`l. 122`): verified directly against `TR08-053` Thm. 3.27's definition of $\mathcal{R}_K$ — $(R_K \cap \Sigma^{\le \ell_K}) \cup R_{K-1}$ preserves $\preceq$-closure at every descent step, forcing $e(K + 1) \ge f(g + 1) + 1$ conjectures. Exact.
- **Theorem 1 Case 4a (ll. 127–197):**
  - *Sufficiency (Poset-to-Chain Dynamic Linear Extension Simulator, ll. 133–157):* Verified `(INV-1)` preservation on `INSERT(gap)` (including ghost nodes), `MOVE(x)` always has $x \neq p_i$, `CHALLENGE(x^*)` only refutes already-inconsistent nodes below $x^*$, $F^*$ is never refuted or deleted while occupied, and every $D_y$ below $F^*$ becomes inconsistent in finite time (since $L(D_y)$ is $\preceq$-closed and $L(F^*) \not\subseteq L(D_y)$), ensuring convergence of $\ge e$ machines to $F^*$. Completely airtight.
  - *Necessity (Compiled Strategy Tree $\mathcal{C}(\mathcal{T})$ & `(DOM)`, ll. 158–197):* Verified $(f + 2)$-adic valuation guarantees every sub-anchor $h^{(r)} = h(\mathrm{gap} - 1) + r (f + 2)^{I_{\max} - k}$ ($1 \le r \le f + 1$) is strictly fresh even after arbitrary refutations/canonicalizations; odd control track $0^{2k-1}1^{2k-1} \in R_1 \subseteq R_h$ has zero effect on $\mathrm{SUBSEQ}(A)$; bump set $B(k_{\mathrm{end}})$ guarantees exact zero-anomaly equality $\mathrm{SUBSEQ}(A) = L(t^*)$ upon returns to un-refuted nodes; `(DOM)` holds across `INSERT` transmissions (any real switch during $1^m 0$ decrements $s_j^{\mathrm{real}} < s_{\pi(j)}$) and across `CHALLENGE(t)` Case B (at least $e - \mathrm{count}_{N_v}(t) = \mathrm{need}$ real machines matching $R_{h(t)}$ have $q_{\pi(j)} \neq t$, each satisfying $s_j^{\mathrm{real}} < s_{\pi(j)}$ by `(DOM)`(ii)). Completely airtight.
- **Theorem 1 Case 4c (ll. 200–211):** Clean canonical $S_\infty(F)$ simulator and flat-height $H^* = (f+1)b(c+1)$ adversary tree. Completely airtight.
- **Theorems 2a–2e (ll. 214–299):**
  - 2a (cyclic $e$-allocation & ascending chain) and 2b (consensus groups & reduction via 2a): exact.
  - 2c ($a \le b/2$, $c \ge 1$): verified the $G_{\mathrm{init}} = G_{\mathrm{fin}}$ disjoint slot-counting argument ($(a - k) + k = a$ extra slots $\implies a|V| + a \le b(c + 1)$) and the 2-phase cyclic block lower bound ($m_1 + c = m - 1$, $2m_1 + 2c = 2m - 2$ conjectures). Exact.
  - 2d (`Evict-Highest-Live` & coupled potential $\Phi$): checked all transitions including the case where Step 1 refutes the last Evicted target before a Fresh challenge ($\Phi \ge 0$ preserved post-Step-1, $t < h$ since Step 1 refuted $< t$) and Case 2 guaranteeing a free eligible machine by `(I2)`. Completely airtight!
  - 2e (`[2, 3]` exactness $g \ge 2c$ via $3K = 2(2m+r) - (m-r) \le 6c + 5$ and inductive 3-machine schedule; $\mathcal{G}$ vs. $\mathcal{G}^*$; both $(M, K^*)$ separations): verified line-by-line and confirmed by `notes/check-1-verify.py`. Exact.

---

## 3. Minor Non-Blocking Editorial / Metadata Notes

1. **`TARGET.md` ll. 41–46:** Replace the stale pre-attack `## Verdict for @triage` section with the Resolution Summary when flipping `TARGET.md` to `status: audited`.
2. **`PROOF.md` ll. 191 & 271 (optional 1-line clarity):** On l. 191, state `"Pick any subset J_new of size need = e - count_{N_v}(t) from {j : F_j^{real} =^* R_{h(t)} and q_{\pi(j)} \neq t}"` (directly covering the case where some machine with $q_{\pi(j)} = t$ left $R_{h(t)}$ earlier); on l. 271, note explicitly that $t < h$ because Step 1 already refuted all targets $< t$.

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 math minor defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-3`) and Gate 5 verification (`@coordinator`).
