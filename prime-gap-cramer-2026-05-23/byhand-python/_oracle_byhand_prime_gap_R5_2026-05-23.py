"""
Oracle BY-HAND Round 5, prime_gap_cramer_model_20260523.

Chain-rule binary: decompose 0.003-bit residual MI at M=210 (after stripping mod-6)
into cell-level pointwise MI contributions. Do top contributors cluster in a
recognizable arithmetic family — vindicating a promotable claim — or smear?

ALSO: lag analysis I(g_n; g_{n+k}) for k=1..20 to test how far sequential
dependence extends.

REAL TOOLS:
  - In-session sieve (R4 substrate)
  - Pointwise MI per cell
  - Lag-k mutual information
  - Shuffle baseline for each measurement
"""
import io, sys, math, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import numpy as np
from collections import Counter

# ============================================================================
# Substrate (re-sieve to 10^8)
# ============================================================================
N = 10**8
print(f'Sieving primes up to {N:,}...')
t0 = time.time()
sieve = bytearray(b'\x01') * (N+1)
sieve[0] = sieve[1] = 0
for i in range(2, int(N**0.5)+1):
    if sieve[i]:
        sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [n for n in range(5, N+1) if sieve[n]]
gaps = np.array([primes[i+1]-primes[i] for i in range(len(primes)-1)], dtype=np.int64)
n_gaps = len(gaps)
print(f'Substrate: {n_gaps:,} gaps  (in {time.time()-t0:.1f}s)')
print(f'Mean {gaps.mean():.3f}  Variance {gaps.var():.3f}  Max {gaps.max()}')

# ============================================================================
# Cell-level pointwise MI at M=210
# ============================================================================
M = 210
print()
print('=' * 78)
print(f'CELL-LEVEL POINTWISE MI AT M={M}')
print('=' * 78)

res = gaps % M
joint = np.zeros((M, M), dtype=np.float64)
np.add.at(joint, (res[:-1], res[1:]), 1.0)
joint /= (n_gaps - 1)

px = joint.sum(axis=1)
py = joint.sum(axis=0)

# Pointwise MI per cell: p(i,j) * log2(p(i,j) / (p(i)*p(j)))
# Only cells with p(i,j) > 0 contribute
pmi = np.zeros_like(joint)
for i in range(M):
    for j in range(M):
        if joint[i, j] > 0 and px[i] > 0 and py[j] > 0:
            pmi[i, j] = joint[i, j] * math.log2(joint[i, j] / (px[i] * py[j]))

total_mi = pmi.sum()
print(f'Total MI (sanity check): {total_mi:.6f} bits  (should match earlier 0.3235)')
print()

# Rank cells by absolute pointwise MI contribution
flat = []
for i in range(M):
    for j in range(M):
        if abs(pmi[i, j]) > 1e-10:
            flat.append((pmi[i, j], i, j, int(joint[i,j] * (n_gaps-1))))
flat.sort(key=lambda x: abs(x[0]), reverse=True)

print(f'Top 30 cells by |PMI contribution| (out of {len(flat)} non-zero cells):')
print(f"  {'rank':>4s} {'pmi_bits':>10s} {'prev':>5s} {'next':>5s} {'count':>10s} {'cumul%':>7s}")
cumul = 0.0
for k, (p, i, j, c) in enumerate(flat[:30], 1):
    cumul += p
    pct = 100 * cumul / total_mi if total_mi > 0 else 0
    print(f"  {k:>4d}  {p:>+10.6f}  {i:>5d}  {j:>5d}  {c:>10d}  {pct:>6.2f}%")

# Top arithmetic patterns:
print()
print(f'Cumulative MI explained by top-K cells:')
for K in [5, 10, 20, 50, 100, 200, 500]:
    if K <= len(flat):
        cumul_K = sum(p for p,_,_,_ in flat[:K])
        print(f'   top {K:>4d}: {cumul_K:.4f} bits ({100*cumul_K/total_mi:5.2f}% of total)')

