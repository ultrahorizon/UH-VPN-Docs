Deploy on a DigitalOcean Droplet
================================

Create an Ubuntu Droplet using a release listed in
:doc:`../../servers/installation`. Allow the chosen VPN transport and port in
the Droplet and cloud firewalls, and allow outbound HTTPS to the UH VPN API.
Use the Droplet's reachable address for the server endpoint.

Follow the :doc:`Ubuntu deployment guide <../ubuntu>` to install UH VPN
Server and connect a device. If clients need access to resources on a private
VPC, check the route and return path as well.

.. toctree::
   :maxdepth: 1

   private-network
