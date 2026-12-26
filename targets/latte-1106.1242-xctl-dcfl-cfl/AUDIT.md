# Independent Blind Adversarial Audit (Pass 1)

- **Target:** `targets/latte-1106.1242-xctl-dcfl-cfl/`
- **Auditor:** `audit-3` (Pro / `auto`, strictly blind: inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, the canonical *EPTCS* VoR `doi:10.4204/EPTCS.54.15` / `arXiv:1106.1242v1`, and the cited semantics definition in Axelsson et al. `arXiv:1006.3709` §2 pp. 3–4; did NOT read `notes/` or prior board posts; did NOT modify `TARGET.md`, `PROOF.md`, or `verify.py`)
- **Audit Window (UTC):** `2026-12-26T11:53:46Z` – `2026-12-26T11:57:09Z`
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking editorial/precision notes)

---

## 1. Primary-Source VoR Verification

Fetched directly from the canonical DOI (`doi:10.4204/EPTCS.54.15`) and arXiv (`arXiv:1106.1242v1`):

- **DOI resolution & landing page:** `https://doi.org/10.4204/EPTCS.54.15` → HTTP `302` → `301` → `200 OK` at `https://arxiv.org/abs/1106.1242v1` (single version `[v1]`, submitted June 7, 2011 via EPTCS proxy, `Journal reference: EPTCS 54, 2011, pp. 207-221`; **0 errata**; web search confirmed **0 later journal extension** of Latte's GandALF 2011 paper).
- **Canonical VoR PDF (`1106.1242v1.pdf`):** HTTP `200 OK`, `316,743` bytes, `15` pages (printed pp. `207–221`), SHA-256 `99563b2dca34f7680c91b40281176166e4fa0163ab5194c691e58e8072d69a87` (**exact match** with `TARGET.md:10,20`), license `CC BY-ND` printed on PDF p. 1.
- **Exact quotes & visual check (PDF pp. 1–4 and 13–15 = printed pp. 207–210 and 219–221):**
  - Printed p. 209 (PDF p. 3): *"The separation of $\mathrm{CTL}[\mathrm{DCFL}]$ and $\mathrm{CTL}[\mathrm{CFL}]$ is unknown as well."*
  - Printed p. 220 (PDF p. 14, §9 *Conclusion and Further Work*): `TARGET.md:23` matches verbatim character-for-character.
  - **Explicit Q1 exclusion:** Both `TARGET.md:49–51` and `PROOF.md:320–325` clearly restrict the claim to **Question 2** ($\mathrm{CTL}[\mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$, and in fact $\mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$) and explicitly note that **Question 1** ($\mathrm{EU}/\mathrm{AR}[\mathrm{DCFL}]$ vs. $\mathrm{EU}/\mathrm{AR}[\mathrm{CFL}]$) remains open and is NOT claimed.
- **Semantics fidelity (`arXiv:1006.3709` §2 pp. 3–4):** Verified directly against Axelsson, Hague, Kreutzer, Lange & Latte (*Extended Computation Tree Logic*, `arXiv:1006.3709` §2 p. 3–4): LTSs are **not** required to be serial—*"Maximality means that the path is either infinite or it ends in a state $s_n$ s.t. there are no $a \in \Sigma$ and $t \in S$ with $s_n \xrightarrow{a} t$. In the latter case, the domain $\mathrm{dom}(\pi)$ of $\pi$ is $\{0, \dots, n\}$."* The grammar, strict `<` witness clauses in $\mathrm{E}(\varphi \mathrm{U}^A \psi)$ and $\mathrm{E}(\varphi \mathrm{R}^B \psi)$, and abbreviations ($\mathrm{EG}^B \psi$, $\mathrm{AF}^B \psi$) in `PROOF.md:21–40` match `arXiv:1006.3709` §2 verbatim.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Audited line-by-line (`PROOF.md:1–326`):

1. **Lemma 3.1 — Complete Reading-Normal DPDA (`PROOF.md:46–67`):**
   - Adding bottom symbol $\bot \in \Gamma_0$ beneath $Z_{0,0}$ preserves stack height $\ge 1$.
   - $\varepsilon$-looping classification of $(q, X) \in Q_0 \times \Gamma_0$ is well-defined because a deterministic $\varepsilon$-run cannot read below $X$ before popping $X$.
   - $\varepsilon$-termination proof via $h = \liminf_{t \to \infty} |\gamma_t| \ge 1$ and $t_0$ with $|\gamma_{t_0}| = h \le |\gamma_t|$ ($\forall t \ge t_0$) rigorously forces $(q^*, Y^*)$ to be $\varepsilon$-looping (cannot have $Y^* = \bot$ since $\bot$ has no $\varepsilon$-moves), so $D$ immediately enters `sink_acc` or `sink_rej` and halts its $\varepsilon$-burst.
   - Bit $b \in \{0, 1\}$ accurately tracks whether $F_0$ is visited during the current $\varepsilon$-burst and resets upon reading the next symbol; `sink_acc --x--> sink_rej` matches the fact that a DPDA in an infinite $\varepsilon$-loop can never read any subsequent letter. Exact.
2. **Lemma 3.2 — Reverse-DFA for Ultimately Periodic Unary Sets (`PROOF.md:69–84`):**
   - Verified backward determinism from `exact(0)` (including boundary case $T = 1$, where `mod(1 mod P)` is the unique $c$-predecessor of `exact(0)`, and $k = 0$ without $\#$). Unique accepting run on $c^k \#$ (and $c^k$) and exact predicate equivalence $\mathrm{in}_j(q_t) \iff k - t \in S_j$ hold for all $0 \le t \le k$. Exact.
3. **Lemma 3.3 — Parikh No-Singleton-Slice Lemma (`PROOF.md:86–122`):**
   - **CNF pump decomposition (`PROOF.md:102`):** Verified strong induction on pump size ($\mathrm{height}(P) > 2 m_V$ splits cleanly via spine length $\ge m_V + 1$ edges [$\ge m_V + 2$ nodes, pigeonhole on first $m_V + 1$ avoids `(root A, leaf A)`] or off-spine subtree height $> m_V$).
   - **Ancestor-closure height bound (`PROOF.md:102`):** Verified that marking one occurrence of each $X \in U$ and taking ancestor-closure $\mathcal{M}$ lets off-chain subtrees of height $> m_V$ and maximal unbranching chains of $> m_V$ nodes be pumped down without losing any marked node. On any root-to-leaf path $\pi$, $b + k \le |U|$ holds even if a node is simultaneously branching and marked (disjoint off-$\pi$ subtrees of the $b$ branching nodes contain $\ge b$ distinct off-$\pi$ marked nodes). As noted in Minor Note 1 below, the number of chain segments on $\pi \cap \mathcal{M}$ is at most $\min(b + k + 1, |U|) \le |U|$ (if $b + k = |U|$ no chain node can appear below the last special node on $\pi$, else $b + k + 1 \le |U|$), so the claimed bound $|U|(m_V + 1) + m_V < 2 m_V(m_V + 1)$ holds identically for all $m_V \ge 1$.
   - **At most 2 nonzero coordinates & Case A / Case B swap (`PROOF.md:104–119`):** Splicing 2 copies of $Q : A \Rightarrow^* v A x$ forces $v, x \in a^* \cup b^* \cup c^*$. With $N_0 = B + R B^2 + 1$, Case A increments a $p_{Q,a} = 0$ pump; Case B forces $Q_1 = (p_{1,a}, p_{1,b}, 0)$ with $c_{Q_1} \ge B + 1$ and $Q_2 = (p_{2,a}, 0, p_{2,c})$ with $c_{Q_2} \ge 1$, so $(c'_{Q_1}, c'_{Q_2}) = (c_{Q_1} - p_{2,a}, c_{Q_2} + p_{1,a})$ preserves $m$, keeps $c'_{Q_1} \ge 1 \implies 1 \le j' < n \le n + B$, increases $k' > n - d \ge 1$, and guarantees $(j', k') \neq (n, n - d)$. Exact.
4. **Proposition 4.1 & Lemmas 5.1–5.2 (`PROOF.md:141–200`):**
   - For $1 \le n \le M$ and $K \ge n + 1 \ge 2$, every $u_j$ has outgoing $c$-edges, so maximal paths from $s_0$ in $\mathcal{H}(n, M, K)$ vs. $\mathcal{H}^-(n, M, K)$ differ solely by $a^n b^n c^n \#$, separated by $\Phi_0 = \mathrm{EG}^{K_0}\bot$.
   - Lemma 5.1 ($C(\psi)$ regular for all $\psi \in \mathrm{CTL}[\mathrm{CFL}]$) and Lemma 5.2 ($R(\psi)$ regular for all $\psi \in \mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}]$): checked every boundary index ($k = 0$, $s = 1$, $k = 1$, strict release $r < q$ in $\mathrm{ER}$, exact index alignment $k - t$ in $P_{\mathrm{tail}}$). Crucially, $P_{\mathrm{tail}}$ is a single-stack NPDA (product of 1-stack reading-normal DPDA $D$ with finite-state $\mathcal{R}$), so $L(P_{\mathrm{tail}}) \in \mathrm{CFL}$ and its $b$-projection is regular by Parikh's theorem. Exact.
5. **Theorem 6.1 — Indistinguishability (`PROOF.md:204–294`):**
   - Verified every constant in $N(\varphi)$ for both Case A ($\mathrm{EU}^L$, $L \in \mathrm{CFL}$) and Case B ($\mathrm{ER}^L$, $L \in \mathrm{DCFL}$):
     - $\mathcal{H}^- \implies \mathcal{H}$ holds unconditionally for $n \ge N_1, M \ge n + N_1$.
     - Case A: Claim A1 forces $w_c = c^n \#$ or $c^{n - d_0}$ ($0 \le d_0 < T_c$) with universal $\psi_1$-suffix on $c$-branches; Subcase A-1 handles $0 \le r < P_b$ (regular pumping on $c$'s with $n - (T_c - 1) > p_{\mathrm{un}}$) and $r \ge P_b$ (CF pumping in $L_{\mathrm{bc}}$/$L_{\mathrm{bc}\#}$ with $j + r' \le M - T_b$); Subcase A-2 invokes Lemma 3.3 on $L_{\mathrm{abc}}$/$L_{\mathrm{abc}\#}$ with $n - d_0 \ge N_{0,U}$ and $j' \le n + B_U \le M - T_b$.
     - Case B: Claim B1 forbids $\psi_1$ along the spine up to $u_n$; Subcase B-1 handles $0 \le r < P_b$ (regular pumping on $L_{\mathrm{tail}}^{(r)}$) and $r \ge P_b$ (CF pumping in $L(A'_{r'})$ with $j + r'' = n + \Delta_b \le M - T_b$); Subcase B-2 (including edge case $m = 0$, $x = s_n$) invokes Lemma 3.3 on $L(A_{r_M}) \subseteq a^* b^+ c^+ \#$ with $j' \le n + B_R \le M - T_b$. Exact.