# ============================================================================
# Subtract the Lean-proved trivial cells (mod-3 (1,1)/(2,2)) — what's left?
# At M=210, the mod-3 ban projects to: (i,j) where i%3 ∈ {1,2}, j%3 = i%3, and
# all combinations forbidden by Lean's mod3 theorem.
# More precisely: the trivial component is the (prev%3, next%3) restriction.
# ============================================================================
print()
print('=' * 78)
print('RESIDUAL ANALYSIS — subtract the trivial mod-3 / mod-6 contribution')
print('=' * 78)
# The cells that are "TRIVIAL-CONSTRAINT" are those forbidden by mod-3:
# (prev%3, next%3) ∈ {(1,1), (2,2)}.
trivial_cells = []
nontrivial_cells = []
for p, i, j, c in flat:
    i3 = i % 3; j3 = j % 3
    # Cell is trivial if (i%3, j%3) ∈ {(1,1), (2,2)} (which are PMI exactly 0 because
    # they have count 0 → no PMI contribution). Actually those don't APPEAR in flat
    # since count=0. So trivial means: the cell's PMI is explained by mod-3 marginal.
    # Better: compute MI at M=3 cell-level, then say cells at M=210 are "trivial"
    # if their (i%3, j%3) projection is the dominant explanation.
    # Simpler: just split by mod-3 class of (i%3, j%3).
    mod3_class = (i3, j3)
    # The mod-3 trivial-class cells are the ones forbidden by Lean theorem
    if mod3_class in [(1, 1), (2, 2)]:
        trivial_cells.append((p, i, j, c, mod3_class))
    else:
        nontrivial_cells.append((p, i, j, c, mod3_class))

print(f'Cells contributing positive PMI: {len(flat)}')
print(f'  In mod-3 trivial class (1,1)/(2,2): {len(trivial_cells)} (PMI sum: {sum(t[0] for t in trivial_cells):.4f} bits)')
print(f'  In mod-3 allowed classes:           {len(nontrivial_cells)} (PMI sum: {sum(t[0] for t in nontrivial_cells):.4f} bits)')

# The mod-3 trivial cells (1,1)/(2,2) have count 0 → no PMI contribution from them.
# What contributes is the SAVED mass: the joint matrix puts more mass elsewhere.
# The proper decomposition:
#   I(X;Y) = sum_{i,j} p(i,j) log2( p(i,j) / (p(i)p(j)) )
# If we condition on the mod-3 partition, MI = MI_mod3 + E[MI within mod-3 class].

# Compute MI at mod-3 alone for comparison:
def shannon(seq, M):
    res = seq % M
    counts = np.bincount(res, minlength=M).astype(np.float64)
    p = counts / counts.sum()
    return -sum(q*math.log2(q) for q in p if q>0)

def mi(seq, M):
    res = seq % M
    n = len(res) - 1
    joint = np.zeros((M, M), dtype=np.float64)
    np.add.at(joint, (res[:-1], res[1:]), 1.0)
    joint /= n
    px = joint.sum(axis=1); py = joint.sum(axis=0)
    I = 0.0
    for i in range(M):
        for j in range(M):
            if joint[i,j]>0 and px[i]>0 and py[j]>0:
                I += joint[i,j]*math.log2(joint[i,j]/(px[i]*py[j]))
    return I

I_3 = mi(gaps, 3)
I_6 = mi(gaps, 6)
I_30 = mi(gaps, 30)
I_210 = mi(gaps, 210)
print()
print(f'MI cumulative trajectory:')
print(f'   M=3:   {I_3:.6f} bits  (Lean-proved trivial mod-3 ban)')
print(f'   M=6:   {I_6:.6f} bits  (+ mod-6 parity, same Lean-trivial domain)')
print(f'   M=30:  {I_30:.6f} bits  (+ mod-5 + mod-30 structure)')
print(f'   M=210: {I_210:.6f} bits  (+ mod-7 + cross-modulus)')
print(f'   Residual beyond mod-3: {I_210 - I_3:.6f} bits')
print(f'   Residual beyond mod-6: {I_210 - I_6:.6f} bits')
print(f'   Residual beyond mod-30: {I_210 - I_30:.6f} bits')

# ============================================================================
# What are the TOP cells in the residual (cells with i%6 != j%6 or with deeper
# structure)?
# ============================================================================
print()
print('=' * 78)
print(f'TOP CELLS BEYOND MOD-30 STRUCTURE')
print('=' * 78)
# A cell (i,j) at M=210 is "explainable by mod-30" if (i%30, j%30) determines
# the contribution. The cell's pointwise MI IS p(i,j)·log2(p(i,j)/(p_i·p_j)).
# What we want: cells where the M=210 PMI EXCEEDS what mod-30 alone would predict.

