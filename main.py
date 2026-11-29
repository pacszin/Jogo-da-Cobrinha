import pygame
from pygame.locals import *
from sys import exit
from random import randint, choice
import constants as const

#Iniciando o pygame
pygame.init()

def draw_snake(list_snake):
    for i in list_snake:
        pygame.draw.rect(screen, const.GREEN, (i[0], i[1], 20, 20))

#Algumas variáveis:
x_snake = randint(40,600)
y_snake = randint(50, 430)
x_apple = randint(40, 600)
y_apple = randint(50, 430)
x_control = 0
y_control = 0
list_snake = []
points = 0
initial = 1
alive = True
font = pygame.font.SysFont('comicsans', 40, True)
font2 = pygame.font.SysFont('comicsans', 30, True)

#Criando relógio
clock = pygame.time.Clock()

#Criando a janela
screen = pygame.display.set_mode((const.WIDTH, const.HEIGHT))
    #Nomeando a tela
pygame.display.set_caption(const.NAME)
    #Definindo o ícone de janela:
icon = pygame.image.load('python-logo-only.png')
pygame.display.set_icon(icon)

#Loop do jogo
while True:
    screen.fill(const.WHITE)
    clock.tick(const.FPS)
    msg_points = f'Pontos: {points}'
    msg_morte1 = f'Você morreu.'
    msg_morte2 = f'Pressione R para recomeçar'
    txt_points = font.render(msg_points, True, (0,0,0))
    txt_morte1 = font.render(msg_morte1, True, (0,0,0))
    txt_morte2 = font2.render(msg_morte2, True, (0,0,0))

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

        #Movimentação da cobra

        if event.type == KEYDOWN:
            if event.key == K_a:
                if x_control == const.VELOCIDADE:
                    pass
                else:
                    x_control = -const.VELOCIDADE
                    y_control = 0
            if event.key == K_d:
                if x_control == -const.VELOCIDADE:
                    pass
                else:
                    x_control = const.VELOCIDADE
                    y_control = 0
            if event.key == K_w:
                if y_control == const.VELOCIDADE:
                    pass
                else:
                    x_control = 0
                    y_control = -const.VELOCIDADE
            if event.key == K_s:
                if y_control == -const.VELOCIDADE:
                    pass
                else:
                    x_control = 0
                    y_control = const.VELOCIDADE
            if event.key == K_r and not alive:
                alive = True
                x_snake = randint(40,600)
                y_snake = randint(50, 430)
                x_apple = randint(40, 600)
                y_apple = randint(50, 430)
                x_control = 0
                y_control = 0
                list_snake = []
                points = 0
                initial = 1

    if alive:
        #Criando a cobra e a maça:
        x_snake += x_control
        y_snake += y_control

        snake = pygame.draw.rect(screen, const.WHITE, (x_snake, y_snake, 20, 20))
        apple = pygame.draw.rect(screen, const.RED, (x_apple, y_apple, 20, 20))

        #Colisão com a maçã:
        if snake.colliderect(apple):
            points += 1
            initial += const.GROW
            x_apple = randint(40, 600)
            y_apple = randint(50, 430)
            sobreposta = True
            while sobreposta:
                sobreposta = False
                for pedaco in list_snake:
                    if abs(pedaco[0] - x_apple) < 20 and abs(pedaco[1] - y_apple) < 20:
                        sobreposta = True
                    if sobreposta:
                        x_apple = randint(40, 600)
                        y_apple = randint(50, 430)

        #Colisão com a parede:
        if x_snake < 0 or x_snake > 620 or y_snake < 0 or y_snake > 460:
            alive = False

        #Impedindo a cobra de crescer infinitamente:
        if len(list_snake) > initial:
            del list_snake[0]

        #Desenhando a cobra:
        list_head = []
        list_head.append(x_snake)
        list_head.append(y_snake)
        list_snake.append(list_head)
        draw_snake(list_snake)
        

        #Colisão com o corpo:
        if list_snake.count([x_snake, y_snake]) > 1 and(x_control !=0 or y_control !=0):
            alive = False

        screen.blit(txt_points, (430, 40))

    else:
        screen.blit(txt_morte1, txt_morte1.get_rect(center=(const.WIDTH/2, const.HEIGHT/2 - 25)))
        screen.blit(txt_morte2, txt_morte2.get_rect(center=(const.WIDTH/2, const.HEIGHT/2 + 25)))
    
    pygame.display.update()
