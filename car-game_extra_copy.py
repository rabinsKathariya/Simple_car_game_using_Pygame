# Python PyGame library is used to create video games. This library includes several modules for playing sound, drawing graphics, handling mouse inputs, etc. It is also used to create client-side applications that can be wrapped in standalone executables.

# Function used:
    # pygame.init(): This command is used to initiate the pygame module.
    # pygame.display.set_mode((500,500)): This command is used to make a window of desired size, (width, height). The return value is a Surface Object which is the object where we perform different graphical operations.
    # pygame.display.set_caption(title = “”): This command is used to set the title of the window/ board.
    # pygame.event.get(): This is used to empty the event queue. If we do not call this, the window messages will start to pile up and, the game will become unresponsive in the opinion of the operating system.
    # pygame.QUIT: This is used to terminate the event when we click on the close button at the corner of the window.

import random
import time
import os
import pygame
import sys
pygame.mixer.init()
pygame.init()

playGround = pygame.display.set_mode((500,620))
pygame.display.set_caption("Car Game(NitroGlide)")
# pygame.display.update()  # it is necessery to update the display after some changes in the display otherwise it will not change what we want to add...

#for background music
pygame.mixer.music.load("D:\\Python-programs\\pygame\\musicForGames\\car-game-bg.mp3")
pygame.mixer.music.play(-1)

white = (255,255,255)
black = (0,0,0)
red =(255,0,0)
green = (0,255,0)
blue = (0,0,255)
milkyWhite = (255, 255, 255, 128)
grey = (119,118,110)
darkYellow = (195, 242, 7)

fps = 17

car_img = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\car6.jpg")
smallSizedCarImg = pygame.transform.rotate(pygame.transform.scale(car_img,(50,50)), 180)

car2 = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\car7.png")
fitCar2 = pygame.transform.scale(car2, (50,50))

car3 = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\car8.png")
fitCar3 = pygame.transform.scale(car3, (50,50))

background_img = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\backgroundImg.jpg")

grass_img = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\grass.jpg")
FitGrass_img = pygame.transform.scale(grass_img, (50, 580))

blackBackground = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\blackbg.png")
fitBlackBackground = pygame.transform.scale(blackBackground, (500,620))

# checking if heighScore file not exist, it creates a file named highScore and write 0 to the file.
if (not os.path.exists('D:\\Python-programs\\pygame\\car_game\\carGameHighScore.txt')):
    with open('D:\\Python-programs\\pygame\\carGameHighScore.txt', 'w') as f:
        f.write('0')

with open('D:\\Python-programs\\pygame\\car_game\\carGameHighScore.txt', 'r') as file:
        highestScore = file.read()   


setTime = pygame.time.Clock()

def Message(Size, Mess, x_axis, y_axis):
    font = pygame.font.SysFont(None, Size)
    rander = font.render(Mess, True, red)
    playGround.blit(rander, (x_axis,y_axis))

def Message2(Mess, size, x_pos, y_pos):
    font = pygame.font.SysFont(None, size)
    fontRender = font.render(Mess,True, red)
    playGround.blit(fontRender, (x_pos, y_pos))
    pygame.display.update()

def Message3(Mess, size, color, x_pos, y_pos):
    font = pygame.font.Font("D:\\Python-programs\\pygame\\fontForGames\\glamour_day\\Glamour Day.otf", size)
    fontRender = font.render(Mess,True, color)
    playGround.blit(fontRender, (x_pos, y_pos))

def Message4(Mess, Size, color, x_axis, y_axis):
    font = pygame.font.SysFont(None, Size)
    rander = font.render(Mess, True, color)
    playGround.blit(rander, (x_axis,y_axis))

def button(size, mess, x_pos, y_pos):
    pygame.draw.rect(playGround, milkyWhite, [x_pos, y_pos, 80, 30])
    Message(size, mess, x_pos, y_pos)
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x_pos<mouse[0]<x_pos+80 and y_pos<mouse[1]<y_pos+30:
        pygame.draw.rect(playGround, green, [x_pos, y_pos, 80, 30])
        Message(size, mess, x_pos, y_pos)
        if click==(1,0,0) and mess=='PLAY':
            game_loop()
        if click==(1,0,0) and mess=='QUIT':
            sys.exit()

def button2(Mess, size, color, x_pos, y_pos):
    Message3(Mess, size, color, x_pos, y_pos)
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x_pos<mouse[0]<x_pos+70 and y_pos<mouse[1]<y_pos+20:
        if click==(1,0,0) and Mess=='About us':
            termAndConditions()

def game_intro():
    intro = False
    while intro == False:

        playGround.blit(background_img, (0,0))
        button(45, 'PLAY', 150, 570)
        button(45, 'QUIT', 280, 570)
        button2('About us', 17, white, 420, 5)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
        pygame.display.update()

