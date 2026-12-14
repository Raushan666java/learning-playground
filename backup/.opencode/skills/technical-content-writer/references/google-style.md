# GOOGLE-STYLE WRITING RULES (mechanical, checkable)

Adapted from the Google developer documentation style guide. These are the rules you can
apply and verify without judgement.

## Voice and grammar

| Rule | Do | Don't |
|---|---|---|
| Person | Tutorial/how-to: second person — "Run the migration" | "The user runs", "One should run" |
| Person | Reference/explanation: third person — "The server returns" | "You will get" |
| Tense | Present for facts and behaviour | "The function will return" |
| Tense | Present perfect for prior changes — "We've added" | "We added" (unless historical) |
| Voice | Active — "The loop iterates" | "The array is iterated by the loop" |
| Voice | Name the actor in the sentence | Passive hiding who did it |
| Contractions | Use freely — "don't", "it's" | Over-formal "do not" |

## Word choice

**Cut these words entirely:**

```
utilize · leverage · robust · seamless · powerful · cutting-edge · state-of-the-art
in today's world · dive in · buckle up · game-changing · effortless · blazing fast
rock-solid · bulletproof · magical · delightful · unlock the power
```

**Prefer the plainer word:**

| Instead of | Write |
|---|---|
| utilize | use |
| leverage | use |
| terminate | kill, end, stop |
| ascertain | find out |
| approximately | about |
| in order to | to |
| due to the fact that | because |
| at this point in time | now |
| has the ability to | can |
| it is important to note that | *(just say it, or cut it)* |
| allows you to | lets you |

**State the specific thing.** "Faster" is meaningless. "Cuts two database round trips per
request" is specific.

## Sentences and structure

- **Target under 25 words per sentence.** Above ~30, split it.
- **One idea per sentence.** Don't chain with "and" three times.
- **Front-load the point.** Put the conclusion first, then the support.
- **Active titles that state the action:** "Install the CLI with npm", not "CLI Installation".
- **Sentence case for headings:** "Configure the database", not "Configure The Database".
  Sentence case leaves only the first word and proper nouns capitalised.
- **No em-dash-heavy prose.** If a sentence has two dashes, rewrite as separate sentences.
- **Use lists** for 3+ parallel items. Do not chain 5 items into a paragraph.

## Terminology

- **Spell out the term on first use**, then abbreviate: "Retrieval-augmented generation
  (RAG). After that, RAG."
- **Pick one term and use it consistently.** Not "user/client/customer" interchangeably.
- **Use the API's real name.** If the method is `product_except_self()`, write that, not
  "the product function".
- **Don't use jargon without defining it** — including jargon that seems obvious to you.

## Markdown

- `##` for sections, never skip levels (`###` directly under `#` is wrong).
- Sentence-case headings.
- Fence code blocks with a language tag — always, including for `bash` and `json`.
- Include expected output in a separate block after any command.
- Use tables for comparisons, option matrices, and parameter tables. Tables are not ATS-hostile
  for docs the way they are for resumes.
- Link to the source of any external claim.

## Admonitions

Use them sparingly, and only for genuine warnings:

```
> **Note:** something the reader would be surprised by
> **Warning:** data loss, security, or irreversible consequences
```

Do not decorate ordinary sentences with callouts. Everything in a callout box is louder than
it needs to be.

## What to never write

- "In this article, we will..." — just start.
- "Let's get started!" — start.
- "Now that we understand X, let's move on to Y." — just move on.
- "As we saw earlier" if "earlier" was three pages back.
- "Simply", "just", "obviously" — they are not explanations and they frustrate readers who
  are stuck.
- A conclusion that only restates the introduction. Delete it.
