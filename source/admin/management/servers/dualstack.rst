IPv4 and IPv6 routing
=====================

For globally routed IPv6 connectivity through the VPN, obtain a routed IPv6
prefix for the tunnel and arrange for the upstream router to deliver it to
the VPN host. Confirm forwarding and firewall policy for both IPv4 and IPv6.

In **Servers**, open the server, choose **Edit** and set **IPv6 tunnel
network** to the selected subnet. Save and reconnect a test device. Check its
tunnel address, DNS and the routes to the intended IPv6 destinations.
