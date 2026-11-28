import matplotlib.pyplot as plt
import numpy as np

equipos = np.genfromtxt(
    "equiposChampions.csv", delimiter=",", skip_header=1, usecols=0, dtype=str
)
datos_numericos = np.genfromtxt(
    "equiposChampions.csv",
    delimiter=",",
    skip_header=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int,
)

ganados = datos_numericos[:, 0]
empatados = datos_numericos[:, 1]
perdidos = datos_numericos[:, 2]
goles_favor = datos_numericos[:, 3]
goles_contra = datos_numericos[:, 4]

puntos = ganados * 3 + empatados * 1 + perdidos * 0

diferencia_goles = goles_favor - goles_contra

orden = np.lexsort((-diferencia_goles, -puntos))
equipos_ord = equipos[orden]
puntos_ord = puntos[orden]
dg_ord = diferencia_goles[orden]

salida = np.column_stack(
    (equipos_ord, puntos_ord.astype(str), dg_ord.astype(str))
)
np.savetxt(
    "tabla_posiciones.csv",
    salida,
    delimiter=",",
    header="equipo,puntos,diferencia_goles",
    comments="",
    fmt="%s",
)

fig, ax = plt.subplots(figsize=(12, 6), facecolor="#CCEAE7")
ax.set_facecolor("#EAFBF9")

ax.bar(equipos_ord, puntos_ord, color="#18786F")
ax.set_title("Puntos Obtenidos por Equipo - Champions League")
ax.set_xlabel("Equipo")
ax.set_ylabel("Puntos")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    "puntos_champions.png", dpi=150, facecolor=fig.get_facecolor()
)
plt.close()
