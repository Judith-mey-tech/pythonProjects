import pygame
pygame.init()

width, height = 500, 500

sc = pygame.display.set_mode((width,height))
clock = pygame.time.Clock()

prrint(pygame.image.get_extended())

while True:
    sc.fill(pygame.Color("white")))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        
    pygame.display.update()
    clock.tick(60)