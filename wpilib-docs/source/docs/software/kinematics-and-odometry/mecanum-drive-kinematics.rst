# Mecanum Drive Kinematics

The ``MecanumDriveKinematics`` class is a useful tool that converts between a ``ChassisVelocities`` object and a ``MecanumDriveWheelVelocities`` object, which contains velocities for each of the four wheels on a mecanum drive.

.. note:: Mecanum kinematics uses a common coordinate system. You may wish to reference the :doc:`/docs/software/basic-programming/coordinate-system` section for details.

## Constructing the Kinematics Object

The ``MecanumDriveKinematics`` class accepts four constructor arguments, with each argument being the location of a wheel relative to the robot center (as a ``Translation2d``). The order for the arguments is front left, front right, back left, and back right. The locations for the wheels must be relative to the center of the robot. Positive x values represent moving toward the front of the robot whereas positive y values represent moving toward the left of the robot.

.. tab-set-code::

   ```java
   // Locations of the wheels relative to the robot center.
   Translation2d m_frontLeftLocation = new Translation2d(0.381, 0.381);
   Translation2d m_frontRightLocation = new Translation2d(0.381, -0.381);
   Translation2d m_backLeftLocation = new Translation2d(-0.381, 0.381);
   Translation2d m_backRightLocation = new Translation2d(-0.381, -0.381);
   // Creating my kinematics object using the wheel locations.
   MecanumDriveKinematics m_kinematics = new MecanumDriveKinematics(
     m_frontLeftLocation, m_frontRightLocation, m_backLeftLocation, m_backRightLocation
   );
   ```

   ```c++
   // Locations of the wheels relative to the robot center.
   wpi::math::Translation2d m_frontLeftLocation{0.381_m, 0.381_m};
   wpi::math::Translation2d m_frontRightLocation{0.381_m, -0.381_m};
   wpi::math::Translation2d m_backLeftLocation{-0.381_m, 0.381_m};
   wpi::math::Translation2d m_backRightLocation{-0.381_m, -0.381_m};
   // Creating my kinematics object using the wheel locations.
   wpi::math::MecanumDriveKinematics m_kinematics{
     m_frontLeftLocation, m_frontRightLocation, m_backLeftLocation,
     m_backRightLocation};
   ```

   ```python
   from wpimath import MecanumDriveKinematics, Translation2d
   # Locations of the wheels relative to the robot center.
   front_left_location = Translation2d(0.381, 0.381)
   front_right_location = Translation2d(0.381, -0.381)
   back_left_location = Translation2d(-0.381, 0.381)
   back_right_location = Translation2d(-0.381, -0.381)
   # Creating my kinematics object using the wheel locations.
   self.kinematics = MecanumDriveKinematics(
     front_left_location, front_right_location, back_left_location, back_right_location
   )
   ```

## Converting Chassis Velocities to Wheel Velocities

The ``toWheelVelocities(ChassisVelocities chassisVelocities)`` (Java) / ``to_wheel_velocities(chassis_velocities)`` (Python) / ``ToWheelVelocities(ChassisVelocities chassisVelocities)`` (C++) method should be used to convert a ``ChassisVelocities`` object to a ``MecanumDriveWheelVelocities`` object. This is useful in situations where you have to convert a forward velocity, sideways velocity, and an angular velocity into individual wheel velocities.

.. tab-set-code::

   ```java
   // Example chassis velocities: 1 meter per second forward, 3 meters
   // per second to the left, and rotation at 1.5 radians per second
   // counterclockwise.
   ChassisVelocities velocities = new ChassisVelocities(1.0, 3.0, 1.5);
   // Convert to wheel velocities
   MecanumDriveWheelVelocities wheelVelocities = kinematics.toWheelVelocities(velocities);
   // Get the individual wheel velocities
   double frontLeft = wheelVelocities.frontLeft;
   double frontRight = wheelVelocities.frontRight;
   double backLeft = wheelVelocities.rearLeft;
   double backRight = wheelVelocities.rearRight;
   ```

   ```c++
   // Example chassis velocities: 1 meter per second forward, 3 meters
   // per second to the left, and rotation at 1.5 radians per second
   // counterclockwise.
   wpi::math::ChassisVelocities velocities{1_mps, 3_mps, 1.5_rad_per_s};
   // Convert to wheel velocities. Here, we can use C++17's structured
   // bindings feature to automatically split up the MecanumDriveWheelVelocities
   // struct into its individual components
   auto [fl, fr, bl, br] = kinematics.ToWheelVelocities(velocities);
   ```

   ```python
   from wpimath import ChassisVelocities
   # Example chassis velocities: 1 meter per second forward, 3 meters
   # per second to the left, and rotation at 1.5 radians per second
   # counterclockwise.
   velocities = ChassisVelocities(1.0, 3.0, 1.5)
   # Convert to wheel velocities
   wheel_velocities = self.kinematics.to_wheel_velocities(velocities)
   # Get the individual wheel velocities
   front_left = wheel_velocities.frontLeft
   front_right = wheel_velocities.frontRight
   back_left = wheel_velocities.rearLeft
   back_right = wheel_velocities.rearRight
   ```

#### Field-oriented drive

