#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   pathfinding.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/29 19:36:30 by adrian              #+#    #+#            #
#   Updated: 2026/12/08 13:54:07 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Pathfinding:
    def __init__(self, parks: list[Park], streets: list[Street],):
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
    

    def Dijkstra_thing(
        self, turn: int, start_hub: Park, end_hub: Park, drone: Drone) -> Optional[list[tuple[str, int]]]:
        """Dijkstra search the path given the space available during the turn.
        Returns a list of tuples: (hub_name, turn_to_land)
        """
        queue = [(0, start_hub, turn)]
        initial_state: tuple[Park, int] = (start_hub, turn)
        parent: dict[tuple[Park, int], tuple[Park, int] | None] = {initial_state: None}
        priority_counter: dict[tuple[Park, int], int] = {initial_state: 0}
        arrival_turn_at_node = {start_hub: turn}
        cost_to_node: dict[tuple[Park, int], int] = {initial_state: 0}
        while queue:
            queue.sort(key=lambda x: x[0])
            current_cost, current, current_turn = queue.pop(0)
            current_state: tuple[Park, int] = (current, current_turn)
            if current == end_hub:
                path = []
                node: Optional[str] = end_hub
                while node is not None:
                    path.append((node, arrival_turn_at_node[node]))
                    node = parent[node]
                return path[::-1]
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
                if neighbour.zone == "priority":
                    priority_counter[
                        (neighbour, next_turn)] = priority_counter.get((current, current_turn), 0) + 1
                new_cost = current_cost + movement_weight
                if (neighbour not in cost_to_node or
                        new_cost < cost_to_node[neighbour]):
                    cost_to_node[neighbour] = new_cost
                    arrival_turn_at_node[neighbour] = next_turn
                    parent[neighbour] = current
                    queue.append((new_cost, neighbour, next_turn))
        return None

    def reconstruct_path(last_park: dict[Park, Park], end: Park, start: Park) -> list[Park]:
        path: list[Park] = []
        current_park: Park = end
        while current_park != start:
            path.append(current_park)
            current_park = last_park[current_park] 
        path.append(start)
        return path[::-1]