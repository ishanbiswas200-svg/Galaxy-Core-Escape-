##################################################
#Name: Ishan Biswas
#Date: June 12, 2026
#Title: Galaxy Core Escape
#Purpose: Player protects the Galaxy Core from
#asteroids and drones while collecting crystals.
##################################################

import pygame
import random
import time

##################################################
#COLOURS
##################################################

BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
PURPLE = (150, 0, 255)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)

##################################################
#CONSTANTS
##################################################

ASTEROID_COUNT = 6      #total number of asteroids in the game at once
DRONE_COUNT = 3         #total number of drones that spawn in Sector 2+ at once
MAX_LIVES = 5           #how many lives the player starts with
MAX_ENERGY = 100        #maximum energy the Galaxy Core can hold

##################################################
#GLOBAL VARIABLES
##################################################

timer = 0               #controls the frame rate (set properly in initializeGame)
playerX = 400           #player's starting x position on screen
playerY = 500           #player's starting y position on screen

#lists to track each asteroid's x position, y position, and falling speed
asteroidX = [1] * ASTEROID_COUNT
asteroidY = [1] * ASTEROID_COUNT
asteroidSpeed = [1] * ASTEROID_COUNT

#lists to track each drone's x position, y position, and movement speed
droneX = [1] * DRONE_COUNT
droneY = [1] * DRONE_COUNT
droneSpeed = [1] * DRONE_COUNT

#stores positions for background stars
starX = [1] * 40
starY = [1] * 40

#starting position for the collectible crystal
crystalX = 100
crystalY = 100

##################################################
#Name: initializeGame
#Date: June 12, 2026
#Does: Creates screen and sets random positions
#Input: None
#Output: Screen
##################################################

def initializeGame():
    try:
        global timer, crystalX, crystalY

        pygame.init()                                              #starts up all pygame modules
        screen = pygame.display.set_mode((800, 600))               #creates the game window at 800x600
        pygame.display.set_caption("Galaxy Core Escape")           #sets the title shown on the window
        timer = pygame.time.Clock()                                #controls game speed (FPS)

        #give each asteroid a random starting position and falling speed
        for x in range(ASTEROID_COUNT):
            asteroidX[x] = random.randint(25, 775)
            asteroidY[x] = random.randint(0, 100)
            asteroidSpeed[x] = random.randint(3, 6)

        #spawn drones off the left side of the screen at random heights
        for x in range(DRONE_COUNT):
            droneX[x] = random.randint(-700, -100)
            droneY[x] = random.randint(50, 550)
            droneSpeed[x] = random.randint(4, 7)

        #place the first crystal at a random spot inside the screen
        crystalX = random.randint(50, 750)
        crystalY = random.randint(50, 550)

        #scatter 40 stars randomly across the background
        for x in range(40):
            starX[x] = random.randint(0, 800)
            starY[x] = random.randint(0, 600)

        return screen
    except:
        print("error in initializeGame")

##################################################
#Name: drawText
#Date: June 12, 2026
#Does: Draws text on screen at given position
#Input: screen, text, size, x, y, colour
#Output: None
##################################################

def drawText(screen, text, size, x, y, colour):
    try:
        font = pygame.font.SysFont(None, size)              #creates a font at the given size
        surface = font.render(text, True, colour)           #renders the text into something pygame can draw
        screen.blit(surface, (x, y))                        #draws that surface onto the screen
    except:
        print("error in drawText")

##################################################
#Name: drawLives
#Date: June 12, 2026
#Does: Displays remaining lives as red circles
#Input: screen, lives
#Output: None
##################################################

def drawLives(screen, lives):
    try:
        drawText(screen, "Lives:", 30, 10, 10, WHITE)                       #label for the lives display
        for x in range(lives):
            pygame.draw.circle(screen, RED, (100 + x * 25, 25), 10)         #one red circle per life, spaced 25px apart
    except:
        print("error in drawLives")

##################################################
#Name: drawScore
#Date: June 12, 2026
#Does: Displays score in the top right corner
#Input: screen, score
#Output: None
##################################################

def drawScore(screen, score):
    try:
        drawText(screen, "Score: " + str(score), 30, 620, 10, YELLOW)       #shows current score in yellow at top right
    except:
        print("error in drawScore")    

##################################################
#Name: drawEnergy
#Date: June 12, 2026
#Does: Displays Galaxy Core energy bar
#Input: screen, energy
#Output: None
##################################################

