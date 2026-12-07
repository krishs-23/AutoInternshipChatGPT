# AutoInternship

A Chrome extension that fills job applications from a profile you save once, then leaves the rest to ChatGPT. It never submits, and never overwrites what's already filled, apart from tidying work descriptions Workday copied badly from your resume.

- **Solid green outline**: filled from your profile.
- **Dashed amber outline**: still empty, for you or ChatGPT.

## Install

This fork is loaded unpacked; it is not the upstream Chrome Web Store release.

1. Download or clone this repository.
2. In Chrome or Edge, open the extensions page and enable Developer mode.
3. Choose **Load unpacked** and select this repository's `autointernship` folder.
4. Open its profile page and fill in your details or restore your profile backup.

Opera compatibility has not been verified. A local extension is not installed in ChatGPT's cloud browser. Use the optional extension only in a supported browser you have explicitly selected for the task. Otherwise ChatGPT can use its own available browser tools.

If switching from the upstream extension, export its profile backup first and restore it into this version. Disable the other copy to avoid two Fill buttons. The upstream store release does not contain this fork's graduation-date fix.

## Set up your profile

Fill in the profile page once. Put your current school first under Education. Attach your resume PDF (from Overleaf: **Download PDF**).

**Download backup** saves your profile as `profile.json`. Put it in your job-search folder so the `internship-application` skill can use it, or use **Restore from backup** to move your profile to another browser.

## Fill an application

Click **Fill with AutoInternship** on the right edge of the application page. A panel lists what was filled, what was already filled and what's left. You can also use **Fill this page** in the popup or **Alt+Shift+F**; those also attach your stored resume, but the page button doesn't.

On forms with several steps (Workday's **Save and Continue**), fill again on each step. Running it twice is safe.

iCIMS shows its last step's forms (veteran, disability) in a frame. AutoInternship adds an **Open this form on its own page** link above it; open it there and fill as usual.

Some forms (SmartRecruiters) keep their upload box inside the site's own page components, where ChatGPT's browser tools can't reach it. AutoInternship adds a plain box below it, such as **Resume file (AutoInternship)**. A file put there goes to the form's box, and a line under it says whether the form shows it.

On Workday's work experience step, it also tidies each job's description that Workday copied from your resume: it joins lines broken in the middle of a sentence, puts back the first "•", and removes another section's heading or the next job's first line copied in at the end. The panel lists what it changed. A description it can't sort out is left as it is and listed as left. It also turns your phone number into the plain digits Workday's phone box takes when Workday copied it with a "+1" and brackets, and lists a job's company box that ends with that job's location, or that sits beside an empty location box.

## Use with ChatGPT

With browser control available, the `internship-application` skill in this repo reads your answers from `profile.json` and clicks the Fill button itself on each page. Then it reads the same report from the page text and works only on what's left, which is faster and uses far fewer tokens than filling every field.

## What it fills

Name, contact details, address, links, education, student questions (graduation, class standing, term, dates), work history, work authorization, sponsorship, relocation, government ties, salary, start date, your saved answers and your resume. That includes text boxes, dropdowns (including Greenhouse, Workday, Oracle, iCIMS and SmartRecruiters's custom ones), radio buttons (including Yes/No buttons drawn by the site) and "select all that apply" checkboxes, and questions and choices written as plain text beside their box (as on iCIMS's self-identification forms).

- **Sponsorship** has two answers: "now or in the future" and "for the internship itself". A question only about this internship (or "now" without the future) gets the internship answer, even over a saved answer. If a question could mean either, it's filled only when both answers match.
- **Voluntary self-identification** (gender, pronouns, Hispanic or Latino, race, veteran, disability, LGBTQ+, transgender, sexual orientation) is filled only with the choice you pick for each, including "Decline to answer". "Not set" leaves it for you.
- **Saved answers** teach it new questions: if the question itself (not a sentence before it) contains your phrase as whole words, it uses your answer. When several phrases fit, the longest wins.

It always leaves these for you or ChatGPT: open-ended questions, cover letters, consent and "I certify" checkboxes, religion and marital status questions, ID numbers, date of birth, bank details, the location boxes of a past job or school (your own address never goes there), the details box of an "Other" choice, and anything it can't match confidently.

## Privacy

Your profile and resume stay in this browser. AutoInternship makes no network requests. The Fill button appears only on the application sites listed in `manifest.json` (Greenhouse, Lever, Ashby, Workday and others), and only a real click starts a fill, so a web page can't start one by itself. You can hide the button on the profile page. Some job sites restrict automated tools in their terms, so review every application before you submit it. The full policy is in [PRIVACY.md](PRIVACY.md).

## If something goes wrong

- **Nothing happens on an embedded form:** open the form on its own page.
- **A field stayed amber or didn't stick:** pick it yourself or let ChatGPT. Add a saved answer for questions you see often.
- **No Fill button:** it shows only on the listed sites, once the page has a form. Check it's turned on in the profile page. If you just reloaded the extension, reload the page too.
- **Resume didn't attach:** some sites block scripted uploads. Attach it yourself.

For developers: field matching is the `RULES` list in `autofill.js`, and the Fill button and report panel are in `bridge.js`.

Graduation dropdowns require an exact matching date/year (including equivalent month abbreviations). If the form does not offer your real value, the extension leaves it for review.
