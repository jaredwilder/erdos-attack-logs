"""
Oracle BY-HAND Round 2, prime_gap_cramer_model_20260523.
Chain-rule binary: fit f(x) = α - β·x^(-γ) saturating model to bucket-median climb,
recover α with bootstrap CI, test α ≥ 1.0 (Cramér) and α ≥ 1.1229 (Granville).

REAL TOOLS USED:
  - scipy.optimize.curve_fit (nonlinear least squares, Levenberg-Marquardt)
  - bootstrap CI via record-level resampling
  - parallel reads on multiple model classes
"""
import io, sys, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import numpy as np
from scipy.optimize import curve_fit
from scipy import stats

EULER_GAMMA = 0.5772156649015329
CRAMER = 1.0
GRANVILLE = 2.0 * math.exp(-EULER_GAMMA)

# 64 records carried from Round 1
RECORDS = [
    (1, 2, 'sieve'), (2, 3, 'sieve'), (4, 7, 'sieve'), (6, 23, 'sieve'),
    (8, 89, 'sieve'), (14, 113, 'sieve'), (18, 523, 'sieve'), (20, 887, 'sieve'),
    (22, 1129, 'sieve'), (34, 1327, 'sieve'), (36, 9551, 'sieve'),
    (44, 15683, 'sieve'), (52, 19609, 'sieve'), (72, 31397, 'sieve'),
    (86, 155921, 'sieve'), (96, 360653, 'sieve'), (112, 370261, 'sieve'),
    (114, 492113, 'sieve'), (118, 1349533, 'sieve'), (132, 1357201, 'sieve'),
    (148, 2010733, 'sieve'), (154, 4652353, 'sieve'), (180, 17051707, 'sieve'),
    (210, 20831323, 'sieve'), (220, 47326693, 'sieve'), (222, 122164747, 'sieve'),
    (234, 189695659, 'sieve'), (248, 191912783, 'sieve'), (250, 387096133, 'sieve'),
    (282, 436273009, 'sieve'),
    (288, 1294268491, 'oeis'), (292, 1453168141, 'oeis'),
    (320, 2300942549, 'oeis'), (336, 3842610773, 'oeis'),
    (354, 4302407359, 'oeis'), (382, 10726904659, 'oeis'),
    (384, 20678048297, 'oeis'), (394, 22367084959, 'oeis'),
    (456, 25056082087, 'oeis'), (464, 42652618343, 'oeis'),
    (468, 127976334671, 'oeis'), (474, 182226896239, 'oeis'),
    (486, 241160624143, 'oeis'), (490, 297501075799, 'oeis'),
    (500, 303371455241, 'oeis'), (514, 304599508537, 'oeis'),
    (516, 416608695821, 'oeis'), (532, 461690510011, 'oeis'),
    (534, 614487453523, 'oeis'), (540, 738832927927, 'oeis'),
    (582, 1346294310749, 'oeis'), (588, 1408695493609, 'oeis'),
    (602, 1968188556461, 'oeis'), (652, 2614941710599, 'oeis'),
    (674, 7177162611713, 'oeis'), (716, 13829048559701, 'oeis'),
    (766, 19581334192423, 'oeis'), (778, 42842283925351, 'oeis'),
    (804, 90874329411493, 'oeis'), (806, 171231342420521, 'oeis'),
    (906, 218209405436543, 'oeis'), (916, 1189459969825483, 'oeis'),
    (924, 1686994940955803, 'oeis'), (1132, 1693182318746371, 'oeis'),
]

# Skip first 3 trivial records (p ∈ {2,3,7})
RR = RECORDS[3:]
N = len(RR)
log_ps = np.array([math.log(p) for g,p,_ in RR])
log_ps_sq = log_ps ** 2
gs = np.array([g for g,p,_ in RR], dtype=float)
ratios = gs / log_ps_sq

