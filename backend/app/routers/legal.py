from html import escape

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from ..config import settings

router = APIRouter(tags=["legal"])


def _page(title, *paragraphs):
    body = "".join(f"<p>{p}</p>" for p in paragraphs)
    return HTMLResponse(f'<meta name="viewport" content="width=device-width"><h1>{title}</h1>{body}')


@router.get("/privacy")
def privacy():
    mail = escape(settings.support_email)
    return _page("Haven Heights privacy policy",
                 "We collect names, phone numbers, email, emergency contacts, lease documents, meter photos, bills, "
                 "payment reference codes, maintenance requests and notification tokens.",
                 "They are used only to run rental management. A tenant's records are visible to that tenant and their landlord. "
                 "We do not sell data. Hosting providers and Google Firebase (notifications) process it for us.",
                 "Data is sent over HTTPS and kept while the account is active or as the law requires.",
                 f'To access, correct or delete your data, email {mail} or see <a href="/delete-account">account deletion</a>.')


@router.get("/delete-account")
def delete_account():
    return _page("Delete your Haven Heights account",
                 f"Email {escape(settings.support_email)} with the phone number on your account.",
                 "We verify the request, then delete the account and its personal data within 30 days, "
                 "except records we must keep by law.")
