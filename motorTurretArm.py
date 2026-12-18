#region VEXcode Generated Robot Configuration


from vex import *
import urandom








# Brain should be defined by default
brain=Brain()








# Robot configuration code
servo_a = Servo(brain.three_wire_port.b)
controller_1 = Controller(PRIMARY)
motor_1 = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
motor_turret = Motor(Ports.PORT19, GearSetting.RATIO_18_1, False)
















# while True:
#     if controller_1.buttonA==True:
#         motor_1.spin(FORWARD)








#     servo_a.set_position(controller_1.axis1.position(),DEGREES)








def on_button_a_pressed():
 motor_1.spin(FORWARD)




def on_button_y_pressed():
 motor_1.spin(REVERSE)


def on_up_arrow():
   motor_1.stop()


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








#ClawOpen+Close
controller_1.buttonL1.pressed(servo_open)
controller_1.buttonR1.pressed(servo_close)
#UpandDownCodesound_
controller_1.buttonA.pressed(on_button_a_pressed)
controller_1.buttonY.pressed(on_button_y_pressed)
controller_1.buttonUp.pressed(on_up_arrow)
#turretsystem
while True:
   spin_turret()
