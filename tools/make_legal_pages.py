#!/usr/bin/env python3
"""Builds the legal and policy pages that payment gateways (Razorpay, PayU,
Cashfree, PhonePe, CCAvenue, Stripe India) check before they approve a site:

  contact.html   Contact us
  about.html     About us
  terms.html     Terms and conditions
  privacy.html   Privacy policy
  refunds.html   Cancellation and refund policy
  shipping.html  Shipping and delivery policy (for a service: how the booking is delivered)

Run:  python3 tools/make_legal_pages.py

Every business fact sits in FACTS below. A fact set to None shows on the page as a
highlighted blank, so nothing made up goes live. Fill the blanks, run this again,
and every page updates. PROPOSED holds rules we suggested that Vru must confirm.
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------- the facts. None = not known yet, shows as a highlighted blank ----------
FACTS = {
    "brand": "Pappi Chulo",
    "legal_name": None,          # exactly as on the PAN card and the bank account the gateway pays into
    "entity_type": None,         # sole proprietorship, partnership, LLP or private limited company
    "gstin": None,               # 15 characters, if registered for GST
    "address": "Ozran Beach Road, next to 9 Bar, Vagator, Goa 403509, India",
    "phone": "+91 90751 35343",  # from the Dream Website artifact, confirm it is right
    "email": "pappichulohostel@gmail.com",
    "desk_hours": None,          # e.g. "every day, 9 am to 11 pm"
    "grievance_officer": None,   # the name of the person who handles complaints and data requests
    "booking_url": "https://hotels.cloudbeds.com/en/reservation/IIcWEj",
    "effective": "18 December 2026",
}

# ---------- rules we proposed. They read as normal text but Vru must confirm each ----------
PROPOSED = {
    "free_cancel_hours": "72",   # cancel this many hours or more before check-in: full refund
    "late_cancel_charge": "the first night",  # charged for late cancellations and no-shows
    "refund_days": "7",          # working days for us to process a refund
    "min_age": "18",             # youngest age to stay in a dorm without a parent or guardian
    "reply_days": "2",           # working days to answer an email
}

BLANK_LABELS = {
    "legal_name": "Legal business name",
    "entity_type": "Type of business",
    "gstin": "GSTIN",
    "desk_hours": "Front desk hours",
    "grievance_officer": "Name of grievance officer",
}


def f(key):
    """A fact, or a highlighted blank when it is not known yet."""
    v = FACTS.get(key)
    if v:
        return html.escape(v)
    return f'<mark class="fill">[{BLANK_LABELS.get(key, key)}]</mark>'


def p(key):
    return html.escape(PROPOSED[key])


OPERATOR = f"{f('legal_name')} ({f('entity_type')}), trading as {f('brand')}"
EMAIL_LINK = f'<a href="mailto:{FACTS["email"]}">{FACTS["email"]}</a>'
PHONE_LINK = f'<a href="tel:{FACTS["phone"].replace(" ", "")}">{FACTS["phone"]}</a>'

PAGES = [
    ("contact.html", "Contact us"),
    ("about.html", "About us"),
    ("terms.html", "Terms and conditions"),
    ("privacy.html", "Privacy policy"),
    ("refunds.html", "Cancellation and refunds"),
    ("shipping.html", "Shipping and delivery"),
]

# ---------- page bodies ----------
BODIES = {}

BODIES["contact.html"] = f"""
<p class="lead">Questions about a booking, a refund or your stay? Talk to us. A real person answers.</p>
<div class="cards">
  <div class="card"><h2>Write to us</h2><p>{EMAIL_LINK}</p><p class="small">We reply within {p('reply_days')} working days, usually much faster.</p></div>
  <div class="card"><h2>Call or WhatsApp</h2><p>{PHONE_LINK}</p><p class="small">Front desk: {f('desk_hours')}</p></div>
  <div class="card"><h2>Find us</h2><p>{f('brand')}<br>{f('address')}</p><p class="small"><a href="https://www.google.com/maps/search/?api=1&amp;query=Pappi+Chulo+Hostel+Vagator+Goa" target="_blank" rel="noopener">Open in Google Maps</a></p></div>
