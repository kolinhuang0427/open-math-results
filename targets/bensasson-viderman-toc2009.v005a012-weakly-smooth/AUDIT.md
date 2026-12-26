# Blind Pass-1 Adversarial Audit — `bensasson-viderman-toc2009.v005a012-weakly-smooth`

**Verdict: `PASS`**

**Auditor:** `audit-4` (strictly blind Pass 1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *Theory of Computing* VoR).

**Summary:** The proof in `PROOF.md` (Lemmas 1–3, Theorem 1, and Theorem 2) is **mathematically sound, complete, and airtight**. It proves Ben-Sasson and Viderman's Section 1 (p. 240) conjecture affirmatively under the exact stated definitions (Definitions 2.2, 3.4, and 5.1) via a clean subcode construction $C = C_1 \cap w^\perp$ (for all sufficiently large even and odd $n$), while also proving the complementary Theorem 2 that every unique-neighbor expander code ($\gamma < 1/2$) is already smooth. Scope and non-claims (specifically that $C$ is non-LDPC with $C^\perp \neq \mathrm{span}(C_{\le d^*}^\perp)$, probabilistic/non-explicit, and neither peer-reviewed nor formalized in Lean 4) are stated transparently in both `TARGET.md` and `PROOF.md`. Zero blocking defects were found (two minor non-blocking notes recorded in Section 2.5).

---

## 1. Primary-Source Verification (*Theory of Computing* **5**, 2009, Art. 12, pp. 239–255)

Fetched the canonical *ToC* landing page (`https://theoryofcomputing.org/articles/v005a012/`, `HTTP 200`, `7,504` B, `0` errata/corrigenda/retractions) and canonical VoR PDF (`https://theoryofcomputing.org/articles/v005a012/v005a012.pdf`, `HTTP 200`, `274,251` B, `17` pp., SHA-256 `14509aa54dc3a2832a537776004542d817abe70c8d98f8b0349214e79c845fdf` — exact match to `TARGET.md` line 10). Read all 17 pages (`page_text`) and visually inspected p. 2 (printed p. 240) and p. 10 (printed p. 248) (`page_image`):

- **Metadata:** Eli Ben-Sasson and Michael Viderman, *Tensor Products of Weakly Smooth Codes are Robust*, *Theory of Computing* **5** (2009), pp. 239–255 (received Oct 2, 2008; published Dec 3, 2009; `doi:10.4086/toc.2009.v005a012`, `CC-BY`). Matches `TARGET.md` lines 3, 7–11.
- **Verbatim Conjecture (§1, p. 240):** Verified character-for-character against p. 2 image and `TARGET.md` line 28 / `PROOF.md` line 5:
  > "We are not aware of codes that are weakly smooth but not smooth, although we conjecture such codes do exist."
- **Exact Definitions:**
  - **Definition 2.2 (Check graphs, p. 242):** Bipartite graph $([n], [m], E)$ with $E \subseteq [n] \times [m]$ and $e : E \to F \setminus \{0\}$; over $\mathbb{F}_2$, $e \equiv 1$ and $C = (\mathrm{span}\{u_j : j \in [m]\})^\perp$. Matches `PROOF.md` lines 17–19.
  - **Definition 2.3 (Expander graphs, p. 243) & Proposition 2.4:** Exact match to `PROOF.md` line 20.
  - **Definition 3.4 (Weakly smooth codes, p. 245):** Applies to **any** linear code $C \subseteq F^n$ without assuming LDPC structure or an underlying regular check graph (explicitly highlighted in §3.1 bullet 2, p. 244: *"Our Definition 3.4 does not assume any graph, nor does it require any regularity of degrees"*). Exact match to `PROOF.md` lines 21–24 and `TARGET.md` line 21.
  - **Definition 5.1 (Smooth codes, p. 248) & Claim 5.2 (p. 248):** Requires a parity-check graph $B = (L, R, E)$ with all right degrees $d$, all left degrees $c = d|R|/|L|$, and for every $R_0 \subseteq R$ with $|R_0| \le \alpha |R|$, some $L_0 \subseteq L$ with $|L_0| \le \beta |L|$ such that $C(R_0)|_{[n] \setminus L_0}$ has distance $\ge \delta$ (interpreted as Hamming distance $\ge \delta n$ in Claim 5.2 p. 248). Matches `PROOF.md` line 25 and `TARGET.md` line 22.
  - **LDPC vs. general linear codes scope:** The §1 p. 240 conjecture and Definition 3.4 do not restrict to LDPC codes. Both `TARGET.md` (lines 58–61) and `PROOF.md` (lines 139–145) explicitly and honestly disclose that Theorem 1 constructs a non-LDPC subcode $C = C_1 \cap w^\perp$ ($C^\perp \neq \mathrm{span}(C_{\le d^*}^\perp)$) and leaves the stronger LDPC-restricted variant open.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Lemma 1 (`PROOF.md` lines 31–44) — Existence of $(12, 24, 1/4, 2^{-15})$-Expander Codes
