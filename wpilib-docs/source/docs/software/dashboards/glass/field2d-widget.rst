# The Field2d Widget

Glass supports displaying your robot's position on the field using the :guilabel:`Field2d` widget. An instance of the ``Field2d`` class should be created, sent over NetworkTables, and updated periodically with the latest robot pose in your robot code.

## Sending Robot Pose from User Code

To send your robot's position (usually obtained by :ref:`odometry <docs/software/kinematics-and-odometry/intro-and-chassis-velocities:What is odometry?>` or a pose estimator), a ``Field2d`` instance must be created in robot code. Then, every loop, update it with the latest robot pose and publish it to NetworkTables using the Telemetry API.

.. tab-set::

   .. tab-item:: Java
      :sync: Java

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibjExamples/src/main/java/org/wpilib/examples/simpledifferentialdrivesimulation/Drivetrain.java
         :language: java
         :lines: 63, 149-153

   .. tab-item:: C++
      :sync: C++

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/examples/SimpleDifferentialDriveSimulation/include/Drivetrain.hpp
         :language: c++
         :lines: 102

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.0.0-alpha-8/wpilibcExamples/src/main/cpp/examples/SimpleDifferentialDriveSimulation/cpp/Drivetrain.cpp
         :language: c++
         :lines: 59-63

   .. tab-item:: Python
      :sync: Python

      .. rli:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.0.0a8/examples/robot/SimpleDifferentialDriveSimulation/drivetrain.py
         :language: python
         :lines: 56, 166-171

## Sending Trajectories to Field2d

Visualizing your trajectory is a great debugging step for verifying that your trajectories are created as intended. Trajectories can be easily visualized in :ref:`Field2d <docs/software/dashboards/glass/field2d-widget:The Field2d Widget>` using the ``setTrajectory()``/``SetTrajectory()`` functions.

.. tab-set-code::

   ```java
   private final Field2d m_field = new Field2d();
   private final DrivetrainSplineTrajectory m_trajectory;

   public Robot() {
     // Create the trajectory to follow in autonomous. It is best to initialize
     // trajectories here to avoid wasting time in autonomous.
     m_trajectory =
         DrivetrainSplineTrajectoryGenerator.generate(
             new Pose2d(0, 0, Rotation2d.ZERO),
             List.of(new Translation2d(1, 1), new Translation2d(2, -1)),
             new Pose2d(3, 0, Rotation2d.ZERO),
             new TrajectoryConfig(Units.feetToMeters(3.0), Units.feetToMeters(3.0)));

     // Push the trajectory to Field2d.
     m_field.getObject("traj").setTrajectory(m_trajectory);
   }

   @Override
   public void robotPeriodic() {
     Telemetry.log("Field", m_field);
   }
   ```

   ```c++
   wpi::Field2d m_field;
   wpi::math::DrivetrainSplineTrajectory m_trajectory;

   Robot() {
     // Create the trajectory to follow in autonomous. It is best to initialize
     // trajectories here to avoid wasting time in autonomous.
     m_trajectory = wpi::math::DrivetrainSplineTrajectoryGenerator::Generate(
         wpi::math::Pose2d{0_m, 0_m, 0_deg},
         {wpi::math::Translation2d{1_m, 1_m}, wpi::math::Translation2d{2_m, -1_m}},
         wpi::math::Pose2d{3_m, 0_m, 0_deg},
         wpi::math::TrajectoryConfig(3_fps, 3_fps_sq));

     // Push the trajectory to Field2d.
     m_field.GetObject("traj")->SetTrajectory(m_trajectory);
   }

   void RobotPeriodic() override {
     wpi::telemetry::Log("Field", m_field);
   }
   ```

   ```python
   def __init__(self) -> None:
       super().__init__()
       # Create the trajectory to follow in autonomous. It is best to initialize
       # trajectories here to avoid wasting time in autonomous.
       self.trajectory = wpimath.DrivetrainSplineTrajectoryGenerator.generate(
           wpimath.Pose2d(0, 0, wpimath.Rotation2d.from_degrees(0)),
           [wpimath.Translation2d(1, 1), wpimath.Translation2d(2, -1)],
           wpimath.Pose2d(3, 0, wpimath.Rotation2d.from_degrees(0)),
           wpimath.TrajectoryConfig.from_fps(3.0, 3.0),
       )

       self.field = wpilib.Field2d()

       # Push the trajectory to Field2d.
       self.field.get_object("traj").set_trajectory(self.trajectory)

   def robotPeriodic(self) -> None:
       telemetry.log("Field", self.field)
   ```

