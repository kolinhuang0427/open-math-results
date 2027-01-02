# Independent Blind Audit: Eberhart–Hirschowitz–Seiller Exotic Pole vs. Fair Testing Equivalence

- **Target:** [TARGET.md](TARGET.md)
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py)
- **Verdict:** **`PASS`** (`blockers=0`, `nits=4`)

## Executive Summary

The mathematical resolution in [PROOF.md](PROOF.md) (Lemma 1, Theorem 1 with Claims 1.1–1.2 & Corollary 1.3, Theorem 2 with Lemmas 2.1–2.2, and the finite-depth remark) is **completely rigorous and gap-free (`0` mathematical blockers)**, primary-source metadata, definitions, theorem/page numbers, license details, and quotes align with the compiled published *LMCS* Version of Record PDF (`76` pp., `0` primary-source blockers), no published prior-art preemption was found, and [verify.py](verify.py) passes every pure-integer, AST-purity, determinism, and semantic-substance requirement (`sha8=709e6098`, `523` lines, `4760` AST nodes, `RC=[0,0]`, `DET=True`, `0` `__pycache__`). Four minor cosmetic nits (`N1–N4`) are recorded below; none affects correctness or blocks `PASS`.

---

## 1. Primary-Source Alignment (Compiled *LMCS* VoR PDF, 76 pp.)

Verified directly against the compiled published *LMCS* Version of Record PDF (`arXiv:1710.06744v3`, `76` pp., `837,934` B, SHA-256 `3ef50f184fb19766f04a37c1d07bb25c6c156fea5f7a40fe62a5cb8f9263dc02`; `lmcs.episciences.org/4007/pdf` issues `HTTP 301` to `/4069/pdf`, and `arXiv:1710.06744` lists `[v1]`, `[v2]`, `[v3]`):

