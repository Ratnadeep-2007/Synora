# Synora: NLP presentation and study notes

Based on the current local implementation inspected on 27 October 2026. This is an explanation of implemented architecture, not a claim that every configured provider is currently available or that production matches local code.

## 1. Start with the problem

Teams discuss projects in meetings, WhatsApp groups, chat messages and documents. Useful decisions and requirements become scattered across those sources. Transcription alone produces more text; it does not tell us which project a statement belongs to, whether it is a proposal or a decision, or which previous decision it changes.

**Say:** “Synora converts scattered conversations and source material into evidence-linked project knowledge, meeting notes and visual workspaces.”

## 2. Understand the three jobs

1. Capture source material and preserve the original evidence.
2. Interpret language: translate, identify project context, extract useful claims and distinguish their meaning.
3. Maintain project-specific memory and present readable notes and diagrams.

Synora is a software system using pretrained models plus deterministic code. We did not train an original foundation model, speech model or embedding model.

## 3. Learn the conceptual pipeline

```text
Audio / text / documents / images / existing diagrams
                   |
       Source-specific text extraction
       Audio: speech recognition; images: visual extraction
                   |
       Original evidence + derived English text
                   |
        Context windows and project resolution
                   |
        Structured candidate knowledge
                   |
    Validation, duplicates, conflicts and lifecycle checks
                   |
        Versioned project-scoped memory
                   |
        Relevant context retrieval and visual planning
                   |
            Project notes / project canvas

Meeting evidence also feeds a separate meeting-notes/canvas projection.
That projection can cover the entire discussion, including unknown projects,
without waiting for every statement to enter approved project memory.
```

This diagram explains the responsibilities. Different connectors and manual-ingestion paths can perform individual steps in a different operational order.

## 4. Audio becomes text: speech recognition

Vexa captures meeting audio. It is a capture component, not the language-understanding model. Speech-to-text is handled by configured providers: Sarvam, with hosted Whisper and/or local faster-whisper fallback depending on configuration and availability.

ASR means automatic speech recognition: converting an acoustic signal into a word sequence. Its output can include timestamped segments. This is separate from understanding whether a sentence expresses a requirement.

Speaker diarization asks “which speaker spoke when?” It does not establish a real person's identity. Local Whisper fallback does not itself provide the tested three-speaker identification. Keep generic speaker labels; do not promise reliable real-name recognition.

**Say:** “Vexa records the discussion; the speech model transcribes it; our later NLP pipeline interprets the transcript.”

## 5. Multilingual processing: preserve the source, derive English notes

The source may contain English, Hindi, Marathi or mixed speech. Synora retains original material and creates English presentation text for downstream notes. Translation code uses language metadata, script checks and some Roman Indic patterns. Sarvam translation has an independent LLM fallback when configured.

Language detection is heuristic. Hindi and Marathi can share Devanagari script, and Romanized mixed speech is difficult. Do not claim perfect automatic detection.

If translation cannot be obtained, the system should keep the original evidence and expose incomplete processing rather than invent an English meaning. Missing English text can reduce routing and extraction coverage.

**Example:** “Har ticket update se pehle workspace membership check hona chahiye” becomes “Workspace membership must be checked before every ticket update.” Numbers, negation and conditions must survive translation.

**Say:** “The source transcript remains traceable; English notes are a derived representation, not a replacement for the source.”

## 6. Normalize sources and preserve provenance

Connectors normalize heterogeneous inputs into source events and evidence. A useful evidence record carries source identity, content and links to project/meeting context. Timestamp and speaker information are retained where available.

Provenance means knowing where a derived claim came from. Extracted items cite evidence IDs, allowing the user to inspect the original support.

Source content is the reference material; generated summaries are interpretations. Routing associations and derived projections can change, but the system must not rewrite original content to agree with a generated answer.

**Say:** “We do not keep only the summary. We keep its supporting evidence.”

## 7. Chunking and context windows

