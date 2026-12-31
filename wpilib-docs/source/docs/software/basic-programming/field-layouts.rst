.. include:: <isonum.txt>

# Field Layouts

WPILib includes the size of the field for current and past games. For *FIRST*\ |reg| Robotics Competition games since 2022, it also includes the position of each AprilTag. Use them to find where a tag is on the field, instead of typing the numbers into your code.

.. note:: In 2026, AprilTag layouts (``AprilTagFieldLayout``) were separate from field layouts. For 2027, they are combined into ``Field``.

## Loading a Field

Each field has an entry in the ``Fields`` enum in Java, or ``FieldId`` in C++ and Python. Some games have more than one entry because the AprilTags are in slightly different places on the welded field and the AndyMark field. Use the one that matches the field at your event.

.. tab-set-code::

   ```java
   Field field = Field.loadField(Fields.FRC_2026_REBUILT_WELDED);
   ```

   ```c++
   wpi::fields::Field field = wpi::fields::GetField(wpi::fields::FieldId::FRC_2026_REBUILT_WELDED);
   ```

   ```python
   import robotpy_fields
   field = robotpy_fields.get_field(robotpy_fields.FieldId.FRC_2026_REBUILT_WELDED)
   ```

In Java and C++, this is included in every robot project. In Python, add ``robotpy-fields`` to ``requires`` in :doc:`pyproject.toml </docs/software/python/pyproject_toml>`.

``getFieldLength()`` and ``getFieldWidth()`` (Java), ``GetLength()`` and ``GetWidth()`` (C++) or ``get_length()`` and ``get_width()`` (Python) return the size of the field in meters.

## Finding an AprilTag

``getTagPose()`` returns the position of the center of a tag. There is no pose if the field doesn't have a tag with that ID, so check before you use it:

.. tab-set-code::

   ```java
   Optional<Pose3d> tagPose = field.getTagPose(1);
   if (tagPose.isPresent()) {
     Pose2d target = tagPose.get().toPose2d();
   }
   ```

   ```c++
   std::optional<wpi::math::Pose3d> tagPose = field.GetTagPose(1);
   if (tagPose) {
     wpi::math::Pose2d target = tagPose->ToPose2d();
   }
   ```

   ```python
   tag_pose = field.get_tag_pose(1)
   if tag_pose is not None:
       target = tag_pose.to_pose2d()
   ```

Tag positions use WPILib's field coordinates: the origin is at the center of the field, and +X points toward the blue alliance wall. An angle of 0 means the tag faces the blue alliance wall. These are the same for both alliances. See :ref:`docs/software/basic-programming/coordinate-system:Field-centered origin`.

.. warning:: If you use a vision library with its own copy of the field layout, make sure that it uses the same coordinates.

## Using Your Own Field Layout

You can also load a field layout from a JSON file, such as one from :doc:`WPIcal </docs/software/wpilib-tools/wpical/index>`. Put the file in your project's :doc:`deploy directory </docs/software/basic-programming/deploy-directory>`. This example loads a file named ``practice-field.json``:

.. tab-set-code::

   ```java
   Path path = Filesystem.getDeployDirectory().toPath().resolve("practice-field.json");
   try {
     field = Field.loadFromFile(path);
   } catch (IOException e) {
     DriverStationErrors.reportError("Could not load " + path, e.getStackTrace());
   }
   ```

   ```c++
   wpi::fields::Field field{wpi::filesystem::GetDeployDirectory() + "/practice-field.json"};
   ```

   ```python
   import os
   field = robotpy_fields.Field(os.path.join(wpilib.get_deploy_directory(), "practice-field.json"))
   ```

.. warning:: Layout files made for 2026 or earlier can't be loaded, and will crash your robot code. The file format and the field coordinates both changed for 2027. Run the 2027 version of WPIcal to make a new file.