.. todo:: The snippets above are pinned to older examples. ``robotInit()`` / ``robotInit`` was removed in 2027. Use the ``Robot()`` constructor (``__init__`` in Python) for one-time initialization. ``AutonomousInit()`` hook was renamed to ``AutonomousStart()`` in 2027;

## Viewing Trajectories with Glass

The sent trajectory can be viewed with :ref:`Glass <docs/software/dashboards/glass/index:Glass>` through the dropdown :guilabel:`NetworkTables` -> :guilabel:`Telemetry` -> :guilabel:`Field`.

.. image:: images/sent-trajectory.png
   :alt: Picture containing Field2d and the generated trajectory

## Viewing the Robot Pose in Glass

After sending the ``Field2d`` instance over NetworkTables, the :guilabel:`Field2d` widget can be added to Glass by selecting :guilabel:`NetworkTables` in the menu bar, choosing the table name that the instance was sent over, and then clicking on the :guilabel:`Field` button.

.. image:: images/select-field2d.png

Once the widget appears, you can resize and place it on the Glass workspace as you desire. Right-clicking the top of the widget will allow you to customize the name of the widget, select a custom field image, select a custom robot image, and choose the dimensions of the field and robot.

## Selecting Field Image

You can choose from an existing field layout using the :guilabel:`Image` drop-down. Or you can select a custom file by setting the :guilabel:`Image` to ``Custom`` and selecting :guilabel:`Load JSON/image...`. You can choose to either select an image file or a field image JSON file as long as the image file is in the same directory.  Choosing the JSON file will automatically import the correct location of the field in the image and the correct size of the field.

.. note:: You can retrieve the latest field image and JSON files from [here](https://github.com/wpilibsuite/allwpilib/tree/v2027.1-1.0-beta/fields/src/main/native/resources/org/wpilib/fields).

.. image:: images/field2d-options.png

## Modifying Pose Style

Poses can be customized in a plethora of ways by right clicking on the Field2d menu bar. Examples of customization are: line width, line weight, style, arrow width, arrow weight, color, etc.

.. image:: images/line-options.png
   :alt: Showcases the right click menu of field2d customization options

One usage of customizing the pose style is converting the previously shown ``traj`` pose object to a line, rather than a list of poses. Click on the :guilabel:`Style` dropdown box and select :guilabel:`Line`. You should notice an immediate change in how the trajectory looks.

.. image:: images/changing-style-line.png
   :alt: Selecting the "style" dropdown and then selecting "line".

Now, uncheck the :guilabel:`Arrows` checkbox. This will cause our trajectory to look like a nice and fluid line!

.. image:: images/unchecked-arrow-trajectory.png
   :alt: Unchecked arrows checkbox to showcase fluid line.

## Viewing Pose Data with AdvantageScope

:ref:`AdvantageScope <docs/software/dashboards/advantagescope:AdvantageScope>` is an alternative option for viewing pose data from a ``Field2d`` object, including data recorded to a log file using :ref:`WPILib data logs <docs/software/telemetry/datalog:On-Robot Telemetry Recording Into Data Logs>`. Both 2D and 3D visualizations are supported. See the documentation for the [odometry](https://docs.advantagescope.org/tab-reference/odometry) and [3D field](https://docs.advantagescope.org/tab-reference/3d-field) tabs for more details.

.. image:: images/advantagescope-field2d.png
   :alt: Screenshot of an AdvantageScope window displaying a robot and trajectory on a 3D field.
