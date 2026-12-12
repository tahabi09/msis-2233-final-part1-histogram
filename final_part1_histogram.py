"""Plot the MSIS 2233 Final Part 1 score distribution as a coarse histogram.

The exam was delivered on Examind in Fall 2026 (51 submissions).
Scores are published only as coarse bin counts (10-point bands) so that
no individual student's score can be identified. Mean 78.4%, median 80.7%:
the mean sitting below the median is left skew, which is what you want
to see on an exam -- most students did well, a few struggled.

Alhamdulillah. Built with MUSE AI.
"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

BINS = ["Below 60", "60-69", "70-79", "80-89", "90-100"]
COUNTS = [4, 11, 9, 17, 10]
MEAN = 78.4
MEDIAN = 80.7
N = sum(COUNTS)


def main() -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(BINS, COUNTS, color="#4C78A8", width=0.62)
    for bar, count in zip(bars, COUNTS):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            count + 0.35,
            str(count),
            ha="center",
            fontsize=12,
        )
    ax.set_xlabel("Score (%)")
    ax.set_ylabel("Students")
    ax.set_title(f"MSIS 2233 Final Part 1 — score distribution ({N} submissions)")
    ax.set_ylim(0, max(COUNTS) * 1.18)
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)
    fig.text(
        0.5,
        0.02,
        f"Mean {MEAN}%  •  Median {MEDIAN}%",
        ha="center",
        fontsize=12,
    )
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig("final-part1-histogram.png", dpi=160)
    print("Wrote final-part1-histogram.png")


if __name__ == "__main__":
    main()
