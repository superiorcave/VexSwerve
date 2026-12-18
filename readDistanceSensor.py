from vex import *
import urandom


# Brain should be defined by default
brain=Brain()


# Robot configuration code
distance_9 = Distance(Ports.PORT7)
controller_1 = Controller(PRIMARY)


while True:
   dto=distance_9.object_distance(INCHES)


   brain.screen.print(dto)
   brain.screen.next_row()
