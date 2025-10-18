import pygame
import random

pygame.init()

# Define custom events
sprite_colour_change_event = pygame.USEREVENT + 1
background_colour_change_event = pygame.USEREVENT + 2

# Background colours
blue = pygame.Color("blue")
lightblue = pygame.Color("lightblue")
darkblue = pygame.Color("darkblue")

# Sprite colours
orange = pygame.Color("orange")
yellow = pygame.Color("yellow")
magenta = pygame.Color("magenta")
white = pygame.Color("white")

# Sprite class
class Sprite(pygame.sprite.Sprite):
    def __init__(self, width, height, colour):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(colour)
        self.rect = self.image.get_rect()

        self.velocity = [random.choice([-3, 3]), random.choice([-3, 3])]

    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False

        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

        if boundary_hit:
            pygame.event.post(pygame.event.Event(sprite_colour_change_event))
            pygame.event.post(pygame.event.Event(background_colour_change_event))

    def change_colour(self):
        self.image.fill(random.choice([orange, yellow, magenta, white]))

    def change_background_colour(self):
        global bg_colour
        bg_colour = random.choice([blue, lightblue, darkblue])
all_sprites_list = pygame.sprite.Group()
sp1 = Sprite(20, 30, white)
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
all_sprites_list.add(sp1)
screen = pygame.display.set_mode([500, 400])
pygame.display.set_caption("Colorful Bounce")
bg_colour = blue
clock = pygame.time.Clock()
exit_game = False
while not exit_game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True
        elif event.type == sprite_colour_change_event:
            sp1.change_colour()
        elif event.type == background_colour_change_event:
            sp1.change_background_colour()
    all_sprites_list.update()
    screen.fill(bg_colour)
    all_sprites_list.draw(screen)

    pygame.display.flip()
    clock.tick(200)

pygame.quit()
