# roboRIO to Systemcore Software Transition

This article covers the changes most teams need to make to bring a 2026 roboRIO robot project to 2027 and Systemcore. For wiring and sensor changes, see :doc:`roborio-to-systemcore-hardware`. For the complete list of software changes, see the :doc:`changelog <yearly-changelog>`.

Many changes cause an error when you build (or when you run the code, in Python), so they are easy to find. Others build normally but make the robot behave differently. Those are marked **Silent change** in this article.

.. note:: This article describes the project importer in the Kickoff release of WPILib. If you use the Beta, you may have more one-for-one changes to make by hand, such as renamed classes and methods.

## Start With the Project Importer

Java and C++ teams should start by :external+wpilib:doc:`importing the 2026 project <docs/software/vscode-overview/importing-last-years-robot-code>`. The importer works well for most teams. It creates a new 2027 project that includes your code, and makes most of the one-for-one changes for you, including:

- Package, header, and namespace names (``edu.wpi.first`` to ``org.wpilib``, ``frc::`` to ``wpi::``)
- Robot mode methods (``teleopInit()`` to ``teleopStart()``, ``teleopExit()`` to ``teleopEnd()``, ``testPeriodic()`` to ``utilityPeriodic()``)
- Many class names, such as ``ChassisSpeeds`` to ``ChassisVelocities`` and ``Encoder`` to ``QuadratureEncoder``
- ``DriverStation`` methods, which are now split between classes such as ``MatchState`` and ``RobotState``
- ``SmartDashboard.putNumber()``, ``putString()``, and ``putBoolean()`` to ``Telemetry.log()``

For some teams, the importer may do more harm than good. If that happens to you, consider discarding the imported project. Instead, :external+wpilib:ref:`create a new 2027 project <docs/software/vscode-overview/creating-robot-program:Creating a New WPILib Project>`, copy your old code into it, and fix the errors by hand using this article and the :doc:`changelog <yearly-changelog>`.

Whichever way you create the project, you also need to:

1. Install the 2027 version of each :external+wpilib:doc:`vendor library <docs/software/vscode-overview/3rd-party-libraries>`.
2. Regenerate any code that came from a vendor tool, such as a swerve generator, using the 2027 version of that tool.
3. Redo any custom changes to ``build.gradle``.
4. Build the project and use the rest of this article to fix the remaining errors.

There is no importer for Python. See `Python Projects`_ for the names that need to be changed by hand.

### New Java Build Errors

The Java build now checks for more common mistakes, so code that built in 2026 may have new errors:

- **Integer division** where a decimal value is expected, such as ``double ratio = 1 / 2;``. Write ``1.0 / 2`` instead.
- **Ignored return values** from some swerve and kinematics methods. See `Swerve and Kinematics Methods`_.

Other checks only apply if you start using these new features:

- **OpModes**: ``@Autonomous``, ``@Teleop``, and ``@Utility`` must be on a non-abstract class that is an ``OpMode``. Names are limited to 32 characters, groups to 12, and descriptions to 64.
- **Commands v3**: common coroutine mistakes, such as :external+wpilib:doc:`a while loop that never yields <docs/software/commandbased/commands-v3/troubleshooting>` or code after ``coroutine.park()``, and :external+wpilib:doc:`state machine <docs/software/commandbased/commands-v3/state-machines>` setup mistakes, such as not setting an initial state.

If the code is correct as written, most of these errors include the ``@SuppressWarnings`` annotation to add to silence them.

## Check Before You Enable

These changes do not cause an error. Check each one that applies to your robot before enabling it.

- `Raw button and axis numbers`_ changed.
- Controller classes apply a `default deadband`_ to sticks and triggers.
- `MecanumDrive directions`_ are reversed for strafing and rotation.
- `MecanumDrive motor order`_ is swapped; front-right and rear-left motors are swapped.
- The `field coordinate system`_ has a new origin and new axis directions. This also reverses field-oriented driving code that depends on your alliance.
- Dashboard values are published to `new NetworkTables paths`_.
- ``Rotation2d`` angles wrap, and integer timestamps, including NetworkTables timestamps, are in nanoseconds. See `Angles and Timestamps`_.
- In Java, the game data is now an ``Optional``, so comparing it directly to a string always returns false. See `Other Renames and Removals`_.
- In Python, `swerve and kinematics methods`_ that used to change an object now do nothing unless you use the returned value.

.. warning:: Put the robot on blocks the first time you enable it with updated code, and be ready to disable it.

## Removed Hardware Classes

