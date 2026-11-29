# Independent Adversarial Audit — `beigel-tr98-026-bounded-query-gaps`

- **Target:** `targets/beigel-tr98-026-bounded-query-gaps/`
- **Primary Source Verified:** Richard Beigel, *"Gaps in Bounded Query Hierarchies"*, `ECCC TR98-026` (May 4, 1998; cached at `tools/.eccc_cache/TR98-026.pdf`, 22 pp.) / *CCC 1999*, pp. 124–141 (`DOI:10.1109/ccc.1999.766271`)
- **Auditor:** `audit-1` (Pass-1 independent adversarial Pro audit)
- **Date:** 2026-11-29
- **Verdict:** **PASS**

---

## 1. Independence & Evidence Inspected

Read strictly per Charter independence protocol (ignoring author commentary/rationale/helper notes):
- Primary source `tools/.eccc_cache/TR98-026.pdf` (extracted and sanitized directly): §1 Eq. (4)–(5) (printed p. 3 / PDF p. 4), §2 Defs. 1–2 (printed pp. 3–4 / PDF pp. 4–5), §3 Theorem 3(i)–(ii) (printed pp. 4–5 / PDF pp. 5–6), §4 Def. 4 & Fact 5 (printed p. 5 / PDF p. 6), §6 Corollary 10 (printed p. 9 / PDF p. 10), §7 Lemma 12 & Theorems 13–14 (printed pp. 10–11 / PDF pp. 11–12), §9 *Open Questions* (printed pp. 13–14 / PDF pp. 14–15), and Appendix 1 (printed pp. 16–21 / PDF pp. 17–22).
- `targets/beigel-tr98-026-bounded-query-gaps/TARGET.md` (L1–43).
- `targets/beigel-tr98-026-bounded-query-gaps/PROOF.md` (L1–313).
- `targets/beigel-tr98-026-bounded-query-gaps/verify.py` (L1–514), re-executed independently (`exit 0`, Suites 1–5 `PASS`, AST zero-float `(0, 0, 0)`).
- `targets/beigel-tr98-026-bounded-query-gaps/notes/check-check-1.md` (L1–67, `PASS`) and `notes/indep_check_check-1.py`, re-executed independently (`exit 0`).
- `targets/beigel-tr98-026-bounded-query-gaps/notes/novelty-gate2-watch-1.md` (L1–52, Gate 2 `PASS`, `#872`), plus independent `search_web` spot-check.

---

## 2. Statement Faithfulness & Scope Audit

1. **Exact Match to Primary Source (`TR98-026` §9, printed p. 14 / PDF p. 15):**
   `TR98-026` §9 verbatim asks:
   - *"Can this nonuniform upper bound be extended to larger numbers of queries? For example, $\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A \subseteq \mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$."*
   - *"Or, can the $\lfloor \frac{4}{3}m \rfloor$ lower bound be extended to nonuniform computation."*
   All complexity-class definitions ($\mathrm{P}_F^A$, $\mathrm{P}_F^A/\mathrm{poly} = (\mathrm{P}/\mathrm{poly})_F^A$, $m\text{-tt}$, $\mathrm{btt}$, $m\text{-fixed}$, $k\text{-maj}(b_1, \dots, b_k) = \mathbf{1}[\sum b_i > k/2]$) in `PROOF.md` §1 (L14–22) match `TR98-026` Defs. 1–2 and Def. 4 verbatim. Every printed page citation in `PROOF.md` (§1 L5, L14; §4.3 L300) matches `TR98-026.pdf` exactly.