def drawEnergy(screen, energy):
    try:
        drawText(screen, "Core Energy", 25, 10, 50, CYAN)                  #label above the energy bar
        pygame.draw.rect(screen, WHITE, (10, 80, 200, 20), 2)              #white outline rectangle for the bar
        pygame.draw.rect(screen, CYAN, (10, 80, energy * 2, 20))           #filled part of the bar (shrinks as energy drops)
    except:
        print("error in drawEnergy")

##################################################
#Name: collisionDetection
#Date: June 12, 2026
#Does: Checks if two circles are overlapping
#Input: x1, y1, x2, y2, distance
#Output: True or False
##################################################

def collisionDetection(x1, y1, x2, y2, distance):
    try:
        #checks if two objects are touching using distance math
        if (x1 - x2) ** 2 + (y1 - y2) ** 2 < distance ** 2:
            return True
        else:
            return False
    except:
        print("error in collisionDetection")

##################################################
#Name: resetAsteroid
#Date: June 12, 2026
#Does: Sends an asteroid back above the screen
#Input: i (the asteroid number)
#Output: None
##################################################

def resetAsteroid(asteroidNum):    
    try:
        #puts asteroid back at a random position above the screen
        asteroidX[asteroidNum] = random.randint(25, 475)
        asteroidY[asteroidNum] = random.randint(-500, -50)
        asteroidSpeed[asteroidNum] = random.randint(3, 7)     #gives asteroids a new random speed
    except:
        print("error in resetAsteroid")

##################################################
#Name: resetDrone
#Date: June 12, 2026
#Does: Sends a drone back off the left side
#Input: i (the drone number)
#Output: None
##################################################

def resetDrone(droneNum):
    try:
        #respawns the drone off the left edge at a random height and speed
        droneX[droneNum] = random.randint(-700, -100)
        droneY[droneNum] = random.randint(50, 550)
        droneSpeed[droneNum] = random.randint(4, 8)
    except:
        print("error in resetDrone")

##################################################
#Name: resetCrystal
#Date: June 12, 2026
#Does: Moves the crystal to a new random spot
#Input: None
#Output: None
##################################################

def resetCrystal():
    try:
        global crystalX, crystalY
        #moves the crystal to a completely new random position inside the screen
        crystalX = random.randint(50, 750)
        crystalY = random.randint(50, 550)
    except:
        print("error in resetCrystal")

##################################################
#Name: drawPlayer
#Date: June 12, 2026
#Does: Draws the player spaceship
#Input: screen, x, y
#Output: None
##################################################

def drawPlayer(screen, x, y):
    try:
        shipX = int(x)    #type casting
        shipY = int(y)    #type casting

        #MAIN BODY
        pygame.draw.rect(screen, GREEN, (shipX - 10, shipY - 20, 20, 40))

        #LEFT WING
        pygame.draw.rect(screen, CYAN, (shipX - 25, shipY + 5, 15, 8))

        #RIGHT WING
        pygame.draw.rect(screen, CYAN, (shipX + 10, shipY + 5, 15, 8))

        #NOSE
        pygame.draw.circle(screen, WHITE, (shipX, shipY - 15), 5)

        #COCKPIT
        pygame.draw.circle(screen, WHITE, (shipX, shipY - 5), 4)

        #ENGINE GLOW
        pygame.draw.circle(screen, ORANGE, (shipX, shipY + 18), 5)
        pygame.draw.circle(screen, ORANGE, (shipX - 6, shipY + 16), 3)
        pygame.draw.circle(screen, ORANGE, (shipX + 6, shipY + 16), 3)

    except:
        print("error in drawPlayer")

##################################################
#Name: drawCore
#Date: June 12, 2026
#Does: Draws the Galaxy Core in the centre
#Input: screen
#Output: None
##################################################

def drawCore(screen):
    try:
        pygame.draw.circle(screen, PURPLE, (400, 300), 45)     #outer purple ring of the core
        pygame.draw.circle(screen, CYAN, (400, 300), 25)       #inner cyan glow layer
        pygame.draw.circle(screen, WHITE, (400, 300), 10)      #bright white center
    except:
        print("error in drawCore")

##################################################
#Name: drawStars
#Date: June 12, 2026
#Does: Draws background stars as small dots
#Input: screen
#Output: None
##################################################

def drawStars(screen):
    try:
        #draws all 40 stars using their pre-set random positions
        for x in range(40):
            pygame.draw.circle(screen, WHITE, (starX[x], starY[x]), 2)
    except:
        print("error in drawStars")
ddddddddddddddddddddddddddddddddddddddddddddddd
##################################################
#Name: movePlayer
#Date: June 12, 2026
#Does: Moves player with WASD keys
#Input: None
#Output: None
##################################################