Classes for hardware that Systemcore does not support were removed.

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Removed
     - Use Instead
   * - ``ADIS16448_IMU``, ``ADIS16470_IMU``, ``ADXRS450_Gyro``, ``AnalogGyro``
     - ``OnboardIMU``, or the class for :external+wpilib:doc:`another supported gyro <docs/software/hardware-apis/sensors/gyros-software>`
   * - ``BuiltInAccelerometer``, ``ADXL345_SPI``, ``ADXL362``
     - ``OnboardIMU``, or the class for an :external+wpilib:doc:`I2C or analog accelerometer <docs/software/hardware-apis/sensors/accelerometers-software>`
   * - ``Counter``
     - ``EdgeCounter`` to count pulses, or ``Tachometer`` to measure the rate of pulses
   * - ``Relay``, ``AnalogOutput``, ``AnalogTrigger``, ``Ultrasonic``, ``DigitalGlitchFilter``, interrupts, DMA
     - No replacement class. See :doc:`roborio-to-systemcore-hardware` for other hardware you can use.

See :doc:`removed-features` for the full list.

## Gamepads and Joysticks

### Raw Button and Axis Numbers

**Silent change:** Button numbers now start at 0 instead of 1. On gamepads, the order of the buttons and axes also changed. This affects ``getRawButton()``, ``getRawAxis()``, ``JoystickButton``, and ``CommandGenericHID``.

For gamepads, the best fix is to stop using numbers and use a controller class with named buttons, such as ``getLeftBumperButton()``. For other devices, use the :external+wpilib:ref:`Gamepad Tab <docs/software/firstdriverstation/first-driver-station-introduction:Gamepad Tab>` of the Driver Station to find the new numbers.

### Default Deadband

**Silent change:** ``Gamepad`` and the controller-specific classes, such as ``XboxController``, now ignore small stick and trigger movements. The default deadband is 0.1 for sticks and 0.01 for triggers. If your code already applies a deadband, remove it or change the default with methods such as ``setLeftXDeadband()``. On command-based classes such as ``CommandXboxController``, call ``getController()`` first. ``Joystick`` and ``GenericHID`` do not apply a deadband.

### Renamed Classes and Methods

Some controller classes and methods have new names. For example, ``PS4Controller`` is now ``DualShock4Controller``, and the Xbox back and start buttons are now view and menu (``getBackButton()`` is now ``getViewButton()``).

These changes need more than a new name:

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - 2026
     - 2027
   * - ``StadiaController``
     - Removed. Use ``Gamepad``.
   * - ``getRawButton()``, ``getRawAxis()``, or ``getPOV()`` on a controller class
     - Use the named methods, or call ``getHID()`` first. On command-based classes, use ``getController()`` for the named methods or ``getHID().getHID()`` for the raw ones.
   * - ``CommandJoystick`` ``button()``
     - ``getHID().button()``
   * - ``new GenericHID(port)``
     - ``DriverStation.getGenericHID(port)``
   * - ``setRumble()`` with ``RumbleType.kBothRumble``
     - Call ``setRumble()`` twice, with ``LEFT_RUMBLE`` and ``RIGHT_RUMBLE``
   * - ``DriverStation.silenceJoystickConnectionWarning()``
     - Removed. Joystick connection warnings are now :external+wpilib:doc:`Alerts <docs/software/telemetry/persistent-alerts>`, so you don't need to silence them.

The new ``Gamepad`` class works with any gamepad and names the buttons by position, such as ``faceDown`` for A on an Xbox controller. See :external+wpilib:doc:`docs/software/basic-programming/joystick` for more information.

### POV

``getPOV()`` returns a ``POVDirection`` instead of an angle in degrees.

.. tab-set-code::

   ```java
   // 2026: if (m_stick.getPOV() == 90) {
   if (m_stick.getPOV() == POVDirection.RIGHT) {
   ```

   ```c++
   // 2026: if (m_stick.GetPOV() == 90) {
   if (m_stick.GetPOV() == wpi::POVDirection::RIGHT) {
   ```

   ```python
   # 2026: if self.stick.getPOV() == 90:
   if self.stick.get_pov() == wpilib.POVDirection.RIGHT:
   ```

``XboxController`` and the other controller-specific classes have named D-pad buttons instead, such as ``getDpadRightButton()``. For the command-based classes, ``povRight()`` is now ``dpadRight()``.

## SmartDashboard, NetworkTables, and Data Logs

