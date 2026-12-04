Linux
=====

Ask your administrator to :doc:`export a static OpenVPN profile
<../../website/devices/export>` for the device and selected server. Extract
the archive to a private directory and read its instructions.

Install a compatible OpenVPN client and import the ``.ovpn`` file. For a
standard OpenVPN profile on Ubuntu, for example:

.. code-block:: bash

   sudo apt update
   sudo apt install openvpn
   sudo openvpn --config example.ovpn

Replace ``example.ovpn`` with the exported filename. For servers with UH-XOR
enabled, use a client build that supports the option. Keep the credentials
private. Request a fresh export if the server's configuration changes.
