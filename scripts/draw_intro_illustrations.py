"""Render worked-example figures. Run with Python and matplotlib."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from textwrap import fill

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from chapter_catalog import CHAPTER_HOOKS
from intro_lectures import FOUNDATIONS_CODE


DESTINATION = Path(__file__).resolve().parents[1] / "docs/assets/illustrations"
INK = "#182d33"
TEAL = "#147b71"
RED = "#a63b36"
MUTED = "#51646a"
PAPER = "#f7f6ee"
MINT = "#e3f1eb"
PEACH = "#f8e6df"
LINE = "#cadaD3"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "text.color": INK,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": LINE,
})


def save(fig, filename):
    fig.savefig(DESTINATION / filename, dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)


def panel_figure(filename, title, panels):
    fig = plt.figure(figsize=(9.4, 3.6), facecolor=PAPER)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_axis_off()
    ax.text(.055, .89, title, fontsize=21, weight="bold", va="center")
    width = .88 / len(panels)
    for index, (heading, detail, result, color) in enumerate(panels):
        x = .055 + index * (width + .012)
        ax.add_patch(FancyBboxPatch((x, .12), width - .018, .63,
                                   boxstyle="round,pad=.008,rounding_size=.025",
                                   facecolor=color, edgecolor="none"))
        columns = 25 if len(panels) == 3 else 36
        ax.text(x + .019, .69, heading, fontsize=13, weight="bold", va="top")
        ax.text(x + .019, .585, fill(detail, columns), fontsize=11.4, linespacing=1.42, va="top")
        ax.text(x + .019, .265, fill(result, columns), fontsize=11, linespacing=1.35,
                weight="bold", va="top", color=RED if color == PEACH else TEAL)
    save(fig, filename)


def graph_figure():
    fig, ax = plt.subplots(figsize=(9.4, 4.4), facecolor=PAPER)
    ax.set_facecolor(PAPER)
    ax.set_xlim(-.8, 9)
    ax.set_ylim(-2.45, 3)
    ax.axis("off")
    ax.set_title("Which route is fastest after midnight?", fontsize=21, loc="left", pad=12, weight="bold")
    graph = fixtures(3)["graph"]
    positions = {"Entrance": (0, 0), "Gate": (4.1, 1.85), "Detour": (4.1, -1.6),
                 "Ramp": (2.55, .05), "Passage": (5.65, .05), "Lift": (8.2, 0)}
    for start, edges in graph.items():
        x1, y1 = positions[start]
        for end, minutes in edges:
            x2, y2 = positions[end]
            closed = "Gate" in (start, end)
            detour = "Detour" in (start, end)
            color = RED if closed else MUTED if detour else TEAL
            ax.plot((x1, x2), (y1, y2), color=color, lw=2.6, ls="--" if closed else "-")
            ax.text((x1 + x2) / 2, (y1 + y2) / 2 + .16, str(minutes), color=color,
                    fontsize=12, ha="center", weight="bold",
                    bbox=dict(facecolor=PAPER, edgecolor="none", pad=1))
    for name, (x, y) in positions.items():
        ax.text(x, y, name, ha="center", va="center", fontsize=11, weight="bold",
                bbox=dict(boxstyle="round,pad=.36", facecolor="#fffdf4", edgecolor=LINE))
    ax.text(4.1, 2.5, "Closed after midnight", ha="center", color=RED, fontsize=11)
    ax.text(8.4, .8, "Ramp path\n10 min", ha="right", color=TEAL, weight="bold", fontsize=12)
    ax.text(8.4, -2.05, "Detour 12 min", ha="right", color=MUTED, fontsize=11)
    save(fig, "foundations-03.png")


def fixtures(number):
    namespace = {}
    with redirect_stdout(StringIO()):
        exec(FOUNDATIONS_CODE[number - 1], namespace)
    return namespace


def chart(title, y_label):
    fig, ax = plt.subplots(figsize=(9.4, 4.6), facecolor=PAPER)
    fig.subplots_adjust(left=.12, right=.95, bottom=.16, top=.83)
    ax.set_facecolor(PAPER)
    ax.set_title(title, loc="left", fontsize=20, pad=19, weight="bold")
    ax.set_ylabel(y_label)
    ax.grid(color=LINE, alpha=.7)
    ax.set_axisbelow(True)
    return fig, ax


def vectors():
    fig, ax = chart("Same direction, different lengths", "Station coordinate")
    vectors = {"C": ((4, 2), RED), "Q": ((2, 1), TEAL), "A": ((2, 0), INK), "B": ((0, 2), MUTED)}
    for label, ((x, y), color) in vectors.items():
        ax.annotate("", (x, y), (0, 0), arrowprops=dict(arrowstyle="-|>", lw=2.5, color=color))
        ax.text(x + .12, y + .05, f"{label} ({x}, {y})", color=color, weight="bold", fontsize=12)
    ax.set_xlim(-.15, 5.3)
    ax.set_ylim(-.18, 2.65)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("Lift coordinate")
    save(fig, "foundations-04.png")


def generalization():
    data = fixtures(5)
    fig, ax = chart("The training fit is identical. The holdout is not.", "Review minutes")
    ax.axvspan(3.5, 5.35, color=MINT)
    ax.plot([1, 5], [data["line"](x) for x in (1, 5)], color=TEAL, lw=2.8, label="Fitted line")
    for rows, label, color in ((data["train"], "Training", INK), (data["held_out"], "Held out", RED)):
        x, y = zip(*rows)
        ax.scatter(x, y, s=70, color=color, label=label, zorder=4)
    ax.scatter([4, 5], [data["lookup"](x) for x in (4, 5)], marker="x", s=95,
               color=RED, linewidths=2, label="Lookup default")
    ax.set(xlim=(.8, 5.35), ylim=(-.8, 11), xticks=range(1, 6), xlabel="Cases in queue")
    ax.legend(loc="upper left", frameon=False)
    save(fig, "foundations-05.png")


def threshold_cost():
    data = fixtures(6)
    fig, ax = chart("A stricter threshold can miss urgent reports", "Cost units")
    thresholds = [.30, .50, .70, .95]
    costs = [data["count_cost"](cutoff)[2] for cutoff in thresholds]
    colors = [TEAL if cost == 0 else RED for cost in costs]
    bars = ax.bar(range(4), costs, color=colors, width=.55)
    ax.bar_label(bars, padding=3, weight="bold")
    ax.set(xticks=range(4), xticklabels=[f"{value:.2f}" for value in thresholds],
           ylim=(0, 47), xlabel="Dispatch threshold")
    ax.text(0, 7.7, "2 unnecessary\ndispatches", ha="center", color=MUTED, fontsize=10)
    ax.text(2, 23, "1 urgent report missed", ha="center", color=MUTED, fontsize=10)
    save(fig, "foundations-06.png")


def chapter_fixture(book, chapter):
    namespace = {}
    with redirect_stdout(StringIO()):
        exec(CHAPTER_HOOKS[(book, chapter)], namespace)
    return namespace


def unequal_quality():
    data = chapter_fixture(2, 5)
    overall = data["metrics"](data["confusion"])
    group = data["metrics"](data["slice_b"])
    fig, ax = chart("Overall scores hide errors in group B", "Percent")
    for offset, values, name, color in ((-.17, overall, "Overall", TEAL), (.17, group, "Group B", RED)):
        bars = ax.bar([offset, 1 + offset], [100 * v for v in values], width=.32, color=color, label=name)
        ax.bar_label(bars, fmt="%.0f%%", padding=3, weight="bold")
    ax.set(ylim=(0, 105), xticks=[0, 1], xticklabels=["Precision", "Recall"])
    ax.legend(loc="upper right", frameon=False)
    save(fig, "ml-05.png")


def masked_attention():
    data = chapter_fixture(4, 2)
    contributions = [weight * value for weight, value in zip(data["weights"], data["values"], strict=True)]
    fig, ax = chart("A masked value contributes zero", "Weighted contribution")
    bars = ax.bar(range(3), contributions, width=.56, color=[TEAL, TEAL, RED])
    ax.bar_label(bars, fmt="%.2f", padding=3, weight="bold")
    ax.set(ylim=(0, 8), xticks=range(3), xticklabels=["Value 10", "Value 2", "Value 99 · masked"])
    save(fig, "transformers-02.png")


def transformer_block():
    data = chapter_fixture(4, 3)
    length, width = data["length"], data["width"]
    fig, ax = plt.subplots(figsize=(9.4, 4.6), facecolor=PAPER)
    ax.set(xlim=(0, 10), ylim=(0, 5))
    ax.axis("off")
    ax.set_title("Two updates, one residual stream", loc="left", fontsize=21, weight="bold", pad=12)

    def label(x, y, text, color=MINT):
        ax.text(x, y, text, ha="center", va="center", fontsize=11,
                bbox=dict(boxstyle="round,pad=.45", facecolor=color, edgecolor=LINE))

    def arrow(start, end, bend=0):
        ax.annotate("", end, start, arrowprops=dict(arrowstyle="->", lw=1.7, color=TEAL,
                    connectionstyle=f"arc3,rad={bend}"))

    shape = f"{length} rows × {width}"
    label(.75, 2.5, f"Input\n{shape}", PAPER)
    label(3.1, 1.45, "Layer norm\nCausal attention")
    label(7, 1.45, "Layer norm\nFeed-forward")
    label(4.85, 2.5, "+")
    label(8.4, 2.5, "+")
    label(9.45, 3.9, f"Output\n{shape}", PAPER)
    arrow((1.5, 2.5), (4.55, 2.5))
    arrow((1.35, 2.17), (2.26, 1.52), .16)
    arrow((3.97, 1.6), (4.75, 2.23), .08)
    arrow((5.15, 2.5), (8.1, 2.5))
    arrow((5.4, 2.38), (6.24, 1.59), .13)
    arrow((7.79, 1.57), (8.34, 2.2), .09)
    arrow((8.68, 2.64), (9.32, 3.5), .16)
    ax.text(4.8, 3.38, f"The residual stream keeps its shape ({shape})",
            color=MUTED, ha="center", fontsize=11)
    ax.text(3.1, .64, "Mix permitted positions", color=MUTED, ha="center", fontsize=10)
    ax.text(7, .64, "Transform each row", color=MUTED, ha="center", fontsize=10)
    save(fig, "transformers-03.png")


def fused_ranks():
    data = chapter_fixture(6, 4)
    ranks = (["A", "B"], ["B", "C"])
    docs = ["A", "B", "C"]
    first = dict(data["rrf"]([ranks[0]]))
    second = dict(data["rrf"]([ranks[1]]))
    combined = dict(data["rrf"](ranks))
    fig, ax = chart("Two rankings give B two contributions", "Reciprocal rank score")
    lower = [first.get(doc, 0) for doc in docs]
    ax.bar(docs, lower, width=.52, color=TEAL, label="List 1: A, B")
    top = ax.bar(docs, [second.get(doc, 0) for doc in docs], bottom=lower,
                 width=.52, color=RED, label="List 2: B, C")
    ax.bar_label(top, labels=[f"{combined[doc]:.4f}" for doc in docs], padding=4)
    ax.set(ylim=(0, .041), xlabel="Candidate")
    ax.legend(frameon=False)
    save(fig, "retrieval-04.png")


def decision_costs():
    fig, ax = chart("Review can be cheapest near the threshold", "Expected cost")
    probabilities = [index / 100 for index in range(101)]
    ax.plot(probabilities, [2 * (1 - p) for p in probabilities], color=RED, lw=2.4, label="Act")
    ax.plot(probabilities, [8 * p for p in probabilities], color=TEAL, lw=2.4, label="Wait")
    ax.axhline(.5, color=INK, ls="--", lw=1.8, label="Review")
    ax.axvspan(.5 / 8, 1 - .5 / 2, color=MINT, zorder=0)
    ax.axvline(.19, color=MUTED, ls=":", lw=1.4)
    ax.annotate("Example probability: 0.19", (.19, .5), (.28, 2.44),
                arrowprops=dict(arrowstyle="->", color=MUTED), color=MUTED)
    ax.set(xlabel="Probability the case is urgent", xlim=(0, 1), ylim=(0, 3.2))
    ax.legend(loc="upper right", frameon=False)
    save(fig, "decisions-01.png")


def main():
    DESTINATION.mkdir(parents=True, exist_ok=True)
    unequal_quality()
    masked_attention()
    transformer_block()
    fused_ranks()
    decision_costs()
    panel_figure("literacy-01.png", "One closure, three different outputs", (
        ("Fixed rule", "Reopening date field is blank.", "Flag a missing date.", MINT),
        ("Prediction", "Earlier closures had 18, 24 and 30 calls.", "Estimate 24 calls.", MINT),
        ("Generation", "North Wing is closed today.", "Draft a message for families.", MINT),
    ))
    panel_figure("literacy-02.png", "The time was right. The event changed.", (
        ("Confirmed note", "North Wing is closed today. Next update at 9 a.m. tomorrow.", "Parents check for an update.", MINT),
        ("Unsupported draft", "North Wing will reopen at 9 a.m. tomorrow.", "Parents may send children in.", PEACH),
    ))
    panel_figure("literacy-03.png", "Two reviews, two consequences", (
        ("Staff agenda", "A draft lists the wrong room. The organizer can check the booking.", "Replace the draft before publishing.", MINT),
        ("Payment approval", "Approving the wrong claim can send money to the wrong recipient.", "Contact the payment owner to recover it.", PEACH),
    ))
    panel_figure("literacy-04.png", "Drafting and delivery use different data", (
        ("Keep in the school system", "Family names, contact details, class rosters and accommodations.", "Used to deliver the final notice.", PEACH),
        ("Facts for the draft", "Workshop, Thursday at 3 p.m., Room 12. Entrance instructions are pending.", "Review against confirmed facts.", MINT),
    ))
    panel_figure("foundations-01.png", "One missing distinction, one wrong route", (
        ("Incident report", "Lift outage at North Pier.\n\nWord set contains outage.", "Inspect. Dispatcher agrees.", MINT),
        ("Later correction", "No outage; lift working.\n\nWord set contains outage.", "Inspect. Dispatcher chose ordinary queue.", PEACH),
    ))
    panel_figure("foundations-02.png", "What the rule reads changes the result", (
        ("Urgent schedule question", "Keyword rule: priority.\n\nVerified passenger trapped: no.", "Fixture route: routine.", MINT),
        ("Passenger trapped in lift", "Keyword rule: routine.\n\nVerified passenger trapped: yes.", "Fixture route: priority.", PEACH),
    ))
    graph_figure()
    vectors()
    generalization()
    threshold_cost()


if __name__ == "__main__":
    main()
