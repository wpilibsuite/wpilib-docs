.. include:: <isonum.txt>

# Gyroscopes - Software

A gyroscope, or "gyro," is an angular rate sensor typically used in robotics to measure and/or stabilize robot headings.  WPILib natively provides support for the :term:`IMU` built-in to the Systemcore.

Gyros measure rate rather than position. Position is inferred by integrating (adding up) the rate signal to get the total change in angle.  Thus, gyro angle measurements are always relative to some arbitrary zero angle (determined by the angle of the gyro when either the robot was turned on or a zeroing method was called), and are also subject to accumulated errors (called "drift") that increase in magnitude the longer the gyro is used.  The amount of drift varies with the type of gyro.

There are getters for the current angular rate and heading and functions for zeroing the current heading and calibrating the gyro.

.. note:: It is crucial that the robot remain stationary while calibrating a gyro.

## OnboardIMU

Systemcore has an onboard :term:`IMU` that is used through the :code:`OnboardIMU` class.  The mounting orientation of the IMU is specified when the object is created.

The OnboardIMU constructor takes a Mount Orientation. Mount Systemcore in one of these positions:

.. image:: images/gyros-software/systemcore-mount-orientations.svg
  :alt: Three Systemcores. Flat lies parallel to the ground, with +X pointing toward the RSL connector end, +Y toward the USB port side and +Z up. Landscape stands on its long edge with the CAN connectors at the top, with +X pointing out of the face with the connectors, +Y toward the Ethernet port end and +Z up. Portrait stands on its short edge with the Ethernet port at the top, with +X pointing out of the face with the connectors, +Y toward the USB port side and +Z up.

- ``FLAT``: parallel to the ground
- ``LANDSCAPE``: standing up, with the long edge parallel to the ground
- ``PORTRAIT``: standing up, with the short edge parallel to the ground

The axes depend on the position. Roll is rotation around the X axis, pitch is around the Y axis and yaw is around the Z axis. Positive yaw is counterclockwise when seen from above. These directions are for Systemcore as drawn above, looking at the face with the connectors:

.. list-table::
   :header-rows: 1

   * -
     - ``FLAT``
     - ``LANDSCAPE``
     - ``PORTRAIT``
   * - **+X axis**
     - Toward the end with the Robot Signal Light (RSL) connector
     - Out of the face with the connectors
     - Out of the face with the connectors
   * - **+Y axis**
     - Toward the side with the USB ports
     - Toward the end with the Ethernet port
     - Toward the side with the USB ports
   * - **+Z axis**
     - Up, out of the face with the connectors
     - Up, toward the side with the CAN connectors
     - Up, toward the end with the Ethernet port
   * - **Positive roll**
     - The side with the USB ports is raised
     - The end with the Ethernet port is raised
     - The side with the USB ports is raised
   * - **Positive pitch**
     - The end with the Ethernet port is raised
     - The side with the CAN connectors tips toward you
     - The end with the Ethernet port tips toward you

.. note:: The IMU uses gravity to set its starting orientation. If Systemcore is mounted upside down compared to the drawing, roll or pitch starts at about 180 degrees. Yaw is still positive when turning counterclockwise. The raw X, Y and Z values always use the axes shown.

To line up these axes with the :doc:`WPILib coordinate system </docs/software/basic-programming/coordinate-system>`, mount Systemcore with the +X axis pointing toward the front of the robot.

The following examples create an :code:`OnboardIMU` object and read its current angles:

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/bce72ee270a4b12ab51e6e38ee6fe03abbad8580/wpilibjExamples/src/main/java/org/wpilib/snippets/onboardimu/Robot.java
      :language: java
      :lines: 18, 32-43

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/bce72ee270a4b12ab51e6e38ee6fe03abbad8580/wpilibcExamples/src/main/cpp/snippets/OnboardIMU/cpp/Robot.cpp
      :language: c++
      :lines: 45, 26-37

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/bce72ee270a4b12ab51e6e38ee6fe03abbad8580/robotpyExamples/snippets/OnboardIMU/robot.py
      :language: python
      :lines: 22-23, 34-45

## ADIS16448

.. note:: Systemcore does not support the ADIS16448 IMU.

## ADIS16470

.. note:: Systemcore does not support the ADIS16470 IMU.

