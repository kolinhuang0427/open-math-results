# Independent Audit Report — `vorel-1403.3972-subset-careful-classes` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1403.3972/subtransFIN_0827c.tex`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or `CONTESTED.md`).
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `3` (`N1`–`N3`)
- **Verification command:** `.venv/bin/python -B -W error -u targets/vorel-1403.3972-subset-careful-classes/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASS`; zero-float pure-stdlib AST verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/vorel-1403.3972-subset-careful-classes/TARGET.md` | `eb1cb1f61ea51e0b285e6f86111ca6883a7bfe2c4efb753e585402678c160969` | `eb1cb1f6` |
| `targets/vorel-1403.3972-subset-careful-classes/PROOF.md` | `8b319479620bd59dc28affd79967dd7af3aa1651e28e7e49642cc1705f40b977` | `8b319479` |
| `targets/vorel-1403.3972-subset-careful-classes/verify.py` | `0a8fa3f042b29c317d5c9bd11e0f523bdcfeb3c5372b44e37205fd7a0d22b4f1` | `0a8fa3f0` |
| `tools/.arxiv_cache/eprint/1403.3972/subtransFIN_0827c.tex` | `bd9d65ea990baefeb81229a0eece067c5474b691d8bdeebf8bbbe74cb7fdc54c` | `bd9d65ea` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1403.3972v4` (`tools/.arxiv_cache/eprint/1403.3972/subtransFIN_0827c.tex`, *IJFCS* **27**(5):557–578, 2016):
- **`subtransFIN_0827c.tex` L173–273 (§2 Preliminaries):** Confirms exact definitions of partial finite automata (PFAs), complete DFAs, careful reset words (`(\exists r \in Q)(\forall s \in Q)\delta(s, w) = r`), and subset synchronizability (`(\exists r \in Q)(\forall s \in S)\delta(s, w) = r`).
- **`subtransFIN_0827c.tex` L1264–1269 (§6 Conclusions and Future Work):** Verbatim quote matches `TARGET.md`: *"Namely, such restricted classes include monotonic and aperiodic automata, cyclic and one-cluster automata, Eulerian automata, commutative automata and others. For each such class it is also an open question whether Subset synchronizability or Careful synchronizability is solvable in polynomial time with the corresponding restriction."*
- **Scope & prior-art attribution:** `TARGET.md` and `PROOF.md` transparently claim novelty for **Theorem 1** (aperiodic complete DFAs over a constant alphabet, `Subset synchronizability` is `PSPACE`-complete; noting related work `arXiv:2110.01279v1`, `1711.08717`, `1702.08144`) and **Theorem 2** (commutative complete DFAs `Subset synchronizability` in `NL` $\subseteq$ `P`, and Kleene-commutative PFAs `Careful synchronizability` in `NL` $\subseteq$ `P`), while crediting **Theorem 3** (monotonic complete DFAs) as fully subsumed by Ryzhikov & Shemyakov (`arXiv:1703.06356v3`, 2017) and explicitly listing remaining open classes (binary aperiodic, Eulerian, cyclic, one-cluster, weakly commutative PFAs, etc.) in `TARGET.md`.

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Theorem 1 (`Subset Synchronizability` for Aperiodic DFAs is `PSPACE`-Complete, `PROOF.md` L19–70) — **SOUND**
- **Membership in `PSPACE` (`L24`):** Standard `NPSPACE` = `PSPACE` subset-tracking simulation ($|Q|$ bits).
- **DLBA local transition $\delta_{\mathrm{loc}}$ (`L26–35`):** Checked all five clauses on $\overline{\Gamma}^3$. For any valid configuration $c_t \in \widehat{\Gamma}^n$ (unique head at $j \in \{1, \dots, n\}$, sentinels $\vdash, \dashv$ at cells $0, n+1$), $u[i] = \delta_{\mathrm{loc}}(c_t[i-1], c_t[i], c_t[i+1])$ holds for all $i \in \{1, \dots, n\}$ if and only if $u = c_{t+1}$, preserving uniqueness of the head symbol and rejecting off-tape moves. Initial acceptance $c_1 \ni q_{\mathrm{acc}}$ is pre-checked (`L37`, outputting a 2-state constant-reset aperiodic DFA).
- **Automaton construction (`L39–48`):** Constant alphabet $\Sigma = \widehat{\Gamma} \cup \{\#, \$\}$ of size $O(1)$; $n + 1$ components $Q_1, \dots, Q_n, Q_{\mathrm{acc}}$ with pairwise disjoint non-`win` states and private absorbing sinks $\mathsf{dead}_\alpha$, sharing only absorbing $\mathsf{win}$. Each $|Q_i| = O(n)$, so $|Q| = O(n^2)$ and construction is logspace / polynomial time.
- **Claim 1.1 (Aperiodicity $\delta(q, w^k) = \delta(q, w^{k+1})$ for $k = \max(n+1, 3)$, `L50–62`):** Verified on **all** states $q \in Q$ (including unreachable states in $Q_i$ with arbitrary `prev`/`cur`, see Nit `N2`):
  - **Case 1 ($w$ contains $\$$):** First $\$$ maps every state into absorbing $\{\mathsf{win}, \mathsf{dead}_\alpha\}$, so $w^2 = w$.
  - **Case 2 ($w \in \widehat{\Gamma}^+$):** On $Q_i$, each letter strictly increments $p \in \{0, \dots, n\}$ or hits $\mathsf{dead}_i$, so $w^{n+1}$ maps all non-`win` states to $\mathsf{dead}_i$, giving $w^{n+2} = w^{n+1}$. On $Q_{\mathrm{acc}}$, $a_{\mathrm{cur}}$ is monotone in $\{0, 1\}$ and $a_{\mathrm{prev}}$ is fixed, giving $w^2 = w$.
  - **Case 3 ($w = u_1 \# \cdots \# u_r \# y$, $r \ge 1$, no $\$$):**
    - On $Q_{\mathrm{acc}}$: after $w$, $a_{\mathrm{cur}} = \beta$ independently of the start state; after $w^2$, state is constant $(\beta, \alpha_r)$ (if $r \ge 2$) or $(\beta, \beta \vee \alpha_1)$ (if $r = 1$), so $w^3 = w^2$.
    - On $Q_i$: if $|u_j| \neq n$ for some $j \ge 2$ or $|y| > n$, then $w$ kills every non-`win` state ($w^2 = w$). Otherwise, after $w$, any surviving state has $p = |y|$ and $\mathrm{cur}$ holding $y$'s letters in positions $\{1, \dots, |y|\} \cap \{i-1, i, i+1\}$. Applying $w$ a second time: if $|y| + |u_1| \neq n$, it dies at the first $\#$ ($w^3 = w^2$); if $|y| + |u_1| = n$, immediately before the first $\#$ of the second $w$ the triple $\mathrm{cur}$ equals $\mathrm{cur}(y u_1)$ independently of $q$, so either it dies or transitions to the unique state $(0, \mathrm{cur}(y u_1), \mathrm{empty}_i)$ and thence deterministically to at most one surviving state $q^*$. Thus $|\delta(Q_i \setminus \{\mathsf{win}, \mathsf{dead}_i\}, w^2) \setminus \{\mathsf{win}, \mathsf{dead}_i\}| \le 1$, which implies $\delta(q^*, w) \in \{q^*, \mathsf{dead}_i\}$: if $q^*$ then $w^3 = w^2$; if $\mathsf{dead}_i$ then $w^4 = w^3$.
  - Combined across all cases, $k = \max(n+1, 3)$ yields $\delta(q, w^k) = \delta(q, w^{k+1})$ for all $q \in Q, w \in \Sigma^*$ (matching `TARGET.md` L14's $w^{\max(n+2, 4)} = w^{\max(n+1, 3)}$).
- **Claim 1.2 (Synchronization equivalence, `L64–70`):** Because non-`win` states of distinct components are pairwise disjoint, $|S| = n + 1 \ge 3$, and the first $\$$ sends every component into absorbing $\{\mathsf{win}, \mathsf{dead}_\alpha\}$, $S$ synchronizes iff some prefix $w'\$$ ($w' \in (\widehat{\Gamma} \cup \{\#\})^*$) sends all of $S$ to $\mathsf{win}$. Conditions (1)–(3) force $w' = u_1 \# \cdots \# u_T \#$ ($T \ge 1$) with $u_t = c_{t+1}$ for all $1 \le t \le T$ and $q_{\mathrm{acc}}$ appearing in $u_T = c_{T+1}$, iff $M$ accepts $x$.

### 3.2 Theorem 2 (Commutative DFAs & Kleene-Commutative PFAs in `NL` $\subseteq$ `P`, `PROOF.md` L72–86) — **SOUND**
- **Part 1 (Commutative complete DFAs, `Subset synchronizability`):** Concatenating pairwise synchronizing words $W = w_{e_1} \cdots w_{e_m}$ over all unordered pairs $e \subseteq S$ synchronizes $S$ because commutativity lets each $w_e$ be permuted to the front of $W$, yielding $\delta(p, W) = \delta(p, w_e u v) = \delta(q, w_e u v) = \delta(q, W)$ for all $p, q \in S$. Testing pairwise reachability to the diagonal in $Q \times Q$ runs in `NL` (sequential logspace conjunction over pairs) and in $O(|\Sigma| n^2)$ time (single reverse BFS on the $n^2$-vertex, $|\Sigma| n^2$-edge product graph).
- **Part 2 (Kleene-commutative PFAs, `Careful synchronizability`):** Checked induction for swapping any letter $a$ in a careful reset word $w = u a v$ leftward past $u$: Kleene commutativity at every intermediate state preserves definedness and value, so $\delta(q, a u v)$ is defined for all $q \in Q$, hence $\delta(q, a)$ is defined for all $q \in Q$, i.e., $a \in \Sigma_{\mathrm{tot}}$. Thus $w \in \Sigma_{\mathrm{tot}}^*$, reducing careful synchronizability to synchronization of the complete commutative DFA $(Q, \Sigma_{\mathrm{tot}}, \delta|_{Q \times \Sigma_{\mathrm{tot}}})$ (holds for $|Q| = 1$ via $\varepsilon$ as well as $|Q| \ge 2$). Filtering $\Sigma_{\mathrm{tot}}$ takes `L` space / $O(|\Sigma| n)$ time, giving `NL` $\subseteq$ `P` ($O(|\Sigma| n^2)$ time).

### 3.3 Theorem 3 (Background Context — Monotonic DFAs, Subsumed by `arXiv:1703.06356v3`, `PROOF.md` L88–99) — **SOUND**
- Order preservation by every $w \in \Sigma^*$ squeezes every $r \in S$ between $p_{\min} = \min_\le S$ and $q_{\max} = \max_\le S$, so any word of length $\le \binom{n}{2}$ synchronizing $\{p_{\min}, q_{\max}\}$ synchronizes all of $S$, giving order-blind pairwise decidability in `NL` and $O(|\Sigma| n^2)$ time. Properly credited to Ryzhikov & Shemyakov (`arXiv:1703.06356v3`).

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `3248` nodes, stdlib-only (`collections`, `itertools`), `0` floats, `0` divisions, `0` `**`, `0` `%`, `10` assertions, trailing newlines confirmed on `TARGET.md`, `PROOF.md`, and `verify.py`.
   - Execution: `.venv/bin/python -B -W error -u targets/vorel-1403.3972-subset-careful-classes/verify.py` -> exit `0`, empty stderr, Check 1 PASS (`|Q|=10592, |Sigma|=8, 86 words w^3==w^4`, acc sync + rej `570`-tuple unreachable), Check 2 PASS (`141` comm DFAs, `208` mono DFAs, `640` Kleene-comm PFAs [`93` carefully sync], `n=5` pairwise-vs-subset separator), `ALL CHECKS PASS`.
2. **Independent clean-room verification (beyond `verify.py`):**
   - Built a **3-cell bidirectional DLBA** ($n = 3$, head moving both $+1$ and $-1$, interior component $Q_2$ with no sentinel slots): verified exact acceptance synchronization, full reachable-tuple BFS proving non-synchronizability of rejecting input (`235,333` reachable tuples), **exact sharpness** of $k = \max(n+1, 3) = 4$ on Case 2 ($w^3 \neq w^4 = w^5$) and Case 3 Subcase B ($w^2 \neq w^3 = w^4$), and safety of unreachable misplaced-sentinel states allowed by `PROOF.md` L41.
   - Constructed an explicit $n = 3$ **weakly commutative (non-Kleene-commutative)** PFA ($a: 0 \mapsto 1, 1 \mapsto 1, 2 \mapsto 2$; $b: 1 \mapsto 2, 2 \mapsto 2, 0 \mapsto \bot$) carefully synchronized by $ab$ while $\Sigma_{\mathrm{tot}} = \{a\}$ fails to synchronize, confirming necessity of Kleene-commutativity in Theorem 2(2).

---

## 5. Minor Non-Blocking Nits

- **`N1` (`PROOF.md` L11, L24 — $S = \emptyset$ convention):** `L11` writes $|\delta(S, w)| = 1$ (agreeing with Vorel's $(\exists r)(\forall s \in S)\delta(s, w) = r$ for all nonempty $S$; Theorem 2 explicitly assumes nonempty $S$ and Theorem 1 builds $|S| = n + 1 \ge 3$).
- **`N2` (`PROOF.md` L31, L41 vs. `verify.py`):** `PROOF.md` L31 assumes total DLBA transition $\delta_M$ (standard for deciding $L$), whereas `verify.py` allows partial `trans_m` mapping to `None`; `PROOF.md` L41 takes $\mathrm{prev} \in \overline{\Gamma}^3, \mathrm{cur} \in (\overline{\Gamma} \cup \{\bot\})^3$ (fixing sentinel slots at $i = 1, n$), whereas `verify.py` restricts non-sentinel slots to $\widehat{\Gamma}$ (and $\bot$). Both variants are completely sound and satisfy Claim 1.1–1.2 identically.
- **`N3` (`verify.py` L138 & coverage scope):** Dead branch `if d == -1 and False: return None` at `verify.py` L138; `verify.py` tests Theorem 1 only on a 2-cell right-only DLBA (closed by our clean-room 3-cell bidirectional DLBA check).

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Check Theorem 1 (aperiodic DFA `Subset synchronizability` `PSPACE`-complete):** Check `2014–2026` literature (Vorel, Ryzhikov, Shemyakov, Berlinkov, Martyugin, Volkov, Hoffmann, Fernau, Holzer, Arrighi, Jecker, Wolf, Fleischer, Kufleitner, de Oliveira Oliveira, Maslennikova, Don, Zantema) to verify no paper explicitly proved `PSPACE`-completeness of `Subset synchronizability` for complete aperiodic DFAs (especially checking Stefan Hoffmann's papers on synchronizing aperiodic/commutative/partial DFAs and confirming the boundary vs. `arXiv:2110.01279v1` `INE`, `arXiv:1711.08717`, and `arXiv:1702.08144`).
2. **Check Theorem 2 (commutative DFA `Subset sync` & Kleene-commutative PFA `Careful sync` in `NL`/`P`):** Specifically check Stefan Hoffmann's commutative-automata synchronization papers (`2019–2025`, *CIAA/DLT/MFCS/TCS/IJFCS*) and Ryzhikov / Martyugin / Vorel / Volkov for any prior publication of either the pairwise criterion for commutative `Subset synchronizability` or the $\Sigma_{\mathrm{tot}}$ reduction for Kleene-commutative `Careful synchronizability`.
3. **Confirm Theorem 3 prior-art attribution:** Verify `arXiv:1703.06356v3` (Ryzhikov & Shemyakov 2017) matches as cited.
