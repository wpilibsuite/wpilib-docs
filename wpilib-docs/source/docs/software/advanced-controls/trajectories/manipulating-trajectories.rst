# Manipulating Trajectories

Once a trajectory has been generated, you can retrieve information from it using certain methods. These methods will be useful when writing code to follow these trajectories.

## Getting the total duration of the trajectory

Because all trajectories have timestamps at each point, the amount of time it should take for a robot to traverse the entire trajectory is pre-determined. The ``Duration()`` (C++) / ``duration()`` (Java/Python) method can be used to determine the time it takes to traverse the trajectory.


.. tab-set-code::

   ```java
   // Get the total time of the trajectory in seconds
   double duration = trajectory.duration();
   ```

   ```c++
   // Get the total time of the trajectory
   wpi::units::second_t duration = trajectory.Duration();
   ```

   ```python
   # Get the total time of the trajectory
   duration = trajectory.duration()
   ```

## Sampling the trajectory

The trajectory can be sampled at various timesteps to get the pose, velocity, and acceleration at that point. The ``SampleAt(wpi::units::second_t time)`` (C++) / ``sampleAt(double time)`` (Java) / ``sample_at(time)`` (Python) method can be used to sample the trajectory at any timestep. The parameter refers to the amount of time passed since 0 seconds (the starting point of the trajectory). This method returns a ``Trajectory::Sample`` with information about that sample point.

.. tab-set-code::

   ```java
   // Sample the trajectory at 1.2 seconds. This represents where the robot
   // should be after 1.2 seconds of traversal.
   DrivetrainSplineSample point = trajectory.sampleAt(1.2);
   ```

   ```c++
   // Sample the trajectory at 1.2 seconds. This represents where the robot
   // should be after 1.2 seconds of traversal.
   wpi::math::DrivetrainSplineSample point = trajectory.SampleAt(1.2_s);
   ```

   ```python
   # Sample the trajectory at 1.2 seconds. This represents where the robot
   # should be after 1.2 seconds of traversal.
   point = trajectory.sample_at(1.2)
   ```

The ``DrivetrainSplineSample`` class has several pieces of information about the sample point:

* ``time``: The time elapsed from the beginning of the trajectory up to the sample point.
* ``pose``: The pose (x, y, heading) at the sample point.
* ``velocity``: The chassis velocities (``vx``, ``vy``, and angular velocity ``omega``) at the sample point.
* ``acceleration``: The chassis accelerations at the sample point.
* ``curvature``: The curvature (rate of change of heading with respect to distance along the trajectory) at the sample point.

The ``forwardVelocity()`` (Java) / ``ForwardVelocity()`` (C++) / ``forward_velocity()`` (Python) and matching ``forwardAcceleration()`` methods return the velocity and acceleration along the path.

## Getting all states of the trajectory (advanced)

A more advanced user can get a list of all samples of the trajectory by calling the ``Samples()`` (C++) / ``getSamples()`` (Java) / ``samples()`` (Python) method. Each sample represents a point on the trajectory. :ref:`When the trajectory is created <docs/software/advanced-controls/trajectories/trajectory-generation:Generating the trajectory>` using the ``DrivetrainSplineTrajectoryGenerator::Generate(...)`` method, a list of trajectory samples is created. When the user samples the trajectory at a particular timestep, a new sample point is interpolated between two existing samples in the list.