``SmartDashboard``, ``SendableChooser``, and ``Sendable`` were removed. Choose the replacement based on what the value is for.

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - To Do This
     - Use
   * - Show or record a value (``SmartDashboard.putNumber()``)
     - ``Telemetry.log()``, called every loop
   * - Show an object such as ``Field2d`` (``SmartDashboard.putData()``)
     - ``Telemetry.log()``, called every loop. In 2026, ``putData()`` was only called once.
   * - Show a button that runs a command (``SmartDashboard.putData()``)
     - ``Tunables.publish()``, called once. ``Telemetry.log()`` also builds, but does not add a button.
   * - Change a value from the dashboard (``SmartDashboard.getNumber()``)
     - ``Tunables.addDouble()``, called once. Then read the value with ``get()``.
   * - Choose an option, such as an autonomous routine (``SendableChooser``)
     - ``Selectable``, published once with ``Tunables.publish()``. For autonomous routines, you can also use `OpModes <Using OpModes_>`_.
   * - Show the values in your own class (``Sendable``)
     - ``TelemetryLoggable`` for values that are only shown. Then send the values with ``Telemetry.log()``, called every loop.

       ``ComplexTunable`` for values that the dashboard can change. Then publish them once with ``Tunables.publish()``.

       A class that has both kinds of values needs both.

For more about writing your own class, see the API documentation for ``TelemetryLoggable`` ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.telemetry/org/wpilib/telemetry/TelemetryLoggable.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1telemetry_1_1_telemetry_loggable.html), :external:py:class:`Python <telemetry.TelemetryLoggable>`) and ``ComplexTunable`` ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.tunable/org/wpilib/tunable/ComplexTunable.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1tunables_1_1_complex_tunable.html), :external:py:class:`Python <tunables.ComplexTunable>`). The WPILib ``PIDController`` class ([Java](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpimath/src/main/java/org/wpilib/math/controller/PIDController.java), [C++](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpimath/src/main/native/cpp/controller/PIDController.cpp)) is an example that uses both.

.. todo:: Link to the Telemetry, Tunables, Selectable, and migration pages when they are published (PR 3380).

### Showing a Value

.. tab-set-code::

   ```java
   // 2026: SmartDashboard.putNumber("Arm/angle", m_arm.getAngle());
   Telemetry.log("Arm/angle", m_arm.getAngle());
   ```

   ```c++
   // 2026: frc::SmartDashboard::PutNumber("Arm/angle", m_arm.GetAngle());
   wpi::telemetry::Log("Arm/angle", m_arm.GetAngle());
   ```

   ```python
   # 2026: SmartDashboard.putNumber("Arm/angle", self.arm.getAngle())
   telemetry.log("Arm/angle", self.arm.get_angle())
   ```

### Changing a Value From the Dashboard

.. important:: The importer changes ``putNumber()`` to ``Telemetry.log()``, even for values that your code also reads with ``getNumber()``. Replace both calls with one tunable.

.. tab-set-code::

   ```java
   // Create once, as a field
   private final TunableDouble m_intakeThrottle = Tunables.addDouble("Intake/throttle", 0.65);

   // Read wherever the value is needed
   m_intakeMotor.setThrottle(m_intakeThrottle.get());
   ```

   ```c++
   // Create once, as a member variable
   wpi::tunables::TunableDouble m_intakeThrottle =
       wpi::tunables::Add<double>("Intake/throttle", 0.65);

   // Read wherever the value is needed
   m_intakeMotor.SetThrottle(m_intakeThrottle.Get());
   ```

   ```python
   # Create once, in __init__
   self.intake_throttle = tunables.add_double("Intake/throttle", 0.65)

   # Read wherever the value is needed
   self.intake_motor.set_throttle(self.intake_throttle.get())
   ```

### Choosing an Autonomous Routine

There are two ways to replace a ``SendableChooser`` for autonomous routines:

- ``Selectable`` is the closest match. The routine is still chosen on a dashboard, and only a few lines change.
- OpModes let you choose the routine on the Driver Station, with no dashboard needed. This is a larger change, because the ``Robot`` class must extend ``OpModeRobot`` instead of ``TimedRobot``, and teleop code also moves to an opmode.

#### Using Selectable

.. tab-set-code::

   ```java
   private final Selectable<Command> m_chooser = new Selectable<>();

   // In the constructor
   m_chooser.addDefault("Simple Auto", m_simpleAuto); // was setDefaultOption()
   m_chooser.add("Complex Auto", m_complexAuto);      // was addOption()
   Tunables.publish("Autonomous", m_chooser);         // was SmartDashboard.putData()
   ```

   ```c++
   wpi::tunables::Selectable<wpi::cmd::Command*> m_chooser;

   // In the constructor
   m_chooser.AddDefault("Simple Auto", m_simpleAuto.get()); // was SetDefaultOption()
   m_chooser.Add("Complex Auto", m_complexAuto.get());      // was AddOption()
   wpi::tunables::Publish("Autonomous", m_chooser);         // was SmartDashboard::PutData()
   ```

   ```python
   # In __init__
   self.chooser = tunables.Selectable()
   self.chooser.add_default("Simple Auto", self.simple_auto)  # was setDefaultOption()
   self.chooser.add("Complex Auto", self.complex_auto)  # was addOption()
   tunables.publish("Autonomous", self.chooser)  # was SmartDashboard.putData()
   ```

