"""A compact, hands-on introduction to the Matplotlib basics."""

import matplotlib.pyplot as plt


def main():
	# Data: x and y values should have the same number of items.
	days = [1, 2, 3, 4, 5, 6, 7]
	study_hours = [1, 2, 1.5, 3, 2.5, 4, 3.5]
	quiz_scores = [55, 62, 60, 72, 70, 85, 82]

	# A Figure contains one or more Axes (the plotting areas).
	fig, axes = plt.subplots(2, 2, figsize=(11, 8))
	fig.suptitle("Matplotlib Study Guide: Weekly Study Progress", fontsize=16)

	# 1. Line plot: useful for showing change over an ordered sequence.
	ax = axes[0, 0]
	ax.plot(days, study_hours, marker="o", color="royalblue", label="Study hours")
	ax.set(title="Line plot", xlabel="Day", ylabel="Hours")
	ax.grid(True, linestyle="--", alpha=0.5)
	ax.legend()

	# 2. Bar chart: compare values across categories.
	ax = axes[0, 1]
	ax.bar(days, quiz_scores, color="mediumseagreen", label="Quiz score")
	ax.set(title="Bar chart", xlabel="Day", ylabel="Score (%)", ylim=(0, 100))
	ax.legend()

	# 3. Scatter plot: inspect the relationship between two variables.
	ax = axes[1, 0]
	ax.scatter(study_hours, quiz_scores, color="darkorange", s=70, label="Daily result")
	ax.set(title="Scatter plot", xlabel="Study hours", ylabel="Quiz score (%)")
	ax.grid(True, alpha=0.4)
	ax.legend()

	# 4. Histogram: see how a set of values is distributed.
	ax = axes[1, 1]
	ax.hist(quiz_scores, bins=5, color="mediumpurple", edgecolor="white")
	ax.set(title="Histogram", xlabel="Quiz score (%)", ylabel="Number of days")

	# Improve spacing, then display the figure.
	fig.tight_layout(rect=(0, 0, 1, 0.95))
	plt.show()


if __name__ == "__main__":
	main()
