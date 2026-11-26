#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   set_objets.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/02 20:08:08 by adrian              #+#    #+#            #
#   Updated: 2026/11/27 00:26:40 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

def set_hubs(checker_map: list[Parser]) -> list[Park]:
    lst_parks: list[Park] = []
    for i in range(len(checker_map)):
        aux_hub: Park = Park(name="", coord_x=0, coord_y=0)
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
        if checker_map[i].thing in ['start_hub:', 'end_hub:', 'hub:'] and checker_map[i].metadata:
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

def set_streets(checker_map: list[Parser], parks_dict: dict[str, Park]) -> list[Street]:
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
            aux_street = Street(park_a, park_b)
            if len(checker_map[i].metadata) >= 1:
                for metadatas in checker_map[i].metadata:
                    if metadatas[0] != 'max_link_capacity':
                        raise ValueError(f"Invalid input: unknown metadata for connection")
                    if metadatas[0] == 'max_link_capacity':
                        aux_street.capacity = metadatas[1]
                    else:
                        raise ValueError(f"Invalid input: unknown metadata '{metadatas[0]}' for connection")
            park_a.connections.append(aux_street)
            park_b.connections.append(aux_street)
            lst_streets.append(aux_street)
    return lst_streets
    
def set_map(lst_parks: list[Park], lst_streets: list[Street], parks_dict: dict[str, Park]) -> Map:
    start_hub: Park = None
    end_hub: Park = None
    for park in lst_parks:
        if park.start:
            start_hub = park
        elif park.end:
            end_hub = park
    return Map(lst_parks, lst_streets, start_hub, end_hub)


            
            
            
