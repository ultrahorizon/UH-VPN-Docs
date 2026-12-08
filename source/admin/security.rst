Accounts and VPN credentials
============================

Sign in to Management over HTTPS. In **Profile**, you can enrol an
authenticator or a passkey and manage recovery codes. Keep recovery codes
somewhere private that you can reach if an authenticator is lost. Each
administrator should use an individual account.

A :doc:`server token <website/servers/api-tokens>` links the Ubuntu service to
one server in a group. Store it on the host and replace it if disclosed.
An application's :doc:`enrolment code <website/devices/creating>` is a
single-use credential for one device. After enrolment the app refreshes its
profile through the API. Do not share a code or an exported profile between
people or devices.

The VPN server checks device credentials against the API for new logins.
:doc:`Revoke a lost device <website/devices/deleting>` in Management.
Removing a person revokes all their devices. A :doc:`billing freeze
<website/groups/billing>` blocks new logins across the group while retaining
registrations.
