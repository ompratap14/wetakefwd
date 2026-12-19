import Link from "next/link";

export function FieldNote({ slug }: { slug: string }) {
  switch (slug) {
    case "ai-for-business-use-cases":
      return <section className="article-end" data-field-note="budget">
        <h2>How to build an AI business case</h2>
        <p>A use case explains the job. A business case asks whether the benefit justifies the cost. Consider a team drafting replies to 600 enquiries a month.</p>
        <p><strong>Illustrative numbers.</strong> Cutting six minutes per reply to two minutes of review frees 40 hours. After five hours of corrections, 35 hours remain. At ₹400 an hour, that time is worth ₹14,000. Subtract ₹6,000 in monthly running costs and a ₹24,000 setup takes three months to recover.</p>
        <p><strong>What could change the decision?</strong> If review takes four minutes, the remaining 15 hours only cover running costs. Setup never pays back under those assumptions. Count time as a benefit only if your team can put it to use.</p>
        <p><a href="/ai-business-case.csv" download>Download the AI business case spreadsheet</a> and replace the example inputs in column B. For a smaller pilot, see <Link href="/article/ai-automation-small-business-workflows">15 small business workflows</Link>.</p>
      </section>;
    case "ai-agents-for-small-business-india":
      return <section className="article-end" data-field-note="agents">
        <h2>Can one AI agent help a small business in India?</h2>
        <p>Imagine a shop receiving “Kal 4 baje delivery ho sakti hai?” The buyer is asking whether delivery is possible tomorrow at four. A useful assistant checks the delivery area and asks for the exact date and time before a staff member confirms the slot.</p>
        <p>Test the same request after midnight and with a missing PIN code. If the assistant guesses a date or promises an unavailable slot, keep it in draft mode. A fixed opening-hours reply needs only a saved message.</p>
        <p><Link href="/article/ai-for-business-use-cases">Check whether the review time still makes the project worthwhile</Link>.</p>
      </section>;
    case "ai-automation-examples-by-industry":
      return <section className="article-end" data-field-note="industry">
        <h2>AI workflow automation examples for three industries</h2>
        <p>Try the same message in three settings. “Can I move this to Friday?” sounds simple until you decide who can approve it.</p>
        <p><strong>Hotel.</strong> Check room availability and show any rate difference before asking the guest to accept a change.</p>
        <p><strong>Repair service.</strong> Check the engineer’s route and parts availability before offering a new visit.</p>
        <p><strong>Distributor.</strong> Check whether the order has shipped. Route dispatched orders to a person instead of rewriting the delivery date.</p>
        <p><Link href="/article/ai-automation-small-business-workflows">Test the workflow with a duplicate request</Link>.</p>
      </section>;
    case "ai-automation-small-business-workflows":
      return <section className="article-end" data-field-note="workflow">
        <h2>How to test a business automation workflow</h2>
        <p>Send a fictional quote request through a form, then repeat it by email. Check for one open quote and one owner. Next, change the order quantity in a follow-up. The reviewer should see both versions before approving a price.</p>
        <p>Finally, send a genuinely separate order from the same address. A system that merges every message from one buyer can silently lose sales. Count both duplicate quotes and missed orders during the trial.</p>
        <p><Link href="/article/ai-automation-examples-by-industry">Compare how approval rules vary by industry</Link>.</p>
      </section>;
    default:
      return null;
  }
}
