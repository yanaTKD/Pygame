import pygame
import pickle

pygame.init()
screen_width = 1400
screen_height = 728
screen_size = (screen_width, screen_height)
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption('Rick and morty adventure')
pygame.display.set_icon(pygame.image.load("data/рик.png"))
clock = pygame.time.Clock()
FPS = 80

TILE_SIZE = 45

lifes = 3
level = 1
max_levels = 5
score = 0
pers_number = 2
end_of_game = 0
st = True

font_score = pygame.font.SysFont('Bauhaus 93', 30)

first_menu = True
second_menu = False
final_menu = False
game_over_menu = False

rick_1 = True
rick_2 = False
rick_3 = False
rick_4 = False
rick_5 = False
rick_6 = False
rick_7 = False

morty_1 = False
morty_2 = False
morty_3 = False
morty_4 = False
morty_5 = False
morty_6 = False


rick_final_28_1 = True
rick_final_28_2 = False
rick_final_28_3 = False
rick_final_28_4 = False
rick_final_28_5 = False

morty_final_28_1 = False

rick_final_18_1 = True
rick_final_18_2 = False
rick_final_18_3 = False
rick_final_18_4 = False
rick_final_18_5 = False

morty_final_18_1 = False
morty_final_18_2 = False
morty_final_18_3 = False

rick_final_10_1 = True
rick_final_10_2 = False
rick_final_10_3 = False
rick_final_10_4 = False
rick_final_10_5 = False
rick_final_10_6 = False

morty_final_10_1 = False
morty_final_10_2 = False


rick_final_3_1 = True
rick_final_3_2 = False
rick_final_3_3 = False
rick_final_3_4 = False
rick_final_3_5 = False
rick_final_3_6 = False

morty_final_3_1 = False
morty_final_3_2 = False
morty_final_3_3 = False
morty_final_3_4 = False
morty_final_3_5 = False

rick_final_1_1 = True
rick_final_1_2 = False
rick_final_1_3 = False
rick_final_1_4 = False
rick_final_1_5 = False

morty_final_1_1 = False
morty_final_1_2 = False
morty_final_1_3 = False
morty_final_1_4 = False

running = True

background_img = pygame.image.load('data/карт_6.png')
restart_img = pygame.image.load('data/restart_btn_2.png')
start_img = pygame.image.load('data/старт.png')
exit_img = pygame.image.load('data/выход.png')
window_img_1 = pygame.image.load('data/window.png')
window_img_2 = pygame.image.load('data/2 окно.png')
rick_button = pygame.image.load('data/кнопка_рик.png')
morty_button = pygame.image.load('data/кнопка_морти.png')
life_img = pygame.image.load('data/жизнь.png')
final_img = pygame.image.load('data/финал.png')
bullet_img = pygame.image.load('data/пуля.png')


pygame.mixer.music.load('data/music.mp3')
pygame.mixer.music.play(-1, 0.0, 4000)
pygame.mixer.music.set_volume(0.2)
trophey_sound = pygame.mixer.Sound('data/trophy.mp3')
trophey_sound.set_volume(0.1)
jumping_sound = pygame.mixer.Sound('data/jump.mp3')
jumping_sound.set_volume(0.5)


def Lifes_draw(lifes):
    x = 0
    y = 1190
    while x != lifes:
        screen.blit(life_img, (y, 10))
        y += 70
        x += 1


def Text_draw(text, font, kol, x, y):
    screen.blit(font.render(text, True, kol), (x, y))


def Level_reboot(level):
    if level > 5:
        pass
    else:
        if level == 4:
            player.reboot(50, 100)
        elif level == 5:
            player.reboot(100, 20)
        else:
            player.reboot(1350, 450)
        snail_group.empty()
        fluti_group.empty()
        plants_group.empty()
        bullets_group.empty()
        exit_group.empty()
        sun_group.empty()
        time_group.empty()
        trophey_group_1.empty()
        trophey_group_2.empty()
        trophey_group_3.empty()
        trophey_group_4.empty()
        trophey_group_5.empty()
        trophey_group_6.empty()
        trophey_group_7.empty()
        level_map = pickle.load(open(f'data/level_{level}', 'rb'))
        return World_map(level_map)


