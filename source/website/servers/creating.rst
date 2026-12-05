Create a server
===============

In the group, choose **Servers → Add server**.

* **Name and appearance order** identify the server and its position in the
  app's server list.
* **Domain or IP address, port and UDP** specify the client-facing endpoint.
  Use an address reachable from the networks where clients will connect.
  Clear **UDP** for a TCP instance.
* Under **Globe location**, choose a **Location source**. **Automatic** uses
  the endpoint's location when available. If the location is unknown, apps
  show no server pin. To choose a **Custom point**, search for a city or enter
  its latitude and longitude in decimal degrees. Use negative values for south
  or west.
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
