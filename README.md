# VexSwerve

A custom VEX V5 swerve drive robot featuring multi-axis holonomic mobility and a center-mounted articulated arm and claw. This repository contains the control software, kinematics, and driver-control logic used to operate the drivetrain and manipulator.

<img width="3024" height="4032" alt="IMG_3603" src="https://github.com/user-attachments/assets/e9de5681-9e11-448a-8af2-4b473ef52574" />

## Project Context

This swerve drivetrain was built in 10th grade by students at Emerald High School: Prasham Yadothare, Eshaan Savanur, Vihan Pillay, Yashmit Sunkara, and Riddhish Saravanan. It came before our FTC swerve drivetrain.

It was a fully independent project. We designed, built, and programmed it in our own time outside of class, and we did not follow class guidelines when making it. We documented our progress as we went and submitted that documentation for our POE class, but the project itself was done independently of the class.

The robot was programmed at school, and GitHub is blocked on the school Wi-Fi, so we could not commit from the school computers. Instead, we passed the code between machines through a shared Google Drive folder and uploaded it to this repository from there. That is why this repository does not show the day-to-day development history of the code.


## Overview

Unlike standard tank or X-drive VEX drivetrains, a swerve drive independently controls both the wheel speed and steering angle of each pod. This allows the robot to translate in any direction while simultaneously rotating, providing full holonomic maneuverability with high traction.

### Hardware Architecture
* **Drivetrain:** Custom VEX V5 swerve modules with dual V5 Smart Motors per pod driving the wheel and steering ring, paired with high-traction wheels.
* **Manipulator:** Center-mounted lifting arm with a high-torque gear reduction driven by a V5 Smart Motor, topped with a motorized VEX claw for object manipulation.
* **Electronics & Sensing:** VEX V5 Robot Brain, V5 Smart Motors, and 3-wire sensors for positional feedback and homing.

<img width="4032" height="3024" alt="IMG_3699" src="https://github.com/user-attachments/assets/c79d9b2d-6c20-4e9b-be8d-ae7733f3b2e7" />


## Software Features

* **Swerve Kinematics:** Converts joystick translation ($v_x, v_y$) and rotation ($\omega$) inputs into individual module target angles and wheel velocities.
* **Field-Centric / Robot-Centric Drive:** *[Specify whether you use an Inertial Sensor for field-centric control or standard robot-centric control.]*
* **Module Steering Optimization:** *[Optional: Mention if you implemented shortest-path azimuth wrapping or wheel reversal to minimize turn time.]*
* **Manipulator Control:** Coordinated arm elevation and claw actuation mapped to the VEX V5 Controller.

## Getting Started

### Prerequisites
* **[PROS / VEXcode Pro V5 / VEXcode V5]** *(replace with your environment)*
* VEX V5 Brain running the latest VEXos firmware
* USB cable for uploading code to the V5 Brain or Controller

### Building & Uploading
1. Clone the repository:
   ```bash
   git clone [https://github.com/superiorcave/VexSwerve.git](https://github.com/superiorcave/VexSwerve.git)
   cd VexSwerve
