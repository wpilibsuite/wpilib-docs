# Removed features

## LabVIEW

LabVIEW is not currently supported on Systemcore. Old LabVIEW docs can be found [here](https://docs.wpilib.org/en/stable/docs/software/labview/index.html).

## NetworkTables 3

Removed since NetworkTables 4 has been out for a few years and is a better protocol bandwidth-wise.

## Java tools

All Java GUI tools have been removed due to lack of maintenance.

### Shuffleboard

Use :external+wpilib:doc:`Elastic <docs/software/dashboards/elastic>` as a driver dashboard and use :external+wpilib:doc:`AdvantageScope <docs/software/dashboards/advantagescope>` for debugging and data visualization.

### SmartDashboard

In addition to lack of maintenance, SmartDashboard uses the NT3 protocol, which has been removed, and SmartDashboard does not support modern platforms used in FRC. Instead, use :external+wpilib:doc:`Elastic <docs/software/dashboards/elastic>` as a driver dashboard and use :external+wpilib:doc:`AdvantageScope <docs/software/dashboards/advantagescope>` for debugging and data visualization.

### RobotBuilder

No replacement. There are many upcoming codegen projects however.

### PathWeaver

PathWeaver has been removed for 2027 due to its lack of swerve support and lack of a maintainer. Use :external+wpilib:doc:`Choreo <docs/software/pathplanning/choreo/index>`, [PathPlanner](https://pathplanner.dev), or [Bline](https://www.chiefdelphi.com/t/introducing-bline-a-new-rapid-polyline-autonomous-path-planning-suite/509778) instead.

## roboRIO Team Number Setter

Config for Systemcore will be handled via the web interface.

## WPILib Standalone Utility

Removed because of low use.

## Dashboard APIs

The SmartDashboard, Sendable, and SendableChooser APIs have been replaced by Telemetry, Tunables, and Selectable. See :external+wpilib:doc:`the telemetry documentation <docs/software/telemetry/index>` for the replacements.

## Hardware

### Relay

Systemcore doesn't support Relays.

### Analog Output

Systemcore doesn't support Analog Outputs.

### Analog Gyro

Systemcore doesn't support Analog Gyros.

### SPI

Systemcore doesn't support SPI. Several IMUs that WPILib had built-in support for also used SPI, and therefore also aren't supported on Systemcore. IMUs that were removed:

* ADIS16448
* ADIS16470
* ADXL345
* ADXRS450

### DigitalGlitchFilter

Systemcore doesn't support DigitalGlitchFilter.

### Analog Trigger

Systemcore doesn't support Analog Triggers.

### DMA

Systemcore doesn't support DMA.

### Counter

The ``Counter`` class was removed, but Systemcore can still count pulses on a single digital input. Use ``EdgeCounter`` to count rising or falling edges, or ``Tachometer`` to measure how fast they happen. The other ``Counter`` modes, such as measuring pulse length or counting up and down with two inputs, aren't supported.

### Servo

Systemcore doesn't have the ability to give servos the power they demand.

### Ultrasonic

Systemcore doesn't support Ultrasonic because it doesn't support the ``Counter`` mode that measured the length of the echo pulse.

### DigitalSource

Digital IO works differently on Systemcore and DigitalSource was removed as part of the transition.

### Interrupts

Systemcore doesn't support Interrupts.

### Axis Camera

Explicit support removed because it required special software support, and Usage Reporting indicated extremely few users. Usage is still possible with HttpCamera.

### Nidec Dynamo Brushless

Support removed because per https://community.firstinspires.org/more-reefscape-by-the-numbers-new-legal-devices, zero teams used it, and because Systemcore doesn't support its control method.

## RamseteController/RamseteCommand

Use LTV Unicycle Controller, which has more intuitive tuning.

## Control commands/subsystems

PIDCommand, ProfiledPIDCommand, TrapezoidProfileCommand, and their subsystem counterparts have been removed for being poor abstractions. Instead, use PIDController/ProfiledPIDController/TrapezoidProfile themselves in commands/subsystems.

## Mutable Java units

Mutable Java units can cause many confusing issues if used incorrectly, and only exist because of the roboRIO's lack of RAM. Systemcore has enough RAM to handle immutable units.

## ``robotInit()``

Use a constructor instead.

## ``MathUtil.clamp()``

Use ``Math.clamp()`` instead.

## ``Pose2/3d.exp(Twist2/3d)``

Use ``Pose2/3d.plus(Twist2/3d.exp())`` instead.
