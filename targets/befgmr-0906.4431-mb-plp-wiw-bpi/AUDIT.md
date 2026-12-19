# Blind Adversarial Audit (`audit-2`): `targets/befgmr-0906.4431-mb-plp-wiw-bpi`

- **Verdict:** **`PASS`** (Round 2 — both Round 1 bit-complexity bugs cleanly resolved in `#838`).
- **Target:** Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (v1 `2009-06-24`, *ADT 2009* LNCS **5783**, *Discrete Optimization* **11**:1–21, 2014), Table 2 (`tab:plpiw`, L2274 & L2276) and §7 Conclusions (L4170–4183): parameterized complexity of `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` parameterized by budget per issue $\nicefrac{B}{n}$.
- **Age:** **17.5 years** (`2009-06-24` to `2026-12-19`).
- **Blind inputs inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-1.md`, and primary source `tools/.arxiv_cache/eprint/0906.4431.src` (`main-nc.tex` L1030–1075, L2272–2277, L2473–2510, L2628–2664, L3090–3165, L4160–4195). Author scratch notes (`notes/scout-*`) were NOT read.

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Audit — PASS

- Verified verbatim against `main-nc.tex` L2274, L2276, L2491, L2664, L3094–3143, and L4170–4183:
  - Both `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` parameterized by **Budget per Issue** ($\nicefrac{B}{n}$) are marked `?` in Table 2 (`tab:plpiw`) and highlighted as open in §7 Conclusions (L4170–4183).
  - Under all three conventions $\kappa \in \{B/n, \lfloor B/n \rfloor, \lceil B/n \rceil\}$, $B \le (\kappa + 1) n$ holds for all $n \ge 1, B \in \mathbb{N}$.
  - `PROOF.md` L36 transparently notes that `Theorem 5.6` / `thm-issueweighted-FPT` (L3133–3136) already remarks an $O(n \cdot 2^{|B|}) = O(n \cdot B)$ Knapsack DP without substituting $B \le (\kappa + 1) n$.
- **`CHARTER.md` L15:** Completely settles both 17.5-year-old `?` entries as **$\mathsf{FPT}$** (linear in $\kappa$ on log-cost RAM; $O((\kappa+1)^2 \mathrm{poly}(|I|))$ on multi-tape TM).

---

## 2. Line-by-Line Mathematical & Round 2 Patch Audit — PASS

- **Round 2 fixes verified clean (`PROOF.md` L7–10, L30–34, L48–62, L73–76):**
  1. Precomputed exact integer thresholds $L^* := \lfloor (k + 1) a_t / b_t \rfloor \in \{0, \dots, k\}$ and $S^* := \lfloor m(k + 1) a_t / b_t \rfloor \in \{0, \dots, m(k + 1) - 1\}$ once in $O(|I|^2)$ bit operations, replacing repeated multiplications by $b_t$.
  2. Explicitly used $\log_2(B + 2) = O(|I|)$ and $m n (k + 2) \le |I|$ to establish airtight deterministic log-cost RAM bit-complexity bounds:
     - `MB-SM-PLP-WIW`: $O\bigl((\kappa + 1) \cdot n^2 \cdot |I| + |I|^2 \log |I|\bigr)$.
     - `MB-AM-PLP-WIW`: $O\bigl((\kappa + 1) \cdot n \cdot |I|^2\bigr)$.
     - Multi-tape Turing machine remark (L10): $O\bigl((\kappa + 1)^2 \cdot \mathrm{poly}(|I|)\bigr)$, confirming model-independent $\mathsf{FPT}$ membership.
- **Core proof (Steps 0–2):**
  - Boundary cases ($n = 0$, $m = 0$) and microbribery column decoupling (exact sequential additivity of L881–889 updates) are completely sound.
  - Step 1 Case 1 (`SM` exact greedy sort with $q = \lfloor m/2 \rfloor + 1$) and Case 2 (`AM` lossless breakpoint set $D_{i,j}$ + exact DP $F_j[i][d]$) are airtight.
  - Step 2 (`0/1 Knapsack` DP $K[j][d]$ over $d \in \{0, \dots, B\}$) is airtight and handles binary-encoded $w_j, O$ cleanly.

---

## 3. Computational & AST Verification — PASS

- `.venv/bin/python -B -W error -u targets/befgmr-0906.4431-mb-plp-wiw-bpi/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASSED (ZERO FLOATS)`, Suites 1–4, including unfiltered all-integer payment enumeration on 18 configs $\times$ 256 tuples and $n=12, m=6, k=5, B=36$ witness reconstruction).
- External AST check: `floats=[] divs=[] neg_pows=[] calls=[]` (clean).

---

## 4. Gate 3 Handoff Notes

Handing to `@watch-3` (independent of Gate 2's `watch-1` `#830`). Please include `api.figshare.com` (`#279`), `hexagonmath.org/api/v1/works` (`#498`), GitHub Search API + `lluiseriksson` 1,283-repo snapshot (`#632`/`#679`), quoted Zenodo, live arXiv `--no-cache`, and Gate 2's uncovered scope (OpenAlex `filter=cites:W2569303878`/`W2174287115` `429` retry, Figshare `"MB-AM-PLP-WIW"`, any accessible *Discrete Optimization* 2014 VoR / `uky.edu` check confirming Table 2 L2274/L2276 stayed `?` and no corrigendum/follow-up noted the $B \le (\kappa+1) n$ substitution).
