# Adversarial Audit: `hemaspaandra-1998-el2-join-closure`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T23:18:36Z` (re-audit after `#650` patch; initial audit `2026-11-28T23:11:44Z`)
- **Verdict:** **PASS**
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/cs_9907037/main.tex` (`arXiv:cs/9907037v1`, Hemaspaandra–Jiang–Rothe–Watanabe, *Theoretical Computer Science* 205(1–2):317–327, 1998)
  - Statement: [TARGET.md](file:///Users/kev/Documents/open-math/targets/hemaspaandra-1998-el2-join-closure/TARGET.md)
  - Proof: [PROOF.md](file:///Users/kev/Documents/open-math/targets/hemaspaandra-1998-el2-join-closure/PROOF.md)
  - Verifier: [verify.py](file:///Users/kev/Documents/open-math/targets/hemaspaandra-1998-el2-join-closure/verify.py) (re-executed clean: `ALL CHECKS PASS`)

---

## 1. Primary Source Fidelity Check

Checked directly against `tools/.arxiv_cache/eprint/cs_9907037/main.tex`:
- **Section & Definition numbering:** `\section{Extended Lowness and the Join Operator}` is **Section 2** (ll. 594–841); `\begin{definition}\label{def:low}` is **Definition 1** (ll. 599–611, shared `theorem` counter without section suffix).
- **Definitions:** Definition 1(2) (ll. 606–609) defines $\mathrm{EL}_k := \{L \mid \Sigma_k^{p, L} = \Sigma_{k-1}^{p, L \oplus \mathrm{SAT}}\}$ for $k \ge 2$; ll. 614–615 define $A \oplus B = \{0x \mid x \in A\} \cup \{1x \mid x \in B\}$; ll. 717–722 give the $\mathrm{NP}^C \not\subseteq \mathrm{coNP}^{C \oplus \mathrm{SAT}} \implies C \notin \mathrm{EL}_2$ criterion (Fact 1). All match `PROOF.md` verbatim.
- **Open question (verbatim):** `TARGET.md` l. 12 matches `main.tex` ll. 825–833 character-for-character. Constructing recursive $A, B \in \bigcap_{k \ge 2} \mathrm{EL}_k$ with $A \oplus B \notin \mathrm{EL}_2$ faithfully resolves the open question negatively at $k = 2$ (both the existential "can join raise extended lowness for, e.g., $k=2$" and the closure question "is $\mathrm{EL}_2$ / are all levels closed under join").

---

## 2. Verification of `#650` Repairs Against Initial Audit (`2026-11-28T23:11:44Z`)

All 3 substantive gaps and all 5 minor items from the initial FAIL audit are cleanly resolved:
1. **Main Theorem (`PROOF.md` l. 6):** Unproved/model-ambiguous $\mathrm{PSPACE}^A \subseteq \mathrm{P}^A$ claim removed; now states `(in fact, \mathrm{PH}^A \subseteq \mathrm{P}^A and \mathrm{PH}^B \subseteq \mathrm{P}^B)`, matching Lemma 2 exactly.
2. **Strict length monotonicity (`PROOF.md` ll. 60, 62–68):** Integer $c_i \ge 1$ and $n_i > \max(n_{i-1}, p_{i-1}(n_{i-1}))$ explicitly enforced, ensuring $n_1 < n_2 < \cdots$, $p_i(n_i) \ge n_i + 1 \ge 3$, and $L = p_i(n_i) - 1 \ge 2$ for every $i \ge 1$.
3. **Exhaustive $(A \oplus B) \oplus \mathrm{SAT}$ query partition & transcripts (`PROOF.md` ll. 74–79, 90–100):** Explicit join parenthesization $(A \oplus B) \oplus \mathrm{SAT} = \{00u \mid u \in A\} \cup \{01u \mid u \in B\} \cup \{1u \mid u \in \mathrm{SAT}\}$; exhaustive 4-way partition of $\Sigma^*$ into `"A"` (`00u`), `"B"` (`01u`), `"SAT"` (`1u`), and `"CONST0"` ($\{\varepsilon, 0\}$); rejecting transcripts enforce $a_t = 0$ on non-query steps and `"CONST0"` queries and $a_t = \mathbf{1}[u_t \in \mathrm{SAT}]$ on `"SAT"` queries, making the realizing set of $(w, a)$ coincide identically with the rectangle $\mathcal{X}_{w,a} \times \mathcal{Y}_{w,a}$.
4. **Minor cleanups (`PROOF.md` ll. 29–39, 44, 84–85, 109–111; `verify.py` ll. 6, 57, 160):**
   - Aligned 2-bit block unique decodability of $\mathrm{code}(M, x, s)$ (l. 33) verified;
   - Base case $\varepsilon \notin \mathcal{E}(D)$ and clocked finite-horizon ATM semantics (ll. 29–39) verified;
   - Inductive ATM simulation for all $k \ge 1$ using dual clocked ATM $\overline{M}_2^C$ for $a_j = 0$ and safe $O(p_1(|x|)^2 + p_2(p_1(|x|)))$ time bound (l. 44) verified;
   - Canonical lexicographically first choice of $(X_i, Y_i) \in \mathcal{P}(\Sigma^{n_i})^2$ (ll. 84–85, 109–111) verified;
   - `verify.py` updated to injective / uniquely decodable wording (ll. 6, 57) and accurate toy-machine scope (l. 160); re-run yields `ALL CHECKS PASS`.

