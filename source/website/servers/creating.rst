Create a server
===============

In the group, choose **Servers → Add server**.

* **Name and appearance order** identify the server and its position in the
  app's server list.
* **Domain or IP address, port and UDP** specify the client-facing endpoint.
  Use an address reachable from the networks where clients will connect.
  Clear **UDP** for a TCP instance.
* Under **Globe location**, keep **No location** or choose **City**. Scroll the
  list of cities, largest first, or type to filter it. Filter by country to
  narrow the list. Apps pin the server at the city you choose. With no
  location, there is no pin and the globe spins.
* **Tunnel networks** assign addresses to VPN devices. Choose ranges that do
  not conflict with networks clients must reach. See :doc:`dualstack` for
  routed IPv6.
* **Routes and DNS servers** determine which destinations and name lookups use
  the VPN. Where available on the plan, use :doc:`split-routing` for selected
  subnets.
* **Add forwarding rules** and **Add NAT rule** control the firewall rules
  managed by the daemon. Coordinate these with the host and upstream network
  configuration.

Select **Create server**, open the server and obtain its :doc:`API token
<api-tokens>`. Configure :doc:`custom cryptography <custom-crypto>` only
if your organisation operates its own compatible PKI.
