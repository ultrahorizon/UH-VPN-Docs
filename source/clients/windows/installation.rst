Install and connect on Windows
==============================

Download the installer for your PC from the `UH VPN Windows downloads page
<https://uh-vpn.com/download/windows>`_. To inspect the publisher before
installation, open the file's **Properties → Digital Signatures** and view the
signature details. For a file whose release has a published checksum, compare
it with the SHA256 hash from PowerShell.

.. code-block:: powershell

   Get-FileHash -Algorithm SHA256 .\uh-vpn-installer_1.0.4.msi

For the historical **x64 1.0.4** installer specifically, the SHA256 checksum is
``DCA433813F041B0F2E84D41CF1392DF548E8705549606CD52E93006EA34064F9``.
Each installer release has its own hash.

Run the installer and open UH VPN. Add a profile with the emailed device code,
select a server and connect. See :doc:`../index` for enrolment and connection
troubleshooting.
