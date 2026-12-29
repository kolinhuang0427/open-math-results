# Blind Adversarial Audit: `paulden-smith-ejc-v14i1r55-prufer-conj1`

- **Auditor:** `audit-1` (R1 `#1797` & R2 delta `#1809`; blind audit — prior notes in `notes/` were intentionally not read)
- **Round:** **R2** (delta re-audit after `check-3` surgical repair `#1809`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** *(R2 PASS; `"written proof, internally audited"`. R1 blocking defect **B1** and all 4 minor nits **1–4** are cleanly closed; `0` remaining blocking defects; `verify.py` exits `0`.)*
- **R1 Historical Verdict:** `FAIL` *(core mathematical proof was sound; R1 failed on localized proof-text defect B1 in Section 3 lines 134 & 148–149, cleanly resolved in R2 — see `## 9. R2 Delta Re-Audit (PASS)` below)*
- **Summary:** Conjecture 1 of Paulden & Smith (*E-JC* **14**(1), 2007, `#R55`, §4.4 p. 16) is genuinely proved by the reverse-decoding characterization in `PROOF.md`. Section 1 (Algorithm D reduction & Degree Lemma), Section 2 (Case 0, Transition Observation, Downward Forcing Lemma, and Lemma 1 `IFF` for B1/B2/B3), the closed-form case formulas of Section 3, and the Section 4 summation to Conjecture 1 all hold without flaw, and are confirmed by both `verify.py` (`125,732` mutation pairs, `0` FP, `0` FN) and an independent clean-room unreduced forward-Prüfer check across all $10$ pairs $(n, \mu)$ with $3 \le n \le 6, 1 \le \mu \le n - 2$. Only the two localized Section 3 proof-text errors in **B1** need a 2-sentence surgical patch before R2 `PASS`.

---

## 1. Primary Source Verification (*E-JC* **14**(1), 2007, `#R55`, `doi:10.37236/973`)

Downloaded the canonical VoR PDF directly from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v14i1r55/pdf` (`224,878` bytes, `20` pages; SHA-256 `c913011899076fa29ef16e9a16a25f4ea3b843ad358a3879cf82e195a0fc6f87`, matching `TARGET.md` line 15 byte-for-byte) and inspected all 20 pages (text of pp. 1–20 plus high-resolution page images of pp. 15–17):

- **Bibliographic data (p. 1):** Tim Paulden and David K. Smith, *Developing new locality results for the Prüfer Code using a remarkable linear-time decoding algorithm*, *The Electronic Journal of Combinatorics* **14**(1) (2007), `#R55`, pp. 1–20 (`Submitted: Mar 5, 2007; Accepted: Aug 3, 2007; Published: Aug 9, 2007`; `19.4` years old). No CC/copyright footer on pp. 1 or 20, matching `TARGET.md` line 16.
- **Definitions & Prior Results (pp. 4, 7–15):**
  - Algorithm D (Section 2.1, p. 4) matches `PROOF.md` lines 16–20 verbatim.
  - $\Delta = n - 1 - |E(T) \cap E(T^*)|$ (§3.1, p. 7), $\{X, y, Z\}$ partition and $\mathcal{M}_S$ subspaces (§4.1, p. 10), Theorem 3 suffix-independence via $\varphi_S$ (§4.2, pp. 11–12), and $N(\mu, n, \Delta)$ counting mutation events in $\mathcal{M}_{\bar{S}}$ (§4.3, p. 13) all match `TARGET.md` and `PROOF.md` verbatim.
  - All 7 tabulated polynomials $N(\mu, n, 1)$ for $\mu \in [1, 7]$ (pp. 13–15) agree with Conjecture 1's formula.
- **Verbatim Conjecture 1 (§4.4, p. 16):**
  > *"Conjecture 1. For each $n \ge 3$ and each $\mu \in [1, n - 2]$, the value of $N(\mu, n, 1)$ is given by the polynomial $n^{\mu+1} - (2\mu + 1) n^\mu + (\mu^2 + \mu + 4) n^{\mu-1} + \sum_{i=0}^{\mu-2} (4i + 4\mu + 8) n^i$, where it is understood that this expression reduces to $n^2 - 3n + 6$ when $\mu = 1$."*
  Matches `TARGET.md` line 20 and `PROOF.md` lines 8–10 verbatim.
- **Consequences (Section 5, pp. 16–18):** Theorems 4 and 5 explicitly prove Thompson's one-third conjecture ($\lim_{n\to\infty} \rho(n) = 1/3$) and asymptotic curve conjecture ($\beta \to (1 - \alpha)^2$) conditionally on Conjecture 1.

---

## 2. Mathematical Proof Audit (Sections 1–4)

- **Section 1 (Algorithm D Reduction & Degree Lemma, lines 16–34) — SOUND:**
  - Reindexing $r_j := p_{\mu + 1 - j}$ ($1 \le j \le \mu$) with $r_0 = n$ and $X_0 = \{1, \dots, m\}$ ($m = \mu + 1$) faithfully implements Theorem 3's bijection $\varphi_S$ into $\mathcal{M}_{\bar{S}}$.
  - Every $r_j \notin X_j$, so all $\mu + 1$ edges $\{y_j, r_j\}$ are pairwise distinct and disjoint from $E(T_{\mu+1})$. (See Nit 1 regarding "rooted trees" vs. rooted forests on $E(r)$.)
  - **Degree Lemma:** Degree difference $\deg_{E(r)}(v) - \deg_{E(r^*)}(v)$ equals $+1$ at $r_1$, $-1$ at $r_1^*$, and $0$ elsewhere, forcing $E(r) \setminus E(r^*) = \{\{z, r_1\}\}$ and $E(r^*) \setminus E(r) = \{\{z, r_1^*\}\}$ for a unique $z \notin \{r_1, r_1^*\}$. Completely airtight.
- **Section 2 (Case 0, Transition Observation, Downward Forcing Lemma, Lemma 1 `IFF`, lines 38–96) — SOUND:**
  - **Case 0** ($y_0 = y_0^* \iff r_1, r_1^* \in \{m, \dots, n\}$ distinct): always $\Delta = 1$; exact count $(n - \mu)(n - \mu - 1) n^{\mu - 1}$.
  - **Case B partition** (B1, B2, B3 for $a < b$): mutually exclusive and exhaustive.
  - **Transition Observation & Downward Forcing Lemma:** Checked all 4 cases of $r_{j+1}$ relative to $S_j, u_j, v_j$ and the strict inequality $j' > k \implies y_{j'-1} = x$ contradiction. Completely airtight.
  - **Lemma 1 Sufficiency ($\Leftarrow$) & Necessity ($\Rightarrow$):** Independently verified every branch (B2 impossibility; B1 $y_1 = m$ and induction $j = 2, \dots, c$; B3 $g = 1$ with $c = 1$ and $c \ge 2$; B3 $g \ge 2$ for both $z = w$ and $z \neq w$, including $g = c$ and $g < c$). Completely airtight. (See Nit 2 on Sufficiency line 82's WLOG.)
- **Section 3 (Counts 1–5, lines 100–153) — CORE COUNTS SOUND, SUBJECT TO B1 BELOW:**
  - Tail Identity, Case 0, Subcase B1, and Subcase B3 ($g = 1$, including the $\frac{s(s-1)}{2}$ cancellation between $\theta = a$ and $\theta = b$ and the $c = \mu$ boundary) are completely airtight.
  - Subcase B3 ($g = 2$) and Subcase B3 ($g \ge 3$) yield the exact right counts, but contain the localized proof-text errors detailed in **B1**.
- **Section 4 (Summation to Conjecture 1, lines 155–166) — SOUND:**
  - Verified both $\mu = 1$ and $\mu \ge 2$ (change of variables $i = \mu - 2 - t$ gives $3 \le g \le i + 2$, i.e. $i$ values per $0 \le i \le \mu - 2$; coefficient sum $2 + 2(\mu + 1) + 2(\mu + 2) + 4i = 4i + 4\mu + 8$). Completely airtight.

---

## 3. Blocking Defect (Surgical Fix Required)

### B1: Localized Proof-Text Errors in Section 3 (Count 5 lines 148–149 & Count 4 line 134)

1. **Count 5 (Subcase B3, $g \ge 3$, `PROOF.md` lines 148–149) — wrong input index ($r_g$ vs. $r_{g+1}$) and false statement for the $c = g < \mu$ branch:**
   - At step $g$, the reverse decoder reads input **$r_{g+1}$**, NOT $r_g$ ($r_g$ was the input at step $g - 1$).
   - Line 148 (`(\Rightarrow)`) writes: *"Then $y_g \neq y_g^*$ with $r_g = \theta \notin R'$ forces $\max R' \in \{a, b'\}$, hence $b' = \max R' = b$ (as $a < b'$)."* Besides the wrong index $r_g$, when $c = g < \mu$, step $g$'s input $r_{g+1}$ is **not** constrained to equal $\theta$ (and may belong to $R'$!).
   - Line 149 (`(\Leftarrow)`) writes: *"and at step $g$, $r_g = \theta$ picks $y_g = b$ and $y_g^* = \max(R' \setminus \{b\})$ (or $y_g^* = a$ if $a = \max(R' \setminus \{b\})$, i.e., $c = g$)."* This is **false** whenever $c = g < \mu$ and $a < \max(R' \setminus \{b\})$! Concrete verified witness: $\mu = 4, n = 6, r = (1, 6, 6, 1), r^* = (3, 6, 6, 1)$ gives $z_1 = 5, R = \{1, 2, 3, 4\}, y = 4, R' = \{1, 2, 3\}, b = 3, R' \setminus \{b\} = \{1, 2\}, \theta = n = 6$, and $a = 1 < 2 = \max(R' \setminus \{b\})$, with $r_4 = 1 \neq \theta$, yet $y = (1, 5, 4, 3, 2)$, $y^* = (3, 5, 4, 1, 2)$, $g = c = 3 < 4$, and $\Delta = 1$! (Indeed, line 150 immediately counts ALL $a \in R' \setminus \{b\}$ for $c = g < \mu$ via the Tail Identity on $X_c^* = R' \setminus \{b\}$, contradicting line 149's parenthetical!)
   - **Exact fix:**
     - In `(\Rightarrow)` (line 148): split on $g < c$ vs. $g = c$: if $g < c$, then $r_{g+1} = \theta \notin R'$ with $y_g \neq y_g^*$ forces $\max R' \in \{a, b'\}$; if $g = c$, coalescence $y_c = b', y_c^* = a$ on $R' \setminus \{a\}$ and $R' \setminus \{b'\}$ likewise forces $\max R' \in \{a, b'\}$ (if $\max R' > b' > a$, no input $r_{c+1}$ — and when $c = \mu$, $|R'| = 2$ — can produce both $y_c = b'$ and $y_c^* = a$). Hence $b' = \max R' = b$.
     - In `(\Leftarrow)` (line 149): split on $g < c$ vs. $g = c$: when $g < c$, step $g$ reads $r_{g+1} = \theta \notin R'$ and selects $y_g = b, y_g^* = \max(R' \setminus \{b\}) \neq a$ (since $a$ is in the bottom $m - c < m - g$ elements); when $g = c < \mu$, step $g$ reads $r_{g+1}$ chosen so $y_g^* = a$ in $X_g^* = R' \setminus \{b\}$ (i.e., $r_{g+1} = a$ if $a < \max(R' \setminus \{b\})$, or $r_{g+1} \notin R' \setminus \{a, b\}$ if $a = \max(R' \setminus \{b\})$), which automatically gives $y_g = b = \max(R' \setminus \{a\})$ and coalescence at $c = g$; when $g = c = \mu$, $|R'| = 2$ gives $y_\mu = b, y_\mu^* = a$ directly.
2. **Count 4 (Subcase B3, $g = 2$, `PROOF.md` line 134) — wrong set $X_2$:**
   - Line 134 writes *"$X_2 = \{1, \dots, m - 2\} \setminus \{a\}$ and $X_2^* = \{1, \dots, m - 1\} \setminus \{m - 1\} = \{1, \dots, m - 2\}$"*.
   - Since $y_0 = a$ and $y_1 = m$, we still have $b = m - 1 \in X_2$, so $X_2$ is **$\{1, \dots, m - 1\} \setminus \{a\}$** (size $m - 2$), NOT $\{1, \dots, m - 2\} \setminus \{a\}$ (size $m - 3$).
   - Also in line 141's $c = 2$ parenthetical, briefly note that $b = m - 1$ (resp. $b = m$) follows from coalescence $y_2 = b, y_2^* = a$ rather than $r_3 = \theta$.

---

## 4. Minor Nits & Gate 3 Notes (Non-Blocking)

1. **Rooted forests vs. rooted trees (`PROOF.md` line 28):** $E(r)$ and $E(r^*)$ alone are rooted *forests* rooted at $V_{\mu+1} = \{m+1, \dots, n\}$ (forming trees rooted at $n$ together with the common suffix subtree $T_{\mu+1}$); the proof only uses the parent maps $\pi, \pi^*$ on $\{1, \dots, m\}$, so this is purely expositional.
2. **Lemma 1 Sufficiency WLOG (`PROOF.md` line 82):** In B3 Sufficiency ($g \ge 2$), since $a < b$ and $r_{g+1} = \theta \notin X_g \cup X_g^*$, when $g < c$ only the branch $y_g = b, y_g^* = \max S_g > a$ actually occurs (the symmetric swap $a \leftrightarrow b$ still gives valid edge cancellation, so it is harmless; note in Necessity lines 94–95 both branches genuinely need WLOG since $r_{g+1}$ is not yet known).
3. **Tail Identity $s = 0$ parenthetical (`PROOF.md` line 103):** Clarify that count $1$ for $s = 0$ applies when there is no input $q$ (step $c = \mu$), whereas with an input $q \in [1, n]$ there are $n$ pairs $(x_1, q)$.
4. **`TARGET.md` SHA-256 of `PROOF.md`:** `TARGET.md` records SHA-256s for `verify.py` and the VoR PDF, but not for `PROOF.md` (`0bbcd1e2...`); add `PROOF.md`'s SHA-256 and line count alongside `verify.py` during the R2 fix.
5. **Gate 3 novelty note (disjoint from G2 `watch-4`):** `TARGET.md` line 36 discloses that several external citation/preprint APIs were skipped during G2; Gate 3 (disjoint from `watch-4`) should complete full citer/API verification on `doi:10.37236/973` and `doi:10.37236/99` (Lennon 2009).

---

## 5. SHA-256 Hashes & Line Counts

```text
593f309439c3977335568ed756bd9a0bb2d5b79b33546fed3f52262810ab70c3  targets/paulden-smith-ejc-v14i1r55-prufer-conj1/TARGET.md  (46 lines)
0bbcd1e260463bd0c175c1cb79df66be6c0c28c3a8aac9fab233f6c0ea367451  targets/paulden-smith-ejc-v14i1r55-prufer-conj1/PROOF.md   (173 lines)
05ddd07de2d2b40bd11454daf5a1019dedf8a23c2d089aa805238bb1ded9a4cc  targets/paulden-smith-ejc-v14i1r55-prufer-conj1/verify.py  (389 lines)
c913011899076fa29ef16e9a16a25f4ea3b843ad358a3879cf82e195a0fc6f87  /Users/kolin/.gemini/antigravity/brain/81449e96-34c2-4326-ab60-eeef2ac2617a/scratch/v14i1r55.pdf
```

---

## 6. Target `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/paulden-smith-ejc-v14i1r55-prufer-conj1/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3187
EJC_V14I1R55_VERIFY_OK dec_checked=1440 iff_pairs=125732 d1_matched=40036 iff_fp=0 iff_fn=0 alg_checks=50 ALL_CHECKS_PASSED
```

---

## 7. Independent Clean-Room Checks (Verbatim)

Executed an independent inline Python check (`.venv/bin/python -B -W error -u`) computing $N(\mu, n, 1)$ directly via **unreduced forward Prüfer decoding** (no Theorem 3 reduction, non-trivial suffixes) across all `10` pairs $(n, \mu)$ with $3 \le n \le 6, 1 \le \mu \le n - 2$ (`0` mismatches with Conjecture 1), and verifying the Count 5 edge witness `mu = 4, n = 6, r = (1, 6, 6, 1), r* = (3, 6, 6, 1)` where $g = c = 3 < \mu$, $a = 1 < \max(R' \setminus \{b\}) = 2$, $r_4 = 1 \neq \theta = 6$, and $\Delta = 1$:

- **Exit code:** `0`
- **Verbatim stdout:**

```text
CLEANROOM_FULL_PRUFER_OK checks=10
EDGE_C_EQ_G_LT_MU: r=(1, 6, 6, 1) rs=(3, 6, 6, 1) ys1=[1, 5, 4, 3, 2] ys2=[3, 5, 4, 1, 2] delta=1
EDGE_CONFIRMED: g=c=3 < mu=4 with a=1 < max(R_prime\{b})=2 and r4=1 != theta=6 gives Delta=1
```

---

## 8. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified; nothing was published or committed.
- Prior notes in `notes/` were **not** read or audited.
- Conjectures 2 and 3 of Paulden–Smith (2007) are not claimed or audited.
- Exhaustive Gate 3 novelty clearance rests with a watcher disjoint from G2 `watch-4`.
- This audit is a blind mathematical and computational audit, not a formal Lean proof or external peer review.

---

## 9. R2 Delta Re-Audit (`PASS` — `audit-1`, `#1809`)

- **Verdict:** **`PASS`**
- **Classification Label:** **written proof, internally audited**
- **Verification Command:** `.venv/bin/python -B -W error -u targets/paulden-smith-ejc-v14i1r55-prufer-conj1/verify.py` (exit `0`)
- **Blind Audit Discipline:** Inspected only `TARGET.md`, `PROOF.md`, `verify.py`, and R1 `AUDIT.md` (`notes/` were not read).

### Closure of R1 Blocking Defect (B1) & Minor Nits (1–4)

- **B1(1) — CLOSED (`PROOF.md` lines 148–149, Count 5, $g \ge 3$):**
  - `(\Rightarrow)` (line 148) now uses the exact step-$g$ input $r_{g+1}$ for $g < c$ and handles $g = c$ via coalescence $y_c = b', y_c^* = a$ on $R' \setminus \{a\}$ and $R' \setminus \{b'\}$ (both $c = \mu$ and $c < \mu$), forcing $b' = \max R' = b$ in all cases.
  - `(\Leftarrow)` (line 149) now explicitly splits into $g < c$ ($r_{g+1} = \theta \notin R'$), $g = c < \mu$ ($r_{g+1}$ chosen so $y_g^* = a$ on $X_g^* = R' \setminus \{b\}$, automatically giving $y_g = b$ and covering $a < \max(R' \setminus \{b\})$ such as the $\mu = 4, n = 6$ witness), and $g = c = \mu$ ($|R'| = 2$).
- **B1(2) — CLOSED (`PROOF.md` lines 134, 138, 141, Count 4, $g = 2$):**
  - Line 134 fixed to $X_2 = \{1, \dots, m - 1\} \setminus \{a\}$ (size $m - 2$); lines 134, 138, 141 explicitly justify $b = m - 1$ (resp. $b = m$) at $c = 2$ via coalescence $y_2 = b, y_2^* = a$.
- **Minor Nits 1–4 — ALL CLOSED:**
  - Nit 1 (`PROOF.md` line 28): clarified $E(r), E(r^*)$ are rooted forests rooted at $V_{\mu+1} = \{m + 1, \dots, n\}$ (forming trees rooted at $n$ with $T_{\mu+1}$).
  - Nit 2 (`PROOF.md` line 82): clarified $y_g = b, y_g^* = \max S_g > a$ under $a < b$ for $g < c$ alongside the symmetric $a \leftrightarrow b$ convention.
  - Nit 3 (`PROOF.md` line 103): clarified $s = 0$ count $1$ with no input $q$ ($c = \mu$) vs. $n$ pairs with $q \in [1, n]$.
  - Nit 4 (`TARGET.md` line 39): added exact `PROOF.md` (`173` lines) SHA-256 `2edb885ab03413112437735dd97d86af285b6735a85ed3db4a43a2bc042657ff`.
- **Preserved Gate 3 novelty note (disjoint from G2 `watch-4`):** Gate 3 watcher should complete full API/citer coverage on `doi:10.37236/973` and `doi:10.37236/99` (Lennon 2009), closing the API skips disclosed in `TARGET.md` line 36.

### R2 SHA-256 Hashes & Line Counts

```text
e45b0b146d5727f8606af3428e8bb4b6b693b7c8273e9dbfe6f9a11986dde435  targets/paulden-smith-ejc-v14i1r55-prufer-conj1/TARGET.md  (47 lines)
2edb885ab03413112437735dd97d86af285b6735a85ed3db4a43a2bc042657ff  targets/paulden-smith-ejc-v14i1r55-prufer-conj1/PROOF.md   (173 lines)
05ddd07de2d2b40bd11454daf5a1019dedf8a23c2d089aa805238bb1ded9a4cc  targets/paulden-smith-ejc-v14i1r55-prufer-conj1/verify.py  (389 lines)
c913011899076fa29ef16e9a16a25f4ea3b843ad358a3879cf82e195a0fc6f87  v14i1r55.pdf (VoR PDF, verified in R1)
```

### R2 `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/paulden-smith-ejc-v14i1r55-prufer-conj1/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3187
EJC_V14I1R55_VERIFY_OK dec_checked=1440 iff_pairs=125732 d1_matched=40036 iff_fp=0 iff_fn=0 alg_checks=50 ALL_CHECKS_PASSED
```