def movePlayer():
    try:
        global playerX, playerY
        keys = pygame.key.get_pressed()         #checks which keys are currently held down
        if keys[pygame.K_w]:
            playerY -= 6                        #W moves up
        if keys[pygame.K_s]:
            playerY += 6                        #S moves down
        if keys[pygame.K_a]:
            playerX -= 6                        #A moves left
        if keys[pygame.K_d]:
            playerX += 6                        #D moves right

        # keep the player inside the screen boundaries
        if playerX < 20:
            playerX = 20
        if playerX > 780:
            playerX = 780
        if playerY < 20:
            playerY = 20
        if playerY > 580:
            playerY = 580
    except:
        print("error in movePlayer")

##################################################
#Name: drawAsteroids
#Date: June 12, 2026
#Does: Moves and draws all asteroids
#Input: screen
#Output: None
##################################################

def drawAsteroids(screen):
    try:
        for x in range(ASTEROID_COUNT):
            asteroidY[x] += asteroidSpeed[x]   #moves the asteroid down the screen each frame

            asteroidPosX = int(asteroidX[x])
            asteroidPosY = int(asteroidY[x])

            #MAIN ASTEROID BODY
            pygame.draw.circle(screen, ORANGE, (asteroidPosX, asteroidPosY), 18)

            #OUTLINE
            pygame.draw.circle(screen, RED, (asteroidPosX, asteroidPosY), 18, 3)

            #CRATER 1
            pygame.draw.circle(screen, RED, (asteroidPosX - 6, asteroidPosY - 5), 4)

            #CRATER 2
            pygame.draw.circle(screen, RED, (asteroidPosX + 5, asteroidPosY + 6), 5)

            #SMALL CRACK DETAIL
            pygame.draw.circle(screen, RED, (asteroidPosX - 3, asteroidPosY + 2), 2)

            #send the asteroid back to the top once it falls off the bottom
            if asteroidY[x] > 620:
                resetAsteroid(x)

    except:
        print("error in drawAsteroids")

##################################################
#Name: drawDrones
#Date: June 12, 2026
#Does: Moves and draws all drones
#Input: screen
#Output: None
##################################################

def drawDrones(screen):
    try:
        for x in range(DRONE_COUNT):
            droneX[x] += droneSpeed[x]     #moves the drone from left to right each frame

            droneXPos = int(droneX[x]) + 15
            droneYPos = int(droneY[x]) + 15

            #MAIN BODY
            pygame.draw.rect(screen, PURPLE, (droneXPos - 12, droneYPos - 10, 24, 20))

            #LEFT ARM/WING
            pygame.draw.rect(screen, CYAN, (droneXPos - 22, droneYPos - 5, 10, 6))

            #RIGHT ARM/WING
            pygame.draw.rect(screen, CYAN, (droneXPos + 12, droneYPos - 5, 10, 6))

            #SENSOR
            pygame.draw.circle(screen, RED, (droneXPos, droneYPos - 3), 5)

            #SENSOR CORE DETAIL
            pygame.draw.circle(screen, CYAN, (droneXPos + 1, droneYPos - 3), 2)

            #ENGINE/
            pygame.draw.circle(screen, ORANGE, (droneXPos, droneYPos + 10), 4)

            #SMALL SIDE LIGHTS
            pygame.draw.circle(screen, ORANGE, (droneXPos - 8, droneYPos + 8), 2)
            pygame.draw.circle(screen, ORANGE, (droneXPos + 8, droneYPos + 8), 2)

            #send the drone back off the left side once it exits the right edge
            if droneX[x] > 850:
                resetDrone(x)

    except:
        print("error in drawDrones")

##################################################
#Name: drawCrystal
#Date: June 12, 2026
#Does: Draws the collectible crystal as a diamond
#Input: screen
#Output: None
##################################################

def drawCrystal(screen):
    try:
        #MAIN CRYSTAL CORE
        pygame.draw.rect(screen, CYAN, (crystalX - 6, crystalY - 12, 12, 24))
        pygame.draw.rect(screen, WHITE, (crystalX - 4, crystalY - 10, 8, 20))

        #TOP GLOW
        pygame.draw.circle(screen, WHITE, (crystalX, crystalY - 14), 4)

        #CENTER SPARKLE
        pygame.draw.circle(screen, CYAN, (crystalX, crystalY), 3)

        #BOTTOM GLOW
        pygame.draw.circle(screen, WHITE, (crystalX, crystalY + 14), 4)

    except:
        print("error in drawCrystal")