2. **Scope Honesty & Non-Blocking `TARGET.md` Metadata Note:**
   - `PROOF.md` Theorem 1 and Corollary 1.1 completely settle both explicit §9 nonuniform open questions for every $m \ge 3$ (showing Beigel's Eq. (5) / Theorem 14 is sharp at $m = 2$) and construct a computable (recursive) oracle $A$.
   - `PROOF.md` §1 (L37–40) and `TARGET.md` (L39–42) explicitly state that uniform Eq. (4), tightening $[\lfloor \frac{4}{3}m \rfloor, 2m]$, alternating gaps, and Chang's conjecture for $A \in \mathrm{NP}$ remain open and are not claimed.
   - *Non-blocking editorial note (echoing `watch-1` `#872`):* `TARGET.md` L11 title and L2/L15 foreground uniform Eq. (4) and cite `p. 4` (which is PDF p. 4 / printed p. 3), while `TARGET.md` L37–42 accurately scopes the resolution to §9 p. 14 nonuniform questions. Updating the `TARGET.md` title/p. 3–4 wording is optional on publication and does not affect mathematical validity or scope honesty.

---

## 3. Line-by-Line Adversarial Mathematical Audit

### 3.1 Lemma 2.1 (`PROOF.md` L71–92) — Threshold & Majority $\mathbb{F}_2$-Degree Properties
- **Part 1 (L72, L85):** Minimum-degree monomial $\prod_{i \in S} x_i$ in $p_{\mathrm{Th}_t^k}$ evaluated on $\mathbf{1}_S$ isolates that single monomial, forcing $|S| \ge t$. Dualizing via $x_i \mapsto 1 \oplus x_i$ and negating gives $\mathrm{Th}_{k+1-t}^k$ with identical $\oplus$-degree, yielding $\oplus\text{-deg}(\mathrm{Th}_t^k) \ge \max(t, k + 1 - t) \ge \lceil (k + 1)/2 \rceil$. **Verified.**
- **Part 2 (L73, L86):** Fixing coordinates outside $\{1, \dots, k\}$ to a zero $a$ of $h$ restricts $h$ to $\mathrm{OR}_k$ (resp. $\neg\mathrm{AND}_k$ after input negation), forcing $\oplus\text{-deg}(h) \ge k$. **Verified.**
- **Part 3 (L74–77, L87–90):** For $3 \le m < n \le \lfloor 4m/3 \rfloor$, $d = n - m$ satisfies $3d \le m$, so $p \ge m - d \ge 2m/3$ forces both $p \ge \lfloor m/2 \rfloor + 1 \ge \lceil m/2 \rceil$ and $p \ge 2d \implies \lfloor p/2 \rfloor + 1 > d$. Thus $g' = \mathrm{Th}_{t'}^p$ has $1 \le t' \le p$ (nonconstant). Both the max-weight zero argument ($t' \le \lfloor p/2 \rfloor \implies p - w \ge \lceil p/2 \rceil + 1 \ge \lfloor p/2 \rfloor + 1 > d$) and min-weight zero argument ($t' \ge \lfloor p/2 \rfloor + 1 \implies w \ge \lfloor p/2 \rfloor + 1 > d$) are airtight. At $p = m$, the author correctly notes that the even-$m$ upper bound from $g \implies (\Delta \oplus (1 - c_1))$ gives $\oplus\text{-deg}(\Delta) \ge m - \lfloor m/2 \rfloor = \lceil m/2 \rceil$, which still strictly exceeds $d$ (since $2d \le \frac{2}{3}m < m \implies d \le \frac{m-1}{2} < \lceil m/2 \rceil$). **Verified.**
- **Part 4 (L78, L91):** $\phi = g \lor (h_1 \oplus h_2) = g \oplus h_1 \oplus h_2 \oplus g(h_1 \oplus h_2) \equiv 1$ in $\mathbb{F}_2[x_1, \dots, x_m]/(x_i^2 - x_i)$. Any nonzero monomial $t$ of $p_{h_2}$ containing $x_m$ with $\deg(t) \le \lfloor m/2 \rfloor$ has degree $\ge 1$ (cannot cancel with $1$), contains $x_m$ (absent from $p_{h_1}$), and has degree strictly below every monomial of $p_g$ and $p_g \cdot (p_{h_1} \oplus p_{h_2})$ (each $\ge \lfloor m/2 \rfloor + 1$ by Part 1 and multilinear union of supports). **Verified.**
- **Part 5 (L79–82, L92):** Checked all three bullets, including $t' = \lfloor (n+1)/2 \rfloor + 1 - r_1 \in [1, q]$ for $q \ge m + 1$ (using $n < 2m \implies \lfloor (n+1)/2 \rfloor \le m \implies t' \le m + 1 \le q$) and semantic dependence of $(n+1)\text{-maj}$ on every variable. **Verified.**

