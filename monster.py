# -*- coding: utf-8 -*-
"""怪物AI系统 - 实现怪物的生成、移动、攻击等功能"""

import pygame
import random
from config import *

class Monster:
    """怪物类"""
    
    def __init__(self, x, y, monster_type='SLIME', floor_level=1):
        self.x = x
        self.y = y
        self.monster_type = monster_type
        self.floor_level = floor_level
        self.is_monster = True
        
        # 从配置中获取怪物属性
        monster_data = MONSTER_TYPES.get(monster_type, MONSTER_TYPES['SLIME'])
        self.name = monster_data['name']
        
        # 根据楼层等级调整属性
        level_multiplier = 1 + (floor_level - 1) * 0.2
        
        self.base_hp = int(monster_data['hp'] * level_multiplier)
        self.base_attack = int(monster_data['attack'] * level_multiplier)
        self.base_defense = int(monster_data['defense'] * level_multiplier)
        self.speed = monster_data['speed']
        self.exp_reward = int(monster_data['exp'] * level_multiplier)
        self.color = monster_data['color']
        
        # 当前属性
        self.hp = self.base_hp
        self.max_hp = self.base_hp
        self.attack = self.base_attack
        self.defense = self.base_defense
        
        # AI状态
        self.state = 'idle'
        self.awake = False
        self.move_count = 0
        
        # 图像
        self.image = None
        self.load_image()
    
    def load_image(self):
        """加载怪物图像"""
        image_map = {
            'SLIME': 'assets/slime.png',
            'GOBLIN': 'assets/goblin.png',
            'SKELETON': 'assets/skeleton.png',
            'ORC': 'assets/orc.png',
            'DEMON': 'assets/demon.png',
            'DRAGON': 'assets/dragon.png'
        }
        
        image_path = image_map.get(self.monster_type, 'assets/slime.png')
        
        try:
            self.image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        except Exception as e:
            print(f"无法加载怪物图像 {image_path}: {e}")
            # 创建备用图像
            self.image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.ellipse(self.image, self.color, 
                              (TILE_SIZE*0.1, TILE_SIZE*0.1, TILE_SIZE*0.8, TILE_SIZE*0.8))
    
    def update(self, player, dungeon, entities):
        """更新怪物状态和行为"""
        if not self.is_alive():
            return
        
        # 检查是否看到玩家
        distance_to_player = self._get_distance(player.x, player.y)
        
        # 简单的视野范围（5格）
        if distance_to_player <= 5:
            self.awake = True
            self.state = 'chase'
        else:
            self.awake = False
            self.state = 'idle'
        
        # 执行行为
        if self.state == 'chase':
            self._chase_player(player, dungeon, entities)
        elif self.state == 'idle':
            self._wander(dungeon, entities)
    
    def _chase_player(self, player, dungeon, entities):
        """追逐玩家"""
        # 简单的追逐算法：向玩家方向移动
        dx = player.x - self.x
        dy = player.y - self.y
        
        # 检查是否相邻，可以攻击
        if abs(dx) <= 1 and abs(dy) <= 1:
            # 相邻，攻击玩家
            if not (dx == 0 and dy == 0):
                damage = max(1, self.attack - player.defense)
                player.take_damage(damage)
                return
        
        # 移动向玩家
        move_x = 0
        move_y = 0
        
        if dx != 0:
            move_x = dx // abs(dx)
        if dy != 0:
            move_y = dy // abs(dy)
        
        # 优先选择离玩家更近的方向
        if random.random() < 0.5 and move_x != 0:
            if self._can_move_to(self.x + move_x, self.y, dungeon, entities):
                self.x += move_x
                return
        
        if move_y != 0:
            if self._can_move_to(self.x, self.y + move_y, dungeon, entities):
                self.y += move_y
                return
        
        # 尝试另一个方向
        if move_x != 0:
            if self._can_move_to(self.x + move_x, self.y, dungeon, entities):
                self.x += move_x
                return
        
        if move_y != 0:
            if self._can_move_to(self.x, self.y + move_y, dungeon, entities):
                self.y += move_y
                return
    
    def _wander(self, dungeon, entities):
        """随机游荡"""
        self.move_count += 1
        if self.move_count < 2:  # 每2回合移动一次
            return
        
        self.move_count = 0
        
        # 随机选择方向
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        random.shuffle(directions)
        
        for dx, dy in directions:
            if self._can_move_to(self.x + dx, self.y + dy, dungeon, entities):
                self.x += dx
                self.y += dy
                break
    
    def _can_move_to(self, x, y, dungeon, entities):
        """检查是否可以移动到指定位置"""
        # 检查是否是墙壁
        if not dungeon.is_walkable(x, y):
            return False
        
        # 检查是否有其他实体
        for entity in entities:
            if entity is not self and entity.x == x and entity.y == y:
                # 检查是否是玩家
                if hasattr(entity, 'is_monster') and not entity.is_monster:
                    return False  # 不能移动到玩家位置
                if hasattr(entity, 'is_monster') and entity.is_monster:
                    return False  # 不能移动到其他怪物位置
                # 允许移动到物品和宝箱位置（会收集它们）
        
        return True
    
    def _get_distance(self, target_x, target_y):
        """计算到目标的曼哈顿距离"""
        return abs(self.x - target_x) + abs(self.y - target_y)
    
    def take_damage(self, damage):
        """受到伤害"""
        self.hp -= max(0, damage - self.defense // 2)
        if self.hp < 0:
            self.hp = 0
    
    def is_alive(self):
        """检查是否存活"""
        return self.hp > 0
    
    def draw(self, surface, camera_x=0, camera_y=0):
        """绘制怪物"""
        screen_x = self.x * TILE_SIZE - camera_x
        screen_y = self.y * TILE_SIZE - camera_y
        
        if self.image:
            surface.blit(self.image, (screen_x, screen_y))
        else:
            # 备用绘制方法
            pygame.draw.ellipse(surface, self.color, 
                              (screen_x + TILE_SIZE*0.1, screen_y + TILE_SIZE*0.1, 
                               TILE_SIZE*0.8, TILE_SIZE*0.8))
        
        # 绘制血条
        if self.is_alive():
            bar_width = TILE_SIZE
            bar_height = 4
            bar_x = screen_x
            bar_y = screen_y - 6
            
            # 背景
            pygame.draw.rect(surface, COLORS['DARK_GRAY'], 
                           (bar_x, bar_y, bar_width, bar_height))
            
            # 血量
            hp_ratio = self.hp / self.max_hp
            pygame.draw.rect(surface, COLORS['RED'], 
                           (bar_x, bar_y, int(bar_width * hp_ratio), bar_height))