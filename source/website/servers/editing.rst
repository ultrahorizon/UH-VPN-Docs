Edit a server
=============

Choose **Servers**, open the server and select **Edit**. Under **Globe
location**, select **Custom point** to choose a city or enter coordinates,
then choose **Save changes**. Use **Automatic** to follow the location of
the server's endpoint. Older servers with no saved location appear in London.
Saving with **Automatic** looks up the endpoint and uses London if its
location is unavailable.

Changes to :doc:`connection or network settings <creating>` may restart the
VPN instance and disconnect users. Check the daemon log on the host after
saving those changes. Clients using static exports may need a new profile
when the server address, keys or settings change.