</div>
<h2>Business details</h2>
<dl>
  <dt>Run by</dt><dd>{OPERATOR}</dd>
  <dt>Registered address</dt><dd>{f('address')}</dd>
  <dt>GSTIN</dt><dd>{f('gstin')}</dd>
  <dt>Email</dt><dd>{EMAIL_LINK}</dd>
  <dt>Phone</dt><dd>{PHONE_LINK}</dd>
</dl>
<h2>Complaints and your data</h2>
<p>If something went wrong, or you want to see, correct or delete the personal data we hold about you, write to our grievance officer, {f('grievance_officer')}, at {EMAIL_LINK}. We confirm we have your message within 48 hours and aim to resolve it within 15 days.</p>
"""

BODIES["about.html"] = f"""
<p class="lead">{f('brand')} is a party hostel on Ozran Beach Road in Vagator, North Goa, right next to 9 Bar. It has been running for eleven years.</p>
<p>The house is painted top to bottom by graffiti artists. There is a bar, a lawn, ping pong under a camouflage net, foosball, and dogs who think they own the place. Most guests arrive alone. Most leave with a crew.</p>
<h2>Where you sleep</h2>
<p>The Big Pappi, a 14-bed dorm for groups. Two small premium dorms. A women-only dorm. Private rooms. Every bed is booked through our own booking page, so you deal with us directly and pay no booking site fee.</p>
<h2>Who runs it</h2>
<p>{f('brand')} is run by {OPERATOR}, at {f('address')}.</p>
<p><a class="btn" href="{FACTS['booking_url']}" target="_blank" rel="noopener">See beds and prices</a></p>
"""

BODIES["terms.html"] = f"""
<p class="lead">These terms cover using this website and staying at {f('brand')}. By booking a stay, you agree to them. We have written them in plain words on purpose. If anything is unclear, ask us before you book.</p>

<h2>1. Who we are</h2>
<p>This website and the hostel are run by {OPERATOR}, {f('address')}. GSTIN {f('gstin')}. "We", "us" and "our" mean this business. "You" means the person booking and every guest on the booking.</p>

<h2>2. Booking</h2>
<p>You book on our booking page, run for us by Cloudbeds. A booking is confirmed only when you receive a confirmation email with a booking number. Please check the dates, room and names on it straight away and tell us of any mistake.</p>
<p>The person who books must be at least 18 and is responsible for everyone on the booking.</p>

<h2>3. Prices and payment</h2>
<p>Prices are in Indian rupees (INR) and are shown before you pay, including the taxes that apply, such as GST. The price you see at checkout is the price you pay for the stay.</p>
<p>Payments are handled by licensed payment partners through our booking page. We never see or store your full card number. Some rates must be paid in full when you book. Others ask for a deposit or for payment at check-in. Which one applies is shown before you pay.</p>

<h2>4. Cancelling and refunds</h2>
<p>Our <a href="refunds.html">cancellation and refund policy</a> is part of these terms. Read it before you book.</p>

<h2>5. Check-in and check-out</h2>
<ul>
  <li>Check-in is from 2 pm. Check-out is by 11 am. Early check-in and late check-out depend on availability.</li>
  <li>We can keep your bags before check-in and after check-out.</li>
  <li>Every guest must show a valid government photo ID at check-in. Guests from outside India must show their passport and a valid Indian visa. Indian law requires us to record these details, and to report foreign guests to the authorities using Form C.</li>
  <li>Guests under {p('min_age')} can stay only with a parent or guardian, who is responsible for them.</li>
  <li>If you cannot show valid ID, we cannot check you in. A stay refused for this reason is treated as a cancellation on the day.</li>
</ul>

