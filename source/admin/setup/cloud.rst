Cloud hosts
===========

Notes for hosting UH VPN Server in a public cloud. Create the host, check these
settings, then follow :doc:`ubuntu`.

Amazon EC2
----------

* Launch an Ubuntu instance on a release and architecture the
  :ref:`PPA supports <server-install>`.
* Give it a reachable public address.
* In its security group, allow the VPN transport and port inbound and HTTPS
  outbound.

DigitalOcean
------------

* Create an Ubuntu Droplet on a release the :ref:`PPA supports <server-install>`.
* Allow the VPN transport and port in the Droplet and cloud firewalls, and
  HTTPS outbound.
* Use the Droplet's public address as the server address.

Reach a private network
-----------------------

To reach private resources in a VPC behind the VPN host:

1. Pick a tunnel network that doesn't overlap the VPC.
2. Edit the server in Management and use
   :ref:`split routing <split-routing>` to send only the VPC subnet over the
   VPN.
3. Enable IP forwarding on the host. Allow the traffic in the cloud firewall
   or security groups at both ends.
4. Make sure replies reach the tunnel network: add a route back to it in the
   VPC, or use source NAT on the host's private interface.
5. Test the private service from a connected device.
