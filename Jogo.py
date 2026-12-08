import pygame 
import sys
import math
import numpy as np
import random
import matplotlib.pyplot as plt
class Car:
    

    def __init__(self):
        # Carregar o sprite do carro e rotacioná-lo
        self.sprite = pygame.image.load('car.png').convert() # Convert acelera muito o processamento
        self.sprite = pygame.transform.scale(self.sprite, (CAR_SIZE_X, CAR_SIZE_Y))
        self.rotated_sprite = self.sprite 

        # self.position = [690, 740] # Posição inicial
        self.position = [830, 920] # Posição inicial
        self.angle = 0
        self.speed = 0
        self.oldPosition = [820, 910]

        self.speed_set = False # Flag para velocidade padrão posteriormente

        self.center = [self.position[0] + CAR_SIZE_X / 2, self.position[1] + CAR_SIZE_Y / 2] # Calcular o centro

        self.radars = [] # Lista para sensores / radares
        self.drawing_radars = [] # Radares a serem desenhados

        self.alive = True # Booleano para verificar se o carro colidiu

        self.distance = 0 # Distância percorrida
        self.time = 0 # Tempo decorrido

    def draw(self, screen):
        screen.blit(self.rotated_sprite, self.position) # Desenhar sprite
        self.draw_radar(screen) # OPCIONAL PARA SENSORES
        

    def draw_radar(self, screen):
        # Opcionalmente desenhar todos os sensores / radares
        for radar in self.radars:
            position = radar[0]
            pygame.draw.line(screen, (0, 255, 0), self.center, position, 1)
            pygame.draw.circle(screen, (0, 255, 0), position, 5)

    def check_collision(self, game_map):
        self.alive = True
        for point in self.corners:
            # Se qualquer canto tocar a cor da borda -> Colisão
            # Assume um formato retangular
            if game_map.get_at((int(point[0]), int(point[1]))) == BORDER_COLOR:
                self.alive = False
                break

    def check_radar(self, degree, game_map):
        length = 0
        x = int(self.center[0] + math.cos(math.radians(360 - (self.angle + degree))) * length)
        y = int(self.center[1] + math.sin(math.radians(360 - (self.angle + degree))) * length)

        # Enquanto não atingir a cor da borda e o comprimento < 300 (máximo) -> continuar avançando
        while not game_map.get_at((x, y)) == BORDER_COLOR and length < 300:
            length = length + 1
            x = int(self.center[0] + math.cos(math.radians(360 - (self.angle + degree))) * length)
            y = int(self.center[1] + math.sin(math.radians(360 - (self.angle + degree))) * length)

        # Calcular distância até a borda e adicionar à lista de radares
        dist = int(math.sqrt(math.pow(x - self.center[0], 2) + math.pow(y - self.center[1], 2)))
        self.radars.append([(x, y), dist])
    
    def update(self, game_map):
        # Definir a velocidade para 20 na primeira vez
        # Apenas quando houver 4 nós de saída com velocidade para cima e para baixo
        if not self.speed_set:
            self.speed = 20
            self.speed_set = True

        # Obter sprite rotacionado e mover na direção X correta
        # Não permitir que o carro se aproxime menos de 20px da borda
        self.oldPosition[0]=self.position[0]
        self.rotated_sprite = self.rotate_center(self.sprite, self.angle)
        self.position[0] += math.cos(math.radians(360 - self.angle)) * self.speed
        self.position[0] = max(self.position[0], 20)
        self.position[0] = min(self.position[0], WIDTH - 120)

        # Aumentar a distância e o tempo
        self.distance += self.speed
        self.time += 1
        
        # Mesmo para a posição Y
        self.oldPosition[1]=self.position[1]
        self.position[1] += math.sin(math.radians(360 - self.angle)) * self.speed
        self.position[1] = max(self.position[1], 20)
        self.position[1] = min(self.position[1], WIDTH - 120)
        
        # Calcular novo centro
        self.center = [int(self.position[0]) + CAR_SIZE_X / 2, int(self.position[1]) + CAR_SIZE_Y / 2]

        # Calcular os quatro cantos
        # O comprimento é metade do lado
        length = 0.5 * CAR_SIZE_X
        left_top = [self.center[0] + math.cos(math.radians(360 - (self.angle + 30))) * length, self.center[1] + math.sin(math.radians(360 - (self.angle + 30))) * length]
        right_top = [self.center[0] + math.cos(math.radians(360 - (self.angle + 150))) * length, self.center[1] + math.sin(math.radians(360 - (self.angle + 150))) * length]
        left_bottom = [self.center[0] + math.cos(math.radians(360 - (self.angle + 210))) * length, self.center[1] + math.sin(math.radians(360 - (self.angle + 210))) * length]
        right_bottom = [self.center[0] + math.cos(math.radians(360 - (self.angle + 330))) * length, self.center[1] + math.sin(math.radians(360 - (self.angle + 330))) * length]
        self.corners = [left_top, right_top, left_bottom, right_bottom]

        # Verificar colisões e limpar radares
        self.check_collision(game_map)
        self.radars.clear()

        # De -90 a 120 com passo de 45 verificar radar
        for d in range(-90, 120, 45):
            self.check_radar(d, game_map)

    def get_data(self):
        # Obter distâncias até a borda
        radars = self.radars
        return_values = [0, 0, 0, 0, 0]
        for i, radar in enumerate(radars):
            return_values[i] = int(radar[1] / 30)

        return return_values

    def is_alive(self):
        # Função básica de verificação de vida
        return self.alive

    def get_reward(self):
        # Calcular recompensa (talvez mudar?)
        return self.distance / (CAR_SIZE_X / 2)

    def rotate_center(self, image, angle):
        # Rotacionar o retângulo
        rectangle = image.get_rect()
        rotated_image = pygame.transform.rotate(image, angle)
        rotated_rectangle = rectangle.copy()
        rotated_rectangle.center = rotated_image.get_rect().center
        rotated_image = rotated_image.subsurface(rotated_rectangle).copy()
        return rotated_image