<h2>6. Living together</h2>
<p>{f('brand')} is a party hostel, and a shared home. To keep it good for everyone:</p>
<ul>
  <li>Respect the other guests, the staff, the neighbours and the dogs. Harassment of any kind is not tolerated.</li>
  <li>Illegal drugs are not allowed anywhere on the property.</li>
  <li>Alcohol at the bar is served only to guests of legal drinking age under Goa law. Staff may ask for ID.</li>
  <li>Only booked guests may stay overnight.</li>
  <li>You pay for damage you or your visitors cause.</li>
  <li>Use the locker under your bed for valuables. Bring your own lock.</li>
</ul>
<p>If a guest seriously or repeatedly breaks these rules, puts others at risk or breaks the law, we may ask them to leave. The remaining nights of that stay are not refunded.</p>

<h2>7. Your belongings</h2>
<p>Please keep valuables locked away. We are not responsible for loss or theft of belongings left outside a locker, unless it happened because of our own carelessness. We keep things left behind for 30 days.</p>

<h2>8. Photos and videos</h2>
<p>We sometimes take photos and videos at the hostel and at our events, and may share them on this website and our social media. If you do not want to appear, tell the staff at any time. If you are already in something we posted and want it taken down, write to {EMAIL_LINK} and we will remove it.</p>

<h2>9. Things outside our control</h2>
<p>We are not responsible for failing to provide a stay because of events we cannot reasonably control, such as floods, storms, government orders, epidemics, power or water cuts across the area, or similar. If this stops us from hosting you, we will offer you new dates or a full refund.</p>

<h2>10. How far we are responsible</h2>
<p>As far as the law allows, our total responsibility to you for any booking is limited to the amount you paid for that booking. Nothing in these terms takes away the rights you have under the Consumer Protection Act, 2019, or any other law that protects you.</p>

<h2>11. This website</h2>
<p>The photos, videos, words and the graffiti art on this website belong to us or are used with permission. Please do not copy them for commercial use without asking. We try to keep the website accurate, but it may sometimes contain mistakes. Your booking confirmation is what counts.</p>

<h2>12. Changes to these terms</h2>
<p>We may update these terms. The version in force on the day you book applies to that booking.</p>

<h2>13. Law and disputes</h2>
<p>These terms follow the laws of India. If we cannot sort out a problem together, the courts in Goa will decide it.</p>

<h2>14. Contact</h2>
<p>{OPERATOR}, {f('address')}. Email {EMAIL_LINK}. Phone {PHONE_LINK}. Grievance officer: {f('grievance_officer')}.</p>
"""

BODIES["privacy.html"] = f"""
<p class="lead">This policy says what personal data we collect, why, who we share it with, and the rights you have. It follows India's Digital Personal Data Protection Act, 2023 and the Information Technology Act, 2000.</p>

<h2>1. Who is responsible for your data</h2>
<p>{OPERATOR}, {f('address')}, decides how your data is used. Under the law we are the "data fiduciary". Contact: {EMAIL_LINK}.</p>

<h2>2. What we collect</h2>
<ul>
  <li><b>When you book:</b> your name, email, phone number, country, dates, room, the number of guests, and whether you have paid. Card and UPI details go straight to the payment partner. We never see your full card number.</li>
  <li><b>When you check in:</b> a copy or the details of your government photo ID. For guests from outside India, passport and visa details. The law requires this.</li>
  <li><b>When you talk to us:</b> what you write to us by email, WhatsApp or social media.</li>
  <li><b>Photos and videos:</b> you may appear in photos or videos taken at the hostel or our events.</li>
  <li><b>When you visit this website:</b> basic technical data such as your device, browser and the pages you visit. See section 8.</li>
</ul>

<h2>3. Why we use it</h2>
<ul>
  <li>To take, confirm and manage your booking, and to take payment and give refunds.</li>
  <li>To meet the law: guest registers, ID records, tax records, and Form C reports for foreign guests.</li>
  <li>To keep guests, staff and the property safe.</li>
  <li>To answer your messages and look after you during your stay.</li>
  <li>To send you offers and news, only if you agreed to it. You can stop these at any time.</li>
  <li>To understand how people use this website and make it better.</li>
