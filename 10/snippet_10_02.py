drops = {
    room: values[0] - values[-1] for room, values in measurements.items()
}
difference = measurements["Warm room"][-1] - measurements["Cool room"][-1]
fig, ax = plt.subplots(figsize=(7, 5), dpi=160)
for label, color in zip(rooms, ["#197A89", "#D18A36"]):
    ax.plot(minutes, measurements[label], marker="o", linewidth=2.8,
            label=label, color=color)
ax.set(xlabel="Time (minutes)", ylabel="Temperature (°C)",
       xlim=(-1, 31))
ax.xaxis.label.set_size(16)
ax.yaxis.label.set_size(16)
ax.tick_params(labelsize=14)
ax.grid(axis="y", alpha=0.25)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=14)
fig.tight_layout()
