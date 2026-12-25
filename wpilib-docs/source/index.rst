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

   .. grid-item-card:: FTC Docs: Team, Hardware and Setup Resources
      :link: https://ftc-docs.firstinspires.org/en/latest/
      :link-type: url
      :class-card: sw-card-ftc

      Find FTC assembly and wiring guides, plus setup and programming help
      for the REV control system. For Systemcore programming, use WPILib docs.

      .. card-footer::

         Browse FTC Docs →

   .. grid-item-card:: FRC Docs: Team, Hardware, and Vendor Resources
      :link: https://frcdocs.wpilib.org/en/latest/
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

         .. button-ref:: /docs/getting-started/yearly-overview/yearly-changelog
            :color: primary
            :shadow:
            :align: center
            :expand:
            :class: mb-1
            :outline:

            Changelog

         .. button-ref:: /docs/getting-started/yearly-overview/known-issues
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Known Issues

         .. button-ref:: /docs/getting-started/yearly-overview/returning-quickstart
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Quick Start

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Zero to Motion**

      Set up Systemcore and prepare it to run robot code.

      .. card-footer::

         .. button-ref:: /docs/getting-started/zero-to-motion/index
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Zero to Motion

.. grid:: 1 2 2 2
   :gutter: 3

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Software Overview**

      An overview of the software components and tools available to teams.

      .. card-footer::

         .. button-ref:: /docs/getting-started/software-overview
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Go to Software Overview

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Systemcore and Networking**

      Systemcore platform details, Smart I/O, web dashboard, SSH/SFTP, and robot networking.

      .. card-footer::

         .. button-ref:: /docs/systemcore/index
            :color: primary
            :shadow:
            :align: center
            :expand:
            :class: mb-1
            :outline:

            Systemcore

         .. button-ref:: /docs/systemcore/networking/networking-introduction/index
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            Networking

.. grid:: 1 2 3 3
   :gutter: 3

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Robot Programming**

      VS Code, basic programming, Python, hardware APIs, CAN, command-based, and NetworkTables.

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

         **Tools and Telemetry**

      FIRST Driver Station, dashboards, telemetry, simulation, OutlineViewer, WPIcal, and build tooling.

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

         **Controls and Autonomous**

      Advanced controls, system identification, kinematics, odometry, and path planning.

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

         **Vision Processing**

      Camera streaming, Systemcore vision, AprilTags, and coprocessor vision guides.

      .. card-footer::

         .. button-ref:: docs/vision/index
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

         .. button-ref:: docs/platforms/romi-robot/index
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View Romi articles

         .. button-ref:: docs/platforms/xrp-robot/index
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

.. grid:: 1 2 2 2
   :gutter: 3

   .. grid-item-card::
      :class-header: sd-bg-info sd-text-white

      .. card-header::

         **Example Projects**

      This section showcases the available example projects that teams can reference in VS Code.

      .. card-footer::

         .. button-ref:: docs/programming/examples-tutorials/wpilib-examples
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

         .. button-ref:: docs/programming/vscode-overview/3rd-party-libraries
            :color: primary
            :shadow:
            :align: center
            :expand:
            :outline:

            View article

.. toctree::
   :maxdepth: 1
   :titlesonly:
   :caption: Getting Started
   :hidden:

   docs/getting-started/zero-to-motion/index
   docs/getting-started/what-is-wpilib
   docs/getting-started/software-overview
   docs/getting-started/yearly-overview/index

.. toctree::
   :maxdepth: 1
   :caption: Systemcore and Networking
   :hidden:

   docs/systemcore/index
   docs/systemcore/networking/networking-introduction/index
   docs/systemcore/networking/networking-utilities/index

.. toctree::
   :maxdepth: 1
   :caption: Robot Programming
   :hidden:

   docs/programming/vscode-overview/index
   docs/programming/basic-programming/index
   docs/programming/python/index
   docs/programming/hardware-apis/index
   docs/programming/can-devices/index
   docs/programming/commandbased/index
   docs/programming/networktables/index
   docs/programming/examples-tutorials/wpilib-examples
   docs/programming/examples-tutorials/third-party-examples

.. toctree::
   :maxdepth: 1
   :caption: Tools and Telemetry
   :hidden:

   docs/tools/firstdriverstation/index
   docs/tools/dashboards/index
   docs/tools/telemetry/index
   docs/tools/robot-simulation/index
   docs/tools/outlineviewer/index
   docs/tools/wpical/index
   Gradle and Build Tooling <docs/tools/gradle-and-build/index>

.. toctree::
   :maxdepth: 1
   :caption: Controls and Autonomous
   :hidden:

   docs/controls/advanced-controls/index
   docs/controls/kinematics-and-odometry/index
   docs/controls/pathplanning/index

.. toctree::
   :maxdepth: 1
   :caption: Vision
   :hidden:

   docs/vision/index

.. toctree::
   :maxdepth: 1
   :caption: Practice Platforms
   :hidden:

   docs/platforms/romi-robot/index
   docs/platforms/xrp-robot/index

.. toctree::
   :maxdepth: 1
   :caption: Reference
   :hidden:

   Glossary <docs/reference/glossary>
   docs/reference/support-resources
   WPILib Java API Docs <https://github.wpilib.org/allwpilib/docs/2027/java/index.html>
   WPILib C++ API Docs <https://github.wpilib.org/allwpilib/docs/2027/cpp/index.html>
   WPILib Python API Docs <https://robotpy.readthedocs.io/projects/robotpy/en/stable/>
   docs/reference/contributing/wpilib-docs/index
   docs/reference/contributing/wpilib/index
   docs/reference/legal/privacy-policy
   Report a Documentation Issue <https://github.com/wpilibsuite/wpilib-docs/issues>

