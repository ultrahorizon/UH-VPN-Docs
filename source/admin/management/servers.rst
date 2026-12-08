Servers
=======

A server in Management describes one VPN instance: its address, network
settings and keys. The instance runs on your own host with
:doc:`UH VPN Server <../servers/index>`.

Add a server
------------

Select **Servers → Add server**, fill in the form and select **Create
server**.

**Server**
   **Name**, and **Appearance order** for the app's server list (lowest
   first).

**Connection**
   **Domain or IP address** and **Port** that devices connect to. Leave
   **UDP** on unless you need TCP.

**Globe location**
   **Automatic** shows an estimate from the server's address. Each app locates
   the server itself, so its pin can differ. Choose **Custom point** and search
   for a city, or enter coordinates, to set the pin for every app.

**Network**
   **IPv4 tunnel network** and **IPv6 tunnel network** hand out device
   addresses. Use ``fe80::/64`` for IPv6 if you don't have a routed prefix.
   **Redirect all IPv4/IPv6 traffic**, the custom routes and **DNS servers**
   decide what goes over the VPN. See :doc:`network`.

**Additional options**
   **Add forwarding rules** and **Add NAT rule** let the host manage iptables
   for you. Leave them on unless you run your own rules.
   **Enable DPI evasion** obfuscates the tunnel for networks that block VPNs.
   :ref:`Custom cryptography <custom-crypto>` is for your own PKI.

.. _server-token:

API token
---------

The token links a host to this server. Open the server and choose **API
token**. Copy the token straight away. Later you only see its first
characters.

If the token is lost or exposed, choose **Regenerate**. The old token stops
working at once. :ref:`Replace it on the host <server-instances>`.

Edit a server
-------------

Open the server and choose **Edit**, then **Save changes**. Connection and
network changes can restart the instance and disconnect users. Check the
:ref:`daemon log <server-logs>` afterwards. :ref:`Exported profiles
<device-export>` may need downloading again.

Refresh keys
------------

**Refresh keys** regenerates the server's key pairs and obfuscation keys.
:ref:`Exported profiles <device-export>` need downloading again. With custom
cryptography, edit the server to replace your keys instead.

Delete a server
---------------

Open the server, choose the delete button and confirm. This can't be undone.
Then :ref:`remove its token from the host <server-instances>`.
