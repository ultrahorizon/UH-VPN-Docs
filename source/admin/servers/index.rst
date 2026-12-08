Ubuntu server software
======================

UH VPN Server runs on your Ubuntu host. It runs one OpenVPN instance per
:ref:`server token <server-token>`, fetches each instance's settings from
Management and checks VPN logins with UH VPN. It picks up changes when notified
and every four to six minutes otherwise. If a new configuration fails to start,
it restores the last working one.

.. _server-install:

Install
-------

The Ultra Horizon PPA
publishes UH VPN Server for Ubuntu on amd64 and arm64. Install the UH OpenVPN
package first.

.. include:: ../../openvpn-ubuntu.inc

Then install the server:

.. code-block:: bash

   apt-cache policy uh-vpn-server
   sudo apt install uh-vpn-server

.. _server-instances:

Add or remove an instance
-------------------------

Tokens live in ``/etc/uh-vpn-server/tokens``, one per line. Each line runs one
instance.

.. code-block:: bash

   sudoedit /etc/uh-vpn-server/tokens
   sudo systemctl restart uh-vpn-server

* **Add**: paste the server's token on a new line.
* **Replace** a regenerated token: swap its line.
* **Remove**: delete its line. To retire the server everywhere, also delete it
  in :doc:`Management <../management/servers>`.

Restarting affects every instance on the host. Check the
:ref:`log <server-logs>` afterwards.

Upgrade
-------

.. code-block:: bash

   sudo apt update
   apt-cache policy uh-vpn-server openvpn
   sudo apt install --only-upgrade uh-vpn-server

Hosts installed before the OpenVPN APT preference existed need the
:ref:`install steps <server-install>` first. Upgrade ``openvpn`` separately if
you want a newer OpenVPN as well. Plan the restart around your users, then
check the log and connect a test device.

.. _server-logs:

Check logs
----------

.. code-block:: bash

   sudo systemctl status uh-vpn-server
   sudo tail -n 50 /var/log/uh-vpn-server/daemon.log

``daemon.log`` records startup, configuration changes and recovery. Each
instance also has its own OpenVPN log in ``/var/log/uh-vpn-server/``.

If devices can't connect, check that the instance is running, then that the
device can reach its address, transport and port. Remove tokens, passwords and
keys before sharing logs.