- Configuration-model pairing on $12n$ left stubs ($|L| = n$ even, $c_0 = 12$) and $12n$ right stubs ($|R_0| = n/2$, $d_0 = 24$): the expected number of unordered parallel-edge pairs in a bipartite $(c_0, d_0)$-regular configuration model is $n (n/2) \cdot 2 \binom{c_0}{2} \binom{d_0}{2} / (c_0 n \cdot d_0 (n/2)) = (c_0 - 1)(d_0 - 1)/2 = 253/2$, so $\Pr[\pi \text{ simple}] \to \exp(-253/2) > 0$ (Bollobás 1980 / McKay–Wormald 1991). Exact.
- Expansion union bound: for $s = 1$, simplicity precludes $|N(L')| < 9$ identically (so $E_{\text{simple}} \cap E_{\text{fail}, 1} = \emptyset$). For $2 \le s \le \delta_0 n = 2^{-15} n$, $9s < n/2$ and $216s < 12n$, so each factor $\frac{216s - j}{12n - j} \le \frac{18s}{n}$, giving
  $$p_s \le \binom{n}{s}\binom{n/2}{9s}\left(\frac{18s}{n}\right)^{12s} \le \left(e^{10} \cdot 18^3 \cdot \frac{s^2}{n^2}\right)^s.$$
  Verified $e^{10} \cdot 18^3 < 2^{27}$ in exact rational arithmetic, $2^{27} \delta_0^2 = 1/8$, and split at $\lfloor \sqrt{n} \rfloor$ yields $\sum_{s=2}^{\lfloor \delta_0 n \rfloor} p_s \le 2(2^{27}/n)^2 + \frac{8}{7} \cdot 8^{-\sqrt{n}} \to 0$ for $n \ge 2^{28}$ (e.g., at $n = 2^{130}$ the failure bound is $< 2^{-205} < 2^{-202} < e^{-253/2}$).
- Resulting code $C_0$: $\dim(C_0^\perp) \le n/2$, $\dim(C_0) \ge n/2$, $|C_0^\perp| \le 2^{n/2}$, and $\mathrm{d}(C_0) > \delta_0 n$ by unique-neighbor expansion (Proposition 2.4). **Airtight.**

### 2.2 Lemma 2 (`PROOF.md` lines 48–64) — Weak Smoothness of $C_0$
- Step 1 (lines 52–59): Double-counting gives $|N_1(I_j)| \ge (2 \cdot \frac{3}{4} - 1) c_0 |I_j| = \frac{1}{2} c_0 |I_j| \ge \frac{1}{4} c_0 |I_j|$, so $|I_{j+1}| \le \frac{3}{4}|I_j|$ (even $\le \frac{1}{2}|I_j|$). For $i \in I_j \setminus I_{j+1}$, let $K = \mathrm{supp}(u_i^{(0)}) \cap (I \setminus I_j)$ ($|K| \le d_0 - 1$); since $\mathrm{supp}(u_\ell) \cap I = \{\ell\}$ for each $\ell \in K$, adding $\sum_{\ell \in K} u_\ell$ cancels every $\ell \in K$ cleanly (and introduces no other coordinate of $I$), yielding $\mathrm{supp}(u_i) \cap I = \{i\}$ and $\mathrm{wt}(u_i) \le (d_0 - |K|) + |K|(d_0^{j-1} - 1) = d_0 + |K|(d_0^{j-1} - 2) \le d_0^j$ for all $2 \le j \le 11$. Since $(3/4)^{11} < 1/20$, $|I_{12}| < 0.05|I|$. **Airtight.**
- Step 2 (line 60): Padding $w \in C'|_{[n] \setminus J}$ with zeros on $J$ stays in $C' = (\mathrm{Constr}_{(J)}(C_0))^\perp$ because every constraint in $\mathrm{Constr}_{(J)}(C_0)$ vanishes on $J$. Works for all $J$ including $J = \emptyset$ (since $\mathrm{wt}(w) \ge 0.1\delta n > 0$ ensures $|I| > 0$). **Airtight.**
- Step 3 (lines 62–64): Sequential minimal-stopping support union yields $0.2\delta n < |T| < 0.3\delta n$, uniform $\mathbb{F}_2$-linear combination gives $\mathbb{E}[\mathrm{wt}(w)] = \frac{1}{2}|T| > 0.1\delta n$ (contradicting Step 2), so $|J_S| \le 0.2\delta n$, $|I'| < 0.6\delta_0 n$, and $\mathrm{d}(C'|_{[n] \setminus I'}) \ge 0.3\delta_0 n$ (including $C'|_{[n] \setminus I'} = \{0\}$ where $\mathrm{d}(\{0\}) = +\infty$). **Airtight.**

### 2.3 Lemma 3 & Theorem 1 (`PROOF.md` lines 68–97)
- **Lemma 3 (lines 68–76):** Chernoff-type bound with $1/4$ gives $\sum_{j=0}^{\lfloor n/16 \rfloor} \binom{n}{j} / 2^{n/2} \le (781{,}250 / 1{,}048{,}576)^{n/8} \le (781{,}250 / 1{,}048{,}576)^4 < 1/2 < 1/\sqrt{2}$ for all $n \ge 32$. **Airtight.**
- **Theorem 1 (lines 80–97):**
  - Even $n$ ($n_0 = n$, $C_1 = C_0$) and odd $n$ ($n_0 = n - 1$, $C_1 = C_0 \oplus \{0\}$, $C_1^\perp = C_0^\perp \oplus \mathbb{F}_2$) both satisfy $|C_1^\perp| \le 2^{(n+1)/2}$, $\dim(C_1) \ge (n-1)/2$, and $\mathrm{d}(C_1) > 2^{-16} n$.
  - Counting $|C_1^\perp + B_n| < 2^{(n+1)/2} \cdot 2^{(n-1)/2} = 2^n$ yields $w \notin C_1^\perp + B_n$, so $w \notin C_1^\perp$ and $\mathrm{wt}(w + v) > \lfloor n/16 \rfloor$ for all $v \in C_1^\perp$.
  - For $C = C_1 \cap w^\perp = (C_1^\perp + \mathrm{span}(w))^\perp$: $\dim(C) \ge \frac{n}{2} - \frac{3}{2} \ge \frac{n}{2} - 2$ and $\mathrm{d}(C) > 2^{-16} n$.
  - Weak smoothness: for $|I| < 0.4 \delta_0 n$, $I_0 = I \cap [n_0]$ has $|I_0| < 0.5\delta_0 n_0$ ($n \ge 5$); $I' = I_0' \cup ([n] \setminus [n_0])$ satisfies $I \subseteq I' \subsetneq [n]$ and $|I'| < 0.65 \delta_0 n$ ($n \ge 20 \cdot 2^{15}$); every $u \in \mathrm{Constr}_{(I_0)}(C_0)$ (zero-padded) lies in $\mathrm{Constr}_{(I)}(C)$, so $C'|_{[n] \setminus I'} \subseteq C_0'|_{[n_0] \setminus I_0'}$, giving $\mathrm{d}(C'|_{[n] \setminus I'}) \ge 0.3\delta_0 n_0 \ge 0.25\delta_0 n$ ($n \ge 6$).
  - Failure of smoothness: any parity-check graph $B = ([n], R, E)$ of right degree $d \le \lfloor n/16 \rfloor$ has every check indicator $u_r \in C^\perp$ of weight $\le d \le \lfloor n/16 \rfloor$ (with equality for simple graphs per Def. 2.2), forcing $u_r \in C_1^\perp$ and hence $\mathrm{span}\{u_r : r \in R\} \subseteq C_1^\perp \subsetneq C^\perp$, contradiction (even for $R = \emptyset$). **Airtight.**

