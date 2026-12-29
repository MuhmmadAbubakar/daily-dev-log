# Phishing email headers

From my phishing analysis practice:

- Check the real sender domain, not just the display name.
- SPF, DKIM and DMARC results show whether the sending server was allowed to send for that domain.
- Reply-To pointing somewhere else is a common trick.
- Hover links before clicking and compare the domain letter by letter.
- Urgency plus a request for credentials or payment is the classic pattern.
