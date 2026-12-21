# Structuring a Command-Based Robot Project

While users are free to use the command-based libraries however they like (and advanced users are encouraged to do so), new users may want some guidance on how to structure a basic command-based robot project.

A standard template for a command-based robot project is included in the WPILib examples repository ([Java](https://github.com/wpilibsuite/allwpilib/tree/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2), [C++](https://github.com/wpilibsuite/allwpilib/tree/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2)). This section will walk users through the structure of this template.

The root package/directory generally will contain three classes:

``Main``, which is the main robot application (Java only). New users *should not* touch this class. ``Robot``, which is responsible for the main control flow of the robot code. It also holds robot subsystems and commands, and is where most of the declarative robot setup (e.g. button bindings) is performed. ``Constants``, which holds globally-accessible constants to be used throughout the robot.

The root directory will also contain two sub-packages/sub-directories: ``Subsystems`` contains all user-defined subsystem classes. ``Commands`` contains all user-defined command classes.

## Robot

As ``Robot`` ([Java](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Robot.java), [C++ (Header)](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/include/Robot.hpp), [C++ (Source)](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/cpp/Robot.cpp)) is responsible for the program’s control flow, and command-based is a declarative paradigm designed to minimize the amount of attention the user has to pay to explicit program control flow, the ``Robot`` class of a command-based project should be mostly empty. However, there are a few important things that must be included

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Robot.java
         :language: java
         :lines: 23-28
         :lineno-match:

   .. tab-item:: C++ (Header)
      :sync: C++ (Header)

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/include/Robot.hpp
         :language: c++
         :lines: 30-41
         :lineno-match:

Subsystems are declared as private fields in ``Robot``, not as global variables. A global subsystem can be changed from anywhere in the code, which makes the program hard to follow and makes it easy to call subsystem methods outside of commands, bypassing the scheduler's requirement checks.

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Robot.java
         :language: java
         :lines: 34-53
         :lineno-match:

   .. tab-item:: C++ (Source)
      :sync: C++ (Source)

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/cpp/Robot.cpp
         :language: c++
         :lines: 12-30
         :lineno-match:

The ``Robot()`` constructor is where most of the declarative setup for the robot should take place, including button bindings, configuring autonomous selectors, etc. If the constructor gets too "busy," users are encouraged to migrate code into separate subroutines (such as the ``configureBindings()`` method included by default) which are called from the constructor.

Since subsystems are declared as private members, they must be explicitly passed to commands (a pattern called "dependency injection") in order for those commands to call methods on them.  This is done here with ``ExampleCommand``, which is passed a pointer to an ``ExampleSubsystem``.

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Robot.java
         :language: java
         :lines: 55-69
         :lineno-match:

   .. tab-item:: C++ (Source)
      :sync: C++ (Source)

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/cpp/Robot.cpp
         :language: c++
         :lines: 32-42
         :lineno-match:

The inclusion of the ``CommandScheduler.getInstance().run()`` call in the ``robotPeriodic()`` method is essential; without this call, the scheduler will not execute any scheduled commands. Since ``TimedRobot`` runs with a default main loop frequency of 50Hz, this is the frequency with which periodic command and subsystem methods will be called. It is not recommended for new users to call this method from anywhere else in their code.

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Robot.java
         :language: java
         :lines: 78-88
         :lineno-match:

   .. tab-item:: C++ (Source)
      :sync: C++ (Source)

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/cpp/Robot.cpp
         :language: c++
         :lines: 53-64
         :lineno-match:

The ``autonomousStart()`` method schedules an autonomous command. The template schedules the command returned by ``Autos.exampleAuto()``; the logic for selecting which autonomous command to run can be added here.

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Robot.java
         :language: java
         :lines: 94-103
         :lineno-match:

   .. tab-item:: C++ (Source)
      :sync: C++ (Source)

      .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/cpp/Robot.cpp
         :language: c++
         :lines: 68-76
         :lineno-match:

The ``autonomousEnd()`` method cancels any still-running autonomous commands when autonomous ends. This is generally good practice.

Advanced users can add code to the start and periodic methods as needed. However, most robot logic belongs in subsystems and commands. Putting a lot of it directly in ``Robot.java`` goes against the command-based design and makes the code harder to follow.

## Constants

The ``Constants`` class ([Java](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Constants.java), [C++ (Header)](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/include/Constants.hpp)) (in C++ this is not a class, but simply a header file in which several namespaces are defined) is where globally-accessible robot constants (such as speeds, unit conversion factors, PID gains, and sensor/motor ports) can be stored. It is recommended that users separate these constants into individual inner classes corresponding to subsystems or robot modes, to keep variable names shorter.

In Java, all constants should be declared ``public static final`` so that they are globally accessible and cannot be changed.  In C++, all constants should be ``constexpr``.

For more illustrative examples of what a ``constants`` class should look like in practice, see those of the various command-based example projects:

* Hatchbot ([Java](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/hatchbottraditional/Constants.java), [C++](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/HatchbotTraditional/include/Constants.hpp))
* RapidReactCommandBot ([Java](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/rapidreactcommandbot/Constants.java), [C++](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/RapidReactCommandBot/include/Constants.hpp))

In Java, it is recommended that the constants be used from other classes by statically importing the necessary inner class. An ``import static`` statement imports the static namespace of a class into the class in which you are working, so that any ``static`` constants can be referenced directly as if they had been defined in that class.  In C++, the same effect can be attained with ``using namespace``:

.. tab-set-code::

   ```java
   import static org.wpilib.templates.commandv2.Constants.OperatorConstants.*;
   ```

   ```c++
   using namespace OperatorConstants;
   ```

## Subsystems

User-defined subsystems should go in this package/directory.

## Commands

User-defined commands should go in this package/directory.
