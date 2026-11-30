# Harbor meeting notes

Actual persisted Render canvas version 9. Draft notes; memory approval is separate.

## Meeting

Title: Google Meet (Vexa capture) Date / time: 2026-10-18T14:50:17.557202+00:00 Speakers: Unknown Speaker Observed duration: 11 min 52 sec

## Summary

Harbor Inventory Demo will use Postgres SQL as the primary database, feature a Supplier Derivory CSV preview, block shipping until the Inventory Connection API passes, send immediate low‑stock email alerts, employ a Frappe Agent for corrections, and maintain an audit log. Nimbus Cold Chain is a separate project with a 50,000‑rupee budget pending approval.

## Decisions

• Postgres SQL will remain as the primary inventory database.

## Next steps

☐ Harbor_inventory — Block shipping until inventory connection passes

## Topics discussed

• Without the warehouse manager's approval, There will be no manual stock correction (00:36)

## Discussed and rejected

• MongoDB proposal rejected for this release (02:07)

## Open questions

• Confirm Postgres SQL will remain for this release.

## Details

Additional discussion · source excerpts

Only after that will the stock change (00:25)

Nobody can approve their own correction The person who submits the correction cannot approve it themselves (00:47)

May stock dashboard 30 October 2026 taw bana longka (01:30)

For stock changes Transcription is required (01:57)

Now switching to different project This is not a Harbor issue For Nimbus cold chain trucks need temporary sensor for refrigerated machines delivery (02:14)

Nimbus cold chain It is currently built in the scenario It has not been built Kripia, do not write In Notes in Harbor There is a budget of 50,000 rupees for Nimbus (02:33)

But it is not yet approved Nimbus will become a successful project We will automate it The biggest blocker in the Harbor inventory demo is getting a stop Final Recap for Harbor is Postgres SQL, React, Passed API, Shipping, Stay Blocked Until Recallation Passes (02:52)

Final Recap for Harbor is Postgres SQL, React, Passed API, Shipping, Stay Blocked Until Recallation Passes This is the end of today's meeting Thank you Thank you (03:08)

## Transcript appendix · source excerpts

(00:00) This meeting is about Harbor Inventory Demo

(00:05) and Warehouse Inventory Project

(00:08) For Harbor Inventory Demo, we could have decided to use Postgres SQL as the primary inventory database

(00:16) Harbor Inventory Demo, Supplier Derivory CSV preview will be shown

(00:25) Only after that will the stock change

(00:29) We must block shipping until inventory connection passes

(00:34) This is the hard rule

(00:36) Without the warehouse manager's approval

(00:44) There will be no manual stock correction

(00:47) Nobody can approve their own correction

(00:51) The person who submits the correction cannot approve it themselves

(00:58) We will use a frappe agent here, you know, helping agents
