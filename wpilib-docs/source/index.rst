.. WPILib Documentation master file, created by
   sphinx-quickstart on Fri Apr  5 23:28:43 2019.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

.. include:: <isonum.txt>

.. meta::
   :google-site-verification: POR_nG8b56eXGxmUIutST7jcA_Vl58ypSdJTzJ1g0zg

# WPILib Documentation

Welcome to the WPILib Documentation! This site contains everything you need to know for programming an FRC or FTC robot using WPILib!

Community translations can be found in a variety of languages in the menu towards the bottom-right of the screen.

.. rubric:: Find the Right Documentation

.. grid:: 1 1 3 3
   :gutter: 3

   .. grid-item-card:: FTC Docs: Hardware and Setup
      :link: https://ftc-docs.firstinspires.org/en/latest/
      :link-type: url
      :class-card: sw-card-ftc

      Find FTC assembly and wiring guides, plus setup and programming help
      for the REV control system. For Systemcore programming, use WPILib docs.

      .. card-footer::

         Browse FTC Docs →

   .. grid-item-card:: FRC Docs: Team, Hardware, and Vendor Resources
      :link: https://frcdocs.wpilib.org/
      :link-type: url
      :class-card: sw-card-frc

      Find FRC hardware guides, assembly and wiring instructions, vendor
      links, and team resources.

      .. card-footer::

         Browse FRC Docs →

   .. grid-item-card:: WPILib: Systemcore and Robot Programming
      :class-card: sw-card-shared

      Set up Systemcore, write robot code, and learn how to test and debug it.

      .. card-footer::

         **You are here.**

.. grid:: 1 2 2 2
   :gutter: 3

   .. grid-item-card::
      :class-header: sd-bg-success sd-text-white

      .. card-header::

         **Returning Teams**

      If you are a returning team, please check out the overview of changes for 2027, known issues, and quick start guide for updating.

      .. card-footer::

         .. button-ref:: /docs/yearly-overview/yearly-changelog
            :color: primary
            :shadow:
            :align: center
            :expand:
            :class: mb-1
            :outline:

            Changelog

         .. button-ref:: /docs/yearly-overview/known-issues
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Known Issues

         .. button-ref:: /docs/yearly-overview/returning-quickstart
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Quick Start

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Robot to Motion**

      Set up Systemcore and prepare it to run robot code.

      .. card-footer::

         .. button-ref:: /docs/zero-to-motion/index
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Robot to Motion

.. grid:: 1 2 2 2
   :gutter: 3

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Software Overview**

      An overview of the software components and tools available to teams.

      .. card-footer::

         .. button-ref:: /docs/controls-overviews/control-system-software
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Go to Software Overview

.. grid:: 1 2 3 3
   :gutter: 3

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Programming Basics**

      Documentation that is useful throughout a team's programming process.

      .. card-footer::

         .. button-ref:: stubs/programming-basics-stub
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View articles

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Advanced Programming**

      Documentation that is suited toward veteran teams. This includes content such as Path Planning and Kinematics.

      .. card-footer::

         .. button-ref:: stubs/advanced-programming-stub
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View articles

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Romi and XRP Robots**

      The Romi and XRP robots are low-cost platforms for practicing WPILib programming.

      .. card-footer::

         .. button-ref:: docs/romi-robot/index
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View Romi articles

         .. button-ref:: docs/xrp-robot/index
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View XRP articles

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **API Documentation**

      Java, C++, and Python class documentation.

      .. button-link:: https://github.wpilib.org/allwpilib/docs/2027/java/index.html
         :color: primary
         :shadow:
         :align: center
         :expand:
         :outline:

         Java

      .. button-link:: https://github.wpilib.org/allwpilib/docs/2027/cpp/index.html
         :color: primary
         :shadow:
         :align: center
         :expand:
         :outline:

         C++

      .. button-link:: https://robotpy.readthedocs.io/projects/robotpy/en/stable/
         :color: primary
         :shadow:
         :align: center
         :expand:
         :outline:

         Python

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Software Tools**

      Essential tooling such as FIRST Driver Station, Dashboards, Systemcore information, and more.

      .. card-footer::

         .. button-ref:: stubs/software-tools-stub
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View articles

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Example Projects**

      This section showcases the available example projects that teams can reference in VS Code.

      .. card-footer::

         .. button-ref:: docs/software/examples-tutorials/wpilib-examples
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View articles

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **3rd Party libraries**

      Tutorial on adding 3rd party libraries such as CTRE and REV to your robot project.

      .. card-footer::

         .. button-ref:: docs/software/vscode-overview/3rd-party-libraries
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View article

