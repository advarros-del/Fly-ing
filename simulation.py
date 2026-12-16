#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   simulation.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/06 12:04:51 by adrian              #+#    #+#            #
#   Updated: 2026/12/14 19:16:46 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from objets import Drone
from hub import Park
from street import Street
from maps import Map 
class Simulation:
    def __init__(self,
    drones: list[Drone], 
    parks: list[Park], 
    streets: list[Street],
    game_map: Map):
        self.turns: int = 0
        self.drones: list[Drone] = drones
        self.drones_finished: list[Drone] = []
        self.drones_position: list[Drone] = []
        self.drones_crossing: list[Drone] = []
        self.movements: list[tuple[Drone, Park]] = []
        self.valid: bool = True
        self.turns_finished: int = 0
        self.parks = parks
        self.streets = streets
        self.game_map = game_map
    
    @staticmethod
    def priorities(zone: str) -> int:
        if zone == "priority":
            return 1
        elif zone == "normal":
            return 1
        elif zone == "restricted":
            return 2
    
    def dijkstra_thing(
        self, turn: int, start_hub: Park, end_hub: Park, drone: Drone) -> list[tuple[Park, int]] | None:
        queue = [(0, start_hub, turn)]
        initial_state: tuple[Park, int] = (start_hub, turn)
        parent: dict[tuple[Park, int], tuple[Park, int] | None] = {initial_state: None}
        priority_counter: dict[tuple[Park, int], int] = {initial_state: 0}
        cost_to_node: dict[tuple[Park, int], int] = {initial_state: 0}
        while queue:
            queue.sort(
                key=lambda x: (x[0], -priority_counter[(x[1], x[2])]))
            current_cost, current, current_turn = queue.pop(0)
            current_state: tuple[Park, int] = (current, current_turn)
            if current == end_hub:
                path: list[tuple[Park, int]] = []
                state: tuple[Park, int] | None = current_state
                while state is not None:
                    path.append(state)
                    state = parent[state]
                return path[::-1]
            if (current_turn - turn) < 1000:
                wait_turn = current_turn + 1
                wait_state = (current, wait_turn)
                if current.is_there_capacity(wait_turn, drone) > 0:
                    if (
                        wait_state not in cost_to_node
                        or current_cost + 1 < cost_to_node[wait_state]
                        or current_cost + 1 == cost_to_node[wait_state]
                        and priority_counter[current_state] > priority_counter[wait_state] 
                    ):
                        cost_to_node[wait_state] = current_cost + 1
                        priority_counter[wait_state] = priority_counter[current_state]
                        parent[wait_state] = current_state
                        queue.append((current_cost + 1, current, current_turn + 1))
            for street in current.connections:
                neighbour: Park = street.get_other_park(current)
                if neighbour.zone == "blocked":
                    continue
                next_turn = current_turn + self.priorities(neighbour.zone)
                if any(
                    street.is_there_capacity(transit_turn, drone) <= 0
                    for transit_turn in range(current_turn, next_turn)
                ):
                    continue
                if neighbour not in (end_hub, start_hub):
                    if neighbour.is_there_capacity(next_turn, drone) <= 0:
                        continue
                next_state = (neighbour, next_turn)
                new_cost = next_turn - turn

                new_priority_count = priority_counter[current_state]
                if neighbour.zone == "priority":
                    new_priority_count += 1
                if (
                    next_state not in cost_to_node
                    or new_cost < cost_to_node[next_state]
                    or (
                        new_cost == cost_to_node[next_state]
                        and new_priority_count > priority_counter[next_state]
                    )
                ):
                    cost_to_node[next_state] = new_cost
                    priority_counter[next_state] = new_priority_count
                    parent[next_state] = current_state
                    queue.append((new_cost, neighbour, next_turn))
        return None
    
    @staticmethod
    def reservation_check(drone: Drone)-> None:
        for i in range(len(drone.path) - 1):
            current_park, current_turn = drone.path[i]
            next_park, next_turn = drone.path[i + 1]
            if current_park == next_park:
                current_park.reserve_park(drone, next_turn)
                continue
            for street in current_park.connections:
                if street.get_other_park(current_park) == next_park:
                    for transit_turn in range(current_turn, next_turn):
                        street.reserve_street(drone, transit_turn)
                    break
            if not (next_park.start or next_park.end):
                next_park.reserve_park(drone, next_turn)

    def run_simulation(self) -> None:
        for drone in self.drones:
            drone.path = self.dijkstra_thing(
                self.turns, self.game_map.start_hub, self.game_map.end_hub, drone)
            if drone.path is None:
                self.valid = False
                return
            drone.position = self.game_map.start_hub
            drone.next_park = drone.path[1][0]
            self.reservation_check(drone)
        while len(self.drones_finished) < len(self.drones):
            output: str = ""
            for index,drone in enumerate(self.drones):
                if drone in self.drones_finished:
                    continue
                elif isinstance(drone.position, Street):
                    drone.next_park.occupancy += 1
                    drone.position = drone.next_park
                    for park, turn in drone.path:
                        if turn == self.turns:
                            drone.next_park = park
                            break
                elif isinstance(drone.position, Park):
                    if drone.position == self.game_map.end_hub:
                        drone.finished = True
                        self.drones_finished.append(drone)
                        continue
                    if drone.next_park.zone == "restricted":
                        for street in drone.position.connections:
                            if street.get_other_park(drone.position) == drone.next_park:
                                    drone.position.occupancy -= 1
                                    drone.position = street
                                    break
                    else:
                        for street in drone.position.connections:
                            if street.get_other_park(drone.position) == drone.next_park:             
                                    drone.position.occupancy -= 1
                                    drone.position = drone.next_park
                                    drone.position.occupancy += 1
                                    for park, turn in drone.path:
                                        if turn == self.turns:
                                            drone.next_park = park
                                            break
                if output != "" and index != len(self.drones) - 1:
                    output += "  "
                output += f"D{drone.id}-{drone.position.name}"
            self.turns += 1
            print(output)
    