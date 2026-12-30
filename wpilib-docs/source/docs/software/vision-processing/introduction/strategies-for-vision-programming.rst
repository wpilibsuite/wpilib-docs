.. include:: <isonum.txt>

# Strategies for Vision Programming

Using computer vision is a great way of making your robot be responsive to the elements on the field and make it much more autonomous. Often in FRC\ |reg| games there are bonus points for autonomously shooting balls or other game pieces into goals or navigating to locations on the field. Computer vision is a great way of solving many of these problems. And if you have autonomous code that can do the challenge, then it can be used during the teleop period as well to help the human drivers.

There are many options for choosing the components for vision processing and where the vision program should run. WPILib and associated tools support a number of options and give teams a lot of flexibility to decide what to do. This article will attempt to give you some insight into many of the choices and tradeoffs that are available.

.. image:: diagrams/vision-workflows.drawio.svg
   :alt: Different vision workflows in FRC.

## OpenCV Computer Vision Library

**OpenCV** is an open source computer vision library that is widely used throughout academia and industry. It has support from hardware manufacturers providing GPU accelerated processing, it has bindings for a number of languages including C++, Java, and Python. It is also well documented with many web sites, books, videos, and training courses so there are lots of resources available to help learn how to use it. The CameraServer vendordep includes the OpenCV libraries for C++ and Java, there is support in the library for capturing, processing, and viewing video, and tools to help you create your vision algorithms. For more information about OpenCV see https://opencv.org.

## Vision Code on Systemcore

.. image:: diagrams/vision-code-on-systemcore.drawio.svg
   :alt: The chain from a USB Webcam to Systemcore to the VH-109 radio over a video stream to the driver station computer.

Vision code can be embedded into the main robot program on Systemcore. Building and running the vision code is straightforward because it is built and deployed along with the robot program. The vision code can be written in C++, Java, or Python. Systemcore can usually process one or two cameras alongside the robot program, but more cameras or higher resolutions may reduce vision performance. When using the built-in Limelight vision software, the robot program always takes priority over vision processing. Watch camera frame rates as you develop your code, and lower the resolution, increase decimation, or use fewer cameras if needed to keep the frame rate you want.

In this approach, the vision code simply produces results that the robot code directly uses. Be careful about synchronization issues when writing robot code that is getting values from a vision thread. The VisionRunner class in WPILib makes this easier.

Using functions provided by the CameraServer class, the video stream can be sent to dashboards such as Elastic so operators can see what the camera sees. In addition, annotations can be added to the images using OpenCV commands so targets or other interesting objects can be identified in the dashboard view.

## Vision Code on DS Computer

.. image:: diagrams/vision-code-on-ds-computer.drawio.svg
   :alt: Same as the above diagram but the Driver Station computer must process that video and send NetworkTables updates back to Systemcore.

When vision code is running on the DS computer, the video is streamed back to the Driver Station laptop for processing. You can write your own vision program using a language of your choosing. Python makes a good choice since there is a native NetworkTables implementation and the OpenCV bindings are very good.

After the images are processed, the key values such as the target position, distance, or anything else you need can be sent back to the robot with NetworkTables. This approach generally has higher latency, as delay is added due to the images needing to be sent to the laptop. Bandwidth limitations also limit the maximum resolution and FPS of the images used for processing.

The video stream can be displayed on a dashboard such as :doc:`/docs/software/dashboards/elastic`.

## Vision Code on Coprocessor

.. image:: diagrams/vision-code-on-a-coprocessor.drawio.svg
   :alt: Coprocessor is on same network as Systemcore so it offloads the compute without having the latency of going to the Driver Station and back.

Coprocessors such as the Raspberry Pi are ideal for supporting vision code (see :ref:`docs/software/vision-processing/wpilibpi/using-the-raspberry-pi-for-frc:Using the Raspberry Pi for FRC`). The advantage is that they can run full speed and not interfere with the robot program. In this case, the camera is probably connected to the coprocessor or (in the case of Ethernet cameras) an Ethernet switch on the robot. The program can be written in any language; Python is a good choice because of its simple bindings to OpenCV and NetworkTables. Some teams have used high performance vision coprocessors such as the Nvidia Jetson for fastest speed and highest resolution, although this approach generally requires advanced Linux and programming knowledge.

This approach takes a bit more programming expertise as well as a small amount of additional weight, but otherwise it brings the best of both worlds compared to the other two approaches, as the coprocessor doesn't share a processor with the robot program and the image processing can be performed with minimal latency or bandwidth use.

Data can be sent from the vision program on the coprocessor to the robot using NetworkTables or a private protocol over a network or serial connection.

## Camera Options

There are a number of camera options supported by WPILib. Cameras have a number of parameters that affect operation; for example, frame rate and image resolution affect the quality of the received images, but when set too high impact processing time and, if sent to the driver station, may exceed the available bandwidth on the field.

The CameraServer class in C++ and Java is used to interface with cameras connected to the robot. It retrieves frames for local processing through a Source object and sends the stream to your driver station for viewing or processing there.
