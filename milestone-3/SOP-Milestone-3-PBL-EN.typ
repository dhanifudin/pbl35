#import "style.typ": *
#show: doc => conf(title: "SOP: Milestone 3 (Final) Submission, PBL", lang: "en", doc)
= SOP: Milestone 3 (Final) Submission, PBL
<sop-milestone-3-final-submission-pbl>
This SOP is for PBL students of the Informatics Engineering (TI) and Business Information Systems (SIB) study programmes, Semesters 3 and 5, Department of Information Technology, Politeknik Negeri Malang, Odd Semester 2026/2027.

This is the English version of the Indonesian SOP. If the two differ, the Indonesian version applies.

#horizontalrule

== 1. Purpose
<purpose>
Milestone 3 is the last stage of PBL. This SOP explains what your team must submit, when, and how.

- #strong[Demo Day:] Week 17, Monday 14 to Friday 18 December 2026.
- #strong[Submission deadline:] Friday 25 December 2026, 23.59 WIB.

== 2. Principles
<principles>
#block(sticky: true)[Keep these six points in mind.]

#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Principle], [What it means for your team],),
    table.hline(),
    [One submission], [All team documents are sent together through one Google Form (Sections 5 and 13)],
    [Build on the earlier report], [You complete the Milestone 2 Report. You do not start from zero (Section 6)],
    [Free design], [Your team chooses the design of the report, user manual, poster and video. What matters is that they are complete and contain the required content (Sections 6 to 9)],
    [Every member has a role], [Do your part and record it in the logbook. Lecturers assess the work and check your contribution (Section 11)],
    [Your contribution is visible], [Show it through the logbook, repository history, the contribution table in the report, and the 360 assessment (Section 11)],
    [Users come first], [Make the user manual, poster and video easy to understand for users or partners, not for lecturers (Sections 7 to 9)],
  )]
  , kind: table
  )

== 3. Who Follows This SOP
<who-follows-this-sop>
- All PBL teams of TI and SIB, Semesters 3 and 5, in every class.
- #strong[The rules are the same for every class:] the documents to submit, the deadline, how to submit, the live demo, and the 360 assessment.
- Only the content that depends on a course differs: final QA (Semester 5), ML model evaluation (TI Semester 5), and query notes (Semester 3).
- Each team submits #strong[one set of documents];. The team leader fills in the form.
- The report content rules in the Milestone 2 SOP and the Milestone 2 Report Template (both in Indonesian) still apply. This SOP only adds what is new in the final stage.

=== Document map
<document-map>
#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Question], [What you prepare],),
    table.hline(),
    [What did the team build, and what is the result?], [Final report (Section 6)],
    [How do people use the product?], [User manual (Section 7)],
    [How do you introduce the product to others?], [Poster (Section 8) and promotional video (Section 9)],
    [What do you bring to the demo?], [Presentation slides and repository (Section 10)],
    [Who did what?], [Contribution table in the report and the second-round 360 assessment (Section 11)],
  )]
  , kind: table
  )

== 4. Schedule
<schedule>
#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Activity], [Time],),
    table.hline(),
    [Demo Day (Week 17)], [#strong[Monday 14 to Friday 18 December 2026];. Check your class\'s day and session in the PBL Demo Day Schedule (PBL document folder). Every class demos live],
    [Second-round 360 form opens], [Monday 14 December 2026. It closes together with the submission deadline],
    [PBL operation survey opens], [Monday 14 December 2026. It closes together with the submission deadline],
    [Deadline for all documents], [#strong[Friday 25 December 2026, 23.59 WIB];],
  )]
  , kind: table
  )

== 5. Required Documents
<required-documents>
#block(sticky: true)[Your team submits the seven items below. PDF file names follow the pattern `M3_<Class>_<TeamName>_<Type>.pdf`. In the table, `M3_…` is short for `M3_<Class>_<TeamName>`. Keep the type words in Indonesian (Laporan, Manual, Poster, Slide).]

#figure(
  align(left)[#table(
    columns: (6.02%, 26.51%, 33.73%, 33.73%),
    align: (auto,auto,auto,auto,),
    table.header([No], [Document], [Format], [File name or link],),
    table.hline(),
    [1], [Final report (Laporan Akhir)], [One PDF file], [`M3_…_Laporan.pdf`],
    [2], [User manual], [One PDF file], [`M3_…_Manual.pdf`],
    [3], [Poster], [Print-ready PDF, A2 portrait], [`M3_…_Poster.pdf`],
    [4], [Presentation slides], [One PDF file], [`M3_…_Slide.pdf`],
    [5], [Code repository (where the code is stored)], [Git link with the #emph[tag] `milestone-3`], [Written in the form],
    [6], [Promotional video], [#emph[Unlisted] YouTube link], [Written in the form],
    [7], [Second-round 360 assessment], [Separate form, filled in by each member], [Link announced in the PBL WhatsApp group and document folder],
  )]
  , kind: table
  )

Example file name: `M3_TI-2A_SIMPAN_Laporan.pdf`. Items 1 to 4 are uploaded to the form. Items 5 and 6 are written as links. Item 7 is filled in by each member.

