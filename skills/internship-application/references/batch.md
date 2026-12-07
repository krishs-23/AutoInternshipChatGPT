# Batch applications

Process applications sequentially by default. Do not require parallel agents, model overrides or shared browser tab groups. Follow the host's delegation rules if the user explicitly asks for parallel work. Serialize all browser work and tracker writes.

1. Retrieve the latest profile, tracker and queue. Run `find_internships.py --folder <folder> --tidy` to remove duplicates and invalid queue entries. The inherited queue favors recognizable companies; explain that this is ordering, not a fit score. Honor a user's requested roles, companies and ordering.
2. Create a new scratch postings folder for this batch. Run `fetch_posting.py --jobs <jobs.txt> --pick N --out-dir <scratch/postings> --tracker <tracker.xlsx> --profile <profile.json>`. Read both `picks` and `to_judge`. Verify eligibility from the quoted requirements, including graduation and sponsorship at every class year.
3. Work only on the selected postings. Log clear skips with reasons. Keep borderline opportunities visible when requested. Use `--refill` with the number missing and the same output folder when a posting drops out. Stop after five refills or an empty queue; report a smaller completed batch honestly.
4. Prepare each application's tailored resume, cover letter where useful/required, and written answers using `tailoring.md` and `overleaf.md` for LaTeX. Do not edit the master. Validate and render the documents before saving.
5. Use one combined editorial checkpoint when the user requested review or a material ambiguity needs resolving. Existing authorization covers routine preparation and form filling. Do not ask again for facts already in the profile.
6. Fill one application at a time using `filling.md`. Preserve its tab and application-record.md when waiting for sign-in or an upload. Continue independent preparation on other applications when possible; do not restart filled forms.
7. Only Submit mode permits final submission. Recheck the current form, resume and company immediately before submitting, following `submitting.md` and the host's approval requirements. A changed tab, unresolved question or missing file blocks submission.
8. Update and persist the record and tracker after each application. End with one line per role: submitted with observed confirmation, ready for review, skipped with reason, or the exact remaining step.

Do not schedule retries, create accounts, send recruiter messages or solve assessments as an incidental part of a batch.
