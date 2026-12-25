# Binding Commands to Triggers

Apart from autonomous commands, which are scheduled at the start of the autonomous period, and default commands, which are automatically scheduled whenever their subsystem is not currently in-use, the most common way to run a command is by binding it to a triggering event, such as a button being pressed by a human operator. The command-based paradigm makes this extremely easy to do.

As mentioned earlier, command-based is a :term:`declarative programming` paradigm. Accordingly, binding buttons to commands is done declaratively; the association of a button and a command is "declared" once, during robot initialization. The library then does all the hard work of checking the button state and scheduling (or canceling) the command as needed, behind-the-scenes. Users only need to worry about designing their desired UI setup - not about implementing it!

Command binding is done through the ``Trigger`` class ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/Trigger.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1cmd_1_1_trigger.html)).

## Getting a Trigger Instance

To bind commands to conditions, we need a ``Trigger`` object. There are three ways to get a Trigger object:

### HID Factories

The command-based HID classes contain factory methods returning a ``Trigger`` for a given button. ``CommandGenericHID`` has an index-based ``button(int)`` factory ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/CommandGenericHID.html#button(int)), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1cmd_1_1_command_generic_h_i_d.html#a5d8367128251961432905706b8060181)). Its subclasses have named factory methods for each button: ``CommandGamepad`` ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/CommandGamepad.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1cmd_1_1_command_gamepad.html)), ``CommandJoystick`` ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/CommandJoystick.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1cmd_1_1_command_joystick.html)), and a class for each supported controller type, such as ``CommandXboxController`` ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/CommandXboxController.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1cmd_1_1_command_xbox_controller.html)) and ``CommandDualShock4Controller`` ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/CommandDualShock4Controller.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1cmd_1_1_command_dual_shock4_controller.html)). For the full list of controller classes, see the [org.wpilib.command2.button package summary](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/package-summary.html).

.. tab-set-code::

  ```java
  CommandGamepad exampleCommandController = new CommandGamepad(1); // Creates a CommandGamepad on port 1.
  Trigger faceLeftButton = exampleCommandController.faceLeft(); // Creates a new Trigger object for the face-left button (X on an Xbox controller) on exampleCommandController
  ```

  ```c++
  wpi::cmd::CommandGamepad exampleCommandController{1}; // Creates a CommandGamepad on port 1
  wpi::cmd::Trigger faceLeftButton = exampleCommandController.FaceLeft(); // Creates a new Trigger object for the face-left button (X on an Xbox controller) on exampleCommandController
  ```

### JoystickButton

Alternatively, the :ref:`regular HID classes <docs/programming/basic-programming/joystick:Joysticks>` can be used and passed to create an instance of ``JoystickButton`` [Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/button/JoystickButton.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1cmd_1_1_joystick_button.html)), a constructor-only subclass of ``Trigger``:

.. tab-set-code::

  ```java
  XboxController exampleController = new XboxController(2); // Creates an XboxController on port 2.
  Trigger yButton = new JoystickButton(exampleController, XboxController.Button.Y.value); // Creates a new JoystickButton object for the `Y` button on exampleController
  ```

  ```c++
  wpi::XboxController exampleController{2}; // Creates an XboxController on port 2
  wpi::cmd::JoystickButton yButton(&exampleController, static_cast<int>(wpi::XboxController::Button::Y)); // Creates a new JoystickButton object for the `Y` button on exampleController
  ```

### Arbitrary Triggers

While binding to HID buttons is by far the most common use case, users may want to bind commands to arbitrary triggering events. This can be done inline by passing a lambda to the constructor of ``Trigger``:

.. tab-set-code::

  ```java
  DigitalInput limitSwitch = new DigitalInput(3); // Limit switch on DIO 3
  Trigger exampleTrigger = new Trigger(limitSwitch::get);
  ```

  ```c++
  wpi::DigitalInput limitSwitch{3}; // Limit switch on DIO 3
  wpi::cmd::Trigger exampleTrigger([&limitSwitch] { return limitSwitch.Get(); });
  ```

## Trigger Bindings