</ul>
<p>We use your data for these purposes because you gave it to us for your booking and agreed to it, or because the law requires it.</p>

<h2>4. Who we share it with</h2>
<p>We never sell your personal data. We share it only with:</p>
<ul>
  <li><b>Cloudbeds,</b> which runs our booking system.</li>
  <li><b>Payment partners</b> (banks and licensed payment gateways), to process payments and refunds.</li>
  <li><b>Government authorities,</b> when the law requires it, for example Form C reports to the immigration authorities and requests from the police.</li>
  <li><b>Service providers</b> who help us run the business, such as email and website hosting. They may use your data only to do work for us.</li>
</ul>
<p>Some of these providers store data on servers outside India. When they do, they must protect it as Indian law requires.</p>

<h2>5. How long we keep it</h2>
<p>We keep booking and ID records for as long as Indian tax and hotel laws require, and then delete them. We keep messages for as long as we need them to look after you. If you ask us to take down a photo or video, we remove it.</p>

<h2>6. How we protect it</h2>
<p>Access to guest data is limited to staff who need it. Our booking and payment partners use encryption and industry security standards. No system is perfectly safe. If a breach affects your data, we will tell you and the authorities as the law requires.</p>

<h2>7. Your rights</h2>
<p>You can ask us to:</p>
<ul>
  <li>tell you what personal data we hold about you and how we use it,</li>
  <li>correct, complete or update it,</li>
  <li>delete it, unless the law requires us to keep it,</li>
  <li>stop using it for offers and news,</li>
  <li>name someone who can use these rights for you if you die or cannot act.</li>
</ul>
<p>You can also withdraw a consent you gave. Write to our grievance officer at {EMAIL_LINK}. We may ask you to prove who you are first.</p>

<h2>8. Cookies and website data</h2>
<p>This website does not use cookies to identify you. We may use Google Analytics to count visits and see which pages are useful. It uses cookies and collects device and usage data, not your name. You can block or delete cookies in your browser settings.</p>

<h2>9. Children</h2>
<p>Bookings must be made by someone aged 18 or over. We collect data about a child only from their parent or guardian, for their stay.</p>

<h2>10. Grievance officer</h2>
<p>{f('grievance_officer')}<br>{OPERATOR}<br>{f('address')}<br>{EMAIL_LINK}</p>
<p>We confirm we have your complaint within 48 hours and aim to resolve it within 15 days. If you are not satisfied with our answer, you may complain to the Data Protection Board of India.</p>

<h2>11. Changes to this policy</h2>
<p>We may update this policy. The date at the top shows the latest version.</p>
"""

BODIES["refunds.html"] = f"""
<p class="lead">Plans change. Here is exactly what happens when you cancel, and how fast your money comes back.</p>

<div class="cards">
  <div class="card"><h2>{p('free_cancel_hours')} hours or more</h2><p>before check-in: cancel for free. Full refund.</p></div>
  <div class="card"><h2>Less than {p('free_cancel_hours')} hours</h2><p>before check-in: we charge {p('late_cancel_charge')}. The rest is refunded.</p></div>
  <div class="card"><h2>No-show</h2><p>If you do not arrive and did not cancel, we charge {p('late_cancel_charge')}. The rest is refunded.</p></div>
</div>
<p class="small">Check-in time is 2 pm, Goa time (IST). The hours count back from 2 pm on your check-in day.</p>

<h2>Rates that cannot be refunded</h2>
<p>Some special rates, for example discounted offers and New Year's week, are non-refundable. When a rate is non-refundable, the booking page says so clearly before you pay. If you book a non-refundable rate, the amount paid is not returned if you cancel, change or do not arrive.</p>

<h2>How to cancel</h2>
<p>Use the link in your booking confirmation email, or email {EMAIL_LINK} with your booking number. The time we receive your cancellation is the time that counts. We confirm every cancellation by email.</p>

