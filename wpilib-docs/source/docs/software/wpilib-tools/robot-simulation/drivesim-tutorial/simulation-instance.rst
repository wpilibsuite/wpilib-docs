# Step 1: Creating Simulated Instances of Hardware

The WPILib simulation framework contains several ``XXXSim`` classes, where ``XXX`` represents physical hardware such as encoders or gyroscopes. These simulation classes can be used to set positions and velocities (for encoders) and angles (for gyroscopes) from a model of your drivetrain. See :ref:`the Device Simulation article<docs/software/wpilib-tools/robot-simulation/device-sim:Device Simulation>` for more info about these simulation hardware classes and simulation of vendor devices.

.. note:: Simulation objects associated with a particular subsystem should live in that subsystem. An example of this is the ``Drivetrain`` class in the ``SimpleDifferentialDriveSimulation`` ([Java](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/examples/simpledifferentialdrivesimulation/Drivetrain.java), [C++](https://github.com/wpilibsuite/allwpilib/blob/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/examples/SimpleDifferentialDriveSimulation/cpp/Drivetrain.cpp)) example.

## Simulating Encoders

The ``QuadratureEncoderSim`` class allows users to set encoder positions and velocities on a given ``QuadratureEncoder`` object. When running on real hardware, the ``QuadratureEncoder`` class interacts with real sensors to count revolutions (and convert them to distance units automatically if configured to do so); however, in simulation there are no such measurements to make. The ``QuadratureEncoderSim`` class can accept these simulated readings from a model of your drivetrain.

.. note:: It is not possible to simulate encoders that are directly connected to CAN motor controllers using WPILib classes. For more information about your specific motor controller, please read your vendor's documentation.

.. tab-set-code::
   ```java
   // These represent our regular encoder objects, which we would
   // create to use on a real robot.
   private QuadratureEncoder m_leftEncoder = new QuadratureEncoder(0, 1);
   private QuadratureEncoder m_rightEncoder = new QuadratureEncoder(2, 3);
   // These are our QuadratureEncoderSim objects, which we will only use in
   // simulation. However, you do not need to comment out these
   // declarations when you are deploying code to Systemcore.
   private QuadratureEncoderSim m_leftEncoderSim = new QuadratureEncoderSim(m_leftEncoder);
   private QuadratureEncoderSim m_rightEncoderSim = new QuadratureEncoderSim(m_rightEncoder);
   ```

   ```c++
   #include <wpi/hardware/rotation/QuadratureEncoder.hpp>
   #include <wpi/simulation/QuadratureEncoderSim.hpp>
   ...
   // These represent our regular encoder objects, which we would
   // create to use on a real robot.
   wpi::QuadratureEncoder m_leftEncoder{0, 1};
   wpi::QuadratureEncoder m_rightEncoder{2, 3};
   // These are our QuadratureEncoderSim objects, which we will only use in
   // simulation. However, you do not need to comment out these
   // declarations when you are deploying code to Systemcore.
   wpi::sim::QuadratureEncoderSim m_leftEncoderSim{m_leftEncoder};
   wpi::sim::QuadratureEncoderSim m_rightEncoderSim{m_rightEncoder};
   ```

## Simulating OnboardIMU

``OnboardIMU`` is the Systemcore's onboard :term:`IMU` — a real hardware class, used the same way on a real robot. In simulation, the values that an ``OnboardIMU`` reports (angles, rates, and accelerations) can be set with ``OnboardIMUSim``. Unlike ``EncoderSim``, the sim class is not created from the hardware object: values are set through static methods (Java) or on a standalone instance (C++).

.. note:: It is not possible to simulate certain vendor :term:`IMU` (i.e. Pigeon and NavX) using WPILib classes. Please read the respective vendors' documentation for information on their simulation support.

.. tab-set-code::
   ```java
   import org.wpilib.hardware.imu.OnboardIMU;
   import org.wpilib.simulation.OnboardIMUSim;

   // Create our gyro object like we would on a real robot.
   private OnboardIMU m_gyro = new OnboardIMU(OnboardIMU.MountOrientation.FLAT);
   ...
   // In simulation, set the values that the hardware object reports.
   // Like QuadratureEncoderSim, this does not need to be commented out when
   // deploying code to the robot.
   OnboardIMUSim.setAngleZ(Math.toRadians(90.0));
   ```

   ```c++
   #include <numbers>
   #include <wpi/hardware/imu/OnboardIMU.hpp>
   #include <wpi/simulation/OnboardIMUSim.hpp>
   ...
   // Create our gyro object like we would on a real robot.
   wpi::OnboardIMU m_gyro{wpi::OnboardIMU::FLAT};
   // In simulation, set the values that the hardware object reports.
   // Like QuadratureEncoderSim, this does not need to be commented out when
   // deploying code to the robot.
   wpi::sim::OnboardIMUSim m_gyroSim;
   m_gyroSim.SetAngleZ(wpi::units::radian_t{std::numbers::pi / 2.0});
   ```

