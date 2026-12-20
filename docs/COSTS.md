# Cost and usage controls

Implementation: zero Azure requests, zero model deployments, zero external resource mutations. Incremental Azure cost from work executed here: USD 0. Existing Azure account charges outside this work were not inspected.

The static demo requires no model inference or Python hosting. Hosting/provider usage charges remain account-specific. No Vercel deployment was made.

Before live testing, obtain approval for an exact plan and current pricing. A numerical estimate cannot be verified here without deployment-specific rate/region information. Use:

`estimate = input_tokens / 1,000,000 × input_USD_per_million + output_tokens / 1,000,000 × output_USD_per_million + retrieval/tool_charges`

For a two-version smoke comparison, plan exactly two model attempts: two short inputs (for example, a combined 1,000 input tokens as an assumption), up to 1,200 output tokens total, and associated MCP/Foundry IQ/Search execution. Additional agent/tool tokens can exceed that assumption. Look up the existing deployment's actual pricing in Azure before approving a numeric estimate. No live call has been run based on this unpriced formula.

Defaults: 3 inference attempts per API process, 600 output tokens each, 12,000 conservative application token reservations, 30-second SDK timeout, no automatic inference retry, 10 writes/minute. Failed/time-out requests consume the reservation because they may still be billed. Separate API processes, live evaluation runs and pytest runs have independent counts; they are not a shared subscription quota. Internal tool activity is not controlled by the application's input-token reservation. Search remains on the existing Free-tier resource; actual tier and usage were not queried.

The live evaluation runner allows 1–3 **total attempts across versions**, not that many per version. The optional pytest live test makes exactly one request if explicitly enabled. Running both adds their costs. Do not run either until pricing and scope are approved.

The USD 5 experimentation budget is a planning constraint. Azure budget alerts are notifications, not hard spending stops. Keep live mode private and disable/remove its opt-in when the demonstration ends. Do not add embedding deployments, paid Search tiers, paid databases, Application Insights resources or public model-backed endpoints as part of this project.
