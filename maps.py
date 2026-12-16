#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   set_objets.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/02 20:08:08 by adrian              #+#    #+#            #
#   Updated: 2026/12/11 21:34:36 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from hub import Park
    from street import Street
class Map:
    def __init__(self, parks, streets, start_hub, end_hub):
        self.parks: list[Park] = parks
        self.streets: list[Street] = streets
        self.start_hub: Park = start_hub
        self.end_hub: Park = end_hub
    
    @staticmethod
    def set_map(lst_parks: list[Park], lst_streets: list[Street], parks_dict: dict[str, Park]) -> "Map":
        start_hub: Park = None
        end_hub: Park = None
        for park in lst_parks:
            if park.start:
                start_hub = park
            elif park.end:
                end_hub = park
        return Map(lst_parks, lst_streets, start_hub, end_hub)


    


            
            
            
