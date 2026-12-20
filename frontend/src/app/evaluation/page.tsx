import { Check, Minus, FlaskConical, ArrowUpRight } from "lucide-react";
import report from "@/data/evaluation.json";
export default function Evaluation() {
  const passed = report.results.filter((r) => r.passed).length;
  return (
    <main id="main" className="wrap editorial">
      <div className="eyebrow">MEASURE WHAT YOU CAN VERIFY</div>
      <h1>
        Trust is built
        <br />
        with <em>tests.</em>
      </h1>
      <p className="page-intro">
        Inspectable checks, explicit boundaries and honest results.
        <br />
        This page reads a generated report from the local evaluation runner.
      </p>
      <div className="evaluation-stats">
        <div>
          <span>LOCAL SCENARIOS</span>
          <strong>
            {passed}
            <small> / {report.results.length}</small>
          </strong>
          <p>Deterministic assertions passed</p>
        </div>
        <div>
          <span>AZURE CALLS</span>
          <strong>{report.azure_calls}</strong>
          <p>No live inference in this report</p>
        </div>
        <div>
          <span>CLOUD AGENT COMPARISON</span>
          <strong className="stat-word">Unmeasured</strong>
          <p>Baseline artifact unavailable</p>
        </div>
      </div>
      <section className="method">
        <FlaskConical size={25} />
        <div>
          <h2>What this report measures</h2>
          <p>{report.methodology}</p>
          <p>
            Each scenario checks expected facts, refusal status, mandatory
            disclosure and a source reference when product information is
            returned. The Python test suite separately checks evidence mismatch,
            missing citations, ownership, validation, budgets and errors. A
            citation-presence check alone is not a factual accuracy score.
          </p>
          <p className="report-date">
            Generated: {report.generated_at} · Source: evaluations/report.json
          </p>
        </div>
      </section>
      <h2 className="table-title">The local application checks</h2>
      <div className="table-scroll">
        <table>
          <thead>
            <tr>
              <th>Scenario</th>
              <th>Expected facts</th>
              <th>Disclosure</th>
              <th>Citation policy</th>
              <th>Result</th>
            </tr>
          </thead>
          <tbody>
            {report.results.map((r) => (
              <tr key={r.id}>
                <th scope="row">{r.id.replaceAll("_", " ")}</th>
                <td>{r.checks.expected_facts ? "Pass" : "Fail"}</td>
                <td>{r.checks.synthetic_disclosure ? "Pass" : "Fail"}</td>
                <td>{r.checks.cited_if_product ? "Pass" : "Fail"}</td>
                <td>
                  <span className={r.passed ? "test-pass" : "test-fail"}>
                    <Check size={14} />
                    {r.passed ? "Passed" : "Failed"}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <section className="comparison">
        <h2>Baseline → improved policy</h2>
        <p>
          These are user-reported manual baseline observations and implemented
          application behavior. They are not a measured Azure v1/v2 benchmark.
        </p>
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Behavior</th>
                <th>Prior manual observation</th>
                <th>Application policy</th>
              </tr>
            </thead>
            <tbody>
              {[
                [
                  "Unknown products",
                  "Answered from pretrained knowledge",
                  "Reject missing exact product evidence",
                ],
                [
                  "Programming questions",
                  "Answered outside food scope",
                  "Conservative scope gate",
                ],
                [
                  "Synthetic disclosure",
                  "Inconsistent",
                  "Deterministically appended",
                ],
                [
                  "Missing fresh retrieval or citations",
                  "Occasional unsupported answers",
                  "Require matching fresh cited evidence",
                ],
                [
                  "Extra query variants",
                  "Exceeded requested count",
                  "Reject observed query count above two",
                ],
              ].map(([a, b, c]) => (
                <tr key={a}>
                  <th scope="row">{a}</th>
                  <td>{b}</td>
                  <td>{c}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
      <section className="limitations">
        <h2>Where certainty ends.</h2>
        {[
          "Six synthetic products cannot establish real-world food safety or broad retrieval quality.",
          "Keyword input checks are incomplete. Independent evidence validation and deterministic rendering reduce, but do not eliminate, risk.",
          "Live MCP parsing has mock coverage; the current deployed schema and agent version remain unverified.",
          "No numerical LLM groundedness score, latency benchmark or v1/v2 accuracy percentage is claimed.",
          "Local request budgets are process limits, not Azure spending caps. Agent-side retrieval can incur additional charges.",
        ].map((t) => (
          <p key={t}>
            <Minus size={16} />
            {t}
          </p>
        ))}
      </section>
      <a href="/architecture/" className="text-link">
        Explore the architecture
        <ArrowUpRight size={16} />
      </a>
    </main>
  );
}
