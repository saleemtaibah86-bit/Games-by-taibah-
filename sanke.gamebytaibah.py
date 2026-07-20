from multiprocessing import Value

import pygame # you can install this by the terminal
import random # this is for the food adding at the random places for the snake
import sys # this is for closing and opening the game clearly

#NOW LETS INITIALIZE THE PYGAME THIS ACTIVATE ALL THE TOOLS OF PYGAME AT THE BACKGROUND
pygame.init()

#NOW LETS ADD THE IDTH AND THE HEIGHT OF THE SCREEN FOR PLAYING
WIDTH , HEIGHT = 600,400
CELL_SIZE = 20 #(cell size is basically the snake and the food size which is 20 px (pixel))

# NOW LETS ADD THE COLORS AT OUR GAME WHICH'LL BE
WHITE = (255, 255, 255) #these are the rgb nuber of each color in the computer u can get it by searching at
RED = (255, 0, 0) #THIS WILL BE THE FOOD COLOR
GREEN = (0, 255, 0) #this is the snake color
BLACK = (0, 0, 0) #this will be the bg color

# NOW LETS SET THE DISPLAY OF THE SCREEN
screen = pygame.display.set_mode((WIDTH, HEIGHT)) #THIS WILL OPEN A SCREEN
pygame.display.set_caption("Taibah Snake Game") # this will show as the caption

# --- EXACT PATH FOR MP3 SOUND ---
pygame.mixer.init()
eating_sound = pygame.mixer.Sound("C:/Users/salee/plop.wav.mp3")

#NOW LETS CREATE THE FPS WHICH IS USE TO CONTROLL THE TIME of the snake
clock = pygame.time.Clock()

#now we have to create font for the score showing

font_style = pygame.font.SysFont("bahnschrift" , 25) #here u can adjust the font name and size

# showing the score of the person playing
def show_score(score):
    value = font_style.render("score :" + str(score) , True , WHITE)
    screen.blit(value, [10,10]) #this will stick the font at the top corner of the game

#now you might be wondering what is render and why is it use render is basically use so that it can c
#NOW LETS MAKE GAME LOOP
def game_loop():
    game_over = False
    # so this should be false so that the game can be continue
    
    x = WIDTH // 2 # this will set the position of the snake at the centre
    y = HEIGHT // 2
    
    x_change = 0
    y_change = 0
    
    snake_list = []
    snake_length = 1 # this will be the starting length of the body of the snake
    
    # now lets genertae a random number at the screen so tht the food can be placed at random places
    
    food_x = round(random.randrange(0, WIDTH - CELL_SIZE ) / CELL_SIZE) * CELL_SIZE
    # this has a long mathematical concept
    food_y = round(random.randrange(0, HEIGHT - CELL_SIZE ) / CELL_SIZE) * CELL_SIZE
    
    # ---MAIN LOOP----
    while not game_over:
        
        for event in pygame.event.get(): # so basically when the mouse is moved or a keyboard button is pres
            if event.type == pygame.QUIT:
                game_over = True
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -CELL_SIZE
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = CELL_SIZE
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -CELL_SIZE
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = CELL_SIZE
                    x_change = 0

        #-----NOW LETS PREPARE THE PREP FOR SNAKE COLLOSION AND MOVEMENT
        
        x += x_change
        y += y_change
        
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            
            game_over = True #this is for the exiting the game as soon as th esnake touches to the edges or th
            
        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, [food_x, food_y, CELL_SIZE, CELL_SIZE]) # this will draw a red box as foo
        snake_head = [x,y]
        snake_list.append(snake_head) # we took new coordinates of the snake appending wth the sanke and makin
        
        if len (snake_list) > snake_length:
            del snake_list[0] # this will delll the previous food cord as soon as a nww dood cc
            
        for block in snake_list [:-1]:
            if block == snake_head:
                game_over = True
                
        for i, block in enumerate(snake_list):
            pygame.draw.rect(screen, GREEN, [block[0], block[1], CELL_SIZE, CELL_SIZE])
            if i == len(snake_list) - 1:
                pygame.draw.rect(screen, BLACK, [block[0] + 5, block[1] + 5, 4, 4])
            
        show_score(snake_length - 1)
        pygame.display.update()
        
        if x == food_x and y == food_y:
            eating_sound.play()
            food_x = round(random.randrange(0, WIDTH - CELL_SIZE ) / CELL_SIZE) * CELL_SIZE
            food_y = round(random.randrange(0, HEIGHT - CELL_SIZE ) / CELL_SIZE) * CELL_SIZE
            snake_length += 1
            
        clock.tick(10)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    game_loop()

 

