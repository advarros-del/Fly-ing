#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   objets.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: adrian <adrian@student.42.fr>                +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/29 19:42:53 by adrian              #+#    #+#            #
#   Updated: 2026/12/11 23:06:20 by adrian             ###   ########.fr      #
#                                                                             #
# ########################################################################### #
from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from hub import Park
    from street import Street

class Drone:
    def __init__(self, id):
        self.id = id
        self.position: Park | Street = None
        self.next_park: Park = None
        self.finished: bool = False
        self.moved: bool = False
        self.waiting: bool = False
        self.path: list[tuple[Park, int]] | None = None
        self.completed: bool = False


