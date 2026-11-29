#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   pathfinding.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/29 19:36:30 by adrian              #+#    #+#            #
#   Updated: 2026/11/29 22:21:31 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Pathfinding:
    def __init__(self, parks: list[Park], streets: list[Street]):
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
    


    def dikstra_find_path(start: Park, end: Park) -> list[Park] | None:
        best: dict[Park, int] = {start: 0}
        last_park: dict[Park, Park] = {} 
        heap: list[tuple[int, Park]] = [(0, start)]

        while heap:
            current_cost, current_park = heapq.heappop(heap)
            if current_park > best[current_park]:
                continue
            if current_park == end:
                return reconstruct_path(last_park, end, start)
            for conection in current_park.connections:
                neighbor: Park = conection.get_other_park(current_park)
                zone = neighbor.zone
                if zone == "blocked":
                    continue
                new_cost = current_cost + self.priorities(zone)
                if neighbor not in best or new_cost < best[neighbor]:
                    best[neighbor] = new_cost
                    last_park[neighbor] = current_park
                    heapq.heappush(heap, (new_cost, neighbor))
        return None

    def reconstruct_path(last_park: dict[Park, Park], end: Park, start: Park) -> list[Park]:
        path: list[Park] = []
        current_park: Park = end
        while current_park != start:
            path.append(current_park)
            current_park = last_park[current_park] 
        path.append(start)
        return path[::-1]