##################################################
#Name: showSector
#Date: June 12, 2026
#Does: Shows the current sector name based on score
#Input: screen, score
#Output: None
##################################################

def showSector(screen, score):
    try:
        #picks the sector name and colour based on how high the score is
        if score < 150:
            colour = GREEN
            sector = "Sector 1"
        elif score < 300:
            colour = YELLOW
            sector = "Sector 2"
        elif score < 450:
            colour = ORANGE
            sector = "Sector 3"
        else:
            colour = RED
            sector = "Sector 4"
        drawText(screen, sector, 28, 350, 10, colour)
    except:
        print("error in showSector")

##################################################
#Name: increaseDifficulty
#Date: June 12, 2026
#Does: Speeds up asteroids as score goes up
#Input: score
#Output: None
##################################################

def increaseDifficulty(score):
    try:
        #sets a target speed based on the current score milestone
        if score >= 450:
            speed = 10
        elif score >= 250:
            speed = 8
        elif score >= 100:
            speed = 6
        else:
            speed = 0

        #only applies the speed boost if a milestone has been reached
        if speed > 0:
            for x in range(ASTEROID_COUNT):
                if asteroidSpeed[x] < speed:
                    asteroidSpeed[x] = speed    #forces slow asteroids up to the new minimum speed
    except:
        print("error in increaseDifficulty")

##################################################
#Name: showRules
#Date: June 12, 2026
#Does: Shows the rules screen, ESC goes back
#Input: screen
#Output: None
##################################################

def showRules(screen):
    try:
        viewing = True
        while viewing:
            screen.fill(BLACK)                  #clear the screen each frame

            drawText(screen, "GALAXY CORE ESCAPE RULES", 45, 150, 50, CYAN)

            #displays each rule as its own line of text
            drawText(screen, "Protect the Galaxy Core from asteroids and drones.", 32, 110, 150, WHITE)
            drawText(screen, "The Galaxy Core works as a safe zone for your ship.", 32, 115, 205, WHITE)
            drawText(screen, "Collect cyan crystals to restore Core Energy.", 32, 140, 260, WHITE)
            drawText(screen, "Drones appear at Sector 2 (score 150+).", 32, 160, 315, WHITE)
            drawText(screen, "Use WASD to move your ship around.", 32, 170, 370, WHITE)
            drawText(screen, "Reach score 600 to win.", 32, 255, 425, WHITE)
            drawText(screen, "ESC returns to Main Menu.", 32, 235, 480, WHITE)

            drawText(screen, "Press E to return", 35, 270, 530, YELLOW)

            pygame.display.update()
            pygame.event.pump()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_e]:
                viewing = False             #exits the rules screen when E is pressed

    except:
        print("error in showRules")
       
##################################################
#Name: mainMenu
#Date: June 12, 2026
#Does: Shows the main menu
#Input: screen
#Output: True to start, False to quit
##################################################

def mainMenu(screen):
    try:
        running = True
        while running:
            screen.fill(BLACK)                                          #clears the screen each frame
            drawText(screen, "GALAXY CORE ESCAPE", 70, 115, 120, CYAN)  #game title
            drawText(screen, "1 - PLAY", 45, 335, 280, GREEN)           #option to start the game
            drawText(screen, "2 - RULES", 45, 325, 350, YELLOW)         #option to view rules
            drawText(screen, "E - QUIT", 45, 335, 420, RED)             #option to quit
            pygame.display.update()
            pygame.event.pump()
            keys = pygame.key.get_pressed()
            if keys[pygame.K_1]:
                return True             #if player choses to play, return True to gameStart
            if keys[pygame.K_2]:
                showRules(screen)       #if player choses rules, go to rules screen
            if keys[pygame.K_e]:
                return False            #if player choses to quit, return False to gameStart
    except:
        print("error in mainMenu")
        return False

##################################################
#Name: mainGame
#Date: June 12, 2026
#Does: Runs the actual game
#Input: screen
#Output: None
##################################################

