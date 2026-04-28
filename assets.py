# -*- coding: utf-8 -*-
"""素材生成器 - 生成游戏所需的所有PNG图片"""

import os
from PIL import Image, ImageDraw, ImageFont
from config import COLORS, TILE_SIZE

def create_assets_folder():
    """创建素材文件夹"""
    if not os.path.exists('assets'):
        os.makedirs('assets')

def draw_rounded_rect(draw, xy, radius, fill):
    """绘制圆角矩形"""
    x1, y1, x2, y2 = xy
    draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
    draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
    draw.pieslice([x1, y1, x1 + radius*2, y1 + radius*2], 180, 270, fill=fill)
    draw.pieslice([x2 - radius*2, y1, x2, y1 + radius*2], 270, 0, fill=fill)
    draw.pieslice([x1, y2 - radius*2, x1 + radius*2, y2], 90, 180, fill=fill)
    draw.pieslice([x2 - radius*2, y2 - radius*2, x2, y2], 0, 90, fill=fill)

def draw_player(size=TILE_SIZE):
    """绘制玩家角色 - 类似死亡细胞风格的战士"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 身体
    draw.rectangle([size*0.25, size*0.35, size*0.75, size*0.75], fill=COLORS['TEAL'])
    
    # 头部
    draw.ellipse([size*0.3, size*0.1, size*0.7, size*0.4], fill=COLORS['ORANGE'])
    
    # 眼睛
    draw.rectangle([size*0.35, size*0.2, size*0.45, size*0.28], fill=COLORS['WHITE'])
    draw.rectangle([size*0.55, size*0.2, size*0.65, size*0.28], fill=COLORS['WHITE'])
    draw.rectangle([size*0.4, size*0.22, size*0.45, size*0.26], fill=COLORS['BLACK'])
    draw.rectangle([size*0.55, size*0.22, size*0.6, size*0.26], fill=COLORS['BLACK'])
    
    # 武器（剑）
    draw.rectangle([size*0.1, size*0.4, size*0.25, size*0.5], fill=COLORS['GRAY'])
    draw.rectangle([size*0.05, size*0.35, size*0.15, size*0.55], fill=COLORS['BROWN'])
    
    # 腿
    draw.rectangle([size*0.3, size*0.75, size*0.4, size*0.9], fill=COLORS['DARK_BLUE'])
    draw.rectangle([size*0.6, size*0.75, size*0.7, size*0.9], fill=COLORS['DARK_BLUE'])
    
    # 鞋子
    draw.rectangle([size*0.28, size*0.88, size*0.42, size*0.95], fill=COLORS['BROWN'])
    draw.rectangle([size*0.58, size*0.88, size*0.72, size*0.95], fill=COLORS['BROWN'])
    
    return img

def draw_slime(size=TILE_SIZE):
    """绘制史莱姆"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 身体
    draw.ellipse([size*0.1, size*0.4, size*0.9, size*0.9], fill=COLORS['GREEN'])
    draw.ellipse([size*0.15, size*0.45, size*0.85, size*0.85], fill=COLORS['LIGHT_GRAY'])
    draw.ellipse([size*0.2, size*0.5, size*0.8, size*0.8], fill=COLORS['GREEN'])
    
    # 眼睛
    draw.ellipse([size*0.3, size*0.5, size*0.4, size*0.6], fill=COLORS['WHITE'])
    draw.ellipse([size*0.6, size*0.5, size*0.7, size*0.6], fill=COLORS['WHITE'])
    draw.ellipse([size*0.35, size*0.52, size*0.4, size*0.57], fill=COLORS['BLACK'])
    draw.ellipse([size*0.65, size*0.52, size*0.7, size*0.57], fill=COLORS['BLACK'])
    
    # 高光
    draw.ellipse([size*0.25, size*0.45, size*0.35, size*0.55], fill=COLORS['WHITE'], outline=None)
    
    return img

