# trabalho tcm I- CACSJR- condução bidimensional

import numpy as np
import matplotlib.pyplot as plt

# tamanho da malha
nx = 9
ny = 5

# matriz de temperatura
T = np.zeros((ny, nx))

# ======================
# condições de contorno
# ======================

# topo
T[0, :] = 100

# base
T[-1, :] = 25

# lado direito
T[:, -1] = 50

# ======================
# geometria em L
# ======================

placa = np.ones((ny, nx))

# corta a parte de baixo à direita
placa[3:, 5:] = 0

# ======================
# Gauss-Seidel
# ======================

max_iter = 5000
erro = 1e-4

for k in range(max_iter):
    T_ant = T.copy()

    for i in range(1, ny-1):
        for j in range(1, nx-1):

            if placa[i, j] == 1:

                # vizinhos (com cuidado nas bordas internas)
                Te = T[i, j+1] if placa[i, j+1] == 1 else T[i, j]
                Tw = T[i, j-1] if placa[i, j-1] == 1 else T[i, j]
                Tn = T[i-1, j] if placa[i-1, j] == 1 else T[i, j]
                Ts = T[i+1, j] if placa[i+1, j] == 1 else T[i, j]

                T[i, j] = (Te + Tw + Tn + Ts) / 4

    # calcula erro
    erro_atual = np.max(np.abs(T - T_ant))

    if k % 100 == 0:
        print("iteração:", k, "| erro:", erro_atual)

    if erro_atual < erro:
        print("\nconvergiu em", k, "iterações")
        break

# ======================
# resultado
# ======================

print("\ntemperaturas finais:\n")
print(T)

# ======================
# gráfico
# ======================

plt.contourf(T, levels=20)
plt.colorbar(label="Temperatura (°C)")
plt.title("Distribuição de temperatura")
plt.show()