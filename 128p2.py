import pygame
pygame.init()
white=(100,50,50)
clock=pygame.time.Clock()
display=pygame.display.set_mode((500,500))
pygame.display.set_caption("PeRfEcT")
image=pygame.image.load('snakehead.png')
defaultimgsize=(100,100)
im=pygame.transform.scale(image,defaultimgsize)
defaultimgpos=(300,200)
while True:
    display.fill(white)
    display.blit(im,defaultimgpos)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            quit()
    pygame.display.flip()
    clock.tick(30)