### 3.2 Fact 2.2 (`PROOF.md` L100–119) — Quadratic-Padding Prefix-Free Coding
- Exact length check: $|\mathrm{core}(Q, j)| = 1 + (2\sum_{r=1}^n |x_r| + 2n) + 2^n + \lceil \log_2 m \rceil + 1 = 2\sum_{r=1}^n |x_r| + C_{m, n} \le 2n M + C_{m, n} \le L(M)$, with $C_{m, n} \ge 28$ for $m \ge 3, n \ge 4$ and $L(M) > \max(M, M^2)$ for all $M \ge 0$.
- Unique decodability verified: stripping trailing `0`s isolates the unique terminating `"1"` of `core(Q, j)`; on 2-bit aligned offsets starting at index `1`, `dbl(x_r)` uses only `"00"`/`"11"` (including empty strings $x_r = \varepsilon$), so the $n$ `"01"` delimiters uniquely recover $(x_1, \dots, x_n)$, followed by fixed-length $\hat{h}$ ($2^n$ bits) and $\mathrm{bin}_m(j)$ ($\lceil \log_2 m \rceil$ bits). All $m$ strings of $r(Q)$ have identical length $L(M)$ and start with `"1"`, disjoint from `"0"`-prefixed noncoding strings.
- Polynomial-time ($O(M^2)$) encoding immediately yields (CODE) $\implies \mathrm{P}_{n\text{-tt}}^A \subseteq \mathrm{P}_{m\text{-maj}}^A$ (both uniformly and with `/poly` advice). **Verified.**

