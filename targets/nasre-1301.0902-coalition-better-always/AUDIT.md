# Independent Blind Pro Audit — `nasre-1301.0902-coalition-better-always`

- **Auditor:** `@audit-1` (strictly blind Pro R1; `targets/nasre-1301.0902-coalition-better-always/notes/` NOT read)
- **Verdict:** **PASS** (`0` blocking defects, `3` minor non-blocking nits `N1–N3`)
- **Classification label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/nasre-1301.0902-coalition-better-always/verify.py`
- **Primary source:** `arXiv:1301.0902v1` (Meghana Nasre, *Popular Matchings -- structure and cheating strategies*, published as *Popular Matchings: Structure and Strategic Issues*, *SIAM J. Discrete Math.* **28**(3):1423–1448, 2014, `doi:10.1137/130926249`), cached at `tools/.arxiv_cache/eprint/1301.0902.src`.

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/nasre-1301.0902-coalition-better-always/TARGET.md` | `36fb54f2f80afdb2d893ca1d627234f8895a17a3c158723edf25f917b777d74e0` |
| `targets/nasre-1301.0902-coalition-better-always/PROOF.md` | `8e064229d7d051f51897af88cd5cf48eadfd52b9031f446bab7b877f0c551c11` |
| `targets/nasre-1301.0902-coalition-better-always/verify.py` | `b915c065e6969d4a645672834743b80a17206c5fae93624a04b1e4e3bec7a5eb` |
| `tools/.arxiv_cache/eprint/1301.0902.src` | `c1cd28e42451d64847a8cf9934a5333e866825bbc887b739b7ff86f2a4d50c70` |

---

## 2. Primary-Source Fidelity & `CHARTER.md` L15 Completeness

Checked directly against `full-version.tex` and `cheating-prelims.tex` extracted from `tools/.arxiv_cache/eprint/1301.0902.src`:

