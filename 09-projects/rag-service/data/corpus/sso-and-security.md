# Single Sign-On and Security

Acme Cloud supports SAML 2.0 and OpenID Connect for enterprise single sign-on.

## Supported identity providers

Okta, Azure Entra ID, Google Workspace, OneLogin and JumpCloud have tested
configurations. Any provider that exposes standard SAML metadata should work, but
only the listed providers receive assisted setup.

## Enabling SSO

An account owner enables SSO under Settings, then Authentication. Setup requires the
IdP metadata URL, the entity ID and a signing certificate. Once SSO is enforced,
password login is disabled for all members except two designated break-glass
administrators.

## SCIM provisioning

SCIM 2.0 is available on Enterprise plans. It synchronises user creation,
deactivation and group membership every 40 minutes. Deactivating a user in the IdP
revokes their Acme Cloud sessions within one provisioning cycle.

## Multi-factor authentication

TOTP and WebAuthn security keys are supported. SMS one-time codes are available but
discouraged because of SIM-swap risk. Organisation policy can require MFA for every
member and can restrict enrolment to WebAuthn only.

## Audit logs

Audit events are retained for 400 days on Enterprise and 30 days on other plans.
Events include login attempts, permission changes, API key creation and data exports.
Logs can be streamed to an external SIEM over HTTPS or Amazon S3.

## Reporting a vulnerability

Security issues should be reported to security@acme-cloud.example. Do not open a
public support ticket for a vulnerability. The team acknowledges reports within one
business day.
