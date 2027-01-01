# Differential Drive Kinematics

The ``DifferentialDriveKinematics`` class is a useful tool that converts between a ``ChassisVelocities`` object and a ``DifferentialDriveWheelVelocities`` object, which contains velocities for the left and right sides of a differential drive robot.

## Constructing the Kinematics Object

The ``DifferentialDriveKinematics`` object accepts one constructor argument, which is the track width of the robot. This represents the distance between the two sets of wheels on a differential drive.

.. note:: In Java and Python, the track width must be in meters. In C++, the units library can be used to pass in the track width using any length unit.

## Converting Chassis Velocities to Wheel Velocities

The ``toWheelVelocities(ChassisVelocities chassisVelocities)`` (Java) / ``to_wheel_velocities(chassis_velocities)`` (Python) / ``ToWheelVelocities(ChassisVelocities chassisVelocities)`` (C++) method should be used to convert a ``ChassisVelocities`` object to a ``DifferentialDriveWheelVelocities`` object. This is useful in situations where you have to convert a linear velocity (``vx``) and an angular velocity (``omega``) to left and right wheel velocities.

.. tab-set-code::

   ```java
   // Creating my kinematics object: track width of 27 inches
   DifferentialDriveKinematics kinematics =
     new DifferentialDriveKinematics(Units.inchesToMeters(27.0));
   // Example chassis velocities: 2 meters per second linear velocity,
   // 1 radian per second angular velocity.
   var chassisVelocities = new ChassisVelocities(2.0, 0, 1.0);
   // Convert to wheel velocities
   DifferentialDriveWheelVelocities wheelVelocities = kinematics.toWheelVelocities(chassisVelocities);
   // Left velocity
   double leftVelocity = wheelVelocities.left;
   // Right velocity
   double rightVelocity = wheelVelocities.right;
   ```

   ```c++
   // Creating my kinematics object: track width of 27 inches
   wpi::math::DifferentialDriveKinematics kinematics{27_in};
   // Example chassis velocities: 2 meters per second linear velocity,
   // 1 radian per second angular velocity.
   wpi::math::ChassisVelocities chassisVelocities{2_mps, 0_mps, 1_rad_per_s};
   // Convert to wheel velocities. Here, we can use C++17's structured bindings
   // feature to automatically split the DifferentialDriveWheelVelocities
   // struct into left and right velocities.
   auto [left, right] = kinematics.ToWheelVelocities(chassisVelocities);
   ```

   ```python
   from wpimath import ChassisVelocities, DifferentialDriveKinematics
   from wpimath.units import inches_to_meters
   # Creating my kinematics object: track width of 27 inches
   kinematics = DifferentialDriveKinematics(inches_to_meters(27.0))
   # Example chassis velocities: 2 meters per second linear velocity,
   # 1 radian per second angular velocity.
   chassis_velocities = ChassisVelocities(2.0, 0, 1.0)
   # Convert to wheel velocities
   wheel_velocities = kinematics.to_wheel_velocities(chassis_velocities)
   # Left velocity
   left_velocity = wheel_velocities.left
   # Right velocity
   right_velocity = wheel_velocities.right
   ```

## Converting Wheel Velocities to Chassis Velocities

One can also use the kinematics object to convert individual wheel velocities (left and right) to a singular ``ChassisVelocities`` object. The ``toChassisVelocities(DifferentialDriveWheelVelocities wheelVelocities)`` (Java) / ``to_chassis_velocities(wheel_velocities)`` (Python) / ``ToChassisVelocities(DifferentialDriveWheelVelocities wheelVelocities)`` (C++) method should be used to achieve this.

.. tab-set-code::

   ```java
   // Creating my kinematics object: track width of 27 inches
   DifferentialDriveKinematics kinematics =
     new DifferentialDriveKinematics(Units.inchesToMeters(27.0));
   // Example differential drive wheel velocities: 2 meters per second
   // for the left side, 3 meters per second for the right side.
   var wheelVelocities = new DifferentialDriveWheelVelocities(2.0, 3.0);
   // Convert to chassis velocities.
   ChassisVelocities chassisVelocities = kinematics.toChassisVelocities(wheelVelocities);
   // Linear velocity
   double linearVelocity = chassisVelocities.vx;
   // Angular velocity
   double angularVelocity = chassisVelocities.omega;
   ```

   ```c++
   // Creating my kinematics object: track width of 27 inches
   wpi::math::DifferentialDriveKinematics kinematics{27_in};
   // Example differential drive wheel velocities: 2 meters per second
   // for the left side, 3 meters per second for the right side.
   wpi::math::DifferentialDriveWheelVelocities wheelVelocities{2_mps, 3_mps};
   // Convert to chassis velocities. Here we can use C++17's structured bindings
   // feature to automatically split the ChassisVelocities struct into its 3 components.
   // Note that because a differential drive is non-holonomic, the vy variable
   // will be equal to zero.
   auto [linearVelocity, vy, angularVelocity] = kinematics.ToChassisVelocities(wheelVelocities);
   ```

   ```python
   from wpimath import DifferentialDriveKinematics, DifferentialDriveWheelVelocities
   from wpimath.units import inches_to_meters
   # Creating my kinematics object: track width of 27 inches
   kinematics = DifferentialDriveKinematics(inches_to_meters(27.0))
   # Example differential drive wheel velocities: 2 meters per second
   # for the left side, 3 meters per second for the right side.
   wheel_velocities = DifferentialDriveWheelVelocities(2.0, 3.0)
   # Convert to chassis velocities.
   chassis_velocities = kinematics.to_chassis_velocities(wheel_velocities)
   # Linear velocity
   linear_velocity = chassis_velocities.vx
   # Angular velocity
   angular_velocity = chassis_velocities.omega
   ```

