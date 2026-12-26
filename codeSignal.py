import pygame
import pygame.freetype
import sys
import asyncio
import random

HIGH_SCORE = 0
WIDTH,HEIGHT = 800,600
OBSTACLE_SIZE = 40
FPS=60
BLACK="#000000"
WHITE = "#EEEEEE"
DARK_BLUE="#162a98"
LIME="#0FBF0F"
PL_SPEED = 5

def spawn_obstacles(count):
    obstacles = []
    for _ in range(count):
        x = random.randint(0, WIDTH-OBSTACLE_SIZE)
        y = random.randint(-HEIGHT,0)
        rectangle = pygame.Rect(x, y, OBSTACLE_SIZE, OBSTACLE_SIZE)
        obstacles.append(rectangle)
    return obstacles

async def main():
    global HIGH_SCORE
    score = 0
    pygame.init()
    font = pygame.freetype.Font(None, 48)
    

    screen=pygame.display.set_mode((WIDTH,HEIGHT))
    pygame.display.set_caption('I am making something bru don\'t mind')
    running = True
    gameOver = False
    #rectangle = pygame.Rect(255,100,100,100)
    player=pygame.Rect(400,500,75,50)
    clock=pygame.time.Clock()
    obstacle_speed=4
    obstacles = spawn_obstacles(5)
    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and gameOver:
                    score=0
                    gameOver=False
                    player.topleft = (400,500)
                    obstacles = spawn_obstacles(5)
        if not gameOver:
            sc, sc_rect = font.render(f"Score: {score}","#000000")
            sc_rect.center = (WIDTH-100, 30)
            screen.fill(DARK_BLUE)
            screen.blit(sc,sc_rect)
            pygame.draw.rect(screen,LIME,player)
            for rectangle in obstacles:
                pygame.draw.rect(screen,BLACK,rectangle)
                rectangle.y+=obstacle_speed
                if rectangle.y>HEIGHT:
                    rectangle.x = random.randint(
                        0, WIDTH - OBSTACLE_SIZE
                    )
                    rectangle.y = random.randint(-100, 0)
                elif rectangle.y-obstacle_speed<0:
                    obstacle_speed=4
                else:
                    rectangle.y+=obstacle_speed
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                player.x-=PL_SPEED
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                player.y-=PL_SPEED
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player.x+=PL_SPEED
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                player.y+=PL_SPEED
            player.clamp_ip(screen.get_rect())
            for obstacle in obstacles:
                if player.colliderect(obstacle):
                    gameOver = True
                if obstacle.y>HEIGHT:
                    score+=5
            if score>HIGH_SCORE:
                HIGH_SCORE=score
        else:
            text,rect = font.render(f"You lose! - High Score: {HIGH_SCORE}", "#EEEEEE")
            rect.center = (WIDTH//2, HEIGHT//2)
            screen.fill("#000000")
            
            restart_text, restart_rect = font.render("To restart press R", WHITE)
            restart_rect.center = (WIDTH//2,HEIGHT//2 +50)

            screen.blit(text, rect)
            screen.blit(restart_text,restart_rect)
            keys = pygame.key.get_pressed()
                
        clock.tick(FPS)
        pygame.display.flip()
        await asyncio.sleep(0)
    pygame.quit()
        

asyncio.run(main())