Linux
=====

There is no UH VPN app for Linux. Instead, ask your group administrator for an
OpenVPN profile file for your device. It ends in ``.ovpn``.

Install OpenVPN
---------------

On Ubuntu, install Ultra Horizon's OpenVPN package. It works with every UH VPN
profile.

.. include:: ../../openvpn-ubuntu.inc

Connect
-------

Open a terminal in the folder with your profile and run:

.. code-block:: bash

   sudo openvpn --config example.ovpn

Replace ``example.ovpn`` with your file name. Press :kbd:`Ctrl+C` to
disconnect.

Keep the file private: anyone with it can connect as you. If your
administrator changes the server, ask them for a new file.
