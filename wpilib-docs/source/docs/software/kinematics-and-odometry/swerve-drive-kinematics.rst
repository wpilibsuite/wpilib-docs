# Swerve Drive Kinematics
The ``SwerveDriveKinematics`` class is a useful tool that converts between a ``ChassisVelocities`` object and several ``SwerveModuleVelocity`` objects, which contain velocities and angles for each swerve module of a swerve drive robot.

.. note:: Swerve drive kinematics uses a common coordinate system. You may wish to reference the :doc:`/docs/software/basic-programming/coordinate-system` section for details.

## The swerve module velocity class
The ``SwerveModuleVelocity`` class contains information about the velocity and angle of a singular module of a swerve drive. The constructor for a ``SwerveModuleVelocity`` takes in two arguments, the velocity of the wheel on the module, and the angle of the module.

.. note:: In Java / Python, the velocity of the wheel must be in meters per second. In C++, the units library can be used to provide the velocity using any linear velocity unit.
.. note:: An angle of 0 corresponds to the modules facing forward.

## Constructing the kinematics object
The ``SwerveDriveKinematics`` class accepts a variable number of constructor arguments, with each argument being the location of a swerve module relative to the robot center (as a ``Translation2d``). The number of constructor arguments corresponds to the number of swerve modules.

.. note:: A swerve drive must have 2 or more modules.

.. note:: In C++, the class is templated on the number of modules. Therefore, when constructing a ``SwerveDriveKinematics`` object as a member variable of a class, the number of modules must be passed in as a template argument. For example, for a typical swerve drive with four modules, the kinematics object must be constructed as follows: ``wpi::math::SwerveDriveKinematics<4> m_kinematics{...}``.

The locations for the modules must be relative to the center of the robot. Positive x values represent moving toward the front of the robot whereas positive y values represent moving toward the left of the robot.

.. tab-set-code::

   ```java
   // Locations for the swerve drive modules relative to the robot center.
   Translation2d m_frontLeftLocation = new Translation2d(0.381, 0.381);
   Translation2d m_frontRightLocation = new Translation2d(0.381, -0.381);
   Translation2d m_backLeftLocation = new Translation2d(-0.381, 0.381);
   Translation2d m_backRightLocation = new Translation2d(-0.381, -0.381);
   // Creating my kinematics object using the module locations
   SwerveDriveKinematics m_kinematics = new SwerveDriveKinematics(
     m_frontLeftLocation, m_frontRightLocation, m_backLeftLocation, m_backRightLocation
   );
   ```

   ```c++
   // Locations for the swerve drive modules relative to the robot center.
   wpi::math::Translation2d m_frontLeftLocation{0.381_m, 0.381_m};
   wpi::math::Translation2d m_frontRightLocation{0.381_m, -0.381_m};
   wpi::math::Translation2d m_backLeftLocation{-0.381_m, 0.381_m};
   wpi::math::Translation2d m_backRightLocation{-0.381_m, -0.381_m};
   // Creating my kinematics object using the module locations.
   wpi::math::SwerveDriveKinematics<4> m_kinematics{
     m_frontLeftLocation, m_frontRightLocation, m_backLeftLocation,
     m_backRightLocation};
   ```

   ```python
   # Python requires using the right class for the number of modules you have
   from wpimath import SwerveDrive4Kinematics, Translation2d
   # Locations for the swerve drive modules relative to the robot center.
   front_left_location = Translation2d(0.381, 0.381)
   front_right_location = Translation2d(0.381, -0.381)
   back_left_location = Translation2d(-0.381, 0.381)
   back_right_location = Translation2d(-0.381, -0.381)
   # Creating my kinematics object using the module locations
   self.kinematics = SwerveDrive4Kinematics(
     front_left_location, front_right_location, back_left_location, back_right_location
   )
   ```

## Converting chassis velocities to module velocities
The ``toSwerveModuleVelocities(ChassisVelocities chassisVelocities)`` (Java) / ``to_swerve_module_velocities(chassis_velocities)`` (Python) / ``ToSwerveModuleVelocities(ChassisVelocities chassisVelocities)`` (C++) method should be used to convert a ``ChassisVelocities`` object to an array of ``SwerveModuleVelocity`` objects. This is useful in situations where you have to convert a forward velocity, sideways velocity, and an angular velocity into individual module velocities.

The elements in the array that is returned by this method are the same order in which the kinematics object was constructed. For example, if the kinematics object was constructed with the front left module location, front right module location, back left module location, and the back right module location in that order, the elements in the array would be the front left module velocity, front right module velocity, back left module velocity, and back right module velocity in that order.

