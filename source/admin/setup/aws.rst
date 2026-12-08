Deploy on Amazon EC2
====================

Launch an Ubuntu EC2 instance on a release and architecture listed in
:doc:`../servers/installation`. Choose a reachable public endpoint and a
security group that accepts the VPN transport and port you intend to use.
Provide an outbound path to the UH VPN API over HTTPS.

Follow the :doc:`Ubuntu deployment guide <ubuntu>` using this instance as the
host. If clients need access to private VPC resources, check their security
groups, the VPC routes, the VPN instance's forwarding settings and the return
path for the chosen tunnel network.
