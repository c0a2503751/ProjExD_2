import os
import sys
import pygame as pg
import random


WIDTH, HEIGHT = 1100, 650
os.chdir(os.path.dirname(os.path.abspath(__file__)))

DELTA = {
    pg.K_UP: (0, -5),
    pg.K_DOWN: (0, 5),
    pg.K_LEFT: (-5, 0),
    pg.K_RIGHT: (5, 0)
} #r1

def check_bound(obj_rct):
    """
    画面内か画面外かを判定する関数
    """
    yoko, tate = True, True

    if obj_rct.left < 0 or WIDTH < obj_rct.right:
        yoko = False

    if obj_rct.top < 0 or HEIGHT < obj_rct.bottom:
        tate = False

    return yoko, tate #3


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg") 
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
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
        
        # kk_rct.move_ip(sum_mv)
        screen.blit(kk_img, kk_rct)
        bb_rct.move_ip(vx, vy)

        # 画面内か判定
        yoko, tate = check_bound(bb_rct)

        # 横方向が画面外なら速度を反転
        if not yoko:
            vx *= -1

        # 縦方向が画面外なら速度を反転
        if not tate:
            vy *= -1

        if kk_rct.colliderect(bb_rct):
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
