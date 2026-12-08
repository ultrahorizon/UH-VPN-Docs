Your first Ubuntu deployment
============================

You need a UH VPN group with administrator access, a supported Ubuntu host,
and a hostname or IP address your clients can reach. For a new organisation,
`request a quote <https://uh-vpn.com/#quote>`_.

1. Prepare the network
----------------------

Choose the VPN transport and port, for example UDP 443. Allow incoming
connections to that port in the host and network firewalls. If the machine is
behind a gateway, forward the port to it. The host must be able to reach
``https://uh-vpn.com`` to fetch settings and authenticate connections.
The server can receive configuration notifications on TCP 2802 and also polls
for changes. Choose a tunnel network that does not overlap the networks your
users need to reach.

2. Create the server in Management
----------------------------------

Open `Management <https://uh-vpn.com/manage>`_, choose your group, then select
**Servers → Add server**. Enter a recognisable name, the reachable endpoint,
port and transport, and the tunnel network. Set DNS and routes for your
network, then select **Create server**. See :doc:`../website/servers/creating`
for the connection options.

Open the server and choose **API token**. Copy the new token while it is
visible. The Ubuntu service uses it to identify this particular VPN instance.

3. Start the instance
---------------------

:doc:`Install the Ubuntu package <../servers/installation>`. Add the token
to the following file, one token per line, and restart the service:

.. code-block:: bash

   sudoedit /etc/uh-vpn-server/tokens
   sudo systemctl restart uh-vpn-server
   sudo systemctl status uh-vpn-server

Use the :doc:`daemon log <../servers/logging>` to check that the instance
started. A running management service can host more than one VPN instance.

4. Test a connection
--------------------

In your group, open **People → Add person**, enter the recipient's name and
email, then open that person and choose **Add device**. On the device, install
the :doc:`UH VPN app <../clients/index>`, add the profile using the emailed
code, select the new server and connect. Test a resource the VPN is intended
to reach. A successful connection alone does not confirm the routes or DNS
settings for that resource.
