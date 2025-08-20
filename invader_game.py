"""
pygame使用ゲーム
インベーダーゲーム
"""

#モジュール
import sys #実行環境を操作するのに必要
import pygame
import random

#pygame初期化
pygame.font.init()

# 画面の設定
SCREEN_W = 800
SCREEN_H = 600
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("インベーダーゲーム")

#色の設定
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 255, 0)
darkgreen = (0, 40, 0)
blue = (0, 0, 255)

#フォントの設定
font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 30)

#スタート画面のフォント
font_title = pygame.font.Font(None, 80)
font_message = pygame.font.Font(None, 40)

#ゲームの状態
game_start = 0
game_playing = 1
game_paused = 2
game_s =game_start

#プレイヤーの画像
player_img_path = "/Users/19NECK001/pyworks/game/image/player_img_b_48px.png"
#敵の画像
enemy_img_path = "/Users/19NECK001/pyworks/game/image/enemy_img_y_48px.png"

#プレイヤーの設定
class Player(pygame.sprite.Sprite):
    #初期設定
    def __init__(self):
        super().__init__() #初期化メソッド呼び出し

        self.image = pygame.image.load(player_img_path).convert_alpha()        
        self.rect = self.image.get_rect() #四角型の画像領域取得
        self.rect.center = (400, 550) #プレイヤーの初期位置設定
        self.speed = 5 #プレイヤーの移動速度を5に設定

    #プレイヤーの位置更新
    def update(self):
        keys =pygame.key.get_pressed() #押しているキーの情報を取得
        if keys[pygame.K_LEFT] and self.rect.left > 0: # ← 押してなおかつ、画面左端(0)にいないとき
            self.rect.x -= self.speed #プレイヤーを左に移動（x軸を-に移動）
        
        if keys[pygame.K_RIGHT] and self.rect.right < 800: # → 押してなおかつ、画面右端(800)にいないとき
            self.rect.x += self.speed #プレイヤーを右に移動（x軸を+に移動）


#敵の設定
class Enemy(pygame.sprite.Sprite):
    #初期設定
    def __init__(self, x, y, all_sprites, enemy_tamas):
        super().__init__() #初期化メソッド呼び出し

        self.image = pygame.image.load(enemy_img_path).convert_alpha()
        self.rect = self.image.get_rect() #四角型の画像領域取得
        self.rect.topleft = (x, y) #左上の位置をｘとｙに設定
        self.speed = 2 #敵の移動速度を2に設定
        self.all_sprites = all_sprites
        self.enemy_tamas = enemy_tamas

    def update(self):
        self.rect.x += self.speed #敵を横方向→（x軸に+）に移動
        if self.rect.right >= 800 or self.rect.left <= 0: #敵が画面右端（800）に達したとき、又は画面左端（0）に達したとき
            self.speed = -self.speed #移動方向反転
            self.rect.y += 40 #敵を縦方向（y軸に）40px分下に移動
        if random.randint(1, 300) == 1: # 300/1の確率で弾を発射
            Tama = Enemy_Tama(self.rect.centerx, self.rect.bottom)
            self.all_sprites.add(Tama)
            self.enemy_tamas.add(Tama)
            