.. tab-set-code::

   ```java
   // Example chassis velocities: 1 meter per second forward, 3 meters
   // per second to the left, and rotation at 1.5 radians per second
   // counterclockwise.
   ChassisVelocities velocities = new ChassisVelocities(1.0, 3.0, 1.5);
   // Convert to module velocities
   SwerveModuleVelocity[] moduleVelocities = kinematics.toSwerveModuleVelocities(velocities);
   // Front left module velocity
   SwerveModuleVelocity frontLeft = moduleVelocities[0];
   // Front right module velocity
   SwerveModuleVelocity frontRight = moduleVelocities[1];
   // Back left module velocity
   SwerveModuleVelocity backLeft = moduleVelocities[2];
   // Back right module velocity
   SwerveModuleVelocity backRight = moduleVelocities[3];
   ```

   ```c++
   // Example chassis velocities: 1 meter per second forward, 3 meters
   // per second to the left, and rotation at 1.5 radians per second
   // counterclockwise.
   wpi::math::ChassisVelocities velocities{1_mps, 3_mps, 1.5_rad_per_s};
   // Convert to module velocities. Here, we can use C++17's structured
   // bindings feature to automatically split up the array into its
   // individual SwerveModuleVelocity components.
   auto [fl, fr, bl, br] = kinematics.ToSwerveModuleVelocities(velocities);
   ```

   ```python
   from wpimath import ChassisVelocities
   # Example chassis velocities: 1 meter per second forward, 3 meters
   # per second to the left, and rotation at 1.5 radians per second
   # counterclockwise.
   velocities = ChassisVelocities(1.0, 3.0, 1.5)
   # Convert to module velocities
   front_left, front_right, back_left, back_right = self.kinematics.to_swerve_module_velocities(velocities)
   ```

### Module angle optimization
The ``SwerveModuleVelocity`` class contains an ``optimize()`` (Java / Python) / ``Optimize()`` (C++) method that is used to "optimize" the velocity and angle setpoint of a given ``SwerveModuleVelocity`` to minimize the change in heading. For example, if the angular setpoint of a certain module from inverse kinematics is 90 degrees, but your current angle is -89 degrees, this method will automatically negate the velocity of the module setpoint and make the angular setpoint -90 degrees to reduce the distance the module has to travel.

Call this method on the desired module velocity (usually from the ``toSwerveModuleVelocities`` method) and pass in the current angle. It returns a new, optimized ``SwerveModuleVelocity`` which you can use as the setpoint in your feedback control loop. The original object is not changed, so be sure to use the returned value.

.. tab-set-code::
   ```java
   var frontLeftOptimized = frontLeft.optimize(
      new Rotation2d(m_turningEncoder.getDistance()));
   ```

   ```c++
   auto flOptimized = fl.Optimize(
      wpi::math::Rotation2d{wpi::units::radian_t{m_turningEncoder.GetDistance()}});
   ```

   ```python
   from wpimath import Rotation2d
   front_left_optimized = front_left.optimize(
      Rotation2d(self.m_turningEncoder.get_distance()))
   ```

### Cosine compensation
Cosine compensation is a technique that reduces the velocity of a module when it is not pointing in the desired direction. This is done by multiplying the desired velocity of the module by the cosine of the angle error.

- If the wheel is pointing straight in the desired direction, then the velocity remains unchanged as :math:`\cos(0^\circ) = 1`.
- If the wheel is perpendicular to the desired direction of motion, then the velocity is reduced to 0 as :math:`\cos(90^\circ) = 0`.
- Everything in between follows the cosine curve.

Cosine compensation has been shown to reduce the amount of "skew" a swerve drive experiences when changing direction. The ``cosineScale()`` (Java) / ``cosine_scale()`` (Python) / ``CosineScale()`` (C++) method applies it. Like ``optimize()``, it returns a new ``SwerveModuleVelocity``, so the two calls can be chained.

.. tab-set-code::
   ```java
   var currentAngle = new Rotation2d(m_turningEncoder.getDistance());
   var frontLeftOptimized = frontLeft.optimize(currentAngle).cosineScale(currentAngle);
   ```

   ```c++
   wpi::math::Rotation2d currentAngle{wpi::units::radian_t{m_turningEncoder.GetDistance()}};
   auto flOptimized = fl.Optimize(currentAngle).CosineScale(currentAngle);
   ```

   ```python
   from wpimath import Rotation2d
   current_angle = Rotation2d(self.m_turningEncoder.get_distance())
   front_left_optimized = front_left.optimize(current_angle).cosine_scale(current_angle)
   ```

