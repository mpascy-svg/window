
# 1) Import the `pygame` library to create a game window and handle evets.
import pygame
# 2) Initialize all required pygame modules using `pygame.init()`.

pygame.init()
# 3) Create a display window (screen) using `pygame.display.set_mode((400, 500))`:
screen = pygame.display.set_mode((400, 500))
# a) These window width is 400 pixels.

# b) The window height is 500 pixels.

# 4) Create a variable `done = False` to control the main game loop.
done = False
# 5) Start the main loop using `while not done`:
while not done:
# (This loop keeps the window open until the user quits.)

# 6) Inside the loop, process all events using `pygame.event.get()`:

# a) Use a `for` loop to check each event in the event queue.

# b) If the event type is `pygame.QUIT` (user clicks close button):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # i) Call `pygame.quit()` to close the pygame window and stop pygame.

# i) Call `pygame.quit()` to close the pygame window and stop   \pygame.
    
# (This exits the game window.)

# 7) Update the display using `pygame.display.flip()`:
    pygame.display.flip()
# (This makes all changes visible on the screen after each loop iteration.)
# Load and scale images directly
background_image = pygame.transform.scale(
    pygame.image.load('background.png').convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT))

penguin_image = pygame.transform.scale(
    pygame.image.load('hello penguin.png').convert_alpha(), (200, 200))
penguin_rect = penguin_image.get_rect(center=(SCREEN_WIDTH // 2,
    SCREEN_HEIGHT // 2 - 30))



import pygame

# Initialize Pygame and screen dimensions
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500

# Initialize display surface and set title
display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Adding image and background image')

# Load and scale images directly
background_image = pygame.transform.scale(
    pygame.image.load('background.png').convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT))

penguin_image = pygame.transform.scale(
    pygame.image.load('penguin.png').convert_alpha(), (200, 200))
penguin_rect = penguin_image.get_rect(center=(SCREEN_WIDTH // 2,
    SCREEN_HEIGHT // 2 - 30))

# Initialize font, render text, and set text position
text = pygame.font.Font(None, 36).render('Hello World ', True,
    pygame.Color('black'))
text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        display_surface.blit(background_image, (0, 0))
        display_surface.blit(penguin_image, penguin_rect)
        display_surface.blit(text, text_rect)

        pygame.display.flip()

        clock.tick(30)

    pygame.quit()

if __name__ == '__main__':
    game_loop()