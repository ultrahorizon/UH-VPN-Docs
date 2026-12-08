Split routing
=============

Use split routing to carry selected private subnets over the VPN while other
traffic takes the device's ordinary network path. In **Servers**, open the
endpoint and choose **Edit**.

For example, to route only an office IPv4 subnet, clear **Redirect all IPv4
traffic** and add the office network (such as ``192.168.20.0/24``) under
**Custom IPv4 routes**. Configure IPv6 separately. Clear **Redirect all IPv6
traffic** and add selected IPv6 networks if the group needs equivalent split
routing for IPv6. Set DNS servers that can resolve the private names.

Save changes, reconnect a device and test both a private service and an
ordinary destination. The private service must have a valid return path to
the VPN client.
