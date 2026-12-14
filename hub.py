#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   hub.py                                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/04 12:29:36 by adrian              #+#    #+#            #
#   Updated: 2026/12/14 19:34:02 by adrian             ###   ########.fr      #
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
    
    @classmethod
    def set_hubs(cls,checker_map: list[Parser]) -> list[Park]:
        lst_parks: list[Park] = []
        for i in range(len(checker_map)):
            aux_hub: Park = cls(name="", coord_x=0, coord_y=0)
            if checker_map[i].thing == 'start_hub:':
                aux_hub.start = True
                aux_hub.name = checker_map[i].name
                aux_hub.coord_x = checker_map[i].coord_x
                aux_hub.coord_y = checker_map[i].coord_y
            elif checker_map[i].thing == 'end_hub:':
                aux_hub.end = True
                aux_hub.name = checker_map[i].name
                aux_hub.coord_x = checker_map[i].coord_x
                aux_hub.coord_y = checker_map[i].coord_y
            elif checker_map[i].thing == 'hub:':
                    aux_hub.name = checker_map[i].name
                    aux_hub.coord_x = checker_map[i].coord_x
                    aux_hub.coord_y = checker_map[i].coord_y
            if checker_map[i].thing in [
                'start_hub:', 'end_hub:', 'hub:'] and checker_map[i].metadata:
                for the_tuple in checker_map[i].metadata:
                    if the_tuple[0] == 'zone':
                        aux_hub.zone = the_tuple[1]
                    elif the_tuple[0] == 'color':
                        aux_hub.color = the_tuple[1]
                    elif the_tuple[0] == 'max_drones' or the_tuple[0] == 'max_link_capacity':
                        if not aux_hub.start and not aux_hub.end:
                            aux_hub.capacity = the_tuple[1]
            if checker_map[i].thing in ['start_hub:', 'end_hub:', 'hub:']:
                lst_parks.append(aux_hub)
        return lst_parks