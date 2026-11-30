
import numpy as np
import matplotlib.pyplot as plt

# Generate random samples
np.random.seed(42)
samples = 1000

# 1. Uniform Distribution
uniform_data = np.random.uniform(0, 10, samples)

# 2. Normal Distribution
normal_data = np.random.normal(50, 10, samples)

# 3. Binomial Distribution
binomial_data = np.random.binomial(10, 0.5, samples)

# 4. Poisson Distribution
poisson_data = np.random.poisson(5, samples)

# Create a figure with four graphs
plt.figure(figsize=(12, 9))

# Uniform Distribution
plt.subplot(2, 2, 1)
plt.hist(uniform_data, bins=20, edgecolor="black")
plt.title("Uniform Distribution")
plt.xlabel("Values")
plt.ylabel("Frequency")

# Normal Distribution
plt.subplot(2, 2, 2)
plt.hist(normal_data, bins=20, edgecolor="black")
plt.title("Normal Distribution")
plt.xlabel("Values")
plt.ylabel("Frequency")

# Binomial Distribution
plt.subplot(2, 2, 3)
plt.hist(binomial_data, bins=np.arange(-0.5, 11.5, 1),
         edgecolor="black")
plt.title("Binomial Distribution")
plt.xlabel("Number of Successes")
plt.ylabel("Frequency")

# Poisson Distribution
plt.subplot(2, 2, 4)
plt.hist(poisson_data, bins=np.arange(-0.5, 15.5, 1),
         edgecolor="black")
plt.title("Poisson Distribution")
plt.xlabel("Number of Events")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()

# Display sample statistical values
print("Uniform Distribution Mean:", round(np.mean(uniform_data), 2))
print("Normal Distribution Mean:", round(np.mean(normal_data), 2))
print("Binomial Distribution Mean:", round(np.mean(binomial_data), 2))
print("Poisson Distribution Mean:", round(np.mean(poisson_data), 2))

print("\nProbability Distribution Simulation Completed.")
