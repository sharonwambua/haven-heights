from html import escape

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from ..config import settings

router = APIRouter(tags=["legal"])


def _page(title: str, content: str) -> HTMLResponse:
    safe_title = escape(title)
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{safe_title}</title>
  <style>
    body {{ max-width: 850px; margin: 2rem auto; padding: 0 1rem; font: 16px/1.65 Arial, sans-serif; color: #242424; }}
    h1, h2 {{ line-height: 1.25; }}
    a {{ overflow-wrap: anywhere; }}
  </style>
</head>
<body>
  <main>
    <h1>{safe_title}</h1>
    {content}
  </main>
</body>
</html>"""
    return HTMLResponse(html)


@router.get("/privacy", response_class=HTMLResponse)
def privacy():
    mail = escape(settings.support_email or "sharonwambua06@gmail.com")
    content = f"""
<p><strong>Effective date:</strong> 29 December 2026</p>
<p><strong>Application:</strong> Haven Heights<br>
<strong>Developer and platform contact:</strong> Sharon Mumo Wambua<br>
<strong>Email:</strong> <a href="mailto:{mail}">{mail}</a></p>

<h2>1. About this policy and who is responsible</h2>
<p>This policy explains how Haven Heights handles personal information when landlords and tenants use the
Haven Heights mobile application and related services. The platform is operated by Sharon Mumo Wambua.
For account administration and operation of the platform, the operator determines how relevant information
is used. Where a landlord decides why and how tenant information is used for that landlord's rental
relationship, the landlord may also be a data controller and the platform may process that information
on the landlord's behalf. You can contact us if you are unsure who is responsible for a particular record.</p>

<h2>2. Information we collect</h2>
<ul>
<li><strong>Account details:</strong> name, phone number, email address if supplied, account role and a
password hash. We do not store your password in readable form.</li>
<li><strong>Emergency contact details:</strong> information you or your landlord enter into the account.</li>
<li><strong>Tenancy and property information:</strong> unit details, estate name and address, move-in
information, rent and deposit amounts, rent due day, lease dates and lease terms.</li>
<li><strong>Documents and images:</strong> lease files and meter photographs uploaded through the service.</li>
<li><strong>Meter and billing information:</strong> meter readings, reading dates, water charges, bills,
payment status and payment reference codes that you submit. Haven Heights does not itself process
M-Pesa payments or connect directly to an M-Pesa payment gateway.</li>
<li><strong>Service communications:</strong> maintenance request titles and descriptions, urgency,
landlord responses, announcements and in-app notification content.</li>
<li><strong>Technical and app information:</strong> authentication/session information and information
needed for app functions, including locally cached data and queued actions used by offline features.
If push notifications are enabled in a future release, device notification tokens may also be processed.</li>
</ul>
<p>We do not ask for access to your phone contacts or precise location for the features described in this policy.
An emergency contact is information entered by a user, not information taken from the phone's address book.</p>

<h2>3. How we use information</h2>
<ul>
<li>To create and authenticate landlord and tenant accounts.</li>
<li>To connect tenants with the relevant landlord, property and tenancy.</li>
<li>To manage leases, rent and other bills, meter readings and submitted payment references.</li>
<li>To receive and manage maintenance requests and landlord announcements.</li>
<li>To provide in-app notifications, account support, security and troubleshooting.</li>
<li>To support offline app functions and synchronise queued actions when connectivity returns.</li>
<li>To meet legal obligations and respond to valid requests concerning accounts or personal information.</li>
</ul>
<p>Meter photographs submitted for an AI-assisted reading are processed by the Haven Heights backend's
meter-reading software to suggest a reading. The result is a suggestion for the landlord to review;
the image is not intentionally sent to an external AI service for this feature.</p>

<h2>4. Who can see information and when it is shared</h2>
<p>Information is made available according to account role and the relevant tenancy. A tenant can access
their own account and tenancy information. The landlord responsible for a tenancy can access information
needed to manage that tenancy, such as tenant contact details, lease information, meter readings, bills,
payment references and maintenance requests. Landlords can also manage property information and
announcements for their estate.</p>
<p>We use service providers to host and operate the service. The backend is hosted through Render and the
database is hosted through Supabase. These providers process information to provide their infrastructure
services. Their own privacy terms also apply to their services.</p>
<p>Some app features let you choose to share a statement or other information through another app or
communication service, such as WhatsApp, SMS or email. If you choose to do so, the information is shared
with the service you select and is then subject to that service's privacy practices.</p>
<p>We do not sell personal information. We do not currently have Firebase push-notification credentials
configured for this deployment. If additional providers or notification services are enabled, this policy
will be updated to explain the relevant processing.</p>

<h2>5. Storage, security and international processing</h2>
<p>Information is transmitted between the app and the hosted backend over HTTPS. The service uses
password hashing, authenticated sessions and role-based access checks intended to limit access to
authorised users. These safeguards reduce risk but no internet service or storage system can be guaranteed
to be completely secure.</p>
<p>Account and tenancy records are stored in the hosted database. Uploaded lease documents and meter
images are handled by the backend's file storage. The availability and retention of uploaded files may
depend on the hosting configuration; users should not treat the app as the only copy of an important
lease or record. We are working to ensure durable storage for uploaded files before relying on the service
for long-term document retention.</p>
<p>Our infrastructure providers may process or store information in countries other than Kenya. The
location of processing can depend on provider configuration. Where applicable, we take steps intended
to ensure that transfers are handled in accordance with applicable data protection law.</p>

<h2>6. How long we keep information</h2>
<p>We keep personal information for as long as reasonably necessary to provide the service, administer
accounts and tenancies, resolve disputes, maintain security and meet legal or accounting obligations.
Retention may differ by record type. When information is no longer needed, we will take reasonable steps
to delete it or remove identifying details, subject to lawful retention requirements. Some records may
remain where the law requires them to be kept.</p>

<h2>7. Your choices and data protection rights</h2>
<p>Subject to applicable law, including Kenya's Data Protection Act, 2019, you may have the right to be
informed about the use of your information, request access to it, ask for correction of inaccurate
information, request deletion, object to or seek restriction of certain processing, and withdraw consent
where processing is based on consent. You may also have the right to complain to the Office of the Data
Protection Commissioner in Kenya.</p>
<p>To make a request, email <a href="mailto:{mail}">{mail}</a>. We may ask for information needed to verify
your identity and protect the account. See our <a href="/delete-account">account deletion instructions</a>
to request deletion. A request may be subject to legal obligations and records that must be retained.</p>

<h2>8. Children</h2>
<p>Haven Heights is designed for adults managing rental properties and tenancies. It is not intended for
children to create or use accounts independently. If you believe a child has provided personal information
to the service, contact us so we can review the situation.</p>

<h2>9. Changes to this policy</h2>
<p>We may update this policy when the app, its providers or applicable legal requirements change. The
updated version will be published at this address with a revised effective date. Please review it
periodically.</p>

<h2>10. Contact</h2>
<p>For privacy questions, access or correction requests, complaints, or account deletion requests,
contact <a href="mailto:{mail}">{mail}</a>.</p>
"""
    return _page("Haven Heights Privacy Policy", content)


@router.get("/delete-account", response_class=HTMLResponse)
def delete_account():
    mail = escape(settings.support_email or "sharonwambua06@gmail.com")
    content = f"""
<p>You can request deletion of your Haven Heights account from this page. To protect your account,
please send the request from an email address you control and include the phone number registered
to your Haven Heights account.</p>
<ol>
<li>Send an email to <a href="mailto:{mail}?subject=Haven%20Heights%20account%20deletion">{mail}</a>
with the subject <strong>Haven Heights account deletion</strong>.</li>
<li>Include your registered phone number and state that you want your Haven Heights account deleted.</li>
<li>We will contact you if we need additional information to verify that you own the account.</li>
</ol>
<p>After verifying the request, we will process account deletion within 30 days. We will delete or
de-identify personal information that is no longer required for the service, subject to technical
limitations and applicable legal obligations. Certain tenancy, billing or transaction records may
need to be retained where required by law or to establish, exercise or defend legal claims.</p>
<p>Deleting your account may remove your access to your tenancy history, bills, lease documents,
meter readings, maintenance requests and notifications. If you are a tenant, contact your landlord
about any rental records they are independently required to retain.</p>
<p>For questions about this process, email <a href="mailto:{mail}">{mail}</a>.</p>
<p><a href="/privacy">Read the Haven Heights Privacy Policy</a>.</p>
"""
    return _page("Delete your Haven Heights account", content)