:ref:`Recall <docs/software/kinematics-and-odometry/intro-and-chassis-velocities:Creating a Robot-Relative ChassisVelocities Object from Field-Relative Velocities>` that a robot-relative ``ChassisVelocities`` object can be created from a set of desired field-oriented velocities. This feature can be used to get wheel velocities from a set of desired field-oriented velocities.

.. tab-set-code::

   ```java
   // The desired field relative velocity here is 2 meters per second
   // toward the blue alliance wall, and 2 meters per
   // second toward the left field boundary. The desired rotation
   // is a quarter of a rotation per second counterclockwise. The current
   // robot angle is 45 degrees.
   ChassisVelocities velocities = new ChassisVelocities(2.0, 2.0, Math.PI / 2.0)
     .toRobotRelative(Rotation2d.fromDegrees(45.0));
   // Now use this in our kinematics
   MecanumDriveWheelVelocities wheelVelocities = kinematics.toWheelVelocities(velocities);
   ```

   ```c++
   // The desired field relative velocity here is 2 meters per second
   // toward the blue alliance wall, and 2 meters per
   // second toward the left field boundary. The desired rotation
   // is a quarter of a rotation per second counterclockwise. The current
   // robot angle is 45 degrees.
   wpi::math::ChassisVelocities velocities =
     wpi::math::ChassisVelocities{
       2_mps, 2_mps, wpi::units::radians_per_second_t{std::numbers::pi / 2.0}}
       .ToRobotRelative(wpi::math::Rotation2d{45_deg});
   // Now use this in our kinematics
   auto [fl, fr, bl, br] = kinematics.ToWheelVelocities(velocities);
   ```

   ```python
   import math
   from wpimath import ChassisVelocities, Rotation2d
   # The desired field relative velocity here is 2 meters per second
   # toward the blue alliance wall, and 2 meters per
   # second toward the left field boundary. The desired rotation
   # is a quarter of a rotation per second counterclockwise. The current
   # robot angle is 45 degrees.
   velocities = ChassisVelocities(2.0, 2.0, math.pi / 2.0).to_robot_relative(
     Rotation2d.from_degrees(45.0))
   # Now use this in our kinematics
   wheel_velocities = self.kinematics.to_wheel_velocities(velocities)
   ```

When driving from a joystick, the inputs also need to account for your alliance. See :ref:`docs/software/basic-programming/coordinate-system:Dealing with red or blue alliance`.

#### Using custom centers of rotation

Sometimes, rotating around one specific corner might be desirable for certain evasive maneuvers. This type of behavior is also supported by the WPILib classes. The same ``toWheelVelocities()`` (Java) / ``to_wheel_velocities()`` (Python) / ``ToWheelVelocities()`` (C++) method accepts a second parameter for the center of rotation (as a ``Translation2d``). Just like the wheel locations, the ``Translation2d`` representing the center of rotation should be relative to the robot center.

.. note:: Because all robots are a rigid frame, the provided ``vx`` and ``vy`` velocities from the ``ChassisVelocities`` object will still apply for the entirety of the robot. However, the ``omega`` from the ``ChassisVelocities`` object will be measured from the center of rotation.

For example, one can set the center of rotation on a certain wheel and if the provided ``ChassisVelocities`` object has a ``vx`` and ``vy`` of zero and a non-zero ``omega``, the robot will appear to rotate around that particular wheel.

## Converting wheel velocities to chassis velocities

One can also use the kinematics object to convert a ``MecanumDriveWheelVelocities`` object to a singular ``ChassisVelocities`` object. The ``toChassisVelocities(MecanumDriveWheelVelocities wheelVelocities)`` (Java) / ``to_chassis_velocities(wheel_velocities)`` (Python) / ``ToChassisVelocities(MecanumDriveWheelVelocities wheelVelocities)`` (C++) method can be used to achieve this.

.. tab-set-code::

   ```java
   // Example wheel velocities
   var wheelVelocities = new MecanumDriveWheelVelocities(-17.67, 20.51, -13.44, 16.26);
   // Convert to chassis velocities
   ChassisVelocities chassisVelocities = kinematics.toChassisVelocities(wheelVelocities);
   // Getting individual velocities
   double forward = chassisVelocities.vx;
   double sideways = chassisVelocities.vy;
   double angular = chassisVelocities.omega;
   ```

   ```c++
   // Example wheel velocities
   wpi::math::MecanumDriveWheelVelocities wheelVelocities{-17.67_mps, 20.51_mps, -13.44_mps, 16.26_mps};
   // Convert to chassis velocities. Here, we can use C++17's structured bindings
   // feature to automatically break up the ChassisVelocities struct into its
   // three components.
   auto [forward, sideways, angular] = kinematics.ToChassisVelocities(wheelVelocities);
   ```

   ```python
   from wpimath import MecanumDriveWheelVelocities
   # Example wheel velocities
   wheel_velocities = MecanumDriveWheelVelocities(-17.67, 20.51, -13.44, 16.26)
   # Convert to chassis velocities
   chassis_velocities = self.kinematics.to_chassis_velocities(wheel_velocities)
   # Getting individual velocities
   forward = chassis_velocities.vx
   sideways = chassis_velocities.vy
   angular = chassis_velocities.omega
   ```

