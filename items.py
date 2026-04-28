# -*- coding: utf-8 -*-
"""道具系统 - 实现药水和宝箱功能"""

import pygame
import random
from config import *
from equipment import generate_random_equipment

class Potion:
    """药水类"""
    
    def __init__(self, potion_type='HEALTH'):
        self.potion_type = potion_type
        self.is_potion = True
        
        # 从配置中获取药水属性
        potion_data = POTION_TYPES.get(potion_type, POTION_TYPES['HEALTH'])
        self.name = potion_data['name']
        self.effect = potion_data['effect']
        self.value = potion_data['value']
        self.duration = potion_data.get('duration', 0)
        self.color = potion_data['color']
        
        # 图像
        self.image = None
        self.load_image()
    
    def load_image(self):
        """加载药水图像"""
        try:
            self.image = pygame.image.load('assets/potion.png').convert_alpha()
            self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        except Exception as e:
            print(f"无法加载药水图像: {e}")
            # 创建备用图像
            self.image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.ellipse(self.image, self.color, 
                              (TILE_SIZE*0.25, TILE_SIZE*0.3, TILE_SIZE*0.5, TILE_SIZE*0.55))
    
    def use(self, player):
        """使用药水"""
        if self.effect == 'health':
            player.heal(self.value)
            return f"使用了{self.name}，恢复了{self.value}点生命值！"
        
        elif self.effect == 'attack':
            player.temp_attack += self.value
            player.temp_attack_duration = self.duration
            player.update_derived_stats()
            return f"使用了{self.name}，攻击力提升{self.value}点，持续{self.duration}回合！"
        
        elif self.effect == 'defense':
            player.temp_defense += self.value
            player.temp_defense_duration = self.duration
            player.update_derived_stats()
            return f"使用了{self.name}，防御力提升{self.value}点，持续{self.duration}回合！"
        
        elif self.effect == 'speed':
            player.temp_speed += self.value
            player.temp_speed_duration = self.duration
            player.update_derived_stats()
            return f"使用了{self.name}，速度提升{self.value}点，持续{self.duration}回合！"
        
        elif self.effect == 'experience':
            player.gain_exp(self.value)
            return f"使用了{self.name}，获得了{self.value}点经验值！"
        
        return f"使用了{self.name}！"
    
    def draw(self, surface, x, y):
        """绘制药水"""
        if self.image:
            surface.blit(self.image, (x, y))
        else:
            pygame.draw.ellipse(surface, self.color, (x, y, TILE_SIZE, TILE_SIZE))

class Chest:
    """宝箱类"""
    
    def __init__(self, x, y, floor_level=1):
        self.x = x
        self.y = y
        self.floor_level = floor_level
        self.is_chest = True
        self.opened = False
        
        # 宝箱内容
        self.contents = self._generate_contents()
        
        # 图像
        self.image = None
        self.opened_image = None
        self.load_images()
    
    def _generate_contents(self):
        """生成宝箱内容"""
        contents = []
        
        # 随机选择内容类型
        items_count = random.randint(1, 3)
        
        for _ in range(items_count):
            rand = random.random()
            
            if rand < CHEST_PROBABILITIES['EQUIPMENT']:
                # 装备
                equipment = generate_random_equipment(self.floor_level)
                contents.append(equipment)
            
            elif rand < CHEST_PROBABILITIES['EQUIPMENT'] + CHEST_PROBABILITIES['POTION']:
                # 药水
                potion_types = list(POTION_TYPES.keys())
                potion_type = random.choice(potion_types)
                potion = Potion(potion_type)
                contents.append(potion)
            
            elif rand < CHEST_PROBABILITIES['EQUIPMENT'] + CHEST_PROBABILITIES['POTION'] + CHEST_PROBABILITIES['GOLD']:
                # 金币
                gold_amount = random.randint(10, 50) * self.floor_level
                contents.append(('gold', gold_amount))
            
            else:
                # 空的
                pass
        
        return contents
    
    def load_images(self):
        """加载宝箱图像"""
        try:
            self.image = pygame.image.load('assets/chest.png').convert_alpha()
            self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
            
            # 创建打开的宝箱图像
            self.opened_image = self.image.copy()
            # 简单标记为已打开（实际可以更复杂）
        except Exception as e:
            print(f"无法加载宝箱图像: {e}")
            # 创建备用图像
            self.image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(self.image, COLORS['BROWN'], 
                           (TILE_SIZE*0.2, TILE_SIZE*0.4, TILE_SIZE*0.6, TILE_SIZE*0.45))
            pygame.draw.rect(self.image, COLORS['GOLD'], 
                           (TILE_SIZE*0.2, TILE_SIZE*0.35, TILE_SIZE*0.6, TILE_SIZE*0.05))
            self.opened_image = self.image
    
    def open(self, player):
        """打开宝箱"""
        if self.opened:
            return "这个宝箱已经被打开过了。"
        
        self.opened = True
        messages = []
        
        for item in self.contents:
            if isinstance(item, tuple) and item[0] == 'gold':
                # 金币
                gold_amount = item[1]
                player.gold += gold_amount
                messages.append(f"获得了 {gold_amount} 金币！")
            else:
                # 物品
                player.add_to_inventory(item)
                messages.append(f"获得了 {item.name}！")
        
        if not messages:
            messages.append("宝箱是空的...")
        
        return "\n".join(messages)
    
    def draw(self, surface, camera_x=0, camera_y=0):
        """绘制宝箱"""
        screen_x = self.x * TILE_SIZE - camera_x
        screen_y = self.y * TILE_SIZE - camera_y
        
        if self.opened and self.opened_image:
            surface.blit(self.opened_image, (screen_x, screen_y))
        elif self.image:
            surface.blit(self.image, (screen_x, screen_y))
        else:
            # 备用绘制方法
            pygame.draw.rect(surface, COLORS['BROWN'], 
                           (screen_x + TILE_SIZE*0.2, screen_y + TILE_SIZE*0.4, 
                            TILE_SIZE*0.6, TILE_SIZE*0.45))
            pygame.draw.rect(surface, COLORS['GOLD'], 
                           (screen_x + TILE_SIZE*0.2, screen_y + TILE_SIZE*0.35, 
                            TILE_SIZE*0.6, TILE_SIZE*0.05))

def generate_random_potion():
    """生成随机药水"""
    potion_types = list(POTION_TYPES.keys())
    potion_type = random.choice(potion_types)
    return Potion(potion_type)