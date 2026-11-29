# Tone: how a concept is written

The body of a concept file is read by a person who wants to understand and then say it out loud to a colleague. It is not an exam answer and not an encyclopaedia entry. Write it the way a senior engineer explains the thing at a whiteboard to someone they respect: plain words, the intuition first, the mechanism in a few sentences, where it breaks, and only then the paperwork.

The criteria in the frontmatter are a different document: they stay precise and sourced, because the grader marks against them. Tone applies to the body.

## The shape of the body

```
# {Name}

**In one breath.** One or two sentences a working engineer would actually say. What it is, in the words people use on the job, and why anyone cares.

**Why it exists.** The problem that was there before it. What went wrong, or what could not be done, without it. Lead with the concrete situation, not the definition.

**How it works.** The mechanism in plain words, in the order it happens. Name the two or three moving parts and what each one does. Numbers only where a number is the point (a limit, a threshold, a ratio).

**Where it breaks.** The limits, the common mistake, the case where the clean story stops being true. This is what separates someone who read about it from someone who has used it.

**Nearest thing you already know.** One sentence of analogy and, in the same breath, where the analogy stops working.

## Notes
Anything that conflicts between sources, or that is version- or vendor-specific, in one or two lines.

## Sources
The links, as before. Standard numbers, edition years and document ids live here, not in the sentences above.
```

Wikilinks (`[[Name]]`) stay in the prose wherever another concept is mentioned; that is how the graph reads back from the text.

## Rules

1. **Say it the way it is said.** "The firewall works at layer 4" rather than "the transport layer is defined in clause 7.4". If an engineer would not say a standard's number out loud, it goes under Sources.
2. **Problem before definition.** The first thing the reader meets is the situation the concept resolves, not the taxonomy it belongs to.
3. **Mechanism as a story.** What happens first, then next, then what comes out. Verbs over nouns. No lists of field names or register names; the criteria carry those if they matter.
4. **Short sentences, second person allowed.** "You change the Wi-Fi card and the browser does not notice." Under about twenty words a sentence, most of the time.
5. **One analogy, with its edge.** Every analogy says where it breaks; an analogy without its edge teaches the wrong thing.
6. **No padding, no hedging ritual.** No "it is important to note", no "in the context of", no "various", no "essentially". No praise of the concept.
7. **Numbers earn their place.** Keep a number when the point depends on it (a 20 ms deadline, a 2:1 ratio, 64 kB fragments). Drop years, document ids and revision numbers from the prose.
8. **Keep the facts.** Tone changes the wording, never the claim. Anything removed from the body must already be covered by a criterion or belong under Sources. A rewrite never adds a claim the sources do not support.
9. **Length.** Two hundred to four hundred words for the five paragraphs. If it needs more, the concept probably wants to be two concepts.

## A before and after

Before: "The Open Systems Interconnection (OSI) reference model is the framework published by ISO as ISO/IEC 7498-1 and by ITU-T as X.200 that divides the job of connecting open systems into seven ordered layers…"

After: "The OSI model is the seven-layer map everybody uses to say *where* in the stack something happens. Nobody runs OSI as a protocol; you use it as vocabulary: 'that is a layer 2 problem', 'the firewall works at layer 4'."
