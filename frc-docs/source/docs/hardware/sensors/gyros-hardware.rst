.. include:: <isonum.txt>

# Gyroscopes - Hardware

.. note:: This section covers gyro hardware.  For a software guide to gyros, see :external+wpilib:doc:`Gyroscopes - Software <docs/software/hardware-apis/sensors/gyros-software>`.

Gyroscopes (or "gyros", for short) are devices that measure rate-of-rotation.  These are particularly useful for stabilizing robot driving, or for measuring heading or tilt by integrating (adding-up) the rate measurements to get a measurement of total angular displacement.

Systemcore includes an :external+wpilib:doc:`onboard IMU <docs/software/hardware-apis/sensors/gyros-software>` (Inertial Measurement Unit) with a three-axis gyro and accelerometer, which does not need any external connections. It is a good starting point for measuring robot heading.

Your code needs to know how Systemcore is mounted. Mount it in one of these positions:

.. image:: images/gyros-hardware/systemcore-mount-orientations.svg
  :alt: Three Systemcores. Flat lies parallel to the ground, with +X pointing toward the RSL connector end, +Y toward the USB port side and +Z up. Landscape stands on its long edge with the CAN connectors at the top, with +X pointing out of the face with the connectors, +Y toward the Ethernet port end and +Z up. Portrait stands on its short edge with the Ethernet port at the top, with +X pointing out of the face with the connectors, +Y toward the USB port side and +Z up.

- ``FLAT``: parallel to the ground
- ``LANDSCAPE``: standing up, with the long edge parallel to the ground
- ``PORTRAIT``: standing up, with the short edge parallel to the ground

The axes depend on the position. These directions are for Systemcore as drawn above, looking at the face with the connectors:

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

.. note:: If Systemcore is mounted upside down compared to the drawing, yaw flips automatically, so turning counterclockwise is still positive. The raw X, Y and Z values do not flip. They always use the axes shown.

To line up these axes with the :external+wpilib:doc:`WPILib coordinate system <docs/software/basic-programming/coordinate-system>`, mount Systemcore with the +X axis pointing toward the front of the robot.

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
