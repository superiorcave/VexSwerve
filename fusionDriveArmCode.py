#region VEXcode Generated Robot Configuration
from token import PERCENT

from vex import *
import urandom




# Brain should be defined by default
brain = Brain()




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




  motor_1.spin_to_position((20/3) * get_angle(), DEGREES, wait=False)
  motor_2.spin_to_position((20/3) * get_angle(), DEGREES, wait=False)
  motor_3.spin_to_position((20/3) * get_angle(), DEGREES, wait=False)
  motor_4.spin_to_position((20/3) * get_angle(), DEGREES, wait=False)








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




#region VEXcode Generated Robot Configuration






















# Brain should be defined by default
brain=Brain()
















# Robot configuration code
servo_a = Servo(brain.three_wire_port.b)
controller_2 = Controller(PRIMARY)
motor_69= Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
motor_turret = Motor(Ports.PORT19, GearSetting.RATIO_18_1, False)
motor_pitch = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)






























# while True:
#     if controller_1.buttonA==True:
#         motor_1.spin(FORWARD)
















#     servo_a.set_position(controller_1.axis1.position(),DEGREES)
















def on_button_a_pressed():
    motor_69.spin(FORWARD)








def on_button_y_pressed():
    motor_69.spin(REVERSE)




def on_up_arrow():
  motor_69.stop()




def servo_open():
    servo_a.set_position(1000,DEGREES)
def servo_close():
    servo_a.set_position(-100,DEGREES)








def get_angle_right():
  x = controller_2.axis2.position()
  y = controller_2.axis1.position()
















  angle_rad = math.atan2(y, x)
  angle_deg = math.degrees(angle_rad)
  if angle_deg < 0:
    angle_deg += 360
  if angle_deg > 180:
    angle_deg = angle_deg - 180
















  return angle_deg




def spin_turret():
    motor_turret.set_velocity(10, PERCENT)
    motor_turret.spin_to_position((10/3) * get_angle_right(), DEGREES, wait = False)




def pitch():
   motor_pitch.set_velocity(10,PERCENT)
   if controller_2.buttonUp.pressing():
       motor_pitch.spin(FORWARD)
   elif controller_2.buttonDown.pressing():
       motor_pitch.spin(REVERSE)
   else:
       motor_pitch.stop()










#ClawOpen+Close
controller_2.buttonR1.pressed(servo_open)
controller_2.buttonL1.pressed(servo_close)
#UpandDownCodesound
controller_2.buttonRight.pressed(on_button_a_pressed)
controller_2.buttonLeft.pressed(on_button_y_pressed)
controller_2.buttonA.pressed(on_up_arrow)
#turret system




while True:
  set_angle()
  set_drive()
  spin_turret()
