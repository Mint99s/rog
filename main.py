# -*- coding: utf-8 -*-
"""Roguelike地牢探索游戏 - 主游戏文件"""

import pygame
import random
from pygame.locals import *

# 导入游戏模块
from config import *
from dungeon import Dungeon
from player import Player
from monster import Monster
from items import Potion, Chest, generate_random_potion
from equipment import generate_random_equipment
from ui import (
    PlayerStatusPanel, MessageLog, InventoryPanel, 
    GameOverPanel, FloorIndicator, HelpPanel
)

# 导入素材生成器
from assets import generate_all_assets

class Game:
    """游戏主类"""
    
    def __init__(self):
        # 初始化Pygame
        pygame.init()
        
        # 创建素材
        generate_all_assets()
        
        # 设置显示
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        
        # 游戏状态
        self.game_state = GAME_STATES['PLAYING']
        self.floor_level = 1
        self.turn_count = 0
        
        # 游戏对象
        self.dungeon = None
        self.player = None
        self.monsters = []
        self.items = []
        self.chests = []
        
        # 相机
        self.camera_x = 0
        self.camera_y = 0
        
        # UI组件
        self.status_panel = None
        self.message_log = None
        self.inventory_panel = None
        self.game_over_panel = None
        self.floor_indicator = None
        self.help_panel = None
        
        # 加载图像
        self.images = {}
        self._load_images()
        
        # 初始化游戏
        self._new_game()
    
    def _load_images(self):
        """加载游戏图像"""
        image_files = {
            'wall': 'assets/wall.png',
            'floor': 'assets/floor.png',
            'stairs_down': 'assets/stairs_down.png',
            'stairs_up': 'assets/stairs_up.png'
        }
        
        for name, path in image_files.items():
            try:
                img = pygame.image.load(path).convert_alpha()
                img = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE))
                self.images[name] = img
            except Exception as e:
                print(f"无法加载图像 {path}: {e}")
                # 创建备用图像
                self.images[name] = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                if name == 'wall':
                    pygame.draw.rect(self.images[name], COLORS['DARK_GRAY'], 
                                   (0, 0, TILE_SIZE, TILE_SIZE))
                else:
                    pygame.draw.rect(self.images[name], COLORS['BROWN'], 
                                   (0, 0, TILE_SIZE, TILE_SIZE))
    
    def _new_game(self):
        """开始新游戏"""
        self.game_state = GAME_STATES['PLAYING']
        self.floor_level = 1
        self.turn_count = 0
        
        # 重置玩家（解决重开后立即死亡的问题）
        self.player = None
        
        # 生成地牢
        self._generate_floor()
        
        # 初始化UI
        self._init_ui()
        
        # 添加欢迎消息
        self.message_log.add_message("欢迎来到Roguelike地牢探索！", COLORS['GOLD'])
        self.message_log.add_message("使用 WASD 或方向键移动，按 H 查看帮助。", COLORS['GRAY'])
    
    def _generate_floor(self):
        """生成新楼层"""
        # 生成地牢
        self.dungeon = Dungeon(MAP_WIDTH, MAP_HEIGHT, self.floor_level)
        self.dungeon.generate()
        
        # 重置怪物、物品和宝箱列表
        self.monsters = []
        self.items = []
        self.chests = []
        
        # 获取起始位置
        start_pos = self.dungeon.get_start_position()
        
        # 创建或移动玩家
        if self.player is None:
            self.player = Player(start_pos[0], start_pos[1])
        else:
            self.player.x = start_pos[0]
            self.player.y = start_pos[1]
        
        # 生成怪物
        self._spawn_monsters()
        
        # 生成物品
        self._spawn_items()
        
        # 生成宝箱
        self._spawn_chests()
        
        # 更新相机
        self._update_camera()
    
    def _spawn_monsters(self):
        """生成怪物"""
        # 根据楼层确定怪物数量和类型
        monster_count = 3 + self.floor_level // 2
        
        # 怪物类型权重
        monster_types = list(MONSTER_TYPES.keys())
        weights = [0.3, 0.25, 0.2, 0.15, 0.08, 0.02]  # SLIME到DRAGON
        
        # 根据楼层调整权重
        floor_bonus = self.floor_level * 0.02
        for i in range(len(weights) - 1):
            weights[i] -= floor_bonus
            weights[-1] += floor_bonus
        weights = [max(0, w) for w in weights]
        
        # 确保权重之和不为零
        total_weight = sum(weights)
        if total_weight == 0:
            weights = [1.0] + [0.0] * (len(weights) - 1)
        else:
            weights = [w / total_weight for w in weights]
        
        for _ in range(monster_count):
            # 选择怪物类型
            monster_type = random.choices(monster_types, weights=weights, k=1)[0]
            
            # 获取随机位置
            pos = self.dungeon.get_random_room_tile()
            if pos is None:
                continue
            
            # 确保不是玩家位置
            if pos[0] == self.player.x and pos[1] == self.player.y:
                continue
            
            # 确保不是楼梯位置
            if self.dungeon.is_stairs_down(pos[0], pos[1]) or self.dungeon.is_stairs_up(pos[0], pos[1]):
                continue
            
            # 创建怪物
            monster = Monster(pos[0], pos[1], monster_type, self.floor_level)
            self.monsters.append(monster)
    
    def _spawn_items(self):
        """生成物品"""
        # 根据楼层确定物品数量
        item_count = 2 + self.floor_level // 3
        
        for _ in range(item_count):
            # 随机选择物品类型
            if random.random() < 0.6:
                # 药水
                item = generate_random_potion()
            else:
                # 装备
                item = generate_random_equipment(self.floor_level)
            
            # 获取随机位置
            pos = self.dungeon.get_random_room_tile()
            if pos is None:
                continue
            
            # 确保不是玩家位置
            if pos[0] == self.player.x and pos[1] == self.player.y:
                continue
            
            # 添加到物品列表
            self.items.append((item, pos[0], pos[1]))
    
    def _spawn_chests(self):
        """生成宝箱"""
        # 根据楼层确定宝箱数量
        chest_count = 1 + self.floor_level // 4
        
        for _ in range(chest_count):
            # 获取随机位置
            pos = self.dungeon.get_random_room_tile()
            if pos is None:
                continue
            
            # 确保不是玩家位置
            if pos[0] == self.player.x and pos[1] == self.player.y:
                continue
            
            # 确保不是楼梯位置
            if self.dungeon.is_stairs_down(pos[0], pos[1]) or self.dungeon.is_stairs_up(pos[0], pos[1]):
                continue
            
            # 创建宝箱
            chest = Chest(pos[0], pos[1], self.floor_level)
            self.chests.append(chest)
    
    def _init_ui(self):
        """初始化UI组件"""
        # 状态面板（右侧）
        panel_width = UI_STATUS_PANEL_WIDTH
        panel_x = SCREEN_WIDTH - panel_width
        self.status_panel = PlayerStatusPanel(panel_x, 0, panel_width, SCREEN_HEIGHT, self.player)
        
        # 消息日志（底部）
        log_height = UI_PANEL_HEIGHT
        log_y = SCREEN_HEIGHT - log_height
        log_width = SCREEN_WIDTH - panel_width
        self.message_log = MessageLog(0, log_y, log_width, log_height)
        
        # 背包面板
        inv_width = 400
        inv_height = 500
        inv_x = (SCREEN_WIDTH - inv_width) // 2
        inv_y = (SCREEN_HEIGHT - inv_height) // 2
        self.inventory_panel = InventoryPanel(inv_x, inv_y, inv_width, inv_height, self.player)
        
        # 游戏结束面板
        go_width = 500
        go_height = 400
        go_x = (SCREEN_WIDTH - go_width) // 2
        go_y = (SCREEN_HEIGHT - go_height) // 2
        self.game_over_panel = GameOverPanel(go_x, go_y, go_width, go_height, self.player, self.floor_level)
        
        # 楼层指示器
        self.floor_indicator = FloorIndicator(10, 10)
        
        # 帮助面板
        help_width = 500
        help_height = 400
        help_x = (SCREEN_WIDTH - help_width) // 2
        help_y = (SCREEN_HEIGHT - help_height) // 2
        self.help_panel = HelpPanel(help_x, help_y, help_width, help_height)
    
    def _update_camera(self):
        """更新相机位置"""
        # 考虑右侧状态面板和底部消息面板的宽度
        # 可见区域的尺寸（减去右侧状态面板和底部消息面板）
        visible_width = SCREEN_WIDTH - UI_STATUS_PANEL_WIDTH
        visible_height = SCREEN_HEIGHT - UI_PANEL_HEIGHT
        
        # 让玩家在左侧可见区域的中心
        target_x = self.player.x * TILE_SIZE - visible_width // 2 + TILE_SIZE // 2
        target_y = self.player.y * TILE_SIZE - visible_height // 2 + TILE_SIZE // 2
        
        # 限制相机位置
        max_camera_x = self.dungeon.width * TILE_SIZE - visible_width
        max_camera_y = self.dungeon.height * TILE_SIZE - visible_height
        
        self.camera_x = max(0, min(target_x, max_camera_x))
        self.camera_y = max(0, min(target_y, max_camera_y))
    
    def _handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == QUIT:
                return False
            
            elif event.type == KEYDOWN:
                # 游戏结束状态
                if self.game_state == GAME_STATES['GAME_OVER'] or self.game_state == GAME_STATES['VICTORY']:
                    if event.key == K_r:
                        self._new_game()
                    elif event.key == K_q or event.key == K_ESCAPE:
                        return False
                
                # 帮助面板
                elif self.help_panel.visible:
                    if event.key == K_h or event.key == K_ESCAPE:
                        self.help_panel.visible = False
                
                # 背包面板
                elif self.inventory_panel.visible:
                    if event.key == K_i or event.key == K_ESCAPE:
                        self.inventory_panel.visible = False
                    elif event.key == K_UP:
                        self.inventory_panel.move_selection(-1)
                    elif event.key == K_DOWN:
                        self.inventory_panel.move_selection(1)
                    elif event.key == K_RETURN:
                        result = self.inventory_panel.use_selected_item()
                        if result:
                            self.message_log.add_message(result, COLORS['YELLOW'])
                
                # 正常游戏状态
                elif self.game_state == GAME_STATES['PLAYING']:
                    # 移动
                    moved = False
                    
                    if event.key in (K_w, K_UP):
                        moved = self._try_move(0, -1)
                    elif event.key in (K_s, K_DOWN):
                        moved = self._try_move(0, 1)
                    elif event.key in (K_a, K_LEFT):
                        moved = self._try_move(-1, 0)
                    elif event.key in (K_d, K_RIGHT):
                        moved = self._try_move(1, 0)
                    
                    # 楼梯
                    elif event.key == K_PERIOD:  # > 键
                        if self.dungeon.is_stairs_down(self.player.x, self.player.y):
                            self._go_downstairs()
                    
                    elif event.key == K_COMMA:  # < 键
                        if self.dungeon.is_stairs_up(self.player.x, self.player.y):
                            self._go_upstairs()
                    
                    # 背包
                    elif event.key == K_i:
                        self.inventory_panel.visible = True
                    
                    # 帮助
                    elif event.key == K_h:
                        self.help_panel.visible = True
                    
                    # 数字键使用药水
                    elif K_1 <= event.key <= K_9:
                        index = event.key - K_1
                        if 0 <= index < len(self.player.inventory):
                            item = self.player.inventory[index]
                            if hasattr(item, 'is_potion') and item.is_potion:
                                result = item.use(self.player)
                                self.player.inventory.remove(item)
                                self.message_log.add_message(result, COLORS['YELLOW'])
                    
                    # 移动后处理
                    if moved:
                        self._post_move_actions()
                        self._end_turn()
        
        return True
    
    def _try_move(self, dx, dy):
        """尝试移动"""
        new_x = self.player.x + dx
        new_y = self.player.y + dy
        
        # 检查是否有怪物
        for monster in self.monsters:
            if monster.x == new_x and monster.y == new_y and monster.is_alive():
                # 攻击怪物
                damage = self.player.attack_entity(monster)
                self.message_log.add_message(
                    f"你攻击了 {monster.name}，造成 {damage} 点伤害！", 
                    COLORS['ORANGE']
                )
                
                if not monster.is_alive():
                    self.message_log.add_message(
                        f"{monster.name} 被击败了！获得 {monster.exp_reward} 经验值！", 
                        COLORS['GREEN']
                    )
                    self.player.gain_exp(monster.exp_reward)
                    
                    # 检查升级
                    if self.player.exp >= self.player.exp_to_level:
                        self.message_log.add_message(
                            f"恭喜！你升级到了 {self.player.level} 级！", 
                            COLORS['GOLD']
                        )
                
                return True
        
        # 正常移动
        result = self.player.move(dx, dy, self.dungeon, self.monsters + self.chests)
        return result is not None
    
    def _post_move_actions(self):
        """移动后的动作"""
        # 检查是否踩到物品
        for item, x, y in self.items[:]:
            if x == self.player.x and y == self.player.y:
                self.player.add_to_inventory(item)
                self.message_log.add_message(f"你捡起了 {item.name}！", COLORS['YELLOW'])
                self.items.remove((item, x, y))
        
        # 检查是否踩到宝箱
        for chest in self.chests:
            if chest.x == self.player.x and chest.y == self.player.y and not chest.opened:
                result = chest.open(self.player)
                self.message_log.add_message(result, COLORS['YELLOW'])
    
    def _end_turn(self):
        """结束回合"""
        self.turn_count += 1
        
        # 更新怪物
        for monster in self.monsters:
            if monster.is_alive():
                monster.update(self.player, self.dungeon, 
                              [self.player] + [m for m in self.monsters if m != monster])
        
        # 更新临时效果
        self.player.update_temp_effects()
        
        # 更新相机
        self._update_camera()
        
        # 检查玩家是否死亡
        if not self.player.is_alive():
            self._game_over(victory=False)
    
    def _go_downstairs(self):
        """下楼梯"""
        if self.floor_level >= MAX_FLOOR:
            self._game_over(victory=True)
        else:
            self.floor_level += 1
            self._generate_floor()
            self.message_log.add_message(f"你进入了第 {self.floor_level} 层！", COLORS['GOLD'])
    
    def _go_upstairs(self):
        """上楼梯"""
        if self.floor_level > 1:
            self.floor_level -= 1
            self._generate_floor()
            self.message_log.add_message(f"你回到了第 {self.floor_level} 层！", COLORS['GRAY'])
    
    def _game_over(self, victory=False):
        """游戏结束"""
        if victory:
            self.game_state = GAME_STATES['VICTORY']
            self.message_log.add_message("恭喜你完成了所有楼层！", COLORS['GOLD'])
        else:
            self.game_state = GAME_STATES['GAME_OVER']
            self.message_log.add_message("你死了...", COLORS['RED'])
        
        self.game_over_panel.is_victory = victory
        self.game_over_panel.visible = True
    
    def _draw(self):
        """绘制游戏"""
        # 更新相机位置（每帧都更新，确保跟随玩家）
        if self.player and self.dungeon:
            self._update_camera()
        
        # 清屏
        self.screen.fill(COLORS['BLACK'])
        
        # 绘制地牢
        self._draw_dungeon()
        
        # 绘制物品
        self._draw_items()
        
        # 绘制宝箱
        self._draw_chests()
        
        # 绘制怪物
        self._draw_monsters()
        
        # 绘制玩家
        self._draw_player()
        
        # 绘制UI
        self._draw_ui()
        
        # 刷新显示
        pygame.display.flip()
    
    def _draw_dungeon(self):
        """绘制地牢"""
        # 计算可见的瓷砖范围
        start_x = max(0, self.camera_x // TILE_SIZE)
        start_y = max(0, self.camera_y // TILE_SIZE)
        end_x = min(self.dungeon.width, (self.camera_x + SCREEN_WIDTH) // TILE_SIZE + 1)
        end_y = min(self.dungeon.height, (self.camera_y + SCREEN_HEIGHT - UI_PANEL_HEIGHT) // TILE_SIZE + 1)
        
        # 绘制瓷砖
        for x in range(start_x, end_x):
            for y in range(start_y, end_y):
                tile_type = self.dungeon.tiles[x][y]
                screen_x = x * TILE_SIZE - self.camera_x
                screen_y = y * TILE_SIZE - self.camera_y
                
                if tile_type == TILE_TYPES['WALL']:
                    if 'wall' in self.images:
                        self.screen.blit(self.images['wall'], (screen_x, screen_y))
                    else:
                        pygame.draw.rect(self.screen, COLORS['DARK_GRAY'], 
                                       (screen_x, screen_y, TILE_SIZE, TILE_SIZE))
                
                elif tile_type == TILE_TYPES['FLOOR']:
                    if 'floor' in self.images:
                        self.screen.blit(self.images['floor'], (screen_x, screen_y))
                    else:
                        pygame.draw.rect(self.screen, COLORS['BROWN'], 
                                       (screen_x, screen_y, TILE_SIZE, TILE_SIZE))
                
                elif tile_type == TILE_TYPES['STAIRS_DOWN']:
                    if 'floor' in self.images:
                        self.screen.blit(self.images['floor'], (screen_x, screen_y))
                    if 'stairs_down' in self.images:
                        self.screen.blit(self.images['stairs_down'], (screen_x, screen_y))
                
                elif tile_type == TILE_TYPES['STAIRS_UP']:
                    if 'floor' in self.images:
                        self.screen.blit(self.images['floor'], (screen_x, screen_y))
                    if 'stairs_up' in self.images:
                        self.screen.blit(self.images['stairs_up'], (screen_x, screen_y))
    
    def _draw_items(self):
        """绘制物品"""
        for item, x, y in self.items:
            screen_x = x * TILE_SIZE - self.camera_x
            screen_y = y * TILE_SIZE - self.camera_y
            
            # 检查是否在可见范围内
            if (0 <= screen_x < SCREEN_WIDTH and 
                0 <= screen_y < SCREEN_HEIGHT - UI_PANEL_HEIGHT):
                if hasattr(item, 'draw'):
                    item.draw(self.screen, screen_x, screen_y)
                else:
                    # 备用绘制
                    pygame.draw.rect(self.screen, COLORS['YELLOW'], 
                                   (screen_x + TILE_SIZE*0.25, screen_y + TILE_SIZE*0.25, 
                                    TILE_SIZE*0.5, TILE_SIZE*0.5))
    
    def _draw_chests(self):
        """绘制宝箱"""
        for chest in self.chests:
            screen_x = chest.x * TILE_SIZE - self.camera_x
            screen_y = chest.y * TILE_SIZE - self.camera_y
            
            # 检查是否在可见范围内
            if (0 <= screen_x < SCREEN_WIDTH and 
                0 <= screen_y < SCREEN_HEIGHT - UI_PANEL_HEIGHT):
                chest.draw(self.screen, self.camera_x, self.camera_y)
    
    def _draw_monsters(self):
        """绘制怪物"""
        for monster in self.monsters:
            if monster.is_alive():
                screen_x = monster.x * TILE_SIZE - self.camera_x
                screen_y = monster.y * TILE_SIZE - self.camera_y
                
                # 检查是否在可见范围内
                if (0 <= screen_x < SCREEN_WIDTH and 
                    0 <= screen_y < SCREEN_HEIGHT - UI_PANEL_HEIGHT):
                    monster.draw(self.screen, self.camera_x, self.camera_y)
    
    def _draw_player(self):
        """绘制玩家"""
        self.player.draw(self.screen, self.camera_x, self.camera_y)
    
    def _draw_ui(self):
        """绘制UI"""
        # 状态面板
        if self.status_panel:
            self.status_panel.draw(self.screen)
        
        # 消息日志
        if self.message_log:
            self.message_log.draw(self.screen)
        
        # 楼层指示器
        if self.floor_indicator:
            self.floor_indicator.draw(self.screen, self.floor_level)
        
        # 背包面板
        if self.inventory_panel:
            self.inventory_panel.draw(self.screen)
        
        # 帮助面板
        if self.help_panel:
            self.help_panel.draw(self.screen)
        
        # 游戏结束面板
        if self.game_over_panel:
            self.game_over_panel.draw(self.screen)
    
    def run(self):
        """运行游戏主循环"""
        running = True
        
        while running:
            # 处理事件
            running = self._handle_events()
            
            # 绘制
            self._draw()
            
            # 控制帧率
            self.clock.tick(FPS)
        
        # 退出
        pygame.quit()

if __name__ == "__main__":
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"游戏发生错误: {e}")
        import traceback
        traceback.print_exc()
        pygame.quit()