#strong[You must also fill in the PBL operation survey];, once, individually. It is used to improve how PBL is run, not to assess you. It is not one of the seven documents and does not affect your grade. The link is announced in the PBL WhatsApp group and document folder.

The final QA report (Semester 5) and the ML model evaluation (TI Semester 5) are #strong[not] separate files. Put them in the final report: QA in Chapter 4, model evaluation in Appendix F.

== 6. Final Report
<final-report>
#block(sticky: true)[The final report is #strong[your Milestone 2 Report, completed];. You do not rewrite it.]

#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([What you do], [Details],),
    table.hline(),
    [Change the cover title], [\"Laporan Milestone 2\" becomes \"Laporan Akhir\" (Final Report), with the new month and year],
    [Remove the Status Sheet (Lembar Status)], [It is only used in Milestone 2],
    [Complete Chapters 3 and 4], [Add the features finished in Weeks 13--16 and their test results],
    [Write Section 4.6], [Compare the final results with the success criteria in Section 1.5],
    [Write Sections 5.4 and 5.5], [Conclusions, then lessons and suggestions. Also write the feedback from Demo Day and what your team did afterwards],
    [Complete Sections 5.1--5.3], [Plan and results, member contributions, changes and risks up to the end],
    [Add the Weeks 13--17 logbook], [In Appendix B],
    [Update the appendices], [Screenshots (A), reference documents (C), extra documents requested by lecturers (D), list of links (E), ML model notes (F, TI Semester 5), query notes (G, Semester 3), and the AI use statement (H)],
  )]
  , kind: table
  )

Number every table, figure and code listing, and mention each one in the text. Links to websites or other files follow the rules in the Milestone 2 SOP, Section 13.

#strong[Demo.] Attend on your class\'s day and session in the PBL Demo Day Schedule. #strong[The demo must be live:] run and show the application during the session. A video does not replace the demo.

== 7. User Manual
<user-manual>
The user manual explains how to use your team\'s product. Write it for #strong[users or partners];, not for lecturers. Someone seeing the product for the first time must be able to use it by reading this manual alone.

#strong[Format.] One PDF file. Free design and no page limit. Usually 10 to 25 pages are enough.

#block(sticky: true)[#strong[Required content.]]

#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Part], [Content],),
    table.hline(),
    [Cover], [Product name, team name, class, month and year],
    [Introduction], [What the product is for and who uses it],
    [How to open the product], [Required device or browser, application address or how to install the APK, and how to sign in],
    [Roles and test accounts], [Types of user and a sample account for each. Never write the password of a real account],
    [Main flow], [Steps from start to finish, with screenshots],
    [Guide to each main feature], [For each feature: its purpose, steps, and screenshots],
    [If something goes wrong], [Common error messages or problems and how to solve them],
    [Contact], [How to reach the team],
  )]
  , kind: table
  )

#strong[The manual is complete when:] every main feature is covered, screenshots come from the final version, and the address and test accounts still work.

== 8. Poster
<poster>
Your poster must make people understand the product at a glance.

#strong[Format.] PDF, #strong[A2 portrait] (42 × 59.4 cm), print-ready, at least 150 dpi at print size. Free design. You may add a PNG copy of the poster for easy viewing. Printing is not required.

#block(sticky: true)[#strong[Required content.]]

- Product title and a one-sentence description.
- Team name, class, and study programme.
- The problem, then your product\'s solution.
- Main features with screenshots.
- Technology used.
- Summary of results, for example test results or user opinions.
- Partner or users, if any.
- QR code to the promotional video or the application.
- Institution logo and name.

== 9. Promotional Video
<promotional-video>
The promotional video introduces your product to potential users in an engaging way.

#strong[Format.] An #strong[#emph[unlisted] YouTube] link. Such a video does not appear in search, but anyone with the link can watch it. Any length. A suggestion only: keep it short enough that people watch it to the end.

#block(sticky: true)[#strong[Required content.]]

- The problem users have.
- The product being used, not only still images.
- The benefit for users.
- Product name and team name.

#block(sticky: true)[#strong[Rules.]]

+ The link opens #strong[without signing in];, and you do not make the video private.
+ The sound is clear and on-screen text is readable.
+ Use only music, images and clips that you are allowed to use. Credit the source when needed.
+ Ask permission from people who appear. Do not show users\' personal data.
+ Do not delete the video or make it private before the final grades are out.

== 10. Repository and Slides
<repository-and-slides>
#strong[Code repository.] Send the Git repository link with the #emph[tag] `milestone-3`. A #emph[tag] is a marker on the final version of the code. Your repository contains:

+ A `README` file: how to run the product, and test accounts.
+ All source code, #strong[without] secrets such as passwords, API keys, or `.env` files.
+ Access for your class lecturers.

#strong[Presentation slides.] Submit the slides your team used in the demo as one PDF.

== 11. Second-Round 360 Assessment
<second-round-360-assessment>
Your contribution is checked once more through the 360 assessment form.

