import pygame
pygame.init()
screen = pygame.display.set_mode((800,500))
pygame.display.set_caption('My First Space Game!')
background_img = pygame.image.load('Space Invaders bg.webp')
player_img = pygame.image.load('space invaders player.png')
enemy_img = pygame.image.load('space invaders enemy.png')
bullet_img = pygame.image.load('Space invaders laser.png')
background = pygame.transform.scale(background_img,(800,500))
player = pygame.transform.scale(player_img,(150,100))
bullet = pygame.transform.scale(bullet_img,(20,30))
enemy = pygame.transform.scale(enemy_img,(70,70))

x = 340
y = 390
player_speed = 5
ex = 100
ey = 50
enemy_speed = 1
bx = 0
by = 0
bullet_speed = 4

shoot = False
score = 0
font = pygame.font.Font(None,40)

running = True
clock = pygame.time.Clock()
while running:
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bx = x + 58
                by = y
                shoot = True

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x > 0:
        x -= player_speed
    if keys[pygame.K_RIGHT] and x < 680:
        x += player_speed
    ex += enemy_speed
    if ex > 730:
        ex = 0
    if shoot:
        by -= bullet_speed
        player_bullet = pygame.Rect(bx,by,24,40)
        enemy_rect = pygame.Rect(int(ex),ey,70,70)
        if player_bullet.colliderect(enemy_rect):
            score+=1
            ex = 100
            ey = 50
    screen.blit(player,(x,y))
    screen.blit(enemy,(int(ex),ey))
    if shoot:
        screen.blit(bullet,(bx,by))
    score_text = font.render('Score:' + str(score),True,(255,255,255))
    screen.blit(score_text,(10,10))
    pygame.display.update()
    clock.tick(60)
pygame.quit()