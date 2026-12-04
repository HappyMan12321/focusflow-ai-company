# Prototype browser verification

The [static sample](../company/outputs/prototype/index.html) was opened directly from disk in Chrome 158 on December 3, 2026. It rendered at 1,440 and 390 pixels wide without horizontal overflow or page script errors during the checks. The [desktop preview](prototype-preview.png) shows the page before interacting.

- The primary CTA pointed to the walkthrough.
- With the supplied 90-minute budget, the draft scheduled the 40-minute revision followed by the 35-minute review and deferred the 30-minute task. Approval revealed a copyable plan.
- Duplicate selections, an over-budget plan, an empty manual plan and an overdue hard commitment each blocked approval.
- Reset restored the original scenario. Selecting a valid order manually enabled approval.

These checks exercise the browser simulation. A future pilot would need separate testing for live model responses, data handling, instrumentation and supported browsers.

## Overdue commitment recheck

Keep **Promised review** marked as a hard commitment and set its deadline to **−1**. Both the simulated draft and the manual plan show “Promised review is already overdue.” Approval remains disabled when the task is omitted from the manual plan and when it is scheduled. Reset changes the deadline back to the default, after which the draft can be approved and copied. All five targeted checks passed in Chrome.
