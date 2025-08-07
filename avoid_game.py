import pygame
import random

# 게임 초기화
pygame.init()

# 화면 크기
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("공 피하기 게임")

# 색상
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# 플레이어 설정
player_size = 50
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - player_size - 10
player_speed = 7

obstacle_size = 50
obstacle_speed = 5
obstacles = [
    {"x": random.randint(0, WIDTH - obstacle_size), "y": -obstacle_size}
]
speed_increase_timer = 0
SPEED_INCREASE_INTERVAL = 2000  # 2초마다 속도 증가 (ms)
SPEED_INCREASE_AMOUNT = 0.5
obstacle_add_timer = 0
OBSTACLE_ADD_INTERVAL = 3000  # 3초마다 장애물 추가 (ms)

# 점수
score = 0
font = pygame.font.SysFont(None, 36)

clock = pygame.time.Clock()
running = True

while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 키 입력
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # 장애물 이동 및 화면 밖으로 나가면 재생성
    for obstacle in obstacles:
        obstacle["y"] += obstacle_speed
    for obstacle in obstacles:
        if obstacle["y"] > HEIGHT:
            obstacle["y"] = -obstacle_size
            obstacle["x"] = random.randint(0, WIDTH - obstacle_size)
            score += 1

    # 난이도 증가: 일정 시간마다 장애물 속도 증가
    elapsed = clock.get_time()
    speed_increase_timer += elapsed
    if speed_increase_timer >= SPEED_INCREASE_INTERVAL:
        obstacle_speed += SPEED_INCREASE_AMOUNT
        speed_increase_timer = 0

    # 장애물 추가: 일정 시간마다 새로운 장애물 추가
    obstacle_add_timer += elapsed
    if obstacle_add_timer >= OBSTACLE_ADD_INTERVAL:
        obstacles.append({"x": random.randint(0, WIDTH - obstacle_size), "y": -obstacle_size})
        obstacle_add_timer = 0

    # 충돌 체크
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    for obstacle in obstacles:
        obstacle_rect = pygame.Rect(obstacle["x"], obstacle["y"], obstacle_size, obstacle_size)
        if player_rect.colliderect(obstacle_rect):
            running = False

    # 그리기
    pygame.draw.rect(screen, BLUE, player_rect)
    for obstacle in obstacles:
        obstacle_rect = pygame.Rect(obstacle["x"], obstacle["y"], obstacle_size, obstacle_size)
        pygame.draw.rect(screen, RED, obstacle_rect)

    # 점수 표시
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # 속도 표시 (디버그용)
    # speed_text = font.render(f"Speed: {obstacle_speed:.1f}", True, BLACK)
    # screen.blit(speed_text, (10, 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
