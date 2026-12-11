#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   planner.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/06 12:04:51 by adrian              #+#    #+#            #
#   Updated: 2026/12/11 21:48:28 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Simulation:
    def __init__(self,
    turns: int, 
    drones: list[Drone], 
    parks: list[Park], 
    streets: list[Street]):
        self.turns: int = turns
        self.drones: list[Drone] = []
        self.drones_finished: list[Drone] = []
        self.drones_position: list[Drone] = []
        self.drones_crossing: list[Drone] = []
        self.movements: list[tuple[Drone, Park]] = []
        self.valid: bool = True
        self.turns_finished: int = 0
        self.parks = parks
        self.streets = streets
    
    @staticmethod
    def priorities(zone: str) -> int:
        if zone == "priority":
            return 1
        elif zone == "normal":
            return 1
        elif zone == "restricted":
            return 2
    @staticmethod
    def turn_finished(plan: Plan) -> bool:
        for drone in plan.drones:
            if drone.moved == False and drone.finished == False:
                return False
        return True
    
    def Dijkstra_thing(
        self, turn: int, start_hub: Park, end_hub: Park, drone: Drone) -> Optional[list[tuple[Park, int]]]:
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
                if street.is_there_capacity(current_turn, drone) <= 0:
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
    

    def sim_planv2(plan: Plan) -> None:
        turns: int = 0
        pathfinding = Pathfinding(plan.parks, plan.streets)
        while len(plan.drones_finished) < len(plan.drones):
            turns += 1
            while turn_finished == False: 
                for drone in plan.drones:
                    if drone in plan.drones_finished or drone.moved:
                        continue
                    if drone.position == Street:
                        drone.next_park.occupancy -= 1
                        drone.position = drone.next_park
                        printer(drone, turns, drone.position)
                    drone.next_park = pathfinding.dikstra_find_path(drone.position, plan.end_hub, drone)[1]
                    if drone.next_park is None:
                        plan.valid = False
                        return
                

        
    