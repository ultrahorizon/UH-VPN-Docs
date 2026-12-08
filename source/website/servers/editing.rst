Edit a server
=============

Open **Servers** to see each server's **Location**: the city you chose with
its coordinates, or **No location**.

Open a server and select **Edit**. Under **Globe location**, choose **City**
and pick a city from the list, or choose **No location** to remove the pin.
Select **Save changes** to update the server. Apps pick up the change when
their profiles refresh.

Changes to :doc:`connection or network settings <creating>` may restart the
VPN instance and disconnect users. Check the daemon log on the host after
saving those changes. Clients using static exports may need a new profile
when the server address, keys or settings change.
