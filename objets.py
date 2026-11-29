#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   objets.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/29 19:42:53 by adrian              #+#    #+#            #
#   Updated: 2026/11/29 22:13:39 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
class Drone:
    def __init__(self):
        self.id = id
        self.position: Park | Street = None
        self.rute: Rute = None
        self.next_park: Park = None
        self.finished: bool = False
        
class Street:
    def __init__(self, park_a: Park, park_b: Park, capacity: int = 1):
        self.park_a: Park = park_a
        self.park_b: Park = park_b
        self.capacity: int = capacity
    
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

class Map:
    def __init__(self, parks, streets, start_hub, end_hub):
        self.parks: list[Park] = parks
        self.streets: list[Street] = streets
        self.start_hub: Park = start_hub
        self.end_hub: Park = end_hub

class Rute:
    def __init__(self, id, min_steps, path):
        self.id = id
        self.min_steps = min_steps
        self.path = path

class Plan:
    def __init__(self, id, rutes, turns, drones):
        self.id: int = id
        self.rutes: list[Rute] = []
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
