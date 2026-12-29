# Blind Adversarial Audit — `targets/day-cjtcs2010.004-process-strict-gap/`

- **Auditor:** `n2-audit-5` (temporary Neon blind auditor; `notes/` unread, hashed only)
- **Audit assignment:** Board `#1759` (final Neon mini-sprint)
- **Audit date (UTC):** `2026-12-29T01:15:27Z`
- **Target:** Adam R. Day, *"On Process Complexity"*, *Chicago Journal of Theoretical Computer Science* **2010**, Article 4, pp. 1–13 (`doi:10.4086/cjtcs.2010.004`; special issue for CATS 2009; published June 22, 2010; CC BY 3.0; age 16.5 yr) — Section 2, p. 11 open question on whether the lower or upper bound on $K_M^S(\sigma) - K_M^D(\sigma)$ can be improved.
- **Verdict:** **`PASS`** (0 blocking defects; 7 minor non-blocking nits)
- **Status label:** *written proof, internally audited* (not externally peer-reviewed; not Lean-formalized; subject to Gate 3 novelty clearance disjoint from `watch-3`)
- **Workspace discipline:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified; nothing in `notes/` (`check-1.md`, `novelty-g2-watch-3.md`, `proof-scout-4.md`, `verify_proof_scout-4.py`) was opened or read; no files were published or committed.

---

## 1. Audited Artifact & Reference Hashes (SHA-256)

| File | Role / Status | Size | SHA-256 |
|---|---|---:|---|
| `targets/day-cjtcs2010.004-process-strict-gap/TARGET.md` | Audited, unmodified | 68 lines (5,576 B) | `73655ce318ee2486aa0eb34b9f5887538c569c34a23544195ce6e23d5350592d` |
| `targets/day-cjtcs2010.004-process-strict-gap/PROOF.md` | Audited, unmodified | 231 lines (28,273 B) | `e8da7587358f40d93bf59db33f4db3025d239a7ed08120a513cf696b2ede70ba` |
| `targets/day-cjtcs2010.004-process-strict-gap/verify.py` | Audited, executed, unmodified | 513 lines (16,052 B) | `34deff55509cca63437b1287f2342ffcccc036dda2ad48ac6975921a94d8cfde` |
| `targets/day-cjtcs2010.004-process-strict-gap/notes/check-1.md` | **Unread** (hashed only) | 7,665 B | `79ba6c58a09654047d4c795ee1b48001f6740129b1604fc2757de62cb0234fbf` |
| `targets/day-cjtcs2010.004-process-strict-gap/notes/novelty-g2-watch-3.md` | **Unread** (hashed only) | 7,654 B | `39c97643db8b4d89d9d8d947475bf8dfc0fc15fc7c219a0639afc09b9eb4b49c` |
| `targets/day-cjtcs2010.004-process-strict-gap/notes/proof-scout-4.md` | **Unread** (hashed only; matches `PROOF.md`) | 28,273 B | `e8da7587358f40d93bf59db33f4db3025d239a7ed08120a513cf696b2ede70ba` |
| `targets/day-cjtcs2010.004-process-strict-gap/notes/verify_proof_scout-4.py` | **Unread** (hashed only; matches `verify.py`) | 16,052 B | `34deff55509cca63437b1287f2342ffcccc036dda2ad48ac6975921a94d8cfde` |
| Scratch `cats9-1-1.pdf` | Primary source VoR (`cjtcs.cs.uchicago.edu/articles/2010/4/cats9-1-1.pdf`) | 13 pages (~188 KB) | `5b3239247dfa0697ad029ea034ede20befa14aaf220116f1b5c228288d5289d3` |

The downloaded VoR PDF hash matches `TARGET.md` L13 (`vor_sha256`) verbatim.

---

## 2. Primary-Source Statement & Definition Fidelity

Checked directly against `cats9-1-1.pdf` (pp. 1–6, 9–13) and the article landing page `https://cjtcs.cs.uchicago.edu/articles/2010/4/contents.html` (no errata/corrigenda/retractions listed):

