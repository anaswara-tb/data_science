import numpy as np
die_6 = range(1, 7)
num_rolls = 10
results_1 = np.random.choice(die_6, size=num_rolls, replace=True)
print(results_1)