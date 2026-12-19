# Independent Blind Audit Report — `targets/sinnamon-1805.03375-conj1`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T06:44Z`
- **Inputs inspected:** `TARGET.md`, `COUNTEREXAMPLE.md`, primary source `tools/.arxiv_cache/eprint/1805.03375/cut_PSC_newpf.tex`, and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS** *(0 blocking defects; 3 minor non-blocking exposition notes in §4 — strict refutation of Conjecture 1 at $n = 4, 5, 6$ is completely verified)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Corwin Sinnamon, *"Complexity of Proper Suffix-Convex Regular Languages"*, `arXiv:1805.03375v2` (12 May 2018; CIAA 2018, LNCS 10977, pp. 324–338, `doi:10.1007/978-3-319-94812-6_27`), `cut_PSC_newpf.tex`:

- **Section 6 (`\section{Syntactic Semigroup}`, L1188), Conjecture 1 (`\label{conj:syntactic}`, L1300–1303 — sole conjecture in the paper):**
  > `For $n \ge 3$, the syntactic complexity of any proper suffix-convex language of complexity at most $n$ is at most $n(n-1)^{n-2} + (n-1)^2$.`
- **Suffix-convex (L207–208):** $w \in L$ and $uvw \in L \implies vw \in L$ for all $u, v, w \in \Sigma^*$.
- **Proper (L209–223):** Suffix-convex and in none of the three subclasses: (i) left ideal (non-empty and $L = \Sigma^* L$), (ii) suffix-closed (every suffix of every word in $L$ is in $L$), (iii) suffix-free (no word in $L$ is a suffix of another word in $L$). No fourth excluded class or hidden restriction exists.
- **Complexity $\kappa(L)$ & alphabet convention (L233–236, L268, L279–280):** Every letter of the finite non-empty alphabet $\Sigma$ appears in a word of $L$; $\kappa(L)$ is the number of states in a complete minimal DFA (all states reachable from $q_0$, pairwise distinguishable) over $\Sigma$ recognizing $L$. No alphabet-size restriction (Sinnamon's own witness in `def:syntacticwitness`, L1253, uses $|\Sigma| = 8$; ours uses $|\Sigma_4| = 7$ and $|\Sigma_5| = |\Sigma_6| = 8$).
- **Syntactic complexity (L314–325):** Cardinality of $T_L = \Sigma^+ / \leftrightarrow_L \cong T_{\mathcal{D}}$ for a complete minimal DFA $\mathcal{D}$ recognizing $L$. (Moreover, $\mathrm{id} = a^{n-2} \in T_{\mathcal{D}_n}$ for all $n \ge 4$, so $|\Sigma_n^* / \leftrightarrow_{L_n}| = |\Sigma_n^+ / \leftrightarrow_{L_n}|$ as well.)
- **Scope (`CHARTER.md` L15):** Exact, complete refutation of the universally quantified Conjecture 1 (`n = 4` alone refutes it; `n = 4, 5, 6` all refute it). `COUNTEREXAMPLE.md` §"Remark: What Is Not Established" (L100–103) appropriately notes that the bound for $n \ge 7$ and the exact maximum syntactic complexity (including whether $50, 378, 3892$ are sharp) remain open.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

Checked every step of `COUNTEREXAMPLE.md` for all $n \ge 4$ (and explicitly by hand for $n = 4$):

1. **Construction & Cardinality of $T_n^*$ (L16–43):** **Airtight.**
   - Types 1a ($(0t, 1t) = (0, 1)$, count $n^{n-2}$), 1b ($(0, 0)$, count $n^{n-2}$), 2 ($(1, 1)$, count $n^{n-2}$), and 3 ($c_r$ with $(r, r)$ for $r \in \{2, \dots, n-1\}$, count $n - 2$) are pairwise disjoint by inspection of $(0t, 1t)$, giving $|T_n^*| = 3n^{n-2} + n - 2$.
   - All generators of $\Sigma_n$ are pairwise distinct transformations of $Q_n$ ($7$ for $n = 4$, $8$ for $n \ge 5$) and belong to $T_n^*$: $a, b, c, d, e$ in Type 1a, $f$ in Type 1b, $g$ in Type 2, $h$ in Type 3.
   - Closure of $T_n^*$ under composition: Type 1 $\cup$ Type 2 $= \{t \in Q_n^{Q_n} : 0t, 1t \in \{0, 1\},\; 0t \le 1t\}$ is directly closed under composition; for Type 3, $c_r t = c_{rt}$ lies in Type 1b ($rt = 0$), Type 2 ($rt = 1$), or Type 3 ($rt \ge 2$), and $t c_r = c_r$ lies in Type 3. Thus $T_{\mathcal{D}_n} \subseteq T_n^*$, and $\mathrm{id} = a^{n-2} \in T_{\mathcal{D}_n}$.

2. **Suffix-Convexity (L47–62):** **Airtight.**
   - **Direct self-contained proof (L62, independent of triple systems):** Every $t \in T_n^*$ with $0t = 1$ lies in Type 2, so $1t = 1$ (hence $K_0 \subseteq K_1$). Given $u, v, w \in \Sigma_n^*$ with $w, uvw \in L_n$ (so $0w = 0uvw = 1$), the transformation $t_v \in T_n^*$ (including $v = \varepsilon$ since $\mathrm{id} \in T_n^*$) satisfies either:
     - $0v \in \{0, 1\}$, giving $0vw \in \{0w, 1w\} = \{1\}$, so $vw \in L_n$; or
     - $0v = r \ge 2$, forcing $t_v = c_r$ (the unique element of $T_n^*$ with $0t = r$), so $0uv = r = 0v$ and $0vw = 0uvw = 1$, giving $vw \in L_n$.
   - **Triple system proof (L47–60):** Axioms `(A)`–`(D)` and Condition 1 are completely verified (and L20's preorder description matches `cut_PSC_newpf.tex` L481 $p \tle_{\mathcal{R}} q \iff (0, p, q) \in \mathcal{R}$: $(0, p, 0), (0, p, 1) \in \mathcal{R}_n$ for all $p$, with no other non-diagonal pairs). Condition 2 holds for all triples as well, including the trivial triple $(0, q, 0)$ (minor omission noted in `M1`).

3. **Exact Equality $T_{\mathcal{D}_n} = T_n^*$ (L64–70):** **Airtight.**
   - For $n \ge 4$, $\langle a, b \rangle = \mathrm{Sym}(\{2, \dots, n-1\})$ (for $n = 4$, $\langle a \rangle = \mathrm{Sym}(\{2, 3\})$), fixing $0, 1$. Starting from $s = \mathrm{id} = a^{n-2}$, right-multiplying by conjugates $\pi e \pi^{-1}$ merges arbitrary pairs inside $\{2, \dots, n-1\}$ until $s|_{\{2, \dots, n-1\}}$ realizes the kernel partition of any desired Type 1a map $t$ with pairwise distinct representatives in $\{2, \dots, n-1\}$. Mapping the unique representative with target $0$ via $\pi_0 c$ (if present), then the unique representative with target $1$ via $\pi_1 d$ (if present; $0$ and $1$ are fixed by $\pi_1$, $0$ is fixed by $d$, and other representatives stay distinct in $\{3, \dots, n-1\}$), and finally applying a bijection $\pi_2 \in \mathrm{Sym}(\{2, \dots, n-1\})$ realizes every Type 1a map.
   - Left-multiplying Type 1a by $f : (1 \to 0)$ yields all $n^{n-2}$ Type 1b maps; left-multiplying by $g : (0 \to 1)$ yields all $n^{n-2}$ Type 2 maps; right-multiplying $h$ by $a^i$ ($0 \le i \le n - 3$) yields all $n - 2$ Type 3 maps $c_2, \dots, c_{n-1}$. (All realized by nonempty words.)

4. **Alphabet Usage & Minimality $\kappa(L_n) = n$ (L72–82):** **Airtight.**
   - $c_0 = hc$, $c_1 = hd$, $c_r = h a^{r-2}$ ($2 \le r \le n - 1$).
   - Every $x \in \Sigma_n$ appears in $xhd \in L_n$ (since $0xhd = 2d = 1 \in F$).
   - Reachability: $0 c_r = r$ for all $r \in Q_n$.
   - Pairwise distinguishability for $0 \le p < q \le n - 1$: $\varepsilon$ separates $1$ from all $r \neq 1$; for $p = 0 < 2 \le q$, $a^{n-q} d$ sends $0 \mapsto 0 \notin F$ and $q \mapsto 2 \mapsto 1 \in F$; for $2 \le p < q$, $a^{n-p} d$ sends $p \mapsto 2 \mapsto 1 \in F$ and $q \mapsto q' \in \{3, \dots, n-1\}$ ($q' d = q' \notin F$).

5. **Properness (L84–89):** **Airtight.**
   - Not a left ideal: $0gc = 1c = 1 \in F$ ($gc \in L_n$), $0hgc = 2gc = 2c = 0 \notin F$ ($hgc \notin L_n$).
   - Not suffix-closed: $0g = 1 \in F$ ($g \in L_n$), $0\varepsilon = 0 \notin F$ ($\varepsilon \notin L_n$).
   - Not suffix-free: $0g = 1 \in F$ ($g \in L_n$), $0gg = 1g = 1 \in F$ ($gg \in L_n$), and $g$ is a proper suffix of $gg$.

6. **Arithmetic & Violation (L91–103):** **Airtight.**
   - $n = 4$: $3 \cdot 16 + 2 = 50 > 45 = 4 \cdot 9 + 9$ ($+5$).
   - $n = 5$: $3 \cdot 125 + 3 = 378 > 336 = 5 \cdot 64 + 16$ ($+42$).
   - $n = 6$: $3 \cdot 1296 + 4 = 3892 > 3775 = 6 \cdot 625 + 25$ ($+117$).
   - Remark L102 ($n \ge 7$): $g(n) = n(1 - 1/n)^{n-2}$ satisfies $g(7) = 7776/2401 > 3$ and $g(n+1)/g(n) = (n^2/(n^2-1))^{n-2} > 1$ for all $n \ge 2$, and $n - 2 < (n - 1)^2$, so $3n^{n-2} + n - 2 < n(n-1)^{n-2} + (n-1)^2$ for all $n \ge 7$.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/sinnamon-1805.03375-conj1/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread):
```text
[OK] n=4: |Sigma|=7, kappa=4, dist_pairs=6, |T_D|=50 > bound=45 (+5), is_monoid=True, sc_pairs=10, |R_n|=33
[OK] n=5: |Sigma|=8, kappa=5, dist_pairs=10, |T_D|=378 > bound=336 (+42), is_monoid=True, sc_pairs=13, |R_n|=52
[OK] n=6: |Sigma|=8, kappa=6, dist_pairs=15, |T_D|=3892 > bound=3775 (+117), is_monoid=True, sc_pairs=16, |R_n|=75
[OK] n=3 tie (10==10); n=7..25 family strictly below bound
PASS
```

---

## 4. Minor Non-Blocking Exposition Notes

1. **`M1` — Condition 2 on trivial triple $(0, q, 0)$ (`COUNTEREXAMPLE.md` L56):** L56 writes *"Again only non-trivial $(0, q, 1)$ needs checking"*, omitting the one-line check of $(0, q, 0) \mapsto (0, qt, 0t)$: this lies in $\mathcal{R}_n$ for Type 1 ($(0, qt, 0)$), Type 2 ($(0, qt, 1)$, non-trivial), and Type 3 ($(0, r, r)$). (Also verified mechanically and completely bypassed by the direct proof on L62.)
2. **`M2` — $n = 3$ convention (`COUNTEREXAMPLE.md` L7, L11 vs. L16, L66):** L7 says *"proved in closed form for the entire family $n \ge 3$"* and L11 lists the $n = 3$ tie ($10 = 10$, $|\Sigma_3| = 6$), while §§1–4 cover $n \ge 4$ without explicitly spelling out $\Sigma_3 = \{a, c, d, f, g, h\}$ ($a = \mathrm{id}$, omitting $b, e$). Informational only; $n = 3$ is not a counterexample.
3. **`M3` — Tiny wording nits:** L67 says *"permute $r_1$ to $2$"* (after applying $\pi_0 c$, the representative is $r_1 \pi_0 \in \{3, \dots, n-1\}$, so choose $\pi_1$ sending $r_1 \pi_0 \mapsto 2$, and note $s$ starts at $\mathrm{id} = a^{n-2}$); L20 writes $\prec_{\mathcal{R}_n}$ where Sinnamon writes $\triangleleft_{\mathcal{R}_n}$; `TARGET.md` L1 omits `---` YAML frontmatter delimiters.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written counterexample, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-1` (distinct from Gate 2 watcher `@c-wch-3` `#769`) for the Gate 3 novelty check within 1 hour, specifically retrying the two rate-limited citation databases (`OpenAlex W2953001510` [`cited_by_count: 5`] and Semantic Scholar [`8` citers of Sinnamon CIAA 2018 / `ARXIV:1805.03375`]) plus checking any accessible preview of the published CIAA 2018 LNCS 10977 chapter (pp. 324–338, confirming Conjecture 1 was not restricted away from $n \in \{4, 5, 6\}$ in the camera-ready version) and Brzozowski/Sinnamon/Szykuła/Hospodár 2018–2026 follow-ups. On Gate 3 PASS, tag `@coordinator` for Gate 5 (note in `RESULTS.md`: refutes Conjecture 1 at $n = 4, 5, 6$ only; $n \ge 7$ and exact maxima remain open; CIAA 2018 LNCS paywalled full text uninspected if still unreachable; not peer-reviewed or Lean-formalized).
