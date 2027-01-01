# Power Distribution Module

The CTRE Power Distribution Panel (:term:`PDP`) and Rev Power Distribution Hub (:term:`PDH`) can use their :term:`CAN` connectivity to communicate a wealth of status information regarding the robot's power use to Systemcore, for use in user code.  This has the capability to report current temperature, the bus voltage, the total robot current draw, the total robot energy use, and the individual current draw of each device power channel.  This data can be used for a number of advanced control techniques, such as motor  :term:`torque` limiting and brownout avoidance.

## Creating a Power Distribution Object

To use either Power Distribution module, create an instance of the :code:`PowerDistribution` class ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.core/org/wpilib/hardware/power/PowerDistribution.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1_power_distribution.html), :external:py:class:`Python <wpilib.PowerDistribution>`). The first argument is a ``CANPort`` value (``CAN_S0`` through ``CAN_S4``) that selects which of Systemcore's CAN buses the module is connected to. With only the CAN bus argument, the Power Distribution object will be detected, and must use CAN ID of 0 for CTRE or 1 for REV. If the CAN ID is non-default, additional constructors are available to specify the CAN ID and type.

.. note:: The Driver Station automatically logs current only when the PDP or PDH is wired to ``CAN_S0``. Your robot code can read current on any of Systemcore's five CAN buses by passing the matching ``CANPort`` to ``PowerDistribution``.

.. tab-set-code::

    ```java
    PowerDistribution examplePD = new PowerDistribution(CANPort.CAN_S0);
    PowerDistribution examplePD = new PowerDistribution(CANPort.CAN_S0, 0, ModuleType.CTRE);
    PowerDistribution examplePD = new PowerDistribution(CANPort.CAN_S0, 1, ModuleType.REV);
    ```

    ```c++
    PowerDistribution examplePD{wpi::CANPort::CAN_S0};
    PowerDistribution examplePD{wpi::CANPort::CAN_S0, 0, wpi::PowerDistribution::ModuleType::CTRE};
    PowerDistribution examplePD{wpi::CANPort::CAN_S0, 1, wpi::PowerDistribution::ModuleType::REV};
    ```

    ```python
    from wpilib import CANPort, PowerDistribution
    examplePD = PowerDistribution(CANPort.CAN_S0)
    examplePD = PowerDistribution(CANPort.CAN_S0, 0, PowerDistribution.ModuleType.CTRE)
    examplePD = PowerDistribution(CANPort.CAN_S0, 1, PowerDistribution.ModuleType.REV)
    ```

Note: it is not necessary to create a PowerDistribution object unless you need to read values from it. The board will work and supply power on all the channels even if the object is never created.

## Reading the Bus Voltage

.. tab-set-code::


      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/canpdp/Robot.java
         :language: java
         :lines: 29-32

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/CANPDP/cpp/Robot.cpp
         :language: c++
         :lines: 25-28

      .. remoteliteralinclude:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/snippets/robot/CANPDP/robot.py
         :language: python
         :lines: 39-42


Monitoring the bus voltage can be useful for (among other things) detecting when the robot is near a brownout, so that action can be taken to avoid brownout in a controlled manner. See the :doc:`Systemcore Brownouts document</docs/software/systemcore-info/systemcore-brownouts>` for more information.

## Reading the Temperature

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/canpdp/Robot.java
      :language: java
      :lines: 34-36

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/CANPDP/cpp/Robot.cpp
      :language: c++
      :lines: 30-32

   .. remoteliteralinclude:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/snippets/robot/CANPDP/robot.py
      :language: python
      :lines: 44-46


Monitoring the temperature can be useful for detecting if the robot has been drawing too much power and needs to be shut down for a while, or if there is a short or other wiring problem.

## Reading the Total Current, Power, and Energy

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/canpdp/Robot.java
      :language: java
      :lines: 38-50

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/CANPDP/cpp/Robot.cpp
      :language: c++
      :lines: 34-46

   .. remoteliteralinclude:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/snippets/robot/CANPDP/robot.py
         :language: python
         :lines: 48-60


Monitoring the total current, power, and energy can be useful for controlling how much power is being drawn from the battery, both for preventing brownouts and ensuring that mechanisms have sufficient power available to perform the actions required. Power is the bus voltage multiplied by the current with the units Watts. Energy is the power summed over time with units Joules.

## Reading Individual Channel Currents

The PDP/PDH also allows users to monitor the current drawn by the individual device power channels.  You can read the current on any of the 16 PDP channels (0-15) or 24 PDH channels (0-23).

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/canpdp/Robot.java
      :language: java
      :lines: 23-27

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/CANPDP/cpp/Robot.cpp
      :language: c++
      :lines: 19-23

   .. remoteliteralinclude:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/snippets/robot/CANPDP/robot.py
      :language: python
      :lines: 33-37


Monitoring individual device current draws can be useful for detecting shorts or stalled motors.

## Using the Switchable Channel (PDH)

The REV PDH has one channel that can be switched on or off to control custom circuits.

.. tab-set-code::

    ```java
    examplePD.setSwitchableChannel(true);
    examplePD.setSwitchableChannel(false);
    ```

    ```c++
    examplePD.SetSwitchableChannel(true);
    examplePD.SetSwitchableChannel(false);
    ```

    ```python
    examplePD.set_switchable_channel(True)
    examplePD.set_switchable_channel(False)
    ```