class World_map():
    def __init__(self, sp):
        self.spisok = []

        image = pygame.image.load('data/grass4.png')

        kol1 = 0
        for i in sp:
            kol2 = 0
            for x in i:
                if x == 1:
                    img = pygame.transform.scale(image, (TILE_SIZE, TILE_SIZE))
                    image_size = img.get_rect()
                    image_size.x = kol2 * TILE_SIZE
                    image_size.y = kol1 * TILE_SIZE
                    tile = (img, image_size)
                    self.spisok.append(tile)
                if x == 2:
                    img = pygame.transform.scale(image, (TILE_SIZE, TILE_SIZE))
                    image_size = img.get_rect()
                    image_size.x = kol2 * TILE_SIZE
                    image_size.y = kol1 * TILE_SIZE - 170
                    tile = (img, image_size)
                    self.spisok.append(tile)
                if x == 3:
                    blob = Snail(kol2 * TILE_SIZE, kol1 * TILE_SIZE - 20)
                    snail_group.add(blob)
                if x == 4:
                    fluti = Flutti(kol2 * TILE_SIZE, kol1 * TILE_SIZE - 30)
                    fluti_group.add(fluti)
                if x == 6:
                    plants = Poisonous_plants(kol2 * TILE_SIZE, kol1 * TILE_SIZE + (TILE_SIZE // 2))
                    plants_group.add(plants)
                if x == 20:
                    bullets = Bullet(kol2 * TILE_SIZE, kol1 * TILE_SIZE + (TILE_SIZE // 2))
                    bullets_group.add(bullets)
                if x == 8:
                    exit = Exit(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    exit_group.add(exit)
                if x == 9:
                    exit = Exit(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    exit_group.add(exit)
                if x == 10:
                    exit = Exit(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    exit_group.add(exit)
                if x == 11:
                    exit = Exit(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    exit_group.add(exit)
                if x == 17:
                    exit = Exit(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    exit_group.add(exit)
                if x == 7:
                    trophey = Trophy_1(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    trophey_group_1.add(trophey)
                if x == 12:
                    trophey = Trophy_2(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    trophey_group_2.add(trophey)
                if x == 13:
                    trophey = Trophy_3(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    trophey_group_3.add(trophey)
                if x == 14:
                    trophey = Trophy_4(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    trophey_group_4.add(trophey)
                if x == 15:
                    trophey = Trophy_5(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    trophey_group_5.add(trophey)
                if x == 16:
                    trophey = Trophy_6(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    trophey_group_6.add(trophey)
                if x == 30:
                    trophey = Trophy_7(kol2 * TILE_SIZE, kol1 * TILE_SIZE)
                    trophey_group_7.add(trophey)
                if x == 40:
                    sun = Sun(kol2 * TILE_SIZE, kol1 * TILE_SIZE - 30)
                    sun_group.add(sun)
                if x == 50:
                    time = Time(kol2 * TILE_SIZE, kol1 * TILE_SIZE - 30)
                    time_group.add(time)
                kol2 += 1
            kol1 += 1

    def draw_map(self):
        for i in self.spisok:
            screen.blit(i[0], i[1])


class Player():
    def __init__(self, x, y):
        self.kol1 = 0
        self.kol2 = 0

        self.lifes = 3
        self.right_animation = []
        self.left_animation = []

        if pers_number == 1:
            for i in range(1, 4):
                right_image = pygame.image.load(f'data/рикк_{i}.png')
                left_image = pygame.transform.flip(right_image, True, False)
                self.right_animation.append(right_image)
                self.left_animation.append(left_image)
        if pers_number == 2:
            for i in range(1, 4):
                right_image = pygame.image.load(f'data/моррти_{i}.png')
                left_image = pygame.transform.flip(right_image, True, False)
                self.right_animation.append(right_image)
                self.left_animation.append(left_image)

        self.image = self.right_animation[self.kol1]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.height_of_jump = 0
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.jump = False
        self.side = 0

    def update(self, game_over):
        global score
        global rick_1
        global rick_2
        global rick_3
        global rick_4
        global rick_5
        global rick_6
        global rick_7

        global morty_1
        global morty_2
        global morty_3
        global morty_4
        global morty_5
        global morty_6

        global end_of_game
        size_x = 0
        size_y = 0
        walking = 5

        if game_over == 0:
            key = pygame.key.get_pressed()
            if key[pygame.K_UP] and not self.jump:
                jumping_sound.play()
                self.height_of_jump = -15
                self.jump = True
            if not key[pygame.K_UP]:
                self.jump = False
            if key[pygame.K_LEFT]:
                size_x -= 5
                self.kol2 += 1
                self.side = -1
            if key[pygame.K_RIGHT]:
                size_x += 5
                self.kol2 += 1
                self.side = 1
            if not key[pygame.K_LEFT] and not key[pygame.K_RIGHT]:
                self.kol2 = 0
                self.kol1 = 0
                if self.side == 1:
                    self.image = self.right_animation[self.kol1]
                if self.side == -1:
                    self.image = self.left_animation[self.kol1]

            if self.kol2 > walking:
                self.kol2 = 0
                self.kol1 += 1
                if self.kol1 >= len(self.right_animation):
                    self.kol1 = 0
                if self.side == 1:
                    self.image = self.right_animation[self.kol1]
                if self.side == -1:
                    self.image = self.left_animation[self.kol1]

            self.height_of_jump += 1
            if self.height_of_jump > 10:
                self.height_of_jump = 10
            size_y += self.height_of_jump

            for i in world.spisok:
                if i[1].colliderect(self.rect.x + size_x, self.rect.y, self.width, self.height):
                    size_x = 0
                if i[1].colliderect(self.rect.x, self.rect.y + size_y, self.width, self.height):
                    if self.height_of_jump < 0:
                        size_y = i[1].bottom - self.rect.top
                        self.height_of_jump = 0
                    elif self.height_of_jump >= 0:
                        size_y = i[1].top - self.rect.bottom
                        self.height_of_jump = 0

            if pygame.sprite.spritecollide(self, snail_group, False):
                game_over = -1
                self.lifes -= 1
            if pygame.sprite.spritecollide(self, fluti_group, False):
                game_over = -1
                self.lifes -= 1
            if pygame.sprite.spritecollide(self, plants_group, False):
                game_over = -1
                self.lifes -= 1
            if pygame.sprite.spritecollide(self, bullets_group, False):
                game_over = -1
                self.lifes -= 1
            if pygame.sprite.spritecollide(self, sun_group, False):
                game_over = -1
                self.lifes -= 1
            if pygame.sprite.spritecollide(self, time_group, False):
                game_over = -1
                self.lifes -= 1
            if pygame.sprite.spritecollide(self, exit_group, False):
                game_over = 1

            self.rect.x += size_x
            self.rect.y += size_y

            if self.lifes == 0:
                self.lifes = 3
                end_of_game = 2
                game_over = 2

        if rick_1:
            screen.blit(pygame.image.load('data/рикус_1.png'), (0, 100))
            if button.draw():
                rick_1 = False
                morty_1 = True
        if morty_1:
            screen.blit(pygame.image.load('data/мортис_1.png'), (219, 92))
            if button2.draw():
                morty_1 = False
                rick_2 = True
        if rick_2:
            screen.blit(pygame.image.load('data/рикус_2.png'), (0, 100))
            if button.draw():
                rick_2 = False
                morty_2 = True
        if morty_2:
            screen.blit(pygame.image.load('data/мортис_2.png'), (219, 92))
            if button2.draw():
                morty_2 = False
                rick_3 = True
        if rick_3:
            screen.blit(pygame.image.load('data/рикус_3.png'), (0, 100))
            if button.draw():
                rick_3 = False
                morty_3 = True
        if morty_3:
            screen.blit(pygame.image.load('data/мортис_3.png'), (219, 92))
            if button2.draw():
                morty_3 = False
                rick_4 = True
        if rick_4:
            screen.blit(pygame.image.load('data/рикус_4.png'), (0, 100))
            if button.draw():
                rick_4 = False
                morty_4 = True
        if morty_4:
            screen.blit(pygame.image.load('data/мортис_4.png'), (219, 92))
            if button2.draw():
                morty_4 = False
                morty_5 = True
        if morty_5:
            screen.blit(pygame.image.load('data/мортис_5.png'), (219, 92))
            if button2.draw():
                morty_5 = False
                rick_5 = True
        if rick_5:
            screen.blit(pygame.image.load('data/рикус_5.png'), (0, 100))
            if button.draw():
                rick_5 = False
                morty_6 = True
        if morty_6:
            screen.blit(pygame.image.load('data/мортис_6.png'), (219, 92))
            if button2.draw():
                morty_6 = False
                rick_6 = True
        if rick_6:
            screen.blit(pygame.image.load('data/рикус_6.png'), (0, 100))
            if button.draw():
                rick_6 = False
                rick_7 = True
        if rick_7:
            screen.blit(pygame.image.load('data/рикус_7.png'), (0, 100))
            if button.draw():
                rick_7 = False

        Lifes_draw(self.lifes)

        screen.blit(self.image, self.rect)
        return game_over

    def reboot(self, x, y):
        self.right_animation = []
        self.left_animation = []
        self.kol1 = 0
        if pers_number == 1:
            for i in range(1, 4):
                right_image = pygame.image.load(f'data/рикк_{i}.png')
                left_image = pygame.transform.flip(right_image, True, False)
                self.right_animation.append(right_image)
                self.left_animation.append(left_image)
        if pers_number == 2:
            for i in range(1, 4):
                right_image = pygame.image.load(f'data/моррти_{i}.png')
                left_image = pygame.transform.flip(right_image, True, False)
                self.right_animation.append(right_image)
                self.left_animation.append(left_image)

        self.image = self.right_animation[self.kol1]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.height_of_jump = 0
        self.jump = False


class Buttons():
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.click = False
        self.rect.x = x
        self.rect.y = y

    def draw(self):
        action = False

        if self.rect.collidepoint(pygame.mouse.get_pos()):
            if pygame.mouse.get_pressed()[0] == 1 and self.click == False:
                action = True
                self.click = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.click = False
            self.second_menu = True

        screen.blit(self.image, self.rect)

        return action


class Snail(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load('data/сл1.png')
        self.rect = self.image.get_rect()
        self.side = 1
        self.kol = 0
        self.rect.x = x
        self.rect.y = y

    def update(self):
        self.rect.x += self.side
        self.kol += 1
        if self.side == -1:
            self.image = pygame.image.load('data/сл1.png')

        if self.side == -1 and 0 < self.kol < 25:
            self.image = pygame.image.load('data/сл2.png')

        if self.side == 1:
            self.image = pygame.image.load('data/сл4.png')

        if self.side == 1 and 0 < self.kol < 50:
            self.image = pygame.image.load('data/сл3.png')

        if abs(self.kol) > 50:
            self.side *= -1
            self.kol *= -1


class Sun(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load('data/солнце1.png')
        self.rect = self.image.get_rect()
        self.side = 1
        self.kol = 0
        self.rect.x = x
        self.rect.y = y

    def update(self):
        self.rect.y += self.side
        self.kol += 1
        if self.side == -1:
            self.image = pygame.image.load('data/солнце1.png')

        if self.side == 1:
            self.image = pygame.image.load('data/солнце2.png')

        if abs(self.kol) > 120:
            self.side *= -1
            self.kol *= -1


class Flutti(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load('data/флути1.png')
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.side = 1
        self.kol = 0

    def update(self):
        self.rect.x += self.side
        self.kol += 1
        if self.side == -1:
            self.image = pygame.image.load('data/флути1.png')

        if self.side == -1 and 0 < self.kol < 15:
            self.image = pygame.image.load('data/флути3.png')

        if self.side == 1:
            self.image = pygame.image.load('data/флути2.png')

        if self.side == 1 and 0 < self.kol < 15:
            self.image = pygame.image.load('data/флути4.png')

        if abs(self.kol) > 30:
            self.side *= -1
            self.kol *= -1


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load('data/стрельба.png')
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.side = 1
        self.side2 = 1
        self.kol = 0

    def update(self):
        self.rect.y += self.side
        self.rect.x += self.side2
        self.kol += 1
        if abs(self.kol) > 60:
            if self.side == 1:
                self.image = pygame.image.load('data/стрельба.png')
                self.side *= -1
                self.kol *= -1
                self.side2 *= -2
                print(self.side, self.side2)
                if abs(self.side2) > 4:
                    self.side2 = self.side2 // 2
            elif self.side == -1:
                self.image = pygame.image.load('data/стрельба2.png')
                self.side *= -1
                self.kol *= -1
                self.side2 *= -2
                print(self.side, self.side2)
                if abs(self.side2) > 4:
                    self.side2 = self.side2 // -2


class Time(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load('data/временной чел_1.png')
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.side = 1
        self.side2 = 1
        self.kol = 0

    def update(self):
        self.rect.y += self.side
        self.rect.x += self.side2
        self.kol += 1
        if abs(self.kol) > 80:
            if self.side == 1:
                self.image = pygame.image.load('data/временной чел_1.png')
                self.side *= -1
                self.kol *= -1
                self.side2 *= -2
                print(self.side, self.side2)
                if abs(self.side2) > 4:
                    self.image = pygame.image.load('data/временной чел_2.png')
                    self.side2 = self.side2 // 2
            elif self.side == -1:
                self.image = pygame.image.load('data/временной чел_2.png')
                self.side *= -1
                self.kol *= -1
                self.side2 *= -2
                print(self.side, self.side2)
                if abs(self.side2) > 4:
                    self.image = pygame.image.load('data/временной чел_1.png')
                    self.side2 = self.side2 // -2


class Poisonous_plants(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/grass4.png')
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


class Trophy_1(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/трофей1.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


class Trophy_2(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/трофей2.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


class Trophy_3(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/трофей3.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


class Trophy_4(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/трофей4.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


class Trophy_5(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/трофей5.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


class Trophy_6(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/трофей6.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


class Trophy_7(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/трофей7.png')
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


class Exit(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('data/grass4.png')
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


snail_group = pygame.sprite.Group()
fluti_group = pygame.sprite.Group()
plants_group = pygame.sprite.Group()
bullets_group = pygame.sprite.Group()
sun_group = pygame.sprite.Group()
time_group = pygame.sprite.Group()

trophey_group_1 = pygame.sprite.Group()
trophey_group_2 = pygame.sprite.Group()
trophey_group_3 = pygame.sprite.Group()
trophey_group_4 = pygame.sprite.Group()
trophey_group_5 = pygame.sprite.Group()
trophey_group_6 = pygame.sprite.Group()
trophey_group_7 = pygame.sprite.Group()
exit_group = pygame.sprite.Group()
life_group = pygame.sprite.Group()

color = pygame.color.Color('white')


restart_button = Buttons(screen_width // 2 - 250, screen_height // 2, restart_img)
start_button = Buttons(345, 330, start_img)
exit_button = Buttons(345, 480, exit_img)
exit_button_2 = Buttons(screen_width // 2 - 250, screen_height // 2, exit_img)
menu_button = Buttons(screen_width // 2 - 250, screen_height // 2, pygame.image.load('data/menu.png'))

height_1 = 1035
height_2 = 1244
height_3 = 1220
width_1 = 600
width_2 = 593
width_3 = 600
button = Buttons(height_1, width_1, pygame.image.load('data/кнопка.png'))
button2 = Buttons(height_2, width_2, pygame.image.load('data/кнопка.png'))
button3 = Buttons(height_3, width_3, pygame.image.load('data/кнопка.png'))

rick_height = 215
morty_height = 780
rick_width = 570
morty_width = 570
rick_button_2 = Buttons(rick_height, rick_width, rick_button)
morty_button_2 = Buttons(morty_height, morty_width, morty_button)


pickle_in = open(f'level_{level}', 'rb')
level_map = pickle.load(pickle_in)

world = World_map(level_map)


while running:
    screen.blit(background_img, (0, 0))

    clock.tick(FPS)

    if first_menu:
        screen.blit(window_img_1, (0, 0))
        if exit_button.draw():
            running = False

        if start_button.draw():
            first_menu = False
            second_menu = True
            trophey_group_1.add(Trophy_1(TILE_SIZE - 10, TILE_SIZE))

    elif second_menu:
        screen.blit(window_img_2, (0, 0))
        if morty_button_2.draw():
            pers_number = 2
            second_menu = False
        if rick_button_2.draw():
            pers_number = 1
            second_menu = False
        player = Player(700, 200)

    elif game_over_menu:
        screen.blit(pygame.image.load('data/фон.png'), (0, 0))
        if menu_button.draw():
            game_over_menu = False
            first_menu = True
            rick_1 = True

    else:
        world.draw_map()
        if end_of_game == 0:
            snail_group.update()
            fluti_group.update()
            bullets_group.update()
            sun_group.update()
            time_group.update()

            if pygame.sprite.spritecollide(player, trophey_group_1, True):
                score += 1
                lifes = 3
                Lifes_draw(lifes)
                trophey_sound.play()
                trophey_sound.set_volume(6)
            if pygame.sprite.spritecollide(player, trophey_group_2, True):
                score += 1
                trophey_sound.play()
                trophey_sound.set_volume(6)
            if pygame.sprite.spritecollide(player, trophey_group_3, True):
                score += 1
                trophey_sound.play()
                trophey_sound.set_volume(6)
            if pygame.sprite.spritecollide(player, trophey_group_4, True):
                score += 1
                trophey_sound.play()
                trophey_sound.set_volume(6)
            if pygame.sprite.spritecollide(player, trophey_group_5, True):
                score += 1
                trophey_sound.play()
                trophey_sound.set_volume(6)
            if pygame.sprite.spritecollide(player, trophey_group_6, True):
                score += 1
                trophey_sound.play()
                trophey_sound.set_volume(6)
            if pygame.sprite.spritecollide(player, trophey_group_7, True):
                score += 1
                trophey_sound.play()
                trophey_sound.set_volume(6)

            Text_draw('X ' + str(score), font_score, color, TILE_SIZE + 25, 30)

        snail_group.draw(screen)
        fluti_group.draw(screen)
        plants_group.draw(screen)
        bullets_group.draw(screen)
        sun_group.draw(screen)
        time_group.draw(screen)
        trophey_group_1.draw(screen)
        trophey_group_2.draw(screen)
        trophey_group_3.draw(screen)
        trophey_group_4.draw(screen)
        trophey_group_5.draw(screen)
        trophey_group_6.draw(screen)
        trophey_group_7.draw(screen)


        exit_group.draw(screen)

        end_of_game = player.update(end_of_game)

        if end_of_game == -1:
            if restart_button.draw():
                if lifes == 0:
                    score = 0
                    level = 1
                    level_map = []

                else:
                    if level == 1:
                        player.reboot(750, 200)
                    elif level == 2:
                        player.reboot(1350, 450)
                    elif level == 3:
                        player.reboot(1350, 450)
                    elif level == 4:
                        player.reboot(50, 100)
                    elif level == 5:
                        player.reboot(100, 20)

                    end_of_game = 0

        if end_of_game == 2:
            level = 1
            level_map = []
            world = Level_reboot(level)
            end_of_game = 0
            score = 0
            background_img = pygame.image.load('data/карт_6.png')
            screen.blit(pygame.image.load('data/карт_6.png'), (0, 0))
            game_over_menu = True

        if end_of_game == 1:
            level += 1
            if level == 2:
                level_map = []
                world = Level_reboot(level)
                end_of_game = 0
                background_img = pygame.image.load('data/карт_1.png')
            elif level == 3:
                level_map = []
                world = Level_reboot(level)
                end_of_game = 0
                background_img = pygame.image.load('data/карт_2.png')
            elif level == 4:
                level_map = []
                world = Level_reboot(level)
                end_of_game = 0
                background_img = pygame.image.load('data/карт_4.png')
            elif level == 5:
                level_map = []
                world = Level_reboot(level)
                end_of_game = 0
                background_img = pygame.image.load('data/карт_5.png')
            else:
                screen.blit(final_img, (0, 0))
                if score == 23:
                    if rick_final_28_1:
                        screen.blit(pygame.image.load('data/рик_финал_23_1.png'), (0, 100))
                        if button.draw():
                            rick_final_28_1 = False
                            rick_final_28_2 = True
                    if rick_final_28_2:
                        screen.blit(pygame.image.load('data/рик_финал_23_2.png'), (0, 100))
                        if button.draw():
                            rick_final_28_2 = False
                            rick_final_28_3 = True
                    if rick_final_28_3:
                        screen.blit(pygame.image.load('data/рик_финал_23_3.png'), (0, 100))
                        if button.draw():
                            rick_final_28_3 = False
                            morty_final_28_1 = True
                    if morty_final_28_1:
                        screen.blit(pygame.image.load('data/морти_финал_28_1.png'), (200, 100))
                        if button3.draw():
                            morty_final_28_1 = False
                            rick_final_28_4 = True
                    if rick_final_28_4:
                        screen.blit(pygame.image.load('data/рик_финал_23_4.png'), (0, 100))
                        if button.draw():
                            rick_final_28_4 = False
                            rick_final_28_5 = True
                    if rick_final_28_5:
                        screen.blit(pygame.image.load('data/рик_финал_23_5.png'), (0, 100))
                        if button.draw():
                            rick_final_28_5 = False
                            st = False
                elif 14 <= score < 23:
                    if rick_final_18_1:
                        screen.blit(pygame.image.load('data/рик_финал_18_1.png'), (0, 100))
                        if button.draw():
                            rick_final_18_1 = False
                            morty_final_18_1 = True
                    if morty_final_18_1:
                        screen.blit(pygame.image.load('data/морти_финал_18_1.png'), (200, 100))
                        if button3.draw():
                            morty_final_18_1 = False
                            rick_final_18_2 = True
                    if rick_final_18_2:
                        screen.blit(pygame.image.load('data/рик_финал_18_2.png'), (0, 100))
                        if button.draw():
                            rick_final_18_2 = False
                            rick_final_18_3 = True
                    if rick_final_18_3:
                        screen.blit(pygame.image.load('data/рик_финал_18_3.png'), (0, 100))
                        if button.draw():
                            rick_final_18_3 = False
                            morty_final_18_2 = True
                    if morty_final_18_2:
                        screen.blit(pygame.image.load('data/морти_финал_18_2.png'), (200, 100))
                        if button3.draw():
                            morty_final_18_2 = False
                            rick_final_18_4 = True
                    if rick_final_18_4:
                        screen.blit(pygame.image.load('data/рик_финал_18_4.png'), (0, 100))
                        if button.draw():
                            rick_final_18_4 = False
                            rick_final_18_5 = True
                    if rick_final_18_5:
                        screen.blit(pygame.image.load('data/рик_финал_18_5.png'), (0, 100))
                        if button.draw():
                            rick_final_18_5 = False
                            st = False
                elif 7 <= score < 14:
                    if rick_final_10_1:
                        screen.blit(pygame.image.load('data/рик_финал_10_1.png'), (0, 100))
                        if button.draw():
                            rick_final_10_1 = False
                            rick_final_10_2 = True
                    if rick_final_10_2:
                        screen.blit(pygame.image.load('data/рик_финал_10_2.png'), (0, 100))
                        if button.draw():
                            rick_final_10_2 = False
                            morty_final_10_1 = True
                    if morty_final_10_1:
                        screen.blit(pygame.image.load('data/морти_финал_10_1.png'), (200, 100))
                        if button3.draw():
                            morty_final_10_1 = False
                            rick_final_10_3 = True
                    if rick_final_10_3:
                        screen.blit(pygame.image.load('data/рик_финал_10_3.png'), (0, 100))
                        if button.draw():
                            rick_final_10_3 = False
                            rick_final_10_4 = True
                    if rick_final_10_4:
                        screen.blit(pygame.image.load('data/рик_финал_10_4.png'), (0, 100))
                        if button.draw():
                            rick_final_10_4 = False
                            morty_final_10_2 = True
                    if morty_final_10_2:
                        screen.blit(pygame.image.load('data/морти_финал_10_2.png'), (200, 100))
                        if button3.draw():
                            morty_final_10_2 = False
                            rick_final_10_5 = True
                    if rick_final_10_5:
                        screen.blit(pygame.image.load('data/рик_финал_10_5.png'), (0, 100))
                        if button.draw():
                            rick_final_10_5 = False
                            rick_final_10_6 = True
                    if rick_final_10_6:
                        screen.blit(pygame.image.load('data/рик_финал_10_6.png'), (0, 100))
                        if button.draw():
                            rick_final_10_6 = False
                            st = False

                elif 2 <= score < 7:
                    if rick_final_3_1:
                        screen.blit(pygame.image.load('data/рик_финал_3_1.png'), (0, 100))
                        if button.draw():
                            rick_final_3_1 = False
                            morty_final_3_1 = True
                    if morty_final_3_1:
                        screen.blit(pygame.image.load('data/морти_финал_3_1.png'), (200, 100))
                        if button3.draw():
                            morty_final_3_1 = False
                            rick_final_3_2 = True
                    if rick_final_3_2:
                        screen.blit(pygame.image.load('data/рик_финал_3_2.png'), (0, 100))
                        if button.draw():
                            rick_final_3_2 = False
                            morty_final_3_2 = True
                    if morty_final_3_2:
                        screen.blit(pygame.image.load('data/морти_финал_3_2.png'), (200, 100))
                        if button3.draw():
                            morty_final_3_2 = False
                            rick_final_3_3 = True
                    if rick_final_3_3:
                        screen.blit(pygame.image.load('data/рик_финал_3_3.png'), (0, 100))
                        if button.draw():
                            rick_final_3_3 = False
                            morty_final_3_3 = True
                    if morty_final_3_3:
                        screen.blit(pygame.image.load('data/морти_финал_3_3.png'), (200, 100))
                        if button3.draw():
                            morty_final_3_3 = False
                            rick_final_3_4 = True
                    if rick_final_3_4:
                        screen.blit(pygame.image.load('data/рик_финал_3_4.png'), (0, 100))
                        if button.draw():
                            rick_final_3_4 = False
                            rick_final_3_5 = True
                    if rick_final_3_5:
                        screen.blit(pygame.image.load('data/рик_финал_3_5.png'), (0, 100))
                        if button.draw():
                            rick_final_3_5 = False
                            morty_final_3_4 = True
                    if morty_final_3_4:
                        screen.blit(pygame.image.load('data/морти_финал_3_4.png'), (200, 100))
                        if button3.draw():
                            morty_final_3_4 = False
                            rick_final_3_6 = True
                    if rick_final_3_6:
                        screen.blit(pygame.image.load('data/рик_финал_3_6.png'), (0, 100))
                        if button.draw():
                            rick_final_3_6 = False
                            morty_final_3_5 = True
                    if morty_final_3_5:
                        screen.blit(pygame.image.load('data/морти_финал_3_5.png'), (200, 100))
                        if button3.draw():
                            morty_final_3_5 = False
                            st = False

                elif score == 1:
                    if rick_final_1_1:
                        screen.blit(pygame.image.load('data/рик_финал_1_1.png'), (0, 100))
                        if button.draw():
                            rick_final_1_1 = False
                            morty_final_1_1 = True
                    if morty_final_1_1:
                        screen.blit(pygame.image.load('data/морти_финал_1_1.png'), (200, 100))
                        if button3.draw():
                            morty_final_1_1 = False
                            rick_final_1_2 = True
                    if rick_final_1_2:
                        screen.blit(pygame.image.load('data/рик_финал_1_2.png'), (0, 100))
                        if button.draw():
                            rick_final_1_2 = False
                            morty_final_1_2 = True
                    if morty_final_1_2:
                        screen.blit(pygame.image.load('data/морти_финал_1_2.png'), (200, 100))
                        if button3.draw():
                            morty_final_1_2 = False
                            rick_final_1_3 = True
                    if rick_final_1_3:
                        screen.blit(pygame.image.load('data/рик_финал_1_3.png'), (0, 100))
                        if button.draw():
                            rick_final_1_3 = False
                            morty_final_1_3 = True
                    if morty_final_1_3:
                        screen.blit(pygame.image.load('data/морти_финал_1_3.png'), (200, 100))
                        if button3.draw():
                            morty_final_1_3 = False
                            rick_final_1_4 = True
                    if rick_final_1_4:
                        screen.blit(pygame.image.load('data/рик_финал_1_4.png'), (0, 100))
                        if button.draw():
                            rick_final_1_4 = False
                            rick_final_1_5 = True
                    if rick_final_1_5:
                        screen.blit(pygame.image.load('data/рик_финал_1_5.png'), (0, 100))
                        if button.draw():
                            rick_final_1_5 = False
                            morty_final_1_4 = True
                    if morty_final_1_4:
                        screen.blit(pygame.image.load('data/морти_финал_1_4.png'), (200, 100))
                        if button3.draw():
                            morty_final_1_4 = False
                            st = False

                if st:
                    Text_draw('SCORE: ' + str(score), font_score, color, TILE_SIZE + 25, 30)
                else:
                    if exit_button_2.draw():
                        running = False

            trophey_group_1.add(Trophy_1(TILE_SIZE - 10, TILE_SIZE))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()