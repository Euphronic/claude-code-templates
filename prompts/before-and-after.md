<!-- Ten better prompts, each with context, goal, constraints, a definition of done and proof. The weak versions and what they produce are on the page: https://euphronic.com/en/vibe-coding/prompt-examples/ -->
# Ten better prompts

A good prompt says what you want, who it's for, what you're starting from, the constraints and how you'll know it's done. Replace the details with your own. The page linked above also shows the weak version of each prompt and what it typically produces.

## 1. A simple website

You want a one-page website for a small business, say a café.

```text
Build me a one-page website for a small café in the town centre.
Who reads it: people nearby looking for our opening hours and where to find us.
Goal: get them to call or come in. Phone number and address matter most.
Content: name, one sentence about us, opening hours, address with a map link, phone.
Constraints: plain HTML and CSS, no frameworks, one font, no animations.
Don't invent details you don't know. Mark them [FILL IN].
Done means the page fits in the preview at 390 and 1366 pixels wide with nothing overflowing.
At the end, send me a screenshot at both widths.
```

## 2. Fixing a bug

The contact form on your site has stopped working.

```text
On the Contact page, nothing happens when I click Send.
The form isn't sent and no error appears.
It worked yesterday. Today we changed the site header.
The error message I see: [paste the error text or a screenshot]
First find the cause and tell me in one sentence. Don't change anything until then.
Then fix only what causes the bug.
Done means the form sends a test message in the preview.
Show me what you ran and what came out.
```

## 3. A summary from Excel

You have a spreadsheet of expenses and want a monthly summary.

```text
The file data/expenses-2026.xlsx has a sheet called Expenses with the columns Date, Category and Amount.
I want a summary: total spending for each month and each category,
as a table of months × categories.
Don't calculate the numbers in your head. Write a script for it and show it to me.
Only read the original file. Save the result as a new file, summary-2026.xlsx.
Done means the grand total of the table matches the total of the Amount column.
Give me both numbers.
```

## 4. An e-mail draft

You need to tell a supplier that you're moving a deadline.

```text
Below is the whole thread with the supplier: [paste the thread]
I'm their customer and we've worked together for a long time.
Goal: move the delivery date by one week and keep the relationship good.
Tone: polite, matter-of-fact, 120 words at most.
Don't promise anything that isn't in the thread. Mark anything you don't know [FILL IN].
Write a draft only, send nothing.
Below the draft, list the points the sender is waiting for an answer on,
and for each one, where the draft answers it.
```

## 5. Summarising a long PDF

You have a forty-page contract and little time.

```text
I'm attaching a lease agreement, 40 pages long.
I need to decide whether to sign it.
I mainly care about notice periods, penalties and who pays for repairs.
Summarise it in 10 points at most. Give the page number for each point.
Separate what the contract literally says from how you interpret it.
At the end, list anything that's unclear or missing.
If you can't read some part, say so.
```

## 6. A small automation

You want your PDF invoices listed neatly in one table.

```text
PDF invoices arrive in my Invoices folder.
I want a script that pulls the supplier, due date and amount from each new invoice
and adds them as a row to the file invoices.csv.
Constraints: only read the PDFs, don't move, delete or send anything.
If you can't find a value, leave the cell empty and log it in errors.txt.
Done means the script processes the three sample invoices in Invoices/test
and you show me the resulting invoices.csv.
Then explain how I run it myself.
```

## 7. A design change

The page works, but something about it bothers you.

```text
I'm attaching a screenshot of the home page. I've circled in red what I don't like.
1. The heading is too big, make it about a third smaller.
2. The Order button gets lost. Give it the site's accent colour.
3. There's too little space between sections.
Change nothing else: not the colours, fonts or text.
Check it in the preview on mobile and desktop, in light and dark mode.
Send me a before and after screenshot.
```

## 8. A security check

Before you publish a site or tool, you want to know it has no holes.

```text
Go through the project from a security point of view. Don't fix anything, only look.
Check in particular:
- passwords and API keys in the code and in the git history,
- whether .env is in .gitignore,
- what is publicly visible on the site and shouldn't be,
- forms: what happens if someone sends nonsense or a very long text.
For each finding give the file, line, severity and a suggested fix.
Sort the findings from most to least serious.
If you find nothing, tell me exactly what you went through.
```

## 9. Checking a fact

You need a current figure, such as the price of a service.

```text
Find the current prices of Claude's plans for individuals.
Search only the official Anthropic pricing page.
For each price give the link and the date you saw it.
Say whether the price includes VAT or not.
Separate what you verified on the page from what you're estimating.
If sources disagree, show both.
```

## 10. A bigger rebuild

Your site is growing and you want to make it clearer overall.

```text
I want the site to be clearer, mainly the menu and the pricing page.
First write me a plan in bullet points. Change nothing until I approve it.
Split the work into small steps. After each step, make a commit and show me a preview.
Don't touch: the text, the page addresses or the contact form.
Done means the build passes without errors and all links work.
```
