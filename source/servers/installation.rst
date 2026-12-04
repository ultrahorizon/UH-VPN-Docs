Install UH VPN Server
=====================

The Ultra Horizon PPA builds the server for Ubuntu on amd64 and arm64.
Check the `published packages <https://launchpad.net/~ultrahorizon/+archive/ubuntu/ppa/+packages?field.name_filter=uh-vpn-server>`_
for your Ubuntu series. On the host, run:

.. code-block:: bash

   sudo apt update
   sudo apt install software-properties-common
   sudo add-apt-repository ppa:ultrahorizon/ppa
   sudo apt update
   apt-cache policy uh-vpn-server openvpn
   sudo apt install uh-vpn-server

When your instances require UH-XOR, follow the
`UH OpenVPN package instructions <https://github.com/ultrahorizon/openvpn-debian>`_
to select and pin the UH build. After installation,
:doc:`assign a server token <adding-servers>` to start your VPN instance.
