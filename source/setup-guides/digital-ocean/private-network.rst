Reach a private VPC
===================

Identify the target subnet in your DigitalOcean VPC and choose a distinct
VPN tunnel network. In the group's **Servers** tab, edit the VPN server. To
send only private traffic over the tunnel, use :doc:`split routing
<../../website/servers/split-routing>` and add the target subnet.

The Droplet must be able to reach the private service itself. Check IP
forwarding on the VPN host and the firewall rules for both ends of the path.
Arrange for replies to reach the tunnel network, either with a return route
or with source NAT on the private interface, according to your network policy.
Test the specific service from a connected client.
