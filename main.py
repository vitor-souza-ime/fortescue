import numpy as np
import matplotlib.pyplot as plt

# Função para plotar vetor fasorial
def plot_vector(ax, vector, label, color):
    ax.arrow(0, 0, vector.real, vector.imag,
             head_width=5, head_length=7, fc=color, ec=color, length_includes_head=True)
    ax.text(vector.real * 1.1, vector.imag * 1.1, label, color=color, fontsize=12)

# Função para converter fasor em forma de onda no tempo
def plot_fasor(fasor, t, label):
    return np.real(np.abs(fasor) * np.cos(t + np.angle(fasor)))

# Dados das tensões desequilibradas
V_a = 230 * np.exp(1j * np.deg2rad(0))
V_b = 220 * np.exp(1j * np.deg2rad(-120))
V_c = 210 * np.exp(1j * np.deg2rad(130))

V = np.array([V_a, V_b, V_c])

# Operador a
a = np.exp(1j * 2 * np.pi / 3)

# Matriz de transformação
A = (1/3) * np.array([
    [1,     1,      1],
    [1,     a,    a**2],
    [1,   a**2,     a]
])

# Componentes simétricas
V_seq = A @ V
V_0, V_1, V_2 = V_seq

print("Componente sequência zero (V0): {:.2f} ∠ {:.2f}°".format(np.abs(V_0), np.angle(V_0, deg=True)))
print("Componente sequência positiva (V1): {:.2f} ∠ {:.2f}°".format(np.abs(V_1), np.angle(V_1, deg=True)))
print("Componente sequência negativa (V2): {:.2f} ∠ {:.2f}°".format(np.abs(V_2), np.angle(V_2, deg=True)))

# Reconstrução das tensões originais
A_inv = np.array([
    [1, 1, 1],
    [1, a**2, a],
    [1, a, a**2]
])
V_reconst = A_inv @ V_seq

# Plotando vetores fasoriais
fig, axs = plt.subplots(1, 2, figsize=(14, 6))

# Vetores originais
axs[0].set_title('Tensões Desequilibradas (Fasores)')
plot_vector(axs[0], V_a, 'Va', 'r')
plot_vector(axs[0], V_b, 'Vb', 'g')
plot_vector(axs[0], V_c, 'Vc', 'b')
axs[0].set_xlim(-250, 250)
axs[0].set_ylim(-250, 250)
axs[0].axhline(0, color='black', linewidth=0.5)
axs[0].axvline(0, color='black', linewidth=0.5)
axs[0].set_xlabel('Parte Real (V)')
axs[0].set_ylabel('Parte Imaginária (V)')
axs[0].grid(True)
axs[0].set_aspect('equal')

# Vetores componentes simétricas
axs[1].set_title('Componentes Simétricas (Fasores)')
plot_vector(axs[1], V_0, 'V0 (Zero)', 'm')
plot_vector(axs[1], V_1, 'V1 (Positiva)', 'c')
plot_vector(axs[1], V_2, 'V2 (Negativa)', 'y')
axs[1].set_xlim(-50, 300)
axs[1].set_ylim(-50, 300)
axs[1].axhline(0, color='black', linewidth=0.5)
axs[1].axvline(0, color='black', linewidth=0.5)
axs[1].set_xlabel('Parte Real (V)')
axs[1].set_ylabel('Parte Imaginária (V)')
axs[1].grid(True)
axs[1].set_aspect('equal')

# Criando vetor de tempo
t = np.linspace(0, 2*np.pi, 500)

plt.figure(figsize=(14, 8))

# Tensões originais
plt.subplot(3, 1, 1)
plt.plot(t, plot_fasor(V_a, t, 'Va'), label='Va')
plt.plot(t, plot_fasor(V_b, t, 'Vb'), label='Vb')
plt.plot(t, plot_fasor(V_c, t, 'Vc'), label='Vc')
plt.title("Tensões Desequilibradas Originais")
plt.xlabel("Ângulo (rad)")
plt.ylabel("Tensão (V)")
plt.legend()
plt.grid(True)

# Componentes simétricas
plt.subplot(3, 1, 2)
plt.plot(t, plot_fasor(V_0, t, 'V0'), label='Sequência Zero (V0)')
plt.plot(t, plot_fasor(V_1, t, 'V1'), label='Sequência Positiva (V1)')
plt.plot(t, plot_fasor(V_2, t, 'V2'), label='Sequência Negativa (V2)')
plt.title("Componentes Simétricas de Fortescue")
plt.xlabel("Ângulo (rad)")
plt.ylabel("Tensão (V)")
plt.legend()
plt.grid(True)

# Tensões reconstruídas
plt.subplot(3, 1, 3)
plt.plot(t, plot_fasor(V_reconst[0], t, 'Va_reconst'), label='Va Reconstruída')
plt.plot(t, plot_fasor(V_reconst[1], t, 'Vb_reconst'), label='Vb Reconstruída')
plt.plot(t, plot_fasor(V_reconst[2], t, 'Vc_reconst'), label='Vc Reconstruída')
plt.title("Tensões Reconstruídas a partir das Componentes")
plt.xlabel("Ângulo (rad)")
plt.ylabel("Tensão (V)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