Long documents and meetings cannot be sent without limit to a model. They also contain topic changes. Synora uses bounded windows/batches and neighboring context rather than treating every word independently.

Meeting segmentation uses time gaps and window-size bounds. Meeting canvas planning is batched. The memory index splits long text into overlapping character windows: the current code takes up to 2,800 characters with a 2,400-character stride, producing up to 400 characters of overlap. These are characters, not model tokens.

Overlap helps retain information crossing a boundary. It does not guarantee correct topic segmentation. A fixed-size window is not a trained topic-boundary detector.

**Example:** “For ClearDesk…” followed by “it needs a retry button” requires nearby context to interpret “it.” This is contextual resolution, not proof of a separate trained coreference model.

## 8. Project routing: what is this statement about?

A single meeting can discuss several known and unknown projects. Assigning the entire meeting to one project can contaminate memory.

The resolver uses layers:

1. Trusted explicit context, such as a valid user-selected project or connector mapping.
2. Project profiles containing names, domain/business concepts, technical concepts and relevant entities.
3. Embedding-based candidate shortlisting where applicable, followed by semantic model assessment and deterministic checks/backstops.
4. Acceptance rules requiring sufficient confidence and separation from the next-best candidate.

If the match remains ambiguous or unsupported, the item stays in Unknown Context for review. A similarity score is not a calibrated probability of correctness. Authorization and project boundaries are enforced by code; similarity cannot override them.

**Say:** “We prefer an unresolved item over silently attaching a requirement to the wrong project.”

## 9. Embeddings and similarity

An embedding represents text as a vector of numbers. A pretrained semantic embedding model can place related meanings near one another. Synora has a Gemini embedding integration when configured. It also has a deterministic lexical-hash fallback.

The fallback hashes token features, including unigrams and bigrams, into a normalized vector. It is useful for repeatability and lexical overlap, but it does not provide the same semantic understanding as a pretrained embedding model. Two phrases with no shared words may be missed.

Standard cosine similarity is:

```text
cosine(a, b) = dot(a, b) / (length(a) * length(b))
```

Understand the idea: similar vector direction suggests relevance. It does not prove that two statements agree. “Use PostgreSQL” and “Do not use PostgreSQL” can be very similar in vocabulary while contradicting one another.

Do not claim that Synora currently requires a particular dedicated vector database. Its code contains persisted keyword/vector indexes; the inspected implementation stores vector values in database records and performs its own retrieval logic.

## 10. Information extraction: turn prose into structured knowledge

The language model receives evidence-linked text and instructions to return structured output. Pydantic/schema validation and application checks validate that output before persistence. This is constrained information extraction, not unrestricted chat.

The canonical extraction categories include:

| Category | Meaning | Example |
|---|---|---|
| decision_candidate | A direction the discussion treats as settled | “Retain PostgreSQL for this release.” |
| requirement_candidate | Something the system must do | “Check workspace membership before updates.” |
| constraint | A restriction on behavior/design | “The browser must not access the database directly.” |
| action_item | A supported commitment/task | “SPEAKER_02 will implement API checks by November 2.” |
| question | An unresolved issue | “Polling or server-sent events?” |
| assumption | Something treated as true without confirmation | “We expect a small pilot user base.” |
| proposal | An idea not yet agreed | “Maybe replace PostgreSQL with a spreadsheet.” |

Project names, technology names, owners and due dates are entity-like information extracted as part of this contextual processing. Do not describe that as a separately trained NER model unless you implement and evaluate one.

Crucial distinctions: a speaker is not automatically a task owner; a proposed technology is not automatically selected; absence of disagreement is not universally reliable evidence of approval. Model instructions help, but extraction errors remain possible.

## 11. Negation, corrections and rejected ideas

These statements must not become equivalent:

```text
We considered spreadsheets.
We rejected spreadsheet storage.
We will use spreadsheets.
```