.. note:: The C++ command-based library offers two overloads of each button binding method - one that takes an [rvalue reference](https://learn.microsoft.com/en-us/cpp/cpp/rvalue-reference-declarator-amp-amp?view=msvc-170) (``CommandPtr&&``), and one that takes a raw pointer (``Command*``).  The rvalue overload moves ownership to the scheduler, while the raw pointer overload leaves the user responsible for the lifespan of the command object.  It is recommended that users preferentially use the rvalue reference overload unless there is a specific need to retain a handle to the command in the calling code.

There are a number of bindings available for the ``Trigger`` class. All of these bindings will automatically schedule a command when a certain trigger activation event occurs - however, each binding has different specific behavior.

``Trigger`` objects *do not need to survive past the call to a binding method*, so the binding methods may be simply called on a temp. Remember that button binding is *declarative*: bindings only need to be declared once, ideally some time during robot initialization. The library handles everything else.

### onTrue

This binding schedules a command when a trigger changes from ``false`` to ``true`` (or, accordingly, when a button is initially pressed). The command will be scheduled on the iteration when the state changes, and will not be scheduled again unless the trigger becomes ``false`` and then ``true`` again (or the button is released and then re-pressed).

.. tab-set-code::


    .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/rapidreactcommandbot/Robot.java
      :language: java
      :lines: 82-83
      :lineno-match:


    .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/RapidReactCommandBot/cpp/Robot.cpp
      :language: c++
      :lines: 33-34
      :lineno-match:

The ``onFalse`` binding is identical, only that it schedules on ``false`` instead of on ``true``.

### whileTrue

This binding schedules a command when a trigger changes from ``false`` to ``true`` (or, accordingly, when a button is initially pressed) and cancels it when the trigger becomes ``false`` again (or the button is released). The command will *not* be re-scheduled if it finishes while the trigger is still ``true``. For the command to restart if it finishes while the trigger is ``true``, wrap the command in a ``RepeatCommand``, or use a ``RunCommand`` instead of an ``InstantCommand``.

.. tab-set-code::

  .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/templates/commandv2/Robot.java
    :language: java
    :lines: 50-52
    :lineno-match:

  .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/templates/commandv2/cpp/Robot.cpp
    :language: c++
    :lines: 27-29
    :lineno-match:

The ``whileFalse`` binding is identical, only that it schedules on ``false`` and cancels on ``true``.

### toggleOnTrue

This binding toggles a command, scheduling it when a trigger changes from ``false`` to ``true`` (or a button is initially pressed), and canceling it under the same condition if the command is currently running. Note that while this functionality is supported, toggles are not a highly-recommended option for user control, as they require the driver to keep track of the robot state.  The preferred method is to use two buttons; one to turn on and another to turn off.  Using a [StartEndCommand](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/StartEndCommand.html) or a [ConditionalCommand](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.command2/org/wpilib/command2/ConditionalCommand.html) is a good way to specify the commands that you want to be toggled between.

.. tab-set-code::

    .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/rapidreactcommandbot/Robot.java
      :language: java
      :lines: 94-95
      :lineno-match:

    .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/RapidReactCommandBot/cpp/Robot.cpp
      :language: c++
      :lines: 43-44
      :lineno-match:

The ``toggleOnFalse`` binding is identical, only that it toggles on ``false`` instead of on ``true``.

## Chaining Calls

It is useful to note that the command binding methods all return the trigger that they were called on, and thus can be chained to bind multiple commands to different states of the same trigger. For example:

.. tab-set-code::

  ```java
  exampleButton
      // Binds a FooCommand to be scheduled when the button is pressed
      .onTrue(new FooCommand())
      // Binds a BarCommand to be scheduled when that same button is released
      .onFalse(new BarCommand());
  ```

  ```c++
  exampleButton
      // Binds a FooCommand to be scheduled when the button is pressed
      .OnTrue(FooCommand().ToPtr())
      // Binds a BarCommand to be scheduled when that same button is released
      .OnFalse(BarCommand().ToPtr());
  ```

## Composing Triggers

The ``Trigger`` class can be composed to create composite triggers through the ``and()``, ``or()``, and ``negate()`` methods (or, in C++, the ``&&``, ``||``, and ``!`` operators). For example:

.. tab-set-code::

  ```java
  // Binds an ExampleCommand to be scheduled when both the 'X' and 'Y' buttons of the driver gamepad are pressed
  exampleCommandController.x()
      .and(exampleCommandController.y())
      .onTrue(new ExampleCommand());
  ```

  ```c++
  // Binds an ExampleCommand to be scheduled when both the 'X' and 'Y' buttons of the driver gamepad are pressed
  (exampleCommandController.X()
      && exampleCommandController.Y())
      .OnTrue(ExampleCommand().ToPtr());
  ```

## Debouncing Triggers

To avoid rapid repeated activation, triggers (especially those originating from digital inputs) can be debounced with the :ref:`WPILib Debouncer class <docs/controls/advanced-controls/filters/debouncer:Debouncer>` using the `debounce` method:

.. tab-set-code::

  ```java
  // debounces exampleButton with a 0.1s debounce time, rising edges only
  exampleButton.debounce(0.1).onTrue(new ExampleCommand());
  // debounces exampleButton with a 0.1s debounce time, both rising and falling edges
  exampleButton.debounce(0.1, Debouncer.DebounceType.BOTH).onTrue(new ExampleCommand());
  ```

  ```c++
  // debounces exampleButton with a 100ms debounce time, rising edges only
  exampleButton.Debounce(100_ms).OnTrue(ExampleCommand().ToPtr());
  // debounces exampleButton with a 100ms debounce time, both rising and falling edges
  exampleButton.Debounce(100_ms, wpi::math::Debouncer::DebounceType::BOTH).OnTrue(ExampleCommand().ToPtr());
  ```