=== How to fill it in
<how-to-fill-it-in>
It works the same way as in the Milestone 2 SOP, Section 9.3.

- Fill it in yourself, once, with your Polinema account.
- Rate yourself and each teammate on four points: work contribution; responsibility and punctuality; teamwork and communication; attendance and involvement in meetings.
- Share 100 contribution points among all members, including yourself.

The form opens on Monday 14 December 2026 and closes with the submission deadline. The link is announced in the PBL WhatsApp group and document folder.

=== How your contribution is checked
<how-your-contribution-is-checked>
- Your answers are confidential. Only your class\'s PBL lecturers use them, and they are not written in the report.
- Each course lecturer calculates the average points you received from your teammates (your own rating is not counted).
- The lecturer compares that figure with the contribution estimate in Section 5.2 of the report, the logbook, and the repository history.
- If it differs from the figure in Section 5.2 by more than 15 points, the team is asked to explain why.
- The lecturer decides whether the contribution grade should be adjusted.

Fill in the contribution table in Section 5.2 together as a team, with evidence that can be checked.

== 12. Options and Team Situations
<options-and-team-situations>
#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([If], [What you do],),
    table.hline(),
    [You want to replace the demo with a video], [Not possible. Every class must demo live on the day and session in the PBL Demo Day Schedule],
    [The application will not run in class], [Talk to your class lecturer #strong[before] the demo so there is a way out, for example running it from a team laptop. The demo is still live],
    [A member is inactive or leaves], [Record it in the contribution table with evidence, and tell your class\'s reference lecturer (#emph[dosen rujukan];) before the deadline],
    [A file is larger than 100 MB], [Make it smaller, or send its link following the Milestone 2 SOP, Section 13, and write that link in the form\'s notes field],
    [You will be late], [Contact your class\'s reference lecturer #strong[before] the deadline. Late submission without notice is handled under the course rules],
  )]
  , kind: table
  )

== 13. Submission Steps
<submission-steps>
+ #strong[Complete the report.] Turn the Milestone 2 Report into the final report (Section 6).
+ #strong[Make the user manual, poster and video] following Sections 7 to 9.
+ #strong[Prepare the repository and slides] (Section 10). Make sure the #emph[tag] `milestone-3` exists.
+ #strong[Attend the demo] on your class\'s day and session in the PBL Demo Day Schedule (14--18 December 2026). Note the feedback, write it in Section 5.5 of the report, then improve the report, code, or other documents if needed.
+ #strong[Fill in the second-round 360 assessment and the PBL operation survey.] Every member fills in both (Sections 5 and 11).
+ #strong[Try every link] in #emph[incognito] mode (a private window, not signed in): video, repository, and application address.
+ #strong[Check completeness] with the list in Section 14.
+ #strong[Save the documents as PDF] with the names in Section 5. Each file is at most 100 MB.
+ #strong[Upload through the Milestone 3 Google Form] by Friday 25 December 2026, 23.59 WIB. The link is announced in the PBL WhatsApp group and document folder. The team leader uploads the four PDFs and writes the repository and video links.

== 14. Completeness Checklist
<completeness-checklist>
#par(hanging-indent: 1.6em)[☐#h(0.7em)Final report: cover titled \"Laporan Akhir\", Status Sheet removed, Chapters 1--5 complete (including 4.6, 5.4 and 5.5), Weeks 13--17 logbook included, and appendices updated.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Semester 5: final QA is in Chapter 4. TI Semester 5: final ML model evaluation is in Appendix F.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)The user manual contains every part listed in Section 7 and covers all main features.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)The poster is A2 portrait, a print-ready PDF, and contains all required content in Section 8.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)The promotional video is on YouTube (#emph[unlisted];), opens without signing in, and contains the required content in Section 9.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Presentation slides are in one PDF.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)The repository has the #emph[tag] `milestone-3` and a `README`, and contains no secrets.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Every member has filled in the second-round 360 assessment.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Every member has filled in the PBL operation survey (required, in addition to the seven documents).]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Every link has been tried in #emph[incognito] mode.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)File names follow Section 5 and each file is at most 100 MB.]


== 15. Academic Ethics, Copyright, and Privacy
<academic-ethics-copyright-and-privacy>
- Originality and AI use follow the PBL course plan (RPP). You may use AI as a tool, but you must understand and be able to explain the results. State your AI use in Appendix H of the report.
- Use only music, images, fonts and video clips that you are allowed to use in the poster, video and manual. Credit the source when needed.
- Do not show the personal data of users or partners (name, phone number, email, photo) without their permission. Use sample data, or replace the real data with made-up data.
- Do not put passwords, API keys or other secrets in the manual, poster, video, report or repository.

== 16. Contacts
<contacts>
Class reference lecturer: see the list in the PBL document folder.

PBL Coordinator: Dian Hanifudin Subhi, S.Kom., M.Kom. (dhanifudin\@polinema.ac.id)

PBL document folder: https:\/\/drive.google.com/drive/folders/1ihojXCwWLVCHyIHmGIm5OHN0xkZ8PXPU?usp=sharing
