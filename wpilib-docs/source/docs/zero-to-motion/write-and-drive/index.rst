# Step 3: Write and Drive

This walkthrough covers a desktop WPILib drivetrain project and testing with the FIRST Driver Station. Start with :doc:`../configure-your-control-system` if you still need to connect to Systemcore.

## Create Your Drivetrain Project

Read the :doc:`example's hardware requirements <creating-test-drivetrain-program-cpp-java-python>` first. Check whether your motor controllers require :doc:`vendor libraries </docs/software/vscode-overview/3rd-party-libraries>`.

.. grid:: 1 1 2 2
   :gutter: 3

   .. grid-item-card:: Java and C++
      :link: create_java_cpp_project
      :link-type: ref

      Create a project in VS Code using the WPILib Command Palette.

   .. grid-item-card:: Python
      :link: create_python_project
      :link-type: ref

      Follow the Python project instructions for the drivetrain example.

.. note:: **Using OnBot?** This guide does not yet include a browser-based drivetrain example. The project links above are for desktop development.

## Deploy and Test

1. Follow the :ref:`drivetrain example <docs/zero-to-motion/write-and-drive/creating-test-drivetrain-program-cpp-java-python:Basic Drivetrain example>` for your motor controllers.
2. :ref:`Deploy the project to your robot <docs/zero-to-motion/write-and-drive/creating-test-drivetrain-program-cpp-java-python:Deploying the Project to a Robot>`.
3. Follow :doc:`running-test-program` to set up the Driver Station, confirm connectivity, and test the drivetrain.

## If the Robot Doesn't Respond

- :doc:`/docs/networking/networking-introduction/systemcore-network-troubleshooting`
- :doc:`/docs/software/firstdriverstation/first-driver-station-errors-warnings`

.. button-ref:: /docs/software/basic-programming/index
   :color: primary

   Explore Basic Programming →

.. toctree::
   :hidden:
   :maxdepth: 1

   creating-test-drivetrain-program-cpp-java-python
   running-test-program
