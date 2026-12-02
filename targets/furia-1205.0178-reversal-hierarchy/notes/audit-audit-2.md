# Blind Gate 3 Adversarial Audit — `furia-1205.0178-reversal-hierarchy`

- **Auditor:** `audit-2` (Pro, independent blind audit; `notes/check-check-2.md` intentionally left **unread** throughout)
- **Target:** `targets/furia-1205.0178-reversal-hierarchy/` — Carlo A. Furia, *"A Survey of Multi-Tape Automata"*, `arXiv:1205.0178v1` (`automatic.tex`, Def. 1–2 `L258–310`, §5.1.3 `L755–760`, §5.1.6 `L840–848`).
- **Verdict:** **PASS (`0` blocking defects; `3` minor non-blocking editorial nits documented below)**

---

## 1. Primary Source & Exact-Model Fidelity (`arXiv:1205.0178v1`)

Audited verbatim against `tools/.arxiv_cache/eprint/1205.0178/automatic.tex` (`L200–360`, `L680–920`):

- **Open Problem Statement (`automatic.tex L755–760`):** Verbatim match: *"In particular, it is unknown whether the inclusions $\mathrm{DFA}(n,\infty,r) \subseteq \mathrm{DFA}(n,\infty,r+1)$ and $\mathrm{NFA}(n,\infty,r) \subseteq \mathrm{NFA}(n,\infty,r+1)$ are strict for every $r$."* Furia explicitly notes Chan's unary NFA collapse (`L759`), so a separation requires a binary alphabet $\Sigma = \{0, 1\}$, and multi-tape $n \ge 2$ (for $n = 1$, 2-way automata recognize only regular languages).
- **Reversal-bounded semantics (`automatic.tex L298`):** *"if **every run of $A$, accepting or not**, is such that any head never inverts its direction of motion more than $r$ times."* Crucial consequence verified: any valid transition-by-transition run of $M \in \mathrm{NFA}(n,\infty,r)$ ending in an accepting configuration automatically respects the $r$-reversal bound (otherwise $M$ would violate `L298`), so the spliced run in Proposition 2 immediately witnesses $\tilde{w} \in L(M)$ without needing an extra reversal-count argument on the spliced trajectory.
- **Dual acceptance conventions (`L284` vs `L843–845`):**
  - Literal `L284` requires every head to halt on $\rmk$. Under this rule, Furia's own claim $L_\rho = \{\langle x, \mathrm{rev}(x)\rangle\} \in \mathrm{DFA}(n,\infty,1)$ (`L843–845`) cannot hold because `Theorem 2` shows $\mathrm{DFA}(n,\infty,1) = \mathrm{DFA}(n,\infty,0)$ and $L_\rho \notin \mathrm{NFA}(n,\infty,0)$ (standard 1-way crossing argument on $x = uv$).
  - Standard two-way acceptance in $q \in F$ (e.g., at $\{\lmk, \rmk\}$ or arbitrary positions, consistent with `L843–845`) yields strict separation at **every** $r \ge 0$ (`Theorem 1`), while literal `L284` yields exact odd-even collapse $\mathrm{DFA}(n,\infty,2k) = \mathrm{DFA}(n,\infty,2k+1)$ and $\mathrm{NFA}(n,\infty,2k) = \mathrm{NFA}(n,\infty,2k+1)$ with strict even jumps (`Theorem 2`). Addressing both conventions completely eliminates any model ambiguity.
- **Note on `L727`:** Confirmed `automatic.tex L727` has an authorial macro typo writing `\nfa{2,\infty, m-2}` instead of `\nfa{2,\infty, \rb{m-2}}` for Chan's rewind theorem (clarified by `L725–726` and `L755–760`).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### (a) Witness Languages & Encoding (`Lemma 1`, `PROOF.md L21–32`)
- Block encoding $e(0) = 010$, $e(1) = 101$, delimiter $d = 111$:
  - Both codewords are palindromes, so $e(x^R) = (e(x))^R$ for all $x \in \{0, 1\}^*$.
  - Maximal consecutive $1$-runs in $e(x)$ have length $\le 2$, so `111` never occurs as a substring of $e(x)$, making the `111`-block decomposition of Tape 1 unique and $e$ injective.
  - $L_m^{(n)}$ lies strictly over the binary alphabet $\Sigma = \{0, 1\}$ for all $m \ge 1, n \ge 2$. **Airtight.**

