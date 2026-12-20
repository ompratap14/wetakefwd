"""Practical growth guides for teams working across markets."""

def guide(slug, title, short, kicker, summary, opening, takeaways, sections, faq, sources, service):
    return dict(
        slug=slug, title=title, short_title=short, kicker=kicker, summary=summary,
        seo_title=title, seo_description=summary, reading_time="2 min read",
        updated="20 December 2026", date_published="2026-12-20", date_modified="2026-12-20",
        intro=opening, takeaways=takeaways, sections=sections, faq=faq,
        sources=sources, service_path=service[0], service_label=service[1], language="en",
    )


GROWTH_GUIDES = [
    guide(
        "how-to-get-more-customers-from-your-website",
        "How to Get More Customers From Your Website",
        "Turn website visits into bookings", "CUSTOMER ACQUISITION",
        "Find out where visitors give up, test your booking process on a phone and measure which changes bring paying customers.",
        ["Someone looking for a table for six tonight already wants to buy. They open the menu, choose a restaurant and tap the phone number. The person who answers works at a different branch. The visitor goes back to search.",
         "A traffic report can count that call as a success. The restaurant still has six empty seats. Before spending more on ads, trace one customer’s journey all the way to the booking."],
        ["Give each location its own next step.", "Separate a click, a confirmed booking and an attended visit.", "Compare completed sales from similar groups of visitors."],
        [
            dict(heading="Try the wrong-branch test", paragraphs=[
                "Give someone who has never used the site a phone. Ask them to find the nearest open branch, check a menu and arrange a table. Start them on a search landing page rather than the homepage. Stay quiet until they finish."],
                steps=["Note the first point where they hesitate. Ask what information they expected to see.",
                       "Check the destination of every call, directions and reservation button. The selected branch should carry through to the final request.",
                       "Try again after closing time. Show when the team will respond and make it clear whether a table is confirmed or merely requested."]),
            dict(heading="What we changed for Woodland Affairs", paragraphs=[
                "On the earlier restaurant website, visitors compared outlets through blocks of addresses and contact details. WeTakeFWD redesigned the experience around individual locations. Diners can compare photographs, check hours and use the directions or call link for the branch they choose.",
                "That design decision also applies to a repair business with several service areas. Replace the branch selector with a postcode check. A visitor should know whether you cover their address before filling in a long form."]),
            dict(heading="Measure bookings that actually happen", paragraphs=[
                "Consider an illustrative week with 1,000 relevant visits, 50 booking requests, 30 confirmations and 24 arrivals. The visit-to-arrival rate is 2.4%. If the next week produces 70 requests but still only 24 arrivals, the extra forms have created work without bringing in more customers.",
                "Check why the 20 unconfirmed requests stalled. If most asked for unavailable times, offer alternatives during booking. If the right branch never received the message, fix routing first. Compare matching weekdays and flag promotions before drawing a conclusion."]),
            dict(heading="What to bring to a website review", paragraphs=[
                "Send WeTakeFWD one public page, the action you want a visitor to complete and the point where your team takes over. We can trace the journey, propose one change and define how you will know whether more customers made it through. Leave private booking records out."]),
        ],
        [("Do I need a full website redesign?", "If people can find the right service but the form fails on mobile, fix the form first. Consider a wider redesign when the same navigation problem affects several services."),
         ("How do I measure phone bookings?", "Have staff record the source and outcome of each enquiry using a booking reference. A tap on a phone link alone cannot confirm a sale.")],
        [("Woodland Affairs website redesign", "/work/woodland-affairs-website-redesign"),
         ("Compare lead sources and download the tracker", "/services/lead-generation")],
        ("/website-redesign", "Review your website journey")),
    guide(
        "how-to-manage-leads-across-time-zones",
        "How to Manage Leads Across Time Zones",
        "Follow up across time zones", "LEAD MANAGEMENT",
        "Give every sales enquiry one owner, set a realistic reply time and prevent duplicate follow-ups when your team works across time zones.",
        ["A buyer in Sydney asks a London supplier for a revised quote. A colleague in another time zone replies overnight. When London opens, an automatic reminder goes out asking whether the buyer is still interested. The buyer already said yes.",
         "The missing information was who owned the next step. Here is how we would design the handoff for a distributed sales team."],
        ["Record a local deadline for the next useful reply.", "Distinguish the contact from the deal.", "Stop scheduled follow-ups when the customer responds."],
        [
            dict(heading="Write a handoff the next person can use", paragraphs=[
                "A note saying ‘follow up tomorrow’ has no clear owner or time zone. Use a line that a colleague can act on without reading the entire thread.",
                "Sample handoff — Q-154 · Sydney office · 30 seats instead of 20 · Alex to check installation cost · reply by Tuesday 2 pm Sydney time · hold the earlier quote.",
                "Keep the buyer’s stated time zone alongside the deadline. Display the same instant in the owner’s calendar. Test dates on both sides of a daylight-saving change before relying on recurring schedules."]),
            dict(heading="What WeTakeFWD connects", paragraphs=[
                "We map web forms, shared inboxes and customer messages to a CRM record. A matching quote reference can attach a correction to an existing deal. A second request for another office needs its own record, even when it comes from the same email address."],
                steps=["Assign the enquiry by service and working hours. If nobody is available, show the next staffed window.",
                       "Use AI to draft a short summary of a long thread. Keep the original message one click away and ask a person to check changed quantities or prices.",
                       "Recheck the conversation before sending a reminder. Cancel it when the buyer has replied, declined or asked to stop."]),
            dict(heading="The message customers should receive", paragraphs=[
                "Example acknowledgement — ‘We received your change to 30 seats. Alex will check installation costs and reply by Tuesday at 2 pm Sydney time. You can reply here if anything changes.’",
                "Use that promise only after assignment. If the queue has no owner, tell the customer when the desk reopens and alert the supervisor internally."]),
            dict(heading="Audit one week of replies", paragraphs=[
                "For each enquiry, note arrival time, first useful response, assigned owner and outcome. An automated receipt does not count as a useful answer. Separate messages arriving during staffed hours from those received overnight.",
                "If 12 of 40 overnight leads missed the promised window, the missed-reply rate is 30%. That fictional example gives the team a specific question. Were those enquiries unassigned, or was someone waiting for approval? Fix the larger cause first."]),
        ],
        [("Can a small team do this without a CRM?", "Yes. Start with a shared tracker and one person responsible for each row. Move to a CRM when two people regularly edit the same deal or miss changes across channels."),
         ("Should every enquiry get an instant AI reply?", "A receipt can be immediate. Keep delivery promises, prices and contract changes with someone who has authority to confirm them.")],
        [("Download the lead tracker", "/static/resources/lead-tracker.csv"),
         ("Connect website and WhatsApp enquiries to a CRM", "/guides/website-whatsapp-enquiry-to-crm")],
        ("/services/whatsapp-crm-automation", "Plan a lead follow-up workflow")),
    guide(
        "how-to-handle-more-orders-without-delays",
        "How to Handle More Orders Without Delays",
        "Keep up with growing order volume", "BUSINESS AUTOMATION",
        "Find the queue slowing down orders, test duplicate requests and decide which parts of order processing to automate first.",
        ["The Friday promotion works. Orders double. Then the kitchen receives two tickets for one pizza, a driver arrives before the order is ready and the owner spends the evening answering ‘Where is my order?’",
         "This example illustrates a growth problem that also shows up in warehouses and service teams. Work comes in faster than the next person can see, accept and finish it."],
        ["Measure waiting time between steps.", "Keep one reference from checkout to handover.", "Test failures before you automate customer updates."],
        [
            dict(heading="Find where orders wait", paragraphs=[
                "Take ten consecutive orders from a busy period. Write down when each was received, accepted, ready and collected. Compare the gaps rather than relying on the final delivery time alone.",
                "For example, an order arrives at 6:00, is accepted at 6:12, is ready at 6:20 and leaves at 6:22. Preparation took eight minutes. The biggest delay was the twelve minutes before anyone accepted it. A faster kitchen would leave that delay untouched."]),
            dict(heading="What we built for SS Cafe", paragraphs=[
                "WeTakeFWD built a direct food delivery app for SS Cafe. Customers can browse the menu, check quantities and see the total before placing an order. Staff have a counter view for incoming orders and preparation status.",
                "The useful design choice is that each side sees the next decision. The customer checks the basket. The counter accepts the order. A similar pattern works for a parts distributor, where a picker needs a confirmed quantity and a dispatch team needs a packed parcel."]),
            dict(heading="Three tests before the next rush", steps=[
                "Repeat the same checkout confirmation. A second copy of the same event should refer to the original order. A genuine second purchase should still go through.",
                "Make an item unavailable after it enters the basket. Ask the customer to review the change before charging them.",
                "Disconnect the counter during a test order. Confirm staff can recover the outstanding ticket and see whether anyone already accepted it."]),
            dict(heading="Decide what to automate first", paragraphs=[
                "Use rules to move confirmed orders between queues. Keep refunds and substitutions with staff. AI can summarise a long delivery note, but the person preparing the order should always have the original instructions.",
                "Ask WeTakeFWD to map one busy period using fictional orders. Agree on a target for time to acceptance and a limit for errors. If the team accepts orders faster but duplicates rise, pause the rollout and fix the handoff."]),
        ],
        [("When should we add more staff?", "If orders are accepted promptly but the preparation queue grows every shift, test additional capacity. Routing software cannot create more oven space."),
         ("Will this work for online stores?", "Yes. Track payment, picking, packing and dispatch separately. For split shipments, record each parcel against the original order.")],
        [("SS Cafe food delivery app", "/work/ss-cafe-food-delivery-app"),
         ("E-commerce order and inventory workflows", "/ecommerce-automation-services")],
        ("/business-automation-services", "Review your order process")),
]