def draw_goblin(size=TILE_SIZE):
    """绘制哥布林"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 身体
    draw.rectangle([size*0.25, size*0.35, size*0.75, size*0.7], fill=COLORS['ORANGE'])
    
    # 头部
    draw.ellipse([size*0.3, size*0.1, size*0.7, size*0.4], fill=COLORS['GREEN'])
    
    # 耳朵
    draw.polygon([(size*0.2, size*0.2), (size*0.3, size*0.35), (size*0.25, size*0.15)], fill=COLORS['GREEN'])
    draw.polygon([(size*0.8, size*0.2), (size*0.7, size*0.35), (size*0.75, size*0.15)], fill=COLORS['GREEN'])
    
    # 眼睛
    draw.ellipse([size*0.35, size*0.2, size*0.45, size*0.3], fill=COLORS['YELLOW'])
    draw.ellipse([size*0.55, size*0.2, size*0.65, size*0.3], fill=COLORS['YELLOW'])
    draw.ellipse([size*0.38, size*0.22, size*0.43, size*0.28], fill=COLORS['BLACK'])
    draw.ellipse([size*0.58, size*0.22, size*0.63, size*0.28], fill=COLORS['BLACK'])
    
    # 腿
    draw.rectangle([size*0.3, size*0.7, size*0.4, size*0.9], fill=COLORS['GREEN'])
    draw.rectangle([size*0.6, size*0.7, size*0.7, size*0.9], fill=COLORS['GREEN'])
    
    # 武器（棍棒）
    draw.rectangle([size*0.05, size*0.3, size*0.15, size*0.6], fill=COLORS['BROWN'])
    draw.ellipse([size*0.02, size*0.25, size*0.18, size*0.35], fill=COLORS['GRAY'])
    
    return img

def draw_skeleton(size=TILE_SIZE):
    """绘制骷髅"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 头骨
    draw.ellipse([size*0.3, size*0.05, size*0.7, size*0.45], fill=COLORS['WHITE'])
    
    # 眼眶
    draw.rectangle([size*0.35, size*0.2, size*0.45, size*0.3], fill=COLORS['BLACK'])
    draw.rectangle([size*0.55, size*0.2, size*0.65, size*0.3], fill=COLORS['BLACK'])
    
    # 鼻子
    draw.polygon([(size*0.5, size*0.35), (size*0.45, size*0.4), (size*0.55, size*0.4)], fill=COLORS['BLACK'])
    
    # 牙齿
    for i in range(5):
        draw.rectangle([size*0.35 + i*size*0.06, size*0.4, size*0.38 + i*size*0.06, size*0.43], fill=COLORS['BLACK'])
    
    # 身体（肋骨）
    draw.rectangle([size*0.45, size*0.45, size*0.55, size*0.7], fill=COLORS['WHITE'])
    for i in range(3):
        draw.rectangle([size*0.3, size*0.48 + i*size*0.08, size*0.7, size*0.52 + i*size*0.08], fill=COLORS['WHITE'])
    
    # 手臂
    draw.rectangle([size*0.15, size*0.48, size*0.3, size*0.52], fill=COLORS['WHITE'])
    draw.rectangle([size*0.7, size*0.48, size*0.85, size*0.52], fill=COLORS['WHITE'])
    
    # 腿
    draw.rectangle([size*0.35, size*0.7, size*0.42, size*0.95], fill=COLORS['WHITE'])
    draw.rectangle([size*0.58, size*0.7, size*0.65, size*0.95], fill=COLORS['WHITE'])
    
    # 武器（剑）
    draw.rectangle([size*0.05, size*0.5, size*0.15, size*0.7], fill=COLORS['GRAY'])
    
    return img

