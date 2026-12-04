Add a VPN instance to a host
============================

In the group, open **Servers**, select the server and obtain its
:doc:`API token <../website/servers/api-tokens>`. Place the token on its own
line in the host's token file. Preserve the lines for other instances.

.. code-block:: bash

   sudoedit /etc/uh-vpn-server/tokens
   sudo systemctl restart uh-vpn-server
   sudo systemctl status uh-vpn-server
   sudo tail -n 50 /var/log/uh-vpn-server/daemon.log

Restarting the service affects every instance on the host. Check the log to
confirm the new instance downloaded its configuration and started.
