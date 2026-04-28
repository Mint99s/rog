# -*- coding: utf-8 -*-
"""玩家角色系统 - 实现玩家属性、移动、经验升级等功能"""

import pygame
from config import *
from equipment import Equipment

class Player:
    """玩家类"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.prev_x = x
        self.prev_y = y
        
        # 基础属性
        self.base_hp = PLAYER_BASE_HP
        self.base_attack = PLAYER_BASE_ATTACK
        self.base_defense = PLAYER_BASE_DEFENSE
        self.base_speed = PLAYER_BASE_SPEED
        
        # 当前属性
        self.hp = self.base_hp
        self.max_hp = self.base_hp
        self.attack = self.base_attack
        self.defense = self.base_defense
        self.speed = self.base_speed
        
        # 等级和经验
        self.level = PLAYER_BASE_LEVEL
        self.exp = PLAYER_BASE_EXP
        self.exp_to_level = PLAYER_EXP_TO_LEVEL
        
        # 装备
        self.weapon = None
        self.armor = None
        self.accessory = None
        
        # 临时属性加成（药水效果）
        self.temp_attack = 0
        self.temp_defense = 0
        self.temp_speed = 0
        self.temp_attack_duration = 0
        self.temp_defense_duration = 0
        self.temp_speed_duration = 0
        
        # 背包
        self.inventory = []
        self.gold = 0
        
        # 图像
        self.image = None
        self.load_image()
    
    def load_image(self):
        """加载玩家图像"""
        try:
            self.image = pygame.image.load('assets/player.png').convert_alpha()
            # 缩放到瓷砖大小
            self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        except Exception as e:
            print(f"无法加载玩家图像: {e}")
            # 创建备用图像
            self.image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(self.image, COLORS['TEAL'], (TILE_SIZE*0.25, TILE_SIZE*0.35, TILE_SIZE*0.5, TILE_SIZE*0.4))
            pygame.draw.ellipse(self.image, COLORS['ORANGE'], (TILE_SIZE*0.3, TILE_SIZE*0.1, TILE_SIZE*0.4, TILE_SIZE*0.3))
    
    def update_derived_stats(self):
        """更新派生属性（考虑装备和临时加成）"""
        self.attack = self.base_attack
        self.defense = self.base_defense
        self.speed = self.base_speed
        
        # 装备加成
        if self.weapon:
            self.attack += self.weapon.attack
            self.defense += self.weapon.defense
            self.speed += self.weapon.speed
        
        if self.armor:
            self.attack += self.armor.attack
            self.defense += self.armor.defense
            self.speed += self.armor.speed
        
        if self.accessory:
            self.attack += self.accessory.attack
            self.defense += self.accessory.defense
            self.speed += self.accessory.speed
        
        # 临时加成
        self.attack += self.temp_attack
        self.defense += self.temp_defense
        self.speed += self.temp_speed
    
    def update_temp_effects(self):
        """更新临时效果持续时间"""
        if self.temp_attack_duration > 0:
            self.temp_attack_duration -= 1
            if self.temp_attack_duration == 0:
                self.temp_attack = 0
        
        if self.temp_defense_duration > 0:
            self.temp_defense_duration -= 1
            if self.temp_defense_duration == 0:
                self.temp_defense = 0
        
        if self.temp_speed_duration > 0:
            self.temp_speed_duration -= 1
            if self.temp_speed_duration == 0:
                self.temp_speed = 0
        
        self.update_derived_stats()
    
    def move(self, dx, dy, dungeon, entities):
        """移动玩家"""
        new_x = self.x + dx
        new_y = self.y + dy
        
        # 检查是否可以移动
        if dungeon.is_walkable(new_x, new_y):
            # 检查是否有怪物
            for entity in entities:
                if entity.x == new_x and entity.y == new_y and hasattr(entity, 'is_monster') and entity.is_monster:
                    return None  # 有怪物，不能移动
            
            self.prev_x = self.x
            self.prev_y = self.y
            self.x = new_x
            self.y = new_y
            return 'moved'
        
        return None
    
    def attack_entity(self, target):
        """攻击目标"""
        target.take_damage(self.attack)
        actual_damage = max(1, self.attack - target.defense // 2)
        return actual_damage
    
    def take_damage(self, damage):
        """受到伤害"""
        actual_damage = max(1, damage - self.defense // 2)
        self.hp -= actual_damage
        if self.hp < 0:
            self.hp = 0
    
    def heal(self, amount):
        """治疗"""
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp
    
    def gain_exp(self, amount):
        """获得经验"""
        self.exp += amount
        while self.exp >= self.exp_to_level:
            self.level_up()
    
    def level_up(self):
        """升级"""
        self.level += 1
        self.exp -= self.exp_to_level
        self.exp_to_level = int(self.exp_to_level * PLAYER_EXP_MULTIPLIER)
        
        # 提升属性
        self.base_hp += 20
        self.base_attack += 2
        self.base_defense += 1
        
        # 恢复生命值
        self.max_hp = self.base_hp
        self.hp = self.max_hp
        
        self.update_derived_stats()
    
    def equip(self, equipment):
        """装备物品"""
        if equipment.equipment_type == 'weapon':
            if self.weapon:
                self.inventory.append(self.weapon)
            self.weapon = equipment
        elif equipment.equipment_type == 'armor':
            if self.armor:
                self.inventory.append(self.armor)
            self.armor = equipment
        elif equipment.equipment_type == 'accessory':
            if self.accessory:
                self.inventory.append(self.accessory)
            self.accessory = equipment
        
        # 从背包移除
        if equipment in self.inventory:
            self.inventory.remove(equipment)
        
        self.update_derived_stats()
    
    def add_to_inventory(self, item):
        """添加物品到背包"""
        self.inventory.append(item)
    
    def use_potion(self, potion):
        """使用药水"""
        if potion in self.inventory:
            potion.use(self)
            self.inventory.remove(potion)
    
    def is_alive(self):
        """检查是否存活"""
        return self.hp > 0
    
    def draw(self, surface, camera_x=0, camera_y=0):
        """绘制玩家"""
        if self.image:
            screen_x = self.x * TILE_SIZE - camera_x
            screen_y = self.y * TILE_SIZE - camera_y
            surface.blit(self.image, (screen_x, screen_y))
        else:
            # 备用绘制方法
            screen_x = self.x * TILE_SIZE - camera_x
            screen_y = self.y * TILE_SIZE - camera_y
            pygame.draw.rect(surface, COLORS['TEAL'], 
                           (screen_x + TILE_SIZE*0.25, screen_y + TILE_SIZE*0.35, 
                            TILE_SIZE*0.5, TILE_SIZE*0.4))
            pygame.draw.ellipse(surface, COLORS['ORANGE'], 
                              (screen_x + TILE_SIZE*0.3, screen_y + TILE_SIZE*0.1, 
                               TILE_SIZE*0.4, TILE_SIZE*0.3))