def draw_orc(size=TILE_SIZE):
    """绘制兽人"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 身体
    draw.rectangle([size*0.2, size*0.35, size*0.8, size*0.7], fill=COLORS['BROWN'])
    
    # 头部
    draw.ellipse([size*0.25, size*0.05, size*0.75, size*0.4], fill=COLORS['GREEN'])
    
    # 耳朵
    draw.polygon([(size*0.15, size*0.15), (size*0.25, size*0.3), (size*0.2, size*0.1)], fill=COLORS['GREEN'])
    draw.polygon([(size*0.85, size*0.15), (size*0.75, size*0.3), (size*0.8, size*0.1)], fill=COLORS['GREEN'])
    
    # 眼睛
    draw.rectangle([size*0.3, size*0.18, size*0.4, size*0.28], fill=COLORS['RED'])
    draw.rectangle([size*0.6, size*0.18, size*0.7, size*0.28], fill=COLORS['RED'])
    draw.rectangle([size*0.33, size*0.2, size*0.37, size*0.26], fill=COLORS['BLACK'])
    draw.rectangle([size*0.63, size*0.2, size*0.67, size*0.26], fill=COLORS['BLACK'])
    
    # 獠牙
    draw.rectangle([size*0.35, size*0.35, size*0.4, size*0.45], fill=COLORS['WHITE'])
    draw.rectangle([size*0.6, size*0.35, size*0.65, size*0.45], fill=COLORS['WHITE'])
    
    # 腿
    draw.rectangle([size*0.25, size*0.7, size*0.4, size*0.95], fill=COLORS['GREEN'])
    draw.rectangle([size*0.6, size*0.7, size*0.75, size*0.95], fill=COLORS['GREEN'])
    
    # 武器（战斧）
    draw.rectangle([size*0.05, size*0.2, size*0.15, size*0.6], fill=COLORS['BROWN'])
    draw.polygon([(size*0.02, size*0.1), (size*0.2, size*0.25), (size*0.02, size*0.4)], fill=COLORS['GRAY'])
    
    return img

def draw_demon(size=TILE_SIZE):
    """绘制恶魔"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 身体
    draw.rectangle([size*0.2, size*0.35, size*0.8, size*0.75], fill=COLORS['RED'])
    
    # 头部
    draw.ellipse([size*0.25, size*0.05, size*0.75, size*0.4], fill=COLORS['RED'])
    
    # 角
    draw.polygon([(size*0.2, size*0.1), (size*0.3, size*0.3), (size*0.15, size*0.2)], fill=COLORS['BLACK'])
    draw.polygon([(size*0.8, size*0.1), (size*0.7, size*0.3), (size*0.85, size*0.2)], fill=COLORS['BLACK'])
    
    # 眼睛
    draw.ellipse([size*0.3, size*0.15, size*0.4, size*0.25], fill=COLORS['YELLOW'])
    draw.ellipse([size*0.6, size*0.15, size*0.7, size*0.25], fill=COLORS['YELLOW'])
    draw.ellipse([size*0.33, size*0.17, size*0.38, size*0.23], fill=COLORS['BLACK'])
    draw.ellipse([size*0.63, size*0.17, size*0.68, size*0.23], fill=COLORS['BLACK'])
    
    # 嘴
    draw.rectangle([size*0.35, size*0.3, size*0.65, size*0.38], fill=COLORS['BLACK'])
    
    # 腿
    draw.rectangle([size*0.25, size*0.75, size*0.4, size*0.95], fill=COLORS['RED'])
    draw.rectangle([size*0.6, size*0.75, size*0.75, size*0.95], fill=COLORS['RED'])
    
    # 翅膀
    draw.polygon([(size*0.1, size*0.3), (size*0.2, size*0.5), (size*0.05, size*0.6)], fill=COLORS['DARK_RED'])
    draw.polygon([(size*0.9, size*0.3), (size*0.8, size*0.5), (size*0.95, size*0.6)], fill=COLORS['DARK_RED'])
    
    # 武器（三叉戟）
    draw.rectangle([size*0.05, size*0.3, size*0.12, size*0.8], fill=COLORS['GRAY'])
    draw.polygon([(size*0.02, size*0.2), (size*0.08, size*0.35), (size*0.15, size*0.2)], fill=COLORS['GRAY'])
    
    return img

