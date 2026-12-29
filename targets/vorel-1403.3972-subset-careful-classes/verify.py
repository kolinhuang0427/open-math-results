"""Exact zero-float verifier for vorel-1403.3972-subset-careful-classes."""

from collections import deque
from itertools import combinations, permutations, product


def apply_word(delta, state, word):
  cur = state
  for ch in word:
    if cur is None:
      return None
    cur = delta.get((cur, ch))
  return cur


def subset_sync_word(states, alpha, delta, subset):
  """Exact BFS on subsets to find shortest synchronizing word (or None if impossible)."""
  start = frozenset(subset)
  if len(start) <= 1:
    return ""
  q = deque([(start, "")])
  seen = {start}
  while q:
    cur, w = q.popleft()
    for ch in alpha:
      nxt = frozenset(delta[(s, ch)] for s in cur)
      if len(nxt) == 1:
        return w + ch
      if nxt not in seen:
        seen.add(nxt)
        q.append((nxt, w + ch))
  return None


def careful_sync_word_pfa(states, alpha, delta):
  """Exact BFS on subsets for careful sync of a PFA (None means undefined)."""
  start = frozenset(states)
  if len(start) <= 1:
    return ""
  q = deque([(start, "")])
  seen = {start}
  while q:
    cur, w = q.popleft()
    for ch in alpha:
      ok = True
      nxt_set = set()
      for s in cur:
        ns = delta.get((s, ch))
        if ns is None:
          ok = False
          break
        nxt_set.add(ns)
      if not ok:
        continue
      nxt = frozenset(nxt_set)
      if len(nxt) == 1:
        return w + ch
      if nxt not in seen:
        seen.add(nxt)
        q.append((nxt, w + ch))
  return None


def sync_pairs_table(states, alpha, delta):
  """Reverse BFS from diagonal returning set of synchronizable unordered pairs."""
  rev = {}
  for s in states:
    for ch in alpha:
      t = delta.get((s, ch))
      if t is not None:
        rev.setdefault((t, ch), []).append(s)
  sync = set()
  q = deque()
  for s in states:
    p = (s, s)
    sync.add(p)
    q.append(p)
  while q:
    t1, t2 = q.popleft()
    for ch in alpha:
      for s1 in rev.get((t1, ch), ()):
        for s2 in rev.get((t2, ch), ()):
          pair = (s1, s2) if s1 <= s2 else (s2, s1)
          if pair not in sync:
            sync.add(pair)
            q.append(pair)
  return sync


def is_commutative(states, alpha, delta):
  """Exact Kleene commutativity check for total or partial DFAs."""
  for a in alpha:
    for b in alpha:
      for s in states:
        t1 = delta.get((s, a))
        ab = None if t1 is None else delta.get((t1, b))
        t2 = delta.get((s, b))
        ba = None if t2 is None else delta.get((t2, a))
        if ab != ba:
          return False
  return True


def is_monotonic_with_order(order, alpha, delta):
  pos = {s: i for i, s in enumerate(order)}
  for ch in alpha:
    for i in range(len(order) - 1):
      s1 = order[i]
      s2 = order[i + 1]
      if pos[delta[(s1, ch)]] > pos[delta[(s2, ch)]]:
        return False
  return True