def mainGame(screen):
    try:
        global playerX, playerY
        running = True

        while running:
            #reset all game values at the start of each new round
            lives = MAX_LIVES
            energy = MAX_ENERGY
            gameOver = False
            score = 0
            frameCounter = 0    #tracks frames to control how fast the score goes up

            #reset all asteroids, drones, and the crystal to new positions
            for x in range(ASTEROID_COUNT):
                resetAsteroid(x)
            for x in range(DRONE_COUNT):
                resetDrone(x)
            resetCrystal()

            #put the player back in the starting position
            playerX = 400
            playerY = 500

            while gameOver == False:
                pygame.event.pump()

                keys = pygame.key.get_pressed()
                if keys[pygame.K_e]:
                    gameOver = True         #E exits back to menu mid-game
                    running = False

                frameCounter += 1

                #increase score by 1 every 12 frames (so it goes up gradually, not every frame)
                if frameCounter >= 12:
                  score += 1
                  frameCounter = 0    
               
                increaseDifficulty(score)             #checks if asteroids need to speed up

                screen.fill(BLACK)                    #clears the screen before drawing everything
                drawStars(screen)                     #background stars
                drawCore(screen)                      #draws the Galaxy Core in the center
                movePlayer()                          #handles WASD input and move player
                drawPlayer(screen, playerX, playerY)  #draws the player spaceship at its current position on the screen
                drawAsteroids(screen)                 #moves and draws all asteroids
                drawCrystal(screen)                   #draws the collectible crystal

                #only spawns drones once the player reaches Sector 2
                if score >= 150:
                    drawDrones(screen)

                #draws the lives, score, energy bar, and sector info on the screen
                drawLives(screen, lives)
                drawScore(screen, score)
                drawEnergy(screen, int(energy))
                showSector(screen, score)

                #checks if any asteroid hit the player
                for x in range(ASTEROID_COUNT):
                    if collisionDetection(playerX, playerY, asteroidX[x], asteroidY[x], 25):
                        lives -= 1
                        resetAsteroid(x)        #removes the asteroid that hit

                #checks if any drone hit the player (only in Sector 2+)
                if score >= 150:
                    for x in range(DRONE_COUNT):
                        if collisionDetection(playerX, playerY, droneX[x] + 15, droneY[x] + 15, 25):
                            lives -= 1
                            resetDrone(x)       #removes the drone that hit

                #checks if any asteroid hit the Galaxy Core
                for x in range(ASTEROID_COUNT):
                    if collisionDetection(400, 300, asteroidX[x], asteroidY[x], 60):
                        energy -= 5             #core loses energy when hit by asteroid
                        resetAsteroid(x)

                #checks if any drone hit the Galaxy Core (only in Sector 2+)
                if score >= 150:
                    for x in range(DRONE_COUNT):
                        if collisionDetection(400, 300, droneX[x], droneY[x], 60):
                            energy -= 10        # drones deal more damage than asteroids
                            resetDrone(x)

                #checks if the player collected the crystal
                if collisionDetection(playerX, playerY, crystalX, crystalY, 25):
                    if energy + 15 > 100:
                        energy = 100            #caps energy at 100 so it doesn't overflow
                    else:
                        energy += 15            #restores 15 energy points
                    resetCrystal()              #moves crystal to a new spot

                #ends the game if the player ran out of lives or the core lost all energy
                if lives <= 0 or energy <= 0:
                    gameOver = True

                #ends the game if the player hit the winning score
                if score >= 600:
                    gameOver = True

                pygame.display.update()
                timer.tick(60)          #sets the game to 60 frames per second

            #figures out if the player won or lost
            won = False
            if score >= 600:
                won = True

            #shows the end screen and waits for the player to choose what to do next
            showingEnd = True
            while showingEnd == True and running == True:
                screen.fill(BLACK)
                if won:
                    drawText(screen, "YOU WIN!", 80, 250, 180, GREEN)
                    drawText(screen, "Galaxy Core Saved", 40, 240, 280, CYAN)
                else:
                    drawText(screen, "GAME OVER", 80, 210, 180, RED)
                    drawText(screen, "Galaxy Core Destroyed", 50, 190, 280, ORANGE)
                drawText(screen, "Press R To Restart", 45, 250, 400, WHITE)
                drawText(screen, "Press E For Main Menu", 40, 225, 450, WHITE)
                pygame.display.update()
                pygame.event.pump()
                keys = pygame.key.get_pressed()
                if keys[pygame.K_r]:
                    showingEnd = False          #restarts the game loop
                if keys[pygame.K_e]:
                    running = False             #goes back to the main menu
                    showingEnd = False    

        pygame.quit()
    except:
        print("error in mainGame")    
       
##################################################
#Name: gameStart
#Date: June 12, 2026
#Does: Starts everything up
#Input: None
#Output: None
##################################################

def gameStart():
    try:
        screen = initializeGame()           #sets up the screen and all starting positions
        while True:
            if mainMenu(screen) == False:   #shows the main menu, and if player quits, ends program
                break
            mainGame(screen)                #otherwise, starts the game
    except:
        print("error starting game")

##################################################
#START GAME
##################################################

gameStart()