Likewise, “delete only after confirmation” must not become “delete tickets automatically.” The planner/extraction instructions preserve conditions, uncertainty, project identity and later corrections. Rejected proposals remain useful historical context, but must not be displayed as the chosen architecture.

This is one of the central NLP challenges: vocabulary overlap is insufficient; the system needs the statement's logical role and discussion context.

## 12. Candidates, conflicts and versioned memory

A model-generated candidate is not automatically authoritative project truth. The memory service checks project ownership, candidate status, replacements and conflicts.

Routine eligible evidence-backed updates can be applied automatically and versioned. Unapproved proposals/ideas are held in the proposal lifecycle. Conflicting replacements require reconciliation. Action items can remain in the detailed knowledge ledger rather than being forced into an unrelated state field.

Conflict detection includes application rules and lifecycle/replacement checks. Do not call it complete general-purpose logical contradiction detection.

**Example:** Existing memory selects PostgreSQL. New evidence proposing MongoDB should not silently overwrite that selection. An ordinary additional requirement, such as a retry button, is not automatically a contradiction.

Versioning preserves what changed and its evidence. This is application memory, not changing the language model's neural weights.

## 13. Efficient retrieval: fetch the useful context

Synora retrieves bounded, project-scoped context rather than repeatedly prompting with every transcript and upload. Its retrieval combines keyword matching, small inspectable term expansions and indexed vector relevance when available. It can return excerpts with offsets into the original source.

Efficiency comes from deduplication/fingerprints, index reuse, cached embeddings, relevant excerpts, bounded result counts and durable background indexing jobs. Retrieval filters and lifecycle handling prevent rejected/superseded items from becoming the default active memory.

You can call this retrieval-augmented processing. Be precise: it is not proof that every feature implements a complete conversational RAG system, and retrieval does not itself establish factual truth.

## 14. Notes and diagrams are presentation layers

Meeting notes are a projection over the meeting discussion. Project notes/canvases are a projection over project context and memory. These have different scopes.

The visual planner chooses note content and representation, including free-form SVG visual notebooks. It can also use other supported semantic/diagram representations. The compiler turns the plan into Excalidraw elements and assets. Source links are preserved. Project columns remain boundaries; meeting canvases are not forced into project columns.

The original transcript, distilled English notes and diagram serve different purposes: proof, quick reading and relationship understanding. A polished diagram is not evidence that every extracted fact is correct.

The current verifier checks lexical support in rendered text, including generated SVG text. That is a useful warning mechanism, not semantic entailment proof. Visual quality still needs improvement: some generated labels, spacing and diagram framing remain weaker than the editorial PDF reference.

## 15. Walk through one example during the presentation

Use this illustrative discussion, not a fabricated claim about a newly run experiment:

1. “ClearDesk uses React, FastAPI and PostgreSQL.”
2. “Har ticket update se pehle workspace membership check hona chahiye.”
3. “We considered spreadsheets, but rejected them.”
4. “I, SPEAKER_02, will implement the API checks by November 2, 2026.”
5. “Polling or server-sent events is still undecided.”

Explain the sequence:

- Recognize speech if the source is audio.
- Derive English text while retaining the original source.
- Resolve the ClearDesk project context.
- Extract architecture context, a requirement, a rejected alternative, an action with its explicit owner/deadline, and an open question.
- Attach supporting evidence IDs.
- Check duplicates/conflicts and apply only eligible memory updates.
- Produce readable notes and a source-backed React → FastAPI → PostgreSQL diagram.

If the discussion switches to an uninitialized project, explain the Unknown Context path rather than forcing that discussion into ClearDesk.

## 16. Evaluation: what would demonstrate that it works?