<h2>Changing dates</h2>
<p>To move your stay, write to us before your check-in day. We will do our best to move you. If the new dates cost more, you pay the difference. A change made less than {p('free_cancel_hours')} hours before check-in counts as a late cancellation.</p>

<h2>Leaving early</h2>
<p>If you leave before your booked check-out date, the nights you do not stay are not refunded, unless we agree otherwise in writing.</p>

<h2>If we cancel</h2>
<p>If we cannot host you, for example because of a problem with the room or events outside our control, we refund everything you paid, or move you to new dates if you prefer.</p>

<h2>How you get your money back</h2>
<ul>
  <li>Refunds go back to the same card, UPI account or bank account you paid with.</li>
  <li>We process a refund within {p('refund_days')} working days of the cancellation.</li>
  <li>After that, your bank may take another 5 to 10 working days to show it in your account. This depends on your bank, not on us.</li>
  <li>Bank and currency conversion charges taken by your own bank are not refunded by us.</li>
</ul>

<h2>Booked through another website?</h2>
<p>If you booked through another website, such as Hostelworld or Booking.com, that website's cancellation rules apply and it handles the refund. Contact them first. We are happy to help if you get stuck.</p>

<h2>Questions or a problem with a refund</h2>
<p>Write to {EMAIL_LINK} or call {PHONE_LINK} with your booking number. Please talk to us before you raise a dispute with your bank. It is almost always faster.</p>
"""

BODIES["shipping.html"] = f"""
<p class="lead">We do not sell or ship physical goods. What you buy from us is a stay at the hostel, a service. This page explains how that service is delivered.</p>

<h2>How your booking reaches you</h2>
<ul>
  <li>As soon as your payment goes through, our booking system emails you a confirmation with your booking number. This usually takes a few minutes.</li>
  <li>If you have not received it within 24 hours, check your spam folder, then write to {EMAIL_LINK} or call {PHONE_LINK}. We will send it again.</li>
  <li>There is nothing to collect or post. No delivery charges apply.</li>
</ul>

<h2>How the stay is delivered</h2>
<ul>
  <li>Your stay is delivered at {f('brand')}, {f('address')}, on the dates in your confirmation.</li>
  <li>Check-in is from 2 pm. Check-out is by 11 am.</li>
  <li>Bring your booking number and a valid photo ID. Guests from outside India need their passport and visa.</li>
</ul>