---

## 3. Full Proof Verification Summary

- **Fact 1 (ll. 21–23):** Sound. $C \in \mathrm{EL}_2 \implies \mathrm{coNP}^C \subseteq \Sigma_2^{p, C} = \mathrm{NP}^{C \oplus \mathrm{SAT}} \implies \mathrm{NP}^C \subseteq \mathrm{coNP}^{C \oplus \mathrm{SAT}}$.
- **Lemma 1 (ll. 35–39):** Sound. $|\mathrm{code}(M, x, s)| = 2|\mathrm{bin}(M)| + 2|x| + s + 6 > s$ strictly exceeds any query length $\le s$ written during an $s$-step run of $M^{\mathcal{E}(D)}(x)$, so $\mathcal{E}(D)^{=m}$ is well-defined by length induction and $\mathcal{E}(D)^{\le L}$ depends solely on $D^{\le L-1}$.
- **Lemma 2 (ll. 41–48):** Sound. Every $L \in \Sigma_k^{p, C}$ ($k \ge 1$, $C = \mathcal{E}(D)$) has a polynomial-time clocked oracle ATM $M^C$, hence reduces in 1 query to $C$ via $\mathrm{code}(M, x, p(|x|))$, yielding $\Sigma_k^{p, C} \subseteq \mathrm{P}^C$ (and $\mathrm{SAT} \in \mathrm{P}^C \implies C \equiv_T^p C \oplus \mathrm{SAT}$), whence $\Sigma_k^{p, C} = \Sigma_{k-1}^{p, C \oplus \mathrm{SAT}}$ for all $k \ge 2$.
- **Stage $i$ Invariance & Diagonalization Claims (ll. 77–113):** Sound. Since $n_{i+1} > p_i(n_i)$ and queries to $A$ or $B$ inside $(A \oplus B) \oplus \mathrm{SAT}$ have length $\le p_i(n_i) - 2 \le p_i(n_i) - 1$, Lemma 1 isolates $N_i^{(A \oplus B) \oplus \mathrm{SAT}}(0^{n_i})$ from all stages $> i$. Under Case 2, every rejecting transcript $(w, a) \in \{0,1\}^p \times \{0,1\}^p$ cuts out a disjointness rectangle $\mathcal{X}_{w,a} \times \mathcal{Y}_{w,a}$ with $U_{w,a} \cap V_{w,a} = \emptyset$, hence size $\le 2^{|U_{w,a}|} \cdot 2^{N - |U_{w,a}|} = 2^N$. At most $2^{2p}$ transcripts cover at most $2^{N + 2p} < 2^N (81/16)^p \le 3^N$ disjoint pairs whenever $N = 2^{n_i} \ge 4p$ and $p \ge 1$. Finite domain search + bounded-length inductive evaluation + canonical lex-first selection yield recursive $A_0, B_0, A, B$ with $L_{A, B} \in \mathrm{NP}^{A \oplus B} \setminus \mathrm{coNP}^{(A \oplus B) \oplus \mathrm{SAT}}$, hence $A \oplus B \notin \mathrm{EL}_2$.

**Verdict: PASS.** Ready for Gate 3 novelty check.
