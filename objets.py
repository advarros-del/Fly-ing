#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   objets.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/29 19:42:53 by adrian              #+#    #+#            #
#   Updated: 2026/12/08 11:45:39 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
class Drone:
    def __init__(self):
        self.id = id
        self.position: Park | Street = None
        self.next_park: Park = None
        self.finished: bool = False
        self.moved: bool = False
        self.waiting: bool = False
        
class Street:
    def __init__(self, park_a: Park, park_b: Park, capacity: int = 1):
        self.park_a: Park = park_a
        self.park_b: Park = park_b
        self.capacity: int = capacity
        self.reserved: dict[int, list[Drone]] = {}
        self.occupancy: int = 0

    def is_there_capacity(self, turn: int, drone: Drone) -> int:
        reserved_this_turn = self.reserved.get(turn, [])
        reserved_by_others = 0
        for reserved_drone in reserved_this_turn:
            if reserved_drone != drone:
                reserved_by_others += 1
        free_capacity = self.capacity - reserved_by_others
        return free_capacity
        

    def get_other_park(self, current_park: 'Park') -> 'Park':
        try:
            if self.park_a == current_park:
                return self.park_b
            elif self.park_b == current_park:
                return self.park_a
            else:
                raise ValueError(f"Current park '{current_park.name}' is not part of the street connecting '{street.park_a.name}' and '{street.park_b.name}'")
        except ValueError as e:
            print(e)
            sys.exit(1)
    
    def reserve_street(self, drone: Drone, turn: int) -> bool:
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
            


class Map:
    def __init__(self, parks, streets, start_hub, end_hub):
        self.parks: list[Park] = parks
        self.streets: list[Street] = streets
        self.start_hub: Park = start_hub
        self.end_hub: Park = end_hub

class Plan:
    def __init__(self, id, rutes, turns, drones):
        self.id: int = id
        self.turns: int = turns
        self.drones: list[Drone] = []
        self.drones_finished: list[Drone] = []
        self.drones_position: list[Drone] = []
        self.drones_crossing: list[Drone] = []
        self.movements: list[tuple[Drone, Park]] = []
        self.valid: bool = True
        self.turns_finished: int = 0

class Simulation:
    def __init__(self, name, planeers):
        self.name = name
        self.planeers = []