``getSelected()`` works the same way as before. ``Selectable`` does not work with 2026 dashboards, so use the 2027 version of your dashboard.

#### Using OpModes

Write each autonomous routine as its own opmode class. The name you give it appears in the autonomous list on the Driver Station.

.. tab-set-code::

   ```java
   @Autonomous(name = "Simple Auto")
   public class SimpleAuto extends PeriodicOpMode {
     // start(), periodic(), and end() replace the autonomous methods in Robot
   }
   ```

   ```c++
   // In the Robot constructor. SimpleAuto and ComplexAuto extend wpi::PeriodicOpMode.
   AddOpMode<SimpleAuto>(wpi::RobotMode::AUTONOMOUS, "Simple Auto");
   AddOpMode<ComplexAuto>(wpi::RobotMode::AUTONOMOUS, "Complex Auto");
   PublishOpModes();
   ```

   ```python
   @wpilib.autonomous(name="Simple Auto")
   class SimpleAuto(wpilib.PeriodicOpMode):
       # start(), periodic(), and end() replace the autonomous methods in Robot
       ...
   ```

Before a match, select both an autonomous and a teleop opmode on the Driver Station. See :external+wpilib:doc:`docs/software/basic-programming/opmodes` for complete examples.

### New NetworkTables Paths

**Silent change:** Values are published to new locations, so dashboard layouts that use the old paths need to be updated.

- ``/SmartDashboard/Arm/angle`` is now ``/Telemetry/Arm/angle``.
- Tunables and selectables are under ``/Tunables``.
- :external+wpilib:doc:`Epilogue <docs/software/telemetry/robot-telemetry-with-annotations>` values in ``/Robot`` are now in ``/Telemetry/Robot``.
- Match information in ``/FMSInfo`` is now in ``/DriverStation``.

### Manual NetworkTables and Data Log Code

Code that publishes to :external+wpilib:doc:`NetworkTables <docs/software/networktables/networktables-intro>` or writes :external+wpilib:doc:`data log <docs/software/telemetry/datalog>` entries directly still works. If it only sends values out of the robot, ``Telemetry.log()`` can replace it with less code.

Telemetry is not saved on the robot by default. Keep the call to ``DataLogManager.start()`` to save it to a log file, or set the telemetry backend to a ``DataLogTelemetryBackend`` with ``TelemetryRegistry.registerBackend()`` to write values directly to the log. Setting the backend replaces the default one, so the values are no longer sent to dashboards. To do both, use a ``MultiTelemetryBackend``.

### Dashboards

The Shuffleboard and SmartDashboard programs were removed. See :external+wpilib:doc:`docs/software/dashboards/dashboard-intro` to choose a replacement.

## Robot Class and Package

- ``robotInit()`` was removed. Move its code to the ``Robot`` constructor (``__init__`` in Python).
- ``TimedRobot`` is still supported. The new :external+wpilib:doc:`OpMode framework <docs/software/basic-programming/opmodes>` is optional.
- New Java projects put robot code in the ``first.robot`` package instead of ``frc.robot``. Imported projects keep ``frc.robot``, which still works, so you do not need to rename it. If you copy files from another project, such as your 2026 code or a 2027 example or template, change the ``package`` line, and any ``frc.robot`` or ``first.robot`` imports, to match your project.

## Motor Controllers

- Motor controller ``set()`` and ``get()`` are now ``setThrottle()`` and ``getThrottle()``.
- Motor controller ``disable()`` and ``stopMotor()`` were removed. Use ``setThrottle(0)``.
- The PWM motor controller classes moved to a new package. The importer handles this for Java and C++. In Python, they are in the ``wpilib_drivers`` package.
- ``MotorControllerGroup`` was removed. Use ``addFollower()`` for PWM motor controllers, or the follower feature in your vendor's library.
- ``Talon`` and ``VictorSP`` were removed since they are no longer legal.

These changes apply to WPILib classes. Check your vendor's documentation for changes to CAN motor controllers.

## Drivetrains

### MecanumDrive Directions

**Silent change:** In 2026, ``MecanumDrive`` strafed and rotated in the opposite direction from its documentation. In 2027, it matches the documentation: positive Y is left, and positive rotation is counterclockwise. If your 2026 robot drove correctly, reverse the sign of the Y and rotation values you pass to ``driveCartesian()``.

.. tab-set-code::

   ```java
   m_robotDrive.driveCartesian(-m_stick.getY(), -m_stick.getX(), -m_stick.getZ());
   ```

   ```c++
   m_robotDrive.DriveCartesian(-m_stick.GetY(), -m_stick.GetX(), -m_stick.GetZ());
   ```

   ```python
   self.robot_drive.drive_cartesian(-self.stick.get_y(), -self.stick.get_x(), -self.stick.get_z())
   ```

