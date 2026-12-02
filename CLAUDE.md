# Project notes

## Scheduling
- Always use **Cal.com** for scheduling requests (the user's standing instruction).
- Account: username `heavyacquisition` (Heavy Acquisition). Connect via Cal.com's agent quickstart (https://cal.com/docs/agent-quickstart.md, device authorization); never print or commit tokens.
- Main booking link: https://cal.com/heavyacquisition/machine-buyer-strategy-call (event type id 8148411, 15 min, attendee phone, schedule "Heavy Acquisition — US calls": Mon–Fri 15:00–01:00 (next day) + Sat 16:00–20:00 Europe/Zurich = 9:00 AM–6:30 PM Eastern; 30-min slots; 4 rolling days; max 4 bookings/day).
- "Redirect on booking" needs a paid team plan; the landing page fires the Meta Pixel `Schedule` event from the embed's booking-success signal instead.
- Webhook (id 9bc3f81a-3b54-492b-8242-6609d8a32fdf) on event type 8148411: trigger BOOKING_CREATED → the user's agent (Youri) automation endpoint. The `Authorization` custom header is added by the user in the Cal.com UI; never request or store that token here. Phone is in `responses.attendeePhoneNumber`, `responses.location.optionValue` and `attendees[0].phoneNumber`.
