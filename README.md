# 🚗 IA de Corrida com Rede Neural + Algoritmo Genético

Projeto da disciplina de Sistemas Inteligentes 3. Uma IA aprende a dirigir um carro numa pista 2D, **sem bibliotecas de ML**: a rede neural e o algoritmo genético foram implementados do zero com NumPy.

## Como funciona

O carro tem 5 sensores (radares) que medem a distância até a borda da pista. Uma rede neural lê essas distâncias e decide quanto virar e qual velocidade manter. Em vez de dados de treino, usamos **evolução**: várias redes aleatórias dirigem ao mesmo tempo, as melhores são combinadas e mutadas, e o ciclo se repete a cada geração.

### Rede neural (MLP)
| Camada | Neurônios | Ativação |
|---|---|---|
| Entrada | 5 (distâncias dos radares, normalizadas) | - |
| Oculta | 8 | tanh |
| Saída | 2 (ângulo e velocidade) | tanh |

### Algoritmo genético
- **População:** 30 carros por geração
- **Gerações:** 15
- **Tempo máximo por geração:** 6000 frames
- **Fitness:** `car.get_reward()` (distância percorrida)
- **Seleção:** elitismo, os 20% melhores passam intactos
- **Crossover:** uniforme (cada peso vem de um dos dois pais)
- **Mutação:** ruído gaussiano em parte dos pesos

## Estrutura

```
├── jogo.py                # jogo + rede neural + treino + modo demo
├── car.png                # sprite do carro
├── map.png                # pista
├── melhor_carro.npz       # pesos do melhor carro treinado
├── evolucao_fitness.png   # gráfico da evolução do fitness
```

## Como rodar

```bash
pip install pygame numpy matplotlib

python jogo.py        # treina a IA
python jogo.py demo   # roda o melhor carro salvo, sem treinar
```

## Resultados

![Evolução do fitness](evolucao_fitness.png)


- [Nome 3]