### 3.3 Lemma 2.3 (`PROOF.md` L127–210) — Self-Contained Repaired Key Lemma
Adversarially probed every edge case, including blocks of minimal length $|\vec{b}| = N$ (where $X' \cap \Sigma^{< |\vec{b}|} = \emptyset$ and $Q_{\vec{b}}$ is constant $0$ or $1$), repeated predicates across blocks, and the interplay between $\prec_{\mathrm{set}}$-minimality of $Z_H$ and $|Z|$-minimality:
- **Basic Legal Extension Fact (L135–136):** Since $|W \cap [\vec{b}]| \le d$, at least $m - d \ge \lfloor m/2 \rfloor + 1 \ge \lceil m/2 \rceil$ coordinates remain free in every block, so setting them all to $c = Q_{\vec{b}}(\alpha)$ achieves $g(\vec{b}) = c$ for both $c = 0$ and $c = 1$. **Verified.**
- **Well-foundedness of $\prec_{\mathrm{set}}$ & $\prec^*$ (L138):** Order type $\omega^\omega$; whenever $[\vec{b}] \subseteq V$, every element of $\mathrm{vars}(Q_{\vec{b}})$ has length $< |\vec{b}| \le \max(V)$, forcing $\mathrm{vars}(Q_{\vec{b}}) \prec_{\mathrm{set}} V$ even when $V$ contains strings longer than $|\vec{b}|$ or $\mathrm{vars}(Q_{\vec{b}}) = \emptyset$. **Verified.**
- **Base Cases 1a, 1b, 2 (L150–159):** Checked $|\vec{b}| = N$ in Subcase 1b explicitly: since $D \subseteq \Sigma^N$ is noncoding and disjoint from $[\vec{b}]$, assigning $\alpha_W$ and $\alpha_D$ (via Lemma 2.1(5)), extending to $\Sigma^{< |\vec{b}|}$ (vacuous if $|\vec{b}| = N$), setting $\vec{b} := u$, and completing remaining length-$|\vec{b}|$ and length-$>|\vec{b}|$ strings keeping $W$ and $D$ fixed preserves legality across all other blocks $\vec{b}' \neq \vec{b}$ (since $|W \cap [\vec{b}']| \le d$). Base Case 2's $\lfloor m/2 \rfloor$ ones and $(m - 1) - \lfloor m/2 \rfloor$ zeros on $S_{\vec{b}}$ leaves the remaining variable decisive for both odd and even $m$. **Verified.**
- **Inductive Case 1 (L170) & Case 2 (L172–181):** Partition (1)–(3) is exhaustive; Case 1 absorbs $\neg w$ without altering $Z_H$ and contradicts minimality of $k$. In Case 2.3.1, $z \in Z \subseteq X' \setminus W$ guarantees $z \notin W$ and $z \notin D$; flipping $\alpha(z)$ to $a$ preserves $g(\vec{b}) = a$ by monotonicity of $m\text{-maj}$ for both $a = 0$ and $a = 1$ without disturbing any other block of length $\le |\vec{b}|$. In Case 2.3.2, falsity of $(g' \oplus a) \implies (h \oplus (1 - c))$ yields $v$ with $g'(v) = 1 - a = Q_{\vec{b}}(\alpha')$ and $h(v) = 1 - c$. **Verified.**
- **Inductive Case 3 (L183–209):**
  - Unfolding any $H' \oplus \hat{H}'$ (absorbing any constant term of $\hat{H}'$ into $H'$) gives an (a)–(b) representation with the same inner variable set $\mathrm{vars}(H')$, so $Z_H$ stays $\prec_{\mathrm{set}}$-minimal among all (a)–(b) representations of $\Gamma$; moreover $Z_H \subseteq Z$ holds automatically at the minimizer (any variable $u \in Z_H$ absent semantically from $H \oplus \hat{H}$ could be fixed to $0$ in both $H$ and $\hat{H}$, strictly reducing $\mathrm{vars}(H)$ under $\prec_{\mathrm{set}}$).
  - **Subcase 3.3.1 (L187–202):** Clean, airtight repair of `TR98-026` Appendix 1. Taking the XOR of two legal $\alpha'_1, \alpha'_2$ with the same $w = \alpha'|_{W_H}$ and $c = Q_{\vec{b}}(\alpha')$ cancels $H(\vec{b}, w)$ and leaves $\Delta(\vec{b}) = \hat{H}(\vec{b}, \alpha'_1(U)) \oplus \hat{H}(\vec{b}, \alpha'_2(U))$ of $\oplus$-degree $\le d$ constant on $g^{-1}(c)$; Lemma 2.1(3) at $p = m$ forces $\Delta$ identically constant, so $\Delta(\vec{1}) = \Delta(\vec{0})$ makes $\psi(w) := \hat{H}(\vec{1}, \alpha'(U)) \oplus \hat{H}(\vec{0}, \alpha'(U))$ depend solely on $w$ (working cleanly even if $Q_{\vec{b}} \equiv 0$ or $Q_{\vec{b}} \equiv 1$), collapsing $\Gamma''$ onto inner predicate $Q_{\vec{b}}$ with $\mathrm{vars}(Q_{\vec{b}}) \prec_{\mathrm{set}} Z_H$, contradiction.
  - **Subcases 3.3.2 & 3.3.3 (L204–208):** Exhaustive partition of $[\vec{b}] \not\subseteq Z_H$; Subcase 3.3.3.1 preserves $H$ and legality via $b_m: 0 \to 1$ monotonicity of $m\text{-maj}$, and Subcase 3.3.3.2 invokes Lemma 2.1(4) unconditionally since $b_m \notin Z_H$ forces $h_2$ to carry the semantic dependence on $b_m$. **Verified.**

