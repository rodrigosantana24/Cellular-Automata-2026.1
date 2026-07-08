import numpy as np
from scipy.signal import convolve2d

"""/* Implementa o autômato SIR com propagação, contagem e recuperação. */"""

class AutomatoSIR:
    def __init__(self, linhas, colunas, p=0.3, d=5):
        self.linhas = linhas
        self.colunas = colunas
        self.p = p
        self.d = d
        
        self.grid = np.zeros((linhas, colunas), dtype=int)
        
        self.tempo_infeccao = np.zeros((linhas, colunas), dtype=int)
        
        meio_x, meio_y = linhas // 2, colunas // 2
        
        self.grid[meio_x-1:meio_x+1, meio_y-1:meio_y+1] = 1
        
        self.historico = [self.grid.copy()]
        self.contagem = {'S': [], 'I': [], 'R': []}
        self._atualizar_contagem()

    def _atualizar_contagem(self):
        self.contagem['S'].append(np.sum(self.grid == 0))
        self.contagem['I'].append(np.sum(self.grid == 1))
        self.contagem['R'].append(np.sum(self.grid == 2))

    def iterar(self):
        novo_grid = self.grid.copy()
        novo_tempo = self.tempo_infeccao.copy()
        
        kernel = np.array([[1, 1, 1],
                           [1, 0, 1],
                           [1, 1, 1]])
                           
        suscetiveis = (self.grid == 0)
        infectados = (self.grid == 1)
        
        vizinhos_infectados = convolve2d(infectados.astype(int), kernel, mode='same', boundary='wrap')
        
        em_risco = suscetiveis & (vizinhos_infectados >= 1)
        nova_infeccao = em_risco & (np.random.rand(self.linhas, self.colunas) < self.p)
        
        novo_tempo[infectados] += 1
        curados = infectados & (novo_tempo >= self.d)
        
        novo_grid[nova_infeccao] = 1
        novo_tempo[nova_infeccao] = 0
        
        novo_grid[curados] = 2
        novo_tempo[curados] = 0
        
        self.grid = novo_grid
        self.tempo_infeccao = novo_tempo
        self.historico.append(self.grid.copy())
        self._atualizar_contagem()