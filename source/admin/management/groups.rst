Groups
======

A group holds an organisation's servers, people, devices, branding and licence.
Each group has its own administrators and settings.

Get a group
-----------

For a new organisation, `request a quote <https://uh-vpn.com/#quote>`_. If your
organisation already uses UH VPN, ask one of its group administrators to
:ref:`add you <group-admins>`.

If you manage several groups, pick one from the **Groups** list in Management.

Name, timeout and branding
--------------------------

Open the group and select **Appearance**.

* **Group name** identifies the group in Management.
* **Device registration timeout** sets how many seconds a device's one-time
  code stays valid. The maximum is one week (604800).
* **Use your own logo** replaces the UH VPN logo in the apps. Upload a PNG,
  ideally 600 × 150 pixels.
* **Background colour** and **Accent colour** theme the apps and the group's
  emails. The preview shows how the app will look.

Select **Save changes**. Apps pick up branding when they next refresh their
profile. Branding options depend on your licence.

.. _group-admins:

Administrators
--------------

Every administrator has full access to the group.

To add one:

1. Ask them to sign in to UH VPN, open **Profile** and copy their **User ID**.
   They need a :doc:`management account <accounts>` first.
2. In your group, select **Settings → Add admin**.
3. Paste the user ID and select **Add admin**.

To remove one, select the remove button beside them in **Settings**. You can't
remove yourself.

Adding someone as an administrator doesn't give them VPN access. Add them under
:doc:`People <people>` for that.

.. _group-licence:

Licence and limits
------------------

**Settings** shows your plan and how many people and devices are in use.

* **Trial** can limit people and devices, and has an expiry date (shown in UTC).
* **SME** can limit people and devices separately.
* **Enterprise** has no limits.

At a limit, existing people and devices keep working. Remove unused entries or
contact `support <mailto:support@ultra-horizon.com>`_ to raise the limit. When a
trial expires, new VPN logins and device enrolments stop until it is renewed.

.. _group-freeze:

Frozen groups
-------------

A group is frozen after a failed payment or missing billing details. Its
administrators get an email and Management shows a banner. While frozen:

* new VPN logins and device enrolments are refused;
* connected tunnels stay up until they reconnect;
* apps show a grey theme and no servers after their next refresh.

Contact `support <mailto:support@ultra-horizon.com>`_ to resolve the payment.
Devices keep their registrations and work again once the freeze is lifted.

Delete a group
--------------

Contact `support <mailto:support@ultra-horizon.com>`_. Deleting a group removes
all its servers, people and devices permanently. Move anyone who still needs
access to another group first.