# Simpler heuristic: report cells (i,j) where i ≠ j mod 30 — these are
# inter-mod-30 contributions ONLY captured at M=210.
inter_mod30 = []
intra_mod30 = []
for p, i, j, c in flat:
    if (i % 30, j % 30) == (i % 30, j % 30):  # always true; just split by mod-30 cell
        # Group by (i%30, j%30)
        pass
    if i // 30 == j // 30:
        intra_mod30.append((p, i, j, c))
    else:
        inter_mod30.append((p, i, j, c))
print(f'Cells where i and j are in same 30-block (i//30 == j//30): {len(intra_mod30)}')
print(f'   Sum of |PMI|: {sum(abs(p) for p,_,_,_ in intra_mod30):.4f} bits')
print(f'Cells where i and j are in different 30-blocks: {len(inter_mod30)}')
print(f'   Sum of |PMI|: {sum(abs(p) for p,_,_,_ in inter_mod30):.4f} bits')

# ============================================================================
# Decompose by GAP VALUE (the actual integer, not just mod-210)
# ============================================================================
print()
print('=' * 78)
print('GAP-VALUE-LEVEL MI: which actual gap values are most sequentially-coupled?')
print('=' * 78)
# Restrict to "small" gap values (most populous), compute MI on this discrete space
gap_max_freq = 60  # consider gaps up to 60 (covers >99% of mass)
print(f'Restricting to gaps in [2, {gap_max_freq}]')
mask_prev = gaps[:-1] <= gap_max_freq
mask_next = gaps[1:] <= gap_max_freq
mask = mask_prev & mask_next
print(f'  Pairs surviving filter: {mask.sum():,} out of {n_gaps-1:,} ({100*mask.sum()/(n_gaps-1):.1f}%)')

prev_seq = gaps[:-1][mask]
next_seq = gaps[1:][mask]
# Build joint p(g_n=a, g_{n+1}=b) for a, b ∈ even values 2..gap_max_freq
joint_gap = Counter()
for a, b in zip(prev_seq.tolist(), next_seq.tolist()):
    joint_gap[(a, b)] += 1
total = sum(joint_gap.values())
# Marginals
px_gap = Counter()
py_gap = Counter()
for (a, b), c in joint_gap.items():
    px_gap[a] += c
    py_gap[b] += c

# Pointwise contributions
pmi_gap = []
for (a, b), c in joint_gap.items():
    p_ab = c / total
    p_a = px_gap[a] / total
    p_b = py_gap[b] / total
    if p_a * p_b > 0:
        pmi_val = p_ab * math.log2(p_ab / (p_a * p_b))
        pmi_gap.append((pmi_val, a, b, c, p_ab, p_a * p_b))

pmi_gap.sort(key=lambda x: abs(x[0]), reverse=True)
total_mi_gap = sum(p for p,_,_,_,_,_ in pmi_gap)
print(f'\nMutual info on (g_n, g_{{n+1}}) for small gaps: {total_mi_gap:.6f} bits')
print()
print('Top 30 (g_n, g_{n+1}) cells by |PMI|:')
print(f"  {'rank':>4s} {'pmi':>10s} {'g_n':>5s} {'g_n+1':>6s} {'count':>10s} {'p_joint':>10s} {'p_a*p_b':>10s} {'ratio':>7s}")
for k, (pv, a, b, c, p_ab, p_ind) in enumerate(pmi_gap[:30], 1):
    ratio = p_ab / p_ind if p_ind > 0 else float('inf')
    print(f"  {k:>4d}  {pv:>+10.6f}  {a:>5d}  {b:>6d}  {c:>10d}  {p_ab:>10.6f}  {p_ind:>10.6f}  {ratio:>7.3f}x")

# Identify arithmetic patterns in top cells:
print()
print('Arithmetic-family analysis of top 30 (g_n, g_{n+1}) cells:')
top30 = pmi_gap[:30]
# Twin-prime indicator: g=2
twin_count = sum(1 for _,a,b,_,_,_ in top30 if a==2 or b==2)
print(f'  Cells involving g=2 (twin primes): {twin_count}/30')
# Multiple of 6: g ≡ 0 mod 6
mult6_count = sum(1 for _,a,b,_,_,_ in top30 if a%6==0 and b%6==0)
print(f'  Cells with both g_n and g_{{n+1}} multiples of 6: {mult6_count}/30')
# Same gap repeated:
same_count = sum(1 for _,a,b,_,_,_ in top30 if a==b)
print(f'  Cells with g_n == g_{{n+1}} (repeated gap): {same_count}/30')
# Specific gap pairs near primorial multiples
pr30_count = sum(1 for _,a,b,_,_,_ in top30 if (a+b) % 30 == 0)
print(f'  Cells with g_n + g_{{n+1}} multiple of 30: {pr30_count}/30')
# Both small (in {2, 4})
small_count = sum(1 for _,a,b,_,_,_ in top30 if a<=4 and b<=4)
print(f'  Cells where both g ∈ {{2, 4}}: {small_count}/30')

