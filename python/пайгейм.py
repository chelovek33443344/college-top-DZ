import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Машинка на дороге")

FPS = 60
clock = pygame.time.Clock()

# Дорога
ROAD_X = 150
ROAD_W = 100
SIDEWALK_COLOR = (60, 110, 60)
ROAD_COLOR = (50, 50, 50)
LINE_COLOR = (240, 240, 240)

DASH_H = 40
GAP = 40
scroll_y = 0

CAR_W, CAR_H = 34, 60
car_rect = pygame.Rect(0, 0, CAR_W, CAR_H)
car_rect.midbottom = (WIDTH // 2, HEIGHT - 80)
CAR_COLOR = (220, 40, 40)

speed = 5

# Препятствия
obstacles = []           # список прямоугольников-препятствий
spawn_timer = 0          # счётчик кадров до появления следующего
SPAWN_EVERY = 60         # новое препятствие каждые N кадров (60 кадров = 1 сек)
score = 0

OBST_COLORS = {
    "car": (40, 90, 200),        # синяя встречная машина
    "cone": (255, 140, 0),       # оранжевый столбик
}

font = pygame.font.SysFont("arial", 26, bold=True)
big_font = pygame.font.SysFont("arial", 44, bold=True)

game_over = False


def spawn_obstacle():
    """Создаёт случайное препятствие над экраном."""
    kind = random.choice(["car", "car", "cone"])  # машины чаще
    if kind == "car":
        w, h = CAR_W, CAR_H
    else:
        w, h = 26, 26
    x = random.randint(ROAD_X + 6, ROAD_X + ROAD_W - w - 6)
    obstacles.append({"rect": pygame.Rect(x, -h - 10, w, h), "kind": kind})


def draw_car(rect, color, is_player=False):
    """Рисует машинку в прямоугольнике rect."""
    body = rect.inflate(-10, 0) if is_player else rect.inflate(-6, 0)
    pygame.draw.rect(screen, color, body, border_radius=8)
    windshield = pygame.Rect(body.x + 4, body.y + 8, body.w - 8, 12)
    pygame.draw.rect(screen, (30, 30, 40), windshield, border_radius=4)
    if is_player:
        # фары спереди (сверху)
        pygame.draw.circle(screen, (255, 255, 200), (body.left + 6, body.top - 1), 3)
        pygame.draw.circle(screen, (255, 255, 200), (body.right - 6, body.top - 1), 3)
        # задние габариты
        pygame.draw.circle(screen, (255, 60, 60), (body.left + 6, body.bottom + 1), 3)
        pygame.draw.circle(screen, (255, 60, 60), (body.right - 6, body.bottom + 1), 3)
    else:
        # у встречной машины фары снизу (смотрит на игрока)
        pygame.draw.circle(screen, (255, 255, 200), (body.left + 6, body.bottom + 1), 3)
        pygame.draw.circle(screen, (255, 255, 200), (body.right - 6, body.bottom + 1), 3)


def draw_cone(rect):
    """Рисует оранжевый столбик с белой полосой."""
    pygame.draw.rect(screen, OBST_COLORS["cone"], rect, border_radius=4)
    band = pygame.Rect(rect.x + 2, rect.centery - 4, rect.w - 4, 8)
    pygame.draw.rect(screen, (255, 255, 255), band, border_radius=2)


def reset_game():
    global obstacles, score, spawn_timer, game_over
    obstacles = []
    score = 0
    spawn_timer = 0
    game_over = False
    car_rect.midbottom = (WIDTH // 2, HEIGHT - 80)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE and game_over:
                reset_game()

    if not game_over:
        # Управление
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            car_rect.x -= 5
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            car_rect.x += 5
        car_rect.x = max(ROAD_X + 4, min(car_rect.x, ROAD_X + ROAD_W - CAR_W - 4))

        # Прокрутка дороги
        scroll_y = (scroll_y + speed) % (DASH_H + GAP)

        # Появление препятствий
        spawn_timer += 1
        if spawn_timer >= SPAWN_EVERY:
            spawn_timer = 0
            spawn_obstacle()

        # Движение препятствий навстречу (вниз экрана)
        for obst in obstacles:
            obst["rect"].y += speed + 2   # препятствия едут чуть быстрее дороги

        # Убираем уехавшие за экран, начисляем очки
        before = len(obstacles)
        obstacles = [o for o in obstacles if o["rect"].top < HEIGHT]
        score += before - len(obstacles)

        # Проверка столкновений (немного уменьшаем хитбокс, чтобы честно)
        hitbox = car_rect.inflate(-12, -12)
        for obst in obstacles:
            if hitbox.colliderect(obst["rect"]):
                game_over = True

    # ---------- Рисование ----------
    screen.fill(SIDEWALK_COLOR)
    pygame.draw.rect(screen, ROAD_COLOR, (ROAD_X, 0, ROAD_W, HEIGHT))

    # Пунктирная центральная линия
    center_x = ROAD_X + ROAD_W // 2
    y = scroll_y - (DASH_H + GAP)
    while y < HEIGHT:
        pygame.draw.rect(screen, LINE_COLOR, (center_x - 2, y, 4, DASH_H))
        y += DASH_H + GAP

    # Боковые линии
    pygame.draw.rect(screen, LINE_COLOR, (ROAD_X - 3, 0, 4, HEIGHT))
    pygame.draw.rect(screen, LINE_COLOR, (ROAD_X + ROAD_W - 1, 0, 4, HEIGHT))

    # Препятствия
    for obst in obstacles:
        if obst["kind"] == "car":
            draw_car(obst["rect"], OBST_COLORS["car"])
        else:
            draw_cone(obst["rect"])

    # Машинка игрока
    draw_car(car_rect, CAR_COLOR, is_player=True)

    # Счёт
    score_text = font.render(f"Очки: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    # Экран проигрыша
    if game_over:
        over_text = big_font.render("АВаРИЯ!", True, (255, 255, 255))
        hint_text = font.render("Пробел — заново, Esc — выход", True, (255, 255, 255))
        screen.blit(over_text, over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30)))
        screen.blit(hint_text, hint_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()