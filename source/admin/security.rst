Security
========

What each credential does and how to revoke it.

**Management account**
   Protect it with :doc:`MFA or a passkey <management/accounts>` and keep
   recovery codes private. Each administrator should have their own account.

**Server token**
   Links one host to one server. Keep it on the host only.
   :ref:`Regenerate it <server-token>` if it is exposed.

**Enrolment code**
   Single use, for one device, and expires after the group's registration
   timeout. Once enrolled, the app refreshes its profile with UH VPN.

**Exported profile**
   Contains the device's credentials. Send it privately and never share it
   between people or devices.

The VPN server checks every new login with UH VPN, so revoking takes effect
at the next login:

* :ref:`Delete a lost device <device-revoke>`.
* :doc:`Remove a person <management/people>` to revoke all their devices.
* A :ref:`frozen group <group-freeze>` refuses all new logins but keeps
  registrations.
