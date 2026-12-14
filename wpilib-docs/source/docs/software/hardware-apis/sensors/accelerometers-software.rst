.. include:: <isonum.txt>

# Accelerometers - Software

.. note:: This section covers accelerometers in software.

An accelerometer is a device that measures acceleration.

Accelerometers generally come in two types: single-axis and 3-axis.  A single-axis accelerometer measures acceleration along one spatial dimension; a 3-axis accelerometer measures acceleration along all three spatial dimensions at once.

WPILib supports single-axis accelerometers through the `AnalogAccelerometer`_ class.

Three-axis accelerometers often require more complicated communications protocols (such as CAN or I2C) in order to send multi-dimensional data.  WPILib has native support for the following 3-axis accelerometers:

- `ADXL345_I2C`_
- `OnboardIMU`_

## AnalogAccelerometer

The :code:`AnalogAccelerometer` class ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.core/org/wpilib/hardware/accelerometer/AnalogAccelerometer.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1_analog_accelerometer.html)) allows users to read values from a single-axis accelerometer that is connected to one of the Systemcore's Smart I/O ports.

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/analogaccelerometer/Robot.java
      :language: java
      :lines: 15-16, 20-23, 28-29

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/AnalogAccelerometer/cpp/Robot.cpp
      :language: c++
      :lines: 28-29, 16-19, 23-24

.. warning:: Systemcore's Smart I/O analog inputs only accept up to 3.3V. Check your accelerometer's output voltage range before connecting it.

If users have a 3-axis analog accelerometer, they can use three instances of this class, one for each axis.

## ADXL345_I2C

The :code:`ADXL345_I2C` class ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.core/org/wpilib/hardware/accelerometer/ADXL345_I2C.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1_a_d_x_l345___i2_c.html)) provides support for the ADXL345 accelerometer over the I2C communications bus.

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/adxlaccelerometers/Robot.java
      :language: java
      :lines: 16-17, 24-29

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/ADXLAccelerometers/cpp/Robot.cpp
      :language: c++
      :lines: 27-29, 18-23

## BuiltInAccelerometer

.. note:: Systemcore does not support the roboRIO's BuiltInAccelerometer class. Use the OnboardIMU class.

## OnboardIMU

Systemcore's onboard :term:`IMU` also provides accelerometer readings through the :code:`OnboardIMU` class.  The mounting orientation of the IMU is specified when the object is created; see :doc:`gyros-software` for details.  The acceleration along each axis can be read directly:

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/onboardimu/Robot.java
      :language: java
      :lines: 17, 24-29

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/OnboardIMU/cpp/Robot.cpp
      :language: c++
      :lines: 40-41, 18-23

   ```python
   import wpilib

   imu = wpilib.OnboardIMU(wpilib.OnboardIMU.MountOrientation.FLAT)
   accel_x = imu.get_accel_x()  # acceleration along the X axis in m/s^2
   accel_y = imu.get_accel_y()  # acceleration along the Y axis in m/s^2
   accel_z = imu.get_accel_z()  # acceleration along the Z axis in m/s^2
   ```

.. todo:: Replace the inline Python example above with a remote literal include once an OnboardIMU snippet is available in mostrobotpy.

## Third-party accelerometers

While WPILib provides native support for a number of accelerometers that are available in the kit of parts or through FIRST Choice, there are a few popular AHRS (Attitude and Heading Reference System) devices commonly used in FRC that include accelerometers.  These are generally controlled through vendor libraries, though if they have a simple analog output they can be used with the `AnalogAccelerometer`_ class.

## Using accelerometers in code

.. note:: Accelerometers, as their name suggests, measure acceleration.  Precise accelerometers can be used to determine position through double-integration (since acceleration is the second derivative of position), much in the way that gyroscopes are used to determine heading.  However, the accelerometers available for use in FRC are not nearly high-enough quality to be used this way.

It is recommended to use accelerometers in FRC\ |reg| for any application which needs a rough measurement of the current acceleration.  This can include detecting collisions with other robots or field elements, so that vulnerable mechanisms can be automatically retracted.  They may also be used to determine when the robot is passing over rough terrain for an autonomous routine (such as traversing the defenses in FIRST Stronghold).

For detecting collisions, it is often more robust to measure the jerk than the acceleration.  The jerk is the derivative (or rate of change) of acceleration, and indicates how rapidly the forces on the robot are changing - the sudden impulse from a collision causes a sharp spike in the jerk.  Jerk can be determined by simply taking the difference of subsequent acceleration measurements, and dividing by the time between them:

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/accelerometercollision/Robot.java
      :language: java
      :lines: 18-20, 22-36

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/AccelerometerCollision/cpp/Robot.cpp
      :language: c++
      :lines: 31-33, 16-28

Most accelerometers legal for FRC use are quite noisy, and it is often a good idea to combine them with the :code:`LinearFilter` class ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.math/org/wpilib/math/filter/LinearFilter.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1math_1_1_linear_filter.html)) to reduce the noise:

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/accelerometerfilter/Robot.java
      :language: java
      :lines: 18-21, 23-31

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/AccelerometerFilter/cpp/Robot.cpp
      :language: c++
      :lines: 28-31, 17-25

