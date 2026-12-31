.. include:: <isonum.txt>

# What Are AprilTags?

.. image:: images/apriltagrobots_overlay.jpg
   :alt: A demonstration of AprilTag fiducial targets attached to generic robots.

AprilTags are a system of visual tags developed by researchers at the University of Michigan to provide low overhead, high accuracy localization for many different applications.

Additional information about the tag system and its creators [can be found on their website](https://april.eecs.umich.edu/software/apriltag). This document attempts to summarize the content for *FIRST*\ |reg| robotics related purposes.

## Application to *FIRST* Robotics

In the context of *FIRST* robotics, AprilTags are useful for helping your robot know where it is at on the field, so it can align itself to some goal position.

AprilTags have been in development since 2011, and have been refined over the years to increase the robustness and speed of detection.

Starting in 2023, FIRST is providing a number of tags, scattered throughout the field, each at a known :term:`pose`.

.. collapse:: What is the 36h11 family?

   The AprilTag library implementation defines standards on how sets of tags should be designed. Some of the possible tag families [are described here](https://www.ssontech.com/docs/SynthEyesUM_files/Choosing_an_AprilTag.html).

   Starting from 2024, FIRST has chosen the 36h11 family. This family of tags is made of a 6x6 grid of pixels, each representing one bit of information. An additional black and white border must be present around the outside of the bits.

   While a 6x6 grid has :math:`2^{36} = 68,719,476,736` possible bit patterns, only 587 are used as tags. These are chosen to:

   1. Be robust against some bit flips (IE, issues where a bit has its color incorrectly identified).
   2. Not involve "simple" geometric patterns likely to be found on things which are not tags. (IE, squares, stripes, etc.)
   3. Ensure the geometric pattern is asymmetric enough that you can always figure out which way is up.


All tags will be printed such that the tag's main "body" is 6.5 inches in length.

.. image:: images/tag_size.png
   :alt: Diagram showing the dimensions of a FIRST Robotics Competition AprilTag fiducial target.


For home usage, tag files may be printed off and placed around your practice area. Mount them to a rigid backing material to ensure the tag stays flat, as the processing algorithm assumes the tags are flat.

## Software Support

WPILib's AprilTag support is provided by the AprilTag vendordep, which is built from the [upstream AprilTag library](https://github.com/AprilRobotics/apriltag). The vendordep adds:

1. Builds for common robot targets, including Systemcore and coprocessors such as the Raspberry Pi.
2. Java Native Interface (JNI) support to allow invoking its functionality from Java
3. Gradle & Maven publishing support

## Processing Technique

While most teams should not have to implement their own code to identify AprilTags in a camera image, it is useful to know the basics of how the underlying libraries function.

.. tab-set::

   .. tab-item:: Original Image

      .. image:: images/orig_img.png
         :alt: Original, unprocessed image

      An image from a camera is simply an array of values, corresponding to the color and brightness of each pixel.

   .. tab-item:: Remove Colors

      .. image:: images/bw_img.png
         :alt: Image converted to be grey-scale

      The first step is to convert the image to a grey-scale (brightness-only) image. Color information is not needed to detect the black-and-white tags.

   .. tab-item:: Decimate

      .. image:: images/decimate.png
         :alt: Image converted to a lower resolution

      The next step is to convert the image to a lower resolution. Working with fewer pixels helps the algorithm work faster. The full-resolution image will be used later to refine early estimates.

   .. tab-item:: Adaptive Threshold

      .. image:: images/adaptive_threshold.png
         :alt: Image with adaptive threshold algorithm applied


      An adaptive threshold algorithm is run to classify each pixel as "definitely light", "definitely dark", or "not sure".

      The threshold is calculated by looking at the pixel's brightness, compared to a small neighborhood of pixels around it.

   .. tab-item:: Segmentation

      .. image:: images/segmentation.png
         :alt: Adaptive thresholded image, but with clusters of similar pixels grouped together

      Next, the known pixels are clumped together. Any clumps which are too small to reasonably be a meaningful part of a tag are discarded.

   .. tab-item:: Quad Detection

      .. image:: images/detected_quads.png
         :alt: Image with quadrilateral areas identified and marked

      An algorithm for fitting a quadrilateral to each clump is now run:

      * Identify likely "corner" candidates by pixels which are outliers in both dimensions.
      * Iterate through all possible combinations of corners, evaluating the fit each time
      * Pick the best-fit quadrilateral

      Given the set of all quadrilaterals, identify a subset of quadrilaterals which is likely a tag.

      A single large exterior quadrilateral with many interior quadrilaterals is likely a good candidate.

      If all has gone well so far, we are left with a four-sided region of pixels that is likely a valid tag.

   .. tab-item:: Decode ID

      .. image:: images/decode_id.png
         :alt: Image with AprilTag data decoded into a target identification number.


      Now that we have one or more regions of pixels which we believe to be a valid AprilTag, we need to identify which tag we are looking at. This is done by "decoding" the pattern of light and dark squares on the inside.

      * Calculate the expected interior pixel coordinates where the center of each bit should be
      * Mark each location as "1" or "0" by comparing the pixel intensity to a threshold
      * Find the tag ID which most closely matches what was seen in the image, allowing for one or two bit errors.

      It is possible there is no valid tag ID which matches the suspect tag. In this case, the decoding process stops.

   .. tab-item:: Fit External Quad

      .. image:: images/fit_ext_quad.png
         :alt: External quadrilateral fitting process applied to each target

      Now that we have a tag ID for the region of pixels, we need to do something useful with it.

      For most robot applications, we care about knowing the precise location of the corners of the tag, or its center. In both cases, we expect the resolution-lowering operation we did at the beginning to have distorted the image, and we want to undo those effects.

      The algorithm to do this is:

      * Use the detected tag location to define a region of interest in the original-resolution image
      * Calculate the :term:`gradient` at pre-defined points in the region of interest to detect where the image most sharply transitions between black to white
      * Use these gradient measurements to rapidly re-fit an exterior quadrilateral at full resolution
      * Use geometry to calculate the exact center of the re-fit quadrilateral

      Note that this step is optional, and can be skipped for faster image processing. However, skipping it can induce significant errors into your robot's behavior, depending on how you are using the tag outputs.


## Usage

### 2D Alignment

A simple strategy for using targets is to move the robot until the target is centered in the image. Assuming the field and robot are constructed such that the gamepiece, scoring location, vision target, and camera are all aligned, this method should provide a straightforward method to automatically align the robot to the scoring position.

Using a camera, identify the *centroid* of the AprilTags in view. If the tag's ID is correct, apply drivetrain commands to rotate the robot left or right until the tag is centered in the camera image.

This method does not require calibrating the camera or performing the homography step.


### 3D Alignment

.. image:: images/homography.png

A more advanced usage of AprilTags is to use their corner locations to help perform :term:`pose estimation`.

Each image is searched for AprilTags using the algorithm described on this page. Using assumptions about how the camera's lens distorts the 3d world onto the 2d array of pixels in the camera, an estimate of the camera's position relative to the tag is calculated. A good camera calibration is required for the assumptions about its lens behavior to be accurate.

The tag's ID is also decoded from the image. Given each tag's ID, the position of the tag on the field can be looked up, for example with ``getTagPose()`` on a :doc:`field layout </docs/software/basic-programming/field-layouts>`.

Knowing the position of the tag on the field, and the position of the camera relative to the tag, the 3D geometry classes can be used to estimate the position of the camera on the field.

If the camera's position on the robot is known, the robot's position on the field can also be estimated.

These estimates can be incorporated into the WPILib pose estimation classes.

WPILib's ``AprilTagPoseEstimator`` performs the first step: given the tag size and the camera's focal lengths and center point (from camera calibration), it estimates the tag's position relative to the camera from each detection. The [AprilTagsVision snippet](https://github.com/wpilibsuite/allwpilib/tree/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/apriltagsvision) shows this in a full vision thread:

.. tab-set-code::

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/apriltagsvision/Robot.java
      :language: java
      :lines: 48-53, 127-128

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/AprilTagsVision/cpp/Robot.cpp
      :language: c++
      :lines: 61-69, 145-146

   .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/robotpyExamples/snippets/AprilTagsVision/vision.py
      :language: python
      :lines: 30-39, 131-132

## 2D to 3D Ambiguity

The process of translating the four known corners of the target in the image (two-dimensional) into a real-world position relative to the camera (three-dimensional) is inherently ambiguous. That is to say, there are multiple real-world positions that result in the target corners ending up in the same spot in the camera image.

Humans can often use lighting or background clues to understand how objects are oriented in space. However, computers do not have this benefit. They can be tricked by similar-looking targets:

.. image:: images/planar_ambiguity1_base.png
   :alt: First optical illusion example of planar ambiguity
   :width: 45 %

.. image:: images/planar_ambiguity1.png
   :alt: First optical illusion example of planar ambiguity
   :width: 45 %

.. image:: images/planar_ambiguity2.png
   :alt: Second optical illusion example of planar ambiguity
   :width: 45 %

.. image:: images/planar_ambiguity3.png
   :alt: Third optical illusion example of planar ambiguity
   :width: 45 %

Resolving which position is "correct" can be done in a few different ways:

1. Use your :term:`odometry` history from all sensors to pick the pose closest to where you expect the robot to be.
2. Reject poses which are very unlikely (ex: outside the field perimeter, or up in the air)
3. Ignore pose estimates which are very close together (and hard to differentiate)
4. Use multiple cameras to look at the same target, such that at least one camera can generate a good pose estimate
5. Look at many targets at once, using each to generate multiple pose estimates. Discard the outlying estimates, use the ones which are tightly clustered together.

## Adjustable Parameters

``Decimation factor`` impacts how much the image is down-sampled before processing. Increasing it will increase detection speed, at the cost of not being able to see tags which are far away.

``Blur`` applies smoothing to the input image to decrease noise, which increases speed when fitting quads to pixels, at the cost of precision. For most good cameras, this may be left at zero.

``Threads`` changes the number of parallel threads which the algorithm uses to process the image. Certain steps may be sped up by allowing multithreading. In general, you want this to be approximately equal to the number of physical cores in your CPU, minus the number of cores which will be used for other processing tasks.

Detailed information about the tunable parameters [can be found here](https://github.com/AprilRobotics/apriltag/wiki/AprilTag-User-Guide#tuning-the-detector-parameters).

## Further Learning

The three major versions of AprilTags are described in three academic papers. It's recommended to read them in order, as each builds upon the previous:

* :download:`AprilTags v1 <files/olson2011tags.pdf>`
* :download:`AprilTags v2 <files/wang2016iros.pdf>`
* :download:`AprilTags v3 <files/krogius2019iros.pdf>`
* :download:`Pose Ambiguity <files/mmsp2014_spe.pdf>`

