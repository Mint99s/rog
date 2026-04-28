# -*- coding: utf-8 -*-
"""地牢生成系统 - 生成随机地牢、房间连接和走廊"""

import random
from config import *

class Room:
    """房间类"""
    
    def __init__(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.center_x = x + w // 2
        self.center_y = y + h // 2
    
    def intersects(self, other):
        """检查是否与另一个房间相交"""
        return (self.x <= other.x + other.w and
                self.x + self.w >= other.x and
                self.y <= other.y + other.h and
                self.y + self.h >= other.y)

class Dungeon:
    """地牢类"""
    
    def __init__(self, width, height, floor_level=1):
        self.width = width
        self.height = height
        self.floor_level = floor_level
        self.tiles = [[TILE_TYPES['WALL'] for _ in range(height)] for _ in range(width)]
        self.rooms = []
        self.corridors = []
        self.stairs_down = None
        self.stairs_up = None
    
    def generate(self):
        """生成地牢"""
        self.tiles = [[TILE_TYPES['WALL'] for _ in range(self.height)] for _ in range(self.width)]
        self.rooms = []
        self.corridors = []
        
        # 生成房间
        for _ in range(ROOM_MAX_COUNT):
            w = random.randint(ROOM_MIN_SIZE, ROOM_MAX_SIZE)
            h = random.randint(ROOM_MIN_SIZE, ROOM_MAX_SIZE)
            x = random.randint(1, self.width - w - 1)
            y = random.randint(1, self.height - h - 1)
            
            new_room = Room(x, y, w, h)
            
            # 检查是否与其他房间相交
            intersects = False
            for other_room in self.rooms:
                if new_room.intersects(other_room):
                    intersects = True
                    break
            
            if not intersects:
                self._carve_room(new_room)
                self.rooms.append(new_room)
        
        # 连接房间
        if len(self.rooms) > 1:
            for i in range(1, len(self.rooms)):
                prev_room = self.rooms[i-1]
                curr_room = self.rooms[i]
                
                # 随机选择连接方式：水平优先或垂直优先
                if random.random() < 0.5:
                    self._create_h_corridor(prev_room.center_x, curr_room.center_x, prev_room.center_y)
                    self._create_v_corridor(prev_room.center_y, curr_room.center_y, curr_room.center_x)
                else:
                    self._create_v_corridor(prev_room.center_y, curr_room.center_y, prev_room.center_x)
                    self._create_h_corridor(prev_room.center_x, curr_room.center_x, curr_room.center_y)
        
        # 设置楼梯
        if self.rooms:
            # 第一个房间作为起始点，设置向上楼梯（如果有）
            first_room = self.rooms[0]
            self.stairs_up = (first_room.center_x, first_room.center_y)
            self.tiles[first_room.center_x][first_room.center_y] = TILE_TYPES['STAIRS_UP']
            
            # 最后一个房间设置向下楼梯
            last_room = self.rooms[-1]
            self.stairs_down = (last_room.center_x, last_room.center_y)
            self.tiles[last_room.center_x][last_room.center_y] = TILE_TYPES['STAIRS_DOWN']
    
    def _carve_room(self, room):
        """雕刻房间"""
        for x in range(room.x, room.x + room.w):
            for y in range(room.y, room.y + room.h):
                if 0 <= x < self.width and 0 <= y < self.height:
                    self.tiles[x][y] = TILE_TYPES['FLOOR']
    
    def _create_h_corridor(self, x1, x2, y):
        """创建水平走廊"""
        for x in range(min(x1, x2), max(x1, x2) + 1):
            if 0 <= x < self.width and 0 <= y < self.height:
                self.tiles[x][y] = TILE_TYPES['FLOOR']
                self.corridors.append((x, y))
    
    def _create_v_corridor(self, y1, y2, x):
        """创建垂直走廊"""
        for y in range(min(y1, y2), max(y1, y2) + 1):
            if 0 <= x < self.width and 0 <= y < self.height:
                self.tiles[x][y] = TILE_TYPES['FLOOR']
                self.corridors.append((x, y))
    
    def is_walkable(self, x, y):
        """检查是否可以行走"""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.tiles[x][y] != TILE_TYPES['WALL']
        return False
    
    def is_stairs_down(self, x, y):
        """检查是否是向下楼梯"""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.tiles[x][y] == TILE_TYPES['STAIRS_DOWN']
        return False
    
    def is_stairs_up(self, x, y):
        """检查是否是向上楼梯"""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.tiles[x][y] == TILE_TYPES['STAIRS_UP']
        return False
    
    def get_random_floor_tile(self):
        """获取随机的地板位置"""
        floor_tiles = []
        for x in range(self.width):
            for y in range(self.height):
                if self.tiles[x][y] == TILE_TYPES['FLOOR']:
                    floor_tiles.append((x, y))
        
        if floor_tiles:
            return random.choice(floor_tiles)
        return None
    
    def get_random_room_tile(self):
        """获取随机房间内的地板位置"""
        if not self.rooms:
            return self.get_random_floor_tile()
        
        room = random.choice(self.rooms)
        x = random.randint(room.x + 1, room.x + room.w - 2)
        y = random.randint(room.y + 1, room.y + room.h - 2)
        
        if self.is_walkable(x, y):
            return (x, y)
        return self.get_random_floor_tile()
    
    def get_start_position(self):
        """获取起始位置（第一个房间的中心）"""
        if self.rooms:
            return (self.rooms[0].center_x, self.rooms[0].center_y)
        return self.get_random_floor_tile()
    
    def get_stairs_down_position(self):
        """获取向下楼梯的位置"""
        return self.stairs_down
    
    def get_stairs_up_position(self):
        """获取向上楼梯的位置"""
        return self.stairs_up