def termAndConditions():
    running = False
    while running == False:
        playGround.blit(fitBlackBackground, (0,0))
        Message4("Game Tittle : NitroGlide", 25, white, 20,10)
        Message4("Developer : Rabins Kathariya", 25, white, 20,40)
        Message4("Last Updated : 2024-08-26", 25, white, 20,70)
        Message4("Contact : insrab464@gmail.com", 25, white, 20,100)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_intro()
        pygame.display.update()

def car(x,y):
    playGround.blit(smallSizedCarImg, (x,y))
    playGround.blit(FitGrass_img, (0,40))
    playGround.blit(FitGrass_img, (450,40))
    if (0<x<44 or x>406 or y<40 or y>570):
        crash_sound = pygame.mixer.Sound("D:\\Python-programs\\pygame\\musicForGames\\car-crash.mp3")
        crash_sound.play()
        Message2("GAME OVER", 50, 140, 210)
        setTime.tick(0.70)
        game_intro()

def enemy_car(x_range, y_range):
    playGround.blit(fitCar2, (x_range, y_range))

def enemy_car2(x_range2, y_range2):
    playGround.blit(fitCar2, (x_range2, y_range2))

def car_crash(x,x_range,y,y_range, x_range2, y_range2):
    if x_range<x<x_range+45 and y_range<y<y_range+45 or x_range<x+45<x_range+45 and y_range<y<y_range+45:
        crash_sound = pygame.mixer.Sound("D:\\Python-programs\\pygame\\musicForGames\\car-crash.mp3")
        crash_sound.play()
        Message(50,"CRASHED!",160,200)
        pygame.display.update()
        time.sleep(1)
        game_intro()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
    elif x_range2<x<x_range2+45 and y_range2<y<y_range2+45 or x_range2<x+45<x_range2+45 and y_range2<y<y_range2+45:
        crash_sound = pygame.mixer.Sound("D:\\Python-programs\\pygame\\musicForGames\\car-crash.mp3")
        crash_sound.play()
        Message(50,"CRASHED!",160,200)
        pygame.display.update()
        time.sleep(1)
        game_intro()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

def displayScore(count):
    if int(count)>int(highestScore):
        Message3(f"High Score: {count}", 25, darkYellow, 280, 5)
        with open('D:\\Python-programs\\pygame\\car_game\\carGameHighScore.txt', 'w') as file:
            file.write(str(count))
    if int(count)<=int(highestScore):
        Message3(f"High Score: {highestScore}", 25, darkYellow, 280, 5)
    if int(count)==int(highestScore):
        Message3("New High Score!!", 25, darkYellow, 160, 250)
    pygame.draw.rect(playGround, red, [0, 40, 500, 1])
    Message3(f"Score: {count}", 25, darkYellow, 51, 5)

def displayLevels(count):
    if count>=0 and count<2:
        Message3("Easy Level", 30, darkYellow, 170, 300)
    if count>=40 and count<42:
        Message3("Medium Level", 30, darkYellow, 170, 300)
    if count>=100 and count<102:
        Message3("Hard Level", 30, darkYellow, 170, 300)
    if count>=200 and count<202:
        Message3("Advanced Level", 30, darkYellow, 170, 300)

def game_loop():
    x_change = 0
    y_change = 0
    x = 215
    y = 500
    x_range = random.randrange(50, 200)
    y_range = 40
    y_range2 = 40
    x_range2 = random.randrange(250, 400)
    count = 0
    
    game_over = False
    while game_over == False:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change=+10
                if event.key == pygame.K_RIGHT:
                    x_change=-10
                if event.key == pygame.K_UP:
                    y_change=+10
                if event.key == pygame.K_DOWN:
                    y_change=-10

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    x_change = 0
                if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                    y_change = 0

        playGround.fill(grey)
        car(x,y)
        enemy_car(x_range,y_range)
        enemy_car2(x_range2,y_range2)
        if count>=0 and count<=40:
            y_range += 15
            y_range2 += 15

        if count>40 and count<=100:
            y_range += 20
            y_range2 += 20

        if count>100 and count<=200:
            y_range += 25
            y_range2 += 22

        if count>200:
            y_range += 32
            y_range2 += 29
        
        if y_range>600 and y_range2>600:
            y_range = 40
            y_range2 = 40
            x_range = random.randrange(50, 200)
            x_range2 = random.randrange(250, 400)

            # to update the score card
            count = count + 2
        displayScore(count)
        displayLevels(count)
        car_crash(x,x_range,y,y_range,x_range2,y_range2)

        x = x - x_change
        y = y - y_change
        pygame.display.update()
        setTime.tick(fps)
game_intro()
pygame.quit()