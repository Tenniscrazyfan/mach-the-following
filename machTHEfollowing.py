import pygame

pygame.init()
playing = True
screen = pygame.display.set_mode((400,400))

candy_crush = pygame.image.load("images/candy crush.jpg")
subway_surfer = pygame.image.load("images/subway surfer.png")
temple_run = pygame.image.load("images/temple run.png")
ludo = pygame.image.load("images/ludo.png")
font = pygame.font.SysFont("Times New Roman", 20)

screen.fill("white")

while playing:
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos1 = pygame.mouse.get_pos()
            pygame.draw.circle(screen,"teal",pos1,20,0)

        if event.type == pygame.MOUSEBUTTONUP:
            pos2 = pygame.mouse.get_pos()
            pygame.draw.line(screen,"teal",pos1,pos2,2)
            pygame.draw.circle(screen,"teal")
        if event.type == pygame.QUIT:
            playing = False


    text1 = font.render("candy crush", True,"black")
    screen.blit(text1,(250,200))
    text2 = font.render("subway surfer", True, "black")
    screen.blit(text2,(250,250))
    text3 = font.render("temple run", True, "black")
    screen.blit(text3,(250,150))
    text4 = font.render("ludo", True, "black")
    screen.blit(text4,(250,100))

    screen.blit(candy_crush,(50,10))
    screen.blit(subway_surfer,(50,210))
    screen.blit(temple_run,(50,310))
    screen.blit(ludo,(50,110))



    pygame.display.update()