1. **Verbatim open-question quote (Section 2, p. 11):**
   > *"Theorem 2.5 gives a lower bound on the difference between $K_M^D$ and $K_M^S$. A basic upper bound on the difference between these complexities is that for all $\sigma$, $K_M^S(\sigma) - K_M^D(\sigma) \le 2\log|\sigma| + O(1)$. This holds because the difference between monotone complexity $KM$ (a related complexity) and prefix-free complexity is bounded above by the same amount and both $KM(\sigma) \le K_M^D(\sigma) + O(1)$ and $K_M^S(\sigma) \le K(\sigma) + O(1)$ [10]. This leaves an open question with respect to the difference between these two complexities – which of these two bounds can be improved?"*

   Matches `TARGET.md` L23 and `PROOF.md` L9 word-for-word (barring a standard space before `[10]`).
2. **Metadata & conventions:** Dates (received Jan 14, 2009; revised Sep 23, 2009; published Jun 22, 2010), 13 pages, CC BY license, `doi:10.4086/cjtcs.2010.004`, and Theorem 2.5 (p. 9: for any $0 < a < 1$, infinitely many $\sigma$ with $K_M^S(\sigma) - K_M^D(\sigma) > a \log\log|\sigma|$) all match. Section 1.1 (p. 5) confirms Day's convention *"Logs used are all base 2 and are rounded up to the nearest integer value. By convention $\log 0 = 0$."*
3. **Definitions (pp. 2–3):**
   - $C^F(\sigma) = \min\{|\tau| : F(\tau) = \sigma\}$ (or $\infty$ if none), optimal universal machines, plain $C$, prefix-free $K$: match `PROOF.md` L35–L42.
   - **Definition 1.1 (p. 2):** Process machine $M : 2^{<\omega} \to 2^{<\omega}$ partial computable with $\tau, \tau' \in \mathrm{dom}(M)$ and $\tau' \le \tau \implies M(\tau') \le M(\tau)$; $K_M^D(\sigma) = C^{U_D}(\sigma)$. Matches `PROOF.md` L39.
   - **Definitions 1.2–1.3 (p. 3):** Strict process machine requires additionally $\tau \in \mathrm{dom}(M), \tau' \le \tau \implies \tau' \in \mathrm{dom}(M)$; $K_M^S(\sigma) = C^{U_S}(\sigma)$. Matches `PROOF.md` L40.
   - Notice why Day's own Theorem 2.5 only reached $a\log\log|\sigma|$ (pp. 6–9): Day placed *every* $\tau \in \{0,1\}^n$ into $\mathrm{dom}(f_i)$, forcing exponential block width $g_i(n) = 2^{n+i+1}$ and doubly-exponential $|\sigma_i| < 2^{2^i + i + 2}$.

---

## 3. Independent Mathematical Audit (`PROOF.md`)

All lemmas, claims, and both main theorems are **mathematically sound** with no logical gaps.

- **Lemma 0 (L49–L67, Elias delta code $\delta$):** Valid. $\delta(0) = 0$ is separated from $\delta(m) = 1\,0^{r-1}\,\mathrm{bin}(L)\,\mathrm{bin}(m)[2..L]$ ($m \ge 1$) by the leading bit; since $\mathrm{bin}(L)$ starts with `1` for $L \ge 1$, the run of `0`s uniquely determines $r$, then $L$, then $m$. Exact length $|\delta(m)| = \lfloor \log_2 m \rfloor + 2\lfloor \log_2(\lfloor \log_2 m \rfloor + 1) \rfloor + 2$ checked at $m = 1, 2, 3, 4$ ($2, 5, 5, 6$). Bound $|\delta(m)| \le \log_2 m + 2\log_2 \log_2 m + 4$ for $m \ge 2$ follows cleanly from $\lfloor \log_2 m \rfloor + 1 \le 2\log_2 m$.
- **Theorem 1 (L71–L102, improved upper bound):** Valid. *(Standard-ingredient note: this combines the classical prefix-vs-plain inequality $K(\sigma) \le C(\sigma) + K(C(\sigma)) + O(1)$ with $C(\sigma) \le K_M^D(\sigma) + O(1)$ and $K_M^S(\sigma) \le K(\sigma) + O(1)$.)*
  - (1) $M'$ is partial computable (dovetailing $U_K$ on $\tau' \ge \tau$), well-defined by prefix-freeness of $\mathrm{dom}(U_K)$, strict (every proper prefix of $\tau \in \mathrm{dom}(M')$ maps to $\lambda \le M'(\tau)$), preserves $C^{M'}(\sigma) = K(\sigma)$ for $\sigma \ne \lambda$, and gives $C^{M'}(\lambda) = 0 \le K(\lambda)$ *(see M3)*.
  - (2) $C(\sigma) \le K_M^D(\sigma) + c_2$ holds immediately since $U_D$ is partial computable.
  - (3) $P(x)$ is well-defined and prefix-free (at most one prefix $p \le x$ lies in $\mathrm{dom}(U_K)$; strings with leading zeros are not of the form $\mathrm{bin}(m)$ and cause divergence; length $|\tau| = m$ is then uniquely fixed, including $m = 0$ with $\mathrm{bin}(0) = \lambda$). Surjectivity of $U_K$ guarantees $p$ with $U_K(p) = \mathrm{bin}(C(\sigma))$ exists.
  - Both $m \le 1$ (L96: $\max(1, 2) + c_\delta = c_\delta + 2 \le 1 + c_\delta + 1 \le \log_2 M + 2\log_2\log_2 M + c_\delta + 1$ for $M \ge 2$) and $m \ge 2$ (L97–L98: $m \le (1+c)M$) cases are exact, yielding $C_1, C_1' \in \mathbb{N}$ for $|\sigma| \ge 2$ and $K_M^D(\sigma) \ge 2$.
- **Theorem 2, Step 1 (L108–L115, computable strict approximation $U_s$):** Valid. Defining $\rho \in \mathrm{dom}(U_s)$ iff $|\rho| \le s$ and *every* prefix $\rho' \le \rho$ halts in $U_S$ within $s$ steps makes each $U_s$ finite, uniformly computable, monotone in $s$, strictly prefix-closed (preventing a later-halting prefix from entering after a longer extension), and convergent with $\bigcup_s \mathrm{dom}(U_s) = \mathrm{dom}(U_S)$ and $K_M^S(\sigma) = \inf_s C^{U_s}(\sigma)$. (Also every $\sigma$ has $K_M^S(\sigma) < \infty$ by Theorem 1(1).)
- **Theorem 2, Lemma 1 (L119–L194, compact gap lemma):** Valid.
  - *Claim 1 (L132–L141):* Since $|\sigma_{\tau, k}| = (|\tau| - 1)g + k$ with $1 \le k \le g$ and $\sigma_{\tau, k}((j-1)g + 1) = \tau(j)$ for $1 \le j \le |\tau|$, (a) injectivity, (b) order preservation, and (c) order reflection are all exact.
  - *Stagewise construction (L145–L154):* Each level $n \in \{1, \dots, l_0\}$ is processed at most once, so $f_i$ is single-valued and never redefined; dropping $B_n$ keeps $g = 2^{i+2}$ independent of $n$ while preserving Schnorr's Def. 1.1 (no prefix-closure required on $\mathrm{dom}(f_i)$).
  - *Claim 2 (L156–L160):* By Claim 1(a) and single-valuedness of $U_s$, $g |B_n| \le |\{0,1\}^{\le n+i}| = 2^{n+i+1} - 1 < 2^{n+i+1}$. With $g = 2^{i+2}$, $|B_n| < 2^{n-1}$, so $|G_n| = 2^n - |B_n| > 2^{n-1}$ (checked even at $n = 1$: $|B_1| = 0, |G_1| = 2 > 1$).
  - *Claim 3 (L164–L185):* Checked adversarially for all potential pitfalls. Suppose $l_{s^*} = 1$ and $(*)$ holds at stage $s^* + 1$. Since $D = D_{s^*} = \bigsqcup_{n=1}^{l_0} G_n$ and $\mathrm{dom}(U_{s^*})$ are finite, choosing $\rho_\tau \in \mathrm{dom}(U_{s^*})$ minimizing entry stage $t(\tau)$ subject to $|\rho_\tau| \le |\tau| + i$ and $U_{s^*}(\rho_\tau) = f_i(\tau)$ is well-defined. For distinct $\tau_1, \tau_2 \in D$, Claim 1(a) gives $f_i(\tau_1) \ne f_i(\tau_2)$. Incomparable outputs force $\rho_{\tau_1} \mid \rho_{\tau_2}$. If $f_i(\tau_1) > f_i(\tau_2)$, monotonicity forbids $\rho_{\tau_1} \le \rho_{\tau_2}$; Claim 1(c) gives $\tau_1 > \tau_2$, so $|\tau_2| < |\tau_1| \le l_0$. Thus $\tau_2$ entered at stage $s + 1$ ($s := s(\tau_2) < s^*$) when $l_s = |\tau_2| + 1 \ge 2$ and $\tau_1 \in D_s$. Because $(*)$ held at stage $s + 1$, some $\rho' \in \mathrm{dom}(U_s)$ witness yields $t(\tau_1) \le s$, so $\rho_{\tau_1} \in \mathrm{dom}(U_s)$ (blocking the "later shorter description" evasion). Conversely, $C^{U_s}(f_i(\tau_2)) > |\tau_2| + i$ and monotonicity give $\rho_{\tau_2} \notin \mathrm{dom}(U_s)$. Strictness of $U_s$ then forbids $\rho_{\tau_2} \le \rho_{\tau_1}$. Hence $\{\rho_\tau : \tau \in D\}$ is prefix-free (and $\tau \mapsto \rho_\tau$ is injective). Disjoint cylinders in $2^\omega$ yield $1 \ge \sum_{n=1}^{l_0} |G_n| 2^{-n-i} > 2^{i+2} \cdot 2^{-i-1} = 2$, contradiction.
  - *Extraction of $\sigma_i$ (L187–L194):* Uniform partial computability and monotonicity of $f_i$ hold *(see M4 for minor wording typo)*. Since $l_s$ is non-increasing in $\{1, \dots, l_0\}$, $D_s$ stabilizes at a finite $D^*$; pigeonhole yields $\tau^* \in D^*$ with $C^{U_s}(f_i(\tau^*)) > |\tau^*| + i$ for infinitely many (hence all) $s$. Since complexities lie in $\mathbb{N} \cup \{\infty\}$, $K_M^S(\sigma_i) \ge |\tau^*| + i + 1 > |\tau^*| + i \ge C^{f_i}(\sigma_i) + i$, with $C^{f_i}(\sigma_i) \le l_0 = 2^{i+2}$ and $1 \le |\sigma_i| \le l_0 g = 2^{2i+4}$.
- **Theorem 2, Step 3 (L196–L207):** Valid. Combining $f(\delta(i)\tau) := f_i(\tau)$ ($i \ge 1$) produces a partial computable, order-preserving process machine by Lemma 0(1). Optimality of $U_D$ and Lemma 0(3) give $K_M^S(\sigma_i) - K_M^D(\sigma_i) > h(i) - (c_f + 4)$ for $i \ge 2$, where $h(x) = x - \log_2 x - 2\log_2 \log_2 x$.
- **Theorem 2, Step 4 (L209–L225):** Valid. $h'(x) = 1 - \frac{1}{x \ln 2} - \frac{2}{x (\ln x)(\ln 2)} > 1 - \frac{1}{4} - \frac{1}{3} = \frac{5}{12} > 0$ on $[8, \infty)$ (using $e < 4 \implies \ln 2 > \frac{1}{2}$). Hence $h(i) \to +\infty$, forcing $|\sigma_i| \to \infty$ and $K_M^D(\sigma_i) \to \infty$ via Theorem 1 (note $|\sigma_i| \le 1$ and $K_M^D(\sigma_i) \le 1$ also have finitely bounded gap by L92). Substitutions $x_0 = \frac{1}{2}\log_2 |\sigma_i| - 2 \in [8, \log_2 |\sigma_i|)$ (for $|\sigma_i| \ge 2^{20}$) and $x_1 = \log_2 K_M^D(\sigma_i) - 3 \in [8, \log_2 K_M^D(\sigma_i))$ (for $K_M^D(\sigma_i) \ge 2^{11}$ and $|\delta(i)| + c_f \le 2^{i+2}$) yield $C_2 = c_f + 6$ and $C_2' = c_f + 7$, and both hold under Day's ceiling convention $\lceil \log_2 x \rceil$ after adjusting constants by $+1$.

---

## 4. Verification Script & Independent Clean-Room Checks

### 4.1 Required `verify.py` Execution

Command:
```bash
.venv/bin/python -B -W error -u targets/day-cjtcs2010.004-process-strict-gap/verify.py
```

Exit code: `0`

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=3628
ELIAS_DELTA_OK count=501 max_len_500=16
THM1_WRAPPERS_OK mprime_dom=8 p_dom=6
CLAIM1_ORDER_OK items=120 pairs=14400
CLAIM2_3_ARITH_OK i_max=25 pairs_checked=484
LIVE_F1_TRACE_OK i=1 g=8 l0=8 levels_answered=2 stopped_level=6 used_units=512/512 mono_edges=384 witnesses=64
H_MONO_EXACT_OK t_range=3..15
ALL_CHECKS_PASSED
```

Matches `TARGET.md` L60–L67 verbatim. Code audit (513 lines): checks `imports <= {'ast', 'sys'}`, only `Add`/`Sub`/`Mult`, no augmented assignments, only `Not`/`USub`, no `float` constants, 1 `open` call. All finite checks are pure integer and algebraically faithful *(see M7 for minor gaps in adversary stress and AST checks)*.

### 4.2 Independent Clean-Room Sanity Check

Wrote and ran an independent Python script (`scratch/day/clean_room.py`) testing:
- Trie-based prefix-freeness, exact length, and Lemma 0(3) for Elias delta on $m = 0..2000$.
- Theorem 1 L96–L98 bounds for all $c \in \{0, \dots, 20\}$, $M \in \{2, \dots, 500\}$, and $0 \le m \le M + c$.
- Claim 1(a)(b)(c) exhaustively for $g \in \{1, 2, 3\}$ ($n \le 4$) and $g = 5$ ($n \le 3$), 17,500 pairs.
- A 10-trial randomized adversarial simulation of a genuine prefix-closed monotone machine $U_s$ at $i = 1, g = 8, l_0 = 8$ that pre-seeds $0^7$ across all $k = 1..8$ (odd trials) and inserts later strictly shorter descriptions for already-covered outputs (trials $\ge 5$), explicitly verifying Claim 2 ($|G_n| > 2^{n-1}$), Claim 3 prefix-freeness of the entry-stage minimizers $\{\rho_\tau\}$ at every answered level, and non-termination ($l_s \ge 1$).
- Step 4 derivative bound $h'(x) > 5/12$ on $x \in \{8.0, 8.1, \dots, 9999.9\}$, L219/L223 bounds for $i = 10..199$, and the $\sup$ exponent substitutions.

Exit code: `0`

Verbatim stdout:
```text
[OK] Elias delta prefix-free + exact length + Lemma 0(3) for m=0..2000
[OK] Theorem 1 L96-98 bounds verified for c=0..20, M=2..500, all m<=M+c
[OK] Claim 1(a)(b)(c) verified for g in (1,2,3,5), pairs=17500
[OK] Adversarial strict-machine simulation passed (10 trials, incl. pre-seeding & shorter late codes)
[OK] Step 4 derivative, monotonicity, L219/L223, and sup-derivation checks passed
DAY_CLEAN_ROOM_PASSED
```

---

## 5. Blocking Defects

**None.**

---

## 6. Minor Nits (Non-Blocking)

- **M1 (`PROOF.md` L29, L231 & `TARGET.md` L50 — implicit $\sup$ derivation):** The claims $\sup_{|\sigma| \le n}(K_M^S(\sigma) - K_M^D(\sigma)) \in [\frac{1}{2} - o(1), 1 + o(1)]\log_2 n$ and $\sup_{K_M^D(\sigma) \le m}(K_M^S(\sigma) - K_M^D(\sigma)) = (1 + o(1))\log_2 m$ are true, but do not follow solely from the existence of an arbitrary sequence $\{\sigma_i\}$ with $|\sigma_i| \to \infty$; they follow because $|\sigma_i| \le 2^{2i+4}$ and $K_M^D(\sigma_i) \le 2^{i+3}$ hold for *every* (sufficiently large) integer $i$, allowing the choice $i = \lfloor \frac{1}{2}\log_2 n - 2 \rfloor$ and $i = \lfloor \log_2 m - 3 \rfloor$. Recommend adding that 2-line justification explicitly in Step 4.
- **M2 (`PROOF.md` L17–L20, L23–L26 — unquantified $C_1', C_2'$ and ceiling-convention constant shift):** Theorem 1 states *"There exists a constant $C_1 \in \mathbb{N}$"* and Theorem 2 states *"There exists a constant $C_2 \in \mathbb{N}$"*, without explicitly listing $C_1' \in \mathbb{N}$ and $C_2' \in \mathbb{N}$ in the quantifier (both are explicitly constructed as natural numbers in L100 and L223). Also, under Day's ceiling convention $\log x := \lceil \log_2 x \rceil$, the Theorem 2 inequalities in L24/L26 hold after increasing $C_2, C_2'$ by $1$ (since $\lceil \log_2 x \rceil < \log_2 x + 1$, whereas subtracted iterated logs only grow larger).
- **M3 (`PROOF.md` L78 — vacuous $U_K(\lambda) = \lambda$ parenthetical):** Writes *"$M'(\lambda) = \lambda$ (or $U_K(\lambda) = \lambda$)."* Because $U_K$ is universal and prefix-free, $|\mathrm{dom}(U_K)| = \infty$, so $\lambda \notin \mathrm{dom}(U_K)$ and the second branch $M'(\lambda) = \lambda$ always fires.
- **M4 (`PROOF.md` L188 — minor grammar typo):** *"until either $l_s \le |\tau|$ (at which point...)"* has a stray *"either"* with no *"or"*. Also in L214, noting briefly that $|\sigma_i| \le 1$ and $K_M^D(\sigma_i) \le 1$ are bounded by L92 (rather than L18/L20, which require $\ge 2$) would make the divergence step slightly tighter.
- **M5 (`PROOF.md` L13, L71 — novelty attribution of Theorem 1):** Theorem 1 is a straightforward combination of the standard inequality $K(\sigma) \le C(\sigma) + K(C(\sigma)) + O(1)$ with $C \le K_M^D + O(1)$ and $K_M^S \le K + O(1)$, whereas Theorem 2 is the nontrivial improvement over Day (2010). Worth keeping that distinction transparent in any summary.
- **M6 (`PROOF.md` L33, L229 & `TARGET.md` hashes):** `PROOF.md` L33 says *"Matching Day 2010, pp. 2–3, Verbatim"* while paraphrasing and adding p. 5 notation ($\tau' < \tau$, $\tau_1 \mid \tau_2$) plus $\mathrm{bin}(n)$ and explicit subscripts $U_D, U_S, U_K$. `PROOF.md` omits a standalone `Scope and Non-Claims` heading (present in `TARGET.md` L48–L53), and `TARGET.md` omits the SHA-256 hashes of `PROOF.md` and `verify.py` (listing only `vor_sha256`).
- **M7 (`verify.py` L29, L323–L475):** `ast_self_audit` bans `float` constants but not `complex` constants or `float()`/`complex()` calls (none are used). In `check_live_f1_trace`, the simulated adversary never pre-seeds $B_n$ entries or inserts later shorter codes for already-answered strings (both exercised in our independent `clean_room.py` above).

---

## 7. Bounded Prior-Art Check & Non-Claims

### 7.1 Bounded Prior-Art / Synonym-Shift Sweep

No prior proof or refutation improving Day's bounds on $K_M^S(\sigma) - K_M^D(\sigma)$ was found in this bounded audit:

- Local `tools/novelty_grep.py` for `"process complexity"`, `"cjtcs"`, `"K_M^S"`, `"Adam R. Day"`: 0 matching hits for Day (only unrelated `cjtcs` targets).
- arXiv API queries for `all:"process complexity" AND all:Schnorr` (0 hits) and `all:"strict process complexity" OR all:"strict process machine"` (0 hits).
- CJTCS article page `cjtcs.cs.uchicago.edu/articles/2010/4/contents.html`: no errata or addenda.
- Targeted web searches covering *"On Process Complexity"* (Adam R. Day, CATS 2009 / CJTCS 2010), `"strict process complexity"`, `"strict process machine"`, `"Km^S"` / `"K_M^S"`, Day's 2011 PhD thesis *Randomness and Computability* (Victoria University of Wellington, Ch. 3), and Day's 2011 *Trans. AMS* paper *"Increasing the gap between descriptional complexity and algorithmic probability"*:
  - Confirmed Day (2011, *Trans. AMS*) improves the gap between *monotone* complexity and *a priori* probability (Gács's theorem, to $(1 - \varepsilon)\log\log l(x)$), which is a **different** pair of complexities from $K_M^S - K_M^D$.
  - No subsequent paper found improving $K_M^S - K_M^D$ beyond Day (2010, Theorem 2.5).

### 7.2 Unresolved Residuals & Non-Claims (Priority Inputs for Gate 3)

Because of rate limits, an anti-bot gate, and uninspected full texts, the following were **not** verified in this audit and **must** be prioritized in Gate 3 (which must remain disjoint from `watch-3`) before any publication:

1. **Adam R. Day (2011) PhD thesis** (*Randomness and Computability*, Victoria University of Wellington, Chapter 3): **highest-priority residual** — verify directly whether Day tightened Theorem 2.5 or closed the $K_M^S - K_M^D$ open question in his thesis (full PDF not retrieved; `openaccess.wgtn.ac.nz` search returned no direct hit, though `vuw.ac.nz` references Ch. 3).
2. **Semantic Scholar & OpenAlex citation lists** for both Day (CATS 2009) and Day (CJTCS 2010, `doi:10.4086/cjtcs.2010.004`): both APIs returned `429` rate-limit / daily-budget exhaustion during this session. (CJTCS DOIs often have incomplete citation linkage in Crossref/OpenCitations, so title-based citer inspection on Google Scholar / S2 / OA is important.)
3. **DBLP API:** Returned an Anubis proof-of-work anti-bot page; stopped immediately without bypassing.
4. **Monographs & papers not inspected directly:** Downey–Hirschfeldt (2010, *Algorithmic Randomness and Complexity*), Shen–Uspensky–Vereshchagin (2017, *Kolmogorov Complexity and Algorithmic Randomness*), Li–Vitányi (4th ed., 2019), Day (2011, *Trans. AMS*) full text, and CATS 2009 proceedings VoR.
5. **Non-claims:**
   - The exact leading constant $c^* \in [\frac{1}{2}, 1]$ in $\sup_{|\sigma| \le n}(K_M^S(\sigma) - K_M^D(\sigma)) = (c^* + o(1))\log_2 n$ is **not** determined (properly disclosed in `TARGET.md` L51 and `PROOF.md` L231).
   - This audit does **not** certify global novelty against the uninspected residuals above; a `PASS` here certifies source fidelity, mathematical soundness of `PROOF.md`, and correctness of `verify.py`.
   - This proof is **not** formalized in Lean/Coq and is **not** externally peer-reviewed.
