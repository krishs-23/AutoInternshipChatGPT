# Filling applications with ChatGPT

## Before filling

Read `chatgpt.md`. Use only the selected browser's documented tools. Read the current profile, master resume, posting and tailored documents. Check for an existing application before opening a new one. Record the application URL, company, role and browser tab when available.

Use supported file upload tools, following their documentation. Replace any old resume with this job's tailored PDF and verify the displayed filename. A file on the executor is not automatically available on the user's computer. If upload is unavailable, provide the saved file and stop at the required upload step.

Handle sign-in through the browser's supported authentication flow or user handoff. Never store credentials in profile.json, notes or the repo. Preserve the current tab on errors and report the visible issue. Do not invent a new account or reset a password.

## Fill and verify

1. If **Fill with AutoInternship** is visible, click it. Read its report and compare Filled and Already filled fields against the profile. The button deliberately leaves resume uploads to the assistant/user. A cloud browser will usually require manual field filling through browser tools.
2. Match fields by their visible labels. Use the host's supported fill/select/click methods. For custom dropdowns, inspect the options after opening, select the truthful option, and verify it stuck. Do not mutate the page with injected scripts or replace alert handlers.
3. Check fields parsed from a resume. School, employer, job title, dates and role descriptions must match the source. A project must not become paid employment. A past employer's location must not become the user's address. Fix parse errors on the current step.
4. Complete open-ended answers with supported facts, in the user's writing style and the stated word limit. Do not invent experience or choose the highest skill rating just because a tool appears on the resume. Use an explicitly saved self-rating or a form rubric that maps directly to documented facts. A class project alone does not establish beginner/intermediate/expert. Otherwise ask only for required ratings not supported by a rubric. Unknown experience is not automatically zero or intermediate.
5. On multi-step forms, verify required fields and the button's effect before advancing. Update the application record after each step. A button labeled Submit can transmit an application even when more screens follow; without Submit authorization, stop whenever its effect is ambiguous. This is particularly important on iCIMS.
6. Read the final review page. Fix mistakes only through supported UI navigation that preserves entered data. If it cannot be safely corrected, record the exact correction and mark `Needs you`.

## Truthful answers

- Graduation year, date, class standing and GPA: exact values from the current profile/master. If no true dropdown choice exists, leave it and record a blocker. Never pick the closest year or change GPA scale.
- Work authorization and sponsorship: use the saved answer appropriate to the question's time scope. Do not infer legal status or reinterpret visa rules. Ambiguous required questions need user input.
- Government ties and voluntary self-identification: only explicit user-provided answers, including decline. Never infer from a name, photo, school or resume.
- Preferences such as travel, shifts, salary and start date: use saved preferences. Relocation willingness does not imply unrestricted travel or availability.
- Previous employment, relatives at a company and referral source: absence from a resume does not prove No. Use explicit answers or ask when required. Report the actual source of the posting, never invent a referral or named job board.
- Consent, certification and signatures: follow `submitting.md` and the host's approval rules. Never accept a factual statement that conflicts with the user's profile.
- Transcripts: attach the user's actual transcript if requested and available. Never invent grades.
- Optional questions without a known answer: leave blank when permitted. Group missing required questions in one concise message.

Save reusable answers only when the user supplies them. Update profile.json and remind the user to restore that backup in the extension if the two diverge. A company-specific essay is not a reusable saved answer.

## Site-specific notes

- **Workday:** use resume autofill if offered, then check every employer/title/description and remove only demonstrably erroneous parsed entries through the UI. The extension tidies wrapped descriptions; verify its changes. Re-run Fill on each step. Check the final review page for contaminated work descriptions.
- **SmartRecruiters:** prefer the actual application resume field, not a separate Easy Apply area. The extension may expose **Resume file (AutoInternship)** for otherwise inaccessible upload components. Verify the form shows the filename after attachment.
- **iCIMS:** inspect Candidate Profile to replace a resume saved from an older application. The extension's **Open this form on its own page** link may expose embedded forms. Follow observed links, never construct hidden step URLs. Some Submit buttons can send the application before the last demographic form; stop in Review mode.
- **Frames:** use documented frame support or observed links to the actual form. Missing fields do not prove a frame exists. Inspect before acting.
- **Dialogs/CAPTCHAs:** use the browser's documented dialog handling and approval/handoff process. Never reload a blocked filled form blindly or bypass verification.

## Record and tracker

Write application-record.md as the form is filled:

```markdown
# Application: Role at Company
- Posting: URL
- Form: URL
- Resume: exact tailored filename and upload verification
- Cover letter: filename or none
- Status: preparing / ready to submit / Needs you / submitted with confirmation

## Fields
| Field | Entered |
|---|---|

## Written answers
Exact question and answer, including changes the user made.

## Agreements
Exact agreement, action and approval where required. Never log secrets.

## Left for you
Unresolved fields, uploads, sign-ins or corrections.

## Timeline
Dated factual events, including observed submission confirmation.
```

Use `scripts/tracker.py add <tracker.xlsx> --set company=... --set role=... --set term=... --set posting_url=... --set folder=... --set resume=... --set status="Ready to submit"` only when actually ready. Use `Needs you` for missing uploads/answers or blocked access, `Skipped` for clear ineligibility, and `Submitted` only after observed confirmation or the user's explicit report. Include next_step for blockers. Persist the files after each application.
