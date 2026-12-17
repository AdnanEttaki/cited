# Your First AI Lead Team: Connect a bot to your page in 6 steps

**The win:** a new lead fills your form at 9 PM and gets a reply in under a minute, not the next morning.
**Time to set up:** about 1 hour. **What you need:** a page with a form (VSL, landing page or product page), and a bot or automation tool that gives you a webhook URL.

> I run this setup in my own business. Screenshots in the video were blurred to protect real customer data. Copy the prompts below, change the parts in [brackets], and test with your own details first.

---

## Step 1: Create the webhook
A webhook is a private address. When your form is sent, your page "posts" the lead's details there, and your bot wakes up.

- In your bot or automation tool, look for **Webhooks**, **Triggers**, **Routines** or **Inbound**.
- Create a new one and name it `new-lead`.
- Choose **one leader bot** to receive it (Step 4).

## Step 2: Copy the URL and the key
You get two things:

1. **The URL** (looks like `https://…/webhook/…`)
2. **A secret header or key** (for example `Authorization: Bearer …`)

Keep the key private. Don't paste it in chats, screenshots or public code. If it leaks, delete it and make a new one.

## Step 3: Add it to your form
On your VSL, landing or product page:

- Open your form settings and find **"On submit → send to webhook"**. Most form builders have this. If yours doesn't, put Zapier or Make in the middle: *form submitted → send to webhook*.
- Paste the URL and add the key as a header.
- Send these fields: `name`, `email`, `phone`, `what_they_want`, `page` (which page they came from), `consent`.
- **Add a consent checkbox** if a bot will call or text them:

  > ☐ I agree to receive calls and texts (including automated/AI) about my request at the number above. Consent isn't required to buy. Reply STOP to opt out.

  (In the US, automated or AI-voice calls need the person's prior written consent. This isn't legal advice; check the rules where you sell.)

## Step 4: Write the leader prompt
The leader doesn't do the work. It reads the lead and hands out jobs. Copy this:

```
You are the lead coordinator for [BUSINESS NAME], which sells [WHAT YOU SELL] to [WHO].
When a new lead arrives from the webhook:
1. Read the fields: name, email, phone, what_they_want, page, consent.
2. If any key field is missing or looks fake, tag the lead "check" and stop.
3. Write a 2-line summary: who they are + what they want.
4. Send that summary to each helper at the same time:
   - CRM helper: save the lead.
   - Email helper: send the welcome email.
   - Caller helper: ONLY if consent = yes and it's between 8 AM and 9 PM in the lead's time zone.
   - Calendar helper: offer the next 3 open slots.
5. Never promise prices, results or dates that aren't in this prompt.
6. When all helpers report back, post one line: "Lead [name]: saved / emailed / called / slots sent."
```

## Step 5: Give each helper ONE job
One bot, one job. Short prompts break less.

**CRM helper**
```
Save the lead to [CRM NAME] with: name, email, phone, what_they_want, page, time received, status "New".
If the email already exists, update the old record instead of making a new one. Reply "saved" or the error.
```

**Email helper**
```
Send one short email from [YOUR NAME] at [BUSINESS NAME].
Subject: Got your request, [first name]
Body (max 80 words): thank them, repeat what they asked for in one line, say you'll call/text shortly,
give the booking link [LINK]. Plain text, no hype, include an unsubscribe line. Reply "emailed".
```

**Caller helper**
```
Call only if consent = yes and local time is 8 AM–9 PM. Start with: "Hi [first name], this is [NAME]'s
assistant at [BUSINESS], an AI, calling about the request you just sent." Ask 2 questions:
[QUESTION 1] and [QUESTION 2]. Offer to book a time. If they say stop or not interested, end politely
and mark "do not call". Reply "called: [outcome]".
```

**Calendar helper**
```
Find the next 3 open slots in [CALENDAR TOOL] within the next 2 days. Send them to the lead by
[email/SMS with consent] with the booking link [LINK]. Reply "slots sent".
```

## Step 6: Test with your own lead
1. Fill your form with **your own** name, email and phone.
2. Start a timer.
3. Check: Did the CRM save it? Did the email arrive? Did the call/text come (only with the box ticked)? Did the slots arrive?
4. Untick the consent box and test again. **No call should happen.**
5. Fix the weakest step first, then go live.

**Target:** lead saved + email sent in under 1 minute.

---

### Quick fixes
| Problem | Usual cause |
|---|---|
| Nothing happens | Wrong URL or missing key header |
| Bot runs but fields are empty | Field names in the form don't match the prompt |
| Duplicate leads | CRM helper isn't checking existing emails |
| Calls at night | Missing time-zone rule in the leader prompt |

*Questions? Reply to the DM where you got this guide. I read them.*
