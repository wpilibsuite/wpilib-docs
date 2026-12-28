# NetworkTables Networking

The advantage of the robot program being the server is that it's at a known network name (and typically at a known address) that is based on the team number. This is why it's possible in both the NetworkTables client API and in most dashboards to simply provide the team number, rather than a server address. As the robot program is the server, note this means the NetworkTables server is running on the local computer when running in simulation.

## Starting a NetworkTables Server

.. tab-set::

    .. tab-item:: Java
        :sync: Java

        ```java
        NetworkTableInstance inst = NetworkTableInstance.getDefault();
        inst.startServer();
        ```

    .. tab-item:: C++
        :sync: C++

        ```c++
        wpi::nt::NetworkTableInstance inst = wpi::nt::NetworkTableInstance::GetDefault();
        inst.StartServer();
        ```

    .. tab-item:: C++ (Handle-based)
        :sync: C++ (Handle-based)

        ```c++
        NT_Inst inst = wpi::nt::GetDefaultInstance();
        wpi::nt::StartServer(inst, "networktables.json", "", "", NT_DEFAULT_PORT);
        ```

    .. tab-item:: Python
        :sync: Python


        ```python
        import ntcore
        inst = ntcore.NetworkTableInstance.get_default()
        inst.start_server()
        ```

## Starting a NetworkTables Client

.. tab-set::

    .. tab-item:: Java
        :sync: Java

        ```java
        NetworkTableInstance inst = NetworkTableInstance.getDefault();
        // start a NT4 client
        inst.startClient("example client");
        // connect to Systemcore with team number TEAM (a string, e.g. "190")
        inst.setServerTeam(TEAM);
        // starting a DS client will try to get the Systemcore address from the DS application
        inst.startDSClient();
        // connect to a specific host/port
        inst.setServer("host", NetworkTableInstance.DEFAULT_PORT);
        ```

    .. tab-item:: C++
        :sync: C++

        ```c++
        wpi::nt::NetworkTableInstance inst = wpi::nt::NetworkTableInstance::GetDefault();
        // start a NT4 client
        inst.StartClient("example client");
        // connect to Systemcore with team number TEAM (a string, e.g. "190")
        inst.SetServerTeam(TEAM);
        // starting a DS client will try to get the Systemcore address from the DS application
        inst.StartDSClient();
        // connect to a specific host/port
        inst.SetServer("host", NT_DEFAULT_PORT);
        ```

    .. tab-item:: C++ (Handle-based)
        :sync: C++ (Handle-based)

        ```c++
        NT_Inst inst = wpi::nt::GetDefaultInstance();
        // start a NT4 client
        wpi::nt::StartClient(inst, "example client");
        // connect to Systemcore with team number TEAM (a string, e.g. "190")
        wpi::nt::SetServerTeam(inst, TEAM, 0);
        // starting a DS client will try to get the Systemcore address from the DS application
        wpi::nt::StartDSClient(inst, 0);
        // connect to a specific host/port
        wpi::nt::SetServer(inst, "host", NT_DEFAULT_PORT);
        ```

    .. tab-item:: Python
        :sync: Python


        ```python
        import ntcore
        inst = ntcore.NetworkTableInstance.get_default()
        # start a NT4 client
        inst.start_client("example client")
        # connect to Systemcore with team number TEAM (a string, e.g. "190")
        inst.set_server_team(TEAM)
        # starting a DS client will try to get the Systemcore address from the DS application
        inst.start_ds_client()
        # connect to a specific host/port
        inst.set_server("host", ntcore.NetworkTableInstance.DEFAULT_PORT)
        ```