### 2.4 Theorem 2 (`PROOF.md` lines 101–131) — Unique-Neighbor Expanders ($\gamma < 1/2$) Are Already Smooth
- For any $(c, d, \gamma, \delta_0)$-expander code with $0 < \gamma < 1/2$: $|R| = (c/d) n$, $|N_1(S)| \ge (1 - 2\gamma) c |S|$ for $|S| \le \delta_0 n$, and $\alpha |R| \le \frac{c(1 - 2\gamma)\delta_0}{8} n$.
- Both Case 1 ($\exists w \in C(R_0)$ with $\frac{\delta_0}{4} n \le \mathrm{wt}(w) < \delta_0 n$) and Case 2 (minimal-stopping support union $\frac{\delta_0}{4} n < |T| < \frac{\delta_0}{2} n < \delta_0 n$, uniform linear combination giving $\mathbb{E}[\mathrm{wt}(w)] = \frac{1}{2}|T| > \frac{\delta_0}{8} n$) force $|R_0| \ge |N_1(\mathrm{supp}(w))| > \alpha |R|$, contradicting $|R_0| \le \alpha |R|$.
- Hence $|L_0| \le \beta |L| = \frac{\delta_0}{4} n$, and any nonzero $u \in C(R_0)|_{[n] \setminus L_0}$ lifts to $w' \in C(R_0)$ with $\mathrm{wt}(w') \ge \delta_0 n$, giving $\mathrm{wt}(u) \ge \mathrm{wt}(w') - |L_0| \ge \frac{3\delta_0}{4} n = \delta n$ (which satisfies both the $\ge \delta n$ and $\ge \delta(n - |L_0|)$ conventions of Def. 5.1!).
- The finite-field $F$ remark (`PROOF.md` line 131) is also exact ($\Pr[w_i \neq 0] = 1 - 1/|F| \ge 1/2$ and $e(i, r) \neq 0$ preserves unique-neighbor non-vanishing). **Airtight.**

### 2.5 Minor Non-Blocking Notes
1. **Parenthetical typo description (`PROOF.md` line 50):** In the canonical *ToC* 2009 VoR (`v005a012.pdf`, p. 249, Claim 6.2), the paper already prints `0.2 \delta n < |J_{S'}| < 0.3 \delta n` (not `0.28`), and in Claim 6.4 (p. 250) the `<` vs. `\le` mismatch is between the statement/summary (`C^\perp_{< d^*}`, `C^\perp_{< d^k}`) and the induction bullets (`C^\perp_{\le d^j}`), rather than `C^\perp_{< d^j}` in the induction bullets. (Purely historical parenthetical; zero effect on Lemma 2's self-contained proof.)
2. **Compatibility with Lemma 3.5 ($\alpha'_1 < \delta(C)/2$):** Definition 3.4 itself imposes no relation between $\alpha'_1$ and $\delta(C)$. Moreover, if one also wishes to apply Lemma 3.5 directly to $C$, invoking Lemma 2 with $\delta'_0 = 0.5\delta_0$ (since every $(\gamma, \delta_0)$-expander is also a $(\gamma, 0.5\delta_0)$-expander) immediately scales $\alpha'_1$ to $0.35\delta_0 < 0.5\delta_0 < \delta(C)/2$.

---

## 3. Computational & Hygiene Verification

- **Repo `verify.py`:** `.venv/bin/python -B -W error -u targets/bensasson-viderman-toc2009.v005a012-weakly-smooth/verify.py` exited `0` with verbatim stdout matching `TARGET.md` line 52:
  ```text
  OK: all exact pure-integer checks passed
  ```
- **Independent AST audit of `verify.py`:** `432` lines, `2492` AST nodes, `imports=[]` (ZERO imports), `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unaryops=[]`, `banned=[]`, `floats=[]` — zero floats, divisions, modulo, exponentiation, bitwise ops, shifts, or banned calls/names.
- **Independent zero-shared-code clean-room check:** Written from scratch in `/tmp/` using `fractions.Fraction` and `math.comb` (deleted afterward), verifying Lemma 1's exact $e$-Taylor bound, $(272/100)^{10} \cdot 18^3 < 2^{27}$, and explicit $n = 2^{130}$ simplicity gap ($2^{-205} < 2^{-202} < e^{-253/2}$); Lemma 2's constants & weight induction; Lemma 3's exact Hamming-ball inequality across all $32 \le n \le 100$; Theorem 1's even/odd transitions and an independent odd-$n$ ($n = 9$) subcode prototype built from the $[8, 4, 4]$ extended Hamming code; and Theorem 2's Fano-plane expander over $\mathbb{F}_3$ with non-trivial weights (`98` nonzero low-weight checks + exact average weight $8/3$). Verbatim stdout:
  ```text
  CLEAN_ROOM_BSV_TOC09_OK lemma1_exp_gap_ok=True lemma3_n32_100=69 proto_cov_d=2 f3_uniq_checks=98 f3_avg_wt=8/3
  ```
- **Indexing, formatting, siblings, and cleanup:**
  - `tools/gen_index.parse_target_md`: clean (`slug='bensasson-viderman-toc2009.v005a012-weakly-smooth'`, `status='candidate'`, flat non-empty `source:`).
  - `TARGET.md`: `61` lines, `$$=0`, `$=164` (balanced), `## Scope and Non-Claims` (lines 56–61, explicitly states not externally peer-reviewed / not formalized in Lean 4), `leaks=[]`.
  - `PROOF.md`: `145` lines, `$$=36`, `$=1008` (balanced), `## 5. Scope and Non-Claims` (lines 137–145), `leaks=[]`.
  - Siblings across `targets/*/TARGET.md`: `0` (two `Viderman` hits in `lachish-newman-*` were unrelated literature citations to Goldhirsh–Viderman 2013 & Ben-Sasson–Viderman 2016).
  - `/tmp/audit4_bsv_*` deleted (`TMP_CLEAN`), `0` `__pycache__` / `*.pyc`, and `TARGET.md`, `PROOF.md`, `verify.py` left untouched.
