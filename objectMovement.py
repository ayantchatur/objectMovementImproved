import pygame
pygame.init()
pygame.display.set_caption("Mario")
screen_width=700
screen_height=315
screen = pygame.display.set_mode((screen_width, screen_height))
background = pygame.image.load("background.png")

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load("character.png").convert_alpha()
        self.image=pygame.transform.scale(self.image, (70,84))
        self.rect = self.image.get_rect(center = (screen_width // 2, screen_height // 2))
        self.vel_x = 0
        self.vel_y = 0
        self.acceleration = 0.3
        self.friction = 0.02
        self.max_speed = 6

    def update(self, pressed_keys):
        if pressed_keys[pygame.K_UP]:
            self.vel_y -= self.acceleration
        if pressed_keys[pygame.K_DOWN]:
            self.vel_y += self.acceleration
        if pressed_keys[pygame.K_LEFT]:
            self.vel_x -= self.acceleration
        if pressed_keys[pygame.K_RIGHT]:
            self.vel_x += self.acceleration
        
        if not pressed_keys[pygame.K_UP] and not pressed_keys[pygame.K_DOWN]:
            if abs(self.vel_y) < self.friction:
                self.vel_y = 0
            else:
                self.vel_y -= self.friction * (1 if self.vel_y > 0 else -1)
        
        if not pressed_keys[pygame.K_LEFT] and not pressed_keys[pygame.K_RIGHT]:
            if abs(self.vel_x) < self.friction:
                self.vel_x = 0
            else:
                self.vel_y -= self.friction * (1 if self.vel_x > 0 else -1)

        self.vel_x = max(-self.max_speed, min(self.max_speed, self.vel_x))
        self.vel_y = max(-self.max_speed, min(self.max_speed, self.vel_y))

        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

        if self.rect.left < 0:
            self.rect.left = 0
            self.vel_x=0

        if self.rect.right > screen_width:
            self.rect.right = screen_width
            self.vel_x=0
        
        if self.rect.top < 0:
            self.rect.top = 0
            self.vel_y=0
        
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height
            self.vel_y=0

sprites = pygame.sprite.Group()

def startgame():
    player = Player()
    sprites.add(player)
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        
        pressed_keys = pygame.key.get_pressed()
        player.update(pressed_keys)
        screen.blit(background, (0,0))
        sprites.draw(screen)
        pygame.display.update()
        clock.tick(60)

startgame()