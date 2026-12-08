Install UH VPN Server
=====================

The Ultra Horizon PPA publishes UH VPN Server for Ubuntu on amd64 and arm64.
Install the UH OpenVPN package first.

.. include:: ../openvpn-ubuntu.inc

Check the server package candidate and install it on the same host.

.. code-block:: bash

   apt-cache policy uh-vpn-server
   sudo apt install uh-vpn-server

After installation, :doc:`assign a server token <adding-servers>` to start your
VPN instance.
