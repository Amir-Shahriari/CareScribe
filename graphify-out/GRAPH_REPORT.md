# Graph Report - medgpt  (2026-09-27)

## Corpus Check
- 266 files · ~210,995 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 6, .woff2 3, .toml 1)

## Summary
- 4042 nodes · 8724 edges · 215 communities (190 shown, 25 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 580 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a00bce83`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- re
- analyze
- build_dataset.py
- test_filed_document_drafting.py
- EncounterType
- Reference: verified template structure
- template_ingest.py
- test_docx_roundtrip.py
- test_app.py
- schema.py
- generate_document
- test_template_ingest.py
- Local clinical LLM fine-tune — design
- patients.py
- devDependencies
- rebuild
- LocalGGUFBackend
- field_grammar
- test_reasoning_strip.py
- fill_template
- test_desktop_packaging.py
- refine_document
- test_cloud_client.py
- Clinic reference library — design
- generation_status.py
- deidentify
- components.py
- compilerOptions
- test_generation.py
- deidentify.py
- write_approved
- test_patient_browser.py
- Architecture
- test_stress_corpus.py
- combine_sources
- _fresh_generation_status_cache
- gap_probe.py
- CareScribe — design system
- make_icon.py
- expand_name_variants
- sft.py
- test_ui_is_offline.py
- test_reference_library.py
- test_auth_forms.py
- test_buildinfo.py
- docx_redact.py
- test_highlight_review_component.py
- test_full_pipeline_sample_documents.py
- test_docx_revision_leak.py
- test_eval.py
- Model Card for phi35-v1
- get_analyzer
- generation_status
- time
- [Unreleased]
- Report templates (SOAP / GP letter / discharge / custom)
- Outpatient Respiratory Clinic Letter (doc03)
- App.tsx
- add_manual_entity
- swarm-pipeline.md
- train/__init__.py
- Ward 7B Nursing Handover (doc04)
- inject
- Document
- pathlib
- carescribe/__init__.py
- deid_prompt.py
- prompts/__init__.py
- build_dmg.sh
- test_train_and_grammar.py
- check_theme_dom.py
- tests/__init__.py
- get_backend
- model_setup.py
- House-style exemplar retrieval — design
- clinical_forms.py
- render_sidebar
- test_crisis_lines_preserved.py
- ollama_client.py
- CloudBackend
- app.py
- merge_and_convert.sh
- GLiNER Deliberately Uninstalled
- run_eval.py
- Sample Source Documents README
- Recurring fictional staff roster (e.g. A. Whitfield) across documents
- Task 4: Simplify `review_checklist.py` to a two-input gate
- test_deid_pipeline.py
- review_spans
- test_eld_vignettes_b.py
- Clinical fine-tune v2 — honest evaluation, corpus rebuild, patient roll-up
- Patient records store — design
- test_generator_backend.py
- NoEgress
- select_backend
- render_patient_bar
- test_generation_setup.py
- CareScribe clinical drafting model — model card
- users.py
- test_patients_concurrent_sessions.py
- <id> — <title>
- cloud_client.py
- test_ollama_generate.py
- LLM backend flexibility + realistic test corpus + full-pipeline validation
- verify_frozen.py
- test_labelled_line_shapes.py
- components/__init__.py
- pull_ollama_model
- test_ollama_client_pin.py
- dpo.py
- compilerOptions
- batch.py
- test_docx_letterhead_leak.py
- AGENTS.md — rules for automated coding agents in this repo
- Task board
- Jordan Whitfield (fictional test client)
- test_full_pipeline_accounts.py
- finetune/
- test_review_gate.py
- load_protected_terms
- exemplars.py
- patient_output_dir
- set_active_user
- finetune/__init__.py
- integrate/__init__.py
- assert_deidentified
- test_clinical_forms_generate.py
- medgpt-finetune
- test_letterhead_address_leak.py
- test_download_model.py
- test_model_setup_guards.py
- report.py
- create_user
- eval/__init__.py
- backends.py
- CareScribe site
- assemble/__init__.py
- test_run_eval_wiring.py
- test_labelled_id_leaks.py
- tsconfig.json
- EncounterFacts
- package.json
- Generation backend selection order (Ollama > built-in GGUF > Cloud)
- test_labelled_line_columns.py
- render_approval
- parse_fields
- applog.py
- test_cardio_vignettes_b.py
- render_draft
- desktop.py
- mapping.py
- run_app.py
- carenotes.py
- test_sample_document_identifiers.py
- test_auth_gate.py
- test_medicare_number_leak.py
- reference_library.py
- BM25
- ModelSetupError
- _build_analyzer
- test_phone_number_leaks.py
- split_by_vignette
- Evaluation report
- test_relative_line_trailing.py
- extract_text
- test_sample_document_labels.py
- test_docx_metadata_leak.py
- 3. Workstream V1 — evaluation you can believe
- is_model_present
- test_re_line_patient_name.py
- create_patient
- auth.py
- judge_draft
- test_date_of_death_leak.py
- test_dob_facility_mislabel.py
- test_hyphen_month_dates.py
- unittest
- test_ihi_passport_leaks.py
- test_ollama_empty_response.py
- test_patient_line_trailing.py
- test_ingest_binary_txt.py
- carescribe_core
- query_tokens
- test_stress_corpus_rules_only.py
- default_model
- test_bracketed_identifier_value.py
- test_claim_number_label.py
- expand
- FormType
- main
- get_form_spec
- .oxlintrc.json
- DraftScore
- 4. Workstream V2 — corpus rebuild
- 5. Workstream V3 — the patient roll-up task
- main.tsx
- scripts
- test_cmht_vignettes_a.py
- test_ollama_generate_payload_disables_thinking
- _without_reasoning
- CDP
- pytest
- username_taken
- dependencies
- Evaluation report
- wired
- test_run_keeps_the_drafts_it_scored
- test_generation_status_is_cached
- test_resp_vignettes_b.py
- wipe_phi
- test_judge_wiring.py
- DeidentificationError

## God Nodes (most connected - your core abstractions)
1. `deidentify()` - 112 edges
2. `FormType` - 98 edges
3. `expand()` - 71 edges
4. `EncounterFacts` - 60 edges
5. `Document` - 54 edges
6. `create_user()` - 52 edges
7. `get_form_spec()` - 50 edges
8. `residual_scan()` - 46 edges
9. `create_patient()` - 44 edges
10. `extract_text()` - 41 edges

## Surprising Connections (you probably didn't know these)
- `Stable per-entity placeholder scheme` --semantically_similar_to--> `build_prompt()`  [INFERRED] [semantically similar]
  README.md → carescribe/core/clinical_forms.py
- `Task 4: Stress corpus expansion — batch 1 (5 documents)` --references--> `documents()`  [INFERRED]
  docs/superpowers/plans/2026-09-02-llm-flexibility-and-realistic-corpus.md → carescribe/app.py
- `Follow-ups (not blocking)` --references--> `describe_backends()`  [INFERRED]
  docs/superpowers/specs/2026-08-29-cloud-generation-transport-design.md → carescribe/core/backends.py
- `Success criteria` --references--> `select_backend()`  [INFERRED]
  docs/superpowers/specs/2026-09-02-llm-flexibility-and-realistic-corpus-design.md → carescribe/core/backends.py
- `Testing` --references--> `write_review_record()`  [INFERRED]
  docs/superpowers/specs/2026-08-21-review-ux-redesign-design.md → carescribe/core/batch.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **README report-templates table implemented by prompt files** — readme_report_templates, carescribe_prompts_care_notes_soap_template, carescribe_prompts_clinic_letter_template, carescribe_prompts_discharge_summary_template, carescribe_prompts_custom_template [INFERRED 0.85]
- **Privacy-invariant enforcement chain (assert, sweep, write, integrity)** — carescribe_core_carenotes_assert_deidentified, carescribe_core_deidentify_residual_scan, carescribe_core_batch_write_approved, carescribe_core_mapping_check_placeholder_integrity [EXTRACTED 1.00]
- **Clinical form generation pipeline (combine -> prompt -> generate -> parse -> fill)** — carescribe_core_clinical_forms_combine_sources, carescribe_core_clinical_forms_build_prompt, carescribe_core_clinical_forms_generate_form_document, carescribe_core_clinical_forms_parse_fields, carescribe_core_clinical_forms_fill_template [EXTRACTED 1.00]
- **Sample docs that combine into one fictional client's clinical-forms test flow** — sample_documents_readme_01_gp_referral_letter, sample_documents_readme_02_biopsychosocial_intake_notes, sample_documents_readme_03_session_log_progress_notes, sample_documents_readme_04_treatment_review_source, sample_documents_readme_jordan_whitfield [EXTRACTED 1.00]
- **Fictional patients sharing the same reused NHS number across documents** — stress_corpus_doc01_mohammed_al_rashid, stress_corpus_doc02_margaret_elizabeth_chen, stress_corpus_doc05_elspeth_mackenzie_ford, stress_corpus_doc06_priya_venkataraman, stress_corpus_doc09_tomasz_wisniewski, stress_corpus_shared_nhs_number [INFERRED 0.85]
- **Documents sharing the recurring fictional staff roster (e.g. A. Whitfield, R. Patel)** — stress_corpus_doc01_community_mh_letter, stress_corpus_doc02_cardiology_discharge, stress_corpus_doc04_ward_handover, stress_corpus_doc07_cmht_family_review, stress_corpus_doc10_mha_assessment, stress_corpus_recurring_staff_roster [INFERRED 0.75]

## Communities (215 total, 25 thin omitted)

### Community 0 - "re"
Cohesion: 0.11
Nodes (23): candidate_residuals(), add(), blocked(), Flag, _is_common(), outstanding(), _placeholder_ranges(), Residual-candidate highlighter — where the reviewer's eye should go first. This… (+15 more)

### Community 1 - "analyze"
Cohesion: 0.08
Nodes (26): analyze(), _crosses_paragraph_break(), flatten_lines(), _confidence(), ner_spans(), Return ``text`` with every line break collapsed to one space, plus an offset…, True if the ORIGINAL-text span ``text[start:end]`` contains a blank line., Layer 2: Presidio/spaCy detections, mapped onto CareScribe entity types.… (+18 more)

### Community 2 - "build_dataset.py"
Cohesion: 0.06
Nodes (68): Task 1: Thread `vignette_id` through to pair metadata, Task 3: Split by vignette, not by row (fixes D1), build(), _fallback_inject(), _load_datagen_config(), main(), Path, End-to-end: sampled encounters -> validated SFT pairs + manifest. python -m… (+60 more)

### Community 3 - "test_filed_document_drafting.py"
Cohesion: 0.10
Nodes (17): document_from_deidentified(), A :class:`Document` standing for text de-identified in an earlier session. This…, filed_doc(), fixture, Filed patient documents can be drafted from again. A filed ``.deid.txt`` was…, Generation refuses text a human has not approved. This text was approved before…, The map was never written to disk. Nothing can resolve these tokens., The re-identify control is gated on phi_map, so an empty map disables it. A… (+9 more)

### Community 4 - "EncounterType"
Cohesion: 0.13
Nodes (25): Choice, Any, Random, Range, Small seeded-sampling primitives shared by the vignette sampler. A vignette is…, Pick one of ``options`` uniformly., Pick one of ``options`` by matching ``weights``., An integer in ``[low, high]``, optionally rendered with ``unit``. (+17 more)

### Community 5 - "Reference: verified template structure"
Cohesion: 0.10
Nodes (20): carescribe/core/clinical_forms.py (module), Refine prompt (clinical form, marker-preserving), Refine prompt (free-form draft revision), Clinical Form Generation (APS Templates) Implementation Plan, Global Constraints, Reference: verified template structure, Self-Review Notes (for the implementer), Task 10: End-to-end generation glue (`generate_form_document`, `refine_form_document`, `render_preview`) (+12 more)

### Community 6 - "template_ingest.py"
Cohesion: 0.10
Nodes (37): Let a clinic add its own table-based .docx form to the selector. Parsing and…, _render_template_uploader(), ClinicalFormError, RuntimeError, Raised when a clinical form can't be built or filled., delete_template(), _find_grids(), _infer_header() (+29 more)

### Community 7 - "test_docx_roundtrip.py"
Cohesion: 0.08
Nodes (35): approved_map(), document_has_text_boxes(), The reviewer-approved ``{literal: placeholder}`` map for the Word pass. This is…, True if a .docx holds text this redaction pass cannot reach., extract_text(), Flatten a docx to text (body + tables + headers/footers) for a residual scan., _build(), fixture (+27 more)

### Community 8 - "test_app.py"
Cohesion: 0.05
Nodes (74): streamlit_testing_v1, deid(), ner_available(), fixture, Shared pytest fixtures. The spaCy model load costs several seconds, so the…, No test may inherit the account another one left scoped. The active account is…, The full pipeline's output for the fixture document., True when a spaCy model loaded — layer 2 tests skip without one. (+66 more)

### Community 9 - "schema.py"
Cohesion: 0.08
Nodes (38): BaseModel, A.1 `EncounterFacts` schema (`datagen/schema.py`), Enum, field_validator, _blank_for(), Random, Turn vignettes into `EncounterFacts` instances with a seeded RNG. `expand`…, _weighted_pool() (+30 more)

### Community 10 - "generate_document"
Cohesion: 0.11
Nodes (24): generate_document(), Stream a drafted document from approved de-identified text. ``phi_values`` is…, parametrize, A 2-char mapping value must not refuse a clean draft just because those…, The boundary check must not weaken a real leak: a short value standing alone as…, The complement of the mapping-value check: a leaked identifier that was never…, `acknowledged` carries the residual-sweep findings approval accepted (a town…, `phi_values` exists to assert absence, never to be forwarded. (+16 more)

### Community 11 - "test_template_ingest.py"
Cohesion: 0.12
Nodes (22): available_forms(), (form_id, title) pairs — bundled forms first, then clinic-uploaded ones., fill_parsed_template(), Fill an in-memory copy of ``original_docx`` from ``spec``'s anchors. A thin…, docx, _anchors(), _build_synthetic(), _merge_full_width() (+14 more)

### Community 12 - "Local clinical LLM fine-tune — design"
Cohesion: 0.08
Nodes (25): 10. Workstream E — integration, 11. What needs a human / external resource, 12. Milestones (testable deliverables), 3. Approach (selected), 4. Base model, 5. Architecture — five workstreams, 6. Workstream A — synthetic data generation, 7. Workstream B — assembling SFT pairs (+17 more)

### Community 13 - "patients.py"
Cohesion: 0.15
Nodes (20): active_user(), _get_active_user(), patient_dir(), patients_root(), Path, The per-patient records store. CareScribe's output has always been a flat…, Root of the records store, before any per-account scoping.…, The account the store is currently scoped to, or ``None``. Per session-thread:… (+12 more)

### Community 14 - "devDependencies"
Cohesion: 0.20
Nodes (10): devDependencies, oxlint, tailwindcss, @tailwindcss/vite, @types/node, @types/react, @types/react-dom, typescript (+2 more)

### Community 15 - "rebuild"
Cohesion: 0.17
Nodes (12): DeidResult, Everything the de-identification stage produces for one document., Re-derive redacted text and the PHI map from a reviewer-edited table. Called…, rebuild(), Task 1: Confidence tiering in the detection pipeline, Marking a row Keep must un-redact exactly that value and nothing else., A value the layers missed is expanded like a detected one., A false positive the reviewer deleted must stay deleted. (+4 more)

### Community 16 - "LocalGGUFBackend"
Cohesion: 0.13
Nodes (14): BackendError, LocalGGUFBackend, RuntimeError, True if the runtime and a model file are both present., Raised when a backend cannot be used, with the fix in the message., Shared message for a completion cut off by the token/context budget. A half-…, CPU-only generation from a bundled GGUF via ``llama-cpp-python``. The model is…, _truncation_error() (+6 more)

### Community 17 - "field_grammar"
Cohesion: 0.14
Nodes (21): _body_rules(), compile_grammar(), field_grammar(), _lit(), note_grammar(), _placeholder_rule(), GBNF grammars for constrained local decoding — a structural guarantee on top of…, Compile a GBNF string with llama-cpp-python, or return ``None``. Never raises:… (+13 more)

### Community 18 - "test_reasoning_strip.py"
Cohesion: 0.11
Nodes (27): generate_care_note(), Remove a model's reasoning monologue from a finished draft. Idempotent. Text…, Draft a care note from ALREADY DE-IDENTIFIED text, returning it whole. The…, strip_reasoning(), _drain(), Generation must hand the clinician the finished document, not the model's…, A backend that prefixes its answer with a planning monologue., ReasoningBackend (+19 more)

### Community 19 - "fill_template"
Cohesion: 0.14
Nodes (22): _clear_cell(), _dedupe_row(), _fill_cell(), _fill_cell_after_label(), _fill_header_cell(), fill_template(), Remove every paragraph after the first, and every run in the first, leaving one…, Overwrite a dedicated value cell (label lives in a different cell). (+14 more)

### Community 20 - "test_desktop_packaging.py"
Cohesion: 0.10
Nodes (15): available_ram_gb(), ram_verdict(), Total system RAM in GB, or 0.0 if it cannot be determined., Whether this machine can run the bundled local model. Returns a verdict rather…, _cloud_off(), fixture, The packaging invariants: what the desktop app may and may not do. Packaging is…, A written file's text, with the review sidecar's own clock removed.… (+7 more)

### Community 21 - "refine_document"
Cohesion: 0.11
Nodes (19): assert_no_residual_identifiers(), CareNoteError, load_prompt(), RuntimeError, The shared preamble — role, anti-fabrication rules, placeholder rules., Refuse to send text the residual sweep still flags. :func:`assert_deidentified`…, Revise an existing draft against a follow-up instruction. Operates on the same…, Raised when care note generation can't proceed. (+11 more)

### Community 22 - "test_cloud_client.py"
Cohesion: 0.12
Nodes (16): Stream a completion from the configured cloud provider, yielding text. Raises…, stream_generation(), _capture(), _clean_cloud_env(), _FakeResponse, fixture, The optional cloud generation transport — stdlib HTTP, two wire formats, key…, test_a_missing_key_raises_before_any_request() (+8 more)

### Community 23 - "Clinic reference library — design"
Cohesion: 0.22
Nodes (8): Clinic reference library — design, Decision, Follow-ups (not blocking), Privacy / safety, Problem, Scope, Testing, test_reference_library_is_not_wired_into_generation()

### Community 24 - "generation_status.py"
Cohesion: 0.12
Nodes (20): _llama_runtime_available(), missing_reason(), Is generation usable right now, and if not, what should the user do? Kept…, One plain sentence on why generation is not available yet., Which generation backends are usable at this moment., Which backend would actually be used, matching the backend ladder., Status, test_ollama_running_but_empty_recommends_pulling() (+12 more)

### Community 25 - "deidentify"
Cohesion: 0.06
Nodes (59): deidentify(), Run the full local pipeline over one document. CPU-only and offline: no model…, _mrn_values(), parametrize, Regression suite for the five leaks found on a second, non-fixture document.…, The precision guard that keeps clinical context intact., Layer 1 must carry this on its own — NER catching it is luck, not a guarantee., Regardless of REDACT_INPROSE_DATES, which stays False by default. (+51 more)

### Community 26 - "components.py"
Cohesion: 0.11
Nodes (31): Swarm tasks 015 / 016 — both failed, cockpit did them, UI refinement — calm-clinical, elevated (2026-09-01), section_batch_status(), chip(), detection_layer(), empty_state(), _esc(), hero() (+23 more)

### Community 27 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 28 - "test_generation.py"
Cohesion: 0.07
Nodes (34): finalise(), Build the user prompt for one template with the source text embedded., Re-identify a draft locally and refuse to hand back a leaky document. Returns…, render_prompt(), check_placeholder_integrity(), Issue, One placeholder problem found in a generated draft., Compare a draft's bracketed tokens against the placeholders it should use. An… (+26 more)

### Community 29 - "deidentify.py"
Cohesion: 0.05
Nodes (58): classify_person(), _collapse_facility_subsets(), _collapse_person_subsets(), date_span_wanted(), _has_contact_anchor(), _has_identity_anchor(), _header_footer_bounds(), _is_acronym() (+50 more)

### Community 30 - "write_approved"
Cohesion: 0.06
Nodes (52): analyze_document(), list_folder(), load_documents(), Return the supported documents in ``folder``, sorted by name. Non-recursive on…, The raw bytes behind an upload or a path, without copying it to disk., Extract text from uploads or paths. Returns ``(documents, errors)``. One…, Run the de-identification layers over one document, in place., Findings from the safety sweep, minus the ones the reviewer has cleared. A… (+44 more)

### Community 31 - "test_patient_browser.py"
Cohesion: 0.07
Nodes (49): _document_bytes(), One filed artefact: preview what can be shown, download what cannot., Browse this account's patients and read what has been filed for each. Separate…, render_document_viewer(), render_patient_browser(), FiledDocument, document_label(), filter_patients() (+41 more)

### Community 32 - "Architecture"
Cohesion: 0.13
Nodes (14): 1. Template assets, 2. Form spec extraction, 3. Header fields (practitioner-entered), 4. Multi-document source combination, 5. Generation, 6. Review, 7. Export, 8. UI (`app.py`, Step 5) (+6 more)

### Community 33 - "test_stress_corpus.py"
Cohesion: 0.05
Nodes (48): answer_key.json, Community MH Discharge Letter (doc01), Mohammed Al-Rashid ('Mo'), Cardiology Discharge Summary (doc02), Margaret Elizabeth Chen ('Peggy'), Elspeth Mackenzie-Ford ('Ellie'), GP Referral Letter (doc05), Priya Venkataraman (+40 more)

### Community 34 - "combine_sources"
Cohesion: 0.21
Nodes (13): combine_sources(), Concatenate several documents' de-identified text into one source. ``sources``…, Regression test for Finding 3: raw filename must not leak into model-facing…, Regression test for Finding 1: cap at 26 documents (A-Z)., Regression test for Finding 1: prefixed placeholders must match PLACEHOLDER_RE.…, Regression test for Finding 2: text and map rewrites must be consistent. A…, test_combine_sources_no_filename_in_output(), test_combine_sources_non_standard_placeholder_consistency() (+5 more)

### Community 35 - "_fresh_generation_status_cache"
Cohesion: 0.50
Nodes (4): _cloud_off(), _fresh_generation_status_cache(), fixture, generation_status() is now @st.cache_data(ttl=5) — a process-global cache keyed…

### Community 36 - "gap_probe.py"
Cohesion: 0.15
Nodes (26): confabulated(), confabulation_rate(), gapped_headings(), make_gap_probes(), _norm(), Adversarial probes for the "Not documented." behaviour. Every probe is an…, Fraction of probes that invented content. ``None`` when uncomputable., Compare headings without tripping on case or spacing. (+18 more)

### Community 37 - "CareScribe — design system"
Cohesion: 0.20
Nodes (9): Browser surfaces, CareScribe — design system, Direction, Palette, Sidebar order, Space & shape, Streamlit coupling — check after every upgrade, Type (+1 more)

### Community 38 - "make_icon.py"
Cohesion: 0.23
Nodes (14): Image, _load_font(), main(), Path, Generate CareScribe's placeholder icon. A real icon is a design job; this…, The first usable bold face, or ``None`` if none of them load., A rounded square with "CS" centred on it., macOS only. Silently skipped elsewhere — the .app is built on a Mac. (+6 more)

### Community 39 - "expand_name_variants"
Cohesion: 0.08
Nodes (28): _collapse_person_identities(), compatible(), True for a person row whose role is known (patient / relative / clinician)., Collapse every written form of one person onto a single entity row.…, _specific_person_type(), canonical_person_key(), expand_name_variants(), _initial_letters() (+20 more)

### Community 40 - "sft.py"
Cohesion: 0.18
Nodes (15): M3–M5 DONE — model trained, evaluated, integrated (2026-09-01), test_load_pairs_round_trips_jsonl(), test_train_config_loads_from_the_committed_yaml(), test_train_config_yaml_overrides_every_runtime_field(), _bnb_config(), load_pairs(), LoraConfig, main() (+7 more)

### Community 41 - "test_ui_is_offline.py"
Cohesion: 0.06
Nodes (27): base64, carescribe_ui, CareScribe UI layer — the visual identity, applied over Streamlit. `theme.CSS`…, _font_face_css(), inject(), CareScribe visual identity — one stylesheet, injected once per rerun. DIRECTION…, Apply the stylesheet. Import Streamlit lazily so the module stays cheap., `@font-face` rules for the bundled faces, as base64 data URIs. (+19 more)

### Community 42 - "test_reference_library.py"
Cohesion: 0.20
Nodes (17): add_file(), Top-``k`` reference passages for ``query`` at ``granularity``. BM25, ``score >…, Store an uploaded reference file. Returns the stored filename., ReferenceHit, search(), _library(), fixture, Clinic reference library: paragraph chunking with heading tracking, BM25… (+9 more)

### Community 43 - "test_auth_forms.py"
Cohesion: 0.11
Nodes (27): normalise_username(), password_confirmation_error(), password_error(), Collapse internal whitespace and strip the ends. Never raises., ``None`` if the username is acceptable, else why not., ``None`` if the password is acceptable, else why not. Length is the only rule.…, ``None`` if the two match, else why not., Every problem at once. An empty dict means the form is submittable. (+19 more)

### Community 44 - "test_buildinfo.py"
Cohesion: 0.23
Nodes (11): carescribe, build_info(), Build information for CareScribe., Return standard HTTP User-Agent string., Return application identity and version., user_agent(), Tests for buildinfo module., Test that user_agent returns correct format. (+3 more)

### Community 45 - "docx_redact.py"
Cohesion: 0.18
Nodes (16): apply_redactions(), _delete_prefix(), has_unreachable_text(), _iter_groups(), walk(), _iter_paragraphs(), _norm(), Structure-preserving .docx redaction. apply_redactions(path_in, path_out,… (+8 more)

### Community 46 - "test_highlight_review_component.py"
Cohesion: 0.09
Nodes (20): carescribe_components_highlight_review, html(), fixture, Contract of the click-to-redact review component. This is the reviewer's…, The host silently drops postMessages without this flag., A CDN here would breach the offline guarantee as surely as in the theme., They were click-only: no tabindex, no role, no key handler., 360px hid most of a real letter behind a scroll with no way to search. (+12 more)

### Community 47 - "test_full_pipeline_sample_documents.py"
Cohesion: 0.28
Nodes (7): skipif, parametrize, Runs every ``sample_documents/*.docx`` through the full pipeline: ingest -> de-…, Deterministic stand-in for a real generation backend., _StubBackend, test_combined_sources_generate_every_form_type_with_a_stub_backend(), test_ingest_and_deidentify_every_sample_document()

### Community 48 - "test_docx_revision_leak.py"
Cohesion: 0.19
Nodes (18): _document(), Regression: text deleted with track changes on rode out in the approved file.…, Why the sweep has to be what catches it: nothing else can see it., Before the fix this wrote a file with the deleted name still inside it., w:author carries a clinician's name in an attribute, not a text node., Comments are a separate part of the package that no other pass loads., A deletion is not itself a finding -- only an identifier inside one is., A .docx whose body is ordinary and whose revision history is not. (+10 more)

### Community 49 - "test_eval.py"
Cohesion: 0.20
Nodes (12): regressed(), CallableCompleter, Wrap a plain ``(system, user) -> str`` function as a Completer., run(), _perfect(), _perfect_regression(), The eval harness: scoring, aggregation, the ship gate, the report., test_a_broken_model_scores_below_perfect() (+4 more)

### Community 50 - "Model Card for phi35-v1"
Cohesion: 0.33
Nodes (5): Citations, Framework versions, Model Card for phi35-v1, Quick start, Training procedure

### Community 51 - "get_analyzer"
Cohesion: 0.14
Nodes (15): cache_resource, load_detection_engine(), Load the NER model once per session, not once per rerun. Streamlit re-runs the…, engine_status(), get_analyzer(), get_gliner(), gliner_spans(), Layer 3: GLiNER detections, or an empty list when it isn't installed. (+7 more)

### Community 52 - "generation_status"
Cohesion: 0.16
Nodes (14): cache_data, generation_status(), Inspect what is available, cached for 5 seconds. Called unconditionally on…, Task 6: Cache `generation_status()`, _nothing_available(), No module may fetch a model as a side effect of being imported., A fresh PC must still de-identify, review and approve., A fresh PC: no Ollama, no model file, no cloud. (+6 more)

### Community 53 - "time"
Cohesion: 0.18
Nodes (12): _is_labelled_date_field(), True if the date sits in a labelled field ("Admission date: 11 May 2026"). Also…, De-identification must stay linear in the size of the document. The wrapped-…, A date deep in a flattened document must not read everything before it., The bound must not cost the thing the function exists to find., The bound also must not invent a label where there is none., _rules_only_seconds(), test_a_real_labelled_date_is_still_recognised() (+4 more)

### Community 54 - "[Unreleased]"
Cohesion: 0.20
Nodes (9): [0.1.0] - 2026-09-01, Added, Added, Added, Changelog, Fixed, Fixed, Security (+1 more)

### Community 55 - "Report templates (SOAP / GP letter / discharge / custom)"
Cohesion: 0.40
Nodes (5): SOAP care note prompt template, GP clinic letter prompt template, Custom (clinician house format) prompt template, Discharge summary prompt template, Report templates (SOAP / GP letter / discharge / custom)

### Community 56 - "Outpatient Respiratory Clinic Letter (doc03)"
Cohesion: 0.40
Nodes (5): Ngozi Okafor, Outpatient Respiratory Clinic Letter (doc03), Attendee list pattern, Header town + county pattern, Record-number label shapes (three variants)

### Community 57 - "App.tsx"
Cohesion: 0.18
Nodes (3): lucide-react, GUARANTEES, STEPS

### Community 58 - "add_manual_entity"
Cohesion: 0.29
Nodes (6): add_manual_entity(), Add an identifier the tools missed and immediately re-redact. The new value…, Global Constraints, Lightweight Review UX Redesign Implementation Plan, test_add_manual_entity_refuses_a_dangerously_short_value(), test_add_manual_entity_refuses_a_duplicate()

### Community 61 - "Ward 7B Nursing Handover (doc04)"
Cohesion: 0.50
Nodes (4): Aiden Braithwaite, Ward 7B Nursing Handover (doc04), 'A. Surname' against full name in header, Labelled date fields

### Community 62 - "inject"
Cohesion: 0.14
Nodes (26): _collect(), _date(), _dob(), inject(), _make(), _mrn(), _name(), nhs_number() (+18 more)

### Community 63 - "Document"
Cohesion: 0.34
Nodes (23): Document, One document's state for the whole review pass. Everything here except…, Task 6: Sample documents expansion (full-pipeline generation exercise), build_case_conference_note(), build_discharge_summary(), build_gp_progress_note(), build_imaging_report(), build_intake_notes() (+15 more)

### Community 64 - "pathlib"
Cohesion: 0.40
Nodes (4): pathlib, parametrize, The three bundled APS templates load and match the structure this feature's…, test_bundled_template_shape()

### Community 69 - "test_train_and_grammar.py"
Cohesion: 0.21
Nodes (12): datetime, build_grammar(), A GBNF grammar string for one form + this document's placeholder set. Delegates…, train/ config + modelcard + dpo rejection, and integrate/grammar., test_grammar_pins_headings_and_constrains_brackets(), test_grammar_with_no_placeholders_forbids_brackets_entirely(), test_render_card_states_provenance_and_verdict(), _load() (+4 more)

### Community 70 - "check_theme_dom.py"
Cohesion: 0.13
Nodes (15): argparse, _font_css(), Click-to-redact highlighted text. Renders already-redacted (or already-flagged)…, The bundled `@font-face` rules, or "" if the faces are unavailable., os, _browser(), _free_port(), main() (+7 more)

### Community 72 - "get_backend"
Cohesion: 0.21
Nodes (6): GeneratorBackend, get_backend(), OllamaBackend, OpenAICompatibleBackend, Test that get_backend with 'ollama' raises NotImplementedError, test_get_backend_ollama_not_implemented()

### Community 73 - "model_setup.py"
Cohesion: 0.27
Nodes (10): clear_partial_download(), download_model(), _free_bytes(), model_destination(), Path, The one outbound request CareScribe makes — fetching the model, on request.…, Fetch the built-in model to the app-data dir. User-initiated only. Resumes a…, Throw away a partial file so the next attempt starts clean. (+2 more)

### Community 74 - "House-style exemplar retrieval — design"
Cohesion: 0.33
Nodes (5): Follow-ups (not blocking), House-style exemplar retrieval — design, Privacy, Problem, Scope

### Community 76 - "clinical_forms.py"
Cohesion: 0.13
Nodes (28): _biopsychosocial_spec(), build_prompt(), _form_grammar(), FormField, FormSpec, generate_form_document(), _grid_fields(), HeaderField (+20 more)

### Community 77 - "render_sidebar"
Cohesion: 0.11
Nodes (33): _active_backend(), _model_card_dialog(), _model_card_path(), Path, Resolve the backend to generate with, honouring saved settings. Centralises…, A concrete "it works", rather than asking the clinician to trust a flag., First-pass generation. The model receives de-identified text only., Follow-up instructions, on de-identified text only. (+25 more)

### Community 78 - "test_crisis_lines_preserved.py"
Cohesion: 0.33
Nodes (6): parametrize, Regression: public crisis-line names are not identifiers and must not be…, The allow-list entry is the helpline name only — a real name beside it still…, test_a_crisis_line_name_survives_deidentification(), test_a_person_named_near_a_crisis_line_is_still_redacted(), test_crisis_line_name_and_number_both_survive_in_context()

### Community 79 - "ollama_client.py"
Cohesion: 0.18
Nodes (10): missing_model_message(), OllamaError, RuntimeError, Local Ollama client — pinned to the loopback interface. Generation is the first…, Raised for any recoverable problem talking to the local Ollama server., The exact command to fix a missing model, plus what is installed., ollama Commented Out As A Guarantee, test_a_missing_model_names_the_pull_command() (+2 more)

### Community 80 - "CloudBackend"
Cohesion: 0.13
Nodes (17): CloudBackend, A remote provider, reachable only when explicitly configured. Receives approved…, Architecture, Cloud generation transport (`CloudBackend`) — design, `core/backends.py`, Follow-ups (not blocking), Privacy properties (unchanged, inherited), Scope (+9 more)

### Community 81 - "app.py"
Cohesion: 0.06
Nodes (55): current(), documents(), _draft_state(), ensure_engine_ready(), _form_draft_key(), _form_draft_state(), _header_values_complete(), ingest_sources() (+47 more)

### Community 84 - "run_eval.py"
Cohesion: 0.06
Nodes (48): carescribe_prompts, build_messages(), Care note templates. Every template shares the same hard rule: the input is…, Return ``(system, user)`` for a template label and de-identified document., dataclasses, Defects this plan fixes, Task 2: Persist what evaluation needs to reconstruct an item, Task 4: Evaluate the committed held-out split (fixes D4) (+40 more)

### Community 87 - "Task 4: Simplify `review_checklist.py` to a two-input gate"
Cohesion: 0.18
Nodes (11): Task 4: Simplify `review_checklist.py` to a two-input gate, Task 5: Update `batch.write_review_record()` for the new attestation model, fixture, The real test: nothing the corpus calls an identifier may appear. `reviewed_at`…, A dismissal key holds the span text, so it must be wiped with the rest., record(), test_no_corpus_identifier_reaches_the_sidecar(), test_the_app_registers_the_new_state_keys_for_wiping() (+3 more)

### Community 88 - "test_deid_pipeline.py"
Cohesion: 0.04
Nodes (50): Re-scan ALREADY-REDACTED text for anything that still looks identifying. Runs…, residual_scan(), main(), normalise(), Per-document pass/fail report for the stress corpus. python…, parametrize, Regression suite for the layered de-identification pipeline. Two guarantees,…, With REDACT_INPROSE_DATES False, a procedure date is clinical, not identity. (+42 more)

### Community 89 - "review_spans"
Cohesion: 0.20
Nodes (18): _entity_spans(), Unifies the two things a reviewer might still need to act on in one document's…, Every clickable span in ``redacted_text``, in reading order. ``confirmed`` is…, One clickable span in a document's redacted text., Placeholder occurrences for low-confidence, not-yet-confirmed entities., _residual_spans(), review_spans(), ReviewSpan (+10 more)

### Community 90 - "test_eld_vignettes_b.py"
Cohesion: 0.36
Nodes (7): parametrize, The two elderly care skeletons added by task 098 sample cleanly., test_every_gappable_field_can_be_blanked(), test_expands_without_gaps(), test_gappable_names_real_fields(), test_target_validates_for_every_form(), _vignette()

### Community 91 - "Clinical fine-tune v2 — honest evaluation, corpus rebuild, patient roll-up"
Cohesion: 0.25
Nodes (7): 10. Milestones, 1. Why there is a v2, 6. Ship gate for v2, 7. What needs the user, 8. Integration, 9. Testing strategy, Clinical fine-tune v2 — honest evaluation, corpus rebuild, patient roll-up

### Community 92 - "Patient records store — design"
Cohesion: 0.20
Nodes (9): 10. Rejected alternatives, 1. Goal, 3. The one deliberate change to the privacy posture, 5.1 `carescribe/core/desktop.py`, 5.2 `carescribe/core/patients.py` (new), 5.5 `run_app.py`, 5.6 `.gitignore`, 5. Components (+1 more)

### Community 93 - "test_generator_backend.py"
Cohesion: 0.18
Nodes (13): TemplateBackend, Test that TemplateBackend properly renders facts in proforma style, Test that TemplateBackend properly renders facts in prose style, Test that TemplateBackend is deterministic - same input gives same output, Test that get_backend returns TemplateBackend for 'template, Test that TemplateBackend returns user text unchanged when no %%RENDER%% marker, Test that get_backend raises ValueError for invalid backend name, test_get_backend_invalid() (+5 more)

### Community 94 - "NoEgress"
Cohesion: 0.12
Nodes (11): 2. Constraints inherited from CareScribe, NoEgress, Fails the test if anything opens a non-loopback socket. Loopback is allowed:…, Re-identification is pure Python — it must not phone anywhere., test_reidentification_opens_no_socket(), The load that used to hang on a captive portal must not exist., Reset the cache so the guard covers a genuine first load., The reported hang: no model, so something tries to download it. (+3 more)

### Community 95 - "select_backend"
Cohesion: 0.09
Nodes (30): Pick a backend. Returns ``(kind, backend, label)``. ``prefer`` lets the UI…, select_backend(), build(), OllamaBackend, Local generation through the loopback-pinned Ollama daemon., Task 2: `select_backend()` explicit model/temperature overrides + Ollama temperature fix, _backend_with_fake_model(), _FakeModel (+22 more)

### Community 96 - "render_patient_bar"
Cohesion: 0.20
Nodes (9): Pick or create the patient whose folder approved output is filed into. "No…, render_patient_bar(), label(), delete_patient(), Remove a patient folder and everything filed in it., Runs last of the store tests: it mutates Blake's roster., test_deleting_one_accounts_patient_leaves_the_other_intact(), test_deleting_in_one_account_leaves_the_other_alone() (+1 more)

### Community 97 - "test_generation_setup.py"
Cohesion: 0.08
Nodes (17): _imported_names(), mapping_module(), First-run generation setup: never an empty panel, and the egress line held. The…, Every module name `module` imports, from its AST. This used to be…, The one outbound path must not be reachable from the de-id flow., A captive portal returns HTML with a plausible size., It fabricates otherwise — measured, not assumed., `state` held the draft dict, then the backend dict overwrote it. The draft dict… (+9 more)

### Community 98 - "CareScribe clinical drafting model — model card"
Cohesion: 0.40
Nodes (4): CareScribe clinical drafting model — model card, Evaluation, Known limitations, Training data

### Community 99 - "users.py"
Cohesion: 0.10
Nodes (38): any_users(), _as_user(), authenticate(), change_password(), _check_password(), _clean_username(), _derive(), get_user() (+30 more)

### Community 100 - "test_patients_concurrent_sessions.py"
Cohesion: 0.14
Nodes (16): fixture, Two signed-in sessions must not see each other's account. Streamlit serves…, A thread that never signed in gets the flat pre-accounts layout., Run `body(user_id)` on two threads, interleaved at a barrier., Each session must read back the account it set, not the other one., The path is what actually decides which clinician's folder is written., End to end: create a patient in each session, check the roster split., _run_two_sessions() (+8 more)

### Community 101 - "<id> — <title>"
Cohesion: 0.29
Nodes (6): Acceptance criteria, Do NOT touch, Files in scope, Goal, <id> — <title>, Notes

### Community 102 - "cloud_client.py"
Cohesion: 0.28
Nodes (12): CloudError, _config(), _post(), RuntimeError, Transport for the optional cloud generation backend. Reached only when a…, Yield the payload of each ``data:`` line in an SSE stream., A recoverable problem talking to the configured cloud provider., Return ``(api_key, base_url, model)`` from the environment, or raise. (+4 more)

### Community 103 - "test_ollama_generate.py"
Cohesion: 0.19
Nodes (16): generate(), Stream a completion from the local model, yielding text chunks. Low temperature…, FakeResponse, ndjson(), Tests for ollama_client.generate() — the streaming parser and its error paths., The path the app actually uses: streaming, done, no tokens. Only an explicit…, Whitespace-free empty deltas are still nothing., test_a_clean_but_empty_stream_is_refused() (+8 more)

### Community 104 - "LLM backend flexibility + realistic test corpus + full-pipeline validation"
Cohesion: 0.22
Nodes (8): B. Realistic document corpus, C. Full-pipeline validation loop, Design, Goals, LLM backend flexibility + realistic test corpus + full-pipeline validation, Non-goals, Problem, Success criteria

### Community 105 - "verify_frozen.py"
Cohesion: 0.29
Nodes (11): bundled_app_py(), bundled_fonts(), _default_dist(), find_executable(), free_port(), main(), Path, Post-build smoke check: does the frozen CareScribe binary actually start? A… (+3 more)

### Community 106 - "test_labelled_line_shapes.py"
Cohesion: 0.29
Nodes (9): parametrize, Labelled names in the shapes real records use that the rules used to miss. Each…, Only the name is replaced -- the structure of the line is not., `_under_relative_heading` split the entire text before every span., rules_only(), test_a_heading_is_read_from_the_lines_above_not_the_whole_text(), test_clinical_text_survives(), test_the_marker_and_title_are_kept_as_written() (+1 more)

### Community 108 - "pull_ollama_model"
Cohesion: 0.12
Nodes (23): Progress, pull_ollama_model(), Ask the local Ollama daemon to pull a model, yielding progress. The request…, One step of a download, for a progress bar., object, FakeResponse, ndjson(), Tests for model_setup.pull_ollama_model() — the streaming pull generator.… (+15 more)

### Community 109 - "test_ollama_client_pin.py"
Cohesion: 0.10
Nodes (19): is_up(), list_models(), Open a request against the pinned loopback base URL., True if the local Ollama daemon answers. Never raises., Locally-installed model names, sorted. Empty list if the daemon is down., _request(), FakeResponse, fixture (+11 more)

### Community 110 - "dpo.py"
Cohesion: 0.25
Nodes (7): test_build_preference_rows_shapes_dpo_data(), test_make_rejected_applies_exactly_one_corruption(), build_preference_rows(), make_rejected(), Optional Phase 2 — DPO to sharpen faithfulness and placeholder integrity beyond…, One targeted corruption of a good draft — never more than one., SFT chat rows -> DPO rows ``{prompt, chosen, rejected}``.

### Community 111 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 112 - "batch.py"
Cohesion: 0.09
Nodes (40): approved_docx_path(), approved_path(), BatchError, _blanked_properties(), _default_output_dir(), _document_property_text(), Path, RuntimeError (+32 more)

### Community 113 - "test_docx_letterhead_leak.py"
Cohesion: 0.15
Nodes (24): docx_oxml, _detected(), _document(), parametrize, A .docx letterhead, and a text box: what is redacted and what is refused.…, None of these was extracted at all before the header/footer read., The whole point: a letterhead is redacted, not a document you cannot use., python-docx's paragraph walk does not descend into a w:txbxContent. (+16 more)

### Community 114 - "AGENTS.md — rules for automated coding agents in this repo"
Cohesion: 0.40
Nodes (4): AGENTS.md — rules for automated coding agents in this repo, Do, Never, Task spec shape

### Community 115 - "Task board"
Cohesion: 0.14
Nodes (13): Fine-tune decisions locked (2026-09-01), Fine-tune hardware facts (2026-09-01), Fine-tune progress — cockpit-driven, COMMITTED on integration branch, Local clinical LLM fine-tune (started 2026-09-01), Pipeline incident 2026-09-01 (fixed), Punch-list — "address all 10 issues" (2026-09-02), SWARM WORKERS: not viable for this build (2026-09-01), Task board (+5 more)

### Community 116 - "Jordan Whitfield (fictional test client)"
Cohesion: 0.31
Nodes (9): 01_gp_referral_letter.docx, 02_biopsychosocial_intake_notes.docx, 03_session_log_progress_notes.docx, 04_treatment_review_source.docx, Biopsychosocial Assessment form, Client Session Notes form, Client Treatment Review form, Clinical-Forms Pipeline (upload -> de-identify -> approve -> combine sources -> generate form) (+1 more)

### Community 117 - "test_full_pipeline_accounts.py"
Cohesion: 0.10
Nodes (38): _approve_document(), _every_file(), Filed, AppTest, fixture, Path, The whole pipeline, end to end, through accounts.…, Two accounts sign up, each files documents under their own patient. (+30 more)

### Community 118 - "finetune/"
Cohesion: 0.40
Nodes (4): Environment, finetune/, Layout, Milestones

### Community 119 - "test_review_gate.py"
Cohesion: 0.11
Nodes (24): blocking_reason(), The approval gate. Only the **authoritative safety sweep** blocks approval. A…, Why Approve is disabled, in one short line. Empty string means it isn't.…, _flag_values(), parametrize, The reviewer gate: candidate highlighting, the adaptive checklist, and the no-…, Low-confidence redactions are already in place; the permissive flags are…, The streamlined gate: a permissive flag the reviewer left untouched does not… (+16 more)

### Community 120 - "load_protected_terms"
Cohesion: 0.29
Nodes (8): _build_protected_pattern(), load_protected_terms(), Path, Pattern, Read the editable allow-list. Blank lines and ``#`` comments are ignored., Re-read the allow-list from disk (the file is meant to be edited by hand)., reload_protected_terms(), test_the_allow_list_is_an_editable_file()

### Community 121 - "exemplars.py"
Cohesion: 0.10
Nodes (32): add_exemplar(), count(), _dir(), ExemplarError, _load(), _path(), Path, RuntimeError (+24 more)

### Community 122 - "patient_output_dir"
Cohesion: 0.11
Nodes (36): Read-only list of what has been filed for this patient., Load a filed de-identified document back into the pipeline for drafting. The…, render_filed_documents(), use_filed_document(), filed_documents(), patient_output_dir(), Where this patient's approved de-identified artefacts are filed., Approved artefacts filed for this patient, newest first. (+28 more)

### Community 123 - "set_active_user"
Cohesion: 0.14
Nodes (28): warn(), list_patients(), migrate_unscoped_into(), Scope every subsequent store call to one account, or to none. Passing ``None``…, Every readable patient, sorted by name (case-insensitive) then id. A folder…, Patient folders sitting in the base, from before accounts existed. These are…, Move pre-accounts patients into ``user_id``'s scope. Returns the count. Called…, set_active_user() (+20 more)

### Community 126 - "assert_deidentified"
Cohesion: 0.07
Nodes (26): App bug the user hit (2026-09-01) — FIXED in `e9bcc3b`, assert_deidentified(), Backend, Protocol, True only when ``needle`` occurs in ``haystack`` as a whole token run. Both are…, Refuse to send anything carrying a value from the identity mapping. A cheap,…, One method wide: the seam a different provider would be swapped in at.…, _value_present() (+18 more)

### Community 127 - "test_clinical_forms_generate.py"
Cohesion: 0.23
Nodes (9): Human-readable rendering for display only — the marker text in ``draft_state``…, render_preview(), Captures exactly what generation handed the model — mirrors the fixture in…, RecordingBackend, test_generate_form_document_refuses_a_real_identifier(), test_generate_form_document_sends_the_field_marker_prompt(), test_refine_form_document_preserves_markers_instruction(), test_render_preview_defaults_missing_value() (+1 more)

### Community 131 - "test_letterhead_address_leak.py"
Cohesion: 0.31
Nodes (8): _letterhead_line(), parametrize, Regression: an unlabelled letterhead street address leaks in the clear. Found…, The de-identified form of the address/phone letterhead line., The new letterhead rule must not fire on a street word in a sentence., test_a_letterhead_street_address_line_is_taken_whole(), test_street_words_in_prose_are_not_over_redacted(), test_the_sample_letterhead_address_is_fully_redacted()

### Community 132 - "test_download_model.py"
Cohesion: 0.13
Nodes (17): FakeResponse, _partial_path(), fixture, Tests for model_setup.download_model — the app's one non-loopback socket., Models dir in tmp_path, with a size floor tests can actually reach., urlopen's return: a context manager with headers and a status., A fresh download writes the model and leaves no .part behind., on_progress receives Progress objects and finishes with 'Done'. (+9 more)

### Community 133 - "test_model_setup_guards.py"
Cohesion: 0.09
Nodes (28): Refuse a file that is truncated or is not actually a model., _verify(), shutil, test_a_truncated_download_is_rejected(), fixture, Path, Tests for the model_setup guard helpers: _verify, _free_bytes,…, Shrink the plausible-size floor so tests write bytes, not gigabytes. (+20 more)

### Community 134 - "report.py"
Cohesion: 0.36
Nodes (9): Task 5: Report train/test overlap, build_report(), Path, EVAL_REPORT.md + eval_report.json from a base-vs-tuned comparison. The report…, _row(), write_report(), compare(), Ship-gate verdict: tuned ≥ base on every target metric, latency ≤ 1.15×. (+1 more)

### Community 135 - "create_user"
Cohesion: 0.10
Nodes (35): create_user(), list_users(), Create an account. Raises :class:`UserError` if it cannot., Every readable account, sorted by username (case-insensitive) then id., fixture, parametrize, The local account store. These accounts are workspace separation on a desktop…, A username is arbitrary text. Only the opaque id may name a folder. (+27 more)

### Community 137 - "backends.py"
Cohesion: 0.27
Nodes (12): privacy_indicator(), A persistent, honest statement of where data goes. It must change when cloud…, cloud_enabled(), cloud_key_present(), cloud_provider(), describe_backends(), Generation backends, layered so the app works with nothing installed. Selection…, The configured provider name, or "" when cloud generation is off. (+4 more)

### Community 138 - "CareScribe site"
Cohesion: 0.40
Nodes (4): CareScribe site, Local, Notes, RedactionVisual()

### Community 140 - "test_run_eval_wiring.py"
Cohesion: 0.14
Nodes (27): _confabulation_for(), load_eval_items(), _overlap_for(), Nearest-train-neighbour similarity for the evaluated targets. Reported so a…, Confabulation rate on adversarial "Not documented." probes., Rebuild eval items from a committed split file. Evaluation must read the split…, Eval reads the committed held-out split; it does not re-sample., An old jsonl lacks document/facts. Fail, don't silently eval on nothing. (+19 more)

### Community 141 - "test_labelled_id_leaks.py"
Cohesion: 0.36
Nodes (8): _mrn_values(), parametrize, Regression: two more labelled patient/clinician record numbers left in the…, Guard against the widened value pattern breaking the shapes it already caught., test_a_labelled_ur_or_provider_number_is_detected(), test_bare_provider_or_ur_is_not_over_captured(), test_existing_labelled_record_numbers_still_detected(), test_the_sample_document_labelled_id_does_not_survive()

### Community 143 - "EncounterFacts"
Cohesion: 0.17
Nodes (20): Task 7: An independent LLM judge (fixes D2), _care_plan(), _field_content(), _handover(), _history_lines(), _med_line(), _objective_lines(), _plan_lines() (+12 more)

### Community 144 - "package.json"
Cohesion: 0.14
Nodes (14): oxlint, react-dom, tailwindcss, @tailwindcss/vite, @types/node, @types/react, @types/react-dom, typescript (+6 more)

### Community 145 - "Generation backend selection order (Ollama > built-in GGUF > Cloud)"
Cohesion: 0.14
Nodes (12): CloudBackend (unwired seam), core/model_setup.py (model download, isolated), Optional cloud generation path (off by default), Two required env vars (CARESCRIBE_CLOUD_PROVIDER / CARESCRIBE_CLOUD_API_KEY), build_macos.sh script, packaging/carescribe.iss (Inno Setup script), The desktop app (PyInstaller packaging), Generation backend selection order (Ollama > built-in GGUF > Cloud) (+4 more)

### Community 146 - "test_labelled_line_columns.py"
Cohesion: 0.16
Nodes (19): parametrize, Labelled name fields separated from the next field by whitespace only. `Name:…, Four tokens is the cap `_trim_span` also enforces. Past it, take none.…, What real forms put in an identity field when there is no name. None of these…, `mapping.redact` replaces every occurrence of a matched value. So redacting…, A bare `Name` label is only safe because it is line-anchored., De-identify with the analyzer forced off., The DOB was never the problem — check the fix did not cost it. (+11 more)

### Community 147 - "render_approval"
Cohesion: 0.07
Nodes (40): active_output_dir(), active_patient_id(), document_flags(), entity_confirmed(), entity_frame(), flag_dismissals(), One click to approve every document that comes back clean. Each is re-run…, The selected patient's id, or "" for scratch mode. (+32 more)

### Community 148 - "parse_fields"
Cohesion: 0.44
Nodes (9): parse_fields(), Turn the model's marker-delimited output into ``{field_key: text}``. Any field…, _spec(), test_parse_fields_defaults_missing_field_to_not_documented(), test_parse_fields_first_occurrence_wins_on_duplicate_marker(), test_parse_fields_handles_empty_output(), test_parse_fields_happy_path(), test_parse_fields_ignores_unknown_marker_without_raising() (+1 more)

### Community 149 - "applog.py"
Cohesion: 0.09
Nodes (36): BaseException, The last line of defence: a calm message instead of a stack trace. A clinician…, render_unexpected_error(), exception(), get_logger(), log(), log_path(), Path (+28 more)

### Community 150 - "test_cardio_vignettes_b.py"
Cohesion: 0.36
Nodes (7): parametrize, The two cardiology skeletons added by task 095 sample cleanly., test_every_gappable_field_can_be_blanked(), test_expands_without_gaps(), test_gappable_names_real_fields(), test_target_validates_for_every_form(), _vignette()

### Community 151 - "render_draft"
Cohesion: 0.40
Nodes (6): _as_docx(), The de-identified draft, refinement, re-identification, and exports., Opt-in, local-only substitution of placeholders back to real values., Render generated text to a .docx in memory — nothing touches disk., render_draft(), render_reidentification()

### Community 152 - "desktop.py"
Cohesion: 0.12
Nodes (31): app_data_dir(), bundle_root(), ensure_dirs(), find_local_model(), is_frozen(), _model_search_dirs(), models_dir(), output_dir() (+23 more)

### Community 153 - "mapping.py"
Cohesion: 0.04
Nodes (75): render_coverage(), assign_placeholders(), build_map(), dedupe_entities(), _edit_distance(), expand_facility_variants(), find_known_as(), find_spans() (+67 more)

### Community 154 - "run_app.py"
Cohesion: 0.17
Nodes (15): atexit, close_splash(), _fatal(), free_port(), main(), _no_window_kwargs(), CareScribe desktop launcher — the app's entry point. Starts the Streamlit…, Poll the loopback port until Streamlit answers. (+7 more)

### Community 155 - "carenotes.py"
Cohesion: 0.25
Nodes (7): Care note generation — local, on approved de-identified text only. The contract…, Prepend the review banner, without duplicating one already there., template_names(), with_banner(), test_generated_output_keeps_the_review_banner(), test_every_draft_carries_the_review_banner(), test_the_banner_is_not_duplicated_on_refinement()

### Community 156 - "test_sample_document_identifiers.py"
Cohesion: 0.43
Nodes (7): parametrize, Answer-key regression net for ``sample_documents/``. Unlike ``stress_corpus/``…, Whitfield" on its own (not just the full name) must not survive anywhere., _redacted(), test_patient_identifier_is_absent_from_redacted_text(), test_sample_document_residual_scan_is_clean(), test_the_patient_surname_alone_is_also_gone()

### Community 157 - "test_auth_gate.py"
Cohesion: 0.21
Nodes (20): isolated_store(), AppTest, fixture, The sign-in gate, end to end through the real app. Two things are being pinned…, Accounts and patients both land in tmp, never in the checkout., Everything the screen said, for coarse assertions., run(), test_a_new_account_sees_none_of_another_accounts_patients() (+12 more)

### Community 158 - "test_medicare_number_leak.py"
Cohesion: 0.25
Nodes (10): _mrn_values(), parametrize, Regression: an Australian Medicare number left in the clear. Found by a cockpit…, The number after a Medicare label is taken, like any other MRN., A Medicare mention with no number attached is not a record-number hit., Safety-net: if a Medicare number ever reaches redacted text, approval blocks., test_a_medicare_labelled_number_is_detected_as_a_record_number(), test_residual_scan_catches_a_leaked_medicare_number() (+2 more)

### Community 159 - "reference_library.py"
Cohesion: 0.13
Nodes (25): Add clinic reference files (formulary, pathways, protocols) to a local library.…, _render_reference_uploader(), _all_chunks(), _bounded(), Chunk, _dir(), _files(), is_empty() (+17 more)

### Community 160 - "BM25"
Cohesion: 0.14
Nodes (13): BM25, Okapi BM25 over a small in-memory document set — standard library only. Shared…, Okapi BM25. ``documents`` is a list of token lists., ``(index, score)`` for the ``k`` best-scoring documents, best first., tokenize(), collections, Architecture, Shared `core/text_search.py` (new; refactor) (+5 more)

### Community 161 - "ModelSetupError"
Cohesion: 0.29
Nodes (7): ModelSetupError, RuntimeError, Raised when provisioning fails, with something the user can act on., A 403 and an unreachable server both surface as ModelSetupError., With no room, the download fails before a socket is ever opened., test_http_and_url_errors_become_model_setup_error(), test_low_disk_space_refuses_before_any_request()

### Community 162 - "_build_analyzer"
Cohesion: 0.14
Nodes (16): available_models(), _build_analyzer(), is_frozen_build(), Where a spaCy model package actually lives, or ``None`` if absent. Resolved…, Every spaCy model importable in this environment., Build a Presidio ``AnalyzerEngine`` over spaCy. Returns (engine, model, error)., resolve_model_path(), pandas (+8 more)

### Community 163 - "test_phone_number_leaks.py"
Cohesion: 0.14
Nodes (20): deid_rules_only(), Lab values, doses and dates are not phone numbers and pass through. "Seen on"…, +61 with spaced groups is caught, digits fully gone., +44 with spaced groups is caught, digits fully gone., A +61 number with no spaces is caught., A bracketed "(03)" area code is caught with its brackets., A two-digit area code with no brackets is caught., De-identify with no NER model — the supported no-spaCy machine. (+12 more)

### Community 164 - "split_by_vignette"
Cohesion: 0.07
Nodes (39): Clinical fine-tune v2 — V1 honest evaluation harness, Global Constraints, Self-review, Split so that no vignette skeleton appears in more than one split. Row-level…, split_by_vignette(), _grams(), max_similarity(), overlap_report() (+31 more)

### Community 165 - "Evaluation report"
Cohesion: 0.50
Nodes (3): Confabulation (adversarial gap probes), Evaluation report, Train/test overlap

### Community 166 - "test_relative_line_trailing.py"
Cohesion: 0.14
Nodes (19): deid_rules_only(), RELATIVE_LINE must keep matching when a relationship, phone or age follows the…, De-identify with no NER model -- the supported no-spaCy machine., Lines that are not a labelled field naming a person pass through unchanged., This exact line appears in sample_documents/01_gp_referral_letter.docx and the…, The strengths-based phrasing names the same spouse with the same trailing…, A NOK line with a bracketed relationship still redacts the name., An emergency contact followed by a phone number (ASCII hyphen) still redacts. (+11 more)

### Community 167 - "extract_text"
Cohesion: 0.07
Nodes (44): _block_text(), _extract_docx(), _extract_pdf(), extract_text(), _extract_txt(), _header_footer_parts(), IngestError, normalise_line_endings() (+36 more)

### Community 168 - "test_sample_document_labels.py"
Cohesion: 0.14
Nodes (19): deid_rules_only(), Regression tests for the sample-document field labels. Four different labels…, De-identify with no NER model — the supported no-spaCy machine., Worker:' names the injured person on a WorkCover certificate., Full name:' is the intake-form spelling of the patient field., A line-leading bare 'Name:' is a clinic letter's patient field., Claim number:' is the insurer's case identifier for the patient., Claim No:' is the abbreviated spelling of the same field. (+11 more)

### Community 169 - "test_docx_metadata_leak.py"
Cohesion: 0.20
Nodes (18): _document(), parametrize, Regression: the patient's name rode out in the .docx document properties. Word…, A note's authoring time is the same class of fact as a service date., The field list is a list, so it must not be the only thing standing here. With…, Only the two property parts are rewritten; everything else is copied., A .docx whose body is already clean and whose properties are not., Each of these used to ride out verbatim in the written .docx. (+10 more)

### Community 170 - "3. Workstream V1 — evaluation you can believe"
Cohesion: 0.29
Nodes (7): 3.1 Hold out vignettes, not rows, 3.2 Report contamination rather than assuming its absence, 3.3 Break self-marking on faithfulness, 3.4 Delete `style_match`; re-earn it later, 3.5 Adversarial gap probe as a first-class metric, 3.6 Re-score v1 honestly, 3. Workstream V1 — evaluation you can believe

### Community 171 - "is_model_present"
Cohesion: 0.50
Nodes (4): is_model_present(), True if a usable model file is already on this computer. This is the marker…, Setup is one-time because the file itself is the state., test_model_presence_is_the_persisted_marker()

### Community 172 - "test_re_line_patient_name.py"
Cohesion: 0.15
Nodes (18): deid_rules_only(), Subject-line "Re:" values pass through unchanged., Re: Mr Jonathan Blake" redacts the name., Re: Jonathan Blake" with no title still redacts the name., The corpus line "RE: Ngozi Okafor" redacts the name., An apostrophe surname, "O'Brien", is redacted., A hyphenated forename, "Jean-Luc Bonnet", is redacted., Patient:" and "Client name:" lines keep redacting. (+10 more)

### Community 173 - "create_patient"
Cohesion: 0.09
Nodes (37): _clean_name(), create_patient(), get_patient(), _now(), Patient, PatientError, RuntimeError, Create a patient folder and roster entry. Returns the new record. (+29 more)

### Community 174 - "auth.py"
Cohesion: 0.20
Nodes (16): apply_scope(), current_user_id(), _honesty_caption(), is_signed_in(), The sign-in gate, and the account panel in the sidebar. CareScribe now opens on…, Leave the account, and take every trace of the session's work with it. ``wipe``…, Re-assert the store scope for this rerun. ``patients`` keeps the active account…, Show the sign-in screen. ``True`` when the app may carry on. Called before… (+8 more)

### Community 175 - "judge_draft"
Cohesion: 0.17
Nodes (17): judge_draft(), JudgeVerdict, OllamaJudge, A second, independent grader for faithfulness. `assemble.validators` scores a…, Grade ``draft`` against ``source``. ``complete(system, user) -> str``., The default grader: a larger, different model on the local daemon., _canned(), The judge grades against the source note, never against EncounterFacts. (+9 more)

### Community 176 - "test_date_of_death_leak.py"
Cohesion: 0.17
Nodes (16): deid_rules_only(), Date of death' is an anchored date and must be redacted, not leaked., DOD:' is a death-of-date anchor and must not leave the date standing., Deceased:' is a death anchor and must not leave the date standing., died on' anchors the date that follows it as identity., D.O.D / D.O.B collision guard: 'DOB:' still yields [DOB], never [DATE]., Date of admission' was already anchored; this must be unchanged., Death labels without a date leave ordinary clinical prose untouched. (+8 more)

### Community 177 - "test_dob_facility_mislabel.py"
Cohesion: 0.14
Nodes (16): parametrize, Regression: a birth date whose label had no colon was redacted as a clinic.…, De-identification guarantee: every date digit is gone from the output., The regression: the label survives and the date becomes [DOB]., The thing that was broken: no birth-date case may yield a [CLINIC] span.…, The old FACILITY span captured "DOB 01/01/1970"; the map must hold only the…, A DOB and a plain date in one sentence must not collapse into one placeholder., Guard: a fix that deleted every facility span would pass the rows above. A… (+8 more)

### Community 178 - "test_hyphen_month_dates.py"
Cohesion: 0.17
Nodes (16): deid_rules_only(), Strings that merely look date-ish stay untouched., 15-Mar-2026" after a date label is redacted., An ALL-CAPS export form is caught too., A hyphen-month DOB is redacted., Slash separators work the same as hyphens., These three were inconsistent — the middle one leaked., The pre-existing date formats still redact. (+8 more)

### Community 179 - "unittest"
Cohesion: 0.16
Nodes (16): deid_rules_only(), Tests for the widened ADDRESS_LINE qualifier list (task 063 finish). Before the…, De-identify with no NER model — the supported no-spaCy machine., The postcode was caught and the street was not, so the line read as redacted…, Practice address:' is now a recognised address field., Clinic address:' is now a recognised address field., The labels that worked before the widening are not regressed., Address words in prose are not fields and must come back unchanged. (+8 more)

### Community 180 - "test_ihi_passport_leaks.py"
Cohesion: 0.17
Nodes (15): deid_rules_only(), Regression tests: IHI and passport numbers were never anchored by the rules.…, De-identify with no NER model — the supported no-spaCy machine., A spaced IHI is fully replaced, leaving no digit groups behind., Hyphen separators and the spelled-out label are handled., An unseparated IHI with no colon is still anchored., A passport number is redacted via the Passport label., Bare "Passport:" with no No/Number word still anchors. (+7 more)

### Community 181 - "test_ollama_empty_response.py"
Cohesion: 0.19
Nodes (13): _patch(), An empty or errored Ollama response must raise, not yield an empty draft. The…, Enough of an HTTP response for ``generate`` to read once., The server's own explanation is more useful than our generic one., Only a genuinely empty string is a failure; whitespace is the model's., _Response, _run(), test_a_missing_response_field_raises() (+5 more)

### Community 182 - "test_patient_line_trailing.py"
Cohesion: 0.17
Nodes (15): deid_rules_only(), PATIENT_LINE must keep matching when DOB, Medicare or address details follow…, De-identify with no NER model -- the supported no-spaCy machine., A bare "Name" label must not swallow other fields' values., This exact line appears in sample_documents/07_case_conference_note.docx and…, This exact line appears in sample_documents/13_gp_progress_note.docx and the…, A trailing comma-separated age after the name still redacts., A WorkCover "Worker" line followed by the claim number still redacts the name. (+7 more)

### Community 183 - "test_ingest_binary_txt.py"
Cohesion: 0.21
Nodes (14): _looks_binary(), True when these bytes are not plausibly a text document. ``cp1252`` and…, _fake_docx_bytes(), A binary file renamed .txt must be refused, not decoded into gibberish. cp1252…, Windows exports are a real input; the sniff must not reject them., Emptiness is handled by extract_text's own guard, not this one., test_a_nul_byte_marks_the_file_binary(), test_a_renamed_docx_is_refused() (+6 more)

### Community 184 - "carescribe_core"
Cohesion: 0.18
Nodes (15): carescribe_core, deid(), fixture, parametrize, Regression tests for the ISO / dotted / compact date fix. A de-identification…, The pipeline with the real analyzer, and with none installed. A machine with no…, The birth label decides the placeholder, whatever the date format., The placeholder maps back to the exact date as typed. (+7 more)

### Community 185 - "query_tokens"
Cohesion: 0.15
Nodes (14): Protocol, Per-field retrieval planning for clinical-form generation. Roadmap item E…, Deterministic planner driven by a keyword taxonomy over field labels., RetrievalPlan, RetrievalPlanner, RuleBasedPlanner, query_tokens(), Tokens for the *query* side — content words only. (+6 more)

### Community 186 - "test_stress_corpus_rules_only.py"
Cohesion: 0.22
Nodes (12): normalise(), parametrize, The stress corpus run with the analyzer forced off. This is the same corpus and…, Every must_preserve value must still be present with the rules alone. Over-…, Every allowlisted value must in fact still leak rules-only. This is what stops…, Collapse every whitespace run to one space, so line breaks stop mattering., De-identify one corpus document with the analyzer forced off, once., No must_redact value may survive the rules alone, beyond the allowlist. The… (+4 more)

### Community 187 - "default_model"
Cohesion: 0.22
Nodes (12): default_model(), The best installed model to draft with, or ``None`` if none are installed.…, Everything the UI needs to describe the local generation backend., status(), test_default_model_prefers_an_8b_instruct_model(), The pure-ish helpers of the Ollama client — ``default_model``, ``status`` and…, test_default_model_falls_back_to_first_entry_and_none_when_empty(), test_default_model_matches_8b_or_7b_case_insensitively() (+4 more)

### Community 188 - "test_bracketed_identifier_value.py"
Cohesion: 0.22
Nodes (12): deid_rules_only(), The claim number is reached when the value itself is bracketed., Hospital No (MRN): 4471982" must be unaffected by the new separator., The ordinary label forms are unchanged., A label with no digit-shaped value still takes nothing., Reference ranges must survive; redacting them destroys clinical meaning., De-identify with no NER model — the supported no-spaCy machine., test_bracketed_value_in_prose() (+4 more)

### Community 189 - "test_claim_number_label.py"
Cohesion: 0.22
Nodes (12): deid_rules_only(), The Cc-line form "(claim WC-2025-118342)" is anchored., The labelled form is unchanged., The abbreviated label is unchanged., Without a digit-shaped value there is nothing to take., Accession, Clinic file and UR No are untouched by this change., De-identify with no NER model — the supported no-spaCy machine., test_bare_claim_in_prose_is_not_an_anchor() (+4 more)

### Community 190 - "expand"
Cohesion: 0.06
Nodes (48): expand(), Build one `EncounterFacts` from a vignette. With ``gap_probability`` > 0, each…, finetune_datagen_vignettes, parametrize, The two cardiology skeletons added by task 093 sample cleanly., test_every_gappable_field_can_be_blanked(), test_expands_without_gaps(), test_gappable_names_real_fields() (+40 more)

### Community 191 - "FormType"
Cohesion: 0.08
Nodes (45): B.3 Validators (`assemble/validators.py`) — reused by eval, 5.1 `PatientTimeline`, build_target(), The ideal filled form for ``facts`` — deterministic, fact-placed only.…, check_faithfulness(), check_format(), _check_marker_format(), check_placeholders() (+37 more)

### Community 192 - "main"
Cohesion: 0.40
Nodes (4): _guarded(), main(), Headless smoke test for the packaged app. Runs a synthetic corpus document…, socket

### Community 193 - "get_form_spec"
Cohesion: 0.15
Nodes (22): get_form_spec(), plan(), inspect, _load(), Generic table-row classification: which rows are fields, which are section…, test_biopsychosocial_spec_field_count_and_grid(), test_no_field_key_collides_within_a_spec(), test_session_notes_field_walk_finds_nine_fields() (+14 more)

### Community 194 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 195 - "DraftScore"
Cohesion: 0.60
Nodes (4): Task 6: Remove `style_match` (fixes D3), aggregate(), DraftScore, Mean of each metric over ``scores``.

### Community 196 - "4. Workstream V2 — corpus rebuild"
Cohesion: 0.40
Nodes (5): 4.1 The lever is vignettes, not row count, 4.2 Build `datagen/vignettes/styles/`, 4.3 Raise gap coverage, 4.4 Replace the source-note generator, 4. Workstream V2 — corpus rebuild

### Community 197 - "5. Workstream V3 — the patient roll-up task"
Cohesion: 0.40
Nodes (5): 5.2 Bundle construction — identical to production, 5.3 Target, 5.4 Two new validators, 5.5 Sequence-length budget, 5. Workstream V3 — the patient roll-up task

### Community 198 - "main.tsx"
Cohesion: 0.40
Nodes (4): react, ref_react_dom_client, App(), site_src_index

### Community 199 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, dev, lint, preview

### Community 200 - "test_cmht_vignettes_a.py"
Cohesion: 0.36
Nodes (7): parametrize, The two community mental health skeletons added by task 090 sample cleanly., test_every_gappable_field_can_be_blanked(), test_expands_without_gaps(), test_gappable_names_real_fields(), test_target_validates_for_every_form(), _vignette()

### Community 202 - "_without_reasoning"
Cohesion: 0.50
Nodes (4): _ends_mid_tag(), True if ``text`` ends part-way through what could be a reasoning tag., Filter a token stream so a reasoning prefix never reaches the consumer. Buffers…, _without_reasoning()

### Community 203 - "CDP"
Cohesion: 0.22
Nodes (5): 13. Testing strategy, CDP, A minimal Chrome DevTools Protocol client over tornado's websocket., A hard assertion that this stage is offline., test_pipeline_opens_no_socket()

### Community 204 - "pytest"
Cohesion: 0.10
Nodes (23): finetune_assemble, Yield ``n`` `EncounterFacts`, deterministic for a given ``seed``., sample_encounters(), test_make_pair_uses_real_prompts_and_appends_the_target(), _config(), Every key in datagen.yaml must actually change the corpus. Nine of the twelve…, End to end: the knob must move the corpus, not just be forwarded., Fail on a key that no longer corresponds to behaviour. If you are here because… (+15 more)

### Community 205 - "username_taken"
Cohesion: 0.50
Nodes (4): The comparison form: whitespace-collapsed and casefolded. ``casefold`` rather…, Case-insensitively, is this username already in use?, _username_key(), username_taken()

### Community 206 - "dependencies"
Cohesion: 0.50
Nodes (4): dependencies, lucide-react, react, react-dom

### Community 208 - "wired"
Cohesion: 0.50
Nodes (3): fixture, Daemon up with one model installed; records what generate() sends., wired()

### Community 212 - "test_resp_vignettes_b.py"
Cohesion: 0.36
Nodes (7): parametrize, The two respiratory skeletons added by task 096 sample cleanly., test_every_gappable_field_can_be_blanked(), test_expands_without_gaps(), test_gappable_names_real_fields(), test_target_validates_for_every_form(), _vignette()

### Community 214 - "wipe_phi"
Cohesion: 0.50
Nodes (5): PHI_KEYS (session-state PHI registry), Drop every document, identifier table, and identity map from memory., wipe_phi(), Bug: form_drafts never registered with PHI_KEYS/wipe_phi, 2. Constraints inherited from CareScribe

### Community 220 - "test_judge_wiring.py"
Cohesion: 0.14
Nodes (24): finetune_eval, _judge_for(), Second-grader agreement on faithfulness (D2). `validators` aligns a draft back…, args(), _Item, fixture, The independent judge is actually reachable from a run, and stays blind.…, Capture the real prompt and look for the facts in it. An earlier version of… (+16 more)

### Community 223 - "DeidentificationError"
Cohesion: 0.67
Nodes (3): DeidentificationError, RuntimeError, Raised when de-identification can't run at all.

## Ambiguous Edges - Review These
- `stress_corpus/README.md` → `Psychological Medicine Clinic Letter (doc06)`  [AMBIGUOUS]
  stress_corpus/README.md · relation: references
- `stress_corpus/README.md` → `CMHT Family Review Letter (doc07)`  [AMBIGUOUS]
  stress_corpus/README.md · relation: references
- `stress_corpus/README.md` → `Resource Centre Referral (doc08)`  [AMBIGUOUS]
  stress_corpus/README.md · relation: references
- `stress_corpus/README.md` → `Crisis Team Contact Log (doc09)`  [AMBIGUOUS]
  stress_corpus/README.md · relation: references
- `stress_corpus/README.md` → `Mental Health Act Assessment Record (doc10)`  [AMBIGUOUS]
  stress_corpus/README.md · relation: references

## Knowledge Gaps
- **249 isolated node(s):** `medgpt-finetune`, `merge_and_convert.sh script`, `build_dmg.sh script`, `build_macos.sh script`, `$schema` (+244 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1568 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `stress_corpus/README.md` and `Psychological Medicine Clinic Letter (doc06)`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._
- **What is the exact relationship between `stress_corpus/README.md` and `CMHT Family Review Letter (doc07)`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._
- **What is the exact relationship between `stress_corpus/README.md` and `Resource Centre Referral (doc08)`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._
- **What is the exact relationship between `stress_corpus/README.md` and `Crisis Team Contact Log (doc09)`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._
- **What is the exact relationship between `stress_corpus/README.md` and `Mental Health Act Assessment Record (doc10)`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._
- **Why does `deidentify()` connect `deidentify` to `analyze`, `test_letterhead_address_leak.py`, `test_app.py`, `Local clinical LLM fine-tune — design`, `test_labelled_id_leaks.py`, `rebuild`, `LocalGGUFBackend`, `test_labelled_line_columns.py`, `applog.py`, `mapping.py`, `test_sample_document_identifiers.py`, `deidentify.py`, `write_approved`, `test_medicare_number_leak.py`, `test_stress_corpus.py`, `create_patient`, `test_full_pipeline_sample_documents.py`, `test_docx_revision_leak.py`, `test_dob_facility_mislabel.py`, `time`, `carescribe_core`, `test_stress_corpus_rules_only.py`, `CDP`, `clinical_forms.py`, `test_crisis_lines_preserved.py`, `run_eval.py`, `test_deid_pipeline.py`, `NoEgress`, `DeidentificationError`, `test_generation_setup.py`, `test_labelled_line_shapes.py`, `batch.py`, `test_docx_letterhead_leak.py`, `test_full_pipeline_accounts.py`, `finetune/`, `exemplars.py`, `patient_output_dir`, `set_active_user`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Why does `EncounterFacts` connect `EncounterFacts` to `build_dataset.py`, `schema.py`, `3. Workstream V1 — evaluation you can believe`, `pytest`, `test_run_eval_wiring.py`, `run_eval.py`, `Clinical fine-tune v2 — honest evaluation, corpus rebuild, patient roll-up`, `expand`, `FormType`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._