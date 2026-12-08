Set up your first server
========================

From an empty group to a working VPN connection. You need administrator access
to a group, a supported Ubuntu host and an address your users can reach. New
organisations can `request a quote <https://uh-vpn.com/#quote>`_.

.. _setup-network:

1. Prepare the network
----------------------

* Pick a transport and port, for example UDP 443. Open it in the host and
  network firewalls. Forward it if the host is behind a gateway.
* Allow outbound HTTPS to ``uh-vpn.com``. The host fetches its settings and
  checks logins there.
* Optionally allow inbound TCP 2802 for configuration notifications. Without
  it, the host still polls for changes.
* Pick a tunnel network that doesn't overlap networks your users need.

.. _setup-server:

2. Add the server in Management
-------------------------------

1. Open `Management <https://uh-vpn.com/manage>`_ and choose your group.
2. Select **Servers → Add server**. Enter a name, the reachable address, port,
   transport and tunnel network. See :doc:`../management/servers` for every
   field.
3. Select **Create server**.
4. Choose **API token** and copy the token. It is shown only once.

.. _setup-install:

3. Install and start the server
-------------------------------

:ref:`Install UH VPN Server <server-install>`, then add the token on its own
line and restart the service:

.. code-block:: bash

   sudoedit /etc/uh-vpn-server/tokens
   sudo systemctl restart uh-vpn-server
   sudo tail -n 50 /var/log/uh-vpn-server/daemon.log

The log should show the instance downloading its configuration and starting.
One host can run several instances, one token per line.

.. _setup-people:

4. Add a person and a device
----------------------------

1. In the group, select **People → Add person**. Enter their name and email.
2. Open the person and choose **Add device**. They receive a one-time code by
   email.
3. On the device, install the :doc:`UH VPN app <../../clients/index>`, enter
   the code and connect.

Test a resource the VPN should reach, not just the connection. That confirms
routes and DNS as well.

Next: :doc:`../management/people` and :doc:`../management/devices`.
