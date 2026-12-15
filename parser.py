#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   parser.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/29 20:18:35 by adrian              #+#    #+#            #
#   Updated: 2026/12/15 00:46:10 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys, hub

class Parser:
    def __init__(self,
        thing:str,
        name:str,
        line:int,
        coord_x :int,
        coord_y:int,
        metadata:list[tuple[str, str | int]], 
        nb_drones:int = 0
    ):
        self.thing = thing
        self.line = line
        self.name = name
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.metadata = metadata
        self.ndrones = nb_drones
        
    COLOURS: dict[str, str] = {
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
        "white": "\033[38;2;255;255;255m",
        }

    
    @staticmethod
    def format_line(line: str) -> str:
        stripped: str = line.strip()
        try:
            if line.strip() == '':
                raise ValueError("Invalid input: line cannot be empty")
            if line[0] is ' ':
                        raise ValueError("Invalid input: line cannot start with a space")
            prev_sapce: bool = False
            flag: bool = False
            for char in line:
                if char == ' ':
                    if prev_sapce:
                        flag = True
                        break
                    prev_sapce = True
                else:
                    prev_sapce = False
            if flag == True:
                raise ValueError("Invalid input: line cannot have multiple spaces between words")
        except ValueError as e:
            print(e)
            sys.exit(1)
        return line
            
    @classmethod
    def parse_obj(cls, line: str, i: int) -> "Parser":
        before, bracket, after = line.partition('[')
        the_list: list[str] = before.split(' ')
        if bracket:
            the_list.append('[' + after)
            for thing in the_list:
                if thing == '':
                    the_list.remove(thing)
        try:
            if len(the_list) > 5:
                raise ValueError(f"Invalid input: line {i} has too many arguments")
            if the_list[0] == 'nb_drones:':
                if len(the_list) != 2:
                    raise ValueError(f"Invalid input: line {i} has too many arguments for nb_drones")
                name:str = the_list[0]
                ndrones:int = int(the_list[1])
                return Parser(name, '', i, 0, 0, [], ndrones)
            elif the_list[0] == 'connection:':
                if len(the_list) > 3:
                    raise ValueError(f"Invalid input: line {i} has too many arguments for connection")
                if len(the_list) == 3:
                    metadata: list[tuple[str, str | int]] = cls.parse_metadata(the_list[2])
                else:
                    metadata: list[tuple[str, str | int]] = []            
                if metadata is None:
                    raise ValueError(f"Invalid input: line {i} has invalid metadata format")
                return Parser(the_list[0], the_list[1], i, 0, 0, metadata, 0)
            else:
                thing: str = the_list[0]
                name: str = the_list[1]
                coord_x: int = int(the_list[2])
                coord_y: int = int(the_list[3])
                if len(the_list) == 5:
                    metadata: list[tuple[str, str | int]] = cls.parse_metadata(the_list[4])
                else:
                    metadata: list[tuple[str, str | int]] = []
                if metadata is None:
                    raise ValueError(f"Invalid input: line {i} has invalid metadata format")
                return Parser(thing,name, i, coord_x, coord_y, metadata, 0)
        except ValueError as e:
            print(e)
            sys.exit(1)

    @classmethod
    def circuit_map(cls, input_file: list[str]) -> list["Parser"]:
        circuit: list[Parser] = []
        i: int = 0
        for line in input_file:
            circuit.append(cls.parse_obj(line, i))
            i += 1
        return circuit

    @classmethod
    def check_circuit(cls, circuit: list["Parser"]) -> None:
        try:
            for obj in circuit:
                if obj.line == 0 and obj.ndrones == 0:
                    raise ValueError("Invalid input: line 0 must have drones")
                if obj.line != 0 and obj.ndrones != 0:
                    raise ValueError("Invalid input: line not 0 cannot have drones")
                if obj.thing not in ["nb_drones:", "start_hub:", "end_hub:", "connection:", "hub:"]:
                    raise ValueError(f"Invalid input: unknown object name {obj.name} in line {obj.line}")
                if not obj.thing.endswith(":"):
                    raise ValueError(f"Invalid input: the line {obj.line} has to end with"
                    " ':' don't have the right format")
                if int(obj.coord_x) < 0 or int(obj.coord_y) < 0:
                    raise ValueError(f"Invalid input: the line {obj.line} has negative coordinates")
        except ValueError as e:
            print(e)
            sys.exit(1)
        cls.check_unique_name(circuit)
        cls.check_unique_coordinates(circuit)
        cls.check_unique_start_end(circuit)

    @classmethod
    def parse_metadata(cls, metadata: str) -> list[tuple[str, str | int]] | None:
        metadata_list: list[tuple[str, str | int]] = []
        aux_list: list[str] = []
        try:
            if not metadata.startswith("[") or not metadata.endswith("]"):
                raise ValueError(f"Invalid input: metadata '{metadata}' is not in the format [key=value ...]")
            metadata = metadata[1:-1].strip()
            if metadata == "":
                return None
            aux_list: list[str] = metadata.split(' ')
            for metadata_str in aux_list:
                if '=' not in metadata_str:
                    raise ValueError(f"Invalid input: metadata '{metadata_str}' is not in the format key=value")
                key, value = metadata_str.split('=')
                if key == 'max_drones':
                        value = int(value)
                if key == 'max_link_capacity':
                    value = int(value)
                if key not in ['zone', 'color', 'max_drones', 'max_link_capacity']:
                    raise ValueError(f"Invalid input: unknown metadata '{key}'")
                if (key == 'max_drones' or key == 'max_link_capacity') and value <= 0:
                    raise ValueError(f"Invalid input: metadata '{key}' cannot have negative value")
                if key == 'zone' and value not in ['normal', 'restricted', 'priority', 'blocked']:
                    raise ValueError(f"Invalid input: metadata '{key}' has invalid value '{value}'")
                if key == 'color' and value not in cls.COLOURS:
                    value = "white"
                metadata_list.append((key, value))
            return metadata_list
        except ValueError as e:
            print(e)
            sys.exit(1)

    @staticmethod
    def Check_unique_name(checker_map: list["Parser"]):
        names: set[str] = set()
        for obj in checker_map:
            if obj.name in names:
                raise ValueError(f"Invalid input: duplicate name '{obj.name}' found")
            names.add(obj.name)

    @staticmethod
    def Check_unique_coordinates(checker_map: list["Parser"]):
        coordinates: set[tuple[int, int]] = set()
        for obj in checker_map:
            coord = (obj.coord_x, obj.coord_y)
            if coord in coordinates:
                raise ValueError(f"Invalid input: duplicate coordinates {coord} found")
            coordinates.add(coord)

    @staticmethod
    def Check_unique_start_end(checker_map: list["Parser"]):
        start_count = 0
        end_count = 0
        for obj in checker_map:
            if obj.thing == 'start_hub':
                start_count += 1
            elif obj.thing == 'end_hub':
                end_count += 1
        if start_count != 1:
            raise ValueError(f"Invalid input: there must be exactly one start point, found {start_count}")
        if end_count != 1:
            raise ValueError(f"Invalid input: there must be exactly one end point, found {end_count}")

    def every_rute_has_start_and_end(lst_parks):
        start_hub: hub.Park = None
        end_hub: hub.Park = None
        for park in lst_parks:
            if park.start:
                start_hub = park
            elif park.end:
                end_hub = park
        if not start_hub or not end_hub:
            print("Invalid input: there must be exactly one start and one end hub")
            sys.exit(1)
            
        