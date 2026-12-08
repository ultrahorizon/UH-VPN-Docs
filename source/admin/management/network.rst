Network options
===============

Edit a server in **Servers** to change these. Reconnect a test device after
saving.

.. _split-routing:

Split routing
-------------

Send only selected subnets over the VPN. Other traffic uses the device's normal
connection.

1. Clear **Redirect all IPv4 traffic**.
2. Add the subnets to **Custom IPv4 routes**, comma separated, for example
   ``192.168.20.0/24``.
3. Do the same for IPv6 with **Redirect all IPv6 traffic** and **Custom IPv6
   routes** if needed.
4. Set **DNS servers** that can resolve your private names.

Test a private service and a public site. The private network needs a route
back to the tunnel network.

Routed IPv6
-----------

To give devices public IPv6 addresses:

1. Get a routed IPv6 prefix delivered to the VPN host.
2. Set it as the **IPv6 tunnel network**.
3. Allow forwarding for IPv6 on the host and in your firewalls.

Check the device's tunnel address, DNS and IPv6 routes.

Block traffic between devices
-----------------------------

Devices on the same server can reach each other by default. To stop that, clear
**Add forwarding rules** and add your own iptables rules on the host. With the
default tunnel network:

.. code-block:: bash

   sudo iptables --append FORWARD -s 172.31.255.0/24 -d 172.31.255.0/24 -j DROP
   sudo iptables --append FORWARD -s 172.31.255.0/24 -j ACCEPT

Replace ``172.31.255.0/24`` with your tunnel network. Use
``iptables-persistent`` to keep the rules after a reboot.

.. _custom-crypto:

Custom cryptography
-------------------

Use your own PKI instead of the keys UH VPN issues. Not available on every
plan. Only do this if you run a PKI already; mistakes break connections or
weaken security.

You need, all PEM encoded:

* **CA certificate**.
* **Server certificate** signed by that CA, with Digital Signature and Key
  Encipherment key usage and the Server Authentication extended key usage.
* **Server key** for that certificate, in PKCS #1 format.
* **Static TLS key**: a standard OpenVPN static key (256 bytes as hex, 16
  bytes per line, with its header and trailer).

Edit the server, turn on **Custom cryptography**, paste each value and save.
When editing later, leave the key fields blank to keep the current keys.
