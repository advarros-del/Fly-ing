#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   hub.py                                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/04 12:29:36 by adrian              #+#    #+#            #
#   Updated: 2026/12/08 13:07:36 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

class Park:
    def __init__(self,
        name: str,
        coord_x: int,
        coord_y: int,
        capacity: int = 1,
        color: str = "none",
        zone: str = 'normal',
        )-> None:
        self.start: bool = False
        self.end: bool = False
        self.name: str = name
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.capacity = capacity
        self.zone = zone
        self.color = color
        self.connections: list[Street] = []
        self.occupancy: int = 0
        self.reserved: dict[int, list[Drone]] = {}
        
        COLOURS = {
        "green": "\033[92m",
        "blue": "\033[94m",
        "red": "\033[91m",
        "orange": "\033[38;5;208m",
        "yellow": "\033[93m",
        "cyan": "\033[96m",
        "purple": "\033[38;5;93m",
        "brown": "\033[38;5;94m",
        "gold": "\033[38;5;220m",
        "lime": "\033[38;5;46m",
        "magenta": "\033[95m",
        "reset": "\033[0m",
        "crimson": "\033[38;2;220;20;60m",
        "darkred": "\033[38;2;139;0;0m",
        "violet": "\033[38;2;143;0;255m",
    }
    
    def reserve_park(self, drone: Drone, turn: int) -> bool:
        if turn not in self.reserved:
            self.reserved[turn] = []
        if len(self.reserved[turn]) < self.capacity:
            self.reserved[turn].append(drone)
            return True
        else:
            return False
    
    def look_reserved(self, turn: int) -> bool:
        if turn in self.reserved:
            return len(self.reserved[turn]) >= self.capacity
        return False
    
    def is_there_capacity(self, turn: int, drone: Drone) -> int:
        reserved_this_turn = self.reserved.get(turn, [])
        reserved_by_others = 0
        for reserved_drone in reserved_this_turn:
            if reserved_drone != drone:
                reserved_by_others += 1
        free_capacity = self.capacity - reserved_by_others
        return free_capacity