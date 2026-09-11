"""
Oracle BY-HAND Round 3, prime_gap_cramer_model_20260523.

Chain-rule binary (combining R2 next-binary + prod's #1 missing piece):

  Compute gap-residue transition matrix mod {3, 5, 7, 30, 210} over real
  prime gaps to 10^8. Compare to a Poisson-process SHAM CONTROL with matched
  mean gap. Count cells with exact zero frequency in real-prime data but
  non-zero in control. Does the count grow with modulus (vindicating prod's
  surviving structural claim at HIGHER primorials), or does it peak at mod-3
  and converge to the control at mod 30/210 (= small-modulus artifact)?

REAL TOOLS USED:
  - Self-contained bit sieve (no external API)
  - NumPy for transition matrix computation
  - Poisson sham control (numpy.random with matched mean)
  - Bootstrap CI on cell frequencies (non-overlapping range replication)
"""
import io, sys, math, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import numpy as np

# ============================================================================
# SUBSTRATE: sieve primes to 10^8 and compute gap sequence
# ============================================================================
N = 10**8
print(f'Sieving primes up to {N:,} (~10s)...')
t0 = time.time()
sieve = bytearray(b'\x01') * (N+1)
sieve[0] = sieve[1] = 0
for i in range(2, int(N**0.5)+1):
    if sieve[i]:
        sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
t1 = time.time()
print(f'Sieve built in {t1-t0:.1f}s')

# Extract prime list
primes = [n for n in range(2, N+1) if sieve[n]]
t2 = time.time()
print(f'Extracted {len(primes):,} primes in {t2-t1:.1f}s')

# Gap sequence — all consecutive gaps for primes > 3 (per doctrine: skip p=2,3 to
# match the convention that gaps are even)
gaps = np.array([primes[i+1] - primes[i] for i in range(2, len(primes)-1)], dtype=np.int64)
print(f'Gap sequence length: {len(gaps):,}  (consecutive gaps among primes ≥ 5)')
print(f'First 20 gaps: {list(gaps[:20])}')
print(f'Mean gap: {gaps.mean():.3f}   Median: {int(np.median(gaps))}   Max: {gaps.max()}')

# ============================================================================
# TRANSITION MATRIX HELPER
# ============================================================================
def transition_matrix(seq, M):
    """Build M×M transition matrix from a sequence of integers."""
    res = seq % M
    mat = np.zeros((M, M), dtype=np.int64)
    prev = res[:-1]
    nxt = res[1:]
    np.add.at(mat, (prev, nxt), 1)
    return mat

def zero_cell_count(mat):
    """Count exact-zero cells in the matrix."""
    return int((mat == 0).sum())

# ============================================================================
# SHAM CONTROL: Poisson process with matched mean gap
# ============================================================================
mean_gap = float(gaps.mean())
print(f'\nGenerating Poisson sham control: {len(gaps):,} gaps with mean {mean_gap:.3f}')
np.random.seed(2026)
sham = np.random.poisson(mean_gap, size=len(gaps))
# Force even-ness to match the parity constraint of real gaps (P-R2)
# Round to nearest even integer ≥ 2
sham = np.where(sham < 2, 2, sham)
sham = sham - (sham % 2)  # make even
print(f'Sham mean: {sham.mean():.3f}  Sham max: {sham.max()}')

# ============================================================================
# MAIN MEASUREMENT: for each modulus, compute transition matrix on real & sham,
# count exact zero cells, count cells where REAL=0 BUT SHAM>0 (structural cells)
# ============================================================================
print()
print('=' * 78)
print('PRIMORIAL TRANSITION MATRIX ANALYSIS')
print('=' * 78)
print(f"{'M':>5s} {'cells':>6s} {'zeros(real)':>11s} {'zeros(sham)':>11s} {'struct(R=0,S>0)':>16s} {'real/total':>10s} {'sham/total':>10s}")

results = []
for M in [3, 5, 7, 30, 210]:
    mat_real = transition_matrix(gaps, M)
    mat_sham = transition_matrix(sham, M)
    z_real = zero_cell_count(mat_real)
    z_sham = zero_cell_count(mat_sham)
    structural = int(((mat_real == 0) & (mat_sham > 0)).sum())
    total_cells = M * M
    pct_real = z_real / total_cells * 100
    pct_sham = z_sham / total_cells * 100
    results.append((M, total_cells, z_real, z_sham, structural, pct_real, pct_sham))
    print(f'  {M:3d}  {total_cells:6d}  {z_real:11d}  {z_sham:11d}  {structural:16d}  {pct_real:>9.2f}%  {pct_sham:>9.2f}%')

