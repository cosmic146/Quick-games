import pygame
import random

# Initialize Pygame
pygame.init()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Screen dimensions
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

# Block size
BLOCK_SIZE = 20

# FPS
FPS = 5

class Snake:
    def __init__(self):
        self.body = [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]]
        self.direction = [0, -BLOCK_SIZE]  # Up

    def move(self):
        head = [self.body[0][0] + self.direction[0], self.body[0][1] + self.direction[1]]
        self.body.insert(0, head)
        # Note: tail popping is handled in main loop

    def grow(self):
        # Growing is now handled in the main loop by not popping the tail
        pass

    def check_collision(self):
        head = self.body[0]
        # Wall collision
        if head[0] < 0 or head[0] >= SCREEN_WIDTH or head[1] < 0 or head[1] >= SCREEN_HEIGHT:
            return True
        # Self collision
        for segment in self.body[1:]:
            if head == segment:
                return True
        return False

class Food:
    def __init__(self, snake_body=None):
        if snake_body is None:
            snake_body = []
        while True:
            self.position = [random.randint(0, (SCREEN_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE,
                           random.randint(0, (SCREEN_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE]
            if self.position not in snake_body:
                break

    def respawn(self, snake_body):
        while True:
            new_position = [random.randint(0, (SCREEN_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE,
                           random.randint(0, (SCREEN_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE]
            if new_position not in snake_body:
                self.position = new_position
                break

def draw_snake(screen, snake):
    for segment in snake.body:
        pygame.draw.rect(screen, GREEN, (segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE))

def draw_food(screen, food):
    pygame.draw.rect(screen, RED, (food.position[0], food.position[1], BLOCK_SIZE, BLOCK_SIZE))

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()

    snake = Snake()
    food = Food(snake.body)
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and snake.direction != [BLOCK_SIZE, 0]:
                    snake.direction = [-BLOCK_SIZE, 0]
                elif event.key == pygame.K_RIGHT and snake.direction != [-BLOCK_SIZE, 0]:
                    snake.direction = [BLOCK_SIZE, 0]
                elif event.key == pygame.K_UP and snake.direction != [0, BLOCK_SIZE]:
                    snake.direction = [0, -BLOCK_SIZE]
                elif event.key == pygame.K_DOWN and snake.direction != [0, -BLOCK_SIZE]:
                    snake.direction = [0, BLOCK_SIZE]

        snake.move()

        if snake.body[0] == food.position:
            food.respawn(snake.body)
            score += 1
        else:
            snake.body.pop()

        if snake.check_collision():
            running = False

        screen.fill(BLACK)
        draw_snake(screen, snake)
        draw_food(screen, food)

        font = pygame.font.SysFont(None, 36)
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(FPS)

    # Game over screen
    screen.fill(BLACK)
    font = pygame.font.SysFont(None, 48)
    game_over_text = font.render("Game Over", True, WHITE)
    final_score_text = font.render(f"Final Score: {score}", True, WHITE)
    restart_text = font.render("Press R to Restart or Q to Quit", True, WHITE)
    screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50))
    screen.blit(final_score_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2))
    screen.blit(restart_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 50))
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                waiting = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()  # Restart the game
                    return
                elif event.key == pygame.K_q:
                    waiting = False

    pygame.quit()

if __name__ == "__main__":
    main()