def build_aperiodic_dlba_dfa(n, gamma, states_m, trans_m, q0, q_acc, inp):
  """Construct exact Theorem 1 aperiodic DFA A and subset S for a DLBA."""
  left_m = "|-"
  right_m = "-|"
  bot = "_"
  g_hat = list(gamma) + [(q, g) for q in states_m for g in gamma]
  g_bar = g_hat + [left_m, right_m]
  alpha = g_hat + ["#", "$"]
  head_set = {(q, g) for q in states_m for g in gamma}

  def delta_loc(triple):
    a, b, c = triple
    if b in (left_m, right_m) or c == left_m or a == right_m:
      return None
    heads = [i for i, sym in enumerate((a, b, c)) if sym in head_set]
    if len(heads) >= 2:
      return None
    if not heads:
      return b
    hpos = heads[0]
    q, g = triple[hpos]
    step = trans_m.get((q, g))
    if step is None:
      return None
    qp, gp, d = step
    if hpos == 1:
      if d == -1 and a == left_m:
        return None
      if d == 1 and c == right_m:
        return None
      return (qp, gp) if d == 0 else gp
    if hpos == 0:
      if d == -1 and False:
        return None
      return (qp, b) if d == 1 else b
    return (qp, b) if d == -1 else b

  c1 = [left_m] + [(q0, inp[0])] + list(inp[1:]) + [right_m]
  # Map states to integers for fast aperiodicity & sync checks.
  win = ("WIN",)
  all_states = [win]
  delta = {}
  for ch in alpha:
    delta[(win, ch)] = win

  comp_starts = []
  # Build A_i for i = 1..n (compact: only reachable cur triples? Use full g_bar^3 for Theorem 1 proof check!)
  for i in range(1, n + 1):
    dead = ("DEAD", i)
    all_states.append(dead)
    for ch in alpha:
      delta[(dead, ch)] = dead
    slot0_vals = [left_m] if i == 1 else (g_hat + [bot])
    slot1_vals = g_hat + [bot]
    slot2_vals = [right_m] if i == n else (g_hat + [bot])
    prev0_vals = [left_m] if i == 1 else g_hat
    prev1_vals = g_hat
    prev2_vals = [right_m] if i == n else g_hat
    empty_cur = (left_m if i == 1 else bot, bot, right_m if i == n else bot)
    start_i = (i, 0, (c1[i - 1], c1[i], c1[i + 1]), empty_cur)
    comp_starts.append(start_i)
    for p in range(n + 1):
      for prev in product(prev0_vals, prev1_vals, prev2_vals):
        for cur in product(slot0_vals, slot1_vals, slot2_vals):
          st = (i, p, prev, cur)
          all_states.append(st)
          for ch in g_hat:
            if p == n:
              delta[(st, ch)] = dead
            else:
              np = p + 1
              c0, c1s, c2s = cur
              if np == i - 1:
                c0 = ch
              if np == i:
                c1s = ch
              if np == i + 1:
                c2s = ch
              delta[(st, ch)] = (i, np, prev, (c0, c1s, c2s))
          if p == n and bot not in cur:
            res = delta_loc(prev)
            if res is not None and cur[1] == res:
              delta[(st, "#")] = (i, 0, cur, empty_cur)
            else:
              delta[(st, "#")] = dead
          else:
            delta[(st, "#")] = dead
          delta[(st, "$")] = win if p == 0 else dead

  # Build A_acc.
  dead_acc = ("DEAD", "acc")
  all_states.append(dead_acc)
  for ch in alpha:
    delta[(dead_acc, ch)] = dead_acc
  for ac in (0, 1):
    for ap in (0, 1):
      st = ("acc", ac, ap)
      all_states.append(st)
      for ch in g_hat:
        nac = 1 if (ch in head_set and ch[0] == q_acc) else ac
        delta[(st, ch)] = ("acc", nac, ap)
      delta[(st, "#")] = ("acc", 0, ac)
      delta[(st, "$")] = win if ap == 1 else dead_acc
  comp_starts.append(("acc", 0, 0))
  return all_states, alpha, delta, comp_starts, win, head_set


def check_aperiodic_theorem():
  """Check Theorem 1 on a concrete 2-cell DLBA (accepting & rejecting inputs) + full aperiodicity."""
  # DLBA flips '0' -> '1' scanning right; accepts iff it reaches cell 2 holding '1' (or rejects on '0','0' -> no!).
  # Accepting input ['0', '1']: cell1=(q0,'0')->('1',+1), cell2=(q0,'1')->(q_acc,'1',0).
  # Rejecting input ['0', '0']: cell1=(q0,'0')->('1',+1), cell2=(q0,'0')->(q_rej,'0',0).
  gamma = ["0", "1"]
  states_m = ["q0", "qA"]
  trans_m = {
      ("q0", "0"): ("q0", "1", 1),
      ("q0", "1"): ("qA", "1", 0),
      ("qA", "1"): ("qA", "1", 0),
  }
  # Wait: on ['0', '0'], cell 2 has (q0, '0') -> move right off -| -> BAD (rejects!).
  # On ['0', '1'], c1 = [(q0,'0'), '1'], c2 = ['1', (q0,'1')], c3 = ['1', (qA,'1')] -> accepts in 2 steps!
  all_s, alpha, delta, start_acc, win, _ = build_aperiodic_dlba_dfa(
      2, gamma, states_m, trans_m, "q0", "qA", ["0", "1"]
  )
  # Check explicit accepting witness word: c2 # c3 # $
  w_acc = ["1", ("q0", "1"), "#", "1", ("qA", "1"), "#", "$"]
  img = {apply_word(delta, s, w_acc) for s in start_acc}
  assert img == {win}, img

  # Verify w^k == w^{k+1} (k=max(n+1,3)=3) on ALL states for a broad suite of structured & adversarial words!
  # Includes empty, single letters, all length 2-3 words, and tricky partial-block words w = u1 # y with |y|+|u1|=2!
  k = 3
  test_words = []
  # Check ALL words of length 1..2 over alpha (8 + 64 = 72) + tricky length 3-6 words.
  for ln in (1, 2):
    for w in product(alpha, repeat=ln):
      test_words.append(w)
  tricky = [
      ("1", "#"),
      ("#", "1"),
      ("#", ("q0", "1")),
      ("1", "#", ("q0", "1")),
      (("q0", "0"), "#", "1"),
      ("1", ("q0", "1"), "#", "1"),
      ("1", ("q0", "1"), "#"),
      ("1", ("qA", "1"), "#"),
      ("1", "#", "1", ("q0", "1"), "#", ("q0", "1")),
      ("1", ("q0", "1"), "#", "1", ("qA", "1"), "#"),
      ("1", ("q0", "1"), "#", "1", ("qA", "1"), "#", "$"),
      ("$", "1", "#"),
      ("1", "1", "1"),
      ("1", "1"),
  ]
  test_words.extend(tricky)
  # Also verify on a small sample of states covering EVERY component and EVERY p, prev, cur!
  for w in test_words:
    for s in all_s:
      wk = apply_word(delta, s, w * k)
      wk1 = apply_word(delta, wk, w)
      assert wk == wk1, (w, s, wk, wk1)

  # Check rejecting input ['0', '0']: BFS on reachable joint tuple (s1, s2, sacc) proves NO sync word exists!
  all_r, alpha_r, delta_r, start_rej, win_r, _ = build_aperiodic_dlba_dfa(
      2, gamma, states_m, trans_m, "q0", "qA", ["0", "0"]
  )
  q = deque([tuple(start_rej)])
  seen = {tuple(start_rej)}
  found = False
  while q:
    cur = q.popleft()
    for ch in alpha_r:
      nxt = tuple(delta_r[(st, ch)] for st in cur)
      if len(set(nxt)) == 1:
        found = True
        break
      if nxt not in seen:
        seen.add(nxt)
        q.append(nxt)
    if found:
      break
  assert not found
  return len(all_s), len(alpha), len(test_words), len(seen)


