import pygame
import random

class CoinRain:
    def __init__(self):
        pygame.init()
        
        self.width = 640
        self.height = 480
        self.window = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Coin Rain")

        self.robot_image = pygame.image.load(".\Images\/robot.png")
        self.coin_image = pygame.image.load(".\Images\coin.png")
        self.monster_image = pygame.image.load(".\Images\monster.png")

        self.reset_game()
        self.clock = pygame.time.Clock()
        self.main_loop()

    def reset_game(self):
        self.robot_x = self.width // 2 - self.robot_image.get_width() // 2
        self.robot_y = self.height - self.robot_image.get_height()
        self.robot_speed = 5

        self.coins = [] 
        self.monsters = [] 
        self.score = 0
        self.game_over = False

    def main_loop(self):
        while True:
            self.check_events()
            if not self.game_over:
                self.update_game()
            self.draw_window()
            self.clock.tick(60)

    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            exit()
        if keys[pygame.K_F2]:
            self.reset_game()

        if not self.game_over:
            if keys[pygame.K_LEFT]:
                self.robot_x -= self.robot_speed
            if keys[pygame.K_RIGHT]:
                self.robot_x += self.robot_speed

            self.robot_x = max(0, min(self.robot_x, self.width - self.robot_image.get_width()))

    def update_game(self):
        
        #randomly generate coins and monsters
        if random.randint(1, 20) == 1: 
            self.coins.append([random.randint(0, self.width - self.coin_image.get_width()), 0])
        if random.randint(1, 50) == 1: 
            self.monsters.append([random.randint(0, self.width - self.monster_image.get_width()), 0])

        #speed
        for coin in self.coins:
            coin[1] += 2 
        for monster in self.monsters:
            monster[1] += 3 

        #coin recipient
        for coin in self.coins[:]:
            if self.check_collision(self.robot_x, self.robot_y, self.robot_image, coin[0], coin[1], self.coin_image):
                self.coins.remove(coin)
                self.score += 1

        for monster in self.monsters[:]:
            if self.check_collision(self.robot_x, self.robot_y, self.robot_image, monster[0], monster[1], self.monster_image):
                self.game_over = True

        #remove coins and monsters
        self.coins = [coin for coin in self.coins if coin[1] < self.height]
        self.monsters = [monster for monster in self.monsters if monster[1] < self.height]

    def check_collision(self, x1, y1, image1, x2, y2, image2):
        rect1 = pygame.Rect(x1, y1, image1.get_width(), image1.get_height())
        rect2 = pygame.Rect(x2, y2, image2.get_width(), image2.get_height())
        return rect1.colliderect(rect2)

    def draw_window(self):

        self.window.fill((150, 90, 75)) 
        self.window.blit(self.robot_image, (self.robot_x, self.robot_y))

        for coin in self.coins:
            self.window.blit(self.coin_image, (coin[0], coin[1]))

        for monster in self.monsters:
            self.window.blit(self.monster_image, (monster[0], monster[1]))

        font = pygame.font.SysFont("Arial", 24)
        text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.window.blit(text, (10, 10))
        
        text_rest = font.render("F2: RESET GAME", True, (255, 255, 255))
        text_exit = font.render("Esc: EXIT", True, (255, 255, 255))

        self.window.blit(text_rest,(150,10))
        self.window.blit(text_exit,(400,10))

        if self.game_over:
            font = pygame.font.SysFont("Arial", 48)
            text = font.render("Game Over! Press F2 to Reset", True, (255, 0, 0))
            self.window.blit(text, (self.width // 2 - text.get_width() // 2, self.height // 2 - text.get_height() // 2))

        pygame.display.flip()


if __name__ == "__main__":
    CoinRain()