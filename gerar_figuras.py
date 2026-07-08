import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import os
from programa import AutomatoSIR

os.makedirs('imagens', exist_ok=True)

# 1. Configuração da Simulação
linhas, colunas = 100, 100
dias_simulacao = 100

# p = 0.2 (20% de chance de pegar a doença se vizinho estiver doente)
# d = 7 (permanece 7 turnos doente)
modelo = AutomatoSIR(linhas, colunas, p=0.2, d=7)

print("Rodando a simulação (100 dias)...")
for _ in range(dias_simulacao):
    modelo.iterar()

# 2. Configurar Cores do Mapa de Calor (Heatmap)
# Azul (Suscetível = 0), Vermelho (Infectado = 1), Cinza (Recuperado = 2)
cmap = mcolors.ListedColormap(['#1f77b4', '#d62728', '#7f7f7f'])
bounds = [0, 1, 2, 3]
norm = mcolors.BoundaryNorm(bounds, cmap.N)

# 3. Gerar figuras do grid nos dias especificados
dias_para_salvar = [1, 20, 50, 100]

for dia in dias_para_salvar:
    plt.figure(figsize=(6, 6))
    plt.imshow(modelo.historico[dia], cmap=cmap, norm=norm)
    plt.title(f'Propagação SIR - Dia {dia}')
    
    # Customizando a legenda
    import matplotlib.patches as mpatches
    legenda_S = mpatches.Patch(color='#1f77b4', label='Suscetíveis')
    legenda_I = mpatches.Patch(color='#d62728', label='Infectados')
    legenda_R = mpatches.Patch(color='#7f7f7f', label='Recuperados')
    plt.legend(handles=[legenda_S, legenda_I, legenda_R], loc='upper right', bbox_to_anchor=(1.35, 1))
    
    plt.axis('off') # Oculta as bordas da matriz
    plt.savefig(f'imagens/figura_dia_{dia}.png', bbox_inches='tight', dpi=150)
    plt.close()
    print(f"Heatmap do Dia {dia} salvo.")

# 4. Gerar Gráfico Geral (Curva de Contágio)
plt.figure(figsize=(10, 5))
plt.plot(modelo.contagem['S'], label='Suscetíveis', color='#1f77b4', linewidth=2.5)
plt.plot(modelo.contagem['I'], label='Infectados', color='#d62728', linewidth=2.5)
plt.plot(modelo.contagem['R'], label='Recuperados', color='#7f7f7f', linewidth=2.5)

plt.title('Curvas SIR - Evolução ao Longo de 100 Dias')
plt.xlabel('Dias (Turnos)')
plt.ylabel('População (Células)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.savefig('imagens/figura_curvas.png', dpi=300, bbox_inches='tight')
plt.close()
print("Gráfico de curvas populacionais salvo com sucesso!")