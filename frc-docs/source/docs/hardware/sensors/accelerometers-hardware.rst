.. include:: <isonum.txt>

# Accelerometers - Hardware

Accelerometers are common sensors used to measure acceleration.

In principle, precise measurements of acceleration can be double-integrated and used to track position (similarly to how the measurement of turn rate from a gyroscope can be integrated to determine heading) - however, in practice, accelerometers that are available within the legal FRC\ |reg| price range are not nearly accurate enough for this use.  However, accelerometers are still useful for a number of tasks in FRC.

Systemcore's :external+wpilib:doc:`onboard IMU <docs/software/hardware-apis/sensors/accelerometers-software>` includes a three-axis accelerometer that all teams can use, however teams seeking more-precise measurements may purchase and use a peripheral accelerometer, as well.


## Types of accelerometers

There are three types of accelerometers commonly-used in FRC: single-axis accelerometers, multi-axis accelerometers, and IMUs.

### Single-axis accelerometers

.. image:: images/accelerometers-hardware/adxl193-single-axis-accelerometer-to-systemcore.svg
  :alt: The three wire connection from the Accelerometer to a Smart I/O port of Systemcore.

The Systemcore drawing in the wiring diagrams on this page is courtesy of FRC\ |reg| Team 3161 and Stefen Acepcion.

As per their name, single-axis accelerometers measure acceleration along a single axis.  This axis is generally specified on the physical device, and mounting the device in the proper orientation so that the desired axis is measured is highly important.  Single-axis accelerometers generally output an analog voltage corresponding to the measured acceleration, and so connect to Systemcore's :external+wpilib:doc:`analog input <docs/hardware/sensors/analog-inputs-hardware>` ports, which accept up to 3.3V.

### Multi-axis accelerometers

.. image:: images/analog-inputs-hardware/triple-axis-accelerometer-to-systemcore.svg
  :alt: The triple axis accelerometer hooked up to three different Smart I/O ports.

Multi-axis accelerometers measure acceleration along multiple spatial axes.  Systemcore's onboard IMU includes a three-axis accelerometer.

Peripheral multi-axis accelerometers may simply output multiple analog voltages (and thus connect to the :external+wpilib:doc:`analog input ports <docs/hardware/sensors/analog-inputs-hardware>`), or (more commonly) they may communicate with one of Systemcore's :doc:`serial buses <serial-buses>`.

#### Systemcore onboard IMU

Systemcore has an onboard IMU that includes an accelerometer and does not need any external connections. You can find more details about how to use it in the :external+wpilib:doc:`Onboard IMU section <docs/software/hardware-apis/sensors/accelerometers-software>` of the software documentation.

### IMUs (Inertial Measurement Units)

.. image:: images/accelerometers-hardware/navx-imu-to-roborio-mxp.svg
  :alt: Show the NavX plugged in to the MXP port on the roboRIO.

Several popular FRC devices (known as "inertial measurement units," or "IMUs") combine both an accelerometer and a gyroscope.  Popular FRC IMUs include:

- [CTR Electronics Pigeon 2](https://v6.docs.ctr-electronics.com/en/stable/index.html)
- [Studica navX](https://learn.studica.com/docs/frc/intro)
- [Redux Robotics Boron Canandgyro](https://docs.reduxrobotics.com/canandgyro/)
