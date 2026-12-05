Linux
=====

Ask your administrator to :doc:`export a static OpenVPN profile
<../../website/devices/export>` for the device and selected server. Extract
the archive to a private directory and read its instructions.

On Ubuntu, install the UH OpenVPN package. It supports profiles with UH-XOR
as well as standard OpenVPN profiles.

.. include:: ../../openvpn-ubuntu.inc

Open a terminal in the directory containing the exported profile and connect.

.. code-block:: bash

   sudo openvpn --config example.ovpn

Replace ``example.ovpn`` with the exported filename. Keep the credentials
private. Request a fresh export if the server's configuration changes.
