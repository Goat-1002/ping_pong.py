import pygame,sys

pygame.init()

window_width,window_height = 300,400

window = pygame.display.set_mode((window_width,window_height))
pygame.display.set_caption('Ping Pong')

paddle_width,paddle_height = 80,10
paddle_x,paddle_y = window_width//2,window_height-20

font = pygame.font.Font(None,32)
score = 0
lives = 5

ball_radius = 5
ball_x,ball_y = window_width//2,window_height//2
ball_speed_x,ball_speed_y = 2,-2
black = (0,0,0)
white = (255,255,255)
green = (0,255,0)

game_over = False

while not game_over :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            game_over = True
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle_x > 0:
        paddle_x -= 5
    if keys[pygame.K_RIGHT] and paddle_x < window_width - paddle_width:
        paddle_x += 5
    window.fill(black)
    ball_x += ball_speed_x
    ball_y += ball_speed_y
    paddle = pygame.draw.rect(window,green,(paddle_x,paddle_y,paddle_width,paddle_height))
    ball = pygame.draw.circle(window,white,(ball_x,ball_y),ball_radius)
    ren = font.render(f"Score {score}",True,white)
    ren3 = font.render(f"Lives : {lives}",True,white)
    window.blit(ren,(10,10))
    window.blit(ren3,(110,10))
    pygame.time.delay(50)
    pygame.display.update()

    if ball.left <= 0 or ball.right >= window_width  :
        ball_speed_x *= -1

    if ball.top <= 0 :
        ball_speed_y *= -1

    if pygame.Rect.colliderect(paddle,ball):
        ball_speed_y *= -1
        score += 1

    if ball.bottom >= window_height :
        ball_speed_y *= -1
        lives -= 1

    if lives == 0 :
        game_over = True
        ren2 = font.render("GAME OVER", True, white)
        window.blit(ren2, (100, 100))
        pygame.display.update()


pygame.time.delay(50)
pygame.quit()
sys.exit()



