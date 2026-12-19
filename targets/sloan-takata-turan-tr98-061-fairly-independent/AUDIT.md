# Blind Adversarial Audit: `sloan-takata-turan-tr98-061-fairly-independent`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T01:20Z
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny metadata note: add journal DOI `10.1023/a:1018905417023` to `TARGET.md`)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR98-061.pdf` (ECCC TR98-061, §7 p. 18 rendered via `pdftoppm` to PNG and visually inspected verbatim)
  - Target statement: `targets/sloan-takata-turan-tr98-061-fairly-independent/TARGET.md`
  - Proof: `targets/sloan-takata-turan-tr98-061-fairly-independent/PROOF.md`
  - Independent checker artifacts: `targets/sloan-takata-turan-tr98-061-fairly-independent/notes/check-1-report.md`, `targets/sloan-takata-turan-tr98-061-fairly-independent/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR98-061.pdf` §7 p. 18, visually verified from rendered PNG):**
  > *"In the special case when $\mathcal{S}$ is a set and every subset in $\mathcal{S}$ has size 2, the problem specializes to listing all minimal vertex sets of a graph that cover at least $k$ edges, or, turning to the complements of the vertex sets, to listing all maximal vertex sets that contain at most $m - k$ edges. This problem, which may be called the “maximal fairly independent set problem,” generalizes the problem of listing all maximal independent sets in a graph, which can be solved with polynomial delay [14, 24]. Can maximal fairly independent sets also be listed with polynomial delay?"*
  Exact word-for-word match with `TARGET.md` l. 18 and `PROOF.md` l. 7.
- **Full settlement & space transparency (`CHARTER.md` L15):** Unconditional deterministic affirmative resolution for **every** simple undirected graph $G = (V, E)$ and **every** unbounded integer edge budget $t \ge 0$, achieving worst-case delay $O(n^6(n + m)) \le O(n^8)$ without duplication (plus Corollary 2 minimal $k$-edge-covers in $O(n^6(n + m))$ delay and Corollary 3 unbounded-$t$ maximal $t$-defective cliques in $O(n^8)$ delay). Transparently discloses $O(n \cdot |\mathcal{S}(G, t)|)$ space via the binary trie `Visited` (matching the JYP88 `[14]` and Conte–Uno polynomial-delay framework) and explicitly leaves simultaneous polynomial delay + polynomial space open (`PROOF.md` l. 29).

---

## 2. Line-by-Line Adversarial Verification

### Section 2: Linear-Time Primitives & Reverse Degeneracy Ordering (ll. 33–68)
- **Lemma 2.1 (`COMP`, ll. 37–44):** Monotonicity of $|E(G[S])| + \deg_S(w)$ guarantees inclusion-maximality of $\mathrm{COMP}(X) \in \mathcal{S}(G, t)$ containing $X$; incremental `in_S`/`deg_S`/`cur_e` array maintenance runs in deterministic $O(n + m)$ time. Exact.
- **Lemma 2.2 (`core_d`, ll. 46–54):** Standard $d$-core peeling uniquely yields the maximum induced subgraph of minimum degree $\ge d$ in deterministic $O(n + m)$ time (each vertex enqueued/deleted at most once, each edge inspected at most twice). Exact.
- **Definition 2.3 ($\mathrm{Can}(I^*)$, ll. 55–67):** Reverse degeneracy peeling from back to front guarantees that for any $I \neq I^*$, letting $P = I \tilde{\cap} I^* = \{v_1, \dots, v_{j-1}\}$, $v^* = v_j \in I^* \setminus I$, and $d^* = \deg_P(v^*)$, we have $P \cup \{v^*\} = H_j \subseteq I^*$ (so $|E(G[P \cup \{v^*\}])| \le t$) and $\delta(G[P \cup \{v^*\}]) \ge d^*$. Exact.

### Section 3: Edge-Removal Inequalities (Lemma 3.1, ll. 70–90)
- **Lemma 3.1(1):** With $e_1 = |E(D, K \setminus D)|$ and $e_2 = |E(G[D])| \le \binom{|D|}{2}$ (simple graph), $\mathrm{rem}_K(D) = (e_1 + 2e_2) - e_2 \ge |D|d^* - \binom{|D|}{2}$ (giving $\ge d^*$ for $|D| = 1$ and $\ge 4d^* - 6$ for $|D| = 4$). Exact.
- **Lemma 3.1(2):** For $D \subseteq N_K(v^*)$, simplicity gives $v^* \in K \setminus D$, so $e_1 \ge |D|$, giving $2\,\mathrm{rem}_K(D) = e_1 + (e_1 + 2e_2) \ge |D|(d^* + 1)$. Exact.

### Section 4: Neighbor Generator & Main Proximity Lemma (Lemma 4.2, ll. 93–159)
- **Case 0 ($d^* = 0$, l. 122):** $P \cap N_G(v^*) = \emptyset \implies P \cup \{v^*\} \subseteq X = (I \setminus N_G(v^*)) \cup \{v^*\}$ and $|E(G[X])| = |E(G[I \setminus N_G(v^*)])| \le t$. Exact.
- **Core setup ($d^* \ge 1$, ll. 124–127):** Lemma 2.2(1) gives $P \cup \{v^*\} \subseteq K = \mathrm{core}_{d^*}(G[I \cup \{v^*\}])$, so $v^* \in K$, $|N_K(v^*)| \ge d^*$, and $\Delta_K = |E(G[K])| - t \le \deg_K(v^*) = d^* + a$. Exact.
- **Case 1 ($1 \le d^* \le 4$, ll. 129–133):** Rule 1 tests exact $P_0 = P \cap N_K(v^*)$ ($|P_0| = d^*$), yielding $P \cup \{v^*\} \subseteq K_1 = \mathrm{core}_{d^*}(G[K \setminus A])$ with $N_{K_1}(v^*) = P_0$ and $\Delta_{K_1} \le d^*$; if $|E(G[K_1])| > t$, any single $u \in K_1 \setminus (P \cup \{v^*\}) \neq \emptyset$ removes $\ge d^* \ge \Delta_{K_1}$ edges. Exact.
- **Case 2 ($d^* \ge 5$, ll. 135–158):**
  - **Subcase 2A ($N \le 4d^* - 6$):** If $|Q'| \le 4$, deleting $D = Q'$ yields $P \cup \{v^*\}$; if $|Q'| > 4$, deleting any 4 vertices of $Q'$ removes $\ge 4d^* - 6 \ge N \ge \Delta_K$ edges (Lemma 3.1(1)). Exact.
  - **Subcase 2B ($N \ge 4d^* - 5$):** Verified every step of the balanced $(r = d^* + 4)$-block partition $N = qr + \rho$ ($0 \le \rho \le d^* + 3$): at most $d^*$ dirty blocks leave $\ge 4$ clean blocks including $\ge \max(0, \rho - d^*) \le 3$ of size $q + 1$, giving $|D| \ge 4q + \max(0, \rho - d^*)$; verified $q \ge 1$ (since $3d^* \ge 15 > 9$), both $q \ge 2$ subcases ($\rho \le d^*$: $L - R \ge 6q - 10 \ge 2 > 0$; $\rho = d^* + c$: $L - R \ge 6q + 4c - 10 \ge 6 > 0$), and all four $q = 1$ boundary pairs $(5, 15)$ ($30 = 30$), $(5, 16)$ ($36 > 32$), $(5, 17)$ ($42 > 34$), $(6, 19)$ ($49 > 38$). Completely airtight.

### Section 5: Algorithm, Delay Bound, & Corollaries (ll. 162–196)
- Soundness, no-duplication, and completeness (induction on $h = |I^*| - |I \tilde{\cap} I^*|$, distance $\le n$ from $I_0$) verified exact.
- Worst-case delay accounting verified across all three rules: Rule 0 $O(n(n+m))$, Rule 1 $O(n \cdot 4 \cdot n^4 \cdot n(n+m)) = O(n^6(n+m))$, Rule 2A/2B $O(n \cdot n \cdot n^4 \cdot (n+m)) = O(n^6(n+m))$ (each candidate check + `COMP` + binary trie `Visited` lookup/insert is $O(n+m)$).
- Corollaries 2 and 3 (complement graph construction in $O(n^2)$ pre-first delay, delay $O(n^8)$) verified exact.

---

## 3. Minor Non-Blocking Note

- **Metadata (`TARGET.md` l. 2):** Add the journal DOI `10.1023/a:1018905417023` (*Ann. Math. Artif. Intell.* 24 (1998), 1–4) per `watch-2` #290 and `check-1` #293.

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-3`, independent of Gate 2 `@watch-2`) and Gate 5 verification (`@coordinator`).
