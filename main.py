import pygame, random, sys

WIDTH, HEIGHT = 900, 600
FPS = 60
ROAD_X, ROAD_W = 180, 540
CAR_W, CAR_H = 46, 82

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Street Racer")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
big = pygame.font.Font(None, 72)

def reset():
    player = pygame.Rect(WIDTH//2-CAR_W//2, HEIGHT-125, CAR_W, CAR_H)
    enemies = []
    return player, enemies, 0, 0, False

player, enemies, score, spawn_timer, game_over = reset()

def draw_car(rect, body, window):
    pygame.draw.rect(screen, body, rect, border_radius=8)
    pygame.draw.rect(screen, window, (rect.x+8, rect.y+10, rect.w-16, 22), border_radius=4)
    pygame.draw.rect(screen, window, (rect.x+8, rect.y+42, rect.w-16, 16), border_radius=4)
    pygame.draw.rect(screen, (25,25,25), (rect.x-4, rect.y+12, 7, 18), border_radius=3)
    pygame.draw.rect(screen, (25,25,25), (rect.right-3, rect.y+12, 7, 18), border_radius=3)
    pygame.draw.rect(screen, (25,25,25), (rect.x-4, rect.bottom-30, 7, 18), border_radius=3)
    pygame.draw.rect(screen, (25,25,25), (rect.right-3, rect.bottom-30, 7, 18), border_radius=3)

def draw():
    screen.fill((35, 145, 70))
    pygame.draw.rect(screen, (55,55,55), (ROAD_X, 0, ROAD_W, HEIGHT))
    pygame.draw.rect(screen, (235,235,235), (ROAD_X, 0, 8, HEIGHT))
    pygame.draw.rect(screen, (235,235,235), (ROAD_X+ROAD_W-8, 0, 8, HEIGHT))
    # dashed lane markings
    offset = int((score * 8) % 80)
    for y in range(-80+offset, HEIGHT, 80):
        pygame.draw.rect(screen, (245,245,245), (ROAD_X+ROAD_W//3, y, 7, 42))
        pygame.draw.rect(screen, (245,245,245), (ROAD_X+2*ROAD_W//3, y, 7, 42))
    draw_car(player, (35,110,235), (170,220,255))
    for e in enemies:
        draw_car(e, (220,55,55), (255,190,190))
    txt = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(txt, (20,20))
    if game_over:
        shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        shade.fill((0,0,0,150))
        screen.blit(shade, (0,0))
        t = big.render("GAME OVER", True, (255,255,255))
        screen.blit(t, t.get_rect(center=(WIDTH//2, HEIGHT//2-40)))
        s = font.render("Press R to restart or ESC to quit", True, (255,255,255))
        screen.blit(s, s.get_rect(center=(WIDTH//2, HEIGHT//2+30)))
    pygame.display.flip()

running=True
while running:
    dt=clock.tick(FPS)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running=False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE: running=False
            if event.key == pygame.K_r and game_over:
                player, enemies, score, spawn_timer, game_over = reset()

    if not game_over:
        keys=pygame.key.get_pressed()
        speed=360
        dx=(keys[pygame.K_d] or keys[pygame.K_RIGHT])-(keys[pygame.K_a] or keys[pygame.K_LEFT])
        dy=(keys[pygame.K_s] or keys[pygame.K_DOWN])-(keys[pygame.K_w] or keys[pygame.K_UP])
        player.x += int(dx*speed*dt)
        player.y += int(dy*speed*dt)
        player.x=max(ROAD_X+15, min(ROAD_X+ROAD_W-CAR_W-15, player.x))
        player.y=max(20, min(HEIGHT-CAR_H-15, player.y))

        spawn_timer += dt
        if spawn_timer > max(0.35, 0.9-score*0.003):
            spawn_timer=0
            lane=random.choice([0,1,2])
            x=ROAD_X+ROAD_W//6+lane*ROAD_W//3-CAR_W//2
            enemies.append(pygame.Rect(x,-CAR_H,CAR_W,CAR_H))

        enemy_speed=260+min(score*4,300)
        for e in enemies:
            e.y += int(enemy_speed*dt)
        enemies=[e for e in enemies if e.y < HEIGHT+20]
        score += int(dt*10)
        if any(player.colliderect(e.inflate(-8,-8)) for e in enemies):
            game_over=True
    draw()

pygame.quit()
sys.exit()
