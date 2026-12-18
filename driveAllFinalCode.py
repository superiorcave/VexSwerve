import urandom
from vex import *
# Brain should be defined by default
brain=Brain()
global arm_down
# Robot configuration code
servo_a = Servo(brain.three_wire_port.b)
controller_1 = Controller(PRIMARY)
motor_2_pitch = Motor(Ports.PORT15, GearSetting.RATIO_18_1, False)
motor_turret = Motor(Ports.PORT19, GearSetting.RATIO_18_1, False)
motor_pitch = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
arm_down = False


def down():
  motor_2_pitch.spin_to_position((0) * 0,DEGREES)
  motor_pitch.spin_to_position((0) * 150 - 50,DEGREES)
  arm_down = True
def up():
  motor_2_pitch.spin_to_position((5) * -100,DEGREES)
  motor_pitch.spin_to_position((5) * -100,DEGREES)
  arm_down = False
def servo_open():
   servo_a.set_position(1000,DEGREES)
def servo_close():
   servo_a.set_position(-100,DEGREES)




def get_angle_right():
 x = controller_1.axis2.position()
 y = controller_1.axis1.position()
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


while True:
  #claw
  controller_1.buttonR2.pressed(servo_open)
  controller_1.buttonL2.pressed(servo_close)
  #arm
  controller_1.buttonUp.pressed(down)
  controller_1.buttonDown.pressed(up)
  #turret
  if arm_down == False:
      spin_turret()
