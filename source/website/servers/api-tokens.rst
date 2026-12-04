Server API tokens
=================

In **Servers**, open the server and select **API token**. Copy the new token
while it is displayed. On later visits only its prefix is visible. Each
token belongs to a single VPN instance. Put it on the intended Ubuntu host
as described in :doc:`../../servers/adding-servers`.

If the token is lost or compromised, select **Regenerate** and confirm. The
old token stops working immediately. Replace its line in
``/etc/uh-vpn-server/tokens`` and restart the daemon. Store this token
privately. Device enrolment codes serve a separate purpose.