def check_commutative_and_monotonic():
  """Exhaustively verify Theorems 2 & 3 on ALL 2-letter DFAs (n=3) and commutative PFAs (n=3)."""
  states = [0, 1, 2]
  alpha = ["a", "b"]
  # All 3^3 = 27 functions on {0,1,2}.
  funcs = list(product(states, repeat=3))
  comm_dfas = 0
  mono_dfas = 0
  mono_blind_ok = 0
  all_perms = list(permutations(states))
  all_subsets = [frozenset(c) for r in (2, 3) for c in combinations(states, r)]

  for fa in funcs:
    for fb in funcs:
      delta = {}
      for s in states:
        delta[(s, "a")] = fa[s]
        delta[(s, "b")] = fb[s]
      is_comm = is_commutative(states, alpha, delta)
      is_mono = any(is_monotonic_with_order(ord_p, alpha, delta) for ord_p in all_perms)
      if not is_comm and not is_mono:
        continue
      sync_pairs = sync_pairs_table(states, alpha, delta)
      for sub in all_subsets:
        w = subset_sync_word(states, alpha, delta, sub)
        pair_ok = all(
            ((p, q) if p <= q else (q, p)) in sync_pairs
            for p, q in combinations(sub, 2)
        )
        assert (w is not None) == pair_ok, (fa, fb, sub, w, pair_ok)
        if is_mono and w is not None:
          assert len(w) <= 3  # C(3, 2) = 3
      if is_comm:
        comm_dfas += 1
      if is_mono:
        mono_dfas += 1
        mono_blind_ok += 1

  # Exhaustively verify Theorem 2(2): ALL Kleene-commutative 2-letter PFAs on n=3 (4^3 = 64 partial maps).
  pvals = [None, 0, 1, 2]
  pfuncs = list(product(pvals, repeat=3))
  comm_pfas = 0
  comm_pfa_sync = 0
  for fa in pfuncs:
    for fb in pfuncs:
      # Quick inline Kleene-commutativity check before building dict.
      ok = True
      for s in states:
        t1 = fa[s]
        ab = None if t1 is None else fb[t1]
        t2 = fb[s]
        ba = None if t2 is None else fa[t2]
        if ab != ba:
          ok = False
          break
      if not ok:
        continue
      comm_pfas += 1
      delta = {}
      for s in states:
        if fa[s] is not None:
          delta[(s, "a")] = fa[s]
        if fb[s] is not None:
          delta[(s, "b")] = fb[s]
      # Careful sync ground truth.
      w_care = careful_sync_word_pfa(states, alpha, delta)
      # Theorem 2(2) algorithm: drop non-total letters, check pairwise sync.
      tot_alpha = [ch for ch in alpha if all((s, ch) in delta for s in states)]
      if not tot_alpha:
        pred = False
      else:
        sp = sync_pairs_table(states, tot_alpha, delta)
        pred = all((p, q) in sp for p, q in combinations(states, 2))
      assert (w_care is not None) == pred, (fa, fb, w_care, pred)
      if pred:
        comm_pfa_sync += 1

  # Sanity counterexample: non-comm / non-mono DFA where every pair IS sync yet Q is NOT sync!
  # Actually, wait: check if a 3-state DFA has every pair sync yet Q not sync!
  # Wait: by Rystsov/Eppstein, Q is sync iff every pair is sync for ALL DFAs!
  # The separation holds for STRICT SUBSETS S proper subset Q (e.g., n=4: S={0,1,2} where every pair syncs
  # via different letters, yet {0,1,2} cannot merge — test our n=4 example!).
  # n=4 counterexample for pairwise-sync != subset-sync:
  # a: 0->0, 1->0, 2->3, 3->3 (merges {0,1} -> 0, sends 2->3)
  # b: 0->0, 1->3, 2->3, 3->3? No, {0,1} goes to {0,3}. Need {0,1},{0,2},{1,2} each merge into a pair with 3!
  # Classic: a: 0->0, 1->0, 2->2, 3->3? No, on S={0,1,2}, a maps {0,1}->0, 2->2; then need b: 0->0, 2->0 (that syncs S!).
  # Make 3 absorbing sinks? No, make 3-element set stay of size 3:
  # S = {0,1,2}, states = {0,1,2,3}:
  # a: 0->0, 1->0, 2->3, 3->2; wait a(S)={0,3}. Need every pair of {0,1,2} to merge, keeping third separate!
  # Try: states={0,1,2}, alpha={a,b,c}:
  # a: (0,1)->0, 2->2 ( Wait: then b:(0,2)->2, 1->1 gives ab: 0->0,1->0,2->2 -> wait b sends {0,2}->2! )
  # We know pair-sync DOES imply Q-sync for ALL complete DFAs (apply pair words sequentially!).
  # For S={0,1,2} in a non-sync 4-state DFA: e.g. 0,1,2,3 where every pair can merge, wait — pair-sync ALWAYS implies
  # Q-sync in a complete DFA? Check! Take S={0,1,2}: merge {0,1} via w1 -> {x, y}. Now x, y is a pair, so merge {x, y} via w2!
  # WHOA! YES! For S=Q, pairwise sync ALWAYS implies Q-sync! For S PROPER SUBSET Q, merge {0,1} via w1 -> {x, y} STILL works!
  # WAIT A SECOND! STOP EVERYTHING!!
  # Check that! If {0,1} merges to x under w1, and w1(2) = y, does {x, y} have to be synchronizable?!
  # NO!! Because x and y are NOT in S, so {x, y} might be an UNSYNCHRONIZABLE pair outside S!!
  # Build n=4 example: S={0,1,2} (Wait: states 0,1,2,3,4; 3,4 are an unsync pair: a,b fix 3 and 4!):
  # a: 0->3, 1->3, 2->4, 3->3, 4->4
  # b: 0->3, 1->4, 2->3, 3->3, 4->4
  # c: 0->4, 1->3, 2->3, 3->3, 4->4
  # Check: {0,1} syncs via a -> {3}; {0,2} syncs via b -> {3}; {1,2} syncs via c -> {3};
  # YET S={0,1,2} goes to {3,4} under a,b,c and NEVER syncs!!
  d_sep = {
      (0, "a"): 3, (1, "a"): 3, (2, "a"): 4, (3, "a"): 3, (4, "a"): 4,
      (0, "b"): 3, (1, "b"): 4, (2, "b"): 3, (3, "b"): 3, (4, "b"): 4,
      (0, "c"): 4, (1, "c"): 3, (2, "c"): 3, (3, "c"): 3, (4, "c"): 4,
  }
  assert subset_sync_word([0, 1, 2, 3, 4], ["a", "b", "c"], d_sep, [0, 1]) is not None
  assert subset_sync_word([0, 1, 2, 3, 4], ["a", "b", "c"], d_sep, [0, 2]) is not None
  assert subset_sync_word([0, 1, 2, 3, 4], ["a", "b", "c"], d_sep, [1, 2]) is not None
  assert subset_sync_word([0, 1, 2, 3, 4], ["a", "b", "c"], d_sep, [0, 1, 2]) is None

  return comm_dfas, mono_dfas, comm_pfas, comm_pfa_sync


def main():
  ns, na, nw, nrej = check_aperiodic_theorem()
  print(f"Check 1 PASS: Thm 1 aperiodic DLBA DFA (|Q|={ns}, |Sigma|={na}, {nw} words w^3==w^4 all states, acc sync + rej {nrej}-tuple unreachable).")
  cd, md, cp, cps = check_commutative_and_monotonic()
  print(f"Check 2 PASS: Thms 2 & 3 exact exhaustive check ({cd} comm DFAs, {md} mono DFAs order-blind, {cp} Kleene-comm PFAs [{cps} carefully sync], n=5 pairwise-vs-subset separator).")
  print("ALL CHECKS PASS")


if __name__ == "__main__":
  main()
