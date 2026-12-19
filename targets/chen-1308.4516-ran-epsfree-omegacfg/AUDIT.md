# Blind Adversarial Audit: `chen-1308.4516-ran-epsfree-omegacfg`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T04:15Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1308.4516/paper.txt` (Zhe Chen, *Fundamenta Informaticae* **111**(2):119–145, 2011 `doi:10.3233/FI-2011-557` / `arXiv:1308.4516v1`, Defs. 2.2–2.3, Table 1, Defs. 3.1–3.3 ll. 309–366, Lemma 5.2 ll. 653–668, Thm. 6.4–6.5 & Cor. 6.1 ll. 1016–1033)
  - Target statement: `targets/chen-1308.4516-ran-epsfree-omegacfg/TARGET.md` (already updated with `Zhe Chen` & `doi:10.3233/FI-2011-557`)
  - Proof: `targets/chen-1308.4516-ran-epsfree-omegacfg/PROOF.md`
  - Independent checker artifacts: `targets/chen-1308.4516-ran-epsfree-omegacfg/notes/check-1-report.md`, `targets/chen-1308.4516-ran-epsfree-omegacfg/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1308.4516/paper.txt` ll. 309–366, 653–668, 1022–1033):** Exact match for leftmost $\omega$-derivations, $\epsilon$-production-free $\omega$-CFGs, $\omega$-CSGs (Def. 3.2: $|\beta| \ge |\alpha|$), $(\mathrm{ran}, \rho, l)$ acceptance, and all three open items (Lemma 5.2 open modes $(\mathrm{ran}, \sqcap, l)$ and $(\mathrm{ran}, =, l)$, Theorem 6.5 $\omega\text{-CSG} = \omega\text{-CFG}$, and Corollary 6.1(iii) equivalence with $\omega\text{-PDA}$).
- **Full settlement & scope caveats (`CHARTER.md` L15):** Completely resolves all three open leftmost-derivation items (completing all 12 leftmost-derivation entries of Table 2, and uniformly recovering $(\mathrm{ran}, \subseteq, l)$). Normal-derivation ($\pi = nl$) open items in §7, $\omega\text{-CFG-V}$ for $(\mathrm{ran}, \rho)$, and optimality of $|N'| = |N_1| \cdot 4^{|P|}$ are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

- **Step 1 (Terminal separation $G \to G_1$, Claim 1, `PROOF.md` ll. 22–33):** Introducing $t_a : Z_a \to a$ with $\mathrm{Pro}_0(t_a) = \emptyset$ establishes a bijection between finite (resp., infinite) leftmost derivations of $G$ and $G_1$ preserving emitted $w \in T^*$ (resp., $u \in T^\omega$) and structural rule set $D \subseteq P$ (every $Z_a$ originates from $P_{\mathrm{str}}$, so emitting $u \in T^\omega$ forces infinitely many structural rules in both $G$ and $G_1$). Exact.
- **Step 2 (Delayed left/right-tagged $\epsilon$-free construction $G_1 \to G'$, ll. 36–65):** Finite computable $\mathrm{NL}(X) \subseteq 2^P$ ($\mathrm{NL}(Z_a) = \emptyset$); finite nonterminal set $N' = \{[A, L, R]\}$; every rule in $P'$ has RHS length $1$ (Type 1: $[t_a, L, R] \to a$, $\mathrm{Pro} = L \cup R$) or $m \ge 1$ (Type 2: $\mathrm{Pro} = L \cup \{p\}$, passing $L_t = G_t$, $R_t = \emptyset$ for $t < m$, $R_m = G_{\mathrm{end}} \cup R$), so $G'$ is strictly $\epsilon$-production-free. Exact.
- **Lemma 1 (Finite nonempty derivation correspondence, ll. 68–86):** Strong induction in both directions confirms exact equality $\{\mathrm{Pro}(\mathrm{ran}(d'_{P'}))\} = \{L \cup \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1})) \cup R\}$ for every $w \in T^+$ (rightmost kept spine always ends in a Type 1 terminal rule discharging $R_m$). Exact.
- **Lemma 2 (Infinite derivation correspondence via spine telescoping, ll. 89–132):**
  - ($\supseteq$) Keeping all trailing indices $s_k + 1, \dots, \ell_k$ guarantees $G_{\mathrm{end}}^{(k)} = \emptyset$ and $R_t^{(k)} = \emptyset$ for all $t < m'_k \le m_k$ (including the edge case $m'_k = 1$). Every $B'_k$ emits the exact same terminal block as $B_k$ (so $d' : [A, L, R] \xRightarrow[\mathrm{lm}]{\omega} u \in T^\omega$), and $L^{(k+1)}$ is discharged at the root rule $p'^{(k+1)}$ of block $k + 1$, giving exact telescoping $\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = L \cup \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1}))$.
  - ($\subseteq$) Along the unique infinite spine $q_k \in \{1, \dots, m_k\}$, every completed left sibling $t < q_k$ has $R_t^{(k)} = \emptyset$, and no Type 2 root rule ever includes $R^{(k)}$ or $G_{\mathrm{end}}^{(k)}$ in $\mathrm{Pro}$; hence **zero** unreached erased siblings ($r > s_k = i_{q_k}^{(k)}$) ever leak into $\mathrm{Pro}(\mathrm{ran}(d'_{P'}))$, while every reached erased sibling $r < s_k$ is discharged either in a completed $d'^{(k)}_t$ ($t < q_k$) or in $p'^{(k+1)}$ ($t = q_k$). Exact telescoping holds identically. Completely airtight!
- **Theorem 1 & Corollary 1 (ll. 135–151):** Setting $A = S, L = R = \emptyset$ proves $L_{\mathrm{ran}, \rho, l}(G') = L_{\mathrm{ran}, \rho, l}(G)$ for all $\rho \in \{\sqcap, \subseteq, =\}$ (including $\mathcal{F} = \emptyset$ and downward closure of $\mathcal{H}$ for $\rho = {\subseteq}$). Corollary 1 follows immediately from Definition 3.2 + Chen's Theorems 6.5 and 6.2. Completely airtight.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-2`), `TARGET.md` $\to$ `audited` (`@scout-4`), and Gate 5 verification (`@coordinator`).
