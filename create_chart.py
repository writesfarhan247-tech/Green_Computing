import matplotlib.pyplot as plt

# Experimental results (100 repetitions)
methods = ["Normal Loop", "Built-in Sum"]
execution_times = [11.7872616, 0.6493024]

# Create bar chart
plt.figure(figsize=(9, 5))

bars = plt.bar(methods, execution_times)

# Add values above bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.3f} seconds",
        ha="center",
        va="bottom"
    )

plt.title("Algorithm Execution Time Comparison")
plt.xlabel("Algorithm Methods")
plt.ylabel("Execution Time (Seconds)")

plt.tight_layout()

# Save chart
plt.savefig("algorithm_comparison.png", dpi=300)

plt.show()
