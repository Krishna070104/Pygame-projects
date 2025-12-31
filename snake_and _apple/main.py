import pygame
from pygame.locals import *
import time
import random
Size = 40

class Apple:
    def __init__(self,surface):
        self.parent_screen = surface
        self.image = pygame.image.load("C:/Users/USER/Desktop/pygame project/snake_and _apple/resources/apple.jpg").convert()
        self.x = Size*3
        self.y = Size*3
    
    def draw(self):
        self.parent_screen.blit(self.image,(self.x,self.y))
        pygame.display.flip()
    def move(self):
        self.x = random.randint(0,19)*Size
        self.y = random.randint(0,19)*Size
class Snake:
    def __init__(self,surface,length):
        self.parent_screen = surface
        self.block = pygame.image.load("C:/Users/USER/Desktop/pygame project/snake_and _apple/resources/block.jpg").convert()
        self.x = [Size]*length
        self.y = [Size]*length
        self.direction = 'DOWN'
        self.length = length
    
    def increase_length(self):
        self.length+=1
        self.x.append(-1)
        self.y.append(-1)

    
    def draw(self):
        self.parent_screen.fill((110,110,5))
        for i in range(self.length):
           self.parent_screen.blit(self.block, (self.x[i], self.y[i]))
        pygame.display.flip()
    
    def walk(self):
        for i in range(self.length-1,0,-1):
            self.x[i] = self.x[i-1]
            self.y[i] = self.y[i-1]
        if self.direction == 'UP':
            self.y[0] -=Size
        if self.direction == 'DOWN':
            self.y[0] +=Size
        if self.direction == 'LEFT':
            self.x[0] -=Size     
        if self.direction == 'RIGHT':
            self.x[0] +=Size
        self.draw()
    
    def move_up(self):
        self.direction = 'UP'
    def move_down(self):
        self.direction = 'DOWN'
    def move_left(self):
        self.direction = 'LEFT'
    def move_right(self):
        self.direction = 'RIGHT'

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.surface = pygame.display.set_mode((800,800))
        self.surface.fill((110,110,5))
        self.snake = Snake(self.surface,1)
        self.snake.draw()
        self.apple = Apple(self.surface)
        self.apple.draw()
    

    def is_collision(self,x1,y1,x2,y2):
        if x1>=x2 and x1<x2+Size:
            if y1>=y2 and y1<y2+Size:
                return True
        return False
    
    def render_background(self):
        bg = pygame.image.load("C:/Users/USER/Desktop/pygame project/snake_and _apple/resources/background.jpg")
        self.surface.blit(bg, (0,0))
        
    def play(self):
        self.snake.walk()
        self.apple.draw()
        self.display_score()
        pygame.display.flip()
        # collision with apple
        if self.is_collision(self.snake.x[0],self.snake.y[0],self.apple.x,self.apple.y):
            sound = pygame.mixer.Sound("C:/Users/USER/Desktop/pygame project/snake_and _apple/resources/ding.mp3")
            pygame.mixer.Sound.play(sound)
            self.snake.increase_length()
            self.apple.move()

        #collision with itself
        for i in range(3,self.snake.length):
            if self.is_collision(self.snake.x[0],self.snake.y[0],self.snake.x[i],self.snake.y[i]):
                sound = pygame.mixer.Sound("C:/Users/USER/Desktop/pygame project/snake_and _apple/resources/crash.mp3")
                pygame.mixer.Sound.play(sound)
                raise "Game Over"
        # snake colliding with the boundries of the window
        if not (0 <= self.snake.x[0] <= 800 and 0 <= self.snake.y[0] <= 800):
            self.play_sound('crash')
            raise "Hit the boundry error"
    
    def display_score(self):
        font = pygame.font.SysFont('arial',30)
        score = font.render(f"Score: {self.snake.length}",True,(255,250,250))
        self.surface.blit(score,(650,10))
    def show_game_over(self):
        self.surface.fill((110,110,5))
        font =pygame.font.SysFont('arial',30)
        line1 = font.render(f"Game Over!! Your score is {self.snake.length}",True,(255,255,255))
        self.surface.blit(line1,(200,300))
        line2 = font.render("To play again press Enter. To exit press Escape!",True,(255,255,255))
        self.surface.blit(line2,(200,350))
        pygame.display.flip()
    
    def run(self):
        running  = True
        pause= False
        while running:
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                      running  = False

                    if event.key == K_RETURN:
                        pause = False
                    if not pause:
                        if event.key == K_UP:
                            self.snake.move_up()
                        if event.key == K_DOWN:
                            self.snake.move_down()
                        if event.key == K_LEFT:
                            self.snake.move_left()
                        if event.key == K_RIGHT:
                            self.snake.move_right()
            
                elif event.type == QUIT:
                   running  = False
            try:
                if not pause:
                    self.play()
            except Exception as e:
                self.show_game_over()
                pause = True
                self.snake = Snake(self.surface,1)
                self.apple = Apple(self.surface)
            time.sleep(0.2)



    
    

if __name__ == "__main__":
    game = Game()
    game.run()
   
    