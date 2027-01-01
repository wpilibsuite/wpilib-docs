.. include:: <isonum.txt>

# Gyroscopes - Hardware

.. note:: This section covers gyro hardware.  For a software guide to gyros, see :external+wpilib:doc:`Gyroscopes - Software <docs/software/hardware-apis/sensors/gyros-software>`.

Gyroscopes (or "gyros", for short) are devices that measure rate-of-rotation.  These are particularly useful for stabilizing robot driving, or for measuring heading or tilt by integrating (adding-up) the rate measurements to get a measurement of total angular displacement.

Systemcore includes an :external+wpilib:doc:`onboard IMU <docs/software/hardware-apis/sensors/gyros-software>` (Inertial Measurement Unit) with a three-axis gyro and accelerometer, which does not need any external connections. It is a good starting point for measuring robot heading.

Mount Systemcore flat, or standing up on its long or short edge. Your code needs to know which way it is mounted. See :external+wpilib:doc:`Gyroscopes - Software <docs/software/hardware-apis/sensors/gyros-software>` for the mounting positions and the direction of each axis.

Several popular devices are also available as peripheral :ref:`IMUs <docs/hardware/sensors/accelerometers-hardware:IMUs (Inertial Measurement Units)>`, which combine 3-axis gyros, accelerometers, and other position sensors into one device. Some popular examples are:

- [CTR Electronics Pigeon IMUs](https://v6.docs.ctr-electronics.com/en/stable/index.html)
- [Studica navX](https://learn.studica.com/docs/frc/intro)
- [Redux Robotics Boron Canandgyro](https://docs.reduxrobotics.com/canandgyro/)

The most common type of Gyros used in *FIRST*\ |reg| are three-axis gyros, commonly included in IMUs.

Three-axis gyros measure rotation rate around all three spatial axes (typically labeled x, y, and z). The motion around these axes is called pitch, yaw, and roll.

.. image:: images/gyros-hardware/drive-yaw-pitch-roll.svg
  :alt: The 3 axis: yaw, pitch, and roll, and how they relate to robot movement.
  :width: 400

.. note:: The coordinate system shown above is often used for three axis gyros, as it is a convention in avionics. Note that other coordinate systems are used in mathematics and referenced throughout WPILib. Please refer to the :external+wpilib:doc:`Drive class axis diagram <docs/software/hardware-apis/motors/wpi-drive-classes>` for the axes referenced in software.

Peripheral three-axis gyros typically communicate over the :ref:`CAN Bus <docs/hardware/sensors/serial-buses:CAN Bus>` to send data.
