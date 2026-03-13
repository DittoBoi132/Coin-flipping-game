import time
import pygame
import sys
import random
from pygame.locals import *
pygame.init()

#screen
screen = pygame.display.set_mode((800,600),RESIZABLE)
pygame.display.set_caption("Coin Flipper")

#colours
white = (255,255,255)
yellow = (255,255,0)
darkYellow = (169,150,74)
black = (0,0,0)
goodBlue = (0,176,240)
red = (255,0,0)
grey = (206, 206, 206)
brown = (185, 122, 87)

clock = pygame.time.Clock()
score = 0
lands = ""
row = 0
flips = 0

"""
probabilities
Heads: 25%
Tails: 60%
Side: 5%
Off: 10%
"""

#coin flipper
UB  = 39
LB = 40
def flip():
    global lands, row, flips
    flips += 1
    outcome = random.randint(0,100)
    if outcome <= UB:
        lands = "Heads"
        scoreGain(1)
        flipp()
        displayScreen()
        row += 1
    elif outcome >= LB and outcome <= 84:
        lands = "Tails"
        flipp()
        displayScreen()
        row = 0
    if outcome >= 85 and outcome <= 89:
        lands = "side"
        scoreGain(5)
        flipp()
        displayScore()
        displayLands()
        displayFlips()
        pygame.display.update()
        clock.tick(5)
    elif outcome >=90:
        lands = "Off the table"
        fallOff()
        flipp()
        screen.fill(grey)
        pygame.draw.rect(screen,brown,pygame.Rect(0,500,2000,1000))
        displayScore()
        displayLands()
        displayFlips()
        pygame.display.update()
        clock.tick(1)
        row = 0
    print(lands)
    print(outcome)
    print(row)
    print(flips)
    game()

#flipping
coinColor = yellow
height = 480
def flipping(height,coinColor):
    screen.fill(grey)
    pygame.draw.rect(screen,brown,pygame.Rect(0,500,2000,1000))
    pygame.draw.circle(screen,coinColor,(screen.get_width()//2,height),20)
    pygame.display.update()
    clock.tick(10)

def flipp():
    flipping(480,yellow)
    flipping(420,darkYellow)
    flipping(360,yellow)
    flipping(300,darkYellow)
    flipping(240,yellow)
    flipping(300,darkYellow)
    flipping(360,yellow)
    flipping(420,darkYellow)
    flipping(480,yellow)
    pygame.display.update()
 
#falls off
def fallOff():
    print("beep")
    scoreGain(-5)

#gain score
def scoreGain(num):
    global score
    for i in range(0,num):
        score += 1
        displayScore()
        pygame.display.update()
        
#display score
def displayScore():
    disScore = f"Score: {score}"
    font = pygame.font.SysFont("Times_new_roman", 12)
    txtsurf = font.render(disScore, True, black)
    screen.blit(txtsurf, (20,20))

#display Lnads
def displayLands():
    disLands = f"Lands: {lands}"
    font = pygame.font.SysFont("Times_new_roman", 12)
    txtsurf = font.render(disLands, True, black)
    screen.blit(txtsurf, (20,5))

#display flips
def displayFlips():
    disFlips = f"Flips: {flips}"
    font = pygame.font.SysFont("Times_new_roman", 12)
    txtsurf = font.render(disFlips, True, black)
    screen.blit(txtsurf, (20,35))

#screen
def displayScreen():
    screen.fill(grey)
    pygame.draw.rect(screen,brown,pygame.Rect(0,500,2000,1000))
    pygame.draw.rect(screen,yellow,pygame.Rect(screen.get_width()//2-20,490,40,10))
    

font = pygame.font.SysFont("Times_new_roman", 48)
text1 = font.render("EXIT", True, black)
text2 = font.render("PLAY", True, black)
text3 = font.render("ABOUT", True, black)
text4 = font.render("COIN FLIPPER", True, black)
text5 = font.render("HEADS", True, black)
text6 = font.render("TAILS", True, black)
text7 = font.render("PROBABILITY", True, black)
font = pygame.font.SysFont("Times_new_roman", 24)
text8 = font.render("Tails = 60%", True, black)
text9 = font.render("Heads = 25%", True, black)
text10 = font.render("Side = 5%", True, black)
text11 = font.render("Off the table = 10%", True, black)

#menu
def menu():
    menu = True
    while menu:
        rect1 = text1.get_rect(topleft = (screen.get_width() //2 - text1.get_width() // 2, screen.get_height() //2 + text1.get_height()+20))
        rect2 = text2.get_rect(topleft = (screen.get_width() //2 - text2.get_width() // 2, screen.get_height() //2))
        rect3 = text3.get_rect(topleft = (screen.get_width() //2 - text3.get_width() // 2, screen.get_height() //2 - text3.get_height()-20))
        screen.fill(goodBlue)
        screen.blit(text1, rect1)
        pygame.draw.rect(screen, (black),rect1, 5)
        screen.blit(text2, rect2)
        pygame.draw.rect(screen, (black),rect2, 5)
        screen.blit(text3, rect3)
        pygame.draw.rect(screen, (black),rect3, 5)
        screen.blit(text4,(screen.get_width() //2 - text4.get_width() // 2, screen.get_height() //2 - 175))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if rect1.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()
                    menu = False
                if rect2.collidepoint(event.pos):
                    menu = False
                    game()
                if rect3.collidepoint(event.pos):
                    menu = False
                    about()

#about
def about():
    global UB, LB
    About = True
    while About:
        rect1 = text1.get_rect(topleft = (screen.get_width() //2 - text1.get_width() // 2, screen.get_height() //2 + text1.get_height()+50))
        screen.fill(goodBlue)
        screen.blit(text1, rect1)
        pygame.draw.rect(screen, (black),rect1, 5)
        screen.blit(text7,(screen.get_width() //2 - text7.get_width() // 2, screen.get_height() //2 - 175))
        screen.blit(text8,(screen.get_width() //2 - text8.get_width() // 2, screen.get_height() //2 - 100))
        screen.blit(text9,(screen.get_width() //2 - text9.get_width() // 2, screen.get_height() //2 - 50))
        screen.blit(text10,(screen.get_width() //2 - text10.get_width() // 2, screen.get_height() //2))
        screen.blit(text11,(screen.get_width() //2 - text11.get_width() // 2, screen.get_height() //2 + 50))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if rect1.collidepoint(event.pos):
                    About = False
                    menu()

#game
def game():
    running = True
    while running:
        displayScreen()
        displayScore()
        displayLands()
        displayFlips()
        pygame.display.update()
        clock.tick(20)
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
                    menu()
                if event.key == K_SPACE:
                    running = False
                    flip()

        if row == 5:
            UB += 5
            LB += 5
            print("Boosted")
        
menu()