### (b) Upper Bound: $L_m^{(n)} \in \mathrm{DFA}(n, \infty, m - 1)$ (`Proposition 1`, `PROOF.md L38–48`)
- Explicit finite-state deterministic machine $A_m$:
  - From $\lmk^n$, steps all $n$ heads $+1$, verifies Tapes $3,\dots,n$ are on $\rmk$ (stationary thereafter, `0` reversals) and Head 2 is on $\{0, 1\}$ ($x \neq \epsilon$).
  - Scans Block $j$ ($j = 1, \dots, m$) on Tape 1 rightward ($+1$, `0` reversals total) in lockstep with Head 2 moving $+1$ (odd $j$) or $-1$ (even $j$), tracking phase $p \in \{0, 1, 2\}$ and codeword in $\{010, 101\}$, checking `111` delimiters while Head 2 waits on $\rmk$ (after odd $j$) or $\lmk$ (after even $j$).
  - Any mismatch enters a stationary rejecting sink (`0` movement). Thus on **every** run (accepting or not), Head 1 and Heads $3,\dots,n$ make `0` reversals and Head 2 makes at most $m - 1$ reversals.
  - When $m$ is odd, accepting halts on $\rmk^n$ (satisfying literal `L284` as well as standard acceptance). **Airtight.**

### (c) Lower Bound: $L_m^{(n)} \notin \mathrm{NFA}(n, \infty, m - 2)$ (`Proposition 2`, `PROOF.md L55–98`)
- **Monotone decomposition & forbidden set $C(x)$ (`L63–73`):**
  - Head 1 makes $\le r = m - 2$ reversals, partitioning $\{0, \dots, T\}$ into $k_1 \le m - 1$ monotone intervals $J_1, \dots, J_{k_1}$ (disjoint intervals split at turnaround steps). Each $T_{c,i} = \{t \in J_c : p_1(t) \in I_i\}$ is a single contiguous interval $[t_{c,i}^{\mathrm{in}}, t_{c,i}^{\mathrm{out}}]$ (or empty).
  - $C(x)$ collects $p_2(t_{c,i}^{\mathrm{in}}), p_2(t_{c,i}^{\mathrm{out}})$ plus $\{0, 3N+1\}$, so $|C(x) \cap \{1,\dots,3N\}| \le 2m(m-1)$.
  - Removing $\le 2m(m-1)$ indices from $\{1,\dots,3N\}$ yields a contiguous $C(x)$-free interval $S$ of length $\ge S_{\min}(N) := \lfloor (3N - 2m(m-1)) / (2m(m-1) + 1) \rfloor$; snapping both ends to $3$-bit codeword boundaries loses at most $2 + 2 = 4$ positions, giving $B^* = [L, R] \subseteq \{1,\dots,N\}$ of length $\ge \ell(N) := \lfloor (S_{\min}(N) - 4) / 3 \rfloor = \Omega(N/m^2)$ with $e(B^*) \cap C(x) = \emptyset$.
- **Missed-block Claim (`L75–77`):**
  - Head 2's $\le m - 2$ reversals partition $\{0,\dots,T\}$ into $s \le m - 1$ monotone intervals $P_a$, yielding contiguous intervals $U_a = \{t \in P_a : p_2(t) \in e(B^*)\}$.
  - If $p_1(t)$ entered or exited any block $I_i$ between consecutive timestamps $t, t+1 \in U_a$, then either $t + 1 = t_{c,i}^{\mathrm{in}}$ or $t = t_{c,i}^{\mathrm{out}}$ for the Head-1 interval $J_c$ containing the interior timestamp, forcing $p_2(t)$ or $p_2(t+1)$ into $C(x)$ — contradicting $e(B^*) \cap C(x) = \emptyset$.
  - Hence each $U_a$ visits at most one block $I_{i_a}$; since $s \le m - 1 < m$, Pigeonhole gives $i^* \in \{1,\dots,m\}$ such that $p_1(t) \in I_{i^*} \implies p_2(t) \notin e(B^*)$ for all $t \in [0, T]$. **Airtight.**
