# Setting Robot Preferences

The Robot Preferences ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.core/org/wpilib/preferences/Preferences.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1_preferences.html)) class is used to store values in the flash memory on Systemcore. The values might be for remembering preferences on the robot such as calibration settings for potentiometers, PID values, setpoints, etc. that you would like to change without having to rebuild the program. The values can be viewed on a :doc:`dashboard </docs/software/dashboards/dashboard-intro>` such as Glass or Elastic and read and written by the robot program. For settings that only need to last until the program restarts, use :doc:`/docs/software/telemetry/tunables`.

This example shows how to utilize Preferences to change the setpoint of a PID controller and the P constant. The code examples are adapted from the Arm Simulation example ([Java](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/armsimulation/Robot.java), [C++](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/ArmSimulation/cpp/Robot.cpp)). You can run the Arm Simulation example in the Robot Simulator to see how to use the preference class and interact with it using the dashboards without needing a robot.


## Initializing Preferences

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/armsimulation/Constants.java
         :language: java
         :lines: 16-21

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/armsimulation/subsystems/Arm.java
         :language: java
         :lines: 29-31, 71-72, 76-79

   .. tab-item:: C++
      :sync: C++

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/ArmSimulation/include/Constants.hpp
         :language: c++
         :lines: 30-34

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/ArmSimulation/cpp/subsystems/Arm.cpp
         :language: c++
         :lines: 11, 14-18

   .. tab-item:: Python
      :sync: Python

      .. rli:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/examples/robot/ArmSimulation/constants.py
         :language: python
         :lines: 18-23

      .. rli:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/examples/robot/ArmSimulation/subsystems/arm.py
         :language: python
         :lines: 20-22,69-73

Preferences are stored using a name, the key. It's helpful to store the key in a constant, like ``ARM_POSITION_KEY`` and ``ARM_P_KEY`` in the code above to avoid typing it multiple times and avoid typos. We also declare variables, ``armKp`` and ``armSetpointDegrees`` to hold the data retrieved from preferences.

In ``Arm`` constructor, each key is initialized with the ``initDouble`` method, which takes two parameters, the key to write and the default value. The default value is only written if the key doesn't already exist in the preferences database. There are similar methods for other data types like booleans, ints, and strings.

If using the Command Framework, this type of code could be placed in the constructor of a Subsystem or Command.

## Reading Preferences

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/armsimulation/subsystems/Arm.java
         :language: java
         :lines: 104-111

   .. tab-item:: C++
      :sync: C++

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/ArmSimulation/cpp/subsystems/Arm.cpp
         :language: c++
         :lines: 43-51

   .. tab-item:: Python
      :sync: Python

      .. rli:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/examples/robot/ArmSimulation/subsystems/arm.py
         :language: python
         :lines: 100-111

Reading a preference is easy. The ``getDouble`` method takes two parameters, the key to read, and a default value to use in case the preference doesn't exist. There are similar methods for other data types like booleans, ints, and strings.

Depending on the data that is stored in preferences, you can use it when you read it, such as the proportional constant above. Or you can store it in a variable and use it later, such as the setpoint, which is used in ``teleopPeriodic`` below.

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/armsimulation/Robot.java
         :language: java
         :lines: 28-37
      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/armsimulation/subsystems/Arm.java
         :language: java
         :lines: 113-118

   .. tab-item:: C++
      :sync: C++

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/ArmSimulation/cpp/Robot.cpp
         :language: c++
         :lines: 15-24
      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/ArmSimulation/cpp/subsystems/Arm.cpp
         :language: c++
         :lines: 53-59

   .. tab-item:: Python
      :sync: Python

      .. rli:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/examples/robot/ArmSimulation/robot.py
         :language: python
         :lines: 32-39
      .. rli:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/examples/robot/ArmSimulation/subsystems/arm.py
         :language: python
         :lines: 113-118

.. todo:: add information about using preferences in other dashboards