# Bucket data (5 equal-k buckets, per R1 method)
def bucket_5(rr):
    n = len(rr)
    chunk = n // 5
    buckets = []
    for i in range(5):
        lo = i*chunk
        hi = (i+1)*chunk if i<4 else n
        sub = rr[lo:hi]
        rs = [g/math.log(p)**2 for g,p,_ in sub]
        log_p_mids = [math.log(p) for g,p,_ in sub]
        # bucket midpoint in log p coordinate
        mid_log_p = sum(log_p_mids) / len(log_p_mids)
        median_r = sorted(rs)[len(rs)//2]
        buckets.append((mid_log_p, median_r, len(sub)))
    return buckets

buckets = bucket_5(RR)
print('Bucket data (mid_log_p, median_ratio, N):')
for b in buckets:
    print(f'   log p_mid = {b[0]:6.3f}    median ratio = {b[1]:.4f}    N = {b[2]}')
print()

x_bucket = np.array([b[0] for b in buckets])
y_bucket = np.array([b[1] for b in buckets])

# ========================================================================
# MODEL 1: saturating from below — f(x) = α - β · x^(-γ)
# ========================================================================
def model_saturating(x, alpha, beta, gamma):
    return alpha - beta * np.power(x, -gamma)

print('=' * 78)
print('MODEL 1: f(x) = α - β · x^(-γ)   (saturating-from-below, 3 free params)')
print('=' * 78)
try:
    p0 = [1.0, 5.0, 1.0]
    popt, pcov = curve_fit(model_saturating, x_bucket, y_bucket, p0=p0,
                           maxfev=20000)
    perr = np.sqrt(np.diag(pcov))
    alpha_h, beta_h, gamma_h = popt
    print(f'   α̂  = {alpha_h:8.4f}   stderr = {perr[0]:.4f}')
    print(f'   β̂  = {beta_h:8.4f}   stderr = {perr[1]:.4f}')
    print(f'   γ̂  = {gamma_h:8.4f}   stderr = {perr[2]:.4f}')
    resid = y_bucket - model_saturating(x_bucket, *popt)
    print(f'   residuals: {resid}')
    print(f'   RMS residual: {np.sqrt((resid**2).mean()):.4f}')
    print(f'   α̂ vs Cramér (1.0): {alpha_h - 1.0:+.4f}')
    print(f'   α̂ vs Granville (1.1229): {alpha_h - GRANVILLE:+.4f}')
except Exception as e:
    print(f'   FIT FAILED: {e}')

# ========================================================================
# MODEL 2: γ=1 fixed — f(x) = α - β/x   (2 free params, more identifiable)
# ========================================================================
def model_gamma1(x, alpha, beta):
    return alpha - beta / x

print()
print('=' * 78)
print('MODEL 2: f(x) = α - β / x   (γ=1 fixed, 2 free params)')
print('=' * 78)
popt2, pcov2 = curve_fit(model_gamma1, x_bucket, y_bucket, p0=[1.0, 10.0])
perr2 = np.sqrt(np.diag(pcov2))
alpha2, beta2 = popt2
print(f'   α̂  = {alpha2:8.4f}   stderr = {perr2[0]:.4f}')
print(f'   β̂  = {beta2:8.4f}   stderr = {perr2[1]:.4f}')
resid2 = y_bucket - model_gamma1(x_bucket, *popt2)
print(f'   RMS residual: {np.sqrt((resid2**2).mean()):.4f}')
print(f'   α̂ - Cramér   = {alpha2 - 1.0:+.4f}')
print(f'   α̂ - Granville = {alpha2 - GRANVILLE:+.4f}')

# ========================================================================
# MODEL 3: per-record fit — f(log p) = α - β·(log p)^(-1), more data points
# ========================================================================
print()
print('=' * 78)
print('MODEL 3: per-record fit (61 data points, not 5 buckets) f(log p)=α-β/log p')
print('=' * 78)
x_rec = log_ps
y_rec = ratios
popt3, pcov3 = curve_fit(model_gamma1, x_rec, y_rec, p0=[1.0, 10.0])
perr3 = np.sqrt(np.diag(pcov3))
alpha3, beta3 = popt3
print(f'   α̂  = {alpha3:8.4f}   stderr = {perr3[0]:.4f}')
print(f'   β̂  = {beta3:8.4f}   stderr = {perr3[1]:.4f}')
resid3 = y_rec - model_gamma1(x_rec, *popt3)
print(f'   RMS residual: {np.sqrt((resid3**2).mean()):.4f}')

# ========================================================================
# MODEL 4: free γ on per-record data — most flexible
# ========================================================================
print()
print('=' * 78)
print('MODEL 4: per-record fit, free γ — f(log p) = α - β·(log p)^(-γ)')
print('=' * 78)
try:
    popt4, pcov4 = curve_fit(model_saturating, x_rec, y_rec, p0=[1.0, 5.0, 1.0],
                             maxfev=50000)
    perr4 = np.sqrt(np.diag(pcov4))
    alpha4, beta4, gamma4 = popt4
    print(f'   α̂  = {alpha4:8.4f}   stderr = {perr4[0]:.4f}')
    print(f'   β̂  = {beta4:8.4f}   stderr = {perr4[1]:.4f}')
    print(f'   γ̂  = {gamma4:8.4f}   stderr = {perr4[2]:.4f}')
    resid4 = y_rec - model_saturating(x_rec, *popt4)
    print(f'   RMS residual: {np.sqrt((resid4**2).mean()):.4f}')
except Exception as e:
    print(f'   FIT FAILED: {e}')

# ========================================================================
# BOOTSTRAP CI on α (record-level resampling, 5000 iterations)
# ========================================================================
print()
print('=' * 78)
print('BOOTSTRAP CI on α (5000 record-level resamples, Model 2 γ=1)')
print('=' * 78)
np.random.seed(42)
B = 5000
alphas_boot = []
n = len(RR)
for b in range(B):
    idx = np.random.randint(0, n, size=n)
    sub_rr = [RR[i] for i in idx]
    bk = bucket_5(sub_rr)
    x = np.array([b[0] for b in bk])
    y = np.array([b[1] for b in bk])
    try:
        popt_b, _ = curve_fit(model_gamma1, x, y, p0=[1.0, 10.0], maxfev=5000)
        alphas_boot.append(popt_b[0])
    except Exception:
        continue

alphas_boot = np.array(alphas_boot)
print(f'   Successful bootstraps: {len(alphas_boot)} / {B}')
print(f'   Bootstrap α̂ distribution:')
print(f'      mean  = {alphas_boot.mean():.4f}')
print(f'      median= {np.median(alphas_boot):.4f}')
print(f'      std   = {alphas_boot.std():.4f}')
print(f'      CI95  = [{np.percentile(alphas_boot, 2.5):.4f}, {np.percentile(alphas_boot, 97.5):.4f}]')
print(f'      CI68  = [{np.percentile(alphas_boot, 16):.4f}, {np.percentile(alphas_boot, 84):.4f}]')
print()
print(f'   Cramér α=1.0:   P(α̂ ≥ 1.0 in bootstrap) = {(alphas_boot >= 1.0).mean()*100:.1f}%')
print(f'   Granville α=1.1229: P(α̂ ≥ 1.1229) = {(alphas_boot >= GRANVILLE).mean()*100:.1f}%')

# ========================================================================
# BOOTSTRAP CI on PER-RECORD fit (more data, narrower CI expected)
# ========================================================================
print()
print('=' * 78)
print('BOOTSTRAP CI on α (5000 per-record resamples, Model 3 γ=1)')
print('=' * 78)
np.random.seed(43)
alphas_boot_rec = []
for b in range(B):
    idx = np.random.randint(0, n, size=n)
    x = log_ps[idx]
    y = ratios[idx]
    try:
        popt_b, _ = curve_fit(model_gamma1, x, y, p0=[1.0, 10.0], maxfev=5000)
        alphas_boot_rec.append(popt_b[0])
    except Exception:
        continue

alphas_boot_rec = np.array(alphas_boot_rec)
print(f'   Successful bootstraps: {len(alphas_boot_rec)} / {B}')
print(f'   Bootstrap α̂ distribution (per-record):')
print(f'      mean  = {alphas_boot_rec.mean():.4f}')
print(f'      median= {np.median(alphas_boot_rec):.4f}')
print(f'      std   = {alphas_boot_rec.std():.4f}')
print(f'      CI95  = [{np.percentile(alphas_boot_rec, 2.5):.4f}, {np.percentile(alphas_boot_rec, 97.5):.4f}]')
print(f'      CI68  = [{np.percentile(alphas_boot_rec, 16):.4f}, {np.percentile(alphas_boot_rec, 84):.4f}]')
print()
print(f'   Cramér α=1.0:   P(α̂ ≥ 1.0 in bootstrap) = {(alphas_boot_rec >= 1.0).mean()*100:.1f}%')
print(f'   Granville α=1.1229: P(α̂ ≥ 1.1229) = {(alphas_boot_rec >= GRANVILLE).mean()*100:.1f}%')

# ========================================================================
# CONSTRAINED FIT: force α = 1.0 (Cramér null) — how much do residuals worsen?
# ========================================================================
print()
print('=' * 78)
print('CONSTRAINED: force α = 1.0 (Cramér null). Compare residuals to free fit.')
print('=' * 78)
def model_alpha1(x, beta):
    return 1.0 - beta / x

popt5, pcov5 = curve_fit(model_alpha1, x_bucket, y_bucket, p0=[10.0])
print(f'   Constrained Model 2 (α=1.0, bucket): β̂ = {popt5[0]:.4f}')
resid_c = y_bucket - model_alpha1(x_bucket, *popt5)
rms_c = np.sqrt((resid_c**2).mean())
print(f'   Constrained RMS = {rms_c:.4f}   vs free-α RMS = {np.sqrt((resid2**2).mean()):.4f}')

popt6, pcov6 = curve_fit(model_alpha1, x_rec, y_rec, p0=[10.0])
print(f'   Constrained Model 3 (α=1.0, per-record): β̂ = {popt6[0]:.4f}')
resid_c2 = y_rec - model_alpha1(x_rec, *popt6)
rms_c2 = np.sqrt((resid_c2**2).mean())
print(f'   Constrained RMS = {rms_c2:.4f}   vs free-α RMS = {np.sqrt((resid3**2).mean()):.4f}')

# F-test: free vs constrained
n_b = len(y_bucket); k_free = 2; k_constr = 1
RSS_free = (resid2**2).sum()
RSS_constr = (resid_c**2).sum()
F = ((RSS_constr - RSS_free)/(k_free-k_constr)) / (RSS_free/(n_b-k_free))
p_F = 1 - stats.f.cdf(F, k_free-k_constr, n_b-k_free)
print(f'   F-test (bucket): F = {F:.3f}, p = {p_F:.4f}')

n_r = len(y_rec)
RSS_free_r = (resid3**2).sum()
RSS_constr_r = (resid_c2**2).sum()
F_r = ((RSS_constr_r - RSS_free_r)/(k_free-k_constr)) / (RSS_free_r/(n_r-k_free))
p_F_r = 1 - stats.f.cdf(F_r, k_free-k_constr, n_r-k_free)
print(f'   F-test (per-record): F = {F_r:.3f}, p = {p_F_r:.4f}')

# ========================================================================
# EXTRAPOLATION: at what log p would the fit cross 1.0 (Cramér) and 1.1229 (Granville)?
# ========================================================================
print()
print('=' * 78)
print('EXTRAPOLATION: when does the fit cross Cramér and Granville?')
print('=' * 78)
# Use Model 2 (bucket, γ=1) and Model 3 (per-record, γ=1)
for label, (al, be) in [('bucket-fit (Model 2)', (alpha2, beta2)),
                         ('per-record (Model 3)', (alpha3, beta3))]:
    print(f'   {label}: α̂={al:.4f}, β̂={be:.4f}')
    if al > 1.0:
        # 1.0 = α - β/x ⇒ x = β/(α - 1)
        x_cross = be / (al - 1.0)
        if x_cross > 0:
            print(f'      f(x) = 1.0 (Cramér) at x = log p = {x_cross:.2f},  p ≈ exp({x_cross:.2f}) = 10^{x_cross/math.log(10):.2f}')
    if al > GRANVILLE:
        x_cross_g = be / (al - GRANVILLE)
        if x_cross_g > 0:
            print(f'      f(x) = 1.123 (Granville) at x = log p = {x_cross_g:.2f},  p ≈ 10^{x_cross_g/math.log(10):.2f}')
    if al <= 1.0:
        print(f'      α̂ ≤ 1.0 → fit ASYMPTOTES BELOW Cramér; never crosses 1.0.')

print()
print('=' * 78)
print('SUMMARY for verdict:')
print('=' * 78)
print(f'   Bucket Model 2 α̂        = {alpha2:.4f} ± {perr2[0]:.4f}')
print(f'   Per-record Model 3 α̂    = {alpha3:.4f} ± {perr3[0]:.4f}')
print(f'   Bucket bootstrap CI95    = [{np.percentile(alphas_boot, 2.5):.4f}, {np.percentile(alphas_boot, 97.5):.4f}]')
print(f'   Per-record bootstrap CI95= [{np.percentile(alphas_boot_rec, 2.5):.4f}, {np.percentile(alphas_boot_rec, 97.5):.4f}]')
print(f'   Cramér target = 1.0; Granville target = {GRANVILLE:.4f}')
