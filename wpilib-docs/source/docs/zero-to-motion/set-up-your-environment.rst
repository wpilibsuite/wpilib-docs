# Step 1: Set Up Your Environment

Choose where you'll write robot code. If you're on an FRC team, also set up the computer you'll use to drive the robot.

## Choose Your Programming Environment

.. grid:: 1 1 2 2
   :gutter: 3

   .. grid-item-card:: OnBot
      :link: onbot-setup
      :link-type: ref

      Write code in a browser. See what to prepare before configuring Systemcore.

      .. card-footer::

         Prepare for OnBot →

   .. grid-item-card:: Desktop
      :link: desktop-setup
      :link-type: ref

      Install development tools on your computer for Java, C++, or Python.

      .. card-footer::

         Choose your language →

.. _onbot-setup:

## OnBot

Skip the desktop installation section. FRC teams should first set up the :ref:`environment-driver-station`.

For both FRC and FTC, continue to :doc:`configure-your-control-system` for Systemcore imaging. This guide does not yet cover opening the OnBot editor.

.. _desktop-setup:

## Desktop

Installing offline or on several computers? Start with :doc:`offline-installation-preparations`.

.. tab-set::

   .. tab-item:: Java and C++

      Check the :ref:`system requirements <docs/zero-to-motion/wpilib-setup:Prerequisites>`, then follow the :doc:`wpilib-setup` to install VS Code and the WPILib tools.

   .. tab-item:: Python

      1. Follow the :doc:`wpilib-setup`. Choose the full installation for VS Code or the tools-only installation for dashboards.
      2. Check the :ref:`Python requirements <docs/zero-to-motion/python-setup:Prerequisites>` and follow the :doc:`python-setup` to install RobotPy.

.. _environment-driver-station:

## FRC Driver Station

For either programming environment, follow [Installing the FIRST Driver Station](https://frcdocs.wpilib.org/en/stable/docs/zero-to-robot/step-2/first-driver-station-installation.html) on the computer you'll use to drive the robot.

## Ready to Configure Your Control System?

- **Desktop teams:** Complete the :ref:`post-installation steps <docs/zero-to-motion/wpilib-setup:Post-Installation>` for your operating system. If the installer fails, see :ref:`installation troubleshooting <docs/zero-to-motion/wpilib-setup:Troubleshooting>`.
- **FRC teams:** Open the :doc:`FIRST Driver Station </docs/software/firstdriverstation/first-driver-station-introduction>` and check that you can see its controls.

.. button-ref:: configure-your-control-system
   :color: primary

   Continue to Step 2: Configure Your Control System →

.. toctree::
   :maxdepth: 1
   :hidden:

   offline-installation-preparations
   FIRST Driver Station Installation <https://frcdocs.wpilib.org/en/stable/docs/zero-to-robot/step-2/first-driver-station-installation.html>
   wpilib-setup
   python-setup