### Field-oriented drive
:ref:`Recall <docs/software/kinematics-and-odometry/intro-and-chassis-velocities:Creating a Robot-Relative ChassisVelocities Object from Field-Relative Velocities>` that a robot-relative ``ChassisVelocities`` object can be created from a set of desired field-oriented velocities. This feature can be used to get module velocities from a set of desired field-oriented velocities.

.. tab-set-code::

   ```java
   // The desired field relative velocity here is 2 meters per second
   // toward the opponent's alliance station wall, and 2 meters per
   // second toward the left field boundary. The desired rotation
   // is a quarter of a rotation per second counterclockwise. The current
   // robot angle is 45 degrees.
   ChassisVelocities velocities = new ChassisVelocities(2.0, 2.0, Math.PI / 2.0)
     .toRobotRelative(Rotation2d.fromDegrees(45.0));
   // Now use this in our kinematics
   SwerveModuleVelocity[] moduleVelocities = kinematics.toSwerveModuleVelocities(velocities);
   ```

   ```c++
   // The desired field relative velocity here is 2 meters per second
   // toward the opponent's alliance station wall, and 2 meters per
   // second toward the left field boundary. The desired rotation
   // is a quarter of a rotation per second counterclockwise. The current
   // robot angle is 45 degrees.
   wpi::math::ChassisVelocities velocities =
     wpi::math::ChassisVelocities{
       2_mps, 2_mps, wpi::units::radians_per_second_t{std::numbers::pi / 2.0}}
       .ToRobotRelative(wpi::math::Rotation2d{45_deg});
   // Now use this in our kinematics
   auto [fl, fr, bl, br] = kinematics.ToSwerveModuleVelocities(velocities);
   ```

   ```python
   import math
   from wpimath import ChassisVelocities, Rotation2d
   # The desired field relative velocity here is 2 meters per second
   # toward the opponent's alliance station wall, and 2 meters per
   # second toward the left field boundary. The desired rotation
   # is a quarter of a rotation per second counterclockwise. The current
   # robot angle is 45 degrees.
   velocities = ChassisVelocities(2.0, 2.0, math.pi / 2.0).to_robot_relative(
     Rotation2d.from_degrees(45.0))
   # Now use this in our kinematics
   self.module_velocities = self.kinematics.to_swerve_module_velocities(velocities)
   ```

### Using custom centers of rotation
Sometimes, rotating around one specific corner might be desirable for certain evasive maneuvers. This type of behavior is also supported by the WPILib classes. The same ``toSwerveModuleVelocities()`` (Java) / ``to_swerve_module_velocities()`` (Python) / ``ToSwerveModuleVelocities()`` (C++) method accepts a second parameter for the center of rotation (as a ``Translation2d``). Just like the wheel locations, the ``Translation2d`` representing the center of rotation should be relative to the robot center.

.. note:: Because all robots are a rigid frame, the provided ``vx`` and ``vy`` velocities from the ``ChassisVelocities`` object will still apply for the entirety of the robot. However, the ``omega`` from the ``ChassisVelocities`` object will be measured from the center of rotation.

For example, one can set the center of rotation on a certain module and if the provided ``ChassisVelocities`` object has a ``vx`` and ``vy`` of zero and a non-zero ``omega``, the robot will appear to rotate around that particular swerve module.

## Converting module velocities to chassis velocities
One can also use the kinematics object to convert an array of ``SwerveModuleVelocity`` objects to a singular ``ChassisVelocities`` object. The ``toChassisVelocities(SwerveModuleVelocity... moduleVelocities)`` (Java) / ``to_chassis_velocities(module_velocities)`` (Python) / ``ToChassisVelocities(SwerveModuleVelocity... moduleVelocities)`` (C++) method can be used to achieve this.

