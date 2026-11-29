import pygame
from pygame.locals import *
from sys import exit
from random import randint
import constants as const

#Iniciando o pygame
pygame.init()

#Criando a janela
screen = pygame.display.set_mode((const.WIDTH, const.HEIGHT))
    #Nomeando a tela
pygame.display.set_caption(const.NAME)
    #Definindo o ícone de janela:
icon = pygame.image.load('python-logo-only.png')
pygame.display.set_icon(icon)

#Loop do jogo
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        