### MecanumDrive motor order

**Silent change:** In 2026, the ``MecanumDrive`` constructor took in motors in front-left, rear-left, front-right, rear-right order. This was slightly different than several other mecanum classes. In 2027, it matches the rest of the mecanum classes: the constructor now takes motors in front-left, front-right, rear-left, rear-right order.

.. tab-set-code::

   ```java
   new MecanumDrive(m_frontLeft, m_frontRight, m_rearLeft, m_rearRight); // For MotorController objects
   new MecanumDrive(
     output -> m_frontLeft.setThrottle(output),
     output -> m_frontRight.setThrottle(output),
     output -> m_rearLeft.setThrottle(output),
     output -> m_rearRight.setThrottle(output)
   ); // For Consumer objects
   ```

   ```c++
   wpi::MecanumDrive{m_frontLeft, m_frontRight, m_rearLeft, m_rearRight}; // For MotorController objects
   wpi::MecanumDrive{
       [&](double output) { m_frontLeft.SetThrottle(output); },
       [&](double output) { m_frontRight.SetThrottle(output); },
       [&](double output) { m_rearLeft.SetThrottle(output); },
       [&](double output) { m_rearRight.SetThrottle(output); }};
   ```

   ```python
   wpilib.MecanumDrive(self.front_left, self.front_right, self.rear_left, self.rear_right)
   wpilib.MecanumDrive(self.front_left.set_throttle, self.front_right.set_throttle, self.rear_left.set_throttle, self.rear_right.set_throttle)
   ```

### Swerve and Kinematics Methods

"Speeds" and "states" are now called "velocities". For example, ``SwerveModuleState`` is now ``SwerveModuleVelocity``, and ``toSwerveModuleStates()`` is now ``toSwerveModuleVelocities()``. The importer updates these names for you.

Several methods that changed an existing object now leave it alone and return a new one. The importer does not fix this, so you must change your code to use the returned value.

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - 2026
     - 2027
   * - ``state.optimize(angle);``
     - ``velocity = velocity.optimize(angle);``
   * - ``state.cosineScale(angle);``
     - ``velocity = velocity.cosineScale(angle);``
   * - ``SwerveDriveKinematics.desaturateWheelSpeeds(states, max);``
     - ``velocities = SwerveDriveKinematics.desaturateWheelVelocities(velocities, max);``
   * - ``wheelSpeeds.desaturate(max);`` (mecanum and differential)
     - ``wheelVelocities = wheelVelocities.desaturate(max);``

If you forget to use the returned value, the Java build reports an error and the C++ compiler gives a warning. **Silent change:** Python does not report anything, and the wheel or module velocities are not adjusted.

Some ``ChassisSpeeds`` methods that were static are now called on the object. The importer also makes these changes:

.. list-table::
   :header-rows: 1
   :widths: 55 45

   * - 2026
     - 2027
   * - ``ChassisSpeeds.fromFieldRelativeSpeeds(speeds, robotAngle)``
     - ``velocities.toRobotRelative(robotAngle)``
   * - ``ChassisSpeeds.fromRobotRelativeSpeeds(speeds, robotAngle)``
     - ``velocities.toFieldRelative(robotAngle)``
   * - ``ChassisSpeeds.discretize(speeds, dt)``
     - ``velocities.discretize(dt)``

Together, a field-relative swerve drive method looks like this in 2027:

.. tab-set-code::

   ```java
   var chassisVelocities =
       new ChassisVelocities(xVelocity, yVelocity, rot)
           .toRobotRelative(m_imu.getRotation2d())
           .discretize(period);

   var velocities =
       SwerveDriveKinematics.desaturateWheelVelocities(
           m_kinematics.toSwerveModuleVelocities(chassisVelocities), MAX_VELOCITY);

   // For each module
   var velocity = velocities[0].optimize(currentAngle).cosineScale(currentAngle);
   ```

   ```c++
   auto chassisVelocities =
       wpi::math::ChassisVelocities{xVelocity, yVelocity, rot}
           .ToRobotRelative(m_imu.GetRotation2d())
           .Discretize(period);

   auto velocities = m_kinematics.DesaturateWheelVelocities(
       m_kinematics.ToSwerveModuleVelocities(chassisVelocities), MAX_VELOCITY);

   // For each module
   auto velocity = velocities[0].Optimize(currentAngle).CosineScale(currentAngle);
   ```

   ```python
   chassis_velocities = (
       wpimath.ChassisVelocities(x_velocity, y_velocity, rot)
       .to_robot_relative(self.imu.get_rotation2d())
       .discretize(period)
   )

   velocities = wpimath.SwerveDrive4Kinematics.desaturate_wheel_velocities(
       self.kinematics.to_swerve_module_velocities(chassis_velocities), MAX_VELOCITY
   )

   # For each module
   velocity = velocities[0].optimize(current_angle).cosine_scale(current_angle)
   ```