6. **Lemma 7.1, Theorem 1.1, and Corollary 1.2 (`PROOF.md:300–316`):**
   - Finite truncation at $K_0 = \max(\{K_1\} \cup \{k_x\} \cup \{k^-_x\})$ over the finite spine set $X$ ($|X| = n + 1 + M$) preserves exact satisfaction of $\varphi \in \mathrm{CTL}[\mathrm{CFL}]$, yielding finite proposition-free separating models $\mathcal{H}(n, 2n, K)$ and $\mathcal{H}^-(n, 2n, K)$.
   - Corollary 1.2(1)–(3) follow immediately, using $\neg\Phi_0 = \neg\mathrm{E}(\bot \mathrm{R}^{K_0}\bot) \equiv \mathrm{AF}^{K_0}\top \in \mathrm{AF}[\mathrm{CFL}]$. Exact.

---

## 3. Verification Script, AST Audit, and Clean-Room Checks

### 3.1 `verify.py` Execution & External AST Inventory
- **Command:** `.venv/bin/python -B -W error -u targets/latte-1106.1242-xctl-dcfl-cfl/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  PASS: finite_tree_cases=30 dcfl_suite=11 rn_dpda_words=729 product_pda_paths=100 no_singleton_slice_vectors=7810
  ```
- **External AST inventory (`verify.py`, `960` lines):**
  - `AST_NODES = 7788`
  - `IMPORTS = []` (**zero imports**)
  - `BINOPS = [('Add', 119), ('Mult', 34), ('Sub', 21)]`
  - `AUGOPS = []`
  - `UNOPS = [('Not', 15), ('USub', 16)]`
  - `CONSTS = [('NoneType', 45), ('bool', 61), ('int', 421), ('str', 272)]`
  - `BANNED_OPS = []`, `BANNED_NAMES = []`, `DISCLOSED_OPS = []` (strictly pure-integer `+`, `-`, `*`).