.. tab-set-code::

   ```java
   // Example module velocities
   var frontLeftVelocity = new SwerveModuleVelocity(23.43, Rotation2d.fromDegrees(-140.19));
   var frontRightVelocity = new SwerveModuleVelocity(23.43, Rotation2d.fromDegrees(-39.81));
   var backLeftVelocity = new SwerveModuleVelocity(54.08, Rotation2d.fromDegrees(-109.44));
   var backRightVelocity = new SwerveModuleVelocity(54.08, Rotation2d.fromDegrees(-70.56));
   // Convert to chassis velocities
   ChassisVelocities chassisVelocities = kinematics.toChassisVelocities(
     frontLeftVelocity, frontRightVelocity, backLeftVelocity, backRightVelocity);
   // Getting individual velocities
   double forward = chassisVelocities.vx;
   double sideways = chassisVelocities.vy;
   double angular = chassisVelocities.omega;
   ```

   ```c++
   // Example module velocities
   wpi::math::SwerveModuleVelocity frontLeftVelocity{23.43_mps, wpi::math::Rotation2d{-140.19_deg}};
   wpi::math::SwerveModuleVelocity frontRightVelocity{23.43_mps, wpi::math::Rotation2d{-39.81_deg}};
   wpi::math::SwerveModuleVelocity backLeftVelocity{54.08_mps, wpi::math::Rotation2d{-109.44_deg}};
   wpi::math::SwerveModuleVelocity backRightVelocity{54.08_mps, wpi::math::Rotation2d{-70.56_deg}};
   // Convert to chassis velocities. Here, we can use C++17's structured bindings
   // feature to automatically break up the ChassisVelocities struct into its
   // three components.
   auto [forward, sideways, angular] = kinematics.ToChassisVelocities(
     frontLeftVelocity, frontRightVelocity, backLeftVelocity, backRightVelocity);
   ```

   ```python
   from wpimath import Rotation2d, SwerveModuleVelocity
   # Example module velocities
   front_left_velocity = SwerveModuleVelocity(23.43, Rotation2d.from_degrees(-140.19))
   front_right_velocity = SwerveModuleVelocity(23.43, Rotation2d.from_degrees(-39.81))
   back_left_velocity = SwerveModuleVelocity(54.08, Rotation2d.from_degrees(-109.44))
   back_right_velocity = SwerveModuleVelocity(54.08, Rotation2d.from_degrees(-70.56))
   # Convert to chassis velocities
   chassis_velocities = self.kinematics.to_chassis_velocities(
     (front_left_velocity, front_right_velocity, back_left_velocity, back_right_velocity))
   # Getting individual velocities
   forward = chassis_velocities.vx
   sideways = chassis_velocities.vy
   angular = chassis_velocities.omega
   ```

## Module velocity visualization with AdvantageScope
By recording a set of swerve module velocities using :ref:`NetworkTables <docs/software/networktables/networktables-intro:What is NetworkTables>` or :ref:`WPILib data logs <docs/software/telemetry/datalog:On-Robot Telemetry Recording Into Data Logs>`, :ref:`AdvantageScope <docs/software/dashboards/advantagescope:AdvantageScope>` can be used to visualize the state of a swerve drive. The code below shows how a set of ``SwerveModuleVelocity`` objects can be published to NetworkTables.

.. tab-set-code::

   ```java
   public class Example {
     private final StructArrayPublisher<SwerveModuleVelocity> publisher;
     public Example() {
       // Start publishing an array of module velocities with the "/SwerveStates" key
       publisher = NetworkTableInstance.getDefault()
         .getStructArrayTopic("/SwerveStates", SwerveModuleVelocity.struct).publish();
     }
     public void periodic() {
       // Periodically send a set of module velocities
       publisher.set(new SwerveModuleVelocity[] {
         frontLeftVelocity,
         frontRightVelocity,
         backLeftVelocity,
         backRightVelocity
       });
     }
   }
   ```

   ```c++
   class Example {
     wpi::nt::StructArrayPublisher<wpi::math::SwerveModuleVelocity> publisher;
    public:
     Example() {
       // Start publishing an array of module velocities with the "/SwerveStates" key
       publisher = wpi::nt::NetworkTableInstance::GetDefault()
         .GetStructArrayTopic<wpi::math::SwerveModuleVelocity>("/SwerveStates").Publish();
     }
     void Periodic() {
       // Periodically send a set of module velocities
       publisher.Set(
         std::vector{
           frontLeftVelocity,
           frontRightVelocity,
           backLeftVelocity,
           backRightVelocity
         }
       );
     }
   };
   ```

   ```python
   import ntcore
   from wpimath import SwerveModuleVelocity
   # get the default instance of NetworkTables
   nt = ntcore.NetworkTableInstance.get_default()
   # Start publishing an array of module velocities with the "/SwerveStates" key
   topic = nt.get_struct_array_topic("/SwerveStates", SwerveModuleVelocity)
   self.pub = topic.publish()
   def periodic(self):
     # Periodically send a set of module velocities
     self.pub.set([front_left_velocity, front_right_velocity, back_left_velocity, back_right_velocity])
   ```

See the documentation for the [swerve](https://docs.advantagescope.org/tab-reference/swerve) tab for more details on visualizing this data using AdvantageScope.

.. image:: images/advantagescope-swerve.png
   :alt: Screenshot of an AdvantageScope window displaying a swerve visualization.