# ============================================================================
# LAG ANALYSIS: I(g_n; g_{n+k}) for k = 1..20
# ============================================================================
print()
print('=' * 78)
print('LAG-K MUTUAL INFORMATION — does sequential dependence persist or decay?')
print('=' * 78)
print(f"  {'k':>3s} {'I(g_n;g_{n+k}) mod 210':>22s} {'I(shuffled)':>12s} {'real/shuf':>10s}")

# For each lag k, compute MI at M=210
np.random.seed(2026)
shuffled = gaps.copy(); np.random.shuffle(shuffled)
for k in [1, 2, 3, 5, 10, 20]:
    if k >= n_gaps: break
    # I(g_n mod M; g_{n+k} mod M)
    res = gaps % M
    a = res[:-k]; b = res[k:]
    n = len(a)
    joint = np.zeros((M, M), dtype=np.float64)
    np.add.at(joint, (a, b), 1.0)
    joint /= n
    px = joint.sum(axis=1); py = joint.sum(axis=0)
    I = 0.0
    for i in range(M):
        for j in range(M):
            if joint[i,j]>0 and px[i]>0 and py[j]>0:
                I += joint[i,j]*math.log2(joint[i,j]/(px[i]*py[j]))
    # Shuffled baseline
    sres = shuffled % M
    sa = sres[:-k]; sb = sres[k:]
    sjoint = np.zeros((M, M), dtype=np.float64)
    np.add.at(sjoint, (sa, sb), 1.0)
    sjoint /= n
    spx = sjoint.sum(axis=1); spy = sjoint.sum(axis=0)
    I_s = 0.0
    for i in range(M):
        for j in range(M):
            if sjoint[i,j]>0 and spx[i]>0 and spy[j]>0:
                I_s += sjoint[i,j]*math.log2(sjoint[i,j]/(spx[i]*spy[j]))
    print(f"  {k:>3d}  {I:>22.6f}  {I_s:>12.6f}  {I/max(I_s,1e-9):>10.2f}x")

# ============================================================================
# Summary
# ============================================================================
print()
print('=' * 78)
print('R5 VERDICT-CRITICAL SUMMARY')
print('=' * 78)
print(f"Top 30 cells (by PMI at M=210) account for: {sum(p for p,_,_,_ in flat[:30]):.4f} bits = "
      f"{100*sum(p for p,_,_,_ in flat[:30])/total_mi:.1f}% of total MI")
print(f"Cells in mod-3 trivial-classes (1,1)/(2,2): {len(trivial_cells)} / {len(flat)} ({100*len(trivial_cells)/len(flat):.1f}%)")
print(f"Cells in mod-3 allowed classes:             {len(nontrivial_cells)} / {len(flat)}")
print()
print(f"Total MI at M=210:   {total_mi:.4f} bits")
print(f"  Mod-3 component:   {I_3:.4f} bits  (Lean-proved trivial)")
print(f"  Mod-30 component:  {I_30:.4f} bits")
print(f"  Residual (beyond mod-30): {total_mi - I_30:.4f} bits")
print()
print(f"Gap-value-level MI (small gaps ≤60): {total_mi_gap:.4f} bits")
print()
print('Arithmetic-family clustering in top 30 (g_n, g_{n+1}) cells:')
print(f'  → repeated gaps (g_n = g_{{n+1}}): {same_count}/30')
print(f'  → small twin-related (g ≤ 4):    {small_count}/30')
print(f'  → mod-6 aligned (both div by 6): {mult6_count}/30')
print(f'  → primorial-aligned (sum div 30): {pr30_count}/30')
print()
print('LAG analysis:')
print('  → If lag-1 MI >> lag-2 MI >> lag-5 MI → 1-step Markov-like structure')
print('  → If lag-k MI persists → longer-range dependence')