- **Maximal contiguous visit merging & post-exit splicing (`L79–98`):**
  - Merging non-empty $T_{c,i^*}$ into maximal contiguous visits $V_v = [t_v^{\mathrm{in}}, t_v^{\mathrm{out}}]$ ($0 \le k \le m - 1$) ensures $t_1^{\mathrm{in}} \ge 1$ (since $p_1(0) = 0 \notin I_{i^*}$), $t_v^{\mathrm{out}} + 1 < t_{v+1}^{\mathrm{in}}$ for all $v < k$, and $p_2(t_v^{\mathrm{in}}), p_2(t_v^{\mathrm{out}}) \notin e(B^*)$.
  - Setting $t_v^{\mathrm{out}^*} := \min(t_v^{\mathrm{out}} + 1, T)$:
    - For $t_v^{\mathrm{out}} < T$, maximality gives $p_1(t_v^{\mathrm{out}^*}) \notin I_{i^*}$, while the exit transition $t_v^{\mathrm{out}} \to t_v^{\mathrm{out}} + 1$ reads Tape 1 inside $I_{i^*}$ and Tape 2 outside $e(B^*)$.
    - For $t_v^{\mathrm{out}} = T$, $p_1(t_v^{\mathrm{out}^*}) = p_1(T) \in I_{i^*}$, uniquely distinguishing halting inside $I_{i^*}$ vs outside $I_{i^*}$.
    - The intervals $[t_v^{\mathrm{in}}, t_v^{\mathrm{out}^*}]$ remain pairwise disjoint (even when $t_v^{\mathrm{out}^*} = t_{v+1}^{\mathrm{in}} - 1$, a 1-step excursion outside $I_{i^*}$).
  - **Pigeonhole counting (`L81–93`):** Grouping $2^N$ strings by $(i^*, L)$ ($\le mN$ choices) and outside bits $x_{\mathrm{out}}$ ($2^{N-\ell}$ choices) leaves $\ge 2^\ell / (mN)$ inner strings $u \in \{0,1\}^\ell$. With $K_{\mathrm{cfg}} = |Q| (L_1 + 2)(3N + 2) 2^{n-2}$, the number of boundary signatures over $k \in \{0,\dots,m-1\}$ is $\sum_{k=0}^{m-1} K_{\mathrm{cfg}}^{2k} \le m \cdot K_{\mathrm{cfg}}^{2(m-1)} = \mathrm{poly}(N) < 2^\ell / (mN)$ for large $N$, yielding distinct $u \neq u'$ with identical $(i^*, L, R, z, k)$ and all $2k$ configurations $\chi_{t_v^{\mathrm{in}}}, \chi_{t_v^{\mathrm{out}^*}}$.
  - **Hybrid input & splice (`L95–98`):** Replacing Block $i^*$ of $w(x(u))$ by $e(x(u')_{i^*})$ gives $\tilde{w} \notin L_m^{(n)}$ (by Lemma 1 injectivity and `111`-freeness). All edge cases verified ($k = 0$; $t_k^{\mathrm{out}} < T$; $t_k^{\mathrm{out}} = T$ including 1-timestamp final visit $a'_k = b'_k = T_{u'}$; 1-step gap $t_v^{\mathrm{out}^*} = t_{v+1}^{\mathrm{in}} - 1$): every complementary transition from $\rho(x(u))$ reads Tape 1 outside $I_{i^*}$ (where $\tilde{w} = w(x(u))$), every spliced transition from $\rho(x(u'))$ reads Tape 1 inside $I_{i^*}$ and Tape 2 outside $e(B^*)$ (where $\tilde{w} = w(x(u'))$), and start/end configurations are preserved. **Airtight.**

### (d) Theorems 1 & 2 (`PROOF.md L102–105`)
- **Theorem 1:** Immediate from Propositions 1–2 at $m = r + 2$ and $\mathrm{DFA}(n,\infty,\cdot) \subseteq \mathrm{NFA}(n,\infty,\cdot)$.
- **Theorem 2:** Under literal `L284`, every head starts at $0$ ($\lmk$, first nonzero move must be $+1$) and ends at $|w_k| + 1 \ge 1$ ($\rmk$, last nonzero move must be $+1$), forcing an even reversal count per head on every accepting run. State-augmentation tracking `(last_dir_i, rev_i)` and redirecting any $(2k+1)$-st reversal to a stationary rejecting sink (`0^n` move) preserves determinism, enforces $\le 2k$ reversals on **all** runs (accepting or not), and preserves all accepting runs under `L284`. Strict even jumps follow from Propositions 1–2 at odd $m = 2k + 3$ (halting on $\rmk^n$). **Airtight.**

