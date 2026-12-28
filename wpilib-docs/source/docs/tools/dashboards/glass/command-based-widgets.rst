# Widgets for the Command-Based Framework

Glass also has several widgets that are specific to the :ref:`command-based framework <docs/programming/commandbased/index:Command-Based Programming>`. These include widgets to schedule commands, view actively running commands on a specific subsystem, or view the state of the :ref:`command scheduler <docs/programming/commandbased/commands-v2/command-scheduler:The Command Scheduler>`.

## Command Selector Widget

The :guilabel:`Command Selector`  widget allows you to start and cancel a specific instance of a command (sent over NetworkTables) from Glass. For example, you can create an instance of ``MyCommand`` and publish it with ``Tunables``:

.. tab-set-code::
   ```java
   MyCommand command = new MyCommand(...);
   Tunables.publish("My Command", command);
   ```

   ```c++
   #include "wpi/tunables/Tunables.hpp"
   ...
   MyCommand command{...};
   wpi::tunables::Publish("My Command", command);
   ```

   ```python
   import tunables
   command = MyCommand(...)
   tunables.publish("My Command", command)
   ```

.. image:: images/command-selector.png
   :alt: Command Selector widget showing that "MyCommand" is running with the option to cancel

The widget has two states. When the command is not running, a :guilabel:`Run` button will appear -- clicking it will schedule the command. When the command is running, a :guilabel:`Cancel` button, accompanied by :guilabel:`Running...` text, will appear (as shown above). This will cancel the command.

## Subsystem Widget

The :guilabel:`Subsystem` widget can be used to see the default command and the currently scheduled command on a specific subsystem. If you are using the ``SubsystemBase`` base class, log your subsystem with ``Telemetry`` (for example, ``Telemetry.log("Drive", m_drive)``). To view this widget, look under the :guilabel:`Telemetry` main table name in the :guilabel:`NetworkTables` menu.

.. image:: images/subsystem.png
   :alt: Subsystem widget showing the state of "DriveSubsystem". Default Command: "DefaultDrive". Current Command: "DriveDistance"

## Command Scheduler Widget

The :guilabel:`Command Scheduler` widget allows you to see all currently scheduled commands. In addition, any of these commands can be canceled from the GUI.

.. image:: images/scheduler.png
   :alt: Scheduler widget. Scheduled commands are "DriveDistance" and "MyCommand". Both have the option to cancel.

To use this widget, publish the ``CommandScheduler`` instance with ``Tunables`` (for example, ``Tunables.publish("Scheduler", CommandScheduler.getInstance())``). To view this widget, look under the :guilabel:`Tunables` main table name in the :guilabel:`NetworkTables` menu.
