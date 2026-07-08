import numpy as np
from scipy.signal import convolve2d

class AutomatoSIR:
    def __init__(self, linhas, colunas, p=0.3, d=5):
        self.linhas = linhas
        self.colunas = colunas
        self.p = p  # Probabilidade de infecção se houver >= 1 vizinho doente
        self.d = d  # Tempo (turnos) que a célula permanece infectada
        
        # Grid principal (0: Suscetível, 1: Infectado, 2: Recuperado)
        self.grid = np.zeros((linhas, colunas), dtype=int)
        
        # Matriz auxiliar para contar há quantos turnos a célula está doente
        self.tempo_infeccao = np.zeros((linhas, colunas), dtype=int)
        
        # Pacientes zero no meio da matriz
        meio_x, meio_y = linhas // 2, colunas // 2
        
        # Colocando um bloco 2x2 de infectados no centro para garantir a propagação
        self.grid[meio_x-1:meio_x+1, meio_y-1:meio_y+1] = 1
        
        self.historico = [self.grid.copy()]
        self.contagem = {'S': [], 'I': [], 'R': []}
        self._atualizar_contagem()

    def _atualizar_contagem(self):
        self.contagem['S'].append(np.sum(self.grid == 0))
        self.contagem['I'].append(np.sum(self.grid == 1))
        self.contagem['R'].append(np.sum(self.grid == 2))

    def iterar(self):
        # Matrizes do tempo t (novas) baseadas no tempo t-1 (atuais)
        novo_grid = self.grid.copy()
        novo_tempo = self.tempo_infeccao.copy()
        
        # Vizinhança de Moore (8 vizinhos, Distância de Chebyshev = 1)
        kernel = np.array([[1, 1, 1],
                           [1, 0, 1],
                           [1, 1, 1]])
                           
        suscetiveis = (self.grid == 0)
        infectados = (self.grid == 1)
        
        # Otimização Numpy: Conta vizinhos de uma vez usando convolução
        vizinhos_infectados = convolve2d(infectados.astype(int), kernel, mode='same', boundary='wrap')
        
        # --- REGRA 1: INFECÇÃO (S -> I) ---
        # Suscetíveis que têm 1 ou mais vizinhos infectados
        em_risco = suscetiveis & (vizinhos_infectados >= 1)
        # Sorteio da probabilidade 'p'
        nova_infeccao = em_risco & (np.random.rand(self.linhas, self.colunas) < self.p)
        
        # --- REGRA 2: RECUPERAÇÃO (I -> R) ---
        # Incrementa 1 turno de doença para quem já estava infectado
        novo_tempo[infectados] += 1
        # Se atingiu o tempo 'd', está curado
        curados = infectados & (novo_tempo >= self.d)
        
        # --- ATUALIZANDO O GRID PARA O TEMPO t ---
        novo_grid[nova_infeccao] = 1
        novo_tempo[nova_infeccao] = 0 # Inicia o relógio para os novos doentes
        
        novo_grid[curados] = 2
        novo_tempo[curados] = 0 # Zera o relógio (opcional, mas mantém a matriz limpa)
        
        # Salva o novo estado
        self.grid = novo_grid
        self.tempo_infeccao = novo_tempo
        self.historico.append(self.grid.copy())
        self._atualizar_contagem()