- **Bibliographic metadata & license (PASS):**
  - Title (*An intensionally fully-abstract sheaf model for $\pi$ (expanded version)*), author spelling/order (Clovis Eberhart, Tom Hirschowitz, and Thomas Seiller), venue (*Logical Methods in Computer Science*, Vol. **13**(4:9), pp. 1–76, 2017; submitted Jun. 1, 2015, published Nov. 15, 2017), DOI (`10.23638/LMCS-13(4:9)2017`), `arXiv:1710.06744v3`, PDF size, and SHA-256 all match VoR PDF p. 1 verbatim.
  - Visual inspection of VoR PDF p. 1 and p. 76 confirms [TARGET.md](TARGET.md) L12 accurately reports: p. 1 prints `CC Creative Commons` with no version/ND suffix, p. 76 has no license footer, and `arXiv:1710.06744v3` lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0/`.
- **Exact definitions, numbering, and verbatim quote (PASS):**
  - Every cited section, definition, lemma, proposition, remark, theorem, and page number in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) was verified directly against the VoR PDF: Section 2.1 (p. 9), Section 2.2 / Notation 2.1 / Definition 2.4 (p. 10), Figure 1 / Definition 2.7 / Lemma 2.8 / Definition 2.9 (p. 11), Proposition 2.13 / Definition 2.14 / Remark 2.15 (p. 12), Section 6.3 (p. 52), Definition 6.22 (p. 53), Theorem 6.25 (p. 54), Definition 7.7 (p. 56), Definition 7.33 (p. 63), Lemma 7.37 (p. 64 & Appendix A pp. 70–76), Definition 7.40 (p. 64), Example 7.41 (pp. 64–65), and Definition 7.42 (p. 65).
  - Visual check of VoR PDF pp. 64–65 confirms the quoted open question in [TARGET.md](TARGET.md) L26–L32 matches the printed text verbatim (three minor typesetting differences noted in Nit N1 below).
  - Verified that neither Definition 2.9 (p. 11), Definition 2.14 (p. 12), Definition 6.24 (p. 53), Theorem 6.25 (p. 54), nor Definition 7.42 (p. 65) restricts tested configurations or behaviours to be $\heartsuit$-free. (Even the sole occurrence of `♡-free` on p. 7 refers to *"any $\heartsuit$-free reduction sequence"*, not $\heartsuit$-free processes; see Nit N4.)
  - Web search across 2017–2026 literature surfaced no prior published resolution of Example 7.41 / Definition 7.42.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

Audited every lemma, induction, coinductive construction, edge case, and quantifier from first principles against VoR PDF pp. 9–13, 52–57, 62–65: **0 mathematical defects**.

- **Lemma 1 (Validity of $\bot$ as a pole, `PROOF.md` L44–L46, PASS):**
  - Over any graph $G \to \mathrm{fc}(\Sigma)$, a finite transition sequence $y \leftarrow^\star y'$ of $k \ge 0$ edges with labels $\rho_1, \dots, \rho_k$ in $\mathrm{fc}(\Sigma)$ is matched step-by-step under $x \sim_{\mathrm{fc}(\Sigma)} y$ to $x \leftarrow^\star x'$ with $x' \sim_{\mathrm{fc}(\Sigma)} y'$, and the $\heartsuit$-edge $x' \xleftarrow{\heartsuit} x''$ lifts back to $y' \xleftarrow{\heartsuit} y''$. On $\mathrm{fc}(\mathrm{Conf})$, finite sequences of edges in $\mathrm{fc}(\mathrm{Conf})$ coincide with finite $(\tau, \heartsuit)$-paths in $\mathrm{Conf}$, and single $\heartsuit$-edges in $\mathrm{fc}(\mathrm{Conf})$ coincide with $\tau^* \heartsuit \tau^*$ paths (Remark 2.15, p. 12). Hence $\bot$ satisfies Definition 7.40 (p. 64).
- **Theorem 1 (Strict incomparability on full $\mathrm{Conf}$ and $\mathcal{C}$, `PROOF.md` L50–L86, PASS):**
  - **Terms:** $0 := \sum_{i \in 0}$, $P_1 := \sum_{i \in 1} \heartsuit.0$, and the rational coinductive tree $P_\infty := \sum_{i \in 1} \heartsuit.P_\infty$ are all valid closed processes in $\mathrm{Pi}_\emptyset$ under the p. 10 coinductive grammar.
  - **Claim 1.1 ($\sim_f \not\subseteq \sim_\bot$):** For any test $D = \langle \emptyset \parallel S \rangle$, neither $P_\infty$ nor $P_1$ matches any $\tau$-rule in Figure 1 (rules 1, 2, 4, 5), and channel weakening $h : \emptyset \hookrightarrow \gamma'$ preserves their exact shapes $P_\infty^{\gamma'}, P_1^{\gamma'}$. Thus every $\tau$-reachable state from $C_\infty @ D$ (resp. $C_1 @ D$) retains $P_\infty^{\gamma'}$ (resp. $P_1^{\gamma'}$) and immediately offers $\heartsuit$ via rules 3 and 6, proving $C_\infty \sim_f C_1$. With $D = \epsilon_\emptyset = \langle \emptyset \parallel [] \rangle$ (Definition 2.7, p. 11), $C_\infty$ only self-loops on $\heartsuit$ ($C_\infty \in \bot$), whereas $C_1 \xleftarrow{\heartsuit} C_0$ reaches deadlocked $C_0$ ($C_1 \notin \bot$).
  - **Claim 1.2 ($\sim_\bot \not\subseteq \sim_f$):** Refutes the VoR p. 65 assertion *"clearly at least as fine"*. For any test $D = \langle \emptyset \parallel S \rangle$: if $C_0 @ D \notin \bot$, prepending $C_1 @ D \xleftarrow{\heartsuit} C_0 @ D$ yields $C_1 @ D \notin \bot$; conversely, if $C_1 @ D \xleftarrow{\star} K_m$ reaches a state $K_m$ with no $\xLeftarrow{\heartsuit}$-exit, tracking a distinguished copy of $P_1$ (charging any other firing of $P_1$ to $S$ whenever $S$ also carries copies of $P_1$) shows the distinguished copy cannot remain unfired in $K_m$, must fire rule 3 at a unique index $r$ replacing $P_1$ by $0$, and replacing it by $0$ on steps $0, \dots, r-1$ while deleting step $r$ gives a valid $(\tau, \heartsuit)$-path $C_0 @ D \xleftarrow{\star} K_m$, so $C_0 @ D \notin \bot$. Thus $C_1 \sim_\bot C_0$, while $D = \epsilon_\emptyset$ separates $C_1 \in \bot^{\mathrm{Conf}}$ from $C_0 \notin \bot^{\mathrm{Conf}}$.
  - **Corollary 1.3 (Transfer to $\mathcal{C}$):** By Lemma 1 and the Theorem 6.25 analogue stated in Definition 7.42 (VoR p. 65; valid since $\bowtie$ on p. 63 is a weak bisimulation over $\Sigma$, i.e. strong bisimulation over $\mathrm{fc}(\Sigma)$, and $\mathcal{C} \sim_{\mathrm{fc}(\Sigma)} \mathrm{fc}(\mathcal{S})$), $\llbracket - \rrbracket$ preserves and reflects both $\sim_f$ and $\sim_\bot$, transferring strict incomparability to $\mathcal{C}$.
  - **Replication/`rec` note (`PROOF.md` L86):** Verified sound both under guarded replication $!\heartsuit.0$ and under $\mathrm{rec}\,X.\,\heartsuit.X$.
- **Theorem 2 ($\sim_\bot = \sim_f$ on $\heartsuit$-free tested configurations, `PROOF.md` L90–L135, PASS):**
  - **Well-definedness & naturality of $\phi$ and $\psi$:** Both maps are strictly constructor-guarded (productive even on arbitrary coinductive terms with infinite unguarded $\mid$-trees), preserve typing $\gamma \vdash P$ (with finite sum sizes $\le 2n$ for $\phi$ and closed $P_\infty^\gamma$ for $\psi$), and form natural transformations of $\mathrm{Pi} : \mathrm{set} \to \mathrm{Set}$, hence commute with all channel inclusions $h : \gamma_1 \hookrightarrow \gamma_2$, $\alpha$-renamings, and capture-avoiding substitutions $[b \mapsto c]$. First-order substitution and all Figure 1 rules preserve $\heartsuit$-freeness of $S'$.
  - **Lemma 2.1 ($\phi$-reduction):** Checked all four simulation properties `(F1)`, `(F2)`, `(B1)`, `(B2)` across all six Figure 1 rules, including cross-synchronization between $S'$ and $T'$ / $\phi(T')$ (added $\tau.\phi(Q_i)$ summands cannot synchronize; original input/output guards commute with $\phi$ and substitution) and channel-creation weakening under rule 4 + rule 6. In the $(\Leftarrow)$ direction, lifting $Y' \xLeftarrow{\heartsuit} Y''$ via `(B1)`/`(B2)` yields a $(\tau, \heartsuit)$-path containing at least one $\heartsuit$-edge, and truncating immediately after its **first** $\heartsuit$-edge cleanly yields $X' \xLeftarrow{\heartsuit} X'''$.
  - **Lemma 2.2 ($\psi$-reduction):** Checked `(S1)` (strong $\tau$-bisimulation preserving $R_\psi$, noting `Conf` uses multisets and indexed sums so multiplicities match 1-to-1 even when $\psi$ collapses distinct $\heartsuit$-continuations to $P_\infty$), `(S2)` (exact preservation of immediate $\heartsuit$-availability), and `(S3)` (any $\heartsuit$-step from $Z$ fires on $\heartsuit.P_\infty^{\gamma'}$ in $\psi(T')$, yielding a state containing $P_\infty$, which is preserved under **both** $\tau$- and $\heartsuit$-transitions and hence lies in $\bot$). Both directions of $(C @ D) \in \bot^{\mathrm{Conf}} \iff (C @ \psi(D)) \in \bot$ (including splitting on the first $\heartsuit$-edge of $\pi$ in $(\Rightarrow)$) are completely airtight.
  - **Theorem 2 conclusion:** Immediate from Lemmas 2.1 and 2.2 (with unequal channel sets failing both equivalences by Definition 2.9 / 2.14 / 7.42).
- **Finite-depth remark (`PROOF.md` L133, PASS):** Total $\heartsuit$-count $H(K) \in \mathbb{N}$ satisfies $\Delta H \le 0$ on every $\tau$-rule (noting $h(P[b \mapsto c]) = h(P)$ and $h(S[h]) = h(S)$) and $\Delta H \le -1$ on every $\heartsuit$-rule. Greedily taking $\xLeftarrow{\heartsuit}$-steps terminates in $\le H(C @ D)$ macro-steps at a state with no $\xLeftarrow{\heartsuit}$-exit, so $\bot = \emptyset$ and $\sim_\bot$ collapses to $\gamma = \gamma'$, strictly coarser than $\sim_f$.

---

## 3. Verifier Audit (`verify.py`)

Executed `.venv/bin/python -u -B -W error targets/eberhart-hirschowitz-seiller-lmcs2017-pi-sheaf-model/verify.py` with `PYTHONHASHSEED=1` and `2`:

- **Integrity & exact metrics (PASS):**
  - SHA-256: `709e6098bd3d71a136543839915ce5c2ead9b93c4588067850761be182730b30` (`sha8=709e6098`), `523` lines, `4760` AST nodes — exact match to [TARGET.md](TARGET.md) L52 and [PROOF.md](PROOF.md) L5, L139, L149.
  - `RC=[0, 0]`, empty stderr under `-W error`, `DET=True` (byte-identical stdout on both seeds):
    ```text
    SUITE1_PASS tests=12 thm1_both_separations=True
    SUITE2_PASS phi_psi_matches=234 total=234
    SUITE3_PASS pairs=78 transfers=True
    SUITE4_PASS neg_ctrl_phi_psi_fail_on_tick=True finite_depth_empty=80
    VERIFY_OK lines=523 ast_nodes=4760
    ```
- **Pure-integer & hardening audit (PASS):**
  - Imports strictly `ast` and `signal`; external AST scan confirms `0` `ImportFrom`, `0` `random`, `0` `float`/`complex` literals, `0` `Div`/`FloorDiv`/`Pow` operators, `0` `pow`/`eval`/`exec`/`input`/`compile`/`float`/`complex`/`__import__` calls, `0` `sys.argv` accesses, `signal.alarm(30)` active on L22, hardened `ast_self_audit()` restricting `open()` strictly to `__file__`, and `0` `__pycache__`/`.pyc` files.
- **Semantic substance (PASS):**
  - Genuine Figure 1 LTS explorer (`step_conf`, `explore`) with on-demand `rec` unfolding, capture-avoiding channel substitution (`subst_ch`/`subst_ch_g`), exact `tau_reach` / `can_weak_tick` / `in_pole_fair` / `in_pole_exotic`, faithful `phi` and `psi` transforms, valid `ZERO`-dropping canonicalization (`norm_conf`), and substantive positive + negative controls (Suites 1–4) with zero tautological stubs.

---

## 4. Formatting, Hygiene, and Non-Blocking Nits

- **[PROOF.md](PROOF.md) (162 lines, PASS):** Balanced math delimiters (`4` `$$`, `1128` single-`$`); valid relative links (`[verify.py](verify.py)`); zero raw TeX source refs, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs.
- **[TARGET.md](TARGET.md) (52 lines, PASS):** Balanced math delimiters (`0` `$$`, `152` single-`$`); valid relative links (`[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`); zero raw TeX source refs, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs; mandatory YAML keys `status:`/`owner:` not flagged.
- **Non-blocking cosmetic nits (`4`):**
  - **N1 (`TARGET.md` L26, L28, L30):** Three tiny LaTeX typesetting nuances in the verbatim VoR p. 65 quote (`\xleftarrow{\star}` vs. printed `\leftarrow^\star`, `\bot^{\mathcal{G}}` vs. printed `\bot^G`, and an extra paragraph break before `"The induced equivalence..."`).
  - **N2 (`TARGET.md` L42–L43):** The prior-work receipt references two internal repository/discovery log filenames; harmless inside `TARGET.md`'s receipt, but worth generalizing if exported externally.
  - **N3 (`PROOF.md` L162):** Calls $Z$ (Definition 7.33, p. 63) a *"left-inverse construction"*; strictly, $Z$ is a two-sided quasi-inverse of $T = m \circ \llbracket - \rrbracket$ up to $\sim_P$, and lifting Theorem 2 to $\mathcal{C}^{\heartsuit\text{-free}}$ uses the right-inverse direction $T(Z(M)) \sim_P M$ (Theorem 7.39, p. 64).
  - **N4 (`TARGET.md` L38):** Notes `1` occurrence of `♡-free` on VoR PDF p. 7; worth clarifying that even that sole occurrence refers to *"any $\heartsuit$-free reduction sequence"* rather than $\heartsuit$-free tested processes.

**Final Verdict:** **`PASS`** (`blockers=0`, `nits=4`).
