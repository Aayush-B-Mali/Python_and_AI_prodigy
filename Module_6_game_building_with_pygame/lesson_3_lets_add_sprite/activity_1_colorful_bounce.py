
import pygame
import random

# Initialize pygame
pygame.init()

# Create custom events
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

# Background colors
BLUE = pygame.Color("blue")
LIGHTBLUE = pygame.Color("lightblue")
DARKBLUE = pygame.Color("darkblue")

# Sprite colors
YELLOW = pygame.Color("yellow")
MAGENTA = pygame.Color("magenta")
ORANGE = pygame.Color("orange")
WHITE = pygame.Color("white")


# Create Sprite class
class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()

        # Create sprite surface
        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        # Get rectangle
        self.rect = self.image.get_rect()

        # Set random movement direction
        self.velocity = [
            random.choice([-1, 1]),
            random.choice([-1, 1])
        ]

    # Move sprite and detect boundaries
    def update(self):

        self.rect.move_ip(self.velocity)

        boundary_hit = False

        # Left and right boundaries
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True

        # Top and bottom boundaries
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

        # Trigger custom events
        if boundary_hit:
            pygame.event.post(
                pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT)
            )

            pygame.event.post(
                pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT)
            )

    # Change sprite color
    def change_color(self):
        self.image.fill(
            random.choice([YELLOW, MAGENTA, ORANGE, WHITE])
        )


# Change background color
def change_background_color():
    global bg_color

    bg_color = random.choice(
        [BLUE, LIGHTBLUE, DARKBLUE]
    )


# Create sprite group
all_sprites_list = pygame.sprite.Group()

# Create sprite
sp1 = Sprite(WHITE, 20, 30)

# Set random position
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)

# Add sprite to group
all_sprites_list.add(sp1)

# Create game window
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Colorful Bounce")

# Initial background color
bg_color = BLUE

# Game loop
exit = False
clock = pygame.time.Clock()

while not exit:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            exit = True

        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            sp1.change_color()

        elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
            change_background_color()

    # Update sprites
    all_sprites_list.update()

    # Fill background
    screen.fill(bg_color)

    # Draw sprites
    all_sprites_list.draw(screen)

    # Update display
    pygame.display.flip()

    # Control FPS
    clock.tick(240)

# Close pygame
pygame.quit()
