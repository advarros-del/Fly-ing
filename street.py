#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   street.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/02 18:47:01 by adrian              #+#    #+#            #
#   Updated: 2026/12/14 19:40:57 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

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
                raise ValueError(
                    f"Current park '{current_park.name}' is not part of the street connecting '{street.park_a.name}' and '{street.park_b.name}'")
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

    
    @classmethod
    def set_streets(cls, checker_map: list[Parser], parks_dict: dict[str, Park]) -> list[Street]:
        lst_streets: list[Street] = []
        aux_street: Street = None
        park_a: Park = None
        park_b: Park = None
        for i in range(len(checker_map)):
            if checker_map[i].thing == 'connection:':
                conexion: tuple[str, str] = checker_map[i].name.split('-')
                if conexion[0] not in parks_dict or conexion[1] not in parks_dict:
                    raise ValueError(f"Invalid input: connection references unknown park(s)"
                                    f" '{conexion[0]}' or '{conexion[1]}'")
                park_a = parks_dict[conexion[0]]
                park_b = parks_dict[conexion[1]]
                aux_street = cls(park_a, park_b)
                if len(checker_map[i].metadata) >= 1:
                    for metadatas in checker_map[i].metadata:
                        if metadatas[0] != 'max_link_capacity':
                            raise ValueError(f"Invalid input: unknown metadata for connection")
                        if metadatas[0] == 'max_link_capacity':
                            aux_street.capacity = metadatas[1]
                        else:
                            raise ValueError(
                                f"Invalid input: unknown metadata '{metadatas[0]}' for connection")
                park_a.connections.append(aux_street)
                park_b.connections.append(aux_street)
                lst_streets.append(aux_street)
        return lst_streets