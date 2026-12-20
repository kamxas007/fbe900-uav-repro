import numpy as np
from scipy import stats

scores = np.array([0.74, 0.76, 0.73, 0.75, 0.74])
n = len(scores)
mean = scores.mean()
sd = scores.std(ddof=1)
se = sd / np.sqrt(n)
ci_low, ci_high = stats.t.interval(0.95, df=n - 1, loc=mean, scale=se)

print(f"Mean ± SD: {mean:.4f} ± {sd:.4f}")
print(f"95% CI: [{ci_low:.4f}, {ci_high:.4f}]")