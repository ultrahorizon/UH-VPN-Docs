Edit a server
=============

Open **Servers** to see each server's **Location**. An **Estimated** location
is the website's lookup of the server's public address. The table can show a
place or country even when coordinates are unavailable. For older servers with
no saved estimate, the list and server details look up the address when viewed.
In **Automatic** mode, apps look up the server address they resolve at runtime,
so their pin can differ from the website's estimate.

Open a server and select **Edit**. Under **Globe location**, choose
**Automatic** to see the estimate for the address entered. If the editor
shows **Estimate unavailable**, check the address or choose **Custom point**
to set a location by city or coordinates. Select **Save changes** to update
the server.

Changes to :doc:`connection or network settings <creating>` may restart the
VPN instance and disconnect users. Check the daemon log on the host after
saving those changes. Clients using static exports may need a new profile
when the server address, keys or settings change.
