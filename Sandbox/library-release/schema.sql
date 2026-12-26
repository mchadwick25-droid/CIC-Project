-- The Library release. Plain SQL that SQLite and PostgreSQL both accept.
-- Every relationship is a row: what, to what, on whose authority, how sure, and how far it was checked.

CREATE TABLE release (name TEXT PRIMARY KEY, value TEXT NOT NULL);

CREATE TABLE edition (              -- one held text
  edition_id  TEXT PRIMARY KEY,     -- ED-0001, permanent
  file        TEXT NOT NULL UNIQUE, -- where it sits now; may change
  sha256      TEXT NOT NULL,
  languages   TEXT NOT NULL,        -- codes from the file name, joined by '-'
  line_count  INTEGER NOT NULL
);

CREATE TABLE thing (                -- anything the Library can name, except an edition
  thing_id    TEXT PRIMARY KEY,
  kind        TEXT NOT NULL,        -- work, passage, claim, gap, map_row, author, tradition, person, council, era, question,
                                    -- canon_question, canon_cell, world_record, search_hit, known_work
  label       TEXT NOT NULL,
  state       TEXT NOT NULL,        -- how far it was checked, in the words of the layer it comes from
  origin      TEXT NOT NULL         -- the file that holds it
);

CREATE TABLE statement (            -- what a claim or passage says, and whose word it is
  thing_id    TEXT PRIMARY KEY REFERENCES thing (thing_id),
  about_id    TEXT NOT NULL REFERENCES thing (thing_id),
  field       TEXT NOT NULL,
  words       TEXT NOT NULL,
  voice       TEXT NOT NULL,        -- witness, editor, other held text, our inference, our description
  confidence  TEXT,                 -- the five levels; empty where the layer gives none
  speaker     TEXT,                 -- whose words the lines hold, as the layer says it; empty where it says nothing
  limits      TEXT                  -- what the lines or the record cannot show, as the layer says it
);

CREATE TABLE citation (             -- the lines a thing rests on
  thing_id    TEXT NOT NULL REFERENCES thing (thing_id),
  edition_id  TEXT NOT NULL REFERENCES edition (edition_id),
  first_line  INTEGER NOT NULL,
  last_line   INTEGER NOT NULL
);

CREATE TABLE section (              -- printed divisions; the start is reliable, the end less so
  edition_id  TEXT NOT NULL REFERENCES edition (edition_id),
  ref         TEXT NOT NULL,
  title       TEXT NOT NULL,
  first_line  INTEGER NOT NULL,
  last_line   INTEGER NOT NULL
);

CREATE TABLE relation (             -- from_id and to_id name a thing or an edition
  from_id     TEXT NOT NULL,
  type        TEXT NOT NULL,
  to_id       TEXT NOT NULL,
  detail      TEXT NOT NULL,        -- the role, or the reason for a proposed link
  confidence  TEXT,
  state       TEXT NOT NULL,        -- held: carried over from a source file. proposed: suggested by code, not confirmed
  origin      TEXT NOT NULL
);

CREATE INDEX citation_place ON citation (edition_id, first_line);
CREATE INDEX citation_thing ON citation (thing_id);
CREATE INDEX statement_about ON statement (about_id);
CREATE INDEX section_place ON section (edition_id, first_line);
CREATE INDEX relation_from ON relation (from_id, type);
CREATE INDEX relation_to ON relation (to_id, type);
