#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   fly-in.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/02 13:35:26 by adrian              #+#    #+#            #
#   Updated: 2026/12/14 19:43:06 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from parse_file import Parser
import simulation, hub, street, objets, maps
import sys

def main():
    i: int = 0
    the_list: list[str] = []
    try:
        if len(sys.argv) < 2:
            raise IndexError
        text = sys.argv[1] 
        if not sys.argv[1].endswith(".txt"):
            raise IndexError
    except IndexError:
        print("No .txt file found.")
        return
    with open (text, "r")as file:
        for line in file:
            line = Parser.format_line(line)
            if line == "":
                continue
            the_list.append(line)
            i += 1
    file.close()
    parsed_file: list[Parser] = Parser.circuit_map(the_list)
    Parser.check_circuit(parsed_file)
    lst_drones: list[objets.Drone] = []
    for i in range(parsed_file[0].ndrones):
        aux_drone: objets.Drone = objets.Drone(i)
        lst_drones.append(aux_drone)
    lst_streets: list[street.Street] = []
    for i in range(len(parsed_file)):
        if parsed_file[i].thing == 'connection':
            lst_streets.append(street.Street(parsed_file[i].name, parsed_file[i].line))
    lst_parks: list[hub.Park] = hub.Park.set_hubs(parsed_file)
    parks_dict: dict[str, hub.Park] = {}
    for park in lst_parks:
        parks_dict[park.name] = park
    lst_streets = street.Street.set_streets(parsed_file, parks_dict)
    the_map: map = maps.Map.set_map(lst_parks, lst_streets, parks_dict)
    the_simulation: simulation.Simulation = simulation.Simulation(lst_drones, lst_parks, lst_streets, the_map)
    the_simulation.run_simulation()
    
    


if __name__ == "__main__":
    main()
                