.. toctree::
   :maxdepth: 1
   :titlesonly:
   :caption: Robot to Motion
   :hidden:

   docs/zero-to-motion/index
   docs/zero-to-motion/new-to-wpilib
   Returning This Season <docs/yearly-overview/returning-quickstart>
   FRC Build and Wiring <https://frcdocs.wpilib.org/en/stable/docs/zero-to-robot/step-1/index.html>

.. toctree::
   :maxdepth: 1
   :caption: Control System Overviews
   :hidden:

   docs/controls-overviews/control-system-software

.. toctree::
   :maxdepth: 1
   :caption: Programming Basics
   :hidden:

   docs/software/what-is-wpilib
   docs/yearly-overview/index
   docs/software/vscode-overview/index
   docs/software/dashboards/index
   docs/software/telemetry/index
   docs/software/python/index
   docs/software/hardware-apis/index
   docs/software/can-devices/index
   docs/software/basic-programming/index
   docs/software/support/support-resources
   docs/software/frc-glossary

.. toctree::
   :maxdepth: 1
   :caption: API Docs
   :hidden:

   WPILib Java API Docs <https://github.wpilib.org/allwpilib/docs/2027/java/index.html>
   WPILib C++ API Docs <https://github.wpilib.org/allwpilib/docs/2027/cpp/index.html>
   WPILib Python API Docs <https://robotpy.readthedocs.io/projects/robotpy/en/stable/>

.. toctree::
   :maxdepth: 1
   :caption: Software Tools
   :hidden:

   docs/software/firstdriverstation/index
   docs/software/wpilib-tools/robot-simulation/index
   docs/software/wpilib-tools/outlineviewer/index
   docs/software/wpilib-tools/wpical/index

.. toctree::
   :maxdepth: 1
   :caption: Advanced Programming
   :hidden:

   docs/software/vision-processing/index
   docs/software/commandbased/index
   docs/software/kinematics-and-odometry/index
   docs/software/networktables/index
   docs/software/pathplanning/index
   docs/software/systemcore-info/index
   docs/software/advanced-gradlerio/index
   docs/software/advanced-controls/index
   docs/software/convenience-features/index

.. toctree::
   :maxdepth: 1
   :caption: Examples and Tutorials
   :hidden:

   docs/software/examples-tutorials/wpilib-examples
   docs/software/examples-tutorials/third-party-examples

.. toctree::
   :maxdepth: 1
   :caption: Romi and XRP Support
   :hidden:

   docs/romi-robot/index
   docs/xrp-robot/index

.. toctree::
   :maxdepth: 1
   :caption: Robot Networking
   :hidden:

   docs/networking/networking-introduction/index
   docs/networking/networking-utilities/index

.. toctree::
   :maxdepth: 1
   :caption: Contributing
   :hidden:

   docs/contributing/wpilib-docs/index
   docs/contributing/wpilib/index

.. toctree::
   :maxdepth: 1
   :caption: Legal
   :hidden:

   docs/legal/privacy-policy

.. toctree::
   :maxdepth: 1
   :caption: Issues
   :hidden:

   Report a Documentation Issue <https://github.com/wpilibsuite/wpilib-docs/issues>

