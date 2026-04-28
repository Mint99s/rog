# -*- coding: utf-8 -*-
"""装备系统 - 实现武器、护甲和属性加成功能"""

import pygame
import random
from config import *

class Equipment:
    """装备类"""
    
    def __init__(self, equipment_type='SWORD', rarity='COMMON', floor_level=1):
        self.equipment_type_key = equipment_type
        self.rarity = rarity
        self.floor_level = floor_level
        
        # 从配置中获取装备基础属性
        equipment_data = EQUIPMENT_TYPES.get(equipment_type, EQUIPMENT_TYPES['SWORD'])
        self.name = equipment_data['name']
        self.equipment_type = equipment_data['type']
        self.base_attack = equipment_data['attack']
        self.base_defense = equipment_data['defense']
        self.base_speed = equipment_data['speed']
        self.color = equipment_data['color']
        
        # 根据稀有度和楼层调整属性
        rarity_multiplier = EQUIPMENT_LEVELS.get(rarity, 1)
        floor_multiplier = 1 + (floor_level - 1) * 0.15
        
        self.attack = int(self.base_attack * rarity_multiplier * floor_multiplier)
        self.defense = int(self.base_defense * rarity_multiplier * floor_multiplier)
        self.speed = int(self.base_speed * rarity_multiplier)
        
        # 随机生成名字后缀
        self._generate_name_suffix()
        
        # 图像
        self.image = None
        self.load_image()
    
    def _generate_name_suffix(self):
        """生成装备名字后缀"""
        rarity_names = {
            'COMMON': '普通',
            'UNCOMMON': '精良',
            'RARE': '稀有',
            'EPIC': '史诗',
            'LEGENDARY': '传说'
        }
        
        suffixes = {
            'COMMON': ['的', '基础', '简单'],
            'UNCOMMON': ['的', '优质', '强化'],
            'RARE': ['', '神秘', '古老'],
            'EPIC': ['的', '传说', '神话'],
            'LEGENDARY': ['', '神器', '至高']
        }
        
        rarity_name = rarity_names.get(self.rarity, '普通')
        rarity_suffixes = suffixes.get(self.rarity, ['的'])
        suffix = random.choice(rarity_suffixes)
        
        # 根据属性添加额外后缀
        attr_suffix = ''
        if self.attack > 5:
            attr_suffix = ' 力量+'
        elif self.defense > 5:
            attr_suffix = ' 守护+'
        elif self.speed > 0:
            attr_suffix = ' 迅捷+'
        
        self.name = f"[{rarity_name}] {self.name}{suffix}{attr_suffix}"
    
    def load_image(self):
        """加载装备图像"""
        # 根据装备类型选择图像
        image_map = {
            'SWORD': 'assets/sword.png',
            'AXE': 'assets/sword.png',
            'BOW': 'assets/sword.png',
            'ARMOR': 'assets/armor.png',
            'HELMET': 'assets/armor.png',
            'SHIELD': 'assets/armor.png',
            'BOOTS': 'assets/armor.png',
            'RING': 'assets/armor.png',
            'AMULET': 'assets/armor.png'
        }
        
        image_path = image_map.get(self.equipment_type_key, 'assets/sword.png')
        
        try:
            self.image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        except Exception as e:
            print(f"无法加载装备图像 {image_path}: {e}")
            # 创建备用图像
            self.image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(self.image, self.color, 
                           (TILE_SIZE*0.2, TILE_SIZE*0.2, TILE_SIZE*0.6, TILE_SIZE*0.6))
    
    def get_description(self):
        """获取装备描述"""
        desc = f"{self.name}\n"
        if self.attack > 0:
            desc += f"攻击: +{self.attack}\n"
        if self.defense > 0:
            desc += f"防御: +{self.defense}\n"
        if self.speed != 0:
            if self.speed > 0:
                desc += f"速度: +{self.speed}\n"
            else:
                desc += f"速度: {self.speed}\n"
        
        return desc
    
    def draw(self, surface, x, y):
        """绘制装备"""
        if self.image:
            surface.blit(self.image, (x, y))
        else:
            pygame.draw.rect(surface, self.color, (x, y, TILE_SIZE, TILE_SIZE))

def generate_random_equipment(floor_level=1):
    """生成随机装备"""
    # 随机选择装备类型
    equipment_types = list(EQUIPMENT_TYPES.keys())
    equipment_type = random.choice(equipment_types)
    
    # 随机选择稀有度
    rarities = ['COMMON', 'UNCOMMON', 'RARE', 'EPIC', 'LEGENDARY']
    weights = [0.5, 0.3, 0.15, 0.04, 0.01]
    
    # 根据楼层调整稀有度概率
    floor_bonus = floor_level * 0.01
    for i in range(len(weights) - 1):
        weights[i] -= floor_bonus
        weights[-1] += floor_bonus
    
    rarity = random.choices(rarities, weights=weights, k=1)[0]
    
    return Equipment(equipment_type, rarity, floor_level)