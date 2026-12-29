# Independent Pro Audit (R1) — `truszczynski-cs0002001-co-ssm-wp`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **3 minor non-blocking nits (`N1`–`N3`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/truszczynski-cs0002001-co-ssm-wp/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASSED`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/truszczynski-cs0002001-co-ssm-wp/TARGET.md`: `09de60c2de3cec92e1f5bed7ca632ed93ac6a15fce1753f805056ce8369f23fd` (`09de60c2`, 53 lines, 5,130 bytes, trailing NL)
  - `targets/truszczynski-cs0002001-co-ssm-wp/PROOF.md`: `dd0ae33e027f9fce08800c6713517768f92f792ea26fa2617d4f645b9ae0f8cf` (`dd0ae33e`, 139 lines, 13,978 bytes, trailing NL)
  - `targets/truszczynski-cs0002001-co-ssm-wp/verify.py`: `5e692dd948437d37c704af6be839540e24cdb84acf9ea39e266c85c7d72b5812` (`5e692dd9`, 294 lines, 11,353 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/cs_0002001.src`: `7e9609da19217dcf7725a01598c3422938608d5c8aeecdc02ac323f2764f96b4` (`7e9609da`, 37,595 bytes); unpacked `tplp-revised-2.tex`: `7417d164f4cfabac198c69c3658ca4b022727bd6a1b1efe5f2afd8ff160d0479` (`7417d164`, 1,525 lines, 74,712 bytes)
  - Follow-up source `tools/.arxiv_cache/eprint/cs_0107027.src` (`single.tex`): `a98e6d68af93798d4ad018f4dcb52c83fbb8c6ab593787a82c5822bb1f7713b7` (`a98e6d68`, 26,303 bytes)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against unpacked `cs_0002001.src` (`tplp-revised-2.tex`) and `cs_0107027.src` (`single.tex`):
- **Open problem (`tplp-revised-2.tex:L1353–1359`):**
  > *"There is a natural variation on the problem of computing large stable models: given a logic program $P$ and an integer $k$ (parameter), decide whether $P$ has a stable model of size at least $|\mathrm{At}(P)| - k$. This version of the problem $\mathit{LSM}$ was recently proved by Zbigniew Lonc and the author to be W[3]-hard (and, hence, fixed-parameter intractable) [lt01]. The upper bound for the complexity of this problem remains unknown."*
  Matches `TARGET.md:L14` verbatim.
- **Follow-up status (`single.tex:L272–281, L420–453`):** Both $\mathrm{STM}'_\le(\mathcal{A})$ ($|\mathrm{At}(P)| - k \le |M|$) and $\mathrm{STM}'_=(\mathcal{A})$ ($|\mathrm{At}(P)| - k = |M|$) are listed in Table 3 (`L430`) as `W[3]-h`, with `L450–453` explicitly stating: *"For two problems involving stable models, $\mathrm{STM}'_=(\mathcal{A})$ and $\mathrm{STM}'_\le(\mathcal{A})$, we could only prove that they are W[3]-hard. For these two problems we did not succeed in establishing any upper bound on their fixed-parameter complexities."*
- **Definitions (`tplp-revised-2.tex:L103–153`):** Normal propositional logic program $P$, $\mathrm{At}(P)$, positive/negative bodies $B^+(r), B^-(r)$, Gelfond–Lifschitz reduct $P^M$, least model $\mathrm{lm}(P^M)$, and stable model $M = \mathrm{lm}(P^M)$ match `PROOF.md:L9–19` verbatim.

---

## 2. Independent Line-by-Line Mathematical Verification

- **Part A — Membership in $\mathrm{W[P]}$ (`PROOF.md:L32–58`):** **PASS** (under standard Flum–Grohe 2006 fpt-reducibility $k' \le g(k)$; see `N1` for strict $k' = g(k)$ padding).
  - *Case $k \ge N$ (`L35`):* Enumerating all $2^N$ subsets $M \subseteq \mathrm{At}(P)$ and computing $\mathrm{lm}(P^M)$ takes $2^N \cdot \mathrm{poly}(|P|) \le 2^k \cdot \mathrm{poly}(|P|)$ FPT time. Handles $P = \emptyset$ ($N = 0$), $k > N$ (always NO for $\mathrm{STM}'_=$, tests any stable model for $\mathrm{STM}'_\le$), and $k = N$ cleanly.
  - *Case $0 \le k < N$ (`L36–54`):* For $d \in \{0, 1\}^N$ encoding $D(d) = \{a : d_a = 1\}$ and $M(d) = \mathrm{At}(P) \setminus D(d)$, a rule $r$ survives in $P^{M(d)}$ iff $B^-(r) \cap M(d) = \emptyset \iff \bigwedge_{c \in B^-(r)} d_c = 1$. By induction on $t = 0, \dots, N$, $T_t[a] = 1 \iff a \in T_{P^{M(d)}}^t(\emptyset)$ (handling facts, unused-head atoms, self-loops, and $B^+(r) \cap B^-(r) \neq \emptyset$ identically to Gelfond–Lifschitz). Because the ascending chain $T_0 \subseteq T_1 \subseteq \dots \subseteq \mathrm{At}(P)$ in a set of size $N$ stabilizes by step $N$, $\{a : T_N[a] = 1\} = \mathrm{lm}(P^{M(d)})$ (and step $N - 1$ would not suffice, e.g. on an $N$-atom chain). Output gate $\mathrm{out}_P$ checks $T_N[a] \leftrightarrow \neg d_a$ for every $a \in \mathrm{At}(P)$, so $C_P(d) = 1 \iff M(d)$ is a stable model of $P$. Adding $k$ ignored dummy inputs $z_1, \dots, z_k$ converts exact weight $|d| + |z| = k$ to $|d| \le k$ for $\mathrm{STM}'_\le(\mathcal{A})$. Polynomial-size circuit, valid FPT reduction to $\mathrm{WCS} \in \mathrm{W[P]}$.
- **Part B — $\mathrm{W[P]}$-Hardness (`PROOF.md:L60–133`):** **PASS** (see `N1` on boundary parameter value $k' = 0$ vs. $k' = k$).
  - Reduces from $\mathrm{WMCS}$ (Weighted Monotone Circuit Satisfiability, exact weight $= k$, fan-in $2$ `AND`/`OR` + constants `0`/`1`), which is canonically $\mathrm{W[P]}$-hard (Abrahamson–Downey–Fellows 1995; Downey–Fellows 1999; Flum–Grohe 2006).
  - Boundary cases ($k > n$, $k = 0$, $k = n$, and $1 \le k < n$ with $C(0^n) = 1$, including $n = 0$ and $\mathtt{out} = x_i$ with $m = 0$) are all evaluated in $O(|C|)$ time and return exact YES/NO answers.
  - Equation (1) (`L75–78`): Under $1 \le k < n$ and monotonicity of $C$, $\exists x \in \{0, 1\}^n$ with $|x| = k$ and $C(x) = 1 \iff \exists (i_1, \dots, i_k) \in [n]^k$ with $C(x_{\{i_1, \dots, i_k\}}) = 1$ (padding any subset of size $\le k < n$ to size $k$ preserves $C = 1$ by monotonicity).
  - Construction $P(C, k)$ (`L79–90`): Every atom of $\{p_{r, i}\} \cup W$ appears as a rule head (selectors have $n \ge 2$; all $a \in W$, including constant-`0` gates, appear as heads in Group 4 $a \leftarrow \mathtt{out}$). Every rule is normal, has body length $\le 2$, and has either a pure-positive body (Groups 3–4) or a single negative literal (Groups 1–2); total size $O(kn^2 + |C|)$.
  - Exact Equivalence Claim (`L92–131`):
    - $(2) \Rightarrow (3)$: Immediate.
    - $(3) \Rightarrow (1)$: Only Group-1 rules have heads in $B_r = \{p_{r, 1}, \dots, p_{r, n}\}$; if $B_r \subseteq M$, all Group-1 rules for block $r$ are blocked, giving $B_r \cap \mathrm{lm}(P^M) = \emptyset$, contradicting $n \ge 2$. Pairwise disjointness of $B_1, \dots, B_k$ and $|D| \le k$ force $|D| = k$, $D \cap B_r = \{p_{r, i_r}\}$, and $W \subseteq M$ (so $\mathtt{out} \in M$). If $C(x_S) = 0$ for $S = \{i_1, \dots, i_k\}$, then $I := \bigcup_r (B_r \setminus \{p_{r, i_r}\}) \cup \{w \in W : \mathrm{val}_C(w, x_S) = 1\}$ satisfies every rule in $P^M$ — crucially, all Group-4 flood rules $a \leftarrow \mathtt{out}$ are vacuously satisfied because $\mathtt{out} \notin I$ — forcing $\mathrm{lm}(P^M) \subseteq I \not\ni \mathtt{out}$, contradicting $\mathtt{out} \in M$. Thus $C(x_S) = 1$.
    - $(1) \Rightarrow (2)$: Given $(i_1, \dots, i_k)$ with $C(x_S) = 1$, $M := \mathrm{At}(P(C, k)) \setminus \{p_{1, i_1}, \dots, p_{k, i_k}\}$ has size $|\mathrm{At}(P)| - k$. Group-1 facts derive exactly $B_r \setminus \{p_{r, i_r}\}$ (and all rules with head $p_{r, i_r}$ are deleted), Group-2 facts derive $\{x_i : i \in S\}$, topological induction along Group-3 rules derives every wire with $\mathrm{val}_C(w, x_S) = 1$ including $\mathtt{out}$, and Group-4 flood rules derive all of $W$. Thus $\mathrm{lm}(P^M) = M$.

---

## 3. Non-Blocking Nits (`N1`–`N3`)

- **`N1` (`PROOF.md:L35, L62, L69–73`, `TARGET.md:L31`, `verify.py:L76–86`) — Parameter value $k'$ on trivial/boundary branches vs. strict Downey–Fellows (1999) / `single.tex:L211`:**
  `PROOF.md:L62` writes *"preserving the parameter $k' = k$"* (`TARGET.md:L31`: *"identity parameter $k' = k$"*), while the boundary branches (`L69–73`: $k > n$, $k = 0$, $k = n$, or $C(0^n) = 1$) output $(P_{\mathrm{yes}}, 0)$ or $(P_{\mathrm{no}}, 0)$ with $k' = 0$ even when $k \ge 1$ (and Part A `L35` outputs $k' \in \{0, 1\}$ when $k \ge N$). Under the standard modern Flum–Grohe (2006) definition of fpt-reduction ($k' \le g(k)$, cited at `PROOF.md:L24`), both reductions are completely valid ($k' \le k + 1$ in Part A, $k' \le k$ in Part B). Note that strict $k' = k$ equality (matching `PROOF.md:L62` verbatim as well as the stricter Downey–Fellows 1999 / `single.tex:L211` condition `"y' depends upon y only"`) is trivially achieved by using $k$-input constant-`1`/`0` circuits with $k' = k$ in Part A (`L35`), and $P_{\mathrm{yes}, k} = \{b_1 \leftarrow b_1, \dots, b_k \leftarrow b_k\}$ ($k \ge 1$; $\{a \leftarrow\}$ for $k = 0$) and $P_{\mathrm{no}} = \{a \leftarrow \neg a\}$ with $k' = k$ in Part B (`L69–73`).
- **`N2` (`PROOF.md:L51`, `TARGET.md:L29`) — Meaning of $|P|$ in circuit size bound:**
  `PROOF.md:L51` states $C_P$ has size $O(N \cdot (|P| + N))$ (`TARGET.md:L29`: $O(N \cdot |P|)$). In `tplp-revised-2.tex:L117, L175`, $|P|$ denotes the number of rules while $\mathrm{size}(P)$ denotes total atom occurrences; reading $|P|$ as total encoding size makes $O(N \cdot (|P| + N))$ exact (if $|P|$ is rule count, the size is $O(N \cdot (\mathrm{size}(P) + N)) = O(N^2 |P| + N^2)$, still polynomial).
- **`N3` (`TARGET.md:L5, L16`, `PROOF.md:L6`) — Minor bibliographic/line citations:**
  In `single.tex`, the cited passage runs through line `453` (`L450–453`, not `449–452`). Also check the exact *TPLP* VoR bibliographic metadata for `doi:10.1017/S1471068402001138` (DOI year code `02` corresponds to *TPLP* Vol. 2(1), 2002 rather than `1(6), 2001` in `TARGET.md:L5`).

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/truszczynski-cs0002001-co-ssm-wp/verify.py`
   - Output: exit `0`, empty stderr, `ALL CHECKS PASSED` (11 concrete cases, 200 random monotone circuits with exact tuple bijection and zero $|D| < k$ stable models, 5 programs / 148 $D$-subsets for $C_P$).
   - External AST & file check: `nodes=2383`, stdlib-only imports `['itertools', 'random']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=0`, `ast.Pow=0`, `ast.Mod=0`, `asserts=8`, trailing LF verified on all 3 files.
2. **Independent clean-room verification (exit `0`):**
   - Verified $N$-step stabilization of $C_P$ on a $4$-atom positive chain ($T_3[a_4] = 0$, $T_4[a_4] = 1$), verified $C'_P(d, z)$ with $k$ dummy bits over all $2^{N+k}$ weight-$k$ assignments on a multi-size stable-model program ($|D| \in \{1, 2\}$) for $k \in \{0, 1, 2, 3\}$.
   - Verified boundary and minimal nontrivial Part B cases not in `verify.py`: $n = 0$ ($k \in \{0, 1\}$), $n = 2, k = 1$, and $n = 3, k = 2$ with $\mathtt{out} = x_0$ (exact bijection with all $5$ tuples in $[3]^2$ containing $0$, zero $|D| < 2$ stable models).
   - Verified the strict $k' = k$ padded trivial instances from `N1` for $k \in \{0, 1, 2, 3\}$ (`CLEAN_ROOM_TRUSZCZYNSKI: ALL CHECKS PASSED`).

---

## 5. Gate 3 Caveats

- **High-priority 2001–2026 literature sweep (26.8y old problem):** Because $\mathrm{STM}'_\le(\mathcal{A})$ and $\mathrm{STM}'_=(\mathcal{A})$ are canonical problems in parameterized ASP / logic programming (`cs/0002001`, `doi:10.1017/S1471068402001138`; follow-up Lonc–Truszczyński `cs/0107027`, *ACM TOCL* 4(1), 2003, `doi:10.1145/601775.601779`), disjoint Gate 3 must thoroughly inspect **both** VoR papers and all 2001–2026 citing and related papers on parameterized complexity of stable models / answer set programming / large stable models / `W[P]`-completeness (e.g., Truszczyński, Lonc, Fichte, Szeider, Gottlob, Scarcello, Sideri, Meier, Thomas, Vollmer, Lackner, Pfandler, Pichler, Woltran, Dvořák, Ordyniak, Bliem, Morak, Gebser, Schaub, Flum, Grohe, Downey, Fellows, Cesati, Lin, Zhao) to rule out any prior `W[P]`-completeness proof or upper bound in the published literature or theses.
- Also verify the exact *TPLP* VoR volume/issue/year for `doi:10.1017/S1471068402001138` (`N3`).