<h2>If something goes wrong</h2>
<p>If we cannot provide the stay you booked, our <a href="refunds.html">cancellation and refund policy</a> explains what happens.</p>
"""

# ---------- the shell every page shares ----------
CSS = """
:root { --cream:#faf7f0; --ink:#111111; --pink:#ff4f9a; --yellow:#ffd23f; --line:3px; }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--cream); color: var(--ink); font-family: 'Londrina Solid', system-ui, sans-serif; font-weight: 400; font-size: 20px; line-height: 1.45; }
a { color: var(--ink); text-decoration-thickness: 2px; text-underline-offset: 3px; }
a:hover { color: #c2185b; }
:focus-visible { outline: 4px solid var(--pink); outline-offset: 3px; }
.top { position: sticky; top: 0; z-index: 5; background: var(--cream); border-bottom: var(--line) solid var(--ink); }
.top .in { max-width: 980px; margin: 0 auto; padding: 14px 20px; display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.logo { font-family: 'Dela Gothic One', 'Arial Black', sans-serif; font-size: 20px; text-decoration: none; text-transform: uppercase; }
.btn { display: inline-block; background: var(--pink); color: var(--ink); border: var(--line) solid var(--ink); border-radius: 999px; padding: 10px 20px; font-weight: 900; text-transform: uppercase; text-decoration: none; box-shadow: 4px 5px 0 var(--ink); }
.btn:hover { color: var(--ink); transform: translate(-1px,-1px); }
main { max-width: 980px; margin: 0 auto; padding: 40px 20px 60px; }
h1 { font-family: 'Dela Gothic One', 'Arial Black', sans-serif; font-weight: 400; text-transform: uppercase; font-size: clamp(34px, 7vw, 64px); line-height: 0.95; margin: 0 0 10px; }
.date { font-size: 17px; opacity: 0.75; margin: 0 0 26px; }
h2 { font-weight: 900; font-size: 27px; line-height: 1.1; margin: 34px 0 8px; }
.lead { font-size: 24px; line-height: 1.3; margin: 0 0 8px; }
p { margin: 0 0 12px; max-width: 70ch; }
ul { margin: 0 0 12px; padding-left: 22px; max-width: 70ch; }
li { margin: 0 0 6px; }
.small { font-size: 17px; opacity: 0.85; }
dl { display: grid; grid-template-columns: max-content 1fr; gap: 6px 20px; margin: 0; }
dt { font-weight: 900; }
dd { margin: 0; }
.cards { display: grid; gap: 18px; margin: 24px 0 12px; }
.card { background: #fff; border: var(--line) solid var(--ink); border-radius: 22px; box-shadow: 5px 6px 0 var(--ink); padding: 16px 18px; }
.card h2 { margin: 0 0 6px; font-size: 24px; }
.card p { margin: 0 0 6px; }
mark.fill { background: var(--yellow); color: var(--ink); padding: 0 4px; border-radius: 4px; font-weight: 900; }
footer { background: var(--ink); color: var(--cream); padding: 34px 20px 40px; }
footer .in { max-width: 980px; margin: 0 auto; }
footer nav { display: flex; flex-wrap: wrap; gap: 10px 22px; }
footer a { color: var(--cream); }
footer p { font-size: 16px; opacity: 0.85; margin: 18px 0 0; max-width: none; }
@media (min-width: 760px) { .cards { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 560px) { dl { grid-template-columns: 1fr; } dt { margin-top: 8px; } }
"""


def footer_links(prefix=""):
    links = "".join(f'<a href="{prefix}{fn}">{html.escape(t)}</a>' for fn, t in PAGES)
    return links


def shell(fn, title, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}, {FACTS['brand']}</title>
<meta name="description" content="{html.escape(title)} for {FACTS['brand']}, the party hostel on Ozran Beach Road, Vagator, Goa.">
<link rel="canonical" href="https://t0rr0s.github.io/pappichulo-website/{fn}">
<link rel="stylesheet" href="fonts/fonts.css">
<link rel="stylesheet" href="legal.css">
</head>
<body>
<header class="top"><div class="in">
  <a class="logo" href="./">Pappi Chulo</a>
  <a class="btn" href="{FACTS['booking_url']}" target="_blank" rel="noopener">Book a bed</a>
</div></header>
<main>
<h1>{html.escape(title)}</h1>
<p class="date">Last updated {FACTS['effective']}</p>
{body.strip()}
</main>
<footer><div class="in">
  <nav aria-label="Policies"><a href="./">Home</a>{footer_links()}</nav>
  <p>{OPERATOR}. {f('address')}. {EMAIL_LINK}. {PHONE_LINK}.</p>
</div></footer>
</body>
</html>
"""


def main():
    with open(os.path.join(ROOT, "legal.css"), "w", encoding="utf-8") as fh:
        fh.write(CSS.lstrip())
    for fn, title in PAGES:
        with open(os.path.join(ROOT, fn), "w", encoding="utf-8") as fh:
            fh.write(shell(fn, title, BODIES[fn]))
    blanks = [BLANK_LABELS[k] for k, v in FACTS.items() if v is None]
    print("built:", ", ".join(fn for fn, _ in PAGES), "+ legal.css")
    print("blanks still showing:", ", ".join(blanks) if blanks else "none")
    print("proposed rules to confirm:", ", ".join(f"{k}={v}" for k, v in PROPOSED.items()))


if __name__ == "__main__":
    main()