See :external+wpilib:doc:`docs/software/kinematics-and-odometry/swerve-drive-kinematics` for more information.

## Field Coordinate System

**Silent change:** The origin is now at the center of the field, and the positive X axis points toward the blue alliance wall. In 2026, the origin was at a corner of the blue alliance wall, and the positive X axis pointed away from it.

Convert any field positions stored in your code, including starting poses, scoring positions, saved paths, and custom AprilTag layouts. See :external+wpilib:ref:`docs/software/basic-programming/coordinate-system:Converting from the previous convention` for the formula. The field and AprilTag layouts included with WPILib are already converted.

Also check these kinds of code:

- **Field-oriented driving:** If your 2026 code inverts the driver's controls, or uses a heading of 180 degrees, for the red alliance, it must now do that for the blue alliance instead. See :external+wpilib:ref:`docs/software/basic-programming/coordinate-system:Dealing with red or blue alliance` for examples.
- **Flipping positions between alliances:** Code that calculates the other side of the field with ``fieldLength - x`` must now use ``-x``. If it also uses ``fieldWidth - y``, that is now ``-y``.
- **Checking if a position is on the field:** X and Y now range from negative half to positive half of the field size, instead of starting at 0.

## Angles and Timestamps

- **Silent change:** ``Rotation2d`` methods that return an angle, such as ``getDegrees()``, now wrap. An angle of 190 degrees is returned as -170. If you need to count full turns, use a ``double`` or ``Angle`` instead. To find the difference between two angles, use ``angle1.minus(angle2)``. Subtracting the ``getDegrees()`` or ``getRotations()`` values can be off by a full turn.
- **Silent change:** Integer timestamps are in nanoseconds instead of microseconds. This includes ``RobotController.getTime()`` and the timestamps of NetworkTables values. If your code divides one by 1,000,000 to get seconds, divide by 1,000,000,000 instead. ``Timer`` still uses seconds.
- ``Timer.getFPGATimestamp()`` is now ``getMonotonicTimestamp()``, and ``RobotController.getFPGATime()`` is now ``getMonotonicTime()``.

## RobotController

The brownout setting now has two values: the voltage where the robot enters a brownout, and the voltage where it recovers.

.. tab-set-code::

   ```java
   // 2026: RobotController.setBrownoutVoltage(6.0);
   RobotController.setBrownoutVoltages(6.0, 7.0);
   ```

   ```c++
   // 2026: frc::RobotController::SetBrownoutVoltage(6_V);
   wpi::RobotController::SetBrownoutVoltages(6_V, 7_V);
   ```

   ```python
   # 2026: wpilib.RobotController.setBrownoutVoltage(6.0)
   wpilib.RobotController.set_brownout_voltages(6.0, 7.0)
   ```

See :external+wpilib:ref:`docs/software/systemcore-info/systemcore-brownouts:Settable Brownout` for the allowed values and the defaults.

Other methods changed because the hardware is different:

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - 2026
     - 2027
   * - ``getInputVoltage()``
     - ``getBatteryVoltage()``
   * - ``getCANStatus()``
     - ``getCANStatus(CANPort.CAN_S0)``. See `CAN Devices`_.
   * - ``getInputCurrent()``, ``getBrownoutVoltage()``
     - Removed
   * - Methods for the 5V and 6V rails, such as ``getVoltage5V()`` and ``setEnabled6V()``
     - Removed
   * - ``getVoltage3V3()``, ``setEnabled3V3()``, ``resetRailFaultCounts()``
     - Removed. ``getCurrent3V3()``, ``getEnabled3V3()``, and ``getFaultCount3V3()`` still work.
   * - ``getUserButton()``, ``getRSLState()``, ``getComments()``, ``getFPGAVersion()``, ``getFPGARevision()``, and the radio LED methods
     - Removed

## CAN Devices

Systemcore has more than one CAN bus, so WPILib classes for CAN devices now take a ``CANPort`` as the first argument. This includes ``PowerDistribution``, ``PneumaticHub``, ``PneumaticsControlModule``, ``Compressor``, ``Solenoid``, and ``DoubleSolenoid``.

.. tab-set-code::

   ```java
   // 2026: new PowerDistribution();
   PowerDistribution m_pdh = new PowerDistribution(CANPort.CAN_S0);
   ```

   ```c++
   // 2026: frc::PowerDistribution m_pdh;
   wpi::PowerDistribution m_pdh{wpi::CANPort::CAN_S0};
   ```

   ```python
   # 2026: wpilib.PowerDistribution()
   self.pdh = wpilib.PowerDistribution(wpilib.CANPort.CAN_S0)
   ```