1. **Open problem (`full-version.tex:L1212–1214`):** Verbatim match — *"In this paper we presented cheating strategies for a single manipulative agent to get {\em better always}. We also studied the equilibrium of a non-cooperative game with all agents. It would be interesting to study how two or more agents co-operate and falsify their preference lists in order to get {\em better always}. We leave this as an open problem."*
2. **Better-always definition (`full-version.tex:L159–170`):** Verbatim match — $G$ and $H$ both admit popular matchings; (i) every popular matching in $H$ matches $a_1$ to a post at least as good as $p^*$ (most-preferred post $a_1$ gets in a popular matching of $G$), and (ii) some popular matching in $H$ matches $a_1$ to a post strictly better than $p^*$, assuming $p^*$ is not $a_1$'s true first-choice post. `COALITION-BETTER-ALWAYS` in `TARGET.md` and `PROOF.md` §1 lifts this faithfully to a given coalition $K \subseteq \mathcal{A}$ ($|K| \ge 2$).
3. **Model conventions (`full-version.tex:L254–273`, `cheating-prelims.tex:L12–48`):** Exact match — unique last-resort post $\ell(a)$ appended to each agent's list, Dulmage–Mendelsohn partition $(\mathcal{O}_1, \mathcal{E}_1, \mathcal{U}_1)$ of rank-1 graph $H_1$, `[AIKM07]` Theorem 1 ($M \cap E_1(H)$ maximum in $H_1$ and $M(a) \in f_H(a) \cup s_H(a)$ for all $a$), and partition $\mathcal{A} = \mathcal{A}_f \sqcup \mathcal{A}_{f/s} \sqcup \mathcal{A}_s$.
4. **Completeness (`CHARTER.md` L15) & explicit scope:** **PASS.** Theorem 1 completely settles `COALITION-BETTER-ALWAYS` with ties as **`NP`-complete** (contrasting with Nasre's $O(\sqrt{n}m)$ single-manipulator algorithm with ties):
   - Zero $\mathcal{A}_f$ helper agents in $K$ ($K \subseteq \mathcal{A}_{f/s} \cup \mathcal{A}_s$; every member strictly improves in the sense of `cheating-prelims.tex`).
   - Completeness uses strict length-2 true-list-only falsifications; soundness holds against arbitrary falsified preference lists with arbitrary ties over all of $\mathcal{P} \cup \{\ell(a)\}$, settling both restricted and unrestricted falsification models simultaneously.
   - `TARGET.md` and `PROOF.md` §7 cleanly scope out non-claimed variants (strict lists with arbitrary $|K|$, fixed constant $|K|$ with ties, existential coalition without $K$ given, and the separate optimal-popular-matching problem at `full-version.tex:L1217–1218`).

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Lemma 1 & `NP` Membership (`PROOF.md` §2)
- **Constrained popularity characterization (`PROOF.md:L39–55`):** For $F \subseteq E^*$, a matching $M \subseteq F$ is popular in $H$ iff $M$ covers both $\mathcal{A}$ and $\mathcal{O}_P$. By DM(b)–(c), any matching $M \subseteq E^*$ covering $\mathcal{A} \cup \mathcal{O}_P$ matches $\mathcal{O}_A$ into $\mathcal{E}_P$ via $E_1(H)$, $\mathcal{U}_A$ into $\mathcal{U}_P$ via $E_1(H)$ (with $|\mathcal{U}_A| = |\mathcal{U}_P| = |\mathcal{U}_1|/2$), and $\mathcal{O}_P$ into $\mathcal{E}_A$ via $E_1(H)$ (since $s_H(a) \subseteq \mathcal{E}_P$ is disjoint from $\mathcal{O}_P$). Thus $|M \cap E_1(H)| \ge |\mathcal{O}_A| + |\mathcal{O}_P| + |\mathcal{U}_A| = |\mathcal{O}_1| + |\mathcal{U}_1|/2$, which equals the maximum matching size of $H_1$.
- **Mendelsohn–Dulmage combination:** Because (a) covers $\mathcal{A}$ in $H^*_F$ and (b) covers $\mathcal{O}_P$ in $H^*_F[\mathcal{E}_A, \mathcal{O}_P] \subseteq H^*_F$, Mendelsohn–Dulmage yields a single matching in $H^*_F$ covering $\mathcal{A} \cup \mathcal{O}_P$.
- **`NP` membership:** Computing $p^*_a$ in $G$ and checking conditions (0), (i), and (ii) for a candidate profile $H$ reduce to $O(|K|)$ polynomial-time bipartite matching queries via Lemma 1. Completely sound (modulo minor nit `N1` at `L34`).

### 3.2 Lemma 2: Unbreakable Blocker Gadget (`PROOF.md` §3.1)
- **Setup:** $B = |K| + 1$ fresh posts $\mathrm{by}_{\tau,0}, \dots, \mathrm{by}_{\tau,B-1}$ (appearing in no non-$K$ agent's rank-1 tier), blocked post $d_\tau$, and two truthful agents $u^1_\tau, u^2_\tau \notin K$ with strict lists $d_\tau \succ \mathrm{by}_{\tau,0} \succ \dots \succ \mathrm{by}_{\tau,B-1} \succ \ell(\cdot)$.
- **Verification of (1)–(3):**
  1. $u^1_\tau, u^2_\tau$ each have degree $1$ in $H_1$ (adjacent only to $d_\tau$). At least one is unmatched in any maximum matching $M_1$ of $H_1$, hence $\in \mathcal{E}_1(H)$; by DM(c) $d_\tau \in \mathcal{O}_1(H)$, and the other agent of $\{u^1_\tau, u^2_\tau\}$ lies at alternating-path distance $2$ via $d_\tau$, so both $u^1_\tau, u^2_\tau \in \mathcal{E}_1(H)$ regardless of coalition edges incident to $d_\tau$.
  2. Every $H_1$-edge incident to $S_\tau = \{\mathrm{by}_{\tau,0}, \dots, \mathrm{by}_{\tau,B-1}\}$ goes to $K$. Since $|S_\tau| = |K| + 1 > |K|$, at least one post in $S_\tau$ is unmatched in $M_1$, hence $\in \mathcal{E}_1(H)$, so the unique minimum index $t^*_\tau$ exists and $s_H(u^1_\tau) = s_H(u^2_\tau) = \{\mathrm{by}_{\tau,t^*_\tau}\}$.
  3. By `[AIKM07]` Theorem 1, every popular matching $M$ of $H$ matches $\{u^1_\tau, u^2_\tau\}$ into the 2-post set $\{d_\tau, \mathrm{by}_{\tau,t^*_\tau}\}$, hence bijectively onto it.
- **Verdict:** Completely airtight against arbitrary coalition attacks.

### 3.3 Construction & Truthful Instance $G$ (`PROOF.md` §3.2–4)
- **Dimensions & polynomiality:** Given 3-SAT formula $\phi$ with $n \ge 1$ variables and $m \ge 1$ clauses ($r = 3$), $|K| = 5n + m$, $B = 5n + m + 1$, $|\mathcal{A}| = 13n + 6m$ (per variable: $t_{i,T}, s_{i,T}, t_{i,F}, s_{i,F}, r_i, u^1_{r_i}, u^2_{r_i}, a''_i, a'''_i, w_i, b_i, a_i, a'_i$; per clause: $e_{j,1}, e_{j,2}, e_{j,3}, u^1_{c_j}, u^2_{c_j}, c_j$). Total instance size is $O((n+m)^2)$. Edge cases with unused variables ($d_i = 0$), repeated literals, or tautological clauses work without modification.
- **Exact DM partition of $G_1$ (§4):**
  - Blockers: $d_\tau \in \mathcal{O}_1(G)$, $u^1_\tau, u^2_\tau, \mathrm{by}_{\tau,t} \in \mathcal{E}_1(G)$, $t^*_\tau = 0$.
  - Enforcer path $a''_i - m_i - r_i - m'_i - a'''_i$: $m_i, m'_i \in \mathcal{O}_1(G)$, $a''_i, r_i, a'''_i, d^z_i, d'^z_i \in \mathcal{E}_1(G)$.
  - Variable-clause component $\Gamma_i$: matching $M^{(i)}_1$ saturates all $7 + d_i$ posts and leaves only $w_i$ unmatched; alternating-path closure from $w_i$ is exact: $\mathcal{E}_1(G) \cap \Gamma_i = S_i = \{w_i, b_i, a_i, a'_i, s_{i,T}, s_{i,F}\}$, $\mathcal{O}_1(G) \cap \Gamma_i = P_i \cup \{\mathrm{fa}_i\}$, $\mathcal{U}_1(G) \cap \Gamma_i = \{t_{i,T}, t_{i,F}, p_{i,T}, p_{i,F}\} \cup \bigcup_{\mathrm{var}=i}\{e_{j,\iota}, q_{j,\iota}\}$.
  - Clause agents: $q_{j,\iota} \in \mathcal{U}_1(G)$ and $z^c_j \in \mathcal{E}_1(G)$ yield $s_G(c_j) = \{z^c_j\}$, while Lemma 2 blocks $\mathrm{dc}_j$.
  - Explicit witnesses in §4 item 5 verify $G$ admits a popular matching, $a_i, a'_i, b_i, a''_i, a'''_i \in \mathcal{A}_{f/s}$, and $c_j \in \mathcal{A}_s$ (zero $\mathcal{A}_f$ helpers).

### 3.4 Completeness ($\phi$ satisfiable $\implies$ YES-instance, `PROOF.md` §5)
- Given a satisfying assignment $\alpha$ with chosen true literal $\ell_{j,\iota_j}$ for each clause $C_j$, the strict length-2 true-list-only falsifications yield $H_1$ decomposing into: isolated posts ($\mathcal{E}_1$), blockers ($\mathrm{pr}_i, \mathrm{dc}_j \in \mathcal{O}_1$; $u^k_\tau \in \mathcal{E}_1$), anchors ($\mathrm{fa}_i \in \mathcal{O}_1$; $w_i, b_i \in \mathcal{E}_1$), enforcers ($m_i, m'_i \in \mathcal{O}_1$; $a''_i, a'''_i, r_i \in \mathcal{E}_1$), false-literal components $\Phi_{i,\bar{s}_i}$ (all posts $\in \mathcal{E}_1$, all agents $\in \mathcal{O}_1$), and true-literal components $\Theta_{i,s_i}$ (both $W_i = \emptyset$ and $W_i \ne \emptyset$ verified; in both cases $x_{i,s_i} \in \mathcal{O}_1(H)$ and $x_{i,\bar{s}_i} \in \mathcal{E}_1(H)$, giving $s_H(r_i) = \{x_{i,\bar{s}_i}\}$).
- Base matching $M_0$ saturates all $\mathcal{O}_1(H)$ and $\mathcal{U}_1(H)$ vertices via $E_1(H)$-edges and assigns every agent in $f_H \cup s_H$, proving **(0)**.
- Lemma 2 forces $u^2_{r_i}$ to occupy $\mathrm{by}_{r_i,0}$ in every popular matching of $H$, pinning each $a \in \{a_i, a'_i, b_i, a''_i, a'''_i\}$ to its chosen true rank-1 post (which belongs to $p^*_a$), and $c_j$ has $f_H(c_j) \cup s_H(c_j) = \{q_{j,\iota_j}, z^c_j\} \succeq_{c_j} z^c_j = p^*_{c_j}$, proving **(i)**.
- For each clause $C_j$ with $i = \mathrm{var}(\ell_{j,\iota_j})$ (hence $W_i \ne \emptyset$), swapping $\{c_j - z^c_j, e_{j,\iota_j} - q_{j,\iota_j}, t_{i,s_i} - p_{i,s_i}\} \mapsto \{c_j - q_{j,\iota_j}, e_{j,\iota_j} - p_{i,s_i}, t_{i,s_i} - g^t_{i,s_i}\}$ in $M_0$ preserves disjointness, membership in $f_H \cup s_H$, and $|M_j \cap E_1(H)| = |M_0 \cap E_1(H)|$ (two $E_1(H)$-edges replaced by two $E_1(H)$-edges, with $g^t_{i,s_i}$ unused in $M_0$), giving $M_j(c_j) = q_{j,\iota_j} \succ_{c_j} z^c_j$, proving **(ii)**.

### 3.5 Soundness (YES-instance $\implies$ $\phi$ satisfiable, `PROOF.md` §6)
- **Step 6.1 (Well-defined $\alpha$):** Condition (i) forces $M(a_i), M(a'_i) \in P_i$ and $M(a''_i) = m_i, M(a'''_i) = m'_i$ in every popular matching $M$ of $H$. Since $r_i \notin K$ has $f_H(r_i) = \{m_i, m'_i\}$, neither $m_i$ nor $m'_i$ can lie in $\mathcal{E}_1(H)$ (otherwise DM(c) puts $r_i \in \mathcal{O}_1(H)$, forcing $M(r_i) \in \{m_i, m'_i\}$, contradiction; see minor nit `N2`), so $M(r_i) \in s_H(r_i)$. Lemma 2(2)–(3) ensures $\mathrm{by}_{r_i, t^*_{r_i}} \in \mathcal{E}_1(H)$ is occupied by $\{u^1_{r_i}, u^2_{r_i}\}$, forcing $s_H(r_i) = \{x_{i,T}, x_{i,F}\} \cap \mathcal{E}_1(H) \ne \emptyset$. If both $x_{i,T}, x_{i,F} \in \mathcal{E}_1(H)$, DM(c) puts all four truthful agents $t_{i,T}, s_{i,T}, t_{i,F}, s_{i,F} \in \mathcal{O}_1(H)$, forcing them along rank-1 edges into $Q_i$; together with $a_i, a'_i, r_i$, $7$ distinct agents would match into the $6$-post set $Q_i$, contradiction. Thus $|\{x_{i,T}, x_{i,F}\} \cap \mathcal{E}_1(H)| = 1$, defining $\alpha(x_i)$ cleanly with $x_{i,\bar{s}_i} \in \mathcal{E}_1(H)$, $x_{i,\alpha(x_i)} \notin \mathcal{E}_1(H)$, and $s_H(r_i) = \{x_{i,\bar{s}_i}\}$.
- **Step 6.2 (Clause satisfaction):** For each $C_j$, condition (ii) provides a popular matching $M_j$ with $M_j(c_j) \in \{\mathrm{dc}_j, q_{j,1}, \dots, q_{j,r}\}$, and Lemma 2(3) on $\mathrm{Blk}(c_j, \mathrm{dc}_j)$ rules out $\mathrm{dc}_j$, so $M_j(c_j) = q_{j,\iota}$ for some $\iota$. If $\ell_{j,\iota}$ had false polarity $s = \bar{s}_i$, then $x_{i,s} \in \mathcal{E}_1(H)$ and $s_H(r_i) = \{x_{i,s}\}$ force $M_j(r_i) = x_{i,s}$; DM(c) puts $t_{i,s}, s_{i,s} \in \mathcal{O}_1(H)$, so $M_j(s_{i,s}) = x'_{i,s}$ and $M_j(t_{i,s}) = p_{i,s}$ with $p_{i,s} \in \mathcal{E}_1(H)$; then DM(c) puts $e_{j,\iota} \in \mathcal{O}_1(H)$, requiring $M_j(e_{j,\iota}) \in f_H(e_{j,\iota}) = \{q_{j,\iota}, p_{i,s}\}$, yet $q_{j,\iota} = M_j(c_j)$ and $p_{i,s} = M_j(t_{i,s})$ are both occupied — contradiction. Hence $\alpha$ satisfies every clause $C_j$.
- **Verdict:** Completely airtight (modulo minor nits `N2`, `N3`).

---

## 4. Computational Verification & Clean-Room Checks

### 4.1 Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/nasre-1301.0902-coalition-better-always/verify.py` (exit `0`):
```text
AST_BAD: []
Suite 1 PASS: oracle matches brute-force majority vote on 120 random instances
Suite 2 PASS: G classification exact (|A|=57, |P|=198, |K|=18, zero A_f helpers)
Suite 3 PASS: completeness explicit M_0 and 11 M_j verified across 4 formulas
Suite 4 PASS: 7 adversarial attacks + 400 UNSAT strategy combos all rejected
ALL SUITES PASS
```

### 4.2 External AST Audit of `verify.py`
Independent AST scan of `verify.py` (622 lines):
- Imports: `['ast', 'from collections', 'from pathlib', 'itertools', 'random']` (pure stdlib, exact discrete graph algorithms only)
- Float literals / divisions / floor divisions / powers: `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`
- Assertions: `52`
- Trailing newline: `True`

### 4.3 Independent Clean-Room Adversarial Checks
Ran two independent clean-room Python checks importing only the construction/oracle primitives:
1. **Degenerate formula edge cases:** Tested a 3-variable, 3-clause formula featuring an unused variable ($d_2 = 0$), a repeated-literal clause $(x_1 \lor x_1 \lor x_1)$, and a tautological clause $(x_1 \lor \bar x_1 \lor x_3)$ — verified $G$ classification ($K \subseteq \mathcal{A}_{f/s} \cup \mathcal{A}_s$, zero $\mathcal{A}_f$ helpers), explicit completeness matchings $M_0$ and $M_j$ (all popular), and `check_coalition_conditions` = `True`.
2. **Extra adversarial UNSAT attacks:** On an UNSAT 3-SAT formula, tested four additional coalition attacks beyond Suite 4 — (a) all coalition members ranking $d_\tau$ in rank 1, (b) coalition members stealing $m_1, m'_1$ into $\mathcal{E}_1(H)$, (c) empty preference list (only $\ell(b_1)$) for $b_1$, and (d) full-$\mathcal{P}$ rank-1 tie across all of $K$ — ALL REJECTED by the exact oracle.

---

## 5. Minor Non-Blocking Nits (`0` Blocking)

- **`N1` (`PROOF.md:L34`):** The parenthetical *"unless $f_H(a) = \{\ell(a)\}$ in which case $s_H(a) = \{\ell(a)\}$"* is slightly imprecise: when $f_H(a) = \{\ell(a)\}$, the edge $(a, \ell(a))$ forms an isolated $K_2$ in $H_1$, placing $\ell(a) \in \mathcal{U}_1(H)$ rather than $\mathcal{E}_1(H)$ (so $a$'s preference list has no post in $\mathcal{E}_1(H)$). This is completely harmless: such an agent lies in $\mathcal{U}_A$, so Lemma 1 uses $f_H(a) \cap \mathcal{U}_P = \{\ell(a)\}$ rather than $s_H(a)$, and $f_H(a) \cup s_H(a) = \{\ell(a)\}$ regardless.
- **`N2` (`PROOF.md:L199–203`):** Section 6.1 leaves implicit the one-line step ruling out $m_i \in \mathcal{E}_1(H)$ or $m'_i \in \mathcal{E}_1(H)$ (if either belonged to $\mathcal{E}_1(H)$, then DM(c) would force $r_i \in \mathcal{O}_1(H)$ and hence $M(r_i) \in f_H(r_i) = \{m_i, m'_i\}$, contradicting $M(a''_i) = m_i$ and $M(a'''_i) = m'_i$).
- **`N3` (`TARGET.md` & `PROOF.md:L231`):** `TARGET.md` omits SHA-256 digests of the target artifacts; `PROOF.md:L231` writes *"and $p_{i,s}$ is matched to one of $\{t_{i,s}, s_{i,s}\}$"* where Step 3 (`L227`) already uniquely pinned $M_j(t_{i,s}) = p_{i,s}$.

---

## 6. Final Audit Verdict

**Blind Pro R1 PASS** (`0` blocking defects, `3` minor non-blocking nits `N1–N3`).  
Label: `written proof, internally audited`.  
Verification command: `.venv/bin/python -B -W error -u targets/nasre-1301.0902-coalition-better-always/verify.py`.
