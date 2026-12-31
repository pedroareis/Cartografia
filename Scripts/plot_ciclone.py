"""Plota a trajetória de um ciclone a partir de posições já conhecidas.

Uso: python plot_ciclone.py
Requer: matplotlib e cartopy (na primeira execução, o cartopy baixa os
contornos do mapa, então é preciso ter internet).
"""
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt

# ---------------- Dados do ciclone: edite aqui ----------------
TITULO = "Trajetória do ciclone\n30/06 a 01/07/2020"
LON = [-52.40, -50.22, -49.19, -48.46, -47.95, -46.69, -45.82, -44.98, -43.45]
LAT = [-29.38, -30.56, -31.68, -32.66, -33.44, -34.33, -34.86, -35.01, -34.78]

# (índice do ponto, texto, deslocamento do rótulo em pontos)
ROTULOS = [
    (0, "30/06 - 12 UTC\n999 hPa", (-25, 45)),
    (-1, "01/07 - 12 UTC\n972 hPa", (25, 45)),
]
AREA = [-65, -35, -42, -22]  # oeste, leste, sul, norte
SAIDA = "trajetoria_ciclone.png"
# --------------------------------------------------------------

proj = ccrs.PlateCarree()
fig, ax = plt.subplots(figsize=(10, 8), subplot_kw={"projection": proj})
ax.set_extent(AREA, crs=proj)

ax.add_feature(cfeature.OCEAN, facecolor="#dcebf5")
ax.add_feature(cfeature.LAND, facecolor="#f3efe6")
ax.add_feature(cfeature.COASTLINE, linewidth=0.8)
ax.add_feature(cfeature.BORDERS, linewidth=0.6, edgecolor="gray")

grade = ax.gridlines(draw_labels=True, linewidth=0.5, color="gray",
                     alpha=0.5, linestyle="--")
grade.top_labels = grade.right_labels = False

ax.plot(LON, LAT, "--", color="black", linewidth=1.5, transform=proj, zorder=3)
ax.scatter(LON, LAT, s=70, color="#c0392b", edgecolor="black",
           transform=proj, zorder=4)

for i, texto, deslocamento in ROTULOS:
    ax.annotate(texto, xy=(LON[i], LAT[i]), xytext=deslocamento,
                textcoords="offset points", ha="center", fontsize=11,
                fontweight="bold", zorder=5,
                bbox={"facecolor": "white", "edgecolor": "#c0392b", "pad": 5},
                arrowprops={"arrowstyle": "-", "color": "#c0392b"})

ax.set_title(TITULO, fontsize=14)
fig.savefig(SAIDA, dpi=200, bbox_inches="tight")
print(f"Mapa salvo em {SAIDA}")
plt.show()