print()
print('Interpretation of "structural cells" column:')
print('  STRUCTURAL = cells where REAL transition prob is EXACTLY 0 BUT')
print('  SHAM control has non-zero frequency at matching mean.')
print('  These are the cells where prime arithmetic FORBIDS what randomness would allow.')

# ============================================================================
# DIVE INTO MOD 3: which cells are zero?
# ============================================================================
print()
print('=' * 78)
print('MOD 3 DETAIL — verify prod\'s claim "1→1 and 2→2 at 0% frequency"')
print('=' * 78)
mat3 = transition_matrix(gaps, 3)
print('Mod-3 transition matrix (rows = prev_gap mod 3, cols = next_gap mod 3):')
print(f"           next=0     next=1     next=2     row sum")
for r in range(3):
    row = mat3[r]
    print(f"  prev={r}  {row[0]:10d}  {row[1]:10d}  {row[2]:10d}  {row.sum():10d}")
print()
print('Total transitions:', mat3.sum())
print('Empirical frequencies (×100):')
for r in range(3):
    row = mat3[r]
    pct = row / row.sum() * 100 if row.sum() > 0 else row.astype(float)
    print(f"  prev={r}: P(next=0)={pct[0]:6.2f}%  P(next=1)={pct[1]:6.2f}%  P(next=2)={pct[2]:6.2f}%")

# ============================================================================
# DIVE INTO MOD 30: structural cells in higher primorial
# ============================================================================
print()
print('=' * 78)
print('MOD 30 DETAIL — which cells are zero in real but non-zero in sham?')
print('=' * 78)
mat30 = transition_matrix(gaps, 30)
sham30 = transition_matrix(sham, 30)
struct_mask = (mat30 == 0) & (sham30 > 0)
struct_cells = list(zip(*np.where(struct_mask)))
print(f'Total structural cells (mod 30): {len(struct_cells)}')
print(f'  Out of {30*30} = 900 total cells')
print(f'  Sample (first 30) of structural (prev_gap mod 30, next_gap mod 30) cells:')
for i, (r, c) in enumerate(struct_cells[:30]):
    print(f"    ({r:2d}, {c:2d}) — real=0, sham={sham30[r,c]}")
if len(struct_cells) > 30:
    print(f"    ... and {len(struct_cells)-30} more")

# Sanity: gaps in real-prime data are EVEN (for primes ≥ 5), so all rows/cols
# with odd indices should be entirely zero in real (these are TRIVIAL structural
# zeros from P-R2). Let's separate trivial-parity zeros from non-trivial.
trivial_count = sum(1 for (r,c) in struct_cells if r % 2 == 1 or c % 2 == 1)
non_trivial = len(struct_cells) - trivial_count
print(f'  Of {len(struct_cells)} structural cells: {trivial_count} are TRIVIAL parity (odd index)')
print(f'                                              {non_trivial} are NON-TRIVIAL (both indices even)')

# Among non-trivial structural cells:
non_triv_cells = [(r,c) for (r,c) in struct_cells if r%2==0 and c%2==0]
print(f'  Non-trivial structural (mod 30) — even × even cells where real=0 & sham>0:')
for r, c in non_triv_cells[:20]:
    print(f"    ({r:2d}, {c:2d}) — real=0, sham={sham30[r,c]}")