``CAN_S0`` through ``CAN_S4`` are the CAN ports on Systemcore. Use the one that the device is wired to. The ``CAN_D`` ports are on Motioncore. See :ref:`docs/yearly-overview/roborio-to-systemcore-hardware:CAN Buses` for how to wire more than one bus.

## Command-Based

Commands v2 is still supported. :external+wpilib:doc:`Commands v3 <docs/software/commandbased/index>` is a new, optional framework for Java.

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Removed
     - Use Instead
   * - ``PIDCommand``, ``ProfiledPIDCommand``, ``TrapezoidProfileCommand``, and the matching subsystems
     - A ``PIDController``, ``ProfiledPIDController``, or ``TrapezoidProfile`` inside your own command or subsystem
   * - ``MecanumControllerCommand``, ``SwerveControllerCommand``, ``HolonomicDriveController``
     - Your own command, or a path following library
   * - ``command.schedule()`` (Java and C++)
     - ``CommandScheduler.getInstance().schedule(command)``

## Motion Profiles and Trajectories

### Trapezoid and Exponential Profiles

``TrapezoidProfile`` and ``ExponentialProfile`` no longer have a ``calculate()`` method. Instead, call ``generate()`` with the constraints, the current state, and the goal, then call ``sampleAt()`` with the time. The result is a sample instead of a ``State``, so make a new ``State`` from it if you need one for the next loop.

.. tab-set-code::

   ```java
   // 2026: m_setpoint = m_profile.calculate(0.02, m_setpoint, m_goal);
   var profile = TrapezoidProfile.generate(m_constraints, m_setpoint, m_goal);
   var sample = profile.sampleAt(0.02);
   m_setpoint = new TrapezoidProfile.State(sample.position, sample.velocity);
   ```

   ```c++
   // 2026: m_setpoint = m_profile.Calculate(20_ms, m_setpoint, m_goal);
   auto profile = wpi::math::TrapezoidProfile<wpi::units::meters>::Generate(
       m_constraints, m_setpoint, m_goal);
   auto sample = profile.SampleAt(20_ms);
   m_setpoint = {sample.position, sample.velocity};
   ```

   ```python
   # 2026: self.setpoint = self.profile.calculate(0.02, self.setpoint, self.goal)
   profile = TrapezoidProfile.generate(self.constraints, self.setpoint, self.goal)
   sample = profile.sample_at(0.02)
   self.setpoint = TrapezoidProfile.State(sample.position, sample.velocity)
   ```

``totalTime()`` is now ``duration()``. ``isFinished()`` and ``timeLeftUntil()`` were removed, so use ``duration()`` instead. See :external+wpilib:doc:`docs/software/advanced-controls/controllers/trapezoidal-profiles` for more information.

If you use ``ProfiledPIDController``, its methods for following a profile did not change.

### Trajectories

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - 2026
     - 2027
   * - ``TrajectoryGenerator.generateTrajectory()``
     - ``DrivetrainSplineTrajectoryGenerator.generate()``
   * - ``Trajectory``, ``Trajectory.State``
     - ``DrivetrainSplineTrajectory``, ``DrivetrainSplineSample``
   * - ``trajectory.sample(time)``
     - ``trajectory.sampleAt(time)``
   * - ``trajectory.getTotalTimeSeconds()``
     - ``trajectory.duration()``
   * - ``RamseteController``, ``RamseteCommand``
     - :external+wpilib:doc:`LTV unicycle controller <docs/software/advanced-controls/trajectories/ltv>`
   * - PathWeaver
     - :external+wpilib:doc:`Choreo <docs/software/pathplanning/choreo/index>` or another path planning tool

See :external+wpilib:doc:`docs/software/advanced-controls/trajectories/trajectory-generation` for more information.

## AprilTags and Cameras

### AprilTag Layouts

``AprilTagFieldLayout`` is now ``Field``, and ``AprilTagFields`` is now ``Fields`` (``FieldId`` in C++ and Python).

.. tab-set-code::

   ```java
   // 2026: AprilTagFieldLayout.loadField(AprilTagFields.kDefaultField)
   Field m_field = Field.loadField(Fields.DEFAULT_FIELD);
   ```

   ```c++
   // 2026: frc::AprilTagFieldLayout::LoadField(frc::AprilTagField::kDefaultField)
   wpi::fields::Field m_field = wpi::fields::GetField(wpi::fields::FieldId::DEFAULT_FIELD);
   ```

   ```python
   # 2026: robotpy_apriltag.AprilTagFieldLayout.loadField(robotpy_apriltag.AprilTagField.kDefaultField)
   self.field = robotpy_fields.get_field(robotpy_fields.FieldId.DEFAULT_FIELD)
   ```