| Stage | Appropriate evaluation |
|---|---|
| Speech recognition | Word error rate on aligned, representative audio |
| Translation | Meaning preservation, especially negation, numbers, entities and conditions |
| Project routing | Correct assignment plus unknown detection; precision, recall and false assignments |
| Extraction | Category accuracy, claim precision/recall and supporting evidence coverage |
| Entities/tasks | Correct owner, deadline and technology/project identification |
| Memory | Duplicate handling, conflict behavior, version history and project isolation |
| Notes/canvas | Coverage, source fidelity, legibility and useful relationships |

Do not announce a single overall accuracy number: the project does not have a comprehensive validated end-to-end NLP score. The earlier reported 1.07% aligned WER was a narrow English-fixture result, not multilingual or overall system accuracy. A successful transcript or safe quarantine is not proof that routing and memory advancement succeeded.

## 17. Common questions and short answers

**Which NLP model did you train?** We did not train a new model. We integrate pretrained speech/language/embedding services and build the orchestration, evidence handling and memory behavior around them.

**Where is NLP used?** Translation, context/project classification, information extraction, entity-like details, semantic retrieval, summarization and visual-plan generation.

**Is it just a summarizer?** No. It also handles multi-project routing, evidence links, structured candidates, conflicts, versioned memory and visual projections.

**Is memory fine-tuning?** No. It is stored project knowledge retrieved at runtime. Model weights do not change.

**Why not use keywords only?** Similar meanings may use different words, while contradictory statements may share almost every word. Keywords are helpful signals, not sufficient understanding.

**Can it hallucinate?** Yes. Schema validation, source links, scope checks and lexical verification reduce or expose some errors but cannot guarantee semantic correctness.

**Does every speaker get identified?** No. Generic labels are used; diarization depends on the configured transcription path and was not passed by the local Whisper fallback test.

**What happens when providers fail?** Configured fallback paths can help; unresolved translation, extraction or routing must remain visibly incomplete. Provider quotas and credits are real operational constraints.

**Why not store the entire transcript as memory?** It contains repetition, tentative ideas and rejected options. Keep it as evidence, while extracting and retrieving a smaller relevant knowledge layer.

**Are all changes manually approved?** No. Routine eligible evidence-backed changes can be automatic; proposals, conflicts and uncertain routing require separate handling.

## 18. Suggested eight-to-ten-minute speaking order

1. Problem and one-sentence project description — 45 seconds.
2. Overall pipeline and the two output scopes — 1 minute.
3. Speech recognition and multilingual handling — 1 minute.
4. Evidence and contextual project routing — 90 seconds.
5. Structured extraction using the ClearDesk example — 2 minutes.
6. Conflicts, memory and relevant retrieval — 90 seconds.
7. Notes/canvas output, evaluation and limitations — 1 minute.

Closing sentence: “The main contribution is connecting language understanding to traceable, project-scoped knowledge updates and useful visual notes, while keeping uncertainty and source evidence visible.”

## Code map for technical questions

All paths are relative to E:/webstack/trikaal/Synora/.

- Capture/STT integration: backend/app/services/vexa_sarvam_service.py
- Whisper paths: backend/app/services/whisper_transcription_service.py
- Translation and English presentation text: backend/app/services/translation_service.py
- Source normalization/evidence: backend/app/services/ingestion_service.py and connectors
- Routing: backend/app/services/context_resolution_service.py, context_intelligence.py, meeting_evidence_router.py
- Project profiles/embeddings: backend/app/services/project_semantic_profile_service.py, embedding_service.py
- Structured extraction: backend/app/services/meeting_intelligence.py and llm.py
- Pipeline orchestration: backend/app/services/pipeline_coordinator.py
- Memory/conflicts: backend/app/services/project_memory_service.py, memory_lifecycle.py, conflict_service.py
- Retrieval/indexes: backend/app/services/memory_retrieval.py, memory_index_service.py
- Meeting projection: backend/app/services/meeting_session_intelligence.py
- Visual planning/rendering: backend/app/services/visual_plan_service.py, agent_visual_service.py, excalidraw_compiler.py
- Rendered-text checks: backend/app/services/note_verification_service.py
