import pygame
import random
import sys

pygame.init() 


WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone 🐦")


RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (135, 206, 250)
GREEN = (0, 200, 0)


gravity = 0.5 
bird_movement = 0 
game_active = True
score = 0 
list_pipe = []

game_state = "menu"

bird = pygame.Rect(50, HEIGHT//2, 34, 24)

pipe_width = 60 
pipe_gap = 150  
pipe_speed = 7
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1500)  



font = pygame.font.SysFont("Arial", 32)


def draw_button(rect, text, color=RED):
    pygame.draw.rect(screen, color, rect)
    button_text = font.render(text, True, WHITE)
    screen.blit(button_text, (rect.x + 20, rect.y + 10))


easy_button = pygame.Rect(WIDTH//2 - 100, 250, 200, 50)
medium_button = pygame.Rect(WIDTH//2 - 100, 320, 200, 50)
hard_button = pygame.Rect(WIDTH//2 - 100, 390, 200, 50)


def draw_bird():
    pygame.draw.rect(screen, BLUE, bird)

def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe)


def check_collision(pipes):
    for pipe in pipes:
        if bird.colliderect(pipe):
            return False
    if bird.top <= 0 or bird.bottom >= HEIGHT:
        return False
    return True


def display_score(score):
    score_surface = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_surface, (10, 10))


def make_pipe():
    pipe_height = random.randint(100, 400)
    bottom_pipe = pygame.Rect(WIDTH, pipe_height, pipe_width, HEIGHT - pipe_height)
    top_pipe = pygame.Rect(WIDTH, pipe_height - pipe_gap - 400, pipe_width, 400)
    return top_pipe, bottom_pipe

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if game_state == "menu":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if easy_button.collidepoint(event.pos):
                        pipe_gap, pipe_speed = 250, 4
                        game_state = "playing"
                    elif medium_button.collidepoint(event.pos):
                        pipe_gap, pipe_speed = 200, 5
                        game_state = "playing"
                    elif hard_button.collidepoint(event.pos):
                        pipe_gap, pipe_speed = 150, 7
                        game_state = "playing"

        elif game_state == "playing":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_movement = -8
            if event.type == SPAWNPIPE:
                list_pipe.extend(make_pipe())

        elif game_state == "game_over":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                bird.y = HEIGHT // 2
                bird_movement = 0
                list_pipe.clear()
                score = 0
                game_state = "menu"


    screen.fill(WHITE)
    if game_state == "menu":
            title = font.render("Choose Difficulty", True, BLACK)
            screen.blit(title, (WIDTH//2 - 150, 200))
            draw_button(easy_button, "Easy", GREEN)
            draw_button(medium_button, "Medium", YELLOW)
            draw_button(hard_button, "Hard", RED)

    elif game_state == "playing":
    
        bird_movement += gravity
        bird.y += bird_movement
        draw_bird()


        list_pipe = [pipe.move(-pipe_speed, 0) for pipe in list_pipe]
        draw_pipes(list_pipe)

                
        if not check_collision(list_pipe):
            game_state = "game_over"

        
        for pipe in list_pipe:
            if pipe.height > 50 and abs(pipe.centerx - bird.centerx) < pipe_speed:
                score += 0.25
        display_score(int(score))

    elif game_state == "game_over":
        game_over_surface = font.render("game over press sPACE", True, RED)
        screen.blit(game_over_surface, (40, HEIGHT//2))

    pygame.display.update()
    clock.tick(60)