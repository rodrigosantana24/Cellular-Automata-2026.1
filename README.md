# 🦠 Modelo SIR Baseado em Autômatos Celulares para Simulação de Epidemias

Repositório dedicado ao projeto da disciplina de Autômatos Celulares. Este projeto implementa uma simulação bidimensional da propagação de uma epidemia utilizando o modelo matemático SIR (Suscetíveis, Infectados, Recuperados).

## Estrutura do Repositório

- `modelo_sir.py`: Contém a lógica orientada a objetos do Autômato Celular, implementada com otimização em matrizes.
- `gerar_figuras.py`: Script responsável por executar a simulação e gerar os mapas de calor (heatmaps) espaciais e os gráficos das curvas de contágio.
- `figuras/`: Diretório onde as figuras geradas na simulação são salvas.
- `prompts_ia.md`: Histórico completo das interações com a IA utilizadas como assistência durante a ideação e desenvolvimento.
- `artigo_final.pdf`: Artigo científico formatado (estilo Nature/Science) detalhando a metodologia e os resultados da simulação. *(A ser adicionado)*

## Tecnologias e Bibliotecas Utilizadas
- **Python 3**
- **NumPy**: Para manipulação eficiente e rápida das matrizes de estado.
- **SciPy**: Utilizado para o cálculo vetorizado da vizinhança de Moore via convolução 2D (`convolve2d`), evitando a lentidão de laços de repetição tradicionais.
- **Matplotlib**: Para renderização gráfica dos estados da matriz e evolução das populações.

## Sobre o Sistema
O modelo opera sobre um grid 2D com as seguintes regras de transição, atualizadas a cada turno (dia), baseadas na Vizinhança de Moore (8 vizinhos):

1. **Suscetível (0) ➔ Infectado (1)**: Uma célula saudável que possua **1 ou mais vizinhos infectados** possui uma probabilidade `p` de contrair a doença no próximo turno.
2. **Infectado (1) ➔ Recuperado (2)**: Uma célula infectada permanece doente por exatamente `d` turnos. Ao final desse período, torna-se curada.
3. **Recuperado (2)**: Célula imune. Não pode mais contrair a doença nem transmiti-la.

## Como Executar

1. Clone este repositório no seu ambiente local.
2. Certifique-se de instalar as dependências necessárias executando:
   ```bash
   pip install numpy scipy matplotlib
   ```
3. Para rodar a simulação de 100 dias e gerar os gráficos:
   ```bash
   python gerar_figuras.py
   ```
4. As figuras dos dias 1, 20, 50 e 100, bem como a curva epidêmica, estarão disponíveis na pasta `figuras/`.

### Evolução Espacial da Epidemia

![Dia 1](figuras/figura_dia_1.png)

![Dia 20](figuras/figura_dia_20.png)

![Dia 50](figuras/figura_dia_50.png)

![Dia 100](figuras/figura_dia_100.png)

### Curva de Contágio

![Curvas SIR](figuras/figura_curvas.png)

## Documentação e Links Importantes
- [Acesso aos Prompts de IA](prompts_ia.txt)
- [Acesso ao Artigo Científico - PDF](artigo_final.pdf)

---
**Autor**: Desenvolvido por Rodrigo Jose Sousa Santana, Desenvolvedor de Sistemas e graduando em Bacharelado em Sistemas de Informação na Universidade Federal Rural de Pernambuco (UFRPE).