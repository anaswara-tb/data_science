import scipy.stats as stats

# calculating P(2-4 heads) = P(2 heads) + P(3 heads) + P(4 heads) for flipping a coin 10 times
print(stats.binom.pmf(2, n=10, p=.5) + stats.binom.pmf(3, n=10, p=.5) + stats.binom.pmf(4, n=10, p=.5))


import scipy.stats as stats
#calculate the probability of observing less than a certain value, let’s say 3 heads, by adding up the probabilities of the values below it
# calculating P(less than 3 heads) = P(0 heads) + P(1 head) + P(2 heads) for flipping a coin 10 times
print(stats.binom.pmf(0, n=10, p=.5) + stats.binom.pmf(1, n=10, p=.5) + stats.binom.pmf(2, n=10, p=.5))



#When there are many possible values of interest, this task of adding up probabilities
#can be difficult. If we want to know the probability of observing 8 or fewer heads from 10 coin flips, we
# need to add up the values from 0 to 8:
import scipy.stats as stats

stats.binom.pmf(0, n = 10, p = 0.5) + stats.binom.pmf(1, n = 10, p = 0.5) + stats.binom.pmf(2, n = 10, p = 0.5) + stats.binom.pmf(3, n = 10, p = 0.5) + stats.binom.pmf(4, n = 10, p = 0.5) + stats.binom.pmf(5, n = 10, p = 0.5) + stats.binom.pmf(6, n = 10, p = 0.5) + stats.binom.pmf(7, n = 10, p = 0.5) + stats.binom.pmf(8, n = 10, p = 0.5)



import scipy.stats as stats

## Checkpoint 1
prob_1 =stats.binom.pmf(4, n=10, p=0.5)+stats.binom.pmf(5, n=10, p=0.5)+ stats.binom.pmf(6, n=10, p=0.5)
print(prob_1)

## Checkpoint 2
prob_2 = 1 - (stats.binom.pmf(0, n=10, p=.5) + stats.binom.pmf(1, n=10, p=.5)+stats.binom.pmf(2, n=10, p=0.5))
print(prob_2)