# Architecture and SDK compatibility

Public: User → static Next.js → local TypeScript engine → synthetic catalog. There is no backend call, API key, live toggle, remote image or inference dependency. A static export allows ordinary static hosting; see [Next.js static export documentation](https://nextjs.org/docs/app/guides/static-exports).

Private: User → local FastAPI console → authenticated FastAPI → Foundry Agent → MCP → Foundry IQ → Azure AI Search → independent evidence validation → deterministic rendering. A future authenticated Next.js live integration is illustrated by the dotted line in the README; it is not shipped in the public UI.

## Existing service modules

- `search_index.py`: searchable product metadata, filterable allergens and nutrition basis.
- `ingest.py`: six records transformed into canonical text. Tests compare this format against the validator.
- `semantic_config.py`: product title, content and ingredient/allergen keyword fields.
- `knowledge_source.py` and `knowledge_base.py`: existing Search index source, minimal reasoning and extractive output.
- `kb_retrieval.py`: direct retrieval diagnostic, with activity and source references, behind a live opt-in.
- `mcp_connection.py`: ARM connection with `ProjectManagedIdentity`, Search audience and existing MCP URL. No credentials are embedded in the tool.
- `agent.py`: immutable `create_version`, gpt-4.1-mini, allowlisted retrieval tool. Updates require explicit mutation opt-in.
- `main.py`: legacy managed-conversation diagnostic. Its console no longer prints remote conversation IDs or raw tool arguments.

## Installed SDK checks

Read package metadata and installed source before implementation. Retained azure-ai-projects 2.2.0 and OpenAI 2.9.0. Installed `AIProjectClient.get_openai_client` creates a project Responses client; agent name/type/version are supplied in `extra_body.agent_reference`. Installed `create_version` and existing Search KB model constructors are retained. The current [Microsoft client documentation](https://learn.microsoft.com/en-us/python/api/overview/azure/ai-projects-readme?view=azure-python) describes newer releases; it was not used to blindly upgrade this pinned project.

The SDK-level mocked test imports every preserved module under fake configuration and forbids network connections. It checks local compatibility only. No Azure deployment state is asserted. Foundry IQ uses preview APIs; service compatibility can change independently of Python imports.

## Trust boundaries

User text and retrieved data are untrusted. Input policy narrows the scope and exact product. Scope keyword checks are deliberately conservative and incomplete. MCP output must contain a recognized reference with source data; ID plus complete canonical content must match the reviewed local dataset. Only then can the application render product facts. Free-form model prose is discarded. Agent arguments are counted for queries but cannot contribute evidence.

This deterministic rendering sacrifices free-form explanations for a clear fact boundary. A quote from a matching source is not proof of real-world truth: the corpus is fictional. The API returns a source provenance label, not a real manufacturer verification claim.

## Conversation handling

The original CLI demonstrates Foundry-managed conversations. The private API intentionally uses bounded application-managed history: opaque local IDs, one private bearer principal, 100 sessions maximum, 30-minute TTL, last six messages and one serialized request. History is scoped to the local session and cleared after unknown/ambiguous product references. This is a single local demonstrator, not a production multi-user tenancy solution. No remote IDs are sent to the public bundle.

## Telemetry

Demo telemetry is actual local function duration and matched local IDs, not a recorded agent run. Live telemetry is allowlisted from fresh SDK outputs: token counters, known tool name/status, validated local IDs and redacted search variants. Arbitrary tool text is not exposed. Requested version and configured deployment are explicitly separate from SDK-confirmed fields. Missing SDK fields remain null/empty. Query variants are redacted to catalog product names to avoid exposing user text or internal identifiers; exact raw search strings are intentionally unavailable.

Python logs are structured JSON messages. Use Uvicorn `--no-access-log`; never enable Azure/OpenAI HTTP debug logging or log `.env`. Only the application logger's allowlisted fields are intended as safe logs. Token reservations use conservative application input estimates, but cannot bound the model's hidden tool execution or Search charges.

For future tracing, install reviewed OpenTelemetry instrumentation, add spans around API, provider and evidence validation, and export only allowlisted attributes to Application Insights. Do not attach prompts, raw tool payloads or authorization headers. No exporter, Application Insights resource or Foundry tracing integration was configured here.