## ADXRS450_Gyro

.. note:: Systemcore does not support the ADXRS450 gyro.

## AnalogGyro

.. note:: Systemcore does not support analog gyros.

## navX

See the [Studica documentation](https://learn.studica.com/docs/frc/intro) for using the navX.

## Pigeon 2

See the [CTR Electronics Phoenix 6 documentation](https://v6.docs.ctr-electronics.com/en/stable/index.html) for using the Pigeon 2.

## Boron Canandgyro

See the [Redux Robotics documentation](https://docs.reduxrobotics.com/canandgyro/) for using the Canandgyro.

## Using gyros in code

Gyros are extremely useful for both measuring and controlling robot heading.  Since matches are generally short, total gyro drift over the course of a match tends to be manageably small (on the order of a couple of degrees for a good-quality gyro).  Moreover, not all useful gyro applications require the absolute heading measurement to remain accurate over the course of the entire match.

### Displaying the robot heading on the dashboard

To view the robot heading on a dashboard, log the :code:`OnboardIMU` object with Telemetry and add a gyro widget for that value to your :doc:`dashboard </docs/software/dashboards/dashboard-intro>`.  This can be helpful for viewing the robot heading when sight lines to the robot are obscured.

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/bce72ee270a4b12ab51e6e38ee6fe03abbad8580/wpilibjExamples/src/main/java/org/wpilib/snippets/onboardimu/Robot.java
      :language: java
      :lines: 45-46

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/bce72ee270a4b12ab51e6e38ee6fe03abbad8580/wpilibcExamples/src/main/cpp/snippets/OnboardIMU/cpp/Robot.cpp
      :language: c++
      :lines: 39-40

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/bce72ee270a4b12ab51e6e38ee6fe03abbad8580/robotpyExamples/snippets/OnboardIMU/robot.py
      :language: python
      :lines: 47-48

The heading is logged in degrees and increases as the robot turns counterclockwise.  In Elastic, turn on :guilabel:`Counter Clockwise Positive` in the properties of the Gyro widget so that the compass turns the same way as the robot.

### Stabilizing heading while driving

A very common use for a gyro is to stabilize robot heading while driving, so that the robot drives straight.  This is especially important for holonomic drives such as mecanum and swerve, but is extremely useful for tank drives as well.

This is typically achieved by closing a PID controller on either the turn rate or the heading, and piping the output of the loop to one's turning control (for a tank drive, this would be a speed differential between the two sides of the drive).

.. warning:: Like with all control loops, users should be careful to ensure that the sensor direction and the turning direction are consistent.  If they are not, the loop will be unstable and the robot will turn wildly.

#### Example: Heading stabilization with the WPILib Gyro example

The WPILib Gyro example drives with a joystick while a proportional control loop holds the robot at a fixed heading.  The heading error from the :code:`OnboardIMU` is used as the arcade-drive turning command, so pushing the joystick forward makes the robot drive straight.  This example uses a heading setpoint of 0 degrees; if the robot does not start at that heading, set the setpoint to the starting heading or reset the IMU yaw before driving.

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/gyro/Robot.java
      :language: java
      :lines: 18-51

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/Gyro/cpp/Robot.cpp
      :language: c++
      :lines: 18-56

   .. remoteliteralinclude:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/examples/robot/Gyro/robot.py
      :language: python
      :lines: 8-11, 14-51

More-advanced implementations can use a more-complicated control loop.  When closing the loop on the heading for heading stabilization, PD loops are particularly effective.  When closing the loop on the turn rate instead, PI loops are particularly effective.

### Turning to a set heading

Another common and highly-useful application for a gyro is turning a robot to face a specified direction.  This can be a component of an autonomous driving routine, or can be used during teleoperated control to help align a robot with field elements.

Much like with heading stabilization, this is often accomplished with a PID loop - unlike with stabilization, however, the loop can only be closed on the heading.

As before, more-advanced implementations can use more-complicated control loops.

.. note:: Turn-to-angle loops can be tricky to tune correctly due to static friction in the drivetrain, especially if a simple P loop is used.  There are a number of ways to account for this; one of the most common/effective is to add a "minimum output" to the output of the control loop.  Another effective strategy is to cascade to well-tuned velocity controllers on each side of the drive.
