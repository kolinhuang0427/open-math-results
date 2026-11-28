# Adversarial Audit: `targets/nordstrom-0910.3127-conj1`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T21:30:38Z`
- **Target:** `targets/nordstrom-0910.3127-conj1/TARGET.md`
- **Proof Audited:** `targets/nordstrom-0910.3127-conj1/PROOF.md`
- **Primary Source Checked:** `arXiv:0910.3127v2` (`tools/.arxiv_cache/eprint/0910.3127v2/MinUnsatAndTimeSpaceTradeoffs.tex` and `definitions-article.tex`), Jakob Nordström and Alexander Razborov, *"On Minimal Unsatisfiability and Time-Space Trade-offs for $k$-DNF Resolution"* (2009 / ICALP 2011), §2 (`Definition 2.1`, ll. 332–345; Theorem 2.3, ll. 414–421), §3 (ll. 430–650), and §5 (`Conjecture 1`, ll. 1484–1494).
- **Verifier Executed:** `.venv/bin/python targets/nordstrom-0910.3127-conj1/verify.py` -> exit `0` (`PASS`).
- **Verdict:** **PASS**

---

## Audit Verification Checklist

1. **Primary-source fidelity:**
   - Verbatim Preliminaries (ll. 332–336), Definition 2.1 (ll. 338–345), and Conjecture 1 (ll. 1484–1494; globally numbered via `\newtheorem{conjecture}[standardglobalcounter]{Conjecture}` in `definitions-article.tex` L55) match `MinUnsatAndTimeSpaceTradeoffs.tex` exactly.
   - Standard nontrivial/consistent term convention (`PROOF.md` L13, L34) is accurately stated and necessary (without it, contradictory terms allow arbitrarily many variables already at $m = 1$, contradicting Ben-Sasson–Nordström's own Theorem 2.3).
   - No scope narrowing or weakening: Theorem 1 proves $|\operatorname{Vars}(\mathcal{D})| \le m \sum_{j=1}^{k-1} B^j + \max(0, m B^{k-1} - 1) \le 3 k^{k-1} m^k = O(|\mathcal{D}|^k)$ for **every** fixed integer $k \ge 1$ and **every** minimally unsatisfiable $k$-DNF set $\mathcal{D}$ of size $m = |\mathcal{D}| \ge 1$.

2. **Edge cases checked:**
   - $m = 1$: unsatisfiability forces $D_1 = \emptyset$, so $|\operatorname{Vars}(\mathcal{D})| = 0$, matching the Theorem 1 formula with $B = 0$ and $0^0 := 1$.
   - $k = 1$: empty sum gives $|U| = 0$, $|\mathcal{P}| \le m$, and Lemma 2 recovers Tarsi's 1986 bound $|\operatorname{Vars}(\mathcal{D})| \le m - 1$.
   - Empty DNF ($D_i = \emptyset$) or tautological DNF ($\emptyset \in D_i$): minimal unsatisfiability forces $D_i = \emptyset \implies V = \emptyset$, and $\emptyset \in D_i \implies D_i = \{\emptyset\}$ (which touches no variables and passes through Lemmas 1–2 intact, since $\operatorname{Vars}(\emptyset) = \emptyset \subseteq U \cup Y_{\mathcal{Q}}$).
   - Antichain property of $D_i$: minimal unsatisfiability ensures no proper subterm $T \setminus \{a\}$ can already lie in $D_i$.

3. **Line-by-line check of Lemma 1 (`PROOF.md` L47–93):**
   - Recursive construction of $\mathcal{N}_{i, 0}, \dots, \mathcal{N}_{i, k-1}$: for any $S \in \mathcal{N}_{i, d}$ with some $T \in D_i$, $S \subsetneq T$, picking $a \in T \setminus S$ and applying minimal unsatisfiability gives $\alpha_{i, S}$ satisfying $T \setminus \{a\}$ (hence $S$) and every $D_j$ ($j \neq i$).
   - $\rho_{i, S} := S \cup \bigcup_{j \neq i} T_j$ is consistent (witnessed by $\alpha_{i, S}$) with $|\rho_{i, S} \setminus S| \le k(m - 1) = B$.
   - Hitting property: any $T' \in D_i$ with $S \subseteq T'$ must intersect $\neg \rho_{i, S}$ (else $\rho_{i, S} \cup T'$ extends to a satisfying assignment of $\mathcal{D}$), and $T' \cap \neg S = \emptyset$ by consistency of $T'$, so $T' \cap \neg(\rho_{i, S} \setminus S) \neq \emptyset$.
   - Distinct-variable property: any $a' = \neg b$ ($b \in \rho_{i, S} \setminus S$) has $\operatorname{var}(a') \notin \operatorname{Vars}(S)$ by consistency of $\rho_{i, S}$, so $S \cup \{a'\}$ is a consistent $(d + 1)$-literal set.
   - Inductive inclusion $\operatorname{Vars}(S) \subseteq \bigcup_{r=0}^{d-1} \bigcup_{S'} \operatorname{Vars}(\rho_{i, S'} \setminus S')$ yields $U = \bigcup_{i, d, S} \operatorname{Vars}(\rho_{i, S} \setminus S)$, giving $|U| \le m \sum_{j=1}^{k-1} B^j$, $\operatorname{Vars}(S) \subseteq U$ for $S \in \mathcal{N}_{i, k-1}$, and $|\mathcal{P}| \le m B^{k-1}$.
   - Property 4: for any $T \in D_i$ with $y \in \operatorname{Vars}(T) \cap Y$, stepping down $d = 0 \to k - 1$ gives $S_{k-1} \in \mathcal{N}_{i, k-1}$ with $S_{k-1} \subseteq T$ and $\operatorname{Vars}(S_{k-1}) \subseteq U$; since $\ell_y \notin S_{k-1}$ and $|T| \le k$, $|T| = k$ and $T = S_{k-1} \cup \{\ell_y\}$ with $(i, S_{k-1}) \in \mathcal{P}$. Completely airtight.

4. **Line-by-line check of Lemma 2 (`PROOF.md` L96–144):**
   - Lemma 1(4) implies $N_G(\mathcal{P}) = Y$, handling $|\mathcal{P}| = 0 \implies Y = \emptyset$.
   - Assuming $|\mathcal{P}| \ge 1$ and $|Y| \ge |\mathcal{P}|$, $\delta(\emptyset) = 0 \ge \delta(\mathcal{P})$, so a proper subset $\mathcal{Q} \subsetneq \mathcal{P}$ maximizing $\delta(\mathcal{Q}) = |\mathcal{Q}| - |N_G(\mathcal{Q})|$ maximizes $\delta$ over all subsets of $\mathcal{P}$, verifying Hall's condition $|N_G(\mathcal{R}) \cap Y_{\mathrm{free}}| \ge |\mathcal{R}|$ for every $\mathcal{R} \subseteq \mathcal{P} \setminus \mathcal{Q}$.
   - Hall's Marriage Theorem gives an injection $f : \mathcal{P} \setminus \mathcal{Q} \to Y_{\mathrm{free}}$ and terms $T_{(i, S)} = S \cup \{\ell_{(i, S)}\} \in D_i$.
   - Claim 1 ($\mathcal{D}'$ satisfiable): picking $(i_0, S_0) \in \mathcal{P} \setminus \mathcal{Q}$ (nonempty since $\mathcal{Q} \subsetneq \mathcal{P}$), $S_0 \subsetneq T_{(i_0, S_0)}$ (as $f(i_0, S_0) \in Y$ and $\operatorname{Vars}(S_0) \subseteq U$), so minimal unsatisfiability yields $\alpha$ satisfying $\mathcal{D}^{(0)}$; every term $T^* \in D_i^{(0)}$ satisfied by $\alpha$ either equals $S_0 \in D_{i_0}'$, lies in $D_i$ with $\operatorname{Vars}(T^*) \subseteq U \cup Y_{\mathcal{Q}}$ (hence in $D_i'$), or touches $Y_{\mathrm{free}}$ and by Lemma 1(4) has the form $S \cup \{\ell_y\}$ with $(i, S) \in \mathcal{P} \setminus \mathcal{Q}$ (since $y \notin N_G(\mathcal{Q})$), giving $S \in D_i'$ satisfied by $\alpha$.
   - Claim 2 ($\tilde{\alpha}$ satisfies $\mathcal{D}$): modifying $\alpha$ solely on $Y_{\mathrm{free}}$ (disjoint from $U \cup Y_{\mathcal{Q}}$) to satisfy $\ell_{(i, S)}$ at $f(i, S)$ is well-defined by injectivity of $f$ (note pairs $(i, S)$ distinguish different formulas $D_i$ sharing $S$), preserves every term of $D_i'$ on $U \cup Y_{\mathcal{Q}}$, and upgrades every $S \in D_i'$ ($(i, S) \in \mathcal{P} \setminus \mathcal{Q}$) to $T_{(i, S)} = S \cup \{\ell_{(i, S)}\} \in D_i$, contradicting unsatisfiability of $\mathcal{D}$. Completely airtight.

5. **Theorem 1 algebra & Section 6 remark (`PROOF.md` L148–169):**
   - Exact identity $(2 B^{k-1} - 2)(B - 1) - (B^k - B) = (B - 2)(B^{k-1} - 1) \ge 0$ for $B \ge 2$ verified algebraically, yielding $|V| \le 3 k^{k-1} m(m-1)^{k-1} - 2m - 1 < 3 k^{k-1} m^k$ for all $k \ge 2, m \ge 2$ (and $\le 3 k^{k-1} m^k$ for all $k \ge 1, m \ge 1$).
   - Section 6 remark on $\Theta_k(m^{k+1})$ terms vs $\Theta_k(m^k)$ variables matches Nordström–Razborov §3.1's weight-$\le 1$ $k$-DNF gadget $\mathcal{W}_m$ lifted over a triangular CNF.

6. **Mechanical check:** `.venv/bin/python targets/nordstrom-0910.3127-conj1/verify.py` (pure-stdlib, zero floats) exited `0` (`PASS`), constructively verifying Lemmas 1–2, Theorem 1 inequalities, and Hall's extension mechanism across $k = 1, 2, 3$ test families.

**Conclusion:** Complete, self-contained, elementary, and fully rigorous proof of Nordström–Razborov (2009/2011, `arXiv:0910.3127v2`, §5) Conjecture 1. **AUDIT PASS.**