pygame.init()
WIDTH = 1920
HEIGHT = 1080

CAR_SIZE_X = 60    
CAR_SIZE_Y = 60

BORDER_COLOR = (255, 255, 255, 255) # Cor que causa colisão ao tocar
RED = (255, 0, 0)

info = pygame.display.Info()
win_w = int(info.current_w * 0.9)
win_h = int(win_w * HEIGHT / WIDTH) #mantem a proporcao
if win_h > info.current_h * 0.85:
    win_h = int(info.current_h * 0.85)
    win_w = int(win_h * WIDTH / HEIGHT)

screen = pygame.display.set_mode((win_w, win_h), pygame.RESIZABLE)
canvas = pygame.Surface((WIDTH, HEIGHT))# superficie "virtual" em tamanho real

# Configurações do relógio
# Configurações de fonte e carregamento do mapa
clock = pygame.time.Clock()
generation_font = pygame.font.SysFont("Arial", 30)
alive_font = pygame.font.SysFont("Arial", 20)
game_map = pygame.image.load('map.png').convert() # A conversão acelera muito o processamento
map_array = pygame.surfarray.array3d(game_map)

# Criar uma máscara para identificar a pista preta
track_mask = np.all(map_array == [0, 0, 0], axis=-1)
# Configurações da tela
pygame.display.set_caption("Jogo de Corrida com Curvas")
gen=0 # Atual geração
#rede neural: 5 entradas -> 8 ocultos -> 2 saídas 
class Brain:
    def __init__(self, n_in=5, n_hidden=8, n_out=2):
        self.w1 = np.random.randn(n_in, n_hidden) * 0.5
        self.b1 = np.zeros(n_hidden)
        self.w2 = np.random.randn(n_hidden, n_out) * 0.5
        self.b2 = np.zeros(n_out)

    def forward(self, x):
        h = np.tanh(x @ self.w1 + self.b1)
        return np.tanh(h @ self.w2 + self.b2) #saidas entre -1 e 1

    def copy(self):
        c = Brain()
        c.w1, c.b1, c.w2, c.b2 = self.w1.copy(), self.b1.copy(), self.w2.copy(), self.b2.copy()
        return c

    def mutate(self, rate=0.1, scale=0.3):
        #cada peso tem rate de chance de receber ruido gaussiano
        for p in (self.w1, self.b1, self.w2, self.b2):
            mask = np.random.rand(*p.shape) < rate
            p += mask * np.random.randn(*p.shape) * scale

