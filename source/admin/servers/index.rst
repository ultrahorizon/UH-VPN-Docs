Ubuntu server software
======================

UH VPN Server runs one OpenVPN instance for each token assigned to the
host. Each instance fetches its configuration from Management and checks new
VPN logins through the API. Version 3 checks for changes when notified and
again every four to six minutes. If an update fails to start, the daemon
tries to restore the last working configuration.

.. toctree::
   :maxdepth: 1

   installation
   adding-servers
   removing-servers
   upgrading
   logging