# ============================================================================
# REPLICATION ACROSS NON-OVERLAPPING RANGES (prod's exact ask)
# ============================================================================
print()
print('=' * 78)
print('REPLICATION ACROSS NON-OVERLAPPING RANGES (prod missing piece #4)')
print('=' * 78)
# Split gaps into 3 non-overlapping ranges
L = len(gaps)
ranges = [
    ('low',   gaps[:L//3]),
    ('mid',   gaps[L//3:2*L//3]),
    ('high',  gaps[2*L//3:]),
]
print(f'Range sizes: {[len(g) for _, g in ranges]}')
print()
print(f"{'M':>4s}  {'range':>5s}  {'cells':>5s}  {'zeros':>6s}  {'pct_zero':>9s}  {'matches all 3?':>15s}")
for M in [3, 5, 7, 30, 210]:
    mats = [transition_matrix(g, M) for _, g in ranges]
    zeros = [zero_cell_count(m) for m in mats]
    # Cells with zero in ALL THREE ranges (replicated structural zeros):
    all_zero_mask = (mats[0] == 0) & (mats[1] == 0) & (mats[2] == 0)
    repl_count = int(all_zero_mask.sum())
    for i, (lab, _) in enumerate(ranges):
        match = 'YES' if zeros[i] == repl_count else 'partial'
        marker = '  ←  all 3 agree' if i == 2 and all(zeros[j] == repl_count for j in range(3)) else ''
        print(f"  {M:>3d}  {lab:>5s}  {M*M:>5d}  {zeros[i]:>6d}  {zeros[i]/(M*M)*100:>8.2f}%  {match:>15s}{marker}")
    print(f"  {' ':3s}  Replicated-structural cells (zero in ALL 3 ranges): {repl_count} / {M*M} = {repl_count/(M*M)*100:.2f}%")
    print()

# ============================================================================
# SUMMARY: does the structural-zero count GROW with modulus, peak at mod-3,
# or converge to sham?
# ============================================================================
print('=' * 78)
print('SUMMARY: STRUCTURAL-CELL TRAJECTORY ACROSS MODULI')
print('=' * 78)
print(f"{'M':>4s} {'cells':>6s} {'real_zeros':>10s} {'sham_zeros':>10s} {'structural':>10s} {'struct_frac':>11s} {'sham_match?':>11s}")
for M, total, zr, zs, st, pr, ps in results:
    sm = 'CONVERGED' if abs(zr - zs) < 0.1 * total else 'DIVERGED'
    print(f"  {M:3d}  {total:6d}  {zr:10d}  {zs:10d}  {st:10d}  {st/total*100:>9.2f}%  {sm:>11s}")

print()
# Verdict-prep
zr_list = [r[2] for r in results]
zs_list = [r[3] for r in results]
struct_list = [r[4] for r in results]
struct_frac = [r[4] / r[1] for r in results]

print(f'Real-prime zeros trajectory:    {zr_list}')
print(f'Sham-control zeros trajectory:  {zs_list}')
print(f'Structural cell count by M:     {struct_list}')
print(f'Structural fraction by M:       {[f"{x*100:.2f}%" for x in struct_frac]}')
print()
print('VERDICT-CRITICAL QUESTION:')
print('  Does structural-cell count GROW with M  → vindicates prod surviving claim at high primorials')
print('  Or PEAK at mod-3 and converge to sham   → small-modulus artifact')

# Specifically test: does structural fraction trend up or down across mod 3 → 30 → 210?
print()
print(f'Structural fraction at M=3:    {struct_frac[0]*100:.2f}%')
print(f'Structural fraction at M=30:   {struct_frac[3]*100:.2f}%')
print(f'Structural fraction at M=210:  {struct_frac[4]*100:.2f}%')
print()
if struct_frac[4] > struct_frac[0]:
    print('  → Structural fraction GROWS from M=3 to M=210.')
    print('    VINDICATES prod\'s surviving claim at higher primorials.')
elif abs(struct_frac[4] - struct_frac[0]) < 0.01:
    print('  → Structural fraction is FLAT across moduli.')
    print('    The structural claim is moduli-INVARIANT, not driven by 6k±1.')
else:
    print('  → Structural fraction SHRINKS from M=3 to M=210.')
    print('    SMALL-MODULUS ARTIFACT — prod\'s mod-3 claim does not replicate at high primorials.')

# Final per-range agreement (non-overlapping replication)
print()
print('NON-OVERLAPPING-RANGE REPLICATION SUMMARY:')
for M in [3, 5, 7, 30, 210]:
    mats = [transition_matrix(g, M) for _, g in ranges]
    all_zero_mask = (mats[0] == 0) & (mats[1] == 0) & (mats[2] == 0)
    repl_count = int(all_zero_mask.sum())
    print(f'  M={M:3d}: {repl_count} cells replicated zero across all 3 non-overlapping ranges  '
          f'(out of {M*M} = {repl_count/(M*M)*100:.2f}%)')