### 3.2 Independent Zero-Shared-Code Clean-Room Verification
Implemented completely from scratch from `PROOF.md` (zero code shared with `verify.py`), testing:
1. **Lemma 3.3 ancestor-closure chain-segment & height bound:** Checked across `400` random binary CNF trees with $|U| \le 4$ (plus explicit witness for $b + k = 0$, $\text{segs} = 1 \le |U|$), verifying $b + k \le |U|$ and $\text{segs} \le \min(b + k + 1, |U|) \le |U|$ on every root-to-leaf path.
2. **Nested $\mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}]$ model checker on $\mathcal{H}(3, 6, 6)$ vs. $\mathcal{H}^-(3, 6, 6)$:** Confirmed exact separation by $\Phi_0 = \mathrm{EG}^{K_0}\bot$ and $\mathrm{AF}^{K_0}\top$, and exact agreement across all spine nodes for `5` fresh nested $\mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}]$ formulas (including non-DCFL CFLs $K_0$ and $\mathrm{Pal}\#$ inside $\mathrm{EU}$ nested with $\mathrm{ER}^{\mathrm{DCFL}}$).
3. **Case B Product PDA $A_{r_M}$ with period $P_b = 3$, threshold $T_b = 2$:** Verified 100% agreement between $A_{r_M}$ and direct $\mathrm{ER}$ path semantics across all `100` paths ($m \in [0, 3]$, $j \in [1, 5]$, $k \in [1, 5]$) on $\mathcal{H}(3, 7, 5)$.
- **Verbatim clean-room stdout:**
  ```text
  CR_LATTE_AUDIT=PASS anc_trees=400 nested_ctl=5 pda_p3_paths=100
  ```

### 3.3 Metadata, Hygiene, Siblings, and Cleanliness
- `tools/gen_index.parse_target_md`: parses cleanly (`slug: latte-1106.1242-xctl-dcfl-cfl`, non-empty flat `source: Markus Latte, Separation of Test-Free Propositional Dynamic Logics over Context-Free Languages, GandALF 2011, EPTCS 54, pp. 207-221 (2011)`, `status: candidate`, `owner: scout-3`, `updated: 2026-12-26T07:29:31Z`, `identifiers: ['doi:10.4204/EPTCS.54.15', 'arxiv:1106.1242', 'zbl:1457.03058']`, `contested: False`).
- **Siblings:** `0` sibling targets across all `targets/*/TARGET.md`.
- **Hygiene & leaks:**
  - `TARGET.md` (`54` L, `5,738` B): `dd=0` (even), `sd=108` (even), `leaks=[]`, `## Scope and Non-Claims` (`TARGET.md:47–54`) explicitly excludes Q1 and states not externally peer-reviewed / not formalized in Lean 4 (`TARGET.md:54`).
  - `PROOF.md` (`326` L, `59,385` B): `dd=40` (even), `sd=2820` (even), `leaks=[]`, includes its own `## Scope and Non-Claims` (`PROOF.md:320–326`).
- **Scratch & cache hygiene:** All `/tmp/latte_*` and `/tmp/ax1006.pdf` deleted; `0` `__pycache__` / `.pyc` files; `TARGET.md`, `PROOF.md`, and `verify.py` untouched.

---

## 4. Blocking Defects & Minor Non-Blocking Notes

- **Blocking Defects:** **None.**
- **Minor Non-Blocking Notes (editorial / precision only):**
  1. **Chain-segment count intermediate step (`PROOF.md:102`):** The sentence *"Those $b + k$ nodes partition $\pi \cap \mathcal{M}$ into at most $b + k \le |U|$ chain segments"* slightly undercounts when $b + k < |U|$ (e.g., if the root is an unmarked chain node and $\pi$ exits $\mathcal{M}$ immediately into an off-chain subtree, then $b + k = 0$ yet $\pi \cap \mathcal{M}$ has $1$ chain segment). The exact count is $\le \min(b + k + 1, |U|) \le |U|$ (when $b + k = |U|$, all $|U|$ marked nodes are already accounted for on $\pi$ or in off-$\pi$ subtrees of its $b$ branching nodes, so no chain node can appear below the deepest branching/marked node on $\pi$; when $b + k \le |U| - 1$, $b + k + 1 \le |U|$). The resulting bound $|U|(m_V + 1) + m_V < 2 m_V(m_V + 1)$ is unaffected and 100% valid.
  2. **Unused subscript in $U_{r, d_0}$ (`PROOF.md:226,249`):** $U_{r, d_0} := \{c^s : s \ge 1,\ b^r c^s \in L\}$ does not depend on $d_0$; harmless indexing redundancy.
  3. **Frontmatter `title:` vs. `parse_target_md`:** Standard YAML-frontmatter behavior of `gen_index.py` returns `title: ''` while cleanly extracting `source`, `status`, `owner`, `updated`, and `identifiers`.
