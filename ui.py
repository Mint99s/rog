# -*- coding: utf-8 -*-
"""UI系统 - 实现状态显示、消息日志和界面渲染"""

import pygame
from config import *

class UIPanel:
    """UI面板基类"""
    
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.visible = True
    
    def draw(self, surface):
        """绘制面板"""
        if not self.visible:
            return
        
        # 绘制面板背景
        pygame.draw.rect(surface, COLORS['DARK_GRAY'], 
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (self.x, self.y, self.width, self.height), 2)

class PlayerStatusPanel(UIPanel):
    """玩家状态面板"""
    
    def __init__(self, x, y, width, height, player):
        super().__init__(x, y, width, height)
        self.player = player
    
    def draw(self, surface):
        """绘制玩家状态"""
        if not self.visible:
            return
        
        # 绘制面板背景
        pygame.draw.rect(surface, COLORS['DARK_GRAY'], 
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (self.x, self.y, self.width, self.height), 2)
        
        # 绘制玩家信息
        y_offset = self.y + 10
        x_offset = self.x + 10
        
        # 等级
        level_text = FONT.render(f"等级: {self.player.level}", True, COLORS['WHITE'])
        surface.blit(level_text, (x_offset, y_offset))
        y_offset += 25
        
        # 经验值
        exp_text = FONT.render(f"经验: {self.player.exp}/{self.player.exp_to_level}", True, COLORS['WHITE'])
        surface.blit(exp_text, (x_offset, y_offset))
        y_offset += 5
        
        # 经验条
        exp_bar_width = self.width - 30
        exp_bar_height = 8
        exp_ratio = self.player.exp / self.player.exp_to_level
        
        pygame.draw.rect(surface, COLORS['BLACK'], 
                        (x_offset, y_offset, exp_bar_width, exp_bar_height))
        pygame.draw.rect(surface, COLORS['PURPLE'], 
                        (x_offset, y_offset, int(exp_bar_width * exp_ratio), exp_bar_height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (x_offset, y_offset, exp_bar_width, exp_bar_height), 1)
        y_offset += 20
        
        # 生命值
        hp_text = FONT.render(f"生命: {self.player.hp}/{self.player.max_hp}", True, COLORS['RED'])
        surface.blit(hp_text, (x_offset, y_offset))
        y_offset += 5
        
        # 生命条
        hp_bar_width = self.width - 30
        hp_bar_height = 10
        hp_ratio = self.player.hp / self.player.max_hp
        
        pygame.draw.rect(surface, COLORS['BLACK'], 
                        (x_offset, y_offset, hp_bar_width, hp_bar_height))
        pygame.draw.rect(surface, COLORS['RED'], 
                        (x_offset, y_offset, int(hp_bar_width * hp_ratio), hp_bar_height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (x_offset, y_offset, hp_bar_width, hp_bar_height), 1)
        y_offset += 25
        
        # 属性
        attack_text = FONT.render(f"攻击: {self.player.attack}", True, COLORS['ORANGE'])
        surface.blit(attack_text, (x_offset, y_offset))
        y_offset += 20
        
        defense_text = FONT.render(f"防御: {self.player.defense}", True, COLORS['BLUE'])
        surface.blit(defense_text, (x_offset, y_offset))
        y_offset += 20
        
        speed_text = FONT.render(f"速度: {self.player.speed}", True, COLORS['YELLOW'])
        surface.blit(speed_text, (x_offset, y_offset))
        y_offset += 25
        
        # 金币
        gold_text = FONT.render(f"金币: {self.player.gold}", True, COLORS['GOLD'])
        surface.blit(gold_text, (x_offset, y_offset))
        y_offset += 25
        
        # 装备
        equip_title = FONT.render("装备:", True, COLORS['WHITE'])
        surface.blit(equip_title, (x_offset, y_offset))
        y_offset += 20
        
        if self.player.weapon:
            weapon_text = FONT_SMALL.render(f"武器: {self.player.weapon.name}", True, COLORS['GRAY'])
            surface.blit(weapon_text, (x_offset + 10, y_offset))
            y_offset += 15
        
        if self.player.armor:
            armor_text = FONT_SMALL.render(f"护甲: {self.player.armor.name}", True, COLORS['GRAY'])
            surface.blit(armor_text, (x_offset + 10, y_offset))
            y_offset += 15
        
        if self.player.accessory:
            acc_text = FONT_SMALL.render(f"饰品: {self.player.accessory.name}", True, COLORS['GRAY'])
            surface.blit(acc_text, (x_offset + 10, y_offset))
            y_offset += 15

class MessageLog:
    """消息日志"""
    
    def __init__(self, x, y, width, height, max_lines=UI_MESSAGE_LINES):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.max_lines = max_lines
        self.messages = []
    
    def add_message(self, message, color=COLORS['WHITE']):
        """添加消息"""
        # 将长消息分成多行
        words = message.split(' ')
        lines = []
        current_line = ''
        
        for word in words:
            test_line = current_line + (' ' if current_line else '') + word
            test_surface = FONT.render(test_line, True, color)
            
            if test_surface.get_width() <= self.width - 20:
                current_line = test_line
            else:
                if current_line:
                    lines.append((current_line, color))
                current_line = word
        
        if current_line:
            lines.append((current_line, color))
        
        # 添加到消息列表
        self.messages.extend(lines)
        
        # 限制消息数量
        if len(self.messages) > self.max_lines * 3:
            self.messages = self.messages[-self.max_lines * 2:]
    
    def clear(self):
        """清空消息"""
        self.messages = []
    
    def draw(self, surface):
        """绘制消息日志"""
        # 绘制背景
        pygame.draw.rect(surface, COLORS['DARK_GRAY'], 
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (self.x, self.y, self.width, self.height), 2)
        
        # 绘制消息
        y_offset = self.y + 5
        line_height = UI_FONT_SIZE + 2
        
        # 只显示最后几行
        start_index = max(0, len(self.messages) - self.max_lines)
        
        for i in range(start_index, len(self.messages)):
            message, color = self.messages[i]
            text_surface = FONT.render(message, True, color)
            surface.blit(text_surface, (self.x + 10, y_offset))
            y_offset += line_height

class InventoryPanel(UIPanel):
    """背包面板"""
    
    def __init__(self, x, y, width, height, player):
        super().__init__(x, y, width, height)
        self.player = player
        self.selected_index = 0
        self.visible = False
    
    def draw(self, surface):
        """绘制背包"""
        if not self.visible:
            return
        
        # 绘制背景
        pygame.draw.rect(surface, COLORS['DARK_GRAY'], 
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (self.x, self.y, self.width, self.height), 2)
        
        # 标题
        title = FONT_BIG.render("背包", True, COLORS['WHITE'])
        surface.blit(title, (self.x + self.width//2 - title.get_width()//2, self.y + 10))
        
        # 物品列表
        y_offset = self.y + 60
        items_per_page = 10
        start_index = max(0, self.selected_index - items_per_page + 1)
        
        for i in range(start_index, min(start_index + items_per_page, len(self.player.inventory))):
            item = self.player.inventory[i]
            is_selected = i == self.selected_index
            
            # 高亮选中项
            if is_selected:
                pygame.draw.rect(surface, COLORS['TEAL'], 
                                (self.x + 10, y_offset - 2, self.width - 20, UI_FONT_SIZE + 4))
            
            # 物品名称
            item_name = getattr(item, 'name', '未知物品')
            color = COLORS['GOLD'] if is_selected else COLORS['WHITE']
            text_surface = FONT.render(f"{i+1}. {item_name}", True, color)
            surface.blit(text_surface, (self.x + 20, y_offset))
            
            y_offset += UI_FONT_SIZE + 5
        
        # 操作提示
        hint = FONT_SMALL.render("↑↓选择 | Enter使用/装备 | Esc关闭", True, COLORS['GRAY'])
        surface.blit(hint, (self.x + self.width//2 - hint.get_width()//2, self.y + self.height - 30))
    
    def move_selection(self, delta):
        """移动选择"""
        self.selected_index = max(0, min(self.selected_index + delta, len(self.player.inventory) - 1))
    
    def use_selected_item(self):
        """使用选中的物品"""
        if not self.player.inventory:
            return "背包是空的！"
        
        if self.selected_index < 0 or self.selected_index >= len(self.player.inventory):
            return "无效的选择！"
        
        item = self.player.inventory[self.selected_index]
        
        # 检查物品类型
        if hasattr(item, 'is_potion') and item.is_potion:
            # 药水
            result = item.use(self.player)
            self.player.inventory.remove(item)
            if self.selected_index >= len(self.player.inventory):
                self.selected_index = max(0, len(self.player.inventory) - 1)
            return result
        
        elif hasattr(item, 'equipment_type'):
            # 装备
            self.player.equip(item)
            if self.selected_index >= len(self.player.inventory):
                self.selected_index = max(0, len(self.player.inventory) - 1)
            return f"装备了 {item.name}！"
        
        return "这个物品无法使用！"

class GameOverPanel(UIPanel):
    """游戏结束面板"""
    
    def __init__(self, x, y, width, height, player, floor_level, is_victory=False):
        super().__init__(x, y, width, height)
        self.player = player
        self.floor_level = floor_level
        self.is_victory = is_victory
        self.visible = False
    
    def draw(self, surface):
        """绘制游戏结束面板"""
        if not self.visible:
            return
        
        # 半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(COLORS['BLACK'])
        surface.blit(overlay, (0, 0))
        
        # 主面板
        pygame.draw.rect(surface, COLORS['DARK_GRAY'], 
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (self.x, self.y, self.width, self.height), 3)
        
        # 标题
        if self.is_victory:
            title = FONT_BIG.render("胜利！", True, COLORS['GOLD'])
        else:
            title = FONT_BIG.render("游戏结束", True, COLORS['RED'])
        
        surface.blit(title, (self.x + self.width//2 - title.get_width()//2, self.y + 30))
        
        # 统计信息
        y_offset = self.y + 100
        
        stats = [
            f"到达楼层: {self.floor_level}",
            f"最终等级: {self.player.level}",
            f"获得金币: {self.player.gold}",
            f"背包物品: {len(self.player.inventory)}"
        ]
        
        for stat in stats:
            text = FONT.render(stat, True, COLORS['WHITE'])
            surface.blit(text, (self.x + self.width//2 - text.get_width()//2, y_offset))
            y_offset += 30
        
        # 提示
        hint = FONT.render("按 R 重新开始 | 按 Q 退出", True, COLORS['GRAY'])
        surface.blit(hint, (self.x + self.width//2 - hint.get_width()//2, self.y + self.height - 50))

class FloorIndicator:
    """楼层指示器"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def draw(self, surface, floor_level):
        """绘制楼层指示器"""
        text = FONT_BIG.render(f"第 {floor_level} 层", True, COLORS['GOLD'])
        surface.blit(text, (self.x, self.y))

class HelpPanel:
    """帮助面板"""
    
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.visible = False
    
    def draw(self, surface):
        """绘制帮助面板"""
        if not self.visible:
            return
        
        # 半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(COLORS['BLACK'])
        surface.blit(overlay, (0, 0))
        
        # 主面板
        pygame.draw.rect(surface, COLORS['DARK_GRAY'], 
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, COLORS['LIGHT_GRAY'], 
                        (self.x, self.y, self.width, self.height), 2)
        
        # 标题
        title = FONT_BIG.render("帮助", True, COLORS['WHITE'])
        surface.blit(title, (self.x + self.width//2 - title.get_width()//2, self.y + 20))
        
        # 帮助内容
        help_texts = [
            "移动: WASD 或 方向键",
            "攻击: 移动到怪物位置",
            "打开背包: I",
            "使用/装备物品: Enter (在背包中)",
            "使用药水: 数字键 1-9",
            "下楼梯: > (在楼梯位置)",
            "上楼梯: < (在楼梯位置)",
            "打开宝箱: 移动到宝箱位置",
            "帮助: H",
            "退出: ESC"
        ]
        
        y_offset = self.y + 80
        for text in help_texts:
            text_surface = FONT.render(text, True, COLORS['WHITE'])
            surface.blit(text_surface, (self.x + 30, y_offset))
            y_offset += 25
        
        # 关闭提示
        hint = FONT.render("按 H 或 ESC 关闭", True, COLORS['GRAY'])
        surface.blit(hint, (self.x + self.width//2 - hint.get_width()//2, self.y + self.height - 40))