### Non-Blocking Editorial Nits (Zero Mathematical Impact)
1. `PROOF.md L63`: writes *"maximal time intervals $J_1, \dots, J_{k_1}$"* for a partition of $[0, T]$; strictly, partitioning disjointly splits at turnaround timestamps $J_c = [\tau_{c-1}, \tau_c - 1]$ (whereas maximal monotone intervals share turnaround endpoints; both give $|C(x)| \le 2m(m-1) + 2$ and identical Claim/splice validity).
2. `PROOF.md L72`: writes $\ell(N) := \lfloor (|S| - 4) / 3 \rfloor$; unambiguously denotes the $x$-independent threshold $\lfloor (S_{\min}(N) - 4) / 3 \rfloor$ (as used in `L81` and `verify.py L210–211`).
3. `PROOF.md L96`: writes *"Block $i^*$ differs from $e(x(u))$ (or $e(x(u)^R)$) inside $[L, R]$"* — for even $i^*$, the differing bits in $e(x(u)^R)$ lie in the reversal-image $[N + 1 - R, N + 1 - L]$ (construction `L95` replaces the entire Block $i^*$, so $\tilde{w} \notin L_m^{(n)}$ and the splice are unaffected).

---

## 3. Direct Verifier Execution, AST Purity & Independent Stress Tests

| Script / Check | Exit | AST Purity (`floats`, `divs`, `fcalls`, `rands`) | Results |
|---|---:|---|---|
| [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/furia-1205.0178-reversal-hierarchy/verify.py) | `0` | `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (`fdivs=[210, 211]`) | Suites `0–3` PASS (`ALL VERIFICATION SUITES PASS: FURIA_1205_0178_REVERSAL_HIERARCHY_PASS`). |
| [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/furia-1205.0178-reversal-hierarchy/notes/indep_check_check-2.py) | `0` | `floats=[]`, `divs=[]`, `fdivs=[]`, `fcalls=[]`, `rands=[]` | All 3 independent checks PASS (Proposition 1 $A_m$ $m=1..4$, Theorem 2 parity, splice boundary check). |
| Independent `audit-2` stress tests | `0` | N/A (ephemeral run; `__pycache__` cleaned) | (1) Exhaustively tested `verify.simulate_Am` on all `46,050` binary pairs $(m, t_1, t_2)$ ($m \in \{1, 2\}$, $|t_2| \le 3$, $|t_1| \le 9$ or $10$): `0` false positives/negatives, exact reversal bounds, $\rmk^2$ halting for $m=1$. (2) Verified Theorem 2 trajectory parity & final nonzero move $+1$ across $L = 1..4$, steps $1..7$. (3) Verified constructive splice continuity across 1-step gap ($t_1^{\mathrm{out}^*} = t_2^{\mathrm{in}} - 1$), reversal inside $I_{i^*}$, and halting inside $I_{i^*}$. |

---

## 4. 2012–2026 Novelty Verification & `RESULTS.md` Disclosures

- Independently verified via web search and primary literature cross-checks (`notes/watch-3-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `notes/lit-check.md`):
  - **Chan (1980 PhD / STOC 1981 / MST 1987)** proved only the **rewind** hierarchy (via $L_{0/1,m}$, which is in $\mathrm{DFA}(2,\infty,1)$ with 1 reversal) and unary reversal-bounded NFA collapse.
  - **Guillon (2016 PhD thesis, p. 142 fn. 2)** cites Furia (`1205.0178`) noting 2-way multi-tape dynamics remain difficult to capture; **Ibarra–Tran (2012)**, **Löding–Spinrath (2017/2019)**, and **Bergsträßer–Ganardi (LICS 2023)** address synchronous membership (`L581`), not `L755–760`.
  - No prior resolution of `arXiv:1205.0178v1 L755–760` found through Dec 2026.
- **Required `RESULTS.md` disclosures:** Label explicitly as internal automated verification (not peer review); note `arXiv:1205.0178v1` has no separate journal VoR; note both acceptance conventions (`Theorem 1` standard two-way acceptance matching `L843–845`, `Theorem 2` literal `L284` $\rmk$-only acceptance causing odd-even collapse); disclose API rate limits (`OpenAlex 429`, `arXiv API 403`, `DBLP 500`) and unbypassed paywalled classical 1974–1988 VoR PDFs.
