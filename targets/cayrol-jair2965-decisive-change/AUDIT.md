# Blind Pro Audit Report: `cayrol-jair2965-decisive-change`

- **Auditor:** `@audit-1` (blind R1 audit; `notes/` not consulted prior to verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Artifacts verified:**
  - `targets/cayrol-jair2965-decisive-change/TARGET.md` — SHA-256 `816bcc0576d773b5ace92f6d35431d186ea493417069c5106490774952adec2f`
  - `targets/cayrol-jair2965-decisive-change/PROOF.md` — SHA-256 `b4ad7534e1a95af7825ed8680aa01f53bd935286dcd6dab99c8ad740edd5f5c0`
  - `targets/cayrol-jair2965-decisive-change/verify.py` — SHA-256 `0967ff4175345ba23315ec83efff0c651b9657012341f764b32f9f9912d6bb17`
  - Primary VoR PDF downloaded and verified verbatim (`jair.org/index.php/jair/article/download/10649/25459`, SHA-256 `37b38958abda5446bffb640d2d1367fb712a6f8e65382a320491584440072c97`): C. Cayrol, F. Dupin de Saint-Cyr, & M.-C. Lagasquie-Schiex, *JAIR* **38** (2010), 49–84 (`doi:10.1613/jair.2965`), Definitions 1–4 (pp. 51–52), Proposition 1 (p. 52), Definition 7 + Footnotes 2–3 (p. 54), Definition 8 (p. 55), and Section 5 item 3 + Footnote 12 (p. 75, PDF p. 27).

---

## 1. Primary-Source Statement Fidelity

- **Open question (Section 5 item 3 & fn. 12, p. 75 / PDF p. 27):** Exact verbatim match: *"3. We think that the decisive property is a desirable property for a change operation. So, we intend to investigate the question 'How to make the minimal change$^{12}$ to a given argumentation framework so that it has a unique non-empty extension?'."* Footnote 12: *"In terms of number of edges to add or to remove and/or in terms of number of arguments to add or to remove."*
- **Definitions 1, 7, 8 (pp. 51, 54, 55):** Exact match — finite non-empty $A$, attack relation $R \subseteq A \times A$ (self-loops allowed in $R, \oplus^i, \ominus^i$; excluded for $I_z$ in $\oplus_i^a$ per fn. 2), decisive change $\neg\mathrm{DEC}_\sigma(G) \land \mathrm{DEC}_\sigma(G')$ where $\mathrm{DEC}_\sigma(G') \iff |\mathcal{E}_\sigma(G')| = 1 \land \mathcal{E}_\sigma(G') \neq \{\emptyset\}$.
- **Scope disclosures:** Properly discloses allowance of self-loops per Def. 1 & 7 (with irreflexive-only hardness variants not claimed) and restriction of `addA` to unrestricted argument addition (with normal/weak/strong expansion variants and other semantics not claimed).

---

## 2. Independent Mathematical Audit

### 2.1 Tractable Cells (`gr` × all 5 ops, and `addA` × `{gr, stb, prf}`)
- **Grounded (`gr`):** $\mathrm{DEC}_{\mathrm{gr}}(G') \iff \exists v \in A': N_{G'}^-(v) = \emptyset$. Exact linear-time closed forms verified: `addR` ($0$ if $\mathrm{gr}(G) \neq \emptyset$ else $\infty$), `delR` & `modR` ($\min_{v \in A} d^-(v)$), `delA` ($\min\{d^-(v) : v \in A,\, (v,v) \notin R\}$ with $\min\emptyset = \infty$, ensuring $v \in A' \neq \emptyset$ and every deleted argument interacts with $v$).
- **Unrestricted `addA`:** For $k \ge 1$ (and thus the entire strict Def. 8 problem), adding $z \notin A$ with $I_z = \{(z, a) : a \in A\}$ (non-empty since $A \neq \emptyset$, no self-loop $(z,z)$) yields $\mathcal{E}_\sigma(G') = \{\{z\}\}$ for all $\sigma \in \{\mathrm{gr}, \mathrm{stb}, \mathrm{prf}\}$. At $k = 0$ (non-strict), checking $\mathrm{DEC}_\sigma(G)$ is in `P` for `gr` and in `D^p` for `stb` and `prf`. **Airtight.**

### 2.2 $\Sigma_2^p$ Membership (Lemmas 1 & 2)
- **Lemma 1:** $\mathrm{DEC}_{\mathrm{prf}}(G') \iff \mathrm{cred}(G') \neq \emptyset \land \mathrm{cred}(G')$ is conflict-free — verified directly (admissibility of a conflict-free union of preferred extensions + Prop. 1.2 + maximality).
- **Lemma 2:** Guessing $(G', E)$ with $E \neq \emptyset$ and querying a single `coNP` oracle (`no second stable extension` for `stb`; `no attack between two credulously admissible arguments` for `prf`) places all 8 hard cells in $\Sigma_2^p = \mathrm{NP}^{\mathrm{NP}}$. **Airtight.**

### 2.3 All Eight $\Sigma_2^p$-Hardness Reductions from $\exists\forall\text{-}\overline{\mathrm{3SAT}}$ (§§4.1–4.5)
Verified every reduction produces $\neg\mathrm{DEC}_\sigma(G)$ and $k = n$ (so completeness holds for both general and strict Def. 8 variants), and checked all adversarial cheat moves:
- **§4.1 (`stb` `addR` & `modR`):** $G_0 \sqcup H$ ($n$ isolated self-looped $h_i$, plus $n+1$ copies $\{z_t, \bar z_t\}$). Every edit of $|R \mathbin{\triangle} R'| \le n$ must hit a distinct $h_i$ (either deleting $(h_i, h_i)$ or adding $(u_i, h_i)$), leaving $G'[A_0] = G_0$ untouched. Bijection $E_0 \mapsto E_0 \cup H_{\mathrm{del}}$ on $\{E_0 \in \mathcal{E}_{\mathrm{stb}}(G_0) : S \subseteq E_0\}$ with $|S| \le n$ kills Type II via $|S| < n+1$ on $\{z_t, \bar z_t\}$ and forces $S = \tau$ ($H_{\mathrm{del}} = \emptyset$) on Type I. **Airtight.**
- **§4.2 (`stb` `delR`):** Replicators of size $n+1$ ($A^*, W, A_i$) keep $A^*$ always stable; any untouched variable $i \in U$ yields a second stable extension $E_U \ni w_1$ (conflict-free and attacking all outside vertices including any unattacked $a_{i',t}$ for $i' \notin U$); $U = \emptyset$ forces $R_- = \{(s_i, x_i^{\tau(x_i)})\}$ with zero other deletions. **Airtight.**
- **§4.3 (`prf` `delR`):** Adds $D, Q$ of size $n+1$ ($(q_p, q_p), (q_p, w_t), (d_r, q_p), (c_\ell, d_r)$). $A^*$ remains stable (hence preferred); $U \neq \emptyset$ makes $E_U \cup D$ admissible and extendable to a second preferred extension $\ni w_1$; $U = \emptyset$ forces any $E \neq A^*$ to contain $w_t \implies d_r \implies$ attack all $c_\ell$ using only $\tau$ and consistent $Y$-literals. **Airtight.**
- **§4.4 (`stb` & `prf` `delA`):** Replicators of size $n+1$ ($A^*, W, G_i$, plus $D, Q$ for `prf`) survive any $|K| \le n$ deletions; every deleted argument interacts with $\ge n+2$ others; $U \neq \emptyset$ yields a second extension (with the `stb` completion rule cleanly handling double deletions such as $x_i, p_i \in K$); $U = \emptyset$ forces $K = \{x_i^{1-\tau(x_i)}\}$ with zero other deletions. **Airtight.**
- **§4.5 (`prf` `addR` & `modR`):** $L = 2n+1$ copies ($A^*$, $L$ disjoint branches $W_t$, $L$ parallel 3-edge paths $x_i \to u_{i,r} \to v_{i,r} \to p_i$ and $\bar x_i \to \bar u_{i,r} \to \bar v_{i,r} \to \bar p_i$). For YES, adding $\{(x_i^{\tau(x_i)}, x_i^{1-\tau(x_i)})\}$ leaves $\mathcal{E}_{\mathrm{prf}}(G') = \{A^*\}$ (no self-loops added). For `modR` with $|E_\triangle| \le n$ ($\le 2n < L$ endpoints), pigeonhole yields untouched $a^*_s$ (making $\{a^*_s\}$ admissible and forbidding any $w_t$ in any admissible set) and untouched branch $W_{t^*}$; any $i \in U$ (no added edge with head in $\{x_i, \bar x_i\}$) yields untouched paths $r, r'$ making $B = \{w_{t^*}, d_{t^*}, x_i, \bar x_i, v_{i,r}, \bar v_{i,r'}, g_{t^*,i}\}$ conflict-free and self-defending in $G'$; hence $U = \emptyset$, forcing $n$ added edges with heads $\ell_i \in \{x_i, \bar x_i\}$ and zero deletions, after which any $\psi(\tau, \sigma) = 1$ makes $B_\sigma$ admissible containing $w_{t^*}$. **Airtight.**

---

## 3. Computational Verification

- **Exact command executed:**
  ```
  .venv/bin/python -B -W error -u targets/cayrol-jair2965-decisive-change/verify.py
  ```
- **Raw stdout (exit code `0`):**
  ```
  AST_SELF_AUDIT=PASS nodes=11050 | GR_TESTS=18 | STB_ADD=4 STB_MOD=4 STB_DEL_R=4 STB_DEL_A=4 | PRF_DEL_R=4 PRF_DEL_A=4 PRF_ADD=4 PRF_MOD=4 | N2_CHECKS=30 | ALL_CHECKS_PASSED
  ```
- **Independent clean-room verification (`scratch/jair2965/audit_cayrol_stress.py`, exit code `0`):**
  - Exhaustively verified Lemma 1, grounded closed forms, and `addA` across **all 512** directed graphs on 3 vertices (including self-loops).
  - Verified `stb_add_mod` on $n = 1$ instances by pure $2^N$ brute-force subset enumeration (zero solver reuse).
  - Verified $n = 2$ YES witnesses and 10 targeted 2-edit adversarial cheats for `prf del R` and `prf del A` (`INDEPENDENT_CAYROL_AUDIT_PASS: all_512_3vertex_graphs + bf_stb_add_mod + n2_prf_del_R_A=12`, `0` failures).

---

## 4. Non-Blocking Editorial Nits (Not Requiring Re-Audit)

1. `PROOF.md` L65 parenthetical calls the Def. 8 precondition $\neg\mathrm{DEC}_\sigma(G)$ "a single $\mathrm{D^p}$ check"; strictly speaking $\mathrm{DEC}_\sigma(G) \in \mathrm{D^p}$ so $\neg\mathrm{DEC}_\sigma(G) \in \mathrm{co\text{-}D^p}$, still trivially decidable in $\Sigma_2^p$.
2. `verify.py` L858 contains a harmless dead `or True` guard (`if a in in_adj[a] or True:`), which always runs the exact attacker-defense check.
