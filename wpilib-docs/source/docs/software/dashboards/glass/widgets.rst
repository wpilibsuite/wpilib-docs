# Glass Widgets

Specialized widgets are available for certain types that exist in robot code. These include objects logged through :doc:`Telemetry </docs/software/telemetry/telemetry>` or published through :doc:`Tunables </docs/software/telemetry/tunables>`, such as ``Selectable`` instances.

.. note:: Widget support in Glass is still in its infancy -- therefore, there are only a handful of widgets available. This list will grow as development work continues.

.. note:: A widget can be renamed by right-clicking on its header and specifying a new name.

## Hardware Widgets

Widgets for specific hardware (such as motor controllers) are available when the hardware object is logged with ``Telemetry``. Hardware is no longer published automatically through LiveWindow, so log each object periodically:

.. tab-set-code::
   ```java
   Telemetry.log("Intake Sensor", m_intakeSensor);
   ```

   ```c++
   wpi::telemetry::Log("Intake Sensor", m_intakeSensor);
   ```

   ```python
   import telemetry
   telemetry.log("Intake Sensor", intakeSensor)
   ```

These can be accessed by selecting the :guilabel:`NetworkTables` menu option, clicking on :guilabel:`Telemetry` and choosing the desired widget.

The list of hardware that has widgets is below:

- ``DigitalInput``
- ``DigitalOutput``
- ``OnboardIMU``
- PWM motor controllers

.. image:: images/hardware-widgets.png
   :alt: Glass widgets for a PWM motor controller showing its output and a DigitalInput showing its state.

The ``OnboardIMU`` widget shows the yaw angle in degrees. Counterclockwise is positive.

.. image:: images/gyro.png
   :alt: Glass gyro widget with a text box and a dial. Both show the yaw angle as 30 degrees, to the left of zero.

## Selectable Widget

The :guilabel:`Selectable` widget represents a :doc:`Selectable </docs/software/telemetry/selectable>` instance from robot code. It is often used to select autonomous modes. Add named options and a default, then publish the ``Selectable`` instance with ``Tunables`` once during initialization:

.. tab-set-code::
   ```java
   Tunables.publish("Auto Selector", m_selector);
   ```

   ```c++
   wpi::tunables::Publish("Auto Selector", m_selector);
   ```

   ```python
   import tunables
   tunables.publish("Auto Selector", selector)
   ```

The :guilabel:`Selectable` widget will appear in the :guilabel:`NetworkTables` menu underneath the :guilabel:`Tunables` table.

.. image:: images/sendable-chooser.png
   :alt: The NetworkTables menu open to Tunables, Auto Selector, with the Auto Selector widget showing "Simple Auto".

.. note:: See :doc:`/docs/software/telemetry/selectable` for how to add options, set a default, and read the selected option in robot code.

## PID Controller Widget

The :guilabel:`PID Controller` widget allows you to quickly tune PID values for a certain controller. Publish the ``PIDController`` instance through Tunables once during initialization:

.. tab-set-code::
   ```java
   Tunables.publish("Elevator PID Controller", m_elevatorPIDController);
   ```

   ```c++
   wpi::tunables::Publish("Elevator PID Controller", m_elevatorPIDController);
   ```

   ```python
   import tunables

   tunables.publish("Elevator PID Controller", self.elevator_pid_controller)
   ```

Open the controller under :guilabel:`NetworkTables` -> :guilabel:`Tunables` to tune P, I, and D values for various setpoints. To display controller state without allowing edits, log the controller periodically through Telemetry instead.

.. image:: images/pid.png
   :alt: PID widget for the Elevator PID Controller. P = 3.0, I = 0.001, D = 0.050, Setpoint = 0.0.

## DriverStation Widget

The :guilabel:`DriverStation` widget is published by default by the robot program. This widget displays basic information about the robot's enabled state, whether a Driver Station is connected, whether an :term:`FMS` is connected, the game-specific data, etc. It can be viewed by selecting the :guilabel:`NetworkTables` menu item and clicking on :guilabel:`DriverStation`.

.. image:: images/driverstation-widget.png
   :alt: DriverStation widget showing E-Stopped, Robot Enabled, Robot Mode, FMS Attached, DS Attached, Alliance Station and Game Data.