def draw_dragon(size=TILE_SIZE):
    """绘制龙"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 身体
    draw.ellipse([size*0.2, size*0.3, size*0.8, size*0.8], fill=COLORS['PURPLE'])
    
    # 头部
    draw.ellipse([size*0.5, size*0.05, size*0.9, size*0.4], fill=COLORS['PURPLE'])
    
    # 角
    draw.polygon([(size*0.6, size*0.05), (size*0.55, size*0.15), (size*0.65, size*0.15)], fill=COLORS['YELLOW'])
    draw.polygon([(size*0.75, size*0.05), (size*0.7, size*0.15), (size*0.8, size*0.15)], fill=COLORS['YELLOW'])
    
    # 眼睛
    draw.ellipse([size*0.7, size*0.15, size*0.8, size*0.25], fill=COLORS['RED'])
    draw.ellipse([size*0.73, size*0.17, size*0.78, size*0.23], fill=COLORS['BLACK'])
    
    # 鼻子
    draw.ellipse([size*0.8, size*0.3, size*0.88, size*0.35], fill=COLORS['DARK_RED'])
    
    # 翅膀
    draw.polygon([(size*0.1, size*0.2), (size*0.2, size*0.5), (size*0.05, size*0.7)], fill=COLORS['DARK_BLUE'])
    draw.polygon([(size*0.3, size*0.15), (size*0.35, size*0.4), (size*0.15, size*0.35)], fill=COLORS['DARK_BLUE'])
    
    # 腿
    draw.rectangle([size*0.3, size*0.75, size*0.4, size*0.95], fill=COLORS['PURPLE'])
    draw.rectangle([size*0.6, size*0.75, size*0.7, size*0.95], fill=COLORS['PURPLE'])
    
    # 爪子
    draw.rectangle([size*0.25, size*0.9, size*0.32, size*0.95], fill=COLORS['YELLOW'])
    draw.rectangle([size*0.38, size*0.9, size*0.45, size*0.95], fill=COLORS['YELLOW'])
    draw.rectangle([size*0.55, size*0.9, size*0.62, size*0.95], fill=COLORS['YELLOW'])
    draw.rectangle([size*0.68, size*0.9, size*0.75, size*0.95], fill=COLORS['YELLOW'])
    
    # 尾巴
    draw.polygon([(size*0.2, size*0.5), (size*0.1, size*0.3), (size*0.15, size*0.55)], fill=COLORS['PURPLE'])
    
    return img

def draw_wall(size=TILE_SIZE):
    """绘制墙壁"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 主要砖块
    draw.rectangle([0, 0, size, size], fill=COLORS['DARK_GRAY'])
    
    # 砖块纹理
    for i in range(0, size, 8):
        for j in range(0, size, 8):
            if (i + j) % 16 == 0:
                draw.rectangle([i, j, i+4, j+4], fill=COLORS['GRAY'])
    
    # 边框
    draw.rectangle([0, 0, size, 2], fill=COLORS['BLACK'])
    draw.rectangle([0, 0, 2, size], fill=COLORS['BLACK'])
    draw.rectangle([size-2, 0, size, size], fill=COLORS['BLACK'])
    draw.rectangle([0, size-2, size, size], fill=COLORS['BLACK'])
    
    return img

def draw_floor(size=TILE_SIZE):
    """绘制地板"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 主要地板
    draw.rectangle([0, 0, size, size], fill=COLORS['BROWN'])
    
    # 地板纹理
    for i in range(0, size, 8):
        for j in range(0, size, 8):
            if (i + j) % 16 == 0:
                draw.rectangle([i, j, i+4, j+4], fill=COLORS['DARK_GRAY'])
    
    # 偶尔的裂纹
    draw.line([size*0.2, size*0.3, size*0.4, size*0.5], fill=COLORS['DARK_GRAY'], width=1)
    draw.line([size*0.6, size*0.7, size*0.8, size*0.9], fill=COLORS['DARK_GRAY'], width=1)
    
    return img

def draw_stairs_down(size=TILE_SIZE):
    """绘制向下楼梯"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 地板背景
    draw.rectangle([0, 0, size, size], fill=COLORS['BROWN'])
    
    # 楼梯
    for i in range(5):
        y = size*0.1 + i*size*0.15
        draw.rectangle([size*0.2, y, size*0.8, y+size*0.1], fill=COLORS['GRAY'])
        draw.rectangle([size*0.2, y+size*0.1, size*0.8, y+size*0.12], fill=COLORS['DARK_GRAY'])
    
    # 向下箭头
    draw.polygon([(size*0.45, size*0.8), (size*0.55, size*0.8), (size*0.5, size*0.9)], fill=COLORS['RED'])
    
    return img

def draw_stairs_up(size=TILE_SIZE):
    """绘制向上楼梯"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 地板背景
    draw.rectangle([0, 0, size, size], fill=COLORS['BROWN'])
    
    # 楼梯
    for i in range(5):
        y = size*0.1 + i*size*0.15
        draw.rectangle([size*0.2, y, size*0.8, y+size*0.1], fill=COLORS['GRAY'])
        draw.rectangle([size*0.2, y+size*0.1, size*0.8, y+size*0.12], fill=COLORS['DARK_GRAY'])
    
    # 向上箭头
    draw.polygon([(size*0.45, size*0.15), (size*0.55, size*0.15), (size*0.5, size*0.05)], fill=COLORS['GREEN'])
    
    return img

def draw_chest(size=TILE_SIZE):
    """绘制宝箱"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 宝箱主体
    draw.rectangle([size*0.2, size*0.4, size*0.8, size*0.85], fill=COLORS['BROWN'])
    
    # 宝箱盖子
    draw.rectangle([size*0.15, size*0.2, size*0.85, size*0.4], fill=COLORS['BROWN'])
    
    # 金色装饰
    draw.rectangle([size*0.15, size*0.35, size*0.85, size*0.4], fill=COLORS['GOLD'])
    draw.rectangle([size*0.45, size*0.5, size*0.55, size*0.7], fill=COLORS['GOLD'])
    
    # 锁
    draw.ellipse([size*0.43, size*0.48, size*0.57, size*0.52], fill=COLORS['DARK_GRAY'])
    
    return img