def crossover(a, b):
    #cada peso do filho vem aleatoriamente do pai A ou do pai B
    child = Brain()
    for nome in ('w1', 'b1', 'w2', 'b2'):
        pa, pb = getattr(a, nome), getattr(b, nome)
        setattr(child, nome, np.where(np.random.rand(*pa.shape) < 0.5, pa, pb))
    return child

#MODO DEMO python jogo.py demo
if len(sys.argv) > 1 and sys.argv[1] == 'demo':
    d = np.load('melhor_carro.npz')
    brain = Brain()
    brain.w1, brain.b1, brain.w2, brain.b2 = d['w1'], d['b1'], d['w2'], d['b2']

    car = Car()
    while car.is_alive():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)

        entrada = np.array(car.get_data()) / 10.0
        saida = brain.forward(entrada)
        car.angle += saida[0] * 15
        car.speed = 12 + saida[1] * 8
        car.update(game_map)

        canvas.blit(game_map, (0, 0))
        car.draw(canvas)
        txt = generation_font.render(f"Demo  Fitness: {car.get_reward():.1f}", True, (0, 0, 0))
        canvas.blit(txt, (20, 20))
        frame = pygame.transform.smoothscale(canvas, screen.get_size())
        screen.blit(frame, (0, 0))
        pygame.display.flip()
        clock.tick(60)   #velocidade normal, pra dar pra acompanhar

    print(f"Demo terminou. Fitness final: {car.get_reward():.1f}")
    pygame.time.wait(2000)
    pygame.quit()
    sys.exit(0)

#algoritmo genetico
POP = 30 #carros por geracao
N_GEN = 15 #geracoes
MAX_FRAMES = 6000 #tempo max de cada geracao

brains = [Brain() for _ in range(POP)]
best_score = -1

hist_best = []
hist_media = []

for gen in range(1, N_GEN + 1):
    cars = [Car() for _ in range(POP)]
    frames = 0

    while frames < MAX_FRAMES:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit(0)

        alive = 0
        for car, brain in zip(cars, brains):
            if not car.is_alive():
                continue
            entrada = np.array(car.get_data()) / 10.0 #normaliza 0..1
            saida = brain.forward(entrada)
            car.angle += saida[0] * 15 #gira de -15 a +15 graus
            car.speed = 12 + saida[1] * 8 #velocidade de 4 a 20
            car.update(game_map)
            alive += 1

        if alive == 0:
            break

        canvas.blit(game_map, (0, 0))
        for car in cars:
            if car.is_alive():
                car.draw(canvas)
        txt = generation_font.render(f"Geração {gen}  Vivos {alive}", True, (0, 0, 0))
        canvas.blit(txt, (20, 20))

        frame = pygame.transform.smoothscale(canvas, screen.get_size())
        screen.blit(frame, (0, 0))
        pygame.display.flip()
        frames += 1

    #selecao
    scores = [c.get_reward() for c in cars]
    ordem = np.argsort(scores)[::-1]
    ranking = [brains[i] for i in ordem]
    print(f"Geração {gen}: melhor = {scores[ordem[0]]:.1f}")

    if scores[ordem[0]] > best_score:
        best_score = scores[ordem[0]]
        b = ranking[0]
        np.savez('melhor_carro.npz', w1=b.w1, b1=b.b1, w2=b.w2, b2=b.b2)

    hist_best.append(max(scores))
    hist_media.append(sum(scores) / len(scores))

    elites = ranking[:POP // 5] # 20% melhores
    novos = [e.copy() for e in elites] #elitismo: passam intactos
    while len(novos) < POP:
        pai, mae = random.sample(elites, 2)
        filho = crossover(pai, mae)
        filho.mutate()
        novos.append(filho)
    brains = novos

plt.figure(figsize=(8, 5))
plt.plot(range(1, len(hist_best) + 1), hist_best, label='Melhor fitness')
plt.plot(range(1, len(hist_media) + 1), hist_media, label='Fitness médio')
plt.xlabel('Geração')
plt.ylabel('Fitness (get_reward)')
plt.title('Evolução do fitness')
plt.legend()
plt.grid(True)
plt.savefig('evolucao_fitness.png', dpi=150)
plt.show()

pygame.quit()