#弾の設定
class Tama(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__() #初期化メソッド呼び出し

        self.image = pygame.Surface((5, 10))
        self.image.fill(white) #弾の色を白に指定
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = -10 #弾が上方向に10pxずつ移動
    
    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill() #弾が画面の上端を超えた時は削除

#敵の弾の設定
class Enemy_Tama(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((5, 10))
        self.image.fill(red) #敵の弾は赤色
        self.rect =self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 5

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > 600:
            self.kill()


#スタート画面
def show_start_screen():
    #タイトルとテキスト
    title_text = font_title.render("INVADER GAME", True, white)
    message_text1 = font_message.render("Press left key : move left", True, white)
    message_text2 = font_message.render("Press right key : move right", True, white)
    message_text3 = font_message.render("Press space key : shot", True, white)
    message_text4 = font_message.render("Press any key : start", True, white)


    #テキストを中央に配置
    title_rect = title_text.get_rect(center=(SCREEN_W // 2, SCREEN_H // 4))
    message_rect1 = message_text1.get_rect(center=(SCREEN_W // 2, SCREEN_H // 2))
    message_rect2 = message_text2.get_rect(center=(SCREEN_W // 2, SCREEN_H // 1.8))
    message_rect3 = message_text3.get_rect(center=(SCREEN_W // 2, SCREEN_H // 1.6))
    message_rect4 = message_text4.get_rect(center=(SCREEN_W // 2, SCREEN_H // 1.2))

    waiting = True
    while waiting:
        #イベント処理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                waiting = False # キーが押されたときループ終了
        
        #画面描写
        screen.fill(black) #背景は黒
        screen.blit(title_text, title_rect)
        screen.blit(message_text1, message_rect1)
        screen.blit(message_text2, message_rect2)
        screen.blit(message_text3, message_rect3)
        screen.blit(message_text4, message_rect4)

        #画面更新
        pygame.display.flip()

#スタート画面の表示
show_start_screen()

#一時停止時のテキスト
def draw_text(text, font_obj, color, x, y):
    text_surface = font_obj.render(text, True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, text_rect)

# --- 本編 ---
#メインループ
def main():

    #フォント設定
    font = pygame.font.SysFont(None, 55)
    
    #スプライトグループ設定
    all_sprites = pygame.sprite.Group()
    enemys = pygame.sprite.Group()
    tamas = pygame.sprite.Group()
    enemy_tamas = pygame.sprite.Group()
    player = Player()
    all_sprites.add(player)

    for i in range(10): #行（1行に10体）
        for j in range(4): #列　（4列、合計40体）
            enemy = Enemy(50 + i * 50, 70 + j * 80, all_sprites, enemy_tamas)
            all_sprites.add(enemy)
            enemys.add(enemy)

    running = True


    #スコアの初期化
    score = 0

    #フラグ
    running = True
    game_over = False
    game_clear = False
    game_started = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                game_started =True
                """    
                if event.type == pygame.KEYDOWN:
                    #ｐキーで一時停止/再開(未実装)
                    if event.key == pygame.K_p:
                        if game_s == game_playing:
                            game_s = game_paused
                        else:
                            game_s = game_playing
        if game_s == game_paused:
                draw_text("PAUSED", font, white, SCREEN_W // 2, SCREEN_H // 2)
                """
                if event.key == pygame.K_SPACE and not game_over and not game_clear:
                    tama = Tama(player.rect.centerx, player.rect.top)
                    all_sprites.add(tama)
                    tamas.add(tama)
                if event.key == pygame.K_r and game_over:
                    main() #リスタート
                if event.key == pygame.K_r and game_clear:
                    main() #リスタート

        if not game_over and not game_clear and game_started:
            #更新
            all_sprites.update()

            #衝突判定
            hits = pygame.sprite.groupcollide(tamas, enemys, True, True) #敵に弾が当たった時
            if hits: 
                score += 10
            
            player_hits = pygame.sprite.spritecollide(player, enemy_tamas, True) #プレイヤーが敵の弾に当たった時
            if player_hits: 
                game_over = True
            
            #ゲームクリア判定
            if not enemys:
                game_clear = True
            
            #ゲームオーバー判定(敵がプレイヤーの位置まで到達時)
            for enemy in enemys:
                if enemy.rect.bottom >= player.rect.top:
                    game_over = True

        #背景
        screen.fill(black)
        all_sprites.draw(screen)

        #スコア表示
        score_text = font.render(f"Score:{score}", True, white)
        screen.blit(score_text, (10, 10))

        #ゲームオーバー表示
        if game_over:
            game_over_text = font.render("GAME OVER", True, white)
            screen.blit(game_over_text, (300, 250))
            restart_text = font.render("Press 'R' to Restart", True, white)
            screen.blit(restart_text, (250, 300))

            #スプライトグループを空に
            all_sprites.empty()
            enemys.empty()
            tamas.empty()
            enemy_tamas.empty()

        #ゲームクリア表示
        if game_clear:
            game_clear_text = font.render("CLEAR!!" , True, white)
            screen.blit(game_clear_text, (300, 250))
            restart_text = font.render("Press 'R' to Restart", True, white)
            screen.blit(restart_text, (250, 300))

            #スプライトグループを空に
            all_sprites.empty()
            enemys.empty()
            tamas.empty()
            enemy_tamas.empty()


        #画面更新
        pygame.display.flip()

        #フレームレート
        pygame.time.Clock().tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()