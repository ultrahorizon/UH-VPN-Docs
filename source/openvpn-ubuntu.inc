Check that the `Ultra Horizon PPA <https://launchpad.net/~ultrahorizon/+archive/ubuntu/ppa/+packages>`_
has published ``openvpn`` for your Ubuntu release and architecture. Install the
APT preference so upgrades keep using the PPA for ``openvpn``.

.. code-block:: bash

   sudo apt update
   sudo apt install ca-certificates curl software-properties-common
   curl -fsSLo uh-openvpn.pref https://raw.githubusercontent.com/ultrahorizon/openvpn-debian/master/debian/uh-openvpn.pref &&
     sudo install -m 0644 uh-openvpn.pref /etc/apt/preferences.d/uh-openvpn
   sudo add-apt-repository ppa:ultrahorizon/ppa
   sudo apt update
   apt-cache policy openvpn

Check that the ``openvpn`` candidate comes from ``ultrahorizon/ppa`` at
priority ``999``. If you previously held the package, run
``sudo apt-mark unhold openvpn`` before installing.

.. code-block:: bash

   sudo apt install openvpn

If Ubuntu already has a newer version installed, use
``sudo apt install openvpn=VERSION`` with the exact PPA version shown by
``apt-cache policy openvpn``. To use ``unattended-upgrades``, include the PPA in
its allowed origins. See the `OpenVPN package guide
<https://github.com/ultrahorizon/openvpn-debian#install-on-ubuntu>`_ for upgrade notes.
