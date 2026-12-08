Devices
=======

Each phone, tablet or computer gets its own device under a person. Open the
person in **People** to see their devices, status, expiry and when each was
last seen.

.. _device-add:

Add a device
------------

1. Open the person and choose **Add device**.
2. Enter a name for the device, for example "iPhone".
3. Optionally set an expiry date and time (UTC). Leave it blank for no expiry.
4. Select **Add device**. The person receives a one-time code by email.
5. They enter the code in the :doc:`UH VPN app <../../clients/index>`.

The code is single use and lasts for the group's
:doc:`registration timeout <groups>`. If it expires, delete the device and add
it again to send a new code. If the email doesn't arrive, check the address and
their spam folder.

A device's status is **Waiting for code**, **Code expired**, **Registered**
or **Expired**.

.. _device-revoke:

Delete a device
---------------

Choose the delete button beside the device and confirm. Its profile stops
working for new connections. A connected tunnel can stay up until it
reconnects. The person's other devices aren't affected.

Removing a profile in the app only deletes the local copy. Delete the device
here to revoke access.

.. _device-export:

Download an OpenVPN profile
---------------------------

For devices that can't run the UH VPN app, download a standard OpenVPN profile.

1. Choose the download button beside the device.
2. Pick the server. Tick **Auto add credentials** only if the OpenVPN client
   can read credentials from a file (OpenVPN Connect can't).
3. Select **Download** and follow ``README.txt`` in the ZIP.

The ZIP contains the device's credentials: send it privately. The profile works
for one server and doesn't update itself. Download it again after the server's
address, settings or keys change. Use the UH VPN app where you can.