def draw_potion(size=TILE_SIZE):
    """绘制药水"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 瓶子主体
    draw.ellipse([size*0.25, size*0.3, size*0.75, size*0.85], fill=COLORS['RED'])
    
    # 瓶颈
    draw.rectangle([size*0.4, size*0.1, size*0.6, size*0.3], fill=COLORS['GRAY'])
    
    # 瓶塞
    draw.rectangle([size*0.38, size*0.05, size*0.62, size*0.15], fill=COLORS['BROWN'])
    
    # 高光
    draw.ellipse([size*0.3, size*0.4, size*0.4, size*0.5], fill=COLORS['WHITE'], outline=None)
    
    return img

def draw_sword(size=TILE_SIZE):
    """绘制剑"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 剑刃
    draw.polygon([(size*0.5, size*0.05), (size*0.4, size*0.6), (size*0.6, size*0.6)], fill=COLORS['GRAY'])
    draw.polygon([(size*0.5, size*0.05), (size*0.45, size*0.5), (size*0.55, size*0.5)], fill=COLORS['LIGHT_GRAY'])
    
    # 剑柄
    draw.rectangle([size*0.4, size*0.6, size*0.6, size*0.8], fill=COLORS['BROWN'])
    
    # 护手
    draw.rectangle([size*0.3, size*0.58, size*0.7, size*0.62], fill=COLORS['GOLD'])
    
    # 剑首
    draw.ellipse([size*0.4, size*0.8, size*0.6, size*0.9], fill=COLORS['GOLD'])
    
    return img

def draw_armor(size=TILE_SIZE):
    """绘制铠甲"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 胸甲
    draw.rectangle([size*0.2, size*0.2, size*0.8, size*0.7], fill=COLORS['GRAY'])
    
    # 肩甲
    draw.ellipse([size*0.1, size*0.2, size*0.3, size*0.4], fill=COLORS['GRAY'])
    draw.ellipse([size*0.7, size*0.2, size*0.9, size*0.4], fill=COLORS['GRAY'])
    
    # 护甲纹理
    for i in range(3):
        draw.rectangle([size*0.25, size*0.3 + i*size*0.1, size*0.75, size*0.32 + i*size*0.1], fill=COLORS['DARK_GRAY'])
    
    # 金色装饰
    draw.rectangle([size*0.45, size*0.2, size*0.55, size*0.7], fill=COLORS['GOLD'])
    
    return img

def generate_all_assets():
    """生成所有游戏素材"""
    create_assets_folder()
    
    # 玩家
    player_img = draw_player()
    player_img.save('assets/player.png')
    
    # 怪物
    slime_img = draw_slime()
    slime_img.save('assets/slime.png')
    
    goblin_img = draw_goblin()
    goblin_img.save('assets/goblin.png')
    
    skeleton_img = draw_skeleton()
    skeleton_img.save('assets/skeleton.png')
    
    orc_img = draw_orc()
    orc_img.save('assets/orc.png')
    
    demon_img = draw_demon()
    demon_img.save('assets/demon.png')
    
    dragon_img = draw_dragon()
    dragon_img.save('assets/dragon.png')
    
    # 地图元素
    wall_img = draw_wall()
    wall_img.save('assets/wall.png')
    
    floor_img = draw_floor()
    floor_img.save('assets/floor.png')
    
    stairs_down_img = draw_stairs_down()
    stairs_down_img.save('assets/stairs_down.png')
    
    stairs_up_img = draw_stairs_up()
    stairs_up_img.save('assets/stairs_up.png')
    
    # 道具
    chest_img = draw_chest()
    chest_img.save('assets/chest.png')
    
    potion_img = draw_potion()
    potion_img.save('assets/potion.png')
    
    # 装备
    sword_img = draw_sword()
    sword_img.save('assets/sword.png')
    
    armor_img = draw_armor()
    armor_img.save('assets/armor.png')
    
    print("所有素材已生成并保存到 assets/ 文件夹！")

if __name__ == "__main__":
    generate_all_assets()