from vex import *
import urandom


#region VEXcode Generated Robot Configuration




# Brain should be defined by default
brain=Brain()






# Robot configuration code
servo_a = Servo(brain.three_wire_port.b)
controller_2 = Controller(PRIMARY)
motor_69= Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
motor_turret = Motor(Ports.PORT19, GearSetting.RATIO_18_1, False)
motor_pitch = Motor(Ports.PORT15, GearSetting.RATIO_18_1, False)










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
  motor_69.set_velocity(20,PERCENT)
  motor_pitch.set_velocity(20,PERCENT)
  if controller_2.buttonR1.pressing():
      motor_pitch.spin(REVERSE)
      motor_69.spin(FORWARD)
      servo_open()
  elif controller_2.buttonL1.pressing():
      motor_pitch.spin(FORWARD)
      motor_69.spin(REVERSE)
      servo_close()
  
  else:
      motor_pitch.stop()
      motor_69.stop()
 




#ClawOpen+Close


#UpandDownCodesound


#turret system








while True:
 spin_turret()
 pitch()
