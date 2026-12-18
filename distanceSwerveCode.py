#region VEXcode Generated Robot Configuration
from vex import *
import urandom




# Brain should be defined by default
brain=Brain()




# Robot configuration code
controller_1 = Controller(PRIMARY)
motor_1 = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
motor_2 = Motor(Ports.PORT2, GearSetting.RATIO_18_1, False)
motor_3 = Motor(Ports.PORT3, GearSetting.RATIO_18_1, False)
motor_4 = Motor(Ports.PORT4, GearSetting.RATIO_18_1, False)
motor_11 = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)
motor_12 = Motor(Ports.PORT12, GearSetting.RATIO_18_1, False)
motor_13 = Motor(Ports.PORT13, GearSetting.RATIO_18_1, False)
motor_14 = Motor(Ports.PORT14, GearSetting.RATIO_18_1, False)


distance_9 = Distance(Ports.PORT7)




# wait for rotation sensor to fully initialize
wait(30, MSEC)




#endregion VEXcode Generated Robot Configuration




# ------------------------------------------
#
#   Project:      VEXcode Project
#   Author:       VEX
#   Created:
#   Description:  VEXcode V5 Python Project
#
# ------------------------------------------




# Library imports






# Begin project code
def get_angle():
  x = controller_1.axis3.position()
  y = controller_1.axis4.position()




  angle_rad = math.atan2(y, x)
  angle_deg = math.degrees(angle_rad)
 
  if angle_deg < 0:
      angle_deg += 360
  if angle_deg > 180:
      angle_deg = angle_deg - 180




  return angle_deg




def set_angle():
  motor_1.set_velocity(75, PERCENT)
  motor_2.set_velocity(75, PERCENT)
  motor_3.set_velocity(75, PERCENT)
  motor_4.set_velocity(75, PERCENT)




  motor_1.spin_to_position((20/3)*get_angle(), DEGREES, wait=False)
  motor_2.spin_to_position((20/3)*get_angle(), DEGREES, wait=False)
  motor_3.spin_to_position((20/3)*get_angle(), DEGREES, wait=False)
  motor_4.spin_to_position((20/3)*get_angle(), DEGREES, wait=False)


def distance_check():
  dto=distance_9.object_distance(INCHES)
  controller_1.screen.print(dto)
  controller_1.screen.next_row()
 
  if dto<10:
       motor_11.set_velocity(0,PERCENT)
       motor_12.set_velocity(0,PERCENT)
       motor_13.set_velocity(0,PERCENT)
       motor_14.set_velocity(0,PERCENT)
  else:
       motor_11.set_velocity(75,PERCENT)
       motor_12.set_velocity(75,PERCENT)
       motor_13.set_velocity(75,PERCENT)
       motor_14.set_velocity(75,PERCENT)


    
def set_drive():
  motor_11.set_velocity(75, PERCENT)
  motor_12.set_velocity(75, PERCENT)
  motor_13.set_velocity(75, PERCENT)
  motor_14.set_velocity(75, PERCENT)




  if controller_1.buttonX.pressing():
      motor_11.spin(FORWARD)
      motor_12.spin(REVERSE)
      motor_13.spin(REVERSE)
      motor_14.spin(FORWARD)
  elif controller_1.buttonB.pressing():
      motor_11.spin(REVERSE)
      motor_12.spin(FORWARD)
      motor_13.spin(FORWARD)
      motor_14.spin(REVERSE)
  else:
      motor_11.stop()
      motor_12.stop()
      motor_13.stop()
      motor_14.stop()




while True:
  set_angle()
  set_drive()
  distance_check()
