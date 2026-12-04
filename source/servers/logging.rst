Check a running server
======================

Check the Ubuntu service and read recent daemon messages:

.. code-block:: bash

   sudo systemctl status uh-vpn-server
   sudo tail -n 50 /var/log/uh-vpn-server/daemon.log

The daemon log records startup, configuration changes and instance recovery.
Each VPN instance also has an OpenVPN log in ``/var/log/uh-vpn-server/``.
If a connection fails, first check that the intended instance is running,
then confirm the client can reach its configured address, transport and port.
Remove tokens, credentials and private keys before sharing diagnostic output.
