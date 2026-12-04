Upgrade UH VPN Server
=====================

Check the PPA candidate and install the available upgrade on the host:

.. code-block:: bash

   sudo apt update
   apt-cache policy uh-vpn-server openvpn
   sudo apt install --only-upgrade uh-vpn-server

Schedule service restarts around active users. After the upgrade, check the
:doc:`service and instance logs <logging>` and reconnect a test device. Review
the OpenVPN package candidate separately if upgrading the underlying VPN
binary as well.