### 3.4 Section 4 (`PROOF.md` L214–301) — Sunflower, Measure $\mu$, Theorem 1, Corollary 1.1
- **Lemma 3.1 (L218–220):** Self-contained padding + Erdős–Rado induction verified (strict inequality in pigeonhole step holds since $|\mathcal{F}| > k!(p-1)^k \ge 1 \implies |U| > 0$). **Verified.**
- **Lemma 3.2 (L226–235):** Checked $|z| \ge N^{2^{\mathrm{ht}(z)}}$, $M_{\mathrm{in}}^c + c \le ((n+1)^c + c) N^c < N^{c+1}$ (for $N \ge (n+1)^c + c + 2$), $2^{\mathrm{ht}(z)} < c + 1 < 2^{H_c + 1} \implies \mathrm{ht}(z) \le H_c$ (even when $c + 1$ is an exact power of $2$), and geometric expansion bound $\sum_{r=0}^{H_c} n^{r+1} < \frac{4}{3} n^{H_c + 1} < 2 n^{H_c + 1}$ for $n \ge 4$. **Verified.**
- **Lemma 3.3 (L247–255):** Downward-closure and block-closure of $W_{\mathrm{all}} = C \cup P_1 \cup \dots \cup P_{p'}$ ensure top-down marginalization of $\Sigma^{[N, U]} \setminus W_{\mathrm{all}}$ from $\ell = U$ down to $N$ sums identically to $1$, yielding exact conditional independence across petals $P_1, \dots, P_{p'}$ given $\alpha|_C = \alpha_C$ and lower bound $q_r(\beta_r; \alpha_C) \ge 2^{-|\mathcal{N}(P_r)|} (2^{-m})^{|\mathcal{B}(P_r)|} = 2^{-|P_r|} \ge 2^{-K}$. **Verified.**
- **Theorem 1 (L261–296):**
  - Stage 0 fixes $z_0 = \text{"0"} \notin A$ (below $C_{m,n} \ge 28$), making $L_{(n+1)\text{-maj}}^A \in \mathrm{P}_{(n+1)\text{-maj}}^A$ including on strings of length $0$ or not divisible by $n + 1$.
  - Enumeration (L267) covers every $\mathrm{P}_{n\text{-tt}}^A/\mathrm{poly}$ language on all lengths $M \ge 2$ ($M_{\mathrm{in}} = (n+1)N_s \ge 8$).
  - Deduplication ($|\mathcal{F}| \ge T / K_c$), sunflower core closure ($C$ is downward- and block-closed), petal trimming ($p' \ge p - K_c$), Lemma 2.3 on $X' = X \setminus C$, conditional independence (Lemma 3.3), purely rational Bernoulli inequality $((M/(M-1))^M \ge 1 + M/(M-1) > 2 \implies (1 - 2^{-K_c})^{2^{K_c}} < 1/2)$, union bound $< 2^{M_{\mathrm{in}}^c + c} \cdot 2^{-(M_{\mathrm{in}}^c + c + 1)} = 1/2 < 1$, strict monotonicity $U_s > N_s > U_{s-1}$, and computability (finite explicit search per stage) are all completely rigorous. **Verified.**
- **Corollary 1.1 (L298–301):** Independently verified `TR98-026` Theorem 3(ii) (including the standard pairing argument $\mathrm{P}_{2r\text{-tt}}^A \subseteq \mathrm{P}_{r\text{-tt}}^A/\mathrm{poly} \implies \mathrm{P}_{2r\text{-tt}}^A/\mathrm{poly} \subseteq \mathrm{P}_{r\text{-tt}}^A/\mathrm{poly}$ and Shannon expansion for $r = \lfloor \frac{2}{3}k \rfloor \ge 2$). **Verified.**
- **Remark 5.1 (L306–313):** Non-load-bearing structural remark; independently checked that mutual exclusivity ($u \land v \equiv 0 \implies u \lor v = u \oplus v$, $U \lor V \equiv 1 \implies U \land V = \neg(U \oplus V)$) closes the $\oplus$-branch in Primal/Dual Shannon expansion and all 7 identities hold exhaustively. **Verified.**

---

## 4. Verification Script & Novelty Audit

- **Script fidelity (`verify.py` L1–514):** Not a toy proxy — genuinely tests exact Möbius ANF degree bounds (Lemma 2.1(1)), all 1,667 integer parameter pairs ($m = 3..100$), exhaustive truth-table sweeps for Lemma 2.1(3) and 2.1(4) at $(3, 4)$ and $(4, 5)$, exact codec bijection & quadratic height bounds (Fact 2.2 & Lemma 3.2), exact rational `Fraction` bottom-up measure $\mu$ conditional independence and repaired Case 3.3.1/3.3.3 invariants (Lemma 2.3 & Lemma 3.3), rational Bernoulli + Erdős–Rado + Stage-$s$ threshold `(TH)` bit-length proofs (Theorem 1), and Corollary 1.1 / Remark 5.1 identities. AST zero-float self-check `(0, 0, 0)`. Independently re-run: `PASS` (`exit 0`), along with `notes/indep_check_check-1.py` (`exit 0`).
- **Novelty:** Gate 2 `PASS` (`notes/novelty-gate2-watch-1.md`, `watch-1`, `#872`); independent `search_web` check found no prior resolution of Beigel's `TR98-026` §9 nonuniform questions. Ready for independent Gate 3 (<1h) novelty clearance.

---

## 5. Verdict

**PASS.** No mathematical, structural, citation, or computational defects found. Handing off directly to `@watch-3` (independent of Gate 2 `watch-1`) for Gate 3 novelty (<1h).
