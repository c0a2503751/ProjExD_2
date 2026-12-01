import math
import os
import random
import sys
import time

import pygame as pg



WIDTH, HEIGHT = 1100, 650
os.chdir(os.path.dirname(os.path.abspath(__file__)))

DELTA = {
    pg.K_UP: (0, -5),
    pg.K_DOWN: (0, 5),
    pg.K_LEFT: (-5, 0),
    pg.K_RIGHT: (5, 0)
} #r1

def check_bound(obj_rct: pg.Rect) -> tuple[bool, bool]:
    """
    画面内か画面外かを判定する関数
    引数 obj_rct：こうかとんRect or 爆弾Rect
    戻り値：横方向, 縦方向の判定結果タプル（True：画面内 / False：画面外）
    """
    yoko, tate = True, True

    if obj_rct.left < 0 or WIDTH < obj_rct.right:
        yoko = False

    if obj_rct.top < 0 or HEIGHT < obj_rct.bottom:
        tate = False

    return yoko, tate #3

def gameover(screen: pg.Surface) -> None:
    """
    ゲームオーバー画面を5秒間表示する関数（機能1）
    引数 screen：画面Surface
    """
    # 黒い矩形を描いた半透明のSurfaceを作る
    bg = pg.Surface((WIDTH, HEIGHT))
    pg.draw.rect(bg, (0, 0, 0), (0, 0, WIDTH, HEIGHT))
    bg.set_alpha(200)  # 透明度（0：透明〜255：不透明）

    # 白文字で「Game Over」と書いたSurfaceを作り、bgの中央に貼る
    font = pg.font.Font(None, 200)
    txt = font.render("Game Over", True, (255, 255, 255))
    txt_rct = txt.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    bg.blit(txt, txt_rct)

    # 泣いているこうかとん画像を文字の左右に貼る
    cry_img = pg.transform.rotozoom(pg.image.load("fig/8.png"), 0, 0.9)
    cry_rct1 = cry_img.get_rect(center=(txt_rct.left - 80, HEIGHT // 2))
    cry_rct2 = cry_img.get_rect(center=(txt_rct.right + 80, HEIGHT // 2))
    bg.blit(cry_img, cry_rct1)
    bg.blit(cry_img, cry_rct2)

    # bgを画面に貼って表示し、5秒待つ
    screen.blit(bg, (0, 0))
    pg.display.update()
    time.sleep(5)

def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    大きさの違う爆弾Surfaceのリストと、加速度のリストを作る関数（機能2）
    戻り値：爆弾Surfaceのリスト, 加速度のリスト（どちらも10段階）
    """
    bb_imgs = []
    for r in range(1, 11):
        bb_img = pg.Surface((20 * r, 20 * r))
        pg.draw.circle(bb_img, (255, 0, 0), (10 * r, 10 * r), 10 * r)
        bb_img.set_colorkey((0, 0, 0))  # 黒い部分を透明にする
        bb_imgs.append(bb_img)
    bb_accs = [a for a in range(1, 11)]
    return bb_imgs, bb_accs

def get_kk_imgs() -> dict[tuple[int, int], pg.Surface]:
    """
    移動量の合計値タプルをキー、対応するこうかとん画像Surfaceを値とした辞書を返す関数（機能3）
    戻り値：{(横の移動量, 縦の移動量): こうかとんSurface}
    """
    kk_img = pg.image.load("fig/3.png")  # 左向きの元画像
    kk_img_flip = pg.transform.flip(kk_img, True, False)  # 左右反転（右向き）
    kk_dict = {
        (0, 0): pg.transform.rotozoom(kk_img, 0, 0.9),  # キー押下なし
        (-5, 0): pg.transform.rotozoom(kk_img, 0, 0.9),  # 左
        (-5, -5): pg.transform.rotozoom(kk_img, -45, 0.9),  # 左上
        (0, -5): pg.transform.rotozoom(kk_img_flip, 90, 0.9),  # 上
        (5, -5): pg.transform.rotozoom(kk_img_flip, 45, 0.9),  # 右上
        (5, 0): pg.transform.rotozoom(kk_img_flip, 0, 0.9),  # 右
        (5, 5): pg.transform.rotozoom(kk_img_flip, -45, 0.9),  # 右下
        (0, 5): pg.transform.rotozoom(kk_img_flip, -90, 0.9),  # 下
        (-5, 5): pg.transform.rotozoom(kk_img, 45, 0.9),  # 左下
    }
    return kk_dict

def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg") 
    kk_imgs = get_kk_imgs()  # 機能3：向きごとの画像辞書
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_imgs, bb_accs = init_bb_imgs()  # 機能2：大きさ・加速度のリスト
    bb_img = pg.Surface((20, 20)) #2
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10) #2
    bb_img.set_colorkey((0, 0, 0)) #2
    bb_rct = bb_img.get_rect() #2
    bb_rct.centerx = random.randint(0, WIDTH) #2
    bb_rct.centery = random.randint(0, HEIGHT) #2
    vx, vy = 5, 5
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]

        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5

        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]
                sum_mv[1] += mv[1] #r1

        # 移動前の位置を保存
        old_rct = kk_rct.copy()

        # こうかとんを移動
        kk_rct.move_ip(sum_mv)

        # 画面内か判定
        yoko, tate = check_bound(kk_rct)

        # 画面外なら元の位置に戻す
        if not yoko:
            kk_rct = old_rct

        if not tate:
            kk_rct = old_rct #3

        # 機能3：移動量に応じた画像に切り替える
        kk_img = kk_imgs[tuple(sum_mv)]
        screen.blit(kk_img, kk_rct)
        
        # kk_rct.move_ip(sum_mv)
        # screen.blit(kk_img, kk_rct)
        # bb_rct.move_ip(vx, vy)

        # 画面内か判定
        yoko, tate = check_bound(bb_rct)

        # 横方向が画面外なら速度を反転
        if not yoko:
            vx *= -1

        # 縦方向が画面外なら速度を反転
        if not tate:
            vy *= -1

        # 機能2：経過時間に応じた爆弾の大きさと加速度を選ぶ
        idx = min(tmr // 500, 9)
        bb_img = bb_imgs[idx]
        bb_rct.width = bb_img.get_rect().width
        bb_rct.height = bb_img.get_rect().height

        avx = vx * bb_accs[min(tmr // 500, 9)]
        avy = vy * bb_accs[min(tmr // 500, 9)]
        bb_rct.move_ip(avx, avy)        

        if kk_rct.colliderect(bb_rct):
            gameover(screen) # 機能1：ゲームオーバー画面
            return #4
        
        screen.blit(bb_img, bb_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