If you have a custom layout file, convert it or make a new one. The file format changed, so a 2026 file causes an error when your code loads it. The tag positions also need to use the new `field coordinate system`_. In Java, load the new file with ``Field.loadFromFile()``.

### Vision Processing

The AprilTag detection and CameraServer libraries are now separate :external+wpilib:doc:`vendor libraries <docs/software/vscode-overview/3rd-party-libraries>`. The importer does not add them, so install them if your code still uses them.

If your code uses these libraries with a camera plugged into Systemcore, you also need to turn off the built-in Limelight vision software for that USB port. Open the :external+wpilib:ref:`Configure & Update page <docs/software/systemcore-info/systemcore-web-dashboard:Configure & Update>` of the web dashboard and disable the vision instance for the port.

Instead of processing images in your robot code, consider the Limelight vision software built into Systemcore. It works with cameras plugged into Systemcore's USB ports, and you can view and configure them on the :external+wpilib:ref:`Cameras page <docs/software/systemcore-info/systemcore-web-dashboard:Cameras>` of the web dashboard. Your robot code reads the results, including AprilTag pose estimates, with the ``Limelight`` class. The same class works with separate Limelight cameras.

The class is part of WPILib, so no vendor library is needed:

- Java: ``org.wpilib.drivers.vision.limelight.Limelight``
- C++: ``wpi::limelight::Limelight``, in ``wpi/drivers/vision/limelight/Limelight.hpp``
- Python: ``wpilib_drivers.limelight.Limelight``

If your project has a copy of ``LimelightHelpers``, replace it with this class. The 2026 Java version does not build, because it uses the Jackson library, which is no longer included. Its pose timestamps would also be wrong, because it expects NetworkTables timestamps in microseconds. See `Angles and Timestamps`_.

.. todo:: Link to the Limelight vision pages in the vision processing section when they are written.

## Other Renames and Removals

Constants and enum values are now in all caps. For example, ``DebounceType.kBoth`` is now ``DebounceType.BOTH``. The importer changes many of these, but not all of them.

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - 2026
     - 2027
   * - ``DriverStation.getGameSpecificMessage()``
     - ``MatchState.getGameData()``, which is empty until the data is received. In Java it returns an ``Optional``, so get the text with ``orElse("")`` before you compare it. **Silent change:** comparing the ``Optional`` to a string with ``equals()`` builds, but is always false.
   * - ``Translation2d.getAngle()``
     - Also returns an ``Optional`` in Java and C++. It is empty when X and Y are both 0.
   * - ``AddressableLED.start()``
     - Removed. Delete the call.
   * - ``getCurrentDrawAmps()`` in simulation classes
     - ``getMotorCurrent()`` for the current in the motor, or ``getSupplyCurrent()`` for the current from the battery
   * - ``HAL.initialize(500, 0)`` in Java unit tests
     - ``HAL.initialize()``
   * - GoogleTest in C++ unit tests
     - Catch2
   * - Jackson, for reading and writing JSON files in Java
     - [Avaje Jsonb](https://avaje.io/jsonb/), which is included with WPILib. To keep using Jackson, add it to ``build.gradle``.
   * - Files in ``/home/lvuser``
     - Use ``Filesystem.getOperatingDirectory()`` or ``Filesystem.getDeployDirectory()`` instead of writing out the path. **Silent change:** the folder on Systemcore is ``/home/systemcore``.

If the C++ compiler can't find a WPILib name, the class may have moved to another namespace, such as ``wpi::math``, ``wpi::util``, ``wpi::nt``, or ``wpi::net``. For example, ``frc::Alert`` is now ``wpi::util::Alert``.

## Python Projects

Everything in this article applies to Python, but the names need to be updated by hand:

- Functions and variables use ``snake_case``. For example, ``getLeftY()`` is now ``get_left_y()``.
- Robot mode methods are renamed, such as ``teleopInit()`` to ``teleop_start()`` and ``testPeriodic()`` to ``utility_periodic()``.
- Most ``wpimath`` classes are imported directly from ``wpimath``. For example, ``wpimath.geometry.Pose2d`` is now ``wpimath.Pose2d``.
- ``telemetry``, ``tunables``, and ``wpilib_drivers`` are new packages.

## Driver Station and Web Dashboard

Only the :external+wpilib:doc:`2027 FIRST Driver Station <docs/software/firstdriverstation/first-driver-station-introduction>` works with Systemcore. The NI Driver Station used in 2026 does not.

The :external+wpilib:doc:`Systemcore web dashboard <docs/software/systemcore-info/systemcore-web-dashboard>` takes the place of the roboRIO web dashboard. Open it at ``http://robot.local`` to check the status of Systemcore, change its settings, and update it.
