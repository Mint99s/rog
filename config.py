# -*- coding: utf-8 -*-
"""游戏配置文件 - 定义所有常量和参数"""

import pygame
from pygame.locals import *

# 屏幕设置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 30
TITLE = "Roguelike地牢探索"

# 颜色定义
COLORS = {
    'BLACK': (0, 0, 0),
    'WHITE': (255, 255, 255),
    'RED': (255, 0, 0),
    'GREEN': (0, 255, 0),
    'BLUE': (0, 0, 255),
    'YELLOW': (255, 255, 0),
    'PURPLE': (128, 0, 128),
    'ORANGE': (255, 165, 0),
    'GRAY': (128, 128, 128),
    'LIGHT_GRAY': (200, 200, 200),
    'DARK_GRAY': (50, 50, 50),
    'BROWN': (139, 69, 19),
    'GOLD': (255, 215, 0),
    'DARK_BLUE': (0, 0, 139),
    'DARK_RED': (139, 0, 0),
    'TEAL': (0, 128, 128)
}

# 地图设置
TILE_SIZE = 32
MAP_WIDTH = 50
MAP_HEIGHT = 40

# 房间设置
ROOM_MIN_SIZE = 4
ROOM_MAX_SIZE = 10
ROOM_MAX_COUNT = 15

# 玩家属性
PLAYER_BASE_HP = 100
PLAYER_BASE_ATTACK = 10
PLAYER_BASE_DEFENSE = 5
PLAYER_BASE_SPEED = 1
PLAYER_BASE_EXP = 0
PLAYER_BASE_LEVEL = 1
PLAYER_EXP_TO_LEVEL = 100
PLAYER_EXP_MULTIPLIER = 1.5

# 怪物属性
MONSTER_BASE_HP = 50
MONSTER_BASE_ATTACK = 5
MONSTER_BASE_DEFENSE = 2
MONSTER_BASE_EXP_REWARD = 20

# 装备等级
EQUIPMENT_LEVELS = {
    'COMMON': 1,
    'UNCOMMON': 1.5,
    'RARE': 2,
    'EPIC': 3,
    'LEGENDARY': 5
}

# 药水效果
POTION_EFFECTS = {
    'HEALTH': 50,
    'STRENGTH': 5,
    'DEFENSE': 3,
    'SPEED': 2,
    'EXPERIENCE': 50
}

# UI设置
UI_PANEL_HEIGHT = 100
UI_STATUS_PANEL_WIDTH = 200
UI_FONT_SIZE = 16
UI_MESSAGE_LINES = 5

# 游戏状态
GAME_STATES = {
    'PLAYING': 0,
    'PAUSED': 1,
    'GAME_OVER': 2,
    'VICTORY': 3,
    'INVENTORY': 4,
    'SHOP': 5
}

# 瓷砖类型
TILE_TYPES = {
    'WALL': 0,
    'FLOOR': 1,
    'STAIRS_DOWN': 2,
    'STAIRS_UP': 3
}

# 怪物类型
MONSTER_TYPES = {
    'SLIME': {
        'name': '史莱姆',
        'hp': 30,
        'attack': 3,
        'defense': 1,
        'speed': 1,
        'exp': 15,
        'color': COLORS['GREEN']
    },
    'GOBLIN': {
        'name': '哥布林',
        'hp': 40,
        'attack': 5,
        'defense': 2,
        'speed': 1,
        'exp': 25,
        'color': COLORS['ORANGE']
    },
    'SKELETON': {
        'name': '骷髅',
        'hp': 50,
        'attack': 7,
        'defense': 3,
        'speed': 1,
        'exp': 35,
        'color': COLORS['GRAY']
    },
    'ORC': {
        'name': '兽人',
        'hp': 70,
        'attack': 10,
        'defense': 5,
        'speed': 1,
        'exp': 50,
        'color': COLORS['BROWN']
    },
    'DEMON': {
        'name': '恶魔',
        'hp': 100,
        'attack': 15,
        'defense': 8,
        'speed': 1,
        'exp': 80,
        'color': COLORS['RED']
    },
    'DRAGON': {
        'name': '龙',
        'hp': 200,
        'attack': 25,
        'defense': 15,
        'speed': 1,
        'exp': 150,
        'color': COLORS['PURPLE']
    }
}

# 装备类型
EQUIPMENT_TYPES = {
    'SWORD': {
        'name': '剑',
        'type': 'weapon',
        'attack': 5,
        'defense': 0,
        'speed': 0,
        'color': COLORS['GRAY']
    },
    'AXE': {
        'name': '斧',
        'type': 'weapon',
        'attack': 8,
        'defense': 0,
        'speed': -1,
        'color': COLORS['BROWN']
    },
    'BOW': {
        'name': '弓',
        'type': 'weapon',
        'attack': 6,
        'defense': 0,
        'speed': 2,
        'color': COLORS['ORANGE']
    },
    'ARMOR': {
        'name': '铠甲',
        'type': 'armor',
        'attack': 0,
        'defense': 5,
        'speed': 0,
        'color': COLORS['GRAY']
    },
    'HELMET': {
        'name': '头盔',
        'type': 'armor',
        'attack': 0,
        'defense': 3,
        'speed': 0,
        'color': COLORS['GRAY']
    },
    'SHIELD': {
        'name': '盾牌',
        'type': 'armor',
        'attack': 0,
        'defense': 4,
        'speed': -1,
        'color': COLORS['BROWN']
    },
    'BOOTS': {
        'name': '靴子',
        'type': 'accessory',
        'attack': 0,
        'defense': 1,
        'speed': 2,
        'color': COLORS['BROWN']
    },
    'RING': {
        'name': '戒指',
        'type': 'accessory',
        'attack': 2,
        'defense': 2,
        'speed': 0,
        'color': COLORS['GOLD']
    },
    'AMULET': {
        'name': '护符',
        'type': 'accessory',
        'attack': 3,
        'defense': 3,
        'speed': 0,
        'color': COLORS['PURPLE']
    }
}

# 药水类型
POTION_TYPES = {
    'HEALTH': {
        'name': '生命药水',
        'effect': 'health',
        'value': 50,
        'color': COLORS['RED']
    },
    'STRENGTH': {
        'name': '力量药水',
        'effect': 'attack',
        'value': 5,
        'duration': 10,
        'color': COLORS['ORANGE']
    },
    'DEFENSE': {
        'name': '防御药水',
        'effect': 'defense',
        'value': 3,
        'duration': 10,
        'color': COLORS['BLUE']
    },
    'SPEED': {
        'name': '速度药水',
        'effect': 'speed',
        'value': 2,
        'duration': 10,
        'color': COLORS['YELLOW']
    },
    'EXPERIENCE': {
        'name': '经验药水',
        'effect': 'experience',
        'value': 50,
        'color': COLORS['PURPLE']
    }
}

# 宝箱内容概率
CHEST_PROBABILITIES = {
    'EQUIPMENT': 0.4,
    'POTION': 0.3,
    'GOLD': 0.2,
    'EMPTY': 0.1
}

# 楼层设置
MAX_FLOOR = 10

# 初始化Pygame
pygame.init()

# 字体
FONT = pygame.font.SysFont('Microsoft YaHei', UI_FONT_SIZE)
FONT_BIG = pygame.font.SysFont('Microsoft YaHei', UI_FONT_SIZE * 2)
FONT_SMALL = pygame.font.SysFont('Microsoft YaHei', UI_FONT_SIZE - 2)