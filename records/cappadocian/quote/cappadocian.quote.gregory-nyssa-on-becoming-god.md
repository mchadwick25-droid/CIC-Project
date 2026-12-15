---
id: cappadocian.quote.gregory-nyssa-on-becoming-god
world_id: cappadocian-trinitarian
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- C-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: cappadocian.source.gregory-nyssa-catechetical-oration
  locus: "The Great Catechism (Catechetical Oration), Chapter XXV (cic/texts/npnf205_gregory-nyssa-dogmatic-treatises.txt, lines 44319-44337)"
  license: public-domain
text: >-
  That Deity should be born in our nature, ought not reasonably to
  present any strangeness to the minds of those who do not take too
  narrow a view of things. For who, when he takes a survey of the
  universe, is so simple as not to believe that there is Deity in
  everything, penetrating it, embracing it, and seated in it? For all
  things depend on Him Who is, nor can there be anything which has not
  its being in Him Who is. If, therefore, all things are in Him, and He
  in all things, why are they scandalized at the plan of Revelation when
  it teaches that God was born among men, that same God Whom we are
  convinced is even now not outside mankind? For although this last form
  of God's presence amongst us is not the same as that former presence,
  still His existence amongst us equally both then and now is evidenced;
  only now He Who holds together Nature in existence is transfused in
  us; while at that other time He was transfused throughout our nature,
  in order that our nature might by this transfusion of the Divine
  become itself divine, rescued as it was from death, and put beyond the
  reach of the caprice of the antagonist. For His return from death
  becomes to our mortal race the commencement of our return to the
  immortal life.
speaker_or_author: cappadocian.figure.gregory-of-nyssa
license: verbatim
modern_lens_note: >-
  Gregory opens by saying Deity is "in everything...penetrating it,
  embracing it" - a line a modern reader might hear as pantheism,
  collapsing the line between God and the world (the exact false-friend
  cappadocian.term.theosis itself warns against). That is not the
  argument. The "in everything" claim describes God's ordinary sustaining
  presence in all that exists; the Incarnation is a different, particular
  presence, one "transfused throughout our nature" for a stated purpose -
  that human nature itself "might...become itself divine." Gregory
  supplies his own limit in the same sentence: this transfusion "rescues"
  our nature "from death" and puts it "beyond the reach of the caprice of
  the antagonist." Becoming divine here is rescue and repair worked into
  a nature that stays a creature's nature, not a claim that the creature
  simply is God.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks who Jesus was to this world, or what mattered most about him"
  - "participant asks what the good news actually was here, or what his death and resurrection meant"
  prefer_instead:
  - "participant asks about the ransom and debt account of Christ's death - retrieve cappadocian.dw.was-jesus-god instead"
relations:
- type: associated-with
  target: cappadocian.dw.who-was-jesus
modern_rendering: >-
  God's birth in our nature should not reasonably seem strange to anyone who does not take
  too narrow a view of things. For who, surveying the universe, is so simple as not to
  believe that God is in everything, penetrating it, embracing it, and seated in it? For
  all things depend on him who is. Nothing can exist that does not have its being in him
  who is. If, then, all things are in him, and he is in all things, why are people
  scandalized at the plan of revelation? Why are they scandalized when it teaches that God
  was born among men? He is the same God who, we are convinced, is even now not outside
  mankind. For although this last form of God's presence among us differs from that former
  one, his existence among us is still shown equally, then and now. Only now, he who holds
  nature together in existence is transfused in us. At that other time, he was transfused
  throughout our nature. This was so that our nature, through this transfusion of the
  divine, might itself become divine. Our nature was rescued from death and put beyond the
  reach of the enemy's caprice. For his return from death becomes, for our mortal race,
  the beginning of our return to immortal life.
use_note:
  means: "Gregory of Nyssa's Catechetical Oration argues that God, present in all things, was born among humans so that human nature might become divine."
  not_for:
    - "pantheism, or a claim that the creature becomes God by nature"
    - "the ransom and debt account of Christ's death, which sits in other chapters"
    - "Gregory's wording as the shared formula of all three Cappadocian teachers"
  years: {from: 385, to: 385}
  status: reviewed
---
Verified verbatim directly against the vendored
npnf205_gregory-nyssa-dogmatic-treatises.txt. Located via `grep -n -i
"Great Catechism\|Catechetical\|On Perfection\|Against Apollinaris"`:
line 433 lists "385. The Great Catechism." in this volume's own table of
contents, and line 42016 carries the work's own Summary heading, "The
Great Catechism [1934] ." The actual chapter text (distinct from that
Summary) runs Chapter I at line 42367 through Chapter XL, whose text
concludes around line 45660, immediately before the translator's closing
footnotes - confirmed as the real Great Catechism, not a second summary,
by its own baptismal-regeneration argument at lines 45554-45613 matching
the Summary's own description of Chapter XL at lines 42214-42216 ("He
alone has truly become a child of God who gives evidence of his
regeneration..."). Within that span, `grep -n "Chapter XXV"` locates
this chapter's own heading at line 44317; the quoted text is the
chapter's own complete, self-contained argument, running lines
44319-44337 - Gregory's direct statement of the Incarnation's own
purpose, that human nature "might by this transfusion of the Divine
become itself divine."

This is the same Great Catechism this world's own cataloged source
record already covers (cappadocian.source.gregory-nyssa-catechetical-
oration: "This world's most systematic catechesis"), not the Soul-and-
Resurrection dialogue vendored earlier in the same file. That dialogue
already supplied cappadocian.quote.basil-canon-on-digamy's own rejected
first draft (a passage on sexual union, aging, and death not surviving
into the resurrected state, pulled there for a different cell it did not
actually fit) - this record draws on an entirely different work within
the same vendored file, so no overlap with that discarded draft, or with
any other quote in this set, applies. One inline footnote marker
("[2002]", after "Him Who is" at line 44324) stripped, along with the
source's own double space that preceded the following comma; no other
wording added, dropped, or reordered.

Fit: cappadocian.dw.who-was-jesus states the claim in its own boldest
form - "What his coming was for, we said in our boldest word, was that
we might become god - not equal to God, the gap between maker and
creature never closing, but truly made like him, endlessly, by grace."
Chapter XXV is Gregory's own argument for exactly that claim, in the
same breath naming the limit the dw itself insists on: the transfusion
"rescues" our nature "from death" and puts it "beyond the reach of the
caprice of the antagonist" - repair worked into a creature's nature, not
an equating of creature with Creator. The chapter's own closing sentence
- "His return from death becomes to our mortal race the commencement of
our return to the immortal life" - ties the same passage to the dw's
resurrection claim as well, without needing a second citation.

The spoken form is a modern-English translation, never the archaic original; the original stays as the record's own text field, shown at Level 3.
