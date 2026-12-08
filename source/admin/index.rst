Administrator guide
===================

For group administrators who run UH VPN for an organisation. You manage the
group in `Management <https://uh-vpn.com/manage>`_ and run the VPN servers on
your own Ubuntu hosts.

Getting started
---------------

Follow these steps once for a new group. The :doc:`walkthrough <setup/ubuntu>`
covers them on one page.

1. :ref:`Prepare the network <setup-network>` for the VPN host.
2. :ref:`Add a server <setup-server>` in Management and copy its token.
3. :ref:`Install UH VPN Server <setup-install>` on Ubuntu and start it.
4. :ref:`Add a person <setup-people>` and enrol their first device.

Hosting on AWS or DigitalOcean? Read :doc:`setup/cloud` first.

.. toctree::
   :caption: Set up
   :maxdepth: 1

   setup/ubuntu
   setup/cloud

.. toctree::
   :caption: Management
   :maxdepth: 1

   Overview <management/index>
   management/groups
   management/servers
   management/network
   management/people
   management/devices
   management/accounts

.. toctree::
   :caption: Ubuntu server software
   :maxdepth: 1

   servers/index

.. toctree::
   :caption: Security
   :maxdepth: 1

   security
