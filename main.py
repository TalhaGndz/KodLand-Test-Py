import math
import random
from pygame import Rect

WIDTH = 918
HEIGHT = 515
TITLE = "Evden Kac"

# Oyun durumları: "MENU", "GAMEWAY", "GAMEOVER", "WIN"
game_state = "MENU" 
sound_enabled = True

show_intro = True

class Player(Actor):
    # Kahraman

    def __init__(self, position):
        # ilk resim
        super().__init__('player_idle', position)

        self.idle_images = ['player_idle', 'player_idle2']
        self.right_walk_images = ['player_right_walk1', 'player_right_walk2']
        self.left_walk_images = ['player_left_walk1', 'player_left_walk2']

        # Animasyon zamanlaması için sayaçlar
        self.anim_frame = 0
        self.anim_time = 0
        self.is_moving = False
        self.direction = "RIGHT" # varsayılan yön 

        # Can
        self.alert = 0

    def handle_input(self):
        # Klavye girdilerini kontrol eder ve karakteri hareketlendirir.
        self.is_moving = False
        speed = 2

        next_x = self.x
        next_y = self.y

        if keyboard.left:
            next_x = max(20, self.x - speed)
            self.is_moving = True
            self.direction = "LEFT"
        if keyboard.right:
            next_x = min(WIDTH - 20, self.x + speed)
            self.is_moving = True
            self.direction = "RIGHT"
        if keyboard.up:
            next_y = max(20, self.y - speed)
            self.is_moving = True
            self.direction = "RIGHT"
        if keyboard.down:
            next_y = min(HEIGHT - 20, self.y + speed)
            self.is_moving = True
            self.direction = "RIGHT"

        # Çapraz yönler
        if keyboard.up and keyboard.right:
            self.direction = "RIGHT"
        if keyboard.up and keyboard.left:
            self.direction = "LEFT"
        if keyboard.down and keyboard.right:
            self.direction = "RIGHT"
        if keyboard.down and keyboard.left:
            self.direction = "LEFT"
        

        # Görünmez collider
        # Oyuncunun gitmek istediği hayali kutu
        future_rect = Rect((0, 0), (self.width // 2, self.height // 2))
        future_rect.center = (next_x, next_y)

        can_move = True
        for obstacle in obstacles:
            if future_rect.colliderect(obstacle):
                can_move = False
                break
        
        # eğer önü boşsa gerçek konuma güncelle ve animation başlat
        moved = (next_x != self.x or next_y != self.y)

        if can_move:
            self.x = next_x
            self.y = next_y
        self.is_moving = moved and can_move
    
    def update_animation(self):
        # Karakterin durumuna göre sprite animasyonu
        self.anim_time +=1

        # Her 10 karede bir resmi değiştir
        if self.anim_time % 10 == 0:
            self.anim_frame +=1

            if self.is_moving:
                if self.direction == "LEFT":
                    current_list = self.left_walk_images
                else:
                    current_list = self.right_walk_images
            else:
                current_list = self.idle_images

            # Liste sınırını aşmamak için mod alıyoruz
            image_index = self.anim_frame % len(current_list)
            self.image = current_list[image_index]
    
    def update(self):
        # Her karede çalışacak döngü
        self.handle_input()
        self.update_animation()

class Enemy(Actor):
    # Düşman 

    def __init__(self, position, start_x, end_x):

        super().__init__('soldier_right_walk1', position)

        self.right_walk_images = [
            "soldier_right_walk1",
            "soldier_right_walk2"
        ]

        self.left_walk_images = [
            "soldier_left_walk1",
            "soldier_left_walk2"
        ]

        self.idle_images = [
            "soldier_idle",
            "soldier_idle2"
        ]
        
        # Hareket (devriye) sınırları
        self.start_x = start_x
        self.end_x = end_x
        self.speed = random.choice([0.5,1])
        self.direction = 1 # 1: Sağa, -1: Sola

        # Animasyon sayaçları
        self.anim_frame = 0
        self.anim_time = 0
        self.wait_time = 0
    
    def move_patrol(self):
        # Otomatik devriye yapımı

        if self.wait_time > 0:
            self.wait_time -= 1
            return

        # Pozisyon hız ve yöne göre güncelle
        self.x += self.speed * self.direction

        # Sınırlara ulaştıysa yönü terse çevir
        if self.x >= self.end_x:
            self.x = self.end_x
            self.wait_time = 120
            self.direction = -1
        elif self.x <= self.start_x:
            self.x = self.start_x
            self.wait_time = 60
            self.direction = 1
    
    def update_animation(self):
        # Yürüyüş animasyonu
        self.anim_time += 1
        if self.anim_time % 12 == 0:
            self.anim_frame += 1

            if self.direction == 1:
                current_list = self.right_walk_images
            else:
                current_list = self.left_walk_images
            image_index = self.anim_frame % len(current_list)
            self.image = current_list[image_index]
    
    def update_idle_animation(self):
        self.anim_time += 1

        if self.anim_time % 20 == 0:
            self.anim_frame += 1

            image_index = self.anim_frame % len(self.idle_images)
            self.image = self.idle_images[image_index]

    def update(self):
        self.move_patrol()
        
        if self.wait_time == 0:
            self.update_animation()
        else:
            self.update_idle_animation()

# Mülakat belgesindeki yerleşime uygun Menü Buton alanları (Rect)
play_button = Rect((WIDTH // 2 - 100, HEIGHT // 2 - 60), (200, 45))
sound_button = Rect((WIDTH // 2 - 100, HEIGHT // 2), (200, 45))
exit_button = Rect((WIDTH // 2 - 100, HEIGHT // 2 + 60), (200, 45))

# 2 Adet düşman oluşturuyoruz
enemies = [
    Enemy((459, 170), start_x=300, end_x=600),
    Enemy((459, 280), start_x=400, end_x=520)
]

# Haritadaki engeller Rect((sol_x, üst_y), (genişlik, yükseklik))
obstacles = [
    Rect((0, 0), (918, 90)),    # en üst duvar yatay collide
    Rect((375, 40), (180, 80)), # orta üst duvar collide

    Rect((455, 130), (10, 10)), # orta üst heykel collide
    Rect((680, 105), (10, 10)), # sağ üst torba collide
    Rect((600, 140), (15, 20)), # sağ üst masa collide
    Rect((630, 175), (30, 10)), # sağ üst kovaların collide

    Rect((190, 70), (10, 150)), # dik sol
    Rect((200, 175), (20, 20)), # alttaki yatak collide
    Rect((695, 70), (10, 150)), # dik sağ   

    Rect((190, 190), (180, 80)), # sol alt duvar
    Rect((360, 240), (10, 80)), # sol alt duvar dik
    Rect((545, 190), (180, 80)), # sağ alt duvar
    Rect((545, 240), (10, 80)), # sağ alt duvar dik
    Rect((350, 310), (210, 80)), # orta alt duvar collide

    Rect((425, 200), (65, 40)), # ortadaki masa collide
    Rect((540, 220), (10, 10)), # ortadaki masa yanındaki dolap collide
]

search_area = Rect((620, 60), (100, 50))   # Anahtarın olduğu yer
door_area = Rect((439, 310), (60, 40))    # Çıkış kapısı

show_message = ""
message_timer = 0
has_key = False


player = Player((210, 120))


def update():
    global game_state, show_message, has_key, message_timer, show_intro

    player_rect = Rect((0, 0), (player.width, player.height))
    player_rect.center = player.pos

    if message_timer > 0:
        message_timer -= 1
    else:
        show_message = ""

    if game_state == "GAMEPLAY":

        if show_intro:
            return
        
        player.update()

        for enemy in enemies:
            enemy.update()

            if player.colliderect(enemy):
                player.alert += 3 # per frame
                
                if player.alert >= 100:
                    music.stop()
                    game_state = "GAMEOVER"
            
        if player_rect.colliderect(search_area):
            if not has_key:
                
                if message_timer == 0:
                    show_message = "E - Dolabi Arastir"

                if keyboard.e and not has_key:
                    has_key = True
                    show_message = "Anahtari buldun! Kapiyi acabilirsin."
                    message_timer = 180

                    if sound_enabled:
                        sounds.key.play()
                

        if player_rect.colliderect(door_area):
            if has_key:
                show_message = "E - Kapiyi Ac"

                if keyboard.e:
                    if sound_enabled:
                        sounds.win.play()

                    music.stop()
                    game_state = "WIN"

def draw():
    screen.clear()

    if game_state == "MENU":
        # Başlık ve Butonların Çizilmesi
        screen.draw.text("Evden Kac", center=(WIDTH // 2, HEIGHT // 4), fontsize=50, color="white")
        
        screen.draw.filled_rect(play_button, (220, 220, 220))
        screen.draw.text("Play", center=play_button.center, fontsize=28, color="black")
        
        sound_label = f"Sound: {'On' if sound_enabled else 'Off'}"
        screen.draw.filled_rect(sound_button, (220, 220, 220))
        screen.draw.text(sound_label, center=sound_button.center, fontsize=28, color="black")
        
        screen.draw.filled_rect(exit_button, (220, 220, 220))
        screen.draw.text("Exit", center=exit_button.center, fontsize=28, color="black")
    
    elif game_state == "GAMEPLAY":
        # Arka plan rengi (Roguelike/Zindan havası için koyu gri)
        screen.blit('background', (0, 0))
        # Oyuncuyu çizdir
        if not show_intro:
            player.draw()

            for enemy in enemies:
                enemy.draw()
        
        if show_intro:

            box = Rect((140, 70), (640, 360))

            screen.draw.filled_rect(box, (238, 220, 180))
            screen.draw.rect(box, (70, 40, 20))

            screen.draw.text(
                "M E K T U P",
                center=(WIDTH//2, 110),
                fontsize=42,
                color="black"
            )
            screen.draw.text(
                "[Yastiginin Altinda Buldun]",
                center=(WIDTH//2, 140),
                fontsize=24,
                color="black"
            )

            screen.draw.text(
                "UYARI\n\n"
                "Bu mektubu okuyorsan hala hayattasin.\n\n"
                "Seni bu eve kilitlediler.\n"
                "Cikis kapisi yalnizca gizli anahtarla aciliyor.\n\n"
                "Askerler surekli devriye geziyor.\n"
                "Neyse ki hepsi ileri derecede miyop.\n"
                "Uzakta kaldigin surece seni fark edemezler,\n"
                "ama fazla yaklasirsan kacma sansin kalmaz.\n\n"
                "Dolaplari arastir, anahtari bul ve kac.\n\n"
                "[ SPACE ] ile devam et.",
                topleft=(180, 140),
                fontsize=26,
                color="black",
                width=560,
                lineheight=1.4
            )
        

        
        
        screen.draw.text(f"Farkindalik Derecesi: {player.alert}", (20, HEIGHT - 40), fontsize=30, color="red", owidth=1, ocolor="black")
        if show_message:
            screen.draw.text(
                show_message,
                center=(WIDTH // 2, 40),
                fontsize=35,
                color="yellow",
                owidth=1,
                ocolor="black"
            )
    
    elif game_state == "GAMEOVER":
        screen.fill((15, 15, 15))
        screen.draw.text("BASARISIZ!", center=(WIDTH // 2, HEIGHT // 2 - 20), fontsize=60, color="red")
        screen.draw.text("R tusuna basarak tekrar dene.", center=(WIDTH // 2, HEIGHT // 2 + 40), fontsize=26, color="white")
    
    elif game_state == "WIN":
        screen.fill((0, 0, 0))

        screen.draw.text(
            "TEBRIKLER! KACTIN",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=60,
            color="green"
        )
        screen.draw.text(
            "R - Ana Menu",
            center=(WIDTH//2, HEIGHT//2+60),
            fontsize=28,
            color="white"
        )

def on_mouse_down(pos):
    """Menüdeki buton tıklamalarını yönetir."""
    global game_state, sound_enabled
    
    if game_state == "MENU":
        if play_button.collidepoint(pos):
            game_state = "GAMEPLAY"
            if sound_enabled:
                try:
                    music.play('bg_music') # Döngüsel arka plan müziği başlatılır
                except:
                    pass
        elif sound_button.collidepoint(pos):
            sound_enabled = not sound_enabled
            if not sound_enabled:
                music.stop()
            else:
                try:
                    music.play('bg_music')
                except:
                    pass
        elif exit_button.collidepoint(pos):
            quit()


def on_key_down(key):
    global game_state, show_intro, has_key, show_message, message_timer

    if game_state == "GAMEOVER" and key == keys.R:
        player.alert = 0
        player.pos = (210, 120)
        game_state = "GAMEPLAY"
        has_key = False
        show_message = ""
        message_timer = 0
        show_intro = True

        if sound_enabled:
            music.play("bg_music")
    
    if game_state == "WIN" and key == keys.R:
        player.alert = 0
        player.pos = (210, 120)

        has_key = False
        show_message = ""
        message_timer = 0
        show_intro = True

        game_state = "MENU"
    
    if show_intro and game_state == "GAMEPLAY":
        if key == keys.SPACE or key == keys.RETURN:
            show_intro = False


def on_start():
    try:
        music.play("bg_music")
        print("Muzik bulundu.")
    except Exception as e:
        print(e)
