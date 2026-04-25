import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs("output", exist_ok=True)

np.random.seed(42)
horas = np.arange(0, 24)
temp  = 15 + 10 * np.sin((horas - 6) * np.pi / 12) + np.random.normal(0, 0.8, 24)
media = np.full(24, temp.mean())

fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor("#0d1117")
ax.set_facecolor("#161b22")

ax.plot(horas, temp,  color="#58a6ff", linewidth=2.5,
        marker="o", markersize=4, label="Temperatura (°C)")
ax.plot(horas, media, color="#f78166", linewidth=1.5,
        linestyle="--", label=f"Media: {temp.mean():.1f} °C")
ax.fill_between(horas, temp, media,
                where=(temp >= media), alpha=0.15, color="#58a6ff")
ax.fill_between(horas, temp, media,
                where=(temp <  media), alpha=0.15, color="#f78166")

ax.set_xlabel("Hora del dia",     color="#c9d1d9", fontsize=12)
ax.set_ylabel("Temperatura (°C)", color="#c9d1d9", fontsize=12)
ax.set_title("Registro de Temperatura - 24 horas",
             color="#f0f6fc", fontsize=14, fontweight="bold", pad=12)
ax.legend(facecolor="#21262d", edgecolor="#30363d",
          labelcolor="#c9d1d9", fontsize=11)
ax.tick_params(colors="#8b949e")
ax.set_xticks(horas)
ax.set_xticklabels([f"{h:02d}:00" for h in horas],
                   rotation=45, fontsize=8, color="#8b949e")
for spine in ax.spines.values():
    spine.set_edgecolor("#30363d")
ax.grid(color="#21262d", linewidth=0.8)

idx_max = temp.argmax()
ax.annotate(f"Max: {temp[idx_max]:.1f} C",
            xy=(horas[idx_max], temp[idx_max]),
            xytext=(horas[idx_max] + 1.5, temp[idx_max] + 1.2),
            arrowprops=dict(arrowstyle="->", color="#f78166"),
            color="#f78166", fontsize=10)

plt.tight_layout()
plt.savefig("output/grafico_temperatura.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Grafico generado: output/grafico_temperatura.png")
print(f"  Media  : {temp.mean():.2f} C")
print(f"  Maxima : {temp.max():.2f} C  (hora {horas[idx_max]:02d}:00)")
print(f"  Minima : {temp.min():.2f} C  (hora {horas[temp.argmin()]:02d}:00)")