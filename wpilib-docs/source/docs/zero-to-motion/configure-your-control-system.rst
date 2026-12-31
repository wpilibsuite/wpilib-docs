# Step 2: Configure Your Control System

Before you start, check your :doc:`Systemcore wiring <systemcore-wiring>` and finish :doc:`computer setup <set-up-your-environment>`. Have your team number ready.

## Prepare Systemcore

.. grid:: 1 1 2 2
   :gutter: 3

   .. grid-item-card:: 1. Image Systemcore
      :link: imaging-your-systemcore
      :link-type: doc

      Download the update file, connect to Systemcore, and follow the flashing instructions.

   .. grid-item-card:: 2. Open the Web Dashboard
      :link: /docs/software/systemcore-info/systemcore-web-dashboard
      :link-type: doc

      Find your team number and network settings under **Configure & Update**.

## Check Your Connections

.. tab-set::

   .. tab-item:: FRC

      For wireless operation, follow [Radio Programming](https://frcdocs.wpilib.org/en/stable/docs/zero-to-robot/step-3/radio-programming.html). Check communication in the :ref:`Driver Station status pane <docs/software/firstdriverstation/first-driver-station-introduction:Status Pane>`.

   .. tab-item:: FTC

      For robots with Motioncore, check the :ref:`Motioncore dashboard <docs/software/systemcore-info/systemcore-web-dashboard:Motioncore>` for port and encoder information. See [FTC Docs](https://ftc-docs.firstinspires.org/en/latest/) for team setup resources.

## Prepare for Programming

- **Desktop Python:** Follow :doc:`robotpy-systemcore` before deploying Python code.
- **Desktop Java and C++:** Continue to the drivetrain project in Step 3.
- **OnBot:** The desktop project instructions in Step 3 do not cover the browser editor.

If your computer can't reach Systemcore, see :doc:`/docs/networking/networking-introduction/systemcore-network-troubleshooting` before continuing.

.. button-ref:: write-and-drive/index
   :color: primary

   Continue to Step 3: Write and Drive →

.. toctree::
   :hidden:
   :maxdepth: 1

   imaging-your-systemcore
   robotpy-systemcore
   Radio Programming <https://frcdocs.wpilib.org/en/stable/docs/zero-to-robot/step-3/radio-programming.html>
