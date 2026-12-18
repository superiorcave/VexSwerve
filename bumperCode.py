#region VEXcode Generated Robot Configuration
from vex import *
import urandom


# Brain should be defined by default
brain=Brain()


# Robot configuration code
bumper_h = Bumper(brain.three_wire_port.h)
controller_1 = Controller(PRIMARY)






# wait for rotation sensor to fully initialize
wait(30, MSEC)




# Make random actually random
def initializeRandomSeed():
   wait(100, MSEC)
   random = brain.battery.voltage(MV) + brain.battery.current(CurrentUnits.AMP) * 100 + brain.timer.system_high_res()
   urandom.seed(int(random))
    
# Set random seed
initializeRandomSeed()




def play_vexcode_sound(sound_name):
   # Helper to make playing sounds from the V5 in VEXcode easier and
   # keeps the code cleaner by making it clear what is happening.
   print("VEXPlaySound:" + sound_name)
   wait(5, MSEC)


# add a small delay to make sure we don't print in the middle of the REPL header
wait(200, MSEC)
# clear the console to make sure we don't have the REPL in the console
print("\033[2J")


#endregion VEXcode Generated Robot Configuration


myVariable = 0


def when_started1():
   global myVariable
   pass


when_started1()


isPressed = False


while True:
   if bumper_h.pressing():
       isPressed = True


   #motor_11.spin_to_position(4,TURNS,wait=False)


  
   if isPressed:
       motor_11.set_velocity(50,PERCENT)
       motor_12.set_velocity(50,PERCENT)
       motor_13.set_velocity(50,PERCENT)
       motor_14.set_velocity(50,PERCENT)
       motor_11.spin_to_position(4,TURNS,wait=False)
       motor_12.spin_to_position(4, TURNS,wait=False)
       motor_13.spin_to_position(4,TURNS,wait=False)
       motor_14.spin_to_position(4,TURNS,wait=False)
   else:
       motor_11.stop()
       motor_12.stop()
       motor_13.stop()
       motor_14.stop()
