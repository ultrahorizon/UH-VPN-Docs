Remove an instance from a host
==============================

Remove the relevant token line from ``/etc/uh-vpn-server/tokens``, keep
the lines for other instances and restart the service:

.. code-block:: bash

   sudoedit /etc/uh-vpn-server/tokens
   sudo systemctl restart uh-vpn-server

The restart affects all instances on this host. Removing the line only stops
the host from running that instance. To retire the server for the whole
group, also :doc:`delete its entry in Management <../website/servers/deleting>`.
