# Generating and Storing Pressure

Pressure is created using a pneumatic compressor and stored in pneumatic tanks. The compressor must be on the robot and powered by the robot's pneumatics module. The "Closed Loop" mode on the Compressor is enabled by default, and it is *not* recommended that teams change this setting. When closed loop control is enabled the pneumatic module will automatically turn the compressor on when the digital pressure switch is closed (below the pressure threshold) and turn it off when the pressure switch is open (~120PSI). When closed loop control is disabled the compressor will not be turned on. Using the ``Compressor`` ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.core/org/wpilib/hardware/pneumatic/Compressor.html) / [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1_compressor.html)) class, users can query the status of the compressor. The state (currently on or off), pressure switch state, and compressor current can all be queried from the Compressor object, as shown by the following code from the Solenoid example project ([Java](https://github.com/wpilibsuite/allwpilib/tree/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/solenoid), [C++](https://github.com/wpilibsuite/allwpilib/tree/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/Solenoid)):

.. note:: The Compressor object is only needed if you want the ability to turn off the compressor, change the pressure sensor (PH only), or query compressor status.

Construct a ``Compressor`` object:

.. tab-set::
    .. tab-item:: REV Pneumatic Hub (PH)

        .. tab-set::
            .. tab-item:: Java
               :sync: Java

               .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/snippets/solenoid/Robot.java
                  :language: java
                  :lines: 39-40

            .. tab-item:: C++ (Header)
               :sync: C++ (Header)

               .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/snippets/Solenoid/include/Robot.hpp
                  :language: c++
                  :lines: 56-58

    .. tab-item:: CTRE Pneumatics Control Module (PCM)

        .. tab-set::
           .. tab-item:: Java
               :sync: Java

               .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/examples/rapidreactcommandbot/subsystems/Pneumatics.java
                  :language: java
                  :lines: 28-30

           .. tab-item:: C++ (Header)
              :sync: C++ (Header)

              .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/examples/RapidReactCommandBot/include/subsystems/Pneumatics.hpp
                 :language: c++
                 :lines: 41-42


Querying compressor current and state:

.. tab-set::

    .. tab-item:: Java
       :sync: Java

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/snippets/solenoid/Robot.java
          :language: java
          :lines: 63-69

    .. tab-item:: C++ (Source)
       :sync: C++ (Source)

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/snippets/Solenoid/cpp/Robot.cpp
          :language: c++
          :lines: 24-30


Enable/disable digital closed-loop compressor control (enabled by default):

.. tab-set::

    .. tab-item:: Java
       :sync: Java

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/examples/rapidreactcommandbot/subsystems/Pneumatics.java
          :language: java
          :lines: 51-52, 53-56

    .. tab-item:: C++ (Source)
       :sync: C++ (Source)

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/examples/RapidReactCommandBot/cpp/subsystems/Pneumatics.cpp
          :language: c++
          :lines: 12-13, 16-19

The Pneumatic Hub also has methods for enabling compressor control using the REV Analog Pressure Sensor:

.. tab-set::

    .. tab-item:: Java
       :sync: Java

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/snippets/solenoid/Robot.java
          :language: java
          :lines: 103-107, 110-116

    .. tab-item:: C++ (Source)
       :sync: C++ (Source)

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/snippets/Solenoid/cpp/Robot.cpp
          :language: c++
          :lines: 66-71, 74-80


## Pressure Transducers

A pressure transducer is a sensor where analog voltage is proportional to the measured pressure.

.. warning:: The REV Analog Pressure Sensor is a 5V sensor. Connect it only to the analog inputs on the Pneumatic Hub, not directly to the Systemcore's Smart I/O ports, which only accept up to 3.3V.

### Pneumatic Hub

The Pneumatic Hub has analog inputs that may be used to read a pressure transducer using the Compressor class.

.. tab-set::
    .. tab-item:: Java
       :sync: Java

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/snippets/solenoid/Robot.java
          :language: java
          :lines: 39-40
       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/snippets/solenoid/Robot.java
          :language: java
          :lines: 59-62

    .. tab-item:: C++ (Header)
       :sync: C++ (Header)

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/snippets/Solenoid/include/Robot.hpp
          :language: c++
          :lines: 56-58

    .. tab-item:: C++ (Source)
       :sync: C++ (Source)

       .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/snippets/Solenoid/cpp/Robot.cpp
          :language: c++
          :lines: 20-23
