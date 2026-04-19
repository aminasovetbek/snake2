import pygame
import random
import time

# Инициализация
pygame.init()

# Цвета
WHITE = (255, 255, 255)
YELLOW = (255, 255, 102)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)

# Размеры экрана
WIDTH = 600
HEIGHT = 400
BLOCK_SIZE = 20

dis = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake Game: Advanced Food')

clock = pygame.time.Clock()
snake_speed = 10

font_style = pygame.font.SysFont("bahnschrift", 25)

def message(msg, color):
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [WIDTH / 6, HEIGHT / 3])

# Класс для еды с весом и таймером
class Food:
    def __init__(self):
        self.spawn()

    def spawn(self):
        self.x = round(random.randrange(0, WIDTH - BLOCK_SIZE) / 20.0) * 20.0
        self.y = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / 20.0) * 20.0
        # Вес еды: 1 (обычная), 3 (супер-еда)
        self.weight = random.choice([1, 1, 1, 3]) 
        self.color = GREEN if self.weight == 1 else YELLOW
        # Таймер исчезновения для супер-еды (на 5 секунд)
        self.spawn_time = time.time()
        self.lifetime = 5 if self.weight == 3 else float('inf')

    def is_expired(self):
        return time.time() - self.spawn_time > self.lifetime

    def draw(self):
        pygame.draw.rect(dis, self.color, [self.x, self.y, BLOCK_SIZE, BLOCK_SIZE])

def gameLoop():
    game_over = False
    game_close = False

    x1 = WIDTH / 2
    y1 = HEIGHT / 2
    x1_change = 0
    y1_change = 0

    snake_List = []
    Length_of_snake = 1
    score = 0

    food = Food()

    while not game_over:

        while game_close == True:
            dis.fill(BLUE)
            message(f"You Lost! Score: {score}. Press Q-Quit or C-Play Again", RED)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -BLOCK_SIZE
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = BLOCK_SIZE
                    x1_change = 0

        # Проверка выхода за границы
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True
        
        x1 += x1_change
        y1 += y1_change
        dis.fill(BLACK)
        
        # Проверка таймера еды
        if food.is_expired():
            food.spawn()

        food.draw()
        
        snake_Head = [x1, y1]
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        for segment in snake_List:
            pygame.draw.rect(dis, WHITE, [segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE])

        # Отрисовка счета
        score_font = font_style.render(f"Score: {score}", True, YELLOW)
        dis.blit(score_font, [0, 0])

        pygame.display.update()

        # Если съели еду
        if x1 == food.x and y1 == food.y:
            score += food.weight
            Length_of_snake += food.weight
            food.spawn()

        clock.tick(snake_speed)

    pygame.quit